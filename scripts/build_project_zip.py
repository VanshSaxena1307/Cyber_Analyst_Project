"""Package a clean project copy, including the generated submission PDF."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "Authentication-Failure-and-Account-Lockout-Event-Analysis.zip"
EXCLUDED_DIRS = {".git", ".venv", ".pytest_cache", "__pycache__", "tmp"}
EXCLUDED_TOP = {ARCHIVE.name}

with ZipFile(ARCHIVE.with_suffix(".zip.new"), "w", ZIP_DEFLATED) as zf:
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file():
            continue
        relative = path.relative_to(ROOT)
        if path.name == ARCHIVE.name + ".new":
            continue
        if relative.parts[0] in EXCLUDED_DIRS | EXCLUDED_TOP:
            continue
        if any(part in EXCLUDED_DIRS for part in relative.parts):
            continue
        if relative.parts[0] == "reports" and path.name != ".gitkeep":
            continue
        if relative.suffix == ".pyc":
            continue
        zf.write(path, relative.as_posix())

ARCHIVE.with_suffix(".zip.new").replace(ARCHIVE)
print(ARCHIVE)
