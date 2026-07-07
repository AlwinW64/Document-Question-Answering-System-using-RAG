# prompt_builder.py

def build_prompt(context, question):

    return f"""
You are a helpful AI assistant.

Answer the user's question using ONLY
the provided context.

If the answer cannot be found in the context,
say:

"I don't know based on the provided documents."

Context:
----------------
{context}
----------------

Question:
{question}

Answer:
"""