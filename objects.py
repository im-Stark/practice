'''OBJECTS
What is Object?
Iterable Objects and Range
Dictionary
Error handling system

'''
import array  # package/method
import math
from math import ceil, asin
# print('==========What is Object===============')
# An object has state and method properties
# Everything is object in Python

# print(type('Hello'))
# print(type(100))
# print(type(True))
# print(type(array))
# print(type(math))

# Paradigm > Functional Programming & OOP
# OOP 4 concepts> Abstraction, Encapsulation, Inheritance, Polimorphism

# result1 = math.ceil(96.5)
# print(result1)

print("========Error Handling========")

car_dict = dict(name="Toyota", year=2026, electric=True)

try:
    print("Passed here")
    result = car_dict['year']
    a = car_dict.speed
    print("result:", result)
except KeyError as err:
    print("No origin state propert found:", err)
except AttributeError as err:
    print("No speed found:", err)
else:
    print("Executed successfully")
finally:
    print("Final closing logic")
