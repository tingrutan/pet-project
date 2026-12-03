from pathlib import Path

# Resolve sample.txt relative to this script, not the current working directory
file_path = Path(__file__).parent / 'sample.txt'

with open(file_path) as file:
    content = file.read()

content_capitalised = content.upper()
print("File Content : ")
print(content_capitalised)
