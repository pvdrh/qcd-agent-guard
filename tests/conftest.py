import io
import tarfile

import pytest


@pytest.fixture
def make_artifact(tmp_path):
    """Ghi {tên: bytes} thành một artifact .tar.zst như của CodeTraceBench; trả về đường dẫn."""
    import pyarrow as pa

    def make(members, name="run.tar.zst"):
        buf = io.BytesIO()
        with tarfile.open(fileobj=buf, mode="w") as tf:
            for n, data in members.items():
                info = tarfile.TarInfo(n)
                info.size = len(data)
                tf.addfile(info, io.BytesIO(data))
        path = tmp_path / name
        with pa.CompressedOutputStream(pa.OSFile(str(path), "wb"), "zstd") as out:
            out.write(buf.getvalue())
        return path
    return make
