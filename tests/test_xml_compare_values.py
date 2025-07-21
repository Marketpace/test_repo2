import xml.etree.ElementTree as ET
import pytest

def get_all_values(xml_path):
    tree = ET.parse(xml_path)
    root = tree.getroot()
    values = []

    for elem in root.iter():
        text = (elem.text or "").strip()
        if text:
            values.append(text)

    return values

@pytest.mark.parametrize("test_file", ["C:/Users/hbilo/Downloads/e_invoice_397.xml"])  # змінюй шлях
def test_xml_values_match_etalon(test_file):
    etalon_file = "C:/Users/hbilo/Downloads/e_invoice_401.xml"

    base_values = get_all_values(etalon_file)
    test_values = get_all_values(test_file)

    errors = []
    for expected, actual in zip(base_values, test_values):
        if expected != actual:
            errors.append(f"⚠️ Очікували: '{expected}' ≠ Отримали: '{actual}'")

    if len(test_values) != len(base_values):
        errors.append(f"❌ Кількість значень не співпадає: {len(base_values)} ≠ {len(test_values)}")

    assert not errors, "\n".join(errors)