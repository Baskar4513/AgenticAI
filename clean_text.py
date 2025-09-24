import re
from bs4 import BeautifulSoup

def clean_text(text):
    if not text:
        return ''
        # Remove bracketed info like [+123 chars]
    text = re.sub(r"\[\+\d+ chars\]", "", text)

    # Remove URLs
    text = re.sub(r"http\S+|www\S+", "", text)

    soup = BeautifulSoup(text, 'html.parser')
    text = soup.get_text()

    text = " ".join(text.split())

    return text