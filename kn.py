class User:
    def __init__(self, username, __is_active):
        self.username = username
        self.__is_active = __is_active
    
    def get_info(self):
        return f'Имя пользователя - {self.username}, Статус пользователя - {self.__is_active}'
    
    def __str__(self):
        return self.get_info()
    
    @classmethod
    def get_role(cls):
        return cls.role

    @staticmethod
    def validate_status(status):
        return isinstance(status, bool)
    
user = User('Abubakr','True')
print(user.get_info()) 


class Admin(User):
    role = 'Admin'

class Client(User):
    role = 'Client'

admin = Admin('Abubakr',True)
client = Client('Ali', False)

print(admin.get_info())
print(client.get_info())

print(User.validate_status(True))
print(User.validate_status('False'))


class Logger:
    user_count = 0
    def __init__(self, name):
        self.name = name
        Logger.user_count += 1

    @classmethod
    def get_users_count(cls):
        return cls.user_count
    
u1 = Logger('A')
u2 = Logger('B')
print(Logger.get_users_count())

class Manager(Admin, Logger):
    def get_info(self):
        return super().get_info()
    
manager = Manager('Abubakr',True)
print(manager.get_info())
print(Manager.mro())