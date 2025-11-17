# три метода инкапсулируемы - нормализация, валидация, маска
# три метода подготовки - очистка subj и body, валидность, добавление short - три метода вызываются в prepare()


class EmailAddress:
    def __init__(self, address: str):
        address = self.normalize_addresses(address)
        if self._check_correct_email(address):
            self._address = address
        else:
            raise ValueError(f"Invalid address: {address}")

    @property
    def address(self) -> str:
        return (
            self._address
        )  # возвращает нормализованный address, но не возвращает маску!

    @property
    def masked(self) -> str:
        try:
            login, domain = self._address.split("@")
            return login[:2] + "***@" + domain
        except ValueError:
            raise ValueError(f"Invalid address address for masking: {self._address}")

    @staticmethod
    def normalize_addresses(address: str) -> str:
        return address.lower().strip()

    def _check_correct_email(self, address: str) -> bool:
        if not isinstance(address, str):
            return False
        return "@" in address and address.endswith((".com", ".ru", ".net"))

    # у нас нет поля value, поэтому добавляет проперти и тянем _address
    @property
    def value(self) -> str:
        return self._address
