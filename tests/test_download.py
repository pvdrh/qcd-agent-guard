import hashlib

from qcd.download import verify


def test_verify_lists_missing_and_corrupted_files(tmp_path):
    (tmp_path / "a.bin").write_bytes(b"alpha")
    (tmp_path / "sub").mkdir()
    (tmp_path / "sub" / "b.bin").write_bytes(b"tampered")
    sums = tmp_path / "sums.sha256"
    sums.write_text("".join(f"{hashlib.sha256(d).hexdigest()} *{p}\n" for p, d in [("a.bin", b"alpha"), ("sub/b.bin", b"beta"), ("c.bin", b"gamma")]))
    assert verify(tmp_path, sums) == ["sub/b.bin", "c.bin"]
