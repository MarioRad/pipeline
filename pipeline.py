import os
import shutil

from config import *
from ocr_service import run_ocr
from pdf_service import extract_text, create_pdf
from translate_service import load_translation, translate_text
from categorize_service import categorize

translator = load_translation(LANG_FROM, LANG_TO)


def process_pdf(file_path):
    current_path = file_path

    try:
        filename = os.path.basename(file_path)

        processing_file = os.path.join(PROCESS_PATH, filename)
        shutil.move(current_path, processing_file)

        current_path = processing_file

        # OCR
        ocr_file = run_ocr(current_path)
        current_path = ocr_file

        # texto
        text = extract_text(current_path)

        if not text.strip():
            raise Exception("No se pudo extraer texto")

        # traducción
        translated = translate_text(text, translator)

        # categoría
        category = categorize(translated)

        category_path = os.path.join(OUTPUT_PATH, category)
        os.makedirs(category_path, exist_ok=True)

        output_file = os.path.join(category_path, filename)

        create_pdf(translated, output_file)

        print(f"OK → {output_file}")

    except Exception as e:
        print(f"ERROR: {e}")

        if os.path.exists(current_path):
            error_file = os.path.join(ERROR_PATH, filename)
            shutil.move(current_path, error_file)
            

def run_pipeline():
    for root, _, files in os.walk(INPUT_PATH):
        for file in files:
            if file.endswith(".pdf"):
                process_pdf(os.path.join(root, file))


if __name__ == "__main__":
    run_pipeline()