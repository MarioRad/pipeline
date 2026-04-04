from config import *
import time
import os
from translate_service import translate_pdf

processed = set()

while True:
    for file in os.listdir(INPUT_PATH):
        if file.endswith(".pdf") and file not in processed:
            inputf_path = os.path.join(INPUT_PATH, file)
            outputf_path = os.path.join(OUTPUT_PATH, file)

            try:
                translate_pdf(inputf_path, outputf_path)
                processed.add(file)
            except Exception as e:
                print("❌ Error:", e)

    time.sleep(30)