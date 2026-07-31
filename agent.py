from tools import (
    read_pdf,
    count_words,
    count_characters,
    search_keyword
)

from llm import ask_llm


pdf_path = input("Enter PDF path : ")

text = read_pdf(pdf_path)

print()

query = input("Ask something about the PDF : ")

query_lower = query.lower()


if "word count" in query_lower:

    print(count_words(text))


elif "character count" in query_lower:

    print(count_characters(text))


elif "keyword" in query_lower:

    keyword = input("Enter keyword : ")

    print(search_keyword(text, keyword))


else:

    prompt = f"""
You are an expert document analyst.

Document

{text}

Question

{query}

Answer clearly.
"""

    answer = ask_llm(prompt)

    print("\nAnswer\n")

    print(answer)