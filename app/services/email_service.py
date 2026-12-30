import smtplib
import ssl
from email.message import EmailMessage

from app.core.config import (
    SMTP_HOST,
    SMTP_PORT,
    SMTP_USERNAME,
    SMTP_PASSWORD,
    SMTP_FROM_EMAIL
)


def send_reminder_email(
    to_email: str,
    subject: str,
    body: str
) -> None:

    if not all([
        SMTP_USERNAME,
        SMTP_PASSWORD,
        SMTP_FROM_EMAIL
    ]):
        raise ValueError("SMTP configuration is incomplete")

    message = EmailMessage()
    message["From"] = SMTP_FROM_EMAIL
    message["To"] = to_email
    message["Subject"] = subject
    message.set_content(body)

    context = ssl.create_default_context()

    with smtplib.SMTP(
        SMTP_HOST,
        SMTP_PORT,
        timeout=20
    ) as server:

        server.starttls(context=context)

        server.login(
            SMTP_USERNAME,
            SMTP_PASSWORD
        )

        server.send_message(message)
