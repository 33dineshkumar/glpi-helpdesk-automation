from glpi_report import generate_report
from email_report import send_report
from logger import logger


def main():
    logger.info("Starting GLPI Helpdesk Automation")

    try:
        report_path = generate_report()

        if not report_path:
            logger.error("Report generation failed or no tickets found")
            return 1

        logger.info("Report generated successfully")
        logger.info("Sending report via email")

        if send_report(report_path):
            logger.info("Automation completed successfully")
            return 0

        logger.error("Email delivery failed")
        return 1

    except Exception:
        logger.error("Unexpected automation failure")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
