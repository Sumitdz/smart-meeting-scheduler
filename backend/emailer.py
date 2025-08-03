import os
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail
from dotenv import load_dotenv

load_dotenv()

def send_email(to_emails, subject, content):
    try:
        message = Mail(
            from_email=os.getenv("SENDER_EMAIL"),
            to_emails=to_emails,
            subject=subject,
            html_content=content
        )
        sg = SendGridAPIClient(os.getenv("SENDGRID_API_KEY"))
        response = sg.send(message)
        print("Email sent with status:", response.status_code)
    except Exception as e:
        print("Failed to send email:", e)
