from abc import ABC, abstractmethod

class Vehicle(ABC):
    def __init__(self, name, capacity):
        self.name = name
        self.capaciti = capacity
        

    @abstractmethod
    def move(self):
        """ Заставь транспорт двигаться"""
        pass

    @property
    @abstractmethod
    def max_speed(self):
        """Максимальная скорасть (км\ч)"""
        pass
    
    def discribe(self):
        return f'{self.name} вмещает {self.capaciti} человек'
    

class Car(Vehicle):
    def __init__(self, name, capacity):
        super().__init__(name, capacity)
    def move(self):
        return f'{self.name} едет по дороге.'
    @property
    def max_speed(self):
        return round((self.capaciti * 30) / 1.7)
    
    
class Airplane(Vehicle):
    def __init__(self, name, capacity):
        super().__init__(name, capacity)
    def move(self):
        return f'{self.name} летит по небу.'
    @property
    def max_speed(self):
        return round((self.capaciti * 100) / 1.7)
    
    
    
class Boat(Vehicle):
    def __init__(self, name, capacity):
        super().__init__(name, capacity)
    def move(self):
        return f'{self.name} плывет по воде.'
    @property
    def max_speed(self):
        return round((self.capaciti * 10) / 1.7)
    
    
car = Car("tesla", 3)

airplane = Airplane('airobus', 30)

boat = Boat('parkas', 12)

print(car.move())
print(f"максимальня скорость {car.max_speed} км\ч")

print()
print(airplane.move())
print(f"максимальня скорость {airplane.max_speed} км\ч")

print()
print(boat.move())
print(f"максимальня скорость {boat.max_speed} км\ч")
    
    
    