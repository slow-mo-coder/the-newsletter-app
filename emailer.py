import smtplib, ssl
from dotenv import load_dotenv
from email.message import EmailMessage
import os

load_dotenv()

EMAIL_ADDRESS = os.getenv('SENDER_EMAIL_ADDRESS')
EMAIL_PASSWORD = os.getenv('APP_PASSWORD')
SMTP_HOST = "smtp.gmail.com"
SMTP_PORT = 465
context = ssl.create_default_context()


def send_email(to, subject, body):
    message = EmailMessage()
    message["From"] = EMAIL_ADDRESS
    message["To"] = to
    message["Subject"] = subject
    message.set_content(body)

    with smtplib.SMTP_SSL(SMTP_HOST, SMTP_PORT, context=context) as server:
        if EMAIL_ADDRESS and EMAIL_PASSWORD:
            server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            server.send_message(message)