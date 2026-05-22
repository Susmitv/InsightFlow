import pdfplumber

def pdftotext(pdf_path):
    try:
        combinedtext = []
        T_pages = 0
        with pdfplumber.open(pdf_path) as pdf:
            T_pages = len(pdf.pages)
            for page in pdf.pages:
                extracted = page.extract_text()
                if extracted:
                    combinedtext.append(extracted.strip())

        Final = "\n".join(combinedtext)
        Small = len(Final.strip()) < 50
        response = {
            "text": Final,
            "pages": T_pages,
            "ocr_needed": Small
        }
        if Small:   #warning for the small text pdfs
            response["warning"] = "Small Text Found in pdf"

        return response

    except Exception as error:
        return {
            "text": "",
            "pages": 0,
            "ocr_needed": True,
            "error": str(error)
        }