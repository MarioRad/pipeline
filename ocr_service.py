import subprocess
from pathlib import Path

def run_ocr(input_path, output_dir=None):
    input_path = Path(input_path)

    # Si no se define carpeta de salida, usa la misma
    if output_dir:
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)
    else:
        output_dir = input_path.parent

    output_path = output_dir / f"{input_path.stem}_ocr.pdf"

    print(f"📄 OCR: {input_path}")
    print(f"📁 Output: {output_path}")

    cmd = [
        "ocrmypdf",
        "--optimize", "3",
        "--deskew",
        "--clean",
        "--skip-text",
        str(input_path),
        str(output_path)
    ]

    subprocess.run(cmd, check=True)

    return str(output_path)