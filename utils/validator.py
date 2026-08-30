import re


class Validator:
    @staticmethod
    def nome(value: str) -> bool:
        value = value.strip()

        if not 2 <= len(value) <= 90:
            return False

        return bool(re.fullmatch(
            r"[A-Za-zÀ-ÖØ-öø-ÿ]+(?:[ '-][A-Za-zÀ-ÖØ-öø-ÿ]+)*",
            value
        ))

    @staticmethod
    def email(value: str) -> bool:
        value = value.strip()

        if not value:
            return False

        if not 2 <= len(value) <= 90:
            return False

        pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"

        return bool(re.fullmatch(pattern, value))

    @staticmethod
    def apenas_numeros(value: str) -> bool:
        value = value.strip()

        if not value:
            return False

        return value.isdigit()

    @staticmethod
    def cpf(value: str) -> bool:
        value = "".join(c for c in value if c.isdigit())

        if len(value) != 11:
            return False

        return value.isdigit()

    @staticmethod
    def cep(value: str) -> bool:
        value = "".join(c for c in value if c.isdigit())

        if len(value) != 8:
            return False

        return value.isdigit()
