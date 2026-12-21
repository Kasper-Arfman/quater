import io
import struct
import tarfile
import zipfile

import pytest

from tools.check_page_size import main


def elf(alignment):
    """A minimal ELF file: a header followed by one loadable segment."""
    header = bytearray(64)
    header[:4] = b"\x7fELF"
    struct.pack_into("<Q", header, 0x20, 64)
    struct.pack_into("<HH", header, 0x36, 56, 1)
    return bytes(header) + struct.pack("<IIQQQQQQ", 1, 0, 0, 0, 0, 0, 0, alignment)


def bundle(library):
    buffer = io.BytesIO()
    with tarfile.open(fileobj=buffer, mode="w:gz") as archive:
        member = tarfile.TarInfo("_python_bundle/modules/math.so")
        member.size = len(library)
        archive.addfile(member, io.BytesIO(library))
    return buffer.getvalue()


@pytest.mark.parametrize(
    ("files", "exit_code"),
    [
        ({"lib/arm64-v8a/a.so": elf(0x4000)}, 0),
        ({"base/lib/arm64-v8a/a.so": elf(0x1000)}, 1),
        ({"lib/arm64-v8a/a.so": elf(0x4000), "lib/armeabi-v7a/a.so": b"32-bit"}, 0),
        ({"lib/arm64-v8a/libpybundle.so": bundle(elf(0x4000))}, 0),
        ({"lib/arm64-v8a/libpybundle.so": bundle(elf(0x1000))}, 1),
        ({"classes.dex": b""}, 1),
    ],
)
def test_detects_misaligned_libraries(tmp_path, files, exit_code):
    package = tmp_path / "app.apk"
    with zipfile.ZipFile(package, "w") as archive:
        for name, content in files.items():
            archive.writestr(name, content)
    assert main([str(package)]) == exit_code
