import argparse
import sys


from .services import file_reader as fr
from .services import lang_det as ld


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "-f", "--file", required=True, help="Path to the text file to read"
    )
    args = parser.parse_args()

    print("Hello from kaos!", args.file)

    try:
        text = fr.read_txt(args.file)
        print(text)
        print(ld.detect(text))
    except fr.CustomException as e:
        print(e)

