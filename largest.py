#import module1
from module1 import largest_number

#from module1 import -------
numbers=[]
count=int(input("Enter count of numbers "))
print(">")
for i in range(count):
    numbers.append(int(input("Enter number: ")))
print(largest_number(numbers))