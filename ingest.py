
import fitz
import re



def fixed_chunks(text, chunk_size=300, overlap=50):
    chunks = []

    start = 0

    while start < len(text):
        end = start + chunk_size

        chunk = text[start:end]
        chunks.append(chunk)

        start += chunk_size - overlap

    return chunks

def sentence_chunks(text):
    sentences = re.split(r'(?<=[.!?])\s+', text)
    return sentences


def ingest (data, chunk_type, chunk_size=300, overlap=50):

    doc = fitz.open(data)

    text = ""

    for page_num in range(len(doc)):
        page = doc[page_num]
        text += page.get_text()

    if (chunk_type == "fixed"):
        chunks = fixed_chunks(text, chunk_size, overlap)
    else:
        chunks = sentence_chunks(text)
    
    return chunks



