from storage_interfaces.storage_interface import StorageInterface
from presenter_interfaces.get_user_by_id_presenter_interface import GetUserByIdPresenterInterface
from exceptions.user_exceptions import UserNotFoundException
from dtos.user_dtos import UserDTO

class GetUserByIdInteractor:
    def __init__(self, storage: StorageInterface):
        self.storage = storage

    def get_user_by_id_interactor(self, user_id: int, presenter: GetUserByIdPresenterInterface):
        try:
            user_dto = self.storage.get_user_by_id(user_id)
            return presenter.get_user_response(user_dto)
        except UserNotFoundException:
            return presenter.get_user_not_found_response()
        
    def get_user_by_id(self, user_id: int) -> UserDTO:
        user_dto = self.storage.get_user_by_id(user_id)
        return user_dto
