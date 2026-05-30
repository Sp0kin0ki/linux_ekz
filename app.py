from flask import Flask
from user_controller import user_controller
from product_controller import product_controller
from health_controller import health_controller

app = Flask(__name__)

app.register_blueprint(health_controller, url_prefix='/health')
app.register_blueprint(user_controller, url_prefix='/users')
app.register_blueprint(product_controller, url_prefix='/products')


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
