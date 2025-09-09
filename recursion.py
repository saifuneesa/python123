# def factorial(n):
#     if n==0 or n==1:
#         return 1
#     else:
#         return n* factorial(n-1)
# print(factorial(6))                     # 0ne and zero factorial = one

def tail_factorial(n,accumalator=1):
    # base case
    if n==0 or n==1:
        return accumalator
    # recurdive case
    else:
        return tail_factorial(n-1,accumalator * n)
print(tail_factorial(7))

def fibnacci(n):
    if n==0:
        return 0
    elif n==1:
        return 1
    else:
        return (n-1)+fibnacci(n-2)
print(fibnacci(6))

def sum_list(a):
    # base case
    if not a:
        return 0
    # recursive case
    else:
        return a[0] +sum_list(a[1:])
print (sum_list([1,2,3,4,5,6]))

# factorial
# using for loop method
def factorial(n):
    result=1
    for i in range(1,n+1):
        result*=i
    return result
print(factorial(7))


    
    
    
        
            
    