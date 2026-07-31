from pypdf import PdfReader


def read_pdf(path):

    reader = PdfReader(path)

    text = ""

    for page in reader.pages:

        extracted = page.extract_text()

        if extracted:

            text += extracted + "\n"

    return text


def count_words(text):

    return len(text.split())


def count_characters(text):

    return len(text)


def search_keyword(text, keyword):

    return keyword.lower() in text.lower()


if __name__ == "__main__":

    pdf = read_pdf("sample.pdf")

    print(pdf)

    print("Words :", count_words(pdf))

    print("Characters :", count_characters(pdf))

    print("Python Found :", search_keyword(pdf, "Python"))