import pdfplumber
from pathlib import Path



def get_pdf_text(path: Path) -> str:

    with pdfplumber.open(path) as pdf:
        all_text = []

        for page in pdf.pages:
            text = page.extract_text()
            if text:
                all_text.append(text)


    result = "\n".join(all_text)
    return result.strip()

def test_pdf_matches_etalon():

    expected_path = Path("expected/invoice_bg_sample.pdf")
    actual_path = Path("actual/invoice_bg_sample.pdf")
    expected_text = get_pdf_text(expected_path)
    actual_text = get_pdf_text(actual_path)


    assert actual_text == expected_text, "❌ PDF-файли не збігаються!"