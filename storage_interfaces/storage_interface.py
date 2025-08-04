from abc import ABC, abstractmethod
from dtos.user_dtos import UserDTO, CreateUserDTO

class StorageInterface(ABC):
    @abstractmethod
    def get_users(self, offset: int, limit: int) -> list[UserDTO]:
        pass

    @abstractmethod
    def get_user_by_id(self, user_id: int) -> UserDTO:
        pass

    @abstractmethod
    def create_user(self, user: CreateUserDTO) -> None:
        pass

    @abstractmethod
    def is_email_exists(self, email: str) -> bool:
        pass

    @abstractmethod
    def update_user(self, user: UserDTO) -> None:
        pass