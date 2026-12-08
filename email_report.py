import os
import ssl
import smtplib
from pathlib import Path
from email.message import EmailMessage
from dotenv import load_dotenv

load_dotenv()


def send_report(report_path):
    smtp_server = os.getenv("SMTP_SERVER")
    smtp_port = int(os.getenv("SMTP_PORT", "587"))
    smtp_username = os.getenv("SMTP_USERNAME")
    smtp_password = os.getenv("SMTP_PASSWORD")
    recipient = os.getenv("REPORT_RECIPIENT")

    if not all([
        smtp_server,
        smtp_username,
        smtp_password,
        recipient
    ]):
        print("Missing email configuration.")
        return False

    report = Path(report_path)

    if not report.is_file():
        print("Report file not found.")
        return False

    message = EmailMessage()
    message["Subject"] = "GLPI Helpdesk Report"
    message["From"] = smtp_username
    message["To"] = recipient

    message.set_content(
        "Hi Team,\n\n"
        "Please find the attached GLPI helpdesk report.\n\n"
        "Regards,\n"
        "IT Support Team"
    )

    message.add_attachment(
        report.read_bytes(),
        maintype="application",
        subtype="vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        filename=report.name
    )

    try:
        with smtplib.SMTP(
            smtp_server, smtp_port, timeout=30
        ) as server:
            server.starttls(context=ssl.create_default_context())
            server.login(smtp_username, smtp_password)
            server.send_message(message)

        print("Report email sent successfully.")
        return True

    except (smtplib.SMTPException, OSError) as error:
        print(f"Email delivery failed: {error}")
        return False
