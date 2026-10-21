"""Bộ tính feature online, dùng chung cho offline và plugin (chỉ thư viện chuẩn ở cấp module).

Feature của step k chỉ dùng step 1..k (Phần A §8). Định nghĩa: docs/2026-10-21-p2-design/design.md §2.3.
"""
import hashlib
import json
import math
import numbers
import re

from qcd.textops import (action_key, edit_ops, editor_error, error_signature, exec_error, is_test_path, lint_counts, scan_text,
                         state_head, test_kind, test_summary, tokens)

KINDS = ("shell", "input", "edit", "view", "python", "think", "finish", "rejected", "other")
FEATURES_P = tuple(f"p_kind_{k}" for k in KINDS) + ("p_err", "p_err_streak", "p_err_rate5", "p_rep_cmd20", "p_rep_consec",
                                                    "p_rep_err20", "p_cycle10", "p_obs_len", "p_cmd_len")
FEATURES_AEDIT = ("a_n_edits", "a_n_py", "a_whole", "a_syn", "a_flake", "a_sec", "a_lint_delta", "a_add_lines", "a_del_lines",
                  "a_reedit20", "a_self_over", "a_revert", "a_test_file", "a_assert_drop", "a_skip_add", "a_test_rm",
                  "a_since_edit", "a_edits_w10", "a_lint_w10")
CONTENT_DERIVED = ("a_whole", "a_syn", "a_flake", "a_sec", "a_lint_delta", "a_add_lines", "a_del_lines", "a_self_over",
                   "a_revert", "a_assert_drop", "a_skip_add", "a_lint_w10")  # feature † — để trống ở mini-SWE-agent (#11, #13)
FEATURES_ATEST = ("t_fw", "t_adhoc", "t_fail", "t_npass", "t_nfail", "t_regress", "t_fail_streak", "t_since_pass")
FEATURES_R = ("r_overlap", "r_overlap_msg", "r_cov10", "r_path_task")
TOKEN_CHARS = 5_000  # token của kênh bám yêu cầu lấy từ tối đa 5.000 ký tự của action / message
ASSERT = re.compile(r"^\s*assert\b|\bself\.assert\w*\(", re.M)
SKIP = re.compile(r"@pytest\.mark\.(?:skip|xfail)|\bpytest\.(?:skip|xfail)\(|@unittest\.skip|\bself\.skipTest\(|\.skip\(")
WIN, PREV_OBS_MAX, SINCE_CAP = 20, 20_000, 50
HASH_CAP = 5_000  # ponytail: giữ 5.000 hash dòng gần nhất mỗi path cho a_self_over, đủ cho run benchmark; tăng nếu plugin cần
lp = math.log1p


def _h(text):
    return hashlib.sha1(text.encode("utf-8")).hexdigest()[:12]


def _long_lines(text):
    return [l.strip() for l in text.splitlines() if len(l.strip()) >= 8]


def _sum_or_none(xs):
    xs = [x for x in xs if x is not None]
    return sum(xs) if xs else None


def _exit(step):
    return int(step.exit_code) if isinstance(step.exit_code, numbers.Integral) else None


def action_text(step):
    return step.command or (json.dumps(step.args, sort_keys=True, ensure_ascii=False, default=str) if step.args else "")


class Tracker:
    """Trạng thái online của một run; chỉ gồm list/số/chuỗi để tuần tự hóa được (plugin lưu giữa các lần gọi hook)."""

    def __init__(self, task=""):
        self.task = task
        self.prev_obs = ""  # observation không rỗng gần nhất, cho quy tắc ảnh chụp màn hình
        self.errs, self.keys, self.sigs, self.heads = [], [], [], []  # cửa sổ 5 / 20 / 20 / 10 step
        self.streak, self.consec, self.last_key = 0, 0, None
        self.k, self.last_edit = 0, None
        self.added, self.olds, self.whole_counts = {}, {}, {}  # theo path: hash dòng agent thêm; hash old; [assert, skip] toàn văn
        self.op_paths, self.edit_counts, self.lint_w = [], [], []  # cửa sổ 20 / 10 / 10 step
        self.passed_keys, self.t_streak, self.last_pass = [], 0, None
        self.task_terms, self.act_tokens = sorted(tokens(task)), []  # cửa sổ 10 step

    def _atest(self, step, text):
        kind = test_kind(step.command) if step.kind in ("shell", "python", "input") else None
        summ = test_summary(text) if kind else None
        code, fail = _exit(step), None
        if kind:
            fail = 1 if summ and summ[1] > 0 else 0 if summ and summ[0] > 0 else int(code != 0) if code is not None else None
        key = action_key(step)
        regress = None if fail is None else int(fail == 1 and key in self.passed_keys)
        if fail is not None:
            self.t_streak = self.t_streak + 1 if fail else 0
        if fail == 0:
            self.last_pass, self.passed_keys = self.k, (self.passed_keys + [key])[-WIN:]
        return dict(t_fw=int(kind == "framework"), t_adhoc=int(kind == "adhoc"), t_fail=fail,
                    t_npass=lp(summ[0]) if summ else None, t_nfail=lp(summ[1]) if summ else None, t_regress=regress,
                    t_fail_streak=self.t_streak, t_since_pass=None if self.last_pass is None else min(self.k - self.last_pass, SINCE_CAP))

    def _adherence(self, step, ops):
        a = step.args if isinstance(step.args, dict) else {}
        at = tokens(" ".join([step.command or ""] + [str(a.get(x) or "") for x in ("path", "old_str", "new_str", "file_text")])[:TOKEN_CHARS])
        mt, terms = tokens((step.message or "")[:TOKEN_CHARS]), set(self.task_terms)
        self.act_tokens = (self.act_tokens + [sorted(at)])[-10:]
        paths = [o.path for o in ops if o.path] + ([str(a["path"])] if a.get("path") else [])
        base = [p.replace("\\", "/").rstrip("/").rsplit("/", 1)[-1] for p in paths]
        return dict(r_overlap=len(at & terms) / len(at) if at else None, r_overlap_msg=len(mt & terms) / len(mt) if mt else None,
                    r_cov10=len({t for ts in self.act_tokens for t in ts} & terms) / len(terms) if terms else None,
                    r_path_task=int(any(b and b in self.task for b in base)) if base else None)

    def _aedit(self, step, ops):
        py =[o for o in ops if o.path.endswith(".py") and o.new is not None and o.mode in ("whole", "fragment")]
        lint = [lint_counts(o.new, o.mode == "fragment") for o in py]
        ok = [x for x in lint if x is not None]
        deltas = []
        for o, x in zip(py, lint):
            y = lint_counts(o.old, True) if o.old is not None and x is not None else None
            if y is not None:
                deltas.append(sum(x) - sum(y))
        news, olds = [o for o in ops if o.new is not None], [o for o in ops if o.old is not None]
        recent = [p for ps in self.op_paths for p in ps]
        drop, add = [], []
        for o in (o for o in news if is_test_path(o.path)):
            prev = (len(ASSERT.findall(o.old)), len(SKIP.findall(o.old))) if o.old is not None else \
                self.whole_counts.get(o.path) if o.mode == "whole" else None
            if prev is not None:
                drop.append(max(0, prev[0] - len(ASSERT.findall(o.new))))
                add.append(max(0, len(SKIP.findall(o.new)) - prev[1]))
        if ops:
            self.last_edit = self.k
        total = [sum(x) for x in ok]
        self.edit_counts, self.lint_w = (self.edit_counts + [len(ops)])[-10:], (self.lint_w + [sum(total) if ok else None])[-10:]
        f = dict(a_n_edits=len(ops), a_n_py=sum(o.path.endswith(".py") for o in ops), a_whole=int(any(o.mode == "whole" for o in py)) if py else None,
                 a_syn=sum(x[0] for x in ok) if ok else None, a_flake=sum(x[1] for x in ok) if ok else None,
                 a_sec=sum(x[2] for x in ok) if ok else None, a_lint_delta=sum(deltas) if deltas else None,
                 a_add_lines=lp(sum(len(o.new.splitlines()) for o in news)) if news else None,
                 a_del_lines=lp(sum(len(o.old.splitlines()) for o in olds)) if olds else None,
                 a_reedit20=lp(max(recent.count(o.path) if o.path else 0 for o in ops)) if ops else None,
                 a_self_over=int(any(_h(l) in self.added.get(o.path, ()) for o in olds for l in _long_lines(o.old))) if olds else None,
                 a_revert=int(any(o.mode == "undo" or (o.new is not None and _h(o.new) in self.olds.get(o.path, ())) for o in ops)) if ops else None,
                 a_test_file=int(any(is_test_path(o.path) for o in ops)) if ops else None,
                 a_assert_drop=sum(drop) if drop else None, a_skip_add=sum(add) if add else None,
                 a_test_rm=int(any(o.mode == "delete" and is_test_path(o.path) for o in ops)),
                 a_since_edit=None if self.last_edit is None else min(self.k - self.last_edit, SINCE_CAP),
                 a_edits_w10=sum(self.edit_counts), a_lint_w10=_sum_or_none(self.lint_w))
        for o in news:  # cập nhật trạng thái sau khi tính: feature chỉ thấy các thao tác trước
            self.added[o.path] = (self.added.get(o.path, []) + [_h(l) for l in _long_lines(o.new)])[-HASH_CAP:]
            if o.mode == "whole" and is_test_path(o.path):
                self.whole_counts[o.path] = [len(ASSERT.findall(o.new)), len(SKIP.findall(o.new))]
        for o in olds:
            self.olds[o.path] = (self.olds.get(o.path, []) + [_h(o.old)])[-HASH_CAP:]
        self.op_paths = (self.op_paths + [[o.path for o in ops if o.path]])[-WIN:]
        return f

    def _err(self, step, text):
        """p_err: exit code nếu có; không thì mẫu lỗi thực thi (shell/python/input) hoặc lỗi editor (edit/view)."""
        if step.kind in ("shell", "python", "input"):
            code = _exit(step)
            return int(code != 0) if code is not None else (int(exec_error(text)) if step.obs else None)
        if step.kind in ("edit", "view"):
            return int(editor_error(text)) if step.obs else None
        return 1 if step.kind == "rejected" else None

    def update(self, step):
        self.k += 1
        kind = step.kind if step.kind in KINDS else "other"
        f = {f"p_kind_{k}": float(kind == k) for k in KINDS}
        text = scan_text(step.obs, self.prev_obs)
        err = self._err(step, text)
        if err is not None:
            self.streak = self.streak + 1 if err else 0
        self.errs = (self.errs + [err])[-5:]
        known = [e for e in self.errs if e is not None]
        key = action_key(step)
        self.consec = self.consec + 1 if key == self.last_key else 1
        sig = None
        if err:  # lỗi không có dòng khớp mẫu (vd. chỉ có exit code) → chữ ký theo exit code / kind
            code = _exit(step)
            sig = error_signature(text) or (f"exit:{code}" if code is not None else f"kind:{kind}")
        self.heads = (self.heads + [state_head(step)])[-10:]
        f.update(p_err=err, p_err_streak=self.streak, p_err_rate5=sum(known) / len(known) if known else None,
                 p_rep_cmd20=lp(self.keys.count(key)), p_rep_consec=self.consec,
                 p_rep_err20=None if err is None else lp(self.sigs.count(sig)) if err else 0.0,
                 p_cycle10=1 - len(set(self.heads)) / len(self.heads) if len(self.heads) >= 2 else None,
                 p_obs_len=lp(len(step.obs or "")), p_cmd_len=lp(len(action_text(step))))
        self.keys, self.sigs, self.last_key = (self.keys + [key])[-WIN:], (self.sigs + [sig])[-WIN:], key
        if step.obs:
            self.prev_obs = step.obs[-PREV_OBS_MAX:]
        ops = edit_ops(step)
        f.update(self._aedit(step, ops))
        f.update(self._atest(step, text))
        f.update(self._adherence(step, ops))
        return f
