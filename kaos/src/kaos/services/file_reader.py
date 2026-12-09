from pathlib import Path
from pypdf import PdfReader


class CustomException(Exception):
    """neviiiim"""



def read_pdf(file_name: str) -> list:
    path = Path(file_name)
    try:
        reader = PdfReader(path)
        pagesCount = len(reader.pages)
        text_on_page_by_index = []

        for i in range(pagesCount):
            page = reader.pages[i]
            text_on_page_by_index.append(page.extract_text())

        print("Reading file:")
        return text_on_page_by_index
            
    except FileNotFoundError as e:
        raise FileNotFoundError(f"Soubor neexistuje: {path}")



def read_txt(file_name: str) -> str:
    path = Path(file_name)
    try:
        print("Reading file:")
        return path.read_text(encoding="utf-8")
    except FileNotFoundError as e:
        raise FileNotFoundError(f"Soubor neexistuje: {path}")

