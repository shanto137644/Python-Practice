from abc import ABC , abstractmethod

class Animal(ABC):
    @abstractmethod
    def eat(self):
        print("I neeed Food")
    def move (self):
        pass
class Monkey(Animal):
    def __init__(self, name) -> None:
        self.category = 'Monkey'
        self.name = name
        super().__init__()
    def eat(self):
        print("Hey nana, I am eating Banana")
        
Layka = Monkey("Lucky")
Layka.eat()
