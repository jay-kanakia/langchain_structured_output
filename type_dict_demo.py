from typing import TypedDict

class Person(TypedDict):

    name : str
    age : int

#person=Person(name='nitish',age='thirty-two')

# No validation only type-hinting
person : Person = {'name':'nitish','age':'thirty-two'}

print(person)
print(type(person))
