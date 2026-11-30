from pathlib import Path


def read_txt(file_name: str) -> str:
    txtPath = Path(__file__).parent.parent / "txt_files" / file_name
    return txtPath.read_text(encoding="utf-8")