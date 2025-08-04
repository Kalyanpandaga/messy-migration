from abc import ABC, abstractmethod
from typing import List
from dtos.user_dtos import UserDTO

class GetUsersPresenterInterface(ABC):
    @abstractmethod
    def get_users_response(self, users_dtos: List[UserDTO]):
        pass

    @abstractmethod
    def get_invalid_offset_response(self, error_message: str):
        pass

    @abstractmethod
    def get_invalid_limit_response(self, error_message: str):
        pass
    