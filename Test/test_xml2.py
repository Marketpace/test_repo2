import xml.etree.ElementTree as ET

def print_xml_structure(file_path):
    tree = ET.parse(file_path)
    root = tree.getroot()

    def recurse(element, indent=0):
        print("  " * indent + f"<{element.tag}>: {element.text.strip() if element.text else ''}")
        for child in element:
            recurse(child, indent + 1)

    recurse(root)

if __name__ == "__main__":
    print("Hello")  # Перевірка
    print_xml_structure("C:/Users/hbilo/Downloads/e_invoice_401.xml")