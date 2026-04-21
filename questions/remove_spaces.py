name = " preeti  Nagarale  "
print(name.strip())



s = " hello world programming "
res = ""

for i in s:
    if " " != i:
        res+=i
print(res)


print("".join(s.split()))
