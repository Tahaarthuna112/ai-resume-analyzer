import pdfplumber

async def extract_text_from_pdf(file) -> str:
    text = ""

    # 🔴 CRITICAL FIX
    file.seek(0)

    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + " "

    return text
