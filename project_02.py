#1. Positive, Negative, or Zero
def check_number(num):
    if num > 0:
        print("Positive")
    elif num < 0:
        print("Negative")
    else:
        print("Zero")

check_number(-5)


#2. Even or Odd
def even_odd(num):
    if num % 2 == 0:
        print("Even")
    else:
        print("Odd")

even_odd(7)


#3. Greater Number
def greater(a, b):
    return max(a, b)
print(greater(10, 20))


#4. Eligible to Vote
def can_vote(age):
    if age >= 18:
        print("Eligible to Vote")
    else:
        print("Not Eligible")

can_vote(20)


#5. Divisible by 5
def divisible_by_5(num):
    if num % 5 == 0:
        print("Divisible by 5")
    else:
        print("Not Divisible by 5")

divisible_by_5(25)


#6. Leap Year
def leap_year(year):
    if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
        print("Leap Year")
    else:
        print("Not Leap Year")

leap_year(2024)


#7. Vowel or Consonant
def check_char(ch):
    if ch.lower() in "aeiou":
        print("Vowel")
    else:
        print("Consonant")

check_char("a")


#8. Largest Among Three Numbers
def largest(a, b, c):
    return max(a, b, c)

print(largest(10, 50, 30))


#9. Sum from 1 to 100
def sum_100():
    total = sum(range(1, 101))
    return total

print(sum_100())


#10. Multiplication Table
def table(n):
    for i in range(1, 11):
        print(f"{n} x {i} = {n*i}")

table(5)


#11. Square of a Number
def square(n):
    return n * n

print(square(4))


#12. Factorial Using Loop
def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    return fact

print(factorial(5))


#13. Prime Number
def is_prime(n):
    if n < 2:
        return False

    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            return False
    return True

print(is_prime(11))


#14. Sum of Digits
def digit_sum(n):
    total = 0
    while n > 0:
        total += n % 10
        n //= 10
    return total

print(digit_sum(123))


#15. Sum from 1 to n
def sum_n(n):
    return sum(range(1, n + 1))

print(sum_n(10))


## List in Python

#1. Create and Print List
numbers = [1,2,3,4,5,6,7,8,9,10]
print(numbers)


#2. Largest Element
numbers = [10, 20, 5, 40, 15]
print(max(numbers))


#3. Smallest Element
numbers = [10, 20, 5, 40, 15]
print(min(numbers))


#4. Sum of Elements
numbers = [10,20,30,40]
print(sum(numbers))


#5. Average of Elements
numbers = [10,20,30,40]
avg = sum(numbers) / len(numbers)
print(avg)


#6. Count Even Numbers
numbers = [1,2,3,4,5,6,7,8]
count = 0

for i in numbers:
    if i % 2 == 0:
        count += 1

print(count)


#7. List of Odd Numbers
numbers = [1,2,3,4,5,6,7,8]

odd = []

for i in numbers:
    if i % 2 != 0:
        odd.append(i)

print(odd)
#8. Element Exists or Not
numbers = [10,20,30,40]

x = 20

if x in numbers:
    print("Found")
else:
    print("Not Found")
#9. Reverse List Without reverse()
numbers = [1,2,3,4,5]

rev = []

for i in range(len(numbers)-1, -1, -1):
    rev.append(numbers[i])

print(rev)
#10. Second Largest Element
numbers = [10,20,30,40,50]

numbers.sort()

print(numbers[-2])


## Python Dictionaries

#1. Student Dictionary
student = {
    "name": "Mahipal",
    "age": 20,
    "city": "Jaipur"
}

print(student)
#2. Print All Keys
student = {"name":"Mahipal","age":20,"city":"Jaipur"}

for key in student.keys():
    print(key)
#3. Print All Values
student = {"name":"Mahipal","age":20,"city":"Jaipur"}

for value in student.values():
    print(value)
#4. Add New Key-Value Pair
student = {"name":"Mahipal"}

student["age"] = 20

print(student)
#5. Update Existing Value
student = {
    "name":"Mahipal",
    "age":20
}

student["age"] = 21

print(student)
#6. Check Key Exists
student = {
    "name":"Mahipal",
    "age":20
}

if "age" in student:
    print("Key Exists")
else:
    print("Key Not Exists")
#7. Remove Key-Value Pair
student = {
    "name":"Mahipal",
    "age":20
}

student.pop("age")

print(student)
#8. Count Total Pairs
student = {
    "name":"Mahipal",
    "age":20,
    "city":"Jaipur"
}

print(len(student))
#9. Print Keys and Values
student = {
    "name":"Mahipal",
    "age":20,
    "city":"Jaipur"
}

for key, value in student.items():
    print(key, ":", value)
#10. Student with Highest Marks
marks = {
    "Ravi": 80,
    "Amit": 95,
    "Sohan": 88
}

top_student = max(marks, key=marks.get)

print("Highest Marks Student:", top_student)
print("Marks:", marks[top_student])

