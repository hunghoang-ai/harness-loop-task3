# asciiart

Convert images to ASCII art.

## Usage

Run without arguments to interactively pick an image via a native file-picker dialog:

```bash
uv run asciiart
```

Or pass a path directly, with an optional `--width`:

```bash
uv run asciiart path/to/image.png --width 100
```

You can also run it as a module:

```bash
uv run python -m asciiart.cli path/to/image.png
```

## Docker

Build the image:

```bash
docker build -t asciiart .
```

Run it (converts a bundled sample image and prints the ASCII art):

```bash
docker run --rm asciiart
```

To convert your own image, mount it into the container and pass its path as the command:

```bash
docker run --rm -v "$(pwd)/image.png:/data/image.png" asciiart /data/image.png
```
