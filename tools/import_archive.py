"""Preserve an additional original ZIP without replacing existing files or promoting a route."""
import argparse
import hashlib
from pathlib import Path, PurePosixPath
import shutil
import zipfile


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("archive", type=Path)
    args = parser.parse_args()
    src = args.archive.resolve(strict=True)
    root = Path(__file__).resolve().parents[1] / "historical" / "imports"
    digest = hashlib.sha256(src.read_bytes()).hexdigest()
    dest = root / (src.stem + "-" + digest[:12])
    with zipfile.ZipFile(src) as z:
        names = set()
        for entry in z.infolist():
            path = PurePosixPath(entry.filename)
            if path.is_absolute() or ".." in path.parts or "\\" in entry.filename or entry.filename in names or (entry.external_attr >> 16) & 0o170000 == 0o120000:
                raise ValueError("unsafe or duplicate archive member")
            names.add(entry.filename)
        if z.testzip() is not None:
            raise ValueError("archive integrity failure")
        dest.mkdir(parents=True, exist_ok=False)
        shutil.copy2(src, dest / src.name)
        z.extractall(dest / "snapshot")
    (dest / "SHA256.txt").write_text(digest + "  " + src.name + "\n")
    print(dest)

if __name__ == "__main__":
    main()
