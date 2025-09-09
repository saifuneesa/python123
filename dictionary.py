# 1 creating dictionary

# using curly  braces
# my_dict ={"name":"john","age":26,"city":"New York"}
# print(my_dict)

# using the dic()constructor
# another_dict =dict(name="Alice",age=25,city="London")
# print(another_dict)

# Empty dictionary
# empty_dic={}
# print(empty_dic)


# 2 Accessing dictionary items

#Accessing with Brackets
my_dict={"name":"john","age":30}
print(my_dict["name"])

#using get()

print(my_dict.get("age"))     
# Output: 30 
print(my_dict.get("salary"))





# 3 changing dictionar items

my_dict={"name":"john","age":30}
my_dict["age"]=31
print(my_dict)

my_dict["city"]="london"
print(my_dict)

# 4 adding items to a dictionary

my_dict={"name":"john","age":30}
my_dict["city"]="london"
print(my_dict)

# 5 removing items from a dictionary

#pop

my_dict = {"name": "John", "age": 30, "city": "New York"} 
age = my_dict.pop("age") 
print(age)         
print(my_dict)

#popitem
my_dict = {"name": "John", "age": 30} 
last_item = my_dict.popitem() 
print(last_item) 

#del statement
my_dict = {"name": "John", "age": 30} 
del my_dict["age"] 
print(my_dict) 

#clear()
my_dict.clear() 
print(my_dict) 

# 6 copying dictionary
original = {"name": "John", "age": 30} 
copy_dict = original.copy() 
print(copy_dict)

# using dict()constructor
original = {"name": "John", "age": 30} 
copy_dict = dict(original) 
print(copy_dict)

# 7 nested dictionary
nested_dict = { 
"person1": {"name": "John", "age": 30}, 
"person2": {"name": "Alice", "age": 25} 
} 
print(nested_dict["person1"]["name"])

# 8 dictionary methods
 
 # keys()
my_dict = {"name": "John", "age": 30} 
print(my_dict.keys())

# values()
print(my_dict.values())

#items()
print(my_dict.items())

#update()
my_dict = {"name": "John", "age": 30} 
my_dict.update({"city": "New York", "age": 31}) 
print(my_dict)

# formkeys()
keys = ["name", "age", "city"] 
new_dict = dict.fromkeys(keys, "Unknown") 
print(new_dict)  

# setdefault(key,value)
my_dict = {"name": "John", "age": 30} 
city = my_dict.setdefault("city", "New York") 
print(city)      
print(my_dict) 

