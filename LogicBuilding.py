# # find the GCD of the 2 numbers
def gcd (a,b):
    n=min(a,b)
    while (n != 0):
        if (a % n == 0 and b % n == 0):
            return
        n -=1
a=12
b=18
print(gcd(a,b))

# # find the LCM of a 2 numbers
def lcm (a,b):
    n= max(a,b)
    while (n<=a*b):
        if (n%a == 0 and n%b == 0):
            return n
        n +=1
a=3
b=7
print(lcm(a,b))

# covert the numbers from decimal to binary 
num = int(input("Enter a number: "))
binary = ""
while num > 0:
    remainder = num % 2
    binary = str(remainder) + binary
    num = num // 2
print("Binary number:", binary)

# find the largest number
num = int (input("Enter a number:  "))
largest = 0
while num != 0:
    last_digit = num % 10
    if last_digit > largest:
        largest = last_digit
    num = num // 10
print(largest)

# write pascal triangle
def generate_pascal_triangle(n):
    a=[1]
    print(arr)
    i=2
    while (i<=n):
        row=[1]
        while(j<i-1):
            row.append(arr[j]+arr[j-1])
            j+=1
            row.append(1)
        print(row)
        arr = row
        i +=1

# check wheater it is polindrome or not
def str_is_palindrome(str):
    n = len(str)
    i = 0
    j = n - 1
    while i < j:
        if str[i] != str[j]:
            return False
        i = i + 1
        j = j - 1
    return True
print(str_is_palindrome("madam"))

# find the sub string
def gen_sub_string(str):
    n=len(str)
    i=0
    while i<n:
        substring=""
        j=i
        while j<n:
            substring=substring+str[j]
            print(substring)
            j=j+1
        i=i+1
print(gen_sub_string("cat"))

# find the longest substring polindrome
def long_substring_palindrome(str):
    n=len(str)
    i=0
    longest=""
    while i< n:
        substring=""
        j=i
        while j<n:
            substring=substring+str[j]
            if substring==substring[::-1]:
                if len(substring)>len(longest):
                    longest=substring
            j=j+1
        i=i+1
    return longest
print(long_substring_palindrome("banana"))






