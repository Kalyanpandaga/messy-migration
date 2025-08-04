
from flask import Blueprint, request, jsonify
from werkzeug.exceptions import BadRequest
from storage_implementations.storage_implementation import StorageImplementation
from dtos.user_dtos import UserDTO, CreateUserDTO
users_bp = Blueprint("users", __name__)

@users_bp.route("/users", methods=["GET"])
def get_all_users():
    try:
        offset = int(request.args.get("offset", 0))
        limit = int(request.args.get("limit", 10))
    except ValueError:
        raise BadRequest("Offset and limit must be integers")
    
    from presenter_implementations.get_users_presenter_implementation import GetUsersPresenterImplementation
    presenter = GetUsersPresenterImplementation()
    storage = StorageImplementation()

    from interactors.get_users_interactor import GetUsersInteractor
    interactor = GetUsersInteractor(storage)
    return interactor.get_users_interactor(offset, limit, presenter)

@users_bp.route("/user/<int:user_id>", methods=["GET"])
def get_user_by_id(user_id):
    from presenter_implementations.get_user_by_id_presenter_implementation import GetUserByIdPresenterImplementation
    from interactors.get_user_by_id_interactor import GetUserByIdInteractor

    storage = StorageImplementation()
    presenter = GetUserByIdPresenterImplementation()
    interactor = GetUserByIdInteractor(storage)

    return interactor.get_user_by_id_interactor(user_id=user_id, presenter=presenter)


@users_bp.route("/users", methods=["POST"])
def create_user():
   
    data = request.get_json(force=True)
    name = data.get("name")
    email = data.get("email")
    password = data.get("password")

    create_user_dto = CreateUserDTO(name=name, email=email, password=password)

    storage = StorageImplementation()

    from presenter_implementations.create_user_presenter_implementation import CreateUserPresenterImplementation
    presenter = CreateUserPresenterImplementation()

    from interactors.create_user_interactor import CreateUserInteractor
    interactor = CreateUserInteractor(storage)

    return interactor.create_user_interactor(create_user_dto, presenter)

@users_bp.route("/user/<int:user_id>", methods=["PUT"])
def update_user(user_id):
    data = request.get_json(force=True)
    name = data.get("name")
    email = data.get("email")

    update_user_dto = UserDTO(id=user_id, name=name, email=email)

    storage = StorageImplementation()

    from presenter_implementations.update_user_presenter_implementation import UpdateUserPresenterImplementation
    presenter = UpdateUserPresenterImplementation()

    from interactors.update_user_interactor import UpdateUserInteractor
    interactor = UpdateUserInteractor(storage)

    return interactor.update_user_interactor(update_user_dto, presenter)
