import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).parent
CONTENT_FOLDERS = ("kamusi", "maktaba")


# Writes a content hash for every JSON file the apps sync.
def write_manifest():
    hashes = {
        path.relative_to(ROOT).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
        for folder in CONTENT_FOLDERS
        for path in sorted((ROOT / folder).glob("*.json"))
    }
    (ROOT / "manifest.json").write_text(json.dumps(hashes, indent=2) + "\n", encoding="utf-8")
    print(f"Hashed {len(hashes)} files.")


if __name__ == "__main__":
    write_manifest()
