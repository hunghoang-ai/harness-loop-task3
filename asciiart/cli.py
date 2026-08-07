import argparse
import sys
import tkinter.filedialog

from asciiart.converter import image_to_ascii

IMAGE_FILETYPES = [("Image files", "*.png *.jpg *.jpeg *.bmp *.gif")]


def _default_dialog():
    return tkinter.filedialog.askopenfilename(filetypes=IMAGE_FILETYPES)


def choose_image_path(dialog=None):
    if dialog is None:
        dialog = _default_dialog
    return dialog() or None


def main(argv=None, dialog=None):
    if argv is None:
        argv = sys.argv[1:]

    parser = argparse.ArgumentParser(description="Convert an image to ASCII art.")
    parser.add_argument("path", nargs="?", default=None, help="Path to the image file")
    parser.add_argument("--width", type=int, default=80, help="Output width in characters")
    args = parser.parse_args(argv)

    path = args.path
    if path is None:
        path = choose_image_path(dialog=dialog)

    if path is None:
        print("No image selected.", file=sys.stderr)
        return 1

    try:
        art = image_to_ascii(path, width=args.width)
    except FileNotFoundError:
        print(f"Image file not found: {path}", file=sys.stderr)
        return 1

    print(art)
    return 0


if __name__ == "__main__":
    sys.exit(main())
