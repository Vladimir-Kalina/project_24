class Car:
    """Represents a car object"""
    
    def __init__(self, colour, mark, model, km=0):
        """Set initials of car."""
        self.colour = colour
        self.mark = mark
        self.model = model
        self.km = km
    def add_km(self, km_to_add):
        """Incease km by given number."""
        self.km += km_to_add
    def display_km(self):
        """Print the current km value."""
        print(f'{self.mark} {self.model} ({self.colour}) has driven {self.km} km')
mazda3 = Car(colour='black', mark='mazda', model='3')
mazda3.display_km()

mazda3.add_km(100)
mazda3.display_km()

tiguan = Car(colour='black', mark='vw', model='tiguan', km=1000)

tiguan.display_km()
tiguan.add_km(150)
tiguan.display_km()