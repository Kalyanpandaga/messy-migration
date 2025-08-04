from abc import ABC, abstractmethod

class UpdateUserPresenterInterface(ABC):
    @abstractmethod
    def get_user_updated_response(self):
        pass

    @abstractmethod
    def get_user_not_found_response(self):
        pass

    @abstractmethod
    def get_invalid_user_data_response(self, message: str):
        pass