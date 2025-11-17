import copy
from datetime import datetime

from src.email import Email
from src.status import Status


class EmailService:

    def __init__(self, email: Email):
        self.email = email

    @staticmethod
    def add_send_date() -> str:
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def send_email(self) -> list[Email]:
        emails = []
        logger = LoggingEmailService()
        for recipient in self.email.recipients:
            # делаем копию
            new_email = copy.deepcopy(self.email)
            # ставим получателя
            new_email.recipients = [recipient]
            # ставим текущую дату
            new_email.date = self.add_send_date()
            # смотрим статус
            if new_email.status == Status.READY:
                new_email.status = Status.SENT
            else:
                new_email.status = Status.FAILED

            # Логируем созданное письмо
            logger.send_email(new_email)
            emails.append(new_email)

        return emails


class LoggingEmailService:
    def __init__(self, log_path="send.log"):
        self.log_path = log_path

    def log(self, email: Email):
        timestamp = EmailService.add_send_date()  # тянем метод из класса EmailService
        with open(self.log_path, "a", encoding="utf-8") as f:
            f.write(
                f"{timestamp} - {email.status}: {email.sender.value} -> {email.recipients[0].value}\n"
            )

    def send_email(self, email: Email):
        # здесь логируем
        self.log(email)
        return email
