# Conditional and Control Statements in Python

# 1. Conditional Statements (if, elif, else)

# if Statement

x = 10 
if x > 5: 
  print("x is greater than 5")     # code to execute if the condition is True

#   if-else Statement 

x = 3 
if x > 5: 
  print("x is greater than 5")     # code to execute if the condition is True
else: 
  print("x is less than or equal to 5")     # code to execute if the condition is False

#   if-elif-else Statement

x = 7 
if x > 10: 
  print("x is greater than 10")     # code to execute if condition1 is True 
elif x > 5: 
  print("x is greater than 5 but less than or equal to 10")     # code to execute if condition2 is True
else: 
  print("x is less than or equal to 5")    # code to execute if all conditions are False


#   2. Nested if Statements

 
x = 10 
y = 5 
if x > 5: 
  if y < 10: 
   print("x is greater than 5 and y is less than 10") 

#    3. Python's if with and, or, not (Logical Operators) 

x = 10 
y = 5 
if x > 5 and y < 10:                 
  print("Both conditions are True")         # and: Executes a block if both conditions are true.
if x > 5 or y > 10: 
  print("At least one condition is True")    # or: Executes a block if any one of the conditions is true.
if not x < 5: 
  print("x is not less than 5")              # not: Inverts the truth value of a condition.


#   4. Conditional Expressions (Ternary Operator) 

x = 5 
result = "Greater than 10" if x > 10 else "10 or less"     #expression_if_true if condition else expression_if_false
print(result)

# 5. Control Flow Statements

x = 5 
if x > 3: 
 pass                # Placeholder for future code 

# 5.2 The continue Statement 

#The continue statement is used to skip the current iteration of a loop and move to the next iteration.

for i in range(5): 
  if i == 3: 
   continue  # Skip the rest of the code for i == 3
print(i)

# 5.3 The break Statement 

# The break statement is used to exit a loop prematurely, regardless of whether the loop has finished all iterations. 

for i in range(5): 
  if i == 3: 
   break  # Exit the loop when i == 3 
print(i)

# 6. Loops in Python 

# 6.1 for Loop      
#A for loop is used to iterate over a sequence (list, tuple, string, dictionary) or other iterable objects


# Iterating over a list 
fruits = ["apple", "banana", "cherry"] 
for fruit in fruits: 
 print(fruit)






