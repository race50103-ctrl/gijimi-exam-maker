"""Create offline, reproducible distributions from an explicit list of public files."""
from pathlib import Path
from hashlib import sha256
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
NAME = "gijimi-exam-kit"
VERSION = "1.1.0"
OUT = ROOT / "downloads" / ("v" + VERSION)
PLATFORMS = ("chatgpt", "claude", "gemini", "codex")


def package(platform):
    if platform not in PLATFORMS:
        raise ValueError(platform)
    src = ROOT / NAME
    members = {
        "SKILL.md": src / "SKILL.md",
        "LICENSE.txt": src / "LICENSE",
        "requirements.txt": ROOT / "requirements.txt",
        "scripts/diagnose.py": src / "scripts/diagnose.py",
        "scripts/paper.py": src / "scripts/paper.py",
        "scripts/formula.py": src / "scripts/formula.py",
    }
    if platform == "codex":
        members["agents/openai.yaml"] = src / "agents/openai.yaml"
    prefix = "" if platform == "gemini" else NAME + "/"
    path = OUT / f"{NAME}-{platform}.zip"
    with ZipFile(path, "w") as archive:
        for rel, source in sorted(members.items()):
            if source.is_symlink() or not source.resolve().is_relative_to(ROOT):
                raise ValueError(source)
            info = ZipInfo(prefix + rel, date_time=(2026, 12, 26, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, source.read_bytes(), compress_type=ZIP_DEFLATED)
    return path


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    paths = [package(p) for p in PLATFORMS]
    digest = "".join(f"{sha256(path.read_bytes()).hexdigest()}  {path.name}\n" for path in paths)
    (OUT / "SHA256SUMS.txt").write_bytes(digest.encode())
    print(digest, end="")
