import os

project_dir = "."  # Корінь проєкту
error_files = []

for root, dirs, files in os.walk(project_dir):
    for file in files:
        if file.endswith(".py"):
            path = os.path.join(root, file)
            try:
                with open(path, encoding="utf-8") as f:
                    f.read()
            except UnicodeDecodeError as e:
                error_files.append((path, str(e)))

if error_files:
    print("❌ Знайдено файли з неправильним кодуванням:")
    for path, error in error_files:
        print(f"  {path}\n    ↳ {error}")
else:
    print("✅ Усі .py файли мають правильне кодування (UTF-8)")