# pylint: disable=redefined-builtin
# pylint: disable=invalid-name
from datetime import date
from sqlalchemy import Date

class Users:
    def __init__(self, id: int, first_name: str, last_name: str, date_birth: Date) -> None:
        self.id = id
        self.first_name = first_name
        self.last_name = last_name
        self.date_birth = date_birth


user_1 = Users(12, "diogo", "pelinson", date(2006, 5, 14))
print(user_1.first_name)
print(user_1.date_birth)