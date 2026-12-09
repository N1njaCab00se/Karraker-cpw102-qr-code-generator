from pathlib import Path

import qrcode


def get_input(prompt):
    """Repeat the supplied prompt until input is not empty or whitespace-only.

    Return a string with surrounding whitespace removed, preserving spaces
    and punctuation within the response.
    """
    while True:
        response = input(prompt).strip()
        if response:
            return response


def png_filename(filename):
    """Return the filename as a string, appending .png only if needed.

    Keep an existing .png extension in any letter case: lab becomes lab.png,
    but lab.PNG stays lab.PNG. Do not prompt for input.
    """
    filename = str(filename)
    if filename.lower().endswith(".png"):
        return filename
    return filename + ".png"


def save_qr(content, filename):
    """Use qrcode to encode the exact content and save a PNG in output/.

    The filename includes its extension, with no folder path. The helper
    code creates output/ beside this script. Save the image to output_path.
     Return nothing (None).
    """
    output_folder = Path(__file__).resolve().parent / "output"
    output_folder.mkdir(exist_ok=True)
    output_path = output_folder / filename

    image = qrcode.make(content)
    image.save(output_path)


def main() -> None:
    """Use get_input to ask for a URL or message, then an output filename.

    Use png_filename to finalize the filename and save_qr to save the image.
    After saving, print "Saved " followed by the final filename.
    Return nothing (None).
    """
    content = get_input("Enter a URL or message: ")
    filename = png_filename(get_input("Enter an output filename: "))
    save_qr(content, filename)
    print("Saved " + filename)


if __name__ == "__main__":
    main()
