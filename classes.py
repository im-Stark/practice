'''Class
what is class
ordinary vas static properties
special methods
'''

print("=====What is Class=====")

# class = blueprint for object creation
# structure > state constructor method


class Person():
    # state
    message = "class state property"
    # constructor

    def __init__(self, name, age):
        self.name = name
        self.age = age
    # method

    def introduce(self):
        print(f"{self.name} says: Hyey how are you?")

    def say_age(self):
        print(f"{self.name} says He is {self.age}")

    @classmethod
    def explain(cls):
        print("Class: static method property executed")


person1 = Person("Joseph", 20)
person2 = Person("Stark", 22)
person3 = Person("Madara", 100)

# ordinary state
print("person1 name:", person1.name)
# ordinary method
person1.introduce()
person3.introduce()
person2.say_age()


print("=====ordinary vas static properties=====")
# Python's common special methods
# __init__, __new__, __call__, __str__, __getitem__
# static methodlarni class decoraterlar yordamida hosil qilamiz
# static state
new_message = Person.message
print("new_message:", new_message)
# static method
Person.explain()

print("=====Special/magic methods=====")


class Car():
    # state
    description = "This class maker cars"
    # constructor

    def __new__(cls, *args):
        print("*__new__*")
        return super().__new__(cls)

    def __init__(self, name, year):
        self.name = name
        self.year = year

    # methids
    def start_engine(self):
        print(f"The {self.name} started the engine!")

    def stop_engine(self):
        print(f"The {self.name} stopped the engine!")

    def __str__(self):
        return f"{self.name} was produced in {self.year} year"

    def __call__(self, *args, **kwds):
        print("Object called as function")


my_car = Car("Audi", 2026)
my_car.start_engine()
my_car.stop_engine()

print("===========")

your_car = Car('Toyota', 2010)
print(your_car)
response = your_car()
print(response)
