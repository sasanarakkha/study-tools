"""One-time fix: remove inline Google Docs URLs from sbs-per-ex.md link targets."""
import re

file_path = "docs/6-pali-class/sbs-per-ex.md"

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Pattern matches [text](url) where url starts with the specified google docs prefix
pattern = r'(\[.*?\])\(https://docs\.google\.com/document/d/[^\s\)]+?\)'
new_content = re.sub(pattern, r'\1()', content)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(new_content)

print(f"Updated {file_path}")
