from Fetch_articles import get_articles
from clean_text import clean_text
from model_interaction import summarize
def main():
    articles = get_articles()
    cleaned_articles = []
    processed_articles = []
    for item in articles:
        cleaned_content = clean_text(item['content'])
        cleaned_articles.append({"title":item['title'],"content": cleaned_content})
        summary = summarize(cleaned_content)
        processed_articles.append({"title":item['title'],"content": summary})


    print(cleaned_articles)
    print(processed_articles)
    print("processed rticles:", processed_articles)
if __name__ == '__main__':
    main()
