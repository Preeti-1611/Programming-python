# searching and replacing
text = "I like Python. Python is great for programming."
print(text.find("Pytho"))  # returns the index of the first occurrence of "Pytho"n
print(text.find("Java"))   # returns -1 since "Java" is not found   



print(text.replace ("Python","java"))

print(text.replace("is","are")) # it will replace all the occurrences of "is" with "are"
# splitting a string
name = "preeti hello"
print(name.split(" "))

words = ["Hello", "World"]
result = " ".join(words)

print(result)




chars = ["P", "Y", "T", "H", "O", "N"]
print("".join(chars))


letters = ["A", "B", "C"]
print("-".join(letters))




#nums = [1, 2, 3]
#print(" ".join(nums))   # ❌ Error


nums = [1, 2, 3]
print(" ".join(map(str, nums)))

nums = ["1", "2", "3"]

result = map(int, nums)
print(list(result))

