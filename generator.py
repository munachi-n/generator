import random
import string


class Generator:
    @staticmethod
    def random_string(length=10, charset=None):
        if charset is None:
            charset = string.ascii_letters + string.digits
        return "".join(random.choice(charset) for _ in range(length))

    @staticmethod
    def random_number(start=0, end=100):
        return random.randint(start, end)

    @staticmethod
    def random_float(start=0.0, end=100.0):
        return random.uniform(start, end)

    @staticmethod
    def random_bool():
        return random.choice([True, False])

    @staticmethod
    def random_choice(choices):
        return random.choice(choices)

    @staticmethod
    def random_uuid():
        return "".join(random.choices(string.hexdigits.lower(), k=32))
