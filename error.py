# print("hello"   # type error
      

# print("hello"+5)   # type error 


# int("abc")       # value error

# a={1,2,3,4}
# a.remove(6)        # key error
# print(a)

# a=[1,2,3,4]          # index error
# print(a[8])

# file = open("sample1.txt", "r") 
# file.seek(5)                   
# print(file.read()) 
# file.close()


# try exept
# n=int(input("enter a num"))
# try:
#     result= 10/n
# except ZeroDivisionError:    
#     print("zero devision is notposible")
# else:
#      print("the result is",result)
# finally:
#     print("thankyou")

# raise error

# x=10
# a=x<10
# raise ValueError("not aacetable")

class heyheyheyerror(Exception):
    pass

def chek_number(num):
    if num < 0:
        raise heyheyheyerror ("num not accetable")
try:
    
    chek_number(-10)
except heyheyheyerror as e:
 print(e)
    
 
    


 


