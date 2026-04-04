import os

BASE_PATH = "/home/mario/Descargas/libros/"

INPUT_PATH = os.path.join(BASE_PATH, "Original")
PROCESS_PATH = os.path.join(BASE_PATH, "Procesando")
OUTPUT_PATH = os.path.join(BASE_PATH, "Traducidos")
ERROR_PATH = os.path.join(BASE_PATH, "Error")

LANG_FROM = "en"
LANG_TO = "es"