from abc import ABC, abstractmethod
from dtos.user_dtos import UserDTO

class GetUserByIdPresenterInterface(ABC):
    @abstractmethod
    def get_user_response(self, user_dto: UserDTO):
        pass

    @abstractmethod
    def get_user_not_found_response(self):
        pass