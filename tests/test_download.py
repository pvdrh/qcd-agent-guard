import hashlib

from qcd.download import verify


def test_verify_lists_missing_and_corrupted_files(tmp_path):
    (tmp_path / "a.bin").write_bytes(b"alpha")
    (tmp_path / "sub").mkdir()
    (tmp_path / "sub" / "b.bin").write_bytes(b"tampered")
    sums = tmp_path / "sums.sha256"
    sums.write_text("".join(f"{hashlib.sha256(d).hexdigest()} *{p}\n" for p, d in [("a.bin", b"alpha"), ("sub/b.bin", b"beta"), ("c.bin", b"gamma")]))
    assert verify(tmp_path, sums) == ["sub/b.bin", "c.bin"]


def test_main_redownloads_bad_files_with_force_and_exits_0(tmp_path, monkeypatch):
    import huggingface_hub

    from qcd import download

    (tmp_path / "a.bin").write_bytes(b"tampered")
    sums = tmp_path / "sums.sha256"
    sums.write_text(f"{hashlib.sha256(b'alpha').hexdigest()} *a.bin\n")
    calls = []

    def fake_download(repo_id, filename, repo_type, revision, local_dir, force_download=False):
        calls.append((filename, revision, force_download))
        (tmp_path / filename).write_bytes(b"alpha")

    monkeypatch.setattr(download, "CHECKSUMS", str(sums))
    monkeypatch.setattr(huggingface_hub, "hf_hub_download", fake_download)
    try:
        download.main(str(tmp_path))
    except SystemExit as e:
        assert e.code == 0
    assert calls == [("a.bin", download.REVISION, True)]
