import xml.etree.ElementTree as ET
import pytest
import os

# звіряє структуру xml ново скаченого зі старим скачаним

def collect_tags(elem, found=None):
    if found is None:
        found = set()
    found.add(elem.tag.split('}')[-1])  # видаляємо namespace
    for child in elem:
        collect_tags(child, found)
    return found


def extract_tags_from_file(xml_path):
    tree = ET.parse(xml_path)
    root = tree.getroot()
    return collect_tags(root)


@pytest.mark.parametrize("test_file", ["C:/Users/hbilo/Downloads/e_invoice_402.xml"])  # заміни на свій новий xml
def test_xml_structure_matches_template(test_file):
    base_file = "C:/Users/hbilo/Downloads/e_invoice_401.xml"  # твій еталонний xml

    base_tags = extract_tags_from_file(base_file)
    test_tags = extract_tags_from_file(test_file)

    missing_tags = base_tags - test_tags
    extra_tags = test_tags - base_tags

    errors = []
    if missing_tags:
        errors.append(f"❌ Відсутні теги: {sorted(missing_tags)}")
    if extra_tags:
        errors.append(f"⚠️ Зайві теги: {sorted(extra_tags)}")

    assert not errors, "\n".join(errors)

