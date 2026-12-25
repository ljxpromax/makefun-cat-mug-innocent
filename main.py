import os

MAX_BYTES = 1024 * 1024


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "cat.jpg")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.png")
    with open(source, "rb") as src:
        data = src.read()
    if not data.startswith(b"\xff\xd8\xff"):
        raise ValueError("cat.jpg is not a JPEG image")
    if len(data) >= MAX_BYTES:
        raise ValueError("entry image must stay under 1 MiB")
    with open(target, "wb") as dst:
        dst.write(data)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
