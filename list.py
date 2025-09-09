a=[1,2,3,"a",4,5]

# slicing
a[0:3]
print(a[0:3])

#changind list item

a[3]="b"
print(a)

a[1:3]=["hello"]
print(a)

# adding item to list
# append

a.append(9)
print(a)

# insert
a.insert(0,10)
print(a)

# extend

b=["apple","banana","orange"]
a.extend(b)
print(a)

# remove method
# remove first occurance

a.remove("banana")
print(a)

# pop

a.pop(0)
print(a)

# del

# del a
# print(a)

# clear, will result empty list
# a.clear()
# print(a)

# count
a.count(1)
print(a.count(1))

# index
print(a.index("orange"))

# reverse
a.reverse()
print(a)

# sort
d=[1,3,6,2,5]
d.sort()
print(d)

# decending
d.sort(reverse=True)
print(d)

# joining a list
print(a+d)

