from storage_interfaces.storage_interface import StorageInterface
from presenter_interfaces.get_user_presenter_interface import GetUsersPresenterInterface
from dtos.user_dtos import UserDTO
from exceptions.user_exceptions import InvalidOffsetException, InvalidLimitException

class GetUsersInteractor:
    def __init__(self, storage: StorageInterface):
        self.storage = storage

    def get_users_interactor(self, offset: int, limit: int, presenter: GetUsersPresenterInterface):
        try:
            users_dtos = self.get_users(offset, limit)
            return presenter.get_users_response(users_dtos)
       
        except InvalidOffsetException as e:
            return presenter.get_invalid_offset_response(str(e))
        except InvalidLimitException as e:
            return presenter.get_invalid_limit_response(str(e))
                
    def get_users(self, offset, limit) -> list[UserDTO]:
        self._validate_offset(offset)
        self._validate_limit(limit)
        return self.storage.get_users(offset, limit)
    
    @staticmethod
    def _validate_offset( offset: int):
        if not isinstance(offset, int) or offset < 0:
            raise InvalidOffsetException("Offset must be a non-negative integer")
    
    @staticmethod
    def _validate_limit(limit: int):
        if not isinstance(limit, int) or limit <= 0:
            raise InvalidLimitException("Limit must be a positive integer")
        if limit > 100:
            raise InvalidLimitException("Limit cannot exceed 100")
