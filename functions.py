# Here we see some problems about functions in python 

# 1.Write a Python function to find the maximum of three numbers.

'''
def check_max(n1,n2,n3):
    if(n1 > n2 and n1 > n3):
        return n1
    elif(n2 > n3):
        return n2
    else:
        return n3
    
n1 = int(input("Enter first number :- "))
n2 = int(input("Enter second number :- "))
n3 = int(input("Enter third number :- "))
res = check_max(n1,n2,n3)
print(f"Maximum number is :- {res}")
'''

# 2.Write a Python function to sum all the numbers in a list.
'''
def find_sum(li):
    total = 0
    for i in li:
        total = total + i
    return total

li = (8, 2, 3, 0, 7)
res = find_sum(li)
print(res)
'''

# 3.Write a Python function to multiply all the numbers in a list.
'''
def find_product(li):
    pro = 1
    for i in li:
        pro = pro * i
    return pro

li = (8, 2, 3, -1, 7)
res = find_product(li)
print(res)
'''

# 4.Write a Python program to reverse a string.
'''
def reverse_st(st):
    return st[::-1]

st = "1234abcd"
print(reverse_st(st))
'''

# 5.Write a Python function to calculate the factorial of a number (a non-negative integer). The function accepts the number as an argument.
'''
def check_factorial(num):
    if(num < 0):
        print("Please enter the positive value")
    else:
        fact = 1
        for i in range(1,num+1):
            fact = fact * i
        return fact
    
num = int(input("Enter any number :- "))
res = check_factorial(num)
print(res)
'''

# 6.Write a Python function to check whether a number falls within a given range.
'''
def check_num(num):
    if(num in range(30,40)):
        print(f"Yes {num} number belongs to this range")
    else:
        print(f"No {num} number does not belongs to this range")
num = int(input("Enter any number :- "))
check_num(num)
'''

# 7.Write a Python function that accepts a string and counts the number of upper and lower case letters.
'''
def check_char(st):
    upper = 0
    lower = 0
    new = ''
    for i in st:
        if(i.isalpha()):
            new += i
    for i in new:
        if(i.isupper()):
            upper = upper + 1
        elif(i.islower()):
            lower = lower + 1
    return (lower,upper)
    
    
st = 'The quick Brow Fox'
res = check_char(st)
print(f"No. of Upper case characters : {res[-1]}")
print(f"No. of Lower case characters : {res[0]}")
'''

# 8.Write a Python function that takes a list and returns a new list with distinct elements from the first list.
'''
def distinct_list(li):
    s = set(li)
    new = list(s)
    return new

li = [1,2,3,3,3,3,4,5]
res = distinct_list(li)
print(res)
'''

# 9.Write a Python function that takes a number as a parameter and checks whether the number is prime or not.

