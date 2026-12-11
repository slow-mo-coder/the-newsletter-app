import requests
import dotenv
import os
from emailer import send_email, EMAIL_ADDRESS

dotenv.load_dotenv()

# Loading API Key and The News URL
API_KEY = os.getenv("API_KEY")

# Use the 'everything' endpoint to search full article content across domains
url = "https://newsapi.org/v2/everything?"

# Combine multiple tech & corporate keywords using boolean operators
keywords = [
    '"artificial intelligence"',
    '"venture capital"',
    '"mergers and acquisitions"',
    "cloud computing",
    "semiconductors",
    "SaaS",
    "IPO",
    "bitcoin"
]
query_string = " OR ".join(keywords)

# 3. List popular tech and corporate domains (comma-separated, no spaces)
popular_domains = ",".join([
    "techcrunch.com",
    "wired.com",
    "theverge.com",
    "bloomberg.com",
    "reuters.com",
    "cnbc.com",
    "forbes.com",
    "wsj.com",
    "arstechnica.com"
])

# 4. Define your dynamic URL parameters
params = {
    "q": query_string,  # Multiple trending keywords/phrases
    "domains": popular_domains,  # Multiple popular sources/domains
    "language": "en",  # English articles only
    "sortBy": "publishedAt",  # Options: 'relevancy', 'popularity', 'publishedAt'
    "pageSize": 20,  # Number of results per request (max 100)
    "apiKey": API_KEY  # Replace with your actual NewsAPI key
}

# Make the request
response = requests.get(url, params=params)

# Print the dynamically generated URL so you can inspect it
print("Generated URL:", response.url, "\n")

# Get a dictionary with data
content = response.json()

# Extract and display the results
if content.get("status") == "ok":
    # Access the article titles and description
    message = ""
    for article in content["articles"]:
        if article['title'] and article['description']:
            message = (message + article['title'] + " | "
                       + "\n -- " + article['description']
                       + "\n" + article['url']
                       + "\n" + article['publishedAt']
                       + 3*"\n")

    print(message)

    # Sending the News via Email
    subject = "Here is Your Daily News Letter!"
    send_email(to=EMAIL_ADDRESS, subject=subject, body=message)
else:
    print(f"API Error: {content.get('message', 'Unknown error')}")