"""Check that an Android package runs on devices with 16 KB memory pages.

Google Play requires this. Every loadable segment of a 64-bit native library must be
aligned to at least 16 KB, including the Python extension modules that
python-for-android hides in an archive named libpybundle.so.

Usage: python tools/check_page_size.py app.apk [app.aab ...]
"""

import io
import struct
import sys
import tarfile
import zipfile
from collections.abc import Iterator

PAGE_SIZE = 16 * 1024
ABIS_64_BIT = ("arm64-v8a", "x86_64")
PT_LOAD = 1


def segment_alignment(library: bytes) -> int:
    """Smallest alignment of the loadable segments in a 64-bit little-endian ELF file."""
    (offset,) = struct.unpack_from("<Q", library, 0x20)
    size, count = struct.unpack_from("<HH", library, 0x36)
    headers = [offset + i * size for i in range(count)]
    return min(
        struct.unpack_from("<Q", library, header + 0x30)[0]
        for header in headers
        if struct.unpack_from("<I", library, header)[0] == PT_LOAD
    )


def native_libraries(package: str) -> Iterator[tuple[str, bytes]]:
    """Yield the name and content of each 64-bit library in an APK or AAB."""
    with zipfile.ZipFile(package) as archive:
        for name in archive.namelist():
            if not name.endswith(".so") or not any(f"lib/{abi}/" in name for abi in ABIS_64_BIT):
                continue
            content = archive.read(name)
            if content.startswith(b"\x7fELF"):
                yield name, content
            elif name.endswith("libpybundle.so"):
                with tarfile.open(fileobj=io.BytesIO(content)) as bundle:
                    for member in bundle:
                        if member.isfile() and member.name.endswith(".so"):
                            yield f"{name}:{member.name}", bundle.extractfile(member).read()


def main(packages: list[str]) -> int:
    if not packages:
        print(__doc__)
        return 2
    failed = False
    for package in packages:
        libraries = dict(native_libraries(package))
        misaligned = [n for n, lib in libraries.items() if segment_alignment(lib) < PAGE_SIZE]
        print(f"{package}: {len(libraries)} 64-bit libraries, {len(misaligned)} misaligned")
        print("".join(f"  {name}\n" for name in misaligned), end="")
        failed |= bool(misaligned) or not libraries
    return int(failed)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
