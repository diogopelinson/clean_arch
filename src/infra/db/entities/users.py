from sqlalchemy import Column, String, BigInteger, Date
from src.infra.db.settings.base import Base

class Users(Base):
    __tablename__ = "users"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    date_birth = Column(Date, nullable=False)

    def __repr__(self):
        return f"Users [id={self.id}, first_name={self.first_name}]"