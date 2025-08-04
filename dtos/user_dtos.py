from dataclasses import dataclass

@dataclass
class UserDTO:
    id: int
    name: str
    email: str

@dataclass
class CreateUserDTO:
    name: str
    email: str
    password: str

