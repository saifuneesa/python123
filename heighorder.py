# map ,filter,reduce

# numbers=[1,2,3,4]
# squared=map(lambda x: x ** 2,numbers)
# print(list(squared))

# numbers=[1,2,3,4,5,6,7,8,9,10]
# even_numbers=filter(lambda x: x % 2==0,numbers)
# print(list(even_numbers))

from functools import reduce
numbers=[1,2,3,4,5,6,7,7]
sum_numbers=reduce(lambda x,y: x+y,numbers)
print(sum_numbers)

