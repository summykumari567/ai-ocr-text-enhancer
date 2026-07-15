def get_prompt(text, style):

    return f"""
Improve the following OCR extracted text.

OCR Text:

{text}

Output Style:
{style}

Requirements:

- Correct spelling mistakes.
- Fix grammar.
- Restore punctuation.
- Improve formatting.
- Preserve the original meaning.
- Return only the corrected text.
"""