from flask import jsonify
from typing import List
from dtos.user_dtos import UserDTO
from presenter_interfaces.get_user_presenter_interface import GetUsersPresenterInterface

class GetUsersPresenterImplementation(GetUsersPresenterInterface):
    def get_users_response(self, users_dtos: List[UserDTO]):
        response_data = {
            "users": [
                {"id": user.id, "name": user.name, "email": user.email}
                for user in users_dtos
            ]
        }
        return jsonify(response_data), 200
    
    def get_invalid_offset_response(self, error_message: str):
        response_data = {
            "status_code": 400,
            "error_code": "INVALID_OFFSET",
            "error_message": error_message
        }
        return jsonify(response_data), 400
    
    def get_invalid_limit_response(self, error_message: str):
        response_data = {
            "status_code": 400,
            "error_code": "INVALID_LIMIT",
            "error_message": error_message
        }
        return jsonify(response_data), 400
