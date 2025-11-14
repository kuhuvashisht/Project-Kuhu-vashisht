# print("hello world")

# x,y,z="30","40,"50"
# print(x)

# print(type(x))
# print(type(z))


# x=5
# y=67
# z=104
# w=9876
# print(x+y+z-w)

# print(x*y*z)

# print(x**y)


# x="490","520"
# print(x)

# print(type(x))

# y=[34,56,78,99]
# print(type(y))

# z={34,76,54,22}
# print(type(z))



# x="beautiful isn't it"
# global x 
# def my_function():
#     print("The moon is" + x)
# my_function()


# my_list["apple","banana",1,3,5,7]

# my_list[2]="abc"
# print(my_list)


# my_list[2:5]="abc"
# print(my_list)


# my_list=[1,2,3,4,5]

# my_list.insert(2,3)
# print(my_list)


# list1=[1,2,3]
# list2=[4,5,6]

# list1.extend(list2)

# print(list1)


# list1=[1,2,3,"apple",4]

# list1.remove("apple")

# print(list1)

# list1.pop(3)


# text="hello python"
# print(text.upper())

# print(text.lower())

# print(text.strip())

# print(text.replace("hello","hey"))



#FORMAT STRING
# name= "bob"
# age=20
# print(f"My name is {name} and age is {age}")


# x=6
# x+=4
# print(x)

# x=6
# x-=4
# print(x)

# x=6
# x/=4
# print(x)

# x=6
# x*=4
# print(x)

# x=6
# x//=4
# print(x)

# x=6
# x%=4
# print(x)



#COMPARISON OPERATORS

# x=5
# y=10

# print(x==y)

# print(x!=y)

# print(x<=y)

# print(x>=y)






#LOGICAL OPERATORS

# X=5
# print(X>3 and X<10)




#IDENTITY OPERATORS

# x=8
# y=x

# print(y)


# x=8
# y=x
# z=10

# print(z is y)
# print(z is not y)
# print(x is y)
# print(x is not y)




#PYTHON TUPLES
# A TUPLE IS A ORDERED COLLECTION OF ITEMS SIMILAR TO A LIST BUT IMMUTABLE(CANT CHANGE ELEMENTS)


#PYTHON SETS
# A SET IS AN UNORDERED COLLECTON OF UNIQUE ITEMS 
#colors={"red", "yellow", "blue"}
# print(colors)

# colors.add("pink")
# print(colors)

# colors.remove("blue")
# print(colors)




#LOOPS

# for color in colors:
#     print(colors)


#DICTIONERY
#A DICTIONERY IS AN UNORDERED COLLECTION OF DATA

# student={"name":"Alice","age":"20", "grade":"A"}
# print(student)

# print(student["name"])

# student["age"]=25
# student["city"]= "Delhi"
# print(student)

# student.pop("grade")

# del student["city"]
# print(student)

# for key,value in student.items():
#     print(key,value)



#IF ELSE IN PYTHON

# age=20

# if age>=18:
#     print("you are adult")
# else:
#     print("you are not adult")


# def eat(food):
#     print(f"i had,{food}")

# eat("pasta")
# eat("burger")
# eat("momo")


# x=12 

# def my_func():

#     y=5

#     print(x,y)

# my_func()
# print(x)  
# print(y)  



#OOPS IN PYTHON
#OBJECT ORIENTED PROGRAMMING SYSTEM

# CLASS
# class Car:
#     def __init__(self,brand,color):
#      self.brand=brand 
#      self.color=color
#     def drive(self):
#      print(f"{self.color} {self.brand} is driving")                                                                                                        

# #OBJECT
# car1= Car("BMW","BLACK")
# car2=Car("Tesla","White")

# car1.drive()
# car2.drive()






#ARRAY

#LIST OF NUMBERS.COLLECTION OF ITEMS OF SAME TYPE.
#PYTHON DOESNT HAVE A BUIT IN ARRAY BUT WE CAN USE THE ARRAY MODULE OR #NUMPY ARRAYS.



# import array
# numbers=array.array('i',[1,2,3,4,5,6])
# print(numbers)


# import array
# numers=array.array[1,2,3,4,5,6]
# print(numbers)



# from numpy import random

# x=random.randint(100)
# print(x)


# x=random.rand()
# print(x)



#0D array
# [53]


#1D array
# [1,2,3,4,5,6]


# #2D array
# [[1,2,3],
# [4,5,6]]


# #3D array
# [[[1,2,3],
#  [4,5,6]],
# [[7,8,9],
#  [10,11,12]]]




# x=random.randint(100,size=(5))
# print(x)

# x=random.randint(100,size=(3,5))
# print(x)

# x=random.randint(100,size=(2,3,5))
# print(x)

# x=random.randint(100,size=(2,2,3,5))
# print(x)

# x=random.choice([4,5,6])
# print(x)

# x=random.choice([4,5,6] , size=5)
# print(x)


# x=random.choice([4,5,6] , size=(2,3,5))
# print(x)





#PANDAS
#the name is from panel data



# SERIES
#its aone dimensional array
#similar to list or numpy , but with INDEX VALUES

# import pandas as pd

# data=[10,20,30,40]
# s=pd.Series(data)
# print(s)

# DATA FRAME
# its two dimensional data 
# similar to excel or sqltable
#each coloumn is a series and all coloumns together make a DATAFRAME.

# import pandas as pd 
# data = {
#     "Name":["Alice","Bob","Charlie","David"],
#     "Age":[24,27,22,32],
#     "City":["Delhi","Mumbai","Chennai","Kolkata"]
# }

# df = pd.DataFrame(data)
# print(df)


# import numpy as np
# arr = np.array([1,2,3,4,5])

# s = pd.Series(arr)

# print(s)


