class EmailSender:
    def send(self, message):
        return 'sending mail'
    
class Notifcation:
    def __init__(self, sender: EmailSender):
         self.sender = sender
    
    def notify(self, user):
        self.sender.send('hello')     
    
    
    
    
    
    
    
    
    
    
 
    
    
    
    
    
    
    
    
    

class Singleton:
    instance = None
    
    @staticmethod
    def log(func):
        def wrapper(*args, **kwargs):
            print(f' call: {func.__name__}')
            return func(*args, **kwargs)
        return wrapper
    @log
    def __new__(cls, *args, **kwargs):
        if cls.instance == None:
            cls.instance = super().__new__(cls)
        return cls.instance
    
a = Singleton()
b = Singleton()
print(a == b, a is b)

            
    