##1. lambda expression -> 
"""it  is used to write a function in one line,by using this lambda
method of use:->
1. first write a name of variable to  store it
2. after writing the name of variable , write the keyword "lambda" 
3. after this you have to write the input value(eg-a,b) 
4. and after that you have to write the output after colonn(":")
5. To run this file what you have to do is that write the name of the variable
 and then use a parenthesis to write the input value
 """
# eg-1: write a lambda expression for square of 2 numbers
"""square= lambda a:print(a**2)
square(12)"""

# eg-2: write a lambda expression for addition of 2 numbers
"""addition=lambda x,y:print(x+y)
addition(11,12)"""

##2. map ->
"""purpose -> apply function to every item  of an iterable and return a new iterable 
syntax-> 
variable= map(function,iterable) ,

"""
#eg-1:write a map function for returning all the squared values of list
""" a=[1,2,3,4]
l=map(lambda x:x**2,a)
print(list(l))  """# here if you print the l directly it will show something like this <map object at 0x000001394A3BB2C0> to avoid getting this we write like this print(list(l))

""" {you can either write the function in lambda or in normal function}"""
#eg-2: write a lambda function for returning all squared value of a list but without using a lambda expresion
""" def square(x):
    return x**2
a=[1,2,3,4]
l=map(square,a)
print(list(l))
 """

##3. filter
"""purpose -> filter items from an iterable based on a condition
syntax-> filter(funtion,iterable)"""

#eg-1:filter out the even element from a list by using the keyword "filter"
""" a=[1,2,3,4,5,6]
l=filter(lambda x:x%2!=0,a)
print(list(l)) """
""" {you can either write the function in lambda or in normal function}"""

## 4. Zip 
""" purpose -> to combine multiple iterables into pair of elements
syntax -> zip(iterable1,iterable 2,iterable3,......) """
# eg-1:
""" name=["Akarsh","Rahul","Priya"]
ages=[22,33,22]
combine=zip(name,ages)
# print(list(combine))
print(dict(list(combine))) """
""" {you can either print it in list or in dictionary} """

#-------------------comprehension-------------------------------
##1. List comprehension
# eg-1:from a list of numbers , append even integer from this list to another list
""" a=[1,2,3,4,5,6,7,8,9,10]
l=[i for i in a  if i%2==0]
print(l) #output= [2, 4, 6, 8, 10] """

##2. set comprehension
#eg-1:from a list of numbers , append even integer from this list to a set
""" a=[1,2,3,4,5,6,7,8,9,10]
l={i for i in a if i%2==0}
print(l) """

##3. dictionary comprehension
# eg-1:from a list of numbers create a dictionary to for their square numbers
""" a=[1,2,3,4,5,6,7,8,9,10]
l={i:i**2 for i in a  if i%2==0}
print(i) """

#---------------------generator-----------------------------