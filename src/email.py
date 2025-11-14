import re
from dataclasses import dataclass, field
from typing import List, Optional

from src.email_address import EmailAddress
from src.status import Status
from src.utils import clean_text


# реализация модели письма.
@dataclass
class Email:
    subject: str
    body: str
    sender: EmailAddress
    recipients: List[EmailAddress] | EmailAddress
    date: Optional[str] = None
    short_body: Optional[str] = None
    status: Status = field(default=Status.DRAFT)

    def __post_init__(self):
        # если recipients — один EmailAddress, превращаем его в список
        if isinstance(self.recipients, EmailAddress):
            self.recipients = [self.recipients]
        elif isinstance(self.recipients, list):
            # проверяем, что все элементы — EmailAddress
            if not all(
                isinstance(recipient, EmailAddress) for recipient in self.recipients
            ):
                raise ValueError(
                    "Все элементы recipients должны быть экземплярами EmailAddress."
                )
        else:
            # если recipients ни то, ни другое - делаем пустой список
            self.recipients = []

    # TODO -зачем нужен clean_data, если clean_text можно использовать напрямую?

    # def clean_data(self) -> "Email":
    #     self.body = clean_text(self.body)
    #     self.subject = clean_text(self.subject)
    #     return self

    def is_valid_fields(self) -> bool:
        return bool(self.subject and self.body)

    def get_recipients_str(self) -> str:
        return ", ".join(r.address for r in self.recipients)

    def prepare(self):
        # self.clean_data()
        self.body = clean_text(self.body)
        self.subject = clean_text(self.subject)
        # удаление двойных и более пробелов внутри строк через регулярки
        self.subject = re.sub(r"\s+", " ", self.subject)
        self.body = re.sub(r"\s+", " ", self.body)

        if not self.subject or not self.body or not self.sender or not self.recipients:
            self.status = Status.INVALID
        elif not self.recipients:
            self.status = Status.INVALID
        else:
            self.status = Status.READY
        return self

    def add_short_body(self, n: int = 10) -> "Email":
        if not self.body:
            return self
        if len(self.body) > n:
            self.short_body = self.body[:n] + "..."
        else:
            self.short_body = self.body
        return self

    def __repr__(self):
        recipients_str = self.get_recipients_str()
        return (
            f"Status: {self.status}\n"
            f"Кому: {recipients_str}\n"
            f"От: {self.sender.masked}\n"
            f"Тема: {self.subject}, дата {self.date}\n"
            f"{self.short_body or self.body}"
        )
