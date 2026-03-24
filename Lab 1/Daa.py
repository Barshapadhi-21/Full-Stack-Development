# write a program to check if a number is even or odd 
num = int(input("Enter a number:"))
if num % 2 == 0:
    print("The number is Even")
else: 
    print("The number is odd")
    
# create a python function that returns the square of a number
def square(num):
    return num*num
number = int(input("Enter a number:"))
print("Square is:", square(number))

# write a python program to find the largest of 3 numbers
a = int(input("Enter the first number:"))
b = int(input("Enter the second number:"))
c = int(input("Enter the third number:"))

if a>b and a>c :
    print("A is the largest number")
elif b>a and b>c:
    print("Bis the largest number")
else:
    print("C is the largest number")

# Write a python program to calculate the sum off all the element in the list

mynum = [10, 20, 30, 40, 50]  
total = 0
for num in mynum:
    total += num
print("Sum of all elements in the list is:", total)

#Write a python program to reverse of string 

text = input("Enter a string: ")
reversed_text = text[::-1]
print("Reversed string:", reversed_text)

# Write a  program to check if the given word is a palindrome

word = input("Enter a word: ")
word_lower = word.lower()
if word_lower == word_lower[::-1]:
    print("It is a palindrome")
else:
    print("It is not a palindrome")

#Write a program to find the factorial of a number to using recursion

def factorial(n):
    if n == 0 or n == 1: 
        return 1
    else:
        return n * factorial(n - 1)
num = int(input("Enter a number: "))
print("Factorial of", num, "is:", factorial(num))

# Write a program to check if the given number is the Prime number

num = int(input("Enter a number: "))
if num <= 1:
    print("Not a prime number")
else:
    is_prime = True

    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            is_prime = False
            break
    if is_prime:
        print("Prime number")
    else:
        print("Not a prime number")


# Write a program for sequential search

arr = [10, 25, 39, 45, 57, 60]   
key = int(input("Enter the element to search: "))
found = False
for i in range(len(arr)):
    if arr[i] == key:
        found = True
        print("Element found at position:", i)
        breakg
if not found:
    print("Element not found in the list")

("print sradha  ")