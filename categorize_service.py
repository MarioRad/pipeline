def categorize(text):
    text = text.lower()

    if "python" in text:
        return "Programacion"
    elif "circuit" in text or "electron" in text:
        return "Electronica"
    elif "novel" in text or "story" in text:
        return "Novelas"
    else:
        return "General"