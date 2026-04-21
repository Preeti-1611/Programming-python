#crreateing list ways
#1. using square brackets

my_list = [2,3,"neejfb","preeti",4,2]

print(my_list)



#2. using list constructor

list1 = list((1,11,1))
print(list1)


list2 = list((1,4,7,10,13,16))


print(list2)



#3. using list comprehension


list_1 = [x for x  in range(0,11)]
print(list_1)

list_2 = [x for x in range(0,21) if x%2==0]
print(list_2)   


# using loop

mlist = []

for i in range(5):
    mlist.append(i)
print(mlist)



lst =[]
n =6 #int(input("enter the number of elements you want to add in list:"))
for i in range(n):
    n1 = int(input(f"enter the element {i}:"))#taking input from user and adding in list
    lst.append(n1)
print(lst)


# using range function

lst1 = list(range(0,11))
print(lst1)
    