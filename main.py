from glpi_report import generate_report
from email_report import send_report


def main():
    print("Starting GLPI Helpdesk Automation...")

    report_path = generate_report()

    if not report_path:
        print("Report generation failed or no tickets found.")
        return 1

    print("Sending report via email...")

    if send_report(report_path):
        print("Automation completed successfully.")
        return 0

    print("Email delivery failed.")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
