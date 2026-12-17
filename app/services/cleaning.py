"""Look at what comes out first: Arabic PDFs come out with odd forms and hidden marks."""
import re
import unicodedata

# zero-width chars, BiDi marks/embeddings/isolates, BOM, soft hyphen, Arabic tatweel
HIDDEN = re.compile("[​-‏‪-‮⁦-⁩﻿­ـ]")


def clean_text(text: str) -> str:
    text = unicodedata.normalize("NFKC", text)  # presentation forms -> normal letters
    text = HIDDEN.sub("", text)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()
