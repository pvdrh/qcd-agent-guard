"""Tải CodeTraceBench đúng revision đã ghim và kiểm sha256 theo data/codetracebench.sha256 (P1, DoD-6, A17).

Chạy từ gốc repo:
  python -I -X utf8 qcd/download.py data/raw/codetracebench                    # tải file thiếu/sai rồi kiểm lại
  python -I -X utf8 qcd/download.py data/raw/codetracebench --write-checksums  # một lần: đối chiếu file đã có với metadata HF, ghi checksum
"""
import hashlib
import os
import sys

REPO_ID = "NJU-LINK/CodeTraceBench"
REVISION = "aa213b84ffb6690fc37ca15766d6ca174ec36d4d"
CHECKSUMS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "codetracebench.sha256")
ROOT_FILES = ["README.md", "bench_manifest.full.parquet", "bench_manifest.verified.parquet", "bench_manifest.parquet", "bench_manifest_full_report.json",
              "bench_manifest_verified_report.json", "bench_manifest_report.json", "backfill_swe_difficulty_report.json", "fill_swe_fields_report.json",
              "normalize_layout_report.json", "pack_artifacts_report.json"]  # = 11 file gốc trong docs/2026-10-20-p0-probe/checksums_manifest.sha256


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def read_checksums(path):
    """Dòng kiểu sha256sum: `<hex> *<đường dẫn>`."""
    return [(line.split(maxsplit=1)[1].lstrip("*"), line.split(maxsplit=1)[0]) for line in open(path, encoding="utf-8").read().splitlines() if line.strip()]


def verify(root, checksums):
    """Các file thiếu hoặc sai sha256, theo thứ tự trong file checksum."""
    return [p for p, h in read_checksums(checksums) if not os.path.isfile(os.path.join(root, p)) or sha256(os.path.join(root, p)) != h]


def write_checksums(root):
    """Đối chiếu từng file đã tải với metadata của HF ở REVISION (sha256 của LFS, hoặc git blob sha1), rồi ghi sha256."""
    import pyarrow.parquet as pq
    from huggingface_hub import HfApi

    api = HfApi()
    meta = {f.path: f for f in api.list_repo_tree(REPO_ID, repo_type="dataset", revision=REVISION, expand=True)}
    meta.update({f.path: f for f in api.list_repo_tree(REPO_ID, path_in_repo="bench_artifacts/full", repo_type="dataset", revision=REVISION, expand=True)})
    arts = [p for p in pq.read_table(os.path.join(root, "bench_manifest.full.parquet")).column("artifact_path").to_pylist() if p]
    lines = []
    for p in ROOT_FILES + sorted(arts):
        data = open(os.path.join(root, p), "rb").read()
        f = meta[p]
        ok = f.lfs.sha256 == hashlib.sha256(data).hexdigest() if f.lfs else f.blob_id == hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()
        if not ok:
            raise SystemExit(f"{p}: không khớp metadata HF ở {REVISION}")
        lines.append(f"{hashlib.sha256(data).hexdigest()} *{p}\n")
    open(CHECKSUMS, "w", encoding="utf-8", newline="\n").writelines(lines)
    print(f"{len(lines)} file khớp metadata HF; đã ghi {CHECKSUMS}")


def main(root):
    from huggingface_hub import hf_hub_download

    for p in verify(root, CHECKSUMS):
        hf_hub_download(REPO_ID, p, repo_type="dataset", revision=REVISION, local_dir=root, force_download=True)  # không force thì trả lại bản hỏng đã có
    bad = verify(root, CHECKSUMS)
    print(f"{len(read_checksums(CHECKSUMS)) - len(bad)} file đúng checksum, {len(bad)} sai: {bad[:5]}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    write_checksums(sys.argv[1]) if "--write-checksums" in sys.argv else main(sys.argv[1])
