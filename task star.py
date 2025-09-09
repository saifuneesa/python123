  
# for i in range(5):
#        print ("*"*(i+1))


       


# for i in range(5,0,-1):
#    print ("*"*(i))

# n=5
# for i in range(n):
#         print (" "*(n-i)+"*"*((2*i)+1))

# n=5
# for i in range (n):
#     print(" "*(n-i)+"*"*((2*i)+1))
# for i in range (n,-1,-1):
#     print(" "*(n-i)+"*"*((2*i)+1))    

# n=5
# for i in range(5):
#     if i==0 or i==n-1:
#         print ("*"*n)
#     else:
#         print ("*"+" "*(n-2)+"*")


# n = 5
# for i in range(n):
#     for j in range(n - i - 1):
#         print(" ", end="")
#     for j in range(2 * i + 1):
#         if j == 0 or j == 2 * i or i == n - 1:
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()

# n = 5
# #Upper part
# for i in range(n):
#     for j in range(n - i - 1):
#         print(" ", end="")
#     for j in range(2 * i + 1):
#         if j == 0 or j == 2 * i:
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()
# # Lower part
# for i in range(n - 2, -1, -1):
#     for j in range(n - i - 1):
#         print(" ", end="")
#     for j in range(2 * i + 1):
#         if j == 0 or j == 2 * i:
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()

# n = 5
# # Upper inverted triangle
# for i in range(n, 0, -1):
#     for j in range(n - i):
#         print(" ", end="")
#     for j in range(2 * i - 1):
#         if j == 0 or j == 2 * i - 2 or i == n:
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()
# # Lower triangle
# for i in range(2, n + 1):
#     for j in range(n - i):
#         print(" ", end="")
#     for j in range(2 * i - 1):
#         if j == 0 or j == 2 * i - 2 or i == n:
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()


n = 5
for i in range(1, n + 1):
    for j in range(1, i + 1):
        if j == 1 or j == i or i == n:
            print("*", end="")
        else:
            print(" ", end="")
    print()

n = 5
for i in range(n):
    for j in range(n):
        if i == j or i + j == n - 1 or j == 0 or j == n - 1:
            print("*", end="")
        else:
            print(" ", end="")
    print()



        