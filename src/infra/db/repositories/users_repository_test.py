import pytest
from sqlalchemy import text
from src.infra.db.settings.connection import DbConnectionHandler
from .users_repository import UsersRepository
from datetime import date

db_connection_handler = DbConnectionHandler()
connection = db_connection_handler.get_engine().connect()

@pytest.mark.skip(reason="Sensive test")
def test_insert_user():
    #Crio
    mocked_first_name = 'diogo'
    mocked_last_name = 'last'
    mocked_date_birth = date(2007, 4, 16)
    
    users_repository = UsersRepository()

    users_repository.insert_user(
        mocked_first_name,
        mocked_last_name,
        mocked_date_birth
    )

    #Busco
    sql = '''
        SELECT * FROM users
        WHERE first_name = '{}'
        AND last_name = '{}'
        AND date_birth = '{}'
        '''.format(mocked_first_name, mocked_last_name, mocked_date_birth)
    response = connection.execute(text(sql))
    registry = response.fetchall()[0]

    #Verifico
    assert registry.first_name == mocked_first_name
    assert registry.last_name == mocked_last_name
    assert registry.date_birth == mocked_date_birth

    #Limpar o banco
    connection.execute(text(f'''
        DELETE FROM users WHERE id = {registry.id}
    '''))
    connection.commit()

@pytest.mark.skip(reason="Sensive test")
def test_select_user():
    mocked_first_name = 'first_2'
    mocked_last_name = 'last_2'
    mocked_date_birth = date(2007, 4, 16)

    sql = '''
        INSERT INTO users (first_name, last_name, date_birth) VALUES ('{}', '{}', '{}')
        '''.format(mocked_first_name, mocked_last_name, mocked_date_birth)
    connection.execute(text(sql))
    connection.commit()

    users_repository = UsersRepository()
    response = users_repository.select_user(mocked_first_name)
    
    assert response[0].first_name == mocked_first_name
    assert response[0].last_name == mocked_last_name
    assert response[0].date_birth == mocked_date_birth

    
    connection.execute(text(f'''
        DELETE FROM users WHERE id = {response[0].id}
    '''))
    connection.commit()