import os
import argostranslate.translate
from pdf_service import extract_text
import argostranslatefiles
from argostranslatefiles import argostranslatefiles


langs = argostranslate.translate.get_installed_languages()

print("\nIDIOMAS Y TRADUCCIONES:")
for l in langs:
    print(l.code, "→", [t.to_lang.code for t in l.translations_to])

from_lang = next((l for l in langs if l.code == "en"), None)
to_lang = next((l for l in langs if l.code == "es"), None)

if not from_lang or not to_lang:
    print("ERROR: idiomas no encontrados")
else:
    translation = from_lang.get_translation(to_lang)
    print("Translation object:", translation)

    if translation:
        translation = from_lang.get_translation(to_lang)

        text = extract_text("/home/mario/Descargas/libros/Error/Vocabulary_20260202_190949_0000.pdf")

        translated = translation.translate(text)

        print("\nResultado:")
        print(translated)
    else:
        print("ERROR: no hay traducción disponible")

    underlying_translation = from_lang.get_translation(to_lang)

    argostranslatefiles.translate_file(underlying_translation, os.path.abspath("/home/mario/Descargas/libros/Error/setup-a-router-firewall-with-vlans-in-openwrt.pdf"))

""" translation = from_lang.get_translation(to_lang)

text = extract_text("/home/mario/Descargas/libros/Error/Vocabulary_20260202_190949_0000.pdf")

translated = translation.translate(text)

print("\nResultado:")
print(translated) """