import  requests
import os
from dotenv import load_dotenv

load_dotenv()

NEWS_API_KEY = os.getenv('NEWS_API_KEY')

def get_articles():
    url = "https://newsapi.org/v2/top-headlines"
    params = {
        "category": "technology",
        "language": "en",
        "pageSize": 5,
        "apiKey": NEWS_API_KEY   }

    response = requests.get(url, params = params)
    #print(response.json())
    if response.status_code == 200:
        data = response.json()
        articles = []
        #print(data)
        for item in data['articles']:
            title = item.get('title')
            content = item.get('content') or item.get('description')
            if title and content:
                articles.append({'title':title,'content': content })
        #print(articles)
        return articles
    else:
        print('error fetching articles', response.status_code)
        return []


