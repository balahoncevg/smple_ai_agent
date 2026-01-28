"""Tools for the agent."""
from pathlib import Path


BASE_DIR = Path(".").resolve()


def read_file(path: str):
    """
    Read the file from a related path.
    """
    file_path = (BASE_DIR / path).resolve()

    if not file_path.exists():
        return f"There's no such file: {path}"
    if not file_path.is_file():
        return f"This isn't a file: {path}"
    if BASE_DIR not in file_path.parents:
        return "Access denied"

    return file_path.read_text(
        encoding="utf-8", errors="ignore"
    )


def list_files(path: str = "."):
    """
    Show files in the directory.
    """
    dir_path = (BASE_DIR / path).resolve()

    if not dir_path.exists() or not dir_path.is_dir():
        return "No such directory"

    return "\n".join(
        p.name for p in dir_path.iterdir()
    )
