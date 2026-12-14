print("=====number=====")
# in JAVA - variable is a name of storage location!
# In python, variabl is named refference!

count = 100
count_type = type(count)
print("count:", count, count_type)
print(f"the count: {count} and type: {count_type}")

result1 = count.bit_count()  # method
result2 = count.numerator  # state

print(result1, result2)

print("=====string=====")

course = "AI Python Fullstack"
result = type(course)
print(f"the result (1):{result}")

result = course.title()
print(f"the result (2):{result}")

result = course.upper()
print(f"the result (3):{result}")

result = course.replace("Fullstack", "MasterClass")
print(f"the result (4):{result}")

print("=====booleon=====")
# functions > type() input() bool() int() str()

y = input("Give value for Y:")
print("Y:", y)

result = y.isnumeric()
print(f"the input value is numeric: {result}")

# TRUTHY vs FALSY value
# TRUTHY: true 100 -100 "MIT"
# FALSY false 0 "" none

test_falsy = '' or False or None or 0
print("test_falys:", bool(test_falsy))

test_truthy = 'MIT'
print("test_truthy:", bool(test_truthy))
