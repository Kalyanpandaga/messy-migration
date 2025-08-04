from flask import jsonify
from presenter_interfaces.create_user_presenter_interface import CreateUserPresenterInterface

class CreateUserPresenterImplementation(CreateUserPresenterInterface):
    def get_user_created_response(self):
        return jsonify({"message": "User created successfully!"}), 201

    def get_duplicate_email_response(self, message: str):
        return jsonify({
            "status_code": 400,
            "error_code": "DUPLICATE_EMAIL",
            "error_message": message
        }), 400

    def get_invalid_user_data_response(self, message: str):
        return jsonify({
            "status_code": 400,
            "error_code": "INVALID_USER_DATA",
            "error_message": message
        }), 400

