from typing import List, Optional
from models import User, Product


class Storage:
    def __init__(self):
        self.users: dict[int, User] = {}
        self.products: dict[int, Product] = {}
        self._init_data()

    def _init_data(self):
        # Инициализация пользователей
        initial_users = [
            User(1, "Иван Петров", "ivan@example.com"),
            User(2, "Мария Сидорова", "maria@example.com"),
            User(3, "Алексей Смирнов", "alex@example.com"),
            User(4, "Елена Кузнецова", "elena@example.com")
        ]
        for user in initial_users:
            self.users[user.id] = user

        # Инициализация товаров
        initial_products = [
            Product(1, "Ноутбук Dell XPS 15", 89990.0, "Электроника", True),
            Product(2, "iPhone 15 Pro", 119990.0, "Электроника", True),
            Product(3, "Книга 'Python для начинающих'", 1500.0, "Книги", True),
            Product(4, "Беспроводные наушники Sony", 15990.0, "Электроника", False),
            Product(5, "Механическая клавиатура", 8500.0, "Аксессуары", True)
        ]
        for product in initial_products:
            self.products[product.id] = product

    # User methods
    def get_all_users(self) -> List[User]:
        return list(self.users.values())

    def get_user_by_id(self, user_id: int) -> Optional[User]:
        return self.users.get(user_id)

    def create_user(self, name: str, email: str) -> User:
        new_id = max(self.users.keys(), default=0) + 1
        user = User(new_id, name, email)
        self.users[new_id] = user
        return user

    def update_user(self, user_id: int, name: str = None, email: str = None) -> Optional[User]:
        user = self.users.get(user_id)
        if not user:
            return None
        if name:
            user.name = name
        if email:
            user.email = email
        return user

    def delete_user(self, user_id: int) -> bool:
        if user_id in self.users:
            del self.users[user_id]
            return True
        return False

    # Product methods
    def get_all_products(self) -> List[Product]:
        return list(self.products.values())

    def get_product_by_id(self, product_id: int) -> Optional[Product]:
        return self.products.get(product_id)

    def create_product(self, title: str, price: float, category: str, in_stock: bool = True) -> Product:
        new_id = max(self.products.keys(), default=0) + 1
        product = Product(new_id, title, price, category, in_stock)
        self.products[new_id] = product
        return product

    def update_product(self, product_id: int, title: str = None, price: float = None,
                      category: str = None, in_stock: bool = None) -> Optional[Product]:
        product = self.products.get(product_id)
        if not product:
            return None
        if title:
            product.title = title
        if price is not None:
            product.price = price
        if category:
            product.category = category
        if in_stock is not None:
            product.in_stock = in_stock
        return product

    def delete_product(self, product_id: int) -> bool:
        if product_id in self.products:
            del self.products[product_id]
            return True
        return False


storage = Storage()
