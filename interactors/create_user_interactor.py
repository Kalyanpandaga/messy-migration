from storage_interfaces.storage_interface import StorageInterface
from presenter_interfaces.create_user_presenter_interface import CreateUserPresenterInterface
from exceptions.user_exceptions import DuplicateEmailException, InvalidUserDataException
from dtos.user_dtos import CreateUserDTO
import re

class CreateUserInteractor:
    def __init__(self, storage: StorageInterface):
        self.storage = storage

    def create_user_interactor(self, create_user_dto: CreateUserDTO, presenter: CreateUserPresenterInterface):

        try:
            self.create_user(create_user_dto)
            return presenter.get_user_created_response()

        except DuplicateEmailException as e:
            return presenter.get_duplicate_email_response(str(e))
        except InvalidUserDataException as e:
            return presenter.get_invalid_user_data_response(str(e))
        except Exception as e:
            return presenter.get_internal_server_error_response(str(e))
        
    def create_user(self, create_user_dto: CreateUserDTO):
        self._validate_user_data(create_user_dto)

        if self.storage.is_email_exists(create_user_dto.email):
                raise DuplicateEmailException("Email already exists")
        
        self.storage.create_user(create_user_dto)

    def _validate_user_data(self, dto: CreateUserDTO):
        if not all([dto.name, dto.email, dto.password]):
            raise InvalidUserDataException("Missing required user fields")
        
        if not isinstance(dto.name, str) or not isinstance(dto.email, str) or not isinstance(dto.password, str):
            raise InvalidUserDataException("Invalid data types for user fields")
        
        if len(dto.name) < 2:
            raise InvalidUserDataException("Name must be at least 2 characters long")
        
        if len(dto.password) < 6:
            raise InvalidUserDataException("Password must be at least 6 characters long")
        
        email_regex = r"^[\w\.-]+@[\w\.-]+\.\w+$"
        if not re.match(email_regex, dto.email):
            raise InvalidUserDataException("Email format is invalid")