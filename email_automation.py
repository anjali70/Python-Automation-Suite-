# email_automation.py
"""
Simple email automation using environment variables for credentials.
Sends an email with optional attachment.

Instructions:
- Create a .env file with EMAIL_ADDRESS and EMAIL_PASSWORD (app password).
- For Gmail, use app-specific password and allow SMTP.
"""
import os
import smtplib
from email.message import EmailMessage
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()  # loads .env file into environment variables

EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")

def send_email(subject, body, to_addrs, attachment_path=None):
    """Send an email using SMTP. to_addrs can be a string or list."""
    if EMAIL_ADDRESS is None or EMAIL_PASSWORD is None:
        raise EnvironmentError("EMAIL_ADDRESS or EMAIL_PASSWORD not set in environment.")
    if isinstance(to_addrs, str):
        to_addrs = [to_addrs]

    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = EMAIL_ADDRESS
    msg["To"] = ", ".join(to_addrs)
    msg.set_content(body)

    # Attach file if provided
    if attachment_path:
        p = Path(attachment_path)
        if not p.exists():
            raise FileNotFoundError(f"Attachment not found: {attachment_path}")
        with open(p, "rb") as f:
            data = f.read()
        # Try to guess maintype/subtype from suffix (simple)
        maintype = "application"
        subtype = "octet-stream"
        msg.add_attachment(data, maintype=maintype, subtype=subtype, filename=p.name)

    # Use Gmail SMTP server as example. If you have another provider, update host/port.
    smtp_host = "smtp.gmail.com"
    smtp_port = 587

    with smtplib.SMTP(smtp_host, smtp_port, timeout=30) as smtp:
        smtp.ehlo()
        smtp.starttls()
        smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
        smtp.send_message(msg)

if __name__ == "__main__":
    # small demo: will send only if env vars are set
    try:
        send_email(
            subject="Automation Suite Test",
            body="This is a test email from your Python Automation Suite.",
            to_addrs=os.getenv("TEST_RECIPIENT", EMAIL_ADDRESS),
            attachment_path=None
        )
        print("Email sent (or attempted).")
    except Exception as e:
        print("Email not sent — error:", e)
