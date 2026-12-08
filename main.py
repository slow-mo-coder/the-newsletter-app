import requests

API_KEY = "e848a1f05aa44e9e8f9095505ef7e30e"
url = "https://newsapi.org/v2/top-headlines?sources=techcrunch&apiKey=e848a1f05aa44e9e8f9095505ef7e30e"

# Make request
request = requests.get(url)

# Get a dictionary with data
content = request.json()

# Access the article titles and description
for article in content["articles"]:
    print(article['title'])
    print(article['description'])
    print(article['url'])
    print()