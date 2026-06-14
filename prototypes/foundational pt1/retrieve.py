# retrieve.py

with open("notes.txt", "r") as f:
    text = f.read()

question = input("Ask a question: ")

for line in text.split("\n"):
    if any(word.lower() in line.lower()
           for word in question.split()):
        print(line)