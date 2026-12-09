from pathlib import Path


class CustomException(Exception):
    pass


def read_txt(file_name: str) -> str:
    path = Path(file_name)
    try:
        print("Reading file:")
        return path.read_text(encoding="utf-8")
    except FileNotFoundError as e:
        raise CustomException(f"Soubor neexistuje: {path}")
