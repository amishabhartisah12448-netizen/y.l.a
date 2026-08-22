import re
from pypdf import PdfReader

reader = PdfReader("data/constitution/Constitution-of-India.pdf")
full_text = ""
for page in reader.pages:
    full_text += (page.extract_text() or "") + "\n"

print(f"Total characters extracted: {len(full_text)}")
print("\n--- First 1500 characters (raw, to see actual formatting) ---\n")
print(repr(full_text[:1500]))  # repr() shows \n explicitly so we can see if line breaks survived

SECTION_PATTERN = re.compile(r'(?:^|\n)\s*(\d{1,3}[A-Z]{0,2})\.\s+(?=[A-Z])', re.MULTILINE)
matches = list(SECTION_PATTERN.finditer(full_text))
print(f"\n\nRegex matches found: {len(matches)}")
for m in matches[:10]:
    print(f"  '{m.group(0).strip()}' at position {m.start()}")