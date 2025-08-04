from abc import ABC, abstractmethod

class CreateUserPresenterInterface(ABC):
    @abstractmethod
    def get_user_created_response(self):
        pass

    @abstractmethod
    def get_duplicate_email_response(self, message: str):
        pass

    @abstractmethod
    def get_invalid_user_data_response(self, message: str):
        pass
