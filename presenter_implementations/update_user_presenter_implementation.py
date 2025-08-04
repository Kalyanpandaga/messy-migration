from flask import jsonify
from presenter_interfaces.update_user_presenter_interface import UpdateUserPresenterInterface

class UpdateUserPresenterImplementation(UpdateUserPresenterInterface):
    def get_user_updated_response(self):
        return jsonify({"message": "User updated successfully!"}), 200

    def get_user_not_found_response(self):
        return jsonify({
            "status_code": 400,
            "error_code": "USER_NOT_FOUND",
            "error_message": "User not exist with the provided ID."
        }), 400

    def get_invalid_user_data_response(self, message: str):
        return jsonify({
            "status_code": 400,
            "error_code": "INVALID_USER_DATA",
            "error_message": message
        }), 400