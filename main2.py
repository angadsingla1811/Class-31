from abc import ABC, abstractmethod
class Animal(ABC):
    @abstractmethod
    def move(self):
        pass

class Monkey(Animal):
    def move(self):
        print("I am the monkey. I am very naughty. I will steal your frooti!")

class Lion(Animal):
    def move(self):
        print("I am the lion. I am the king of the animals.")

class Shark(Animal):
    def move(self):
        print("I am the shark. I have fins!")

obj_monkey = Monkey()
obj_lion = Lion()
obj_shark = Shark()
obj_monkey.move()
obj_lion.move()
obj_shark.move()