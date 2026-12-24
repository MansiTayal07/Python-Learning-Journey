import math
#basic print command
print("hello world")
print(math.floor(3.678))

#variables
a=1
b=44
print(a+b)
c = "this is string."
print(c)

#Type Identification
print(type(a))
print(type(c))

#Capitalizing first alphabet
str1= "hello guys!"
print(str1.capitalize())

#Finding
print(str1.find("!"))
print(str1.find("hello"))
print(str1.find("l"))
print(str1.find("k")) #does not exist in given string.
print(str1.upper())
print(str1.lower())

#List
items = [ "Hello", 2, 7]
print(items)
print(type(items))
print(items[0])
list1=[1,1,1,1,1,12,3,4,5,5,64,43,43,3,90]
s1= set(list1)
print(s1)

#Tuple
tup1=(1,2,"World")
print(tup1)
print(type(tup1))
print(tup1[2])

#Dictionary
dict1 = {}
dict1["Mansi"]= 770077
print(dict1)
print(type(dict1))
print(dict1.get("Mansi"))
print(dict1.items())
print(dict1.keys())