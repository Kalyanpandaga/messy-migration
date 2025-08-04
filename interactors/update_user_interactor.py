from storage_interfaces.storage_interface import StorageInterface
from presenter_interfaces.update_user_presenter_interface import UpdateUserPresenterInterface
from exceptions.user_exceptions import UserNotFoundException, InvalidUserDataException, DuplicateEmailException
from dtos.user_dtos import UserDTO
import re

class UpdateUserInteractor:
    def __init__(self, storage: StorageInterface):
        self.storage = storage

    def update_user_interactor(self, update_user_dto: UserDTO, presenter: UpdateUserPresenterInterface):
        try:
            self.update_user(update_user_dto)
            return presenter.get_user_updated_response()
        except UserNotFoundException:
            return presenter.get_user_not_found_response()
        except InvalidUserDataException as e:
            return presenter.get_invalid_user_data_response(str(e))
        
    def update_user(self, update_user_dto: UserDTO) -> None:
        self._validate_user_data(update_user_dto)
        if update_user_dto.email:
            is_email_exists = self.storage.is_email_exists(update_user_dto.email)
            if is_email_exists:
                raise DuplicateEmailException("Email already exists")
        self.storage.update_user(update_user_dto)


    def _validate_user_data(self, dto: UserDTO):
        if dto.name is None and dto.email is None:
            raise InvalidUserDataException("At least one field (name or email) must be provided")
        if dto.name is not None:
            if not isinstance(dto.name, str):
                raise InvalidUserDataException("Name must be a string")
            if len(dto.name) < 2:
                raise InvalidUserDataException("Name must be at least 2 characters long")
        if dto.email is not None:
            if not isinstance(dto.email, str):
                raise InvalidUserDataException("Email must be a string")
            email_regex = r"^[\w\.-]+@[\w\.-]+\.\w+$"
            if not re.match(email_regex, dto.email):
                raise InvalidUserDataException("Email format is invalid")