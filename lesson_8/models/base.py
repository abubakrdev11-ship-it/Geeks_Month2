class BaseModel:
    def __init__ (self, id: int):
        self.id = id
        
    def get_id(self) -> int:
        return self.id