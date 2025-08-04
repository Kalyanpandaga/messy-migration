class UserNotFoundException(Exception):
    def __init__(self, message="User not found"):
        self.message = message
        super().__init__(self.message)

class InvalidOffsetException(Exception):
    def __init__(self, message="Invalid offset"):
        self.message = message
        super().__init__(self.message)

class InvalidLimitException(Exception):
    def __init__(self, message="Invalid limit"):
        self.message = message
        super().__init__(self.message)

class DuplicateEmailException(Exception):
    def __init__(self, message="Email already exists"):
        self.message = message
        super().__init__(self.message)

class InvalidUserDataException(Exception):
    def __init__(self, message="Invalid user data"):
        self.message = message
        super().__init__(self.message)