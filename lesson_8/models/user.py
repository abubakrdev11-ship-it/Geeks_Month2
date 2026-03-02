from models.base import BaseModel

class Order(BaseModel):
    def __init__(self, id: int, name: str):
       super().__init__(id)
       self.name = name

    def __str__(self):
        return f'User(id={self.id}, name="{self.name}")'
