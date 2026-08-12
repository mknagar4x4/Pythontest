# learning loops with python

# for loop with list
fruits = ["Apple", "Banana", "Mango"]

for fruit in fruits:
    print(fruit)


# for loop with list with index and value
fruits = ["Apple", "Banana", "Mango"]

for index, fruit in enumerate(fruits):
    print(index, fruit)

fruits = ["Apple", "Banana", "Mango"]

for i in range(len(fruits)):
    print(i, fruits[i])

# for loop with tupple
colors = ("Red", "Green", "Blue")

for color in colors:
    print(color)

#for loop with set
numbers = {10, 20, 30}

for number in numbers:
    print(number)

# for loop with dictionary key
student = {
    "name": "Alice",
    "age": 20,
    "city": "Delhi"
}

for key in student:
    print(key)

# for loop with dictionary value
student = {
    "name": "Alice",
    "age": 20,
    "city": "Delhi"
}

for value in student.values():
    print(value)

# for loop with dictionary key & value
student = {
    "name": "Alice",
    "age": 20,
    "city": "Delhi"
}

for key, value in student.items():
    print(key, ":", value)

# for loop with string
name = "Alice"

for letter in name:
    print(letter)

# for loop with range
for i in range(2):
    print(i)

Number = int(input("Enter a number: "))
print("The number is:", Number)

