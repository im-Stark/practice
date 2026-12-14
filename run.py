# Dunder __Builtins__, __init__
message = "Python: Everything is OBJECT!"
print(message)

result = type(message)
print("result:", result)

'''
In python, there are builtin tools:
(1) TYPES > int, float, str, list, dict
(2) FUNCTIONS > print() len() input() type() str() int()
(3)CONSTANTS > True False None 
'''
print(dir(__builtins__))

# a = 100
# b = 256
# c = a*b
# print(c)

# message = "Hello World!"
# print(message)
