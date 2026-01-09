#Abstraction
from abc import ABC, abstractmethod
class Absclass(ABC):
    def printMTD(self,x):
        print(x)
    @abstractmethod
    def task(self):
        print("We are inside an abstract class.")

class sub(Absclass):
    def task(self):
        print("We are inside sub class.")

obj_sub = sub()
obj_sub.task()
obj_sub.printMTD(1000)