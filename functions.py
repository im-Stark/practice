'''
Functions
(1) DEFINE & CALL
(2) Parametr and Argument
(3) Keyword & default arguments
(4)scope
'''
# print("========Define=(param)&=Call=(argument)==========")
# build in function > print() type()
# Function = reusable block of code
# Instead of block {} in JAVA, Python uses indentation!

# Define - build


# def greet(a):
#     print(f"How are you {a}")


# def greeting(b):
#     print("greeting is executed")
#     return f"Hi {b}"


# # Call - execute
# result = greet("Joseph")
# print(result)

# result = greeting("Bruce")
# print(result)


print("========keyword & default arguments==========")

# define


def give_greet(name, age=22):
    print("give_greet is executed")
    return f"Hi {name}, your are {age} years old!"


# call

result3 = give_greet(name="Jospeh", age=20)
print(result3)

result4 = give_greet("Stark")
print(result4)
