from flask import Blueprint, jsonify
from storage import storage

health_controller = Blueprint('health', __name__)


@health_controller.route('', methods=['GET'])
def health_check():
    return jsonify({
        'status': 'healthy',
        'service': 'simple-api',
        'version': '1.0.0',
        'stats': {
            'users_count': len(storage.users),
            'products_count': len(storage.products)
        }
    }), 200
