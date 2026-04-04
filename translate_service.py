import argostranslate.translate
from argostranslatefiles import argostranslatefiles

def load_translation(from_code="en", to_code="es"):
    langs = argostranslate.translate.get_installed_languages()
    from_lang = next(l for l in langs if l.code == from_code)
    to_lang = next(l for l in langs if l.code == to_code)

    return from_lang.get_translation(to_lang)

def translate_text(text, translator, chunk_size=1000):
    chunks = [text[i:i+chunk_size] for i in range(0, len(text), chunk_size)]

    translated_chunks = []

    for i, chunk in enumerate(chunks):
        print(f"Traduciendo bloque {i+1}/{len(chunks)}")
        translated_chunks.append(translator.translate(chunk))

    return "\n".join(translated_chunks)

def translate_pdf(input_path, output_path):
    translation = load_translation()

    print(f"📄 Traduciendo: {input_path}")

    argostranslatefiles.translate_file(
        input_path,
        output_path,
        translation
    )

    print(f"✅ Guardado en: {output_path}")