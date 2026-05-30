# Simple API

REST API с пользователями и товарами.

## Структура проекта

```
simple-library-api/
├── app.py                  # Главный файл приложения
├── models.py              # Модели данных (User, Product)
├── storage.py             # Хранилище данных в памяти
├── user_controller.py     # Контроллер для пользователей
├── product_controller.py  # Контроллер для товаров
├── health_controller.py   # Контроллер для health check
└── requirements.txt       # Зависимости
```

## Установка и запуск

```bash
cd simple-library-api
pip install -r requirements.txt
python app.py
```

Сервер запустится на http://localhost:5000

## API Endpoints

### Health Check
- `GET /health` - проверка состояния сервиса

### Users
- `GET /users` - получить всех пользователей
- `GET /users/<id>` - получить пользователя по ID
- `POST /users` - создать пользователя
- `PUT /users/<id>` - обновить пользователя
- `DELETE /users/<id>` - удалить пользователя

### Products
- `GET /products` - получить все товары
- `GET /products/<id>` - получить товар по ID
- `POST /products` - создать товар
- `PUT /products/<id>` - обновить товар
- `DELETE /products/<id>` - удалить товар

## Примеры использования

```bash
# Health check
curl http://localhost:5000/health

# Получить всех пользователей
curl http://localhost:5000/users

# Получить все товары
curl http://localhost:5000/products

# Создать пользователя
curl -X POST http://localhost:5000/users \
  -H "Content-Type: application/json" \
  -d '{"name": "Новый Пользователь", "email": "new@example.com"}'

# Создать товар
curl -X POST http://localhost:5000/products \
  -H "Content-Type: application/json" \
  -d '{"title": "Новый товар", "price": 1000, "category": "Разное", "in_stock": true}'
```

## Начальные данные

При запуске автоматически создаются:
- 4 пользователя
- 5 товаров
