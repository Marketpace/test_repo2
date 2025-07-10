import xml.etree.ElementTree as ET


print("Hello")
def test_xml_fields_not_empty():
    tree = ET.parse("C:/Users/hbilo/Downloads/e_invoice_401.xml")  # ← тут вкажеш свій шлях до XML
    root = tree.getroot()

print("Hello")
def print_xml_structure(file_path):
    tree = ET.parse(file_path)
    root = tree.getroot()

    def print_element(elem, level=0):
        indent = "    " * level
        text = elem.text.strip() if elem.text and elem.text.strip() else ""
        print(f"{indent}<{elem.tag}>: {text}")
        for child in elem:
            print_element(child, level + 1)

    print_element(root)

# Запуск друку
print_xml_structure("C:/Users/hbilo/Downloads/e_invoice_401.xml")


