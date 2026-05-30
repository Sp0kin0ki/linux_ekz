from flask import Blueprint, jsonify, request
from storage import storage

product_controller = Blueprint('products', __name__)


@product_controller.route('', methods=['GET'])
def get_products():
    products = storage.get_all_products()
    return jsonify([product.to_dict() for product in products]), 200


@product_controller.route('/<int:product_id>', methods=['GET'])
def get_product(product_id):
    product = storage.get_product_by_id(product_id)
    if not product:
        return jsonify({'error': 'Product not found'}), 404
    return jsonify(product.to_dict()), 200


@product_controller.route('', methods=['POST'])
def create_product():
    data = request.get_json()
    required_fields = ['title', 'price', 'category']
    if not data or not all(field in data for field in required_fields):
        return jsonify({'error': f'Missing required fields: {", ".join(required_fields)}'}), 400

    product = storage.create_product(
        data['title'],
        data['price'],
        data['category'],
        data.get('in_stock', True)
    )
    return jsonify(product.to_dict()), 201


@product_controller.route('/<int:product_id>', methods=['PUT'])
def update_product(product_id):
    data = request.get_json()
    product = storage.update_product(
        product_id,
        data.get('title'),
        data.get('price'),
        data.get('category'),
        data.get('in_stock')
    )
    if not product:
        return jsonify({'error': 'Product not found'}), 404
    return jsonify(product.to_dict()), 200


@product_controller.route('/<int:product_id>', methods=['DELETE'])
def delete_product(product_id):
    if storage.delete_product(product_id):
        return jsonify({'message': 'Product deleted successfully'}), 200
    return jsonify({'error': 'Product not found'}), 404
