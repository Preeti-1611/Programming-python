#type conversion

num1 = "preeti"

print(type(num1))
#num1 = int(num1) # ValueError: invalid literal for int() with base 10: 'preeti'
##print(type(num1))


num2 = "1243"
print(int(num2))

num3 = 433334.5
print(int(num3))

list =[3,4,2,2,2,7,2]
print(set(list))

ty = (2,6,2,6,3,3)
print(list(ty))

'''

| Conversion      | Function        |
| --------------- | --------------- |
| String → int    | int()           |
| String → float  | float()         |
| Number → string | str()           |
| List ↔ Tuple    | list(), tuple() |
| List → Set      | set()           |
'''