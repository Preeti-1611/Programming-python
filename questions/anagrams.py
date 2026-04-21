def anagram(num1,num2):
    return sorted(num1)==sorted(num2)

print(anagram("listen","silent"))
print(anagram("hello","world"))