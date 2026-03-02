class Order:
    def __init__(self, order_id , items):
        self.order_id = order_id
        self.items = items
    def __str__(self):
        return f'Заказ№ {self.order_id}\nТовар - {self.items}\nСумма - {self.items}'
    
    def __len__(self):
        return self.items
    
    def __add__(self, other):
        return f'Общая сумма заказа {self.items + other.items}'  

    def __eq__(self, other):
        return f'Заказы равны: {self.items == other.items}' 
    
order1 = Order(1, 5000)
order2 = Order(2, 7000)
print(order1)
print(len(order1))
print(order1 + order2)


class EmailValidator:
    @staticmethod
    def is_valid(email):
        if email in email and '.' in email and '@' in email and len(email) > 5:
            return True
        else:
            return False
print(EmailValidator.is_valid("test@example.com"))


class Session:
    active_sessions = 0

    def __init__(self, name):
        self.name = name
        Session.active_sessions += 1
    @classmethod
    def get_active_sessions(cls):
        return cls.active_sessions

    @classmethod
    def reset_sessions(cls):
        cls.active_session = 0

u1 = Session('User1')
u2 = Session('User2')
print(Session.get_active_sessions())
        

class File:
    @classmethod
    def __init__(self, name , size):
        self.name = name
        self.size = size
    
    @classmethod
    def from_kb(name , size_kb):
        return File(name, size_kb)
    
    @classmethod
    def from_mb(cls, name , size_mb):
        return cls(name, size_mb * 1024)


class AuthMixin:
    def authentificate(self, user):
        self.user = user 
        return f'User {self.user} authentificated'
    
class PesrmossionMixin():
    def chek_permisson(self , user):
        return f'User {self.user} Permisson granted'
    
class ApiService(AuthMixin, PesrmossionMixin):
    def process(self, user):
        auth_message = self.authentificate(user)
        permisson_message = self.chek_permisson(user)
        return f'{auth_message}\n{permisson_message}'

api_service = ApiService()
print(api_service.process('Admin'))


class BaseLogger:
    def log(self, message):
        return f'Log: {message}'
    
class FileLogger(BaseLogger):
    def log(self, message):
        base_log = super().log(message)
        return f'{base_log} - Logged to file'
    
class DatabaseLogger(BaseLogger):
    def log(self, message):
        base_log = super().log(message)
        return f'{base_log} - Logged to database'
    
class AppLogger(FileLogger, DatabaseLogger):
    def log(self, message):
        base_log = super().log(message)
        return f'{base_log} - App Logger'
    

app_logger = AppLogger()
print(app_logger.log('This is a log message'))