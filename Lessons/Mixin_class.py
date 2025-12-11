import json
from datetime import datetime

class JsonSerializeMixin:
    def to_json(self, pretty=False, exclude=None):
        """Серриализует обьект в JSON
        :param pretty: форматированный ввод
        :param exclude: список атрибутов для исключения
        :return: JSON Строка
        """
        
        exclude = exclude or []
        
        #собираем данные для серриализации
        data = {}
        for attr_name, attr_value in self.__dict__.items():
            if attr_name not in exclude:
                #TODO обработай разные типы данных
                if isinstance(attr_value, (datetime,)):
                    data[attr_name] = attr_value.isoformat()
                elif hasattr(attr_value, "to_json"):
                    data[attr_name] = json.loads(attr_value.to_json())
                else:
                    data[attr_name] = attr_value
                
        #TODO реализуй pretty-форматирование
        if pretty:
            return json.dumps(data, indent=2, ensure_ascii=False, default=str)
        else:
            return json.dumps(data, ensure_ascii=False, default=str)
        
    @classmethod
    def from_json(cls, json_string):
        """ создает обьект из JSON строки
        param json_string: JSON строка
        return: Экземпляр класса
        """
        
        data = json.loads(json_string)
        #TODO создай обьект на основе данных
        for key, value in data.items():
            if isinstance(value, str):
                try: 
                    data[key] = datetime.fromisoformat(value)
                except (ValueError, AttributeError):
                    pass
                                    
        return cls(**data)
    
    def __str__(self):
        """Красивое строковое представление"""
        return self.to_json(pretty=True)
    
    
    
class Person(JsonSerializeMixin):
    def __init__(self, name, age, password, created_at=None):
        self.name = name
        self.age = age
        self.password = password
        self.created_at = created_at or datetime.now()
    
    def repr(self):
        return f"Person(name='{self.name}', age={self.age})"

# Тестируем
person = Person("Анна", 25, "secret123")

print("=== Базовое использование ===")
print(person.to_json())
# {"name": "Анна", "age": 25, "password": "secret123", "created_at": "2024-01-01T10:30:00"}

print("\n=== Pretty print + исключение ===")
print(person.to_json(pretty=True, exclude=['password']))
# {
#   "name": "Анна",
#   "age": 25,
#   "created_at": "2024-01-01T10:30:00"
# }

print("\n=== Десериализация ===")
json_str = '{"name": "Борис", "age": 35, "password": "test"}'
new_person = Person.from_json(json_str)
print(f"Создан: {new_person}")  # Person(name='Борис', age=35)

print("\n=== Автоматический str ===")
print(person)
# Автоматически использует str -> to_json(pretty=True)
