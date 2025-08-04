import bcrypt
from storage_interfaces.storage_interface import StorageInterface
from dtos.user_dtos import UserDTO, CreateUserDTO
from db import get_db_connection
from exceptions.user_exceptions import UserNotFoundException

class StorageImplementation(StorageInterface):
    def get_users(self, offset: int, limit: int) -> list[UserDTO]:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, name, email FROM users LIMIT ? OFFSET ?", (limit, offset*limit))
        rows = cursor.fetchall()
        return [UserDTO(id=row["id"], name=row["name"], email=row["email"]) for row in rows]
    
    def get_user_by_id(self, user_id: int) -> UserDTO:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, name, email FROM users WHERE id = ?", (user_id,))
        row = cursor.fetchone()

        if row is None:
            raise UserNotFoundException(f"User with ID {user_id} not found")

        return UserDTO(id=row["id"], name=row["name"], email=row["email"])
    
    def create_user(self, user: CreateUserDTO) -> None:
        conn = get_db_connection()
        cursor = conn.cursor()

        # Hash the password using bcrypt
        hashed_password = bcrypt.hashpw(user.password.encode('utf-8'), bcrypt.gensalt())

        cursor.execute(
            "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
            (user.name, user.email, hashed_password.decode('utf-8'))
        )
        conn.commit()

    def is_email_exists(self, email: str) -> bool:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT 1 FROM users WHERE email = ?", (email,))
        return cursor.fetchone() is not None
    
    def update_user(self, user: UserDTO) -> None:
        conn = get_db_connection()
        cursor = conn.cursor()
        fields = []
        values = []

        if user.name is not None:
            fields.append("name = ?")
            values.append(user.name)
        if user.email is not None:
            fields.append("email = ?")
            values.append(user.email)

        if not fields:
            # Nothing to update
            return

        values.append(user.id)
        query = f"UPDATE users SET {', '.join(fields)} WHERE id = ?"
        cursor.execute(query, tuple(values))
        if cursor.rowcount == 0:
            raise UserNotFoundException(f"User with ID {user.id} not found")
        conn.commit()