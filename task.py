def reverse_number(n):
    rev = 0
    while n > 0:
        rev = rev * 10 + n % 10
        n = n // 10
    return rev

arr = [12, 23, 54]
reversed_arr = [reverse_number(num) for num in arr]

print(*reversed_arr)



n = 4  

for i in range(1, n+1):
    print('*' * i + ' ' * (2*(n-i)) + '*' * i)


for i in range(n, 0, -1):
    print('*' * i + ' ' * (2*(n-i)) + '*' * i)

