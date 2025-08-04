from flask import jsonify
from dtos.user_dtos import UserDTO
from presenter_interfaces.get_user_by_id_presenter_interface import GetUserByIdPresenterInterface

class GetUserByIdPresenterImplementation(GetUserByIdPresenterInterface):
    def get_user_response(self, user_dto: UserDTO):
        response_data = {
            "id": user_dto.id,
            "name": user_dto.name,
            "email": user_dto.email
        }
        return jsonify(response_data), 200

    def get_user_not_found_response(self):
        response_data = {
            "status_code": 400,
            "error_code": "USER_NOT_FOUND",
            "error_message": "User not found with the provided user ID"
        }
        return jsonify(response_data), 404
