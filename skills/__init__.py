from pathlib import Path

SKILLS_DIR = Path(__file__).resolve().parent


def load_skill(name: str) -> str:
    """Load a markdown skill/guideline file from the skills folder."""
    path = SKILLS_DIR / f"{name}.md"
    if path.exists():
        return path.read_text(encoding="utf-8").strip()
    return ""
