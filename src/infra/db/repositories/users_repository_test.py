from .users_repository import UsersRepository

def test_insert_user():
    mocked_first_name = 'first'
    mocked_last_name = 'last'
    mocked_date_birth = '2007-04-16'
    
    users_repository = UsersRepository()

    users_repository.insert_user(
        mocked_first_name,
        mocked_last_name,
        mocked_date_birth
    )