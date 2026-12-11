import requests
import dotenv
import os
from emailer import send_email, EMAIL_ADDRESS

dotenv.load_dotenv()

# Loading API Key and The News URL
API_KEY = os.getenv("API_KEY")
URL = os.getenv("URL")

# Make request
request = requests.get(URL)

# Get a dictionary with data
content = request.json()

# Access the article titles and description
message = ""
for article in content["articles"]:
    message = message + f"\n{article['title']}\n{article['description']}\n{article['url']}\n {article['publishedAt']}\n\n"

print(message)

# Sending the News via Email
subject = "Here is Your Daily News Letter!"
send_email(to=EMAIL_ADDRESS, subject=subject, body=message)