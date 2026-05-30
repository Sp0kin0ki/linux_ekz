from dataclasses import dataclass, asdict
from datetime import datetime


@dataclass
class User:
    id: int
    name: str
    email: str
    created_at: str = None

    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now().isoformat()

    def to_dict(self):
        return asdict(self)


@dataclass
class Product:
    id: int
    title: str
    price: float
    category: str
    in_stock: bool = True
    created_at: str = None

    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now().isoformat()

    def to_dict(self):
        return asdict(self)
