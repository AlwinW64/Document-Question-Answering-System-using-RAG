import fitz
from chunking_demo import chunk_text

doc = fitz.open("prototypes/pdf_testing/sample_pdf2.pdf")

text = ""

for page_num in range(len(doc)):
    page = doc[page_num]
    #text = page.get_text()
    text += page.get_text()

    #print(f"\n--- PAGE {page_num+1} ---")
    #print(text)

#print(text)


chunks = chunk_text(text)

for i, chunk in enumerate(chunks):
    print(f"\nChunk {i+1}")
    #print(chunk)


import re

sentences = re.split(r'(?<=[.!?])\s+', text)

for s in sentences:
    print(s)