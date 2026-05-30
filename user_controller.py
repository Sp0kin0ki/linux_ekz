from flask import Blueprint, jsonify, request
from storage import storage

user_controller = Blueprint('users', __name__)


@user_controller.route('', methods=['GET'])
def get_users():
    users = storage.get_all_users()
    return jsonify([user.to_dict() for user in users]), 200


@user_controller.route('/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = storage.get_user_by_id(user_id)
    if not user:
        return jsonify({'error': 'User not found'}), 404
    return jsonify(user.to_dict()), 200


@user_controller.route('', methods=['POST'])
def create_user():
    data = request.get_json()
    if not data or 'name' not in data or 'email' not in data:
        return jsonify({'error': 'Missing required fields: name, email'}), 400

    user = storage.create_user(data['name'], data['email'])
    return jsonify(user.to_dict()), 201


@user_controller.route('/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    data = request.get_json()
    user = storage.update_user(user_id, data.get('name'), data.get('email'))
    if not user:
        return jsonify({'error': 'User not found'}), 404
    return jsonify(user.to_dict()), 200


@user_controller.route('/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    if storage.delete_user(user_id):
        return jsonify({'message': 'User deleted successfully'}), 200
    return jsonify({'error': 'User not found'}), 404
