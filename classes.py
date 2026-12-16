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
# static methodlarni class decoraterlar yordamida hosil qilamiz
# static state
new_message = Person.message
print("new_message:", new_message)
# static method
Person.explain()
