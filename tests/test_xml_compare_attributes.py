import xml.etree.ElementTree as ET
import pytest

def get_attributes(file_path):
    tree = ET.parse(file_path)
    root = tree.getroot()

    result = {}
    for elem in root.iter():
        path = elem.tag
        result[path] = elem.attrib
    return result

@pytest.mark.parametrize("new_file", ["C:/Users/hbilo/Downloads/e_invoice_402.xml"])
def test_xml_attributes_only(new_file):
    template_file = "C:/Users/hbilo/Downloads/e_invoice_401.xml"

    expected_attrs = get_attributes(template_file)
    actual_attrs = get_attributes(new_file)

    errors = []
    for tag in expected_attrs:
        if tag not in actual_attrs:
            errors.append(f"❌ Тег '{tag}' відсутній")
            continue
        for key, value in expected_attrs[tag].items():
            if actual_attrs[tag].get(key) != value:
                errors.append(f"❌ Атрибут '{key}' у '{tag}': очікували '{value}', отримали '{actual_attrs[tag].get(key)}'")

    assert not errors, "\n".join(errors)