a=int(input("enter the length"))
b=list(map(int,input("enter the elemts")))
print(b)
# even nos sum
sum1=0
for i in b:
    if i%2==0:
        sum1=sum1+i
print(sum1)  

# odd nos sum
sum1=0
for i in b:
    if i%2==1:
        sum1=sum1+i
print(sum1)        

odd_count=0
even_count=0

arr=list(map(int,input("enter the array:").split()))

for number in arr:
    if number % 2==0:
        even_count +=1
    else:
        odd_count += 1

        print("even num count is:", even_count)
        print("even num count is:", odd_count)

# even nos
for i in b:
    if i%2==0:
        print(i)     

# odd
for i in b:
    if i%2==1:
        print(i) 

# sum of elements
from functools import reduce
sum=reduce(lambda x,y:x+y,b)
print(sum)     

# largest no
largest_number =b[0]
for number in b:
    if number > largest_number:
        largest_number = number
print(largest_number)      

# smollest
smallest=b[0]
for number in b:
    if number < smallest:
        smallest = number
print(smallest) 

n = int(input("enter the num of rows:"))

for i in range(n,0,-1):
    for j in range(1,i+1):
        print(j,end="")
        print()

n=int(input("enter the no of rows"))
for i in range(n,0,-1):
    for j in range(n-i):
        print("",end="")
    print()            



