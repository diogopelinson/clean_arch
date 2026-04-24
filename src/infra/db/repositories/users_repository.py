from typing import List
from src.infra.db.settings.connection import DbConnectionHandler
from src.infra.db.entities.users import Users as UsersEntity
from src.data.interfaces.users_repository import UsersRepositoryInterface
from src.domain.models.users import Users

class UsersRepository(UsersRepositoryInterface):

    @classmethod
    def insert_user(cls, first_name: str, last_name: str, date_birth: int) -> None:
        with DbConnectionHandler() as database:       #Gerenciador de contextos
            try:
                new_registry = UsersEntity(
                    first_name=first_name,
                    last_name=last_name,
                    date_birth=date_birth
                )
                database.session.add(new_registry)
                database.session.commit()
            except Exception as exception:
                database.session.rollback()
                raise exception
            
    @classmethod
    def select_user(cls, first_name: str) -> List[Users]:
        with DbConnectionHandler() as database:
            try:
                users = (
                    database.session
                        .query(UsersEntity)
                        .filter(UsersEntity.first_name == first_name)
                        .all()
                )
                return users
            except Exception as exception:
                database.session.rollback()
                raise exception
