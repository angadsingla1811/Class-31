#Polymorphism
class India():
    def capital(self):
        print("New Delhi is the capital of India.")
    def lang(self):
        print("Hindi is the national language of India.")

class Indonesia():
    def capital(self):
        print("Jakarta is the capital of Indonesia.")
    def lang(self):
        print("Bahasa Indonesia is the national language of Indonesia.")

class Thailand():
    def capital(self):
        print("Bangkok is the capital of Thailand.")
    def lang(self):
        print("Thai is the national language of Thailand.")

obj_India = India()
obj_Indonesia = Indonesia()
obj_Thailand = Thailand()

for country in (obj_India, obj_Indonesia, obj_Thailand):
    country.capital()
    country.lang()
