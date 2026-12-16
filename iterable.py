# print("========Iterable objects and Range=====")


# text = 'MIT'
# for letter in text:
#     print(f"the letter: {letter}")


# range_obj = range(8)
# for ele in range_obj:
#     print(f"the letter: {ele}")


print("========Dictionary=====")
# Dictionary is JSON object

person = {'name': 'Joseph', 'age': 20, 'single': True}
person_obj = dict(name="Stark", age=20, single=True)
print(f"the person: {person}")
print(f"the person_obj: {person_obj}")

# method: get()
# name = person_obj['name']
name = person_obj.get("name")
hobby = person_obj.get("hobby")
balance = person_obj.get("balance", 0)
print(f"the name: {name}, hobby: {hobby} and balance: {balance}")

del person_obj['single']
for key in person_obj:
    print(f"the key: {key} > value {person_obj.get(key)}")
