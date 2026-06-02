# def greet(name):
#     print("Hello", name)

# greet("Manisha")


# def add(a, b):
#     return a + b 
# result = add(5, 5)
# print(result)

# def total(*nums):
#     print(sum(nums))
# total(1,2,1)

# def calculator(a, b):
#     print("Multiplication=", a * b)
#     print("Addition=", a + b)
#     print("Subtraction=", a - b)
#     print("Division=", a / b)
# calculator(5, 5)

# def show_details(**info):
#     for k, v in info.items():
#         print(f"{k}:{v}")

# show_details(name="rohan", age=52)

# def factorial(n):
#     if n == 0:
#         return 1
#     else:
#         return n * factorial(n-1)
# print(factorial(5))

# def welcome(name="guest"):
#     print("welcome", name)

# welcome()
# welcome("rohit")

# square = lambda x: x * x
# print(square(5))

# def fibonacci(n):
#    if n <= 1:
#       return n
#    return fibonacci(n - 1) + fibonacci(n -2)
# print(fibonacci(5))

# def even(n):
#     return n % 2 == 0
# print(even(6))

# def sum_digits(n):
#     if n == 0:
#         return 0
#     return n % 10 + sum_digits(n // 10)
# print(sum_digits(123)

# f = open("myfile.txt","w")
# f.write("Hello, this is my file")
# f.close()

# f = open("myfile.txt", "r")
# print(f.read())
# f.close()

# f = open("myfile.txt", "a")
# f.write("/nThis line is added later")
# f.close() 

# f = open("myfile.txt", "r")
# for line in f:
#     print(line.strip())
# f.close()

# try:
#     a = [1, 2, 3]
#     print(a[6])
# except(IndexError, ValueError) as e:
#     print("Error:", e)


# try:
#     num = 7
#     result = 10 / num
# except ZeroDivisionError:
#     print("Division error")

# else:
#     print("Result is", result)

# i = 5
# while i <= 10:
#     print(i)
#     i += 1

# j = 5
# while j < 10:
#     if j == 5:
#         break
#         print(j)
#         j += 1

# k = 0
# while k < 5:
#     k += 1
#     if k == 3:
#         continue
#     print(k)

# i = 10
# while i > 10:
#     fact = 1
#     i -= 1
#     print(i)

# total = 0
# for i in range(1, 101):
#     total += i
#     print(total)

# def add(a, b):
#     return a + b
# result = add(5, 3)
# print(result)

# def factorial(n):
#     if n == 0:
#         return 1
#     else:
#         return n * factorial(n - 1)
# print(factorial(5))

# def fibonacci(n):
#     if n <= 1:
#         return n
#     else:
#         return fibonacci(n - 1) + fibonacci(n - 2)
# print(fibonacci(5))

# def sum_digits(n):
#     if n == 0:
#         return 0
#     return n % 10 + sum_digits(n // 10)
# print(sum_digits(123))

# def even(n):
#     return n % 2 == 0
# print(even(10))

# def reverse_number(n):
#     return int(str(n)[:: -1])
# print(reverse_number(123456))

# add = lambda x, y: x * y
# print(add(5,5))

# num = [1, 2, 3, 4]
# square = list(map(lambda x: x * x, num))
# print(square)

# nums = [1, 2, 3, 4, 5]
# even = list(filter(lambda x: x % 2 == 0, nums))

# print(even)
            
# a = input("madam")
# if a == a[:: -1]:   
#     print("palindrome")
# else:
#     print("not")

# words = ["apple", "carrot", "banana", "cherry", "kiwi"]
# words.sort(key=lambda x: len(x))
# print(words)

# try:
#     num = int(input("Enter a number: "))
#     print(10 / num)
# except ZeroDivisionError:
#     print("you cannot divide by zero")
# except ValueError:
#     print("invalid input")
# finally:
#     print("this is will be run")

# pairs = [(1, "c"), (3, "a"), (2, "b")]
# sorted_pairs = sorted(pairs, key=lambda x: x[0])
# print(sorted_pairs)

# squares = []
# for i in range(1, 6):
#     squares.append(i * i)
# print(squares)

# squares  = [i * i for i in range(1, 6)]
# print(squares)

# matrix = [[j for j in range(3)] for i in range(3)]
# print(matrix)

