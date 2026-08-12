# Variables data types in Python

# Example of integer, float, and complex data types

# int
price = 90
print (price)

# float
weight = 5.5
print (weight)

# complex
complex_num = 3 + 4j
print (complex_num)

# Example of Boolean data types

is_true = True
is_false = False
print (is_true)
print (is_false)

# Example of string data type

name = "Alice"
print (name)
print (name.count("A"))

# Example of list data type

Fruits= ["Banana", "Apple"]
print(Fruits[1])

Fruits.append("Mango")
print(Fruits)

Fruits.remove("Apple")
print(Fruits)

Fruits.insert(1, "Orange")
print(Fruits)

Fruits.pop(1)
print(Fruits)

Fruits.sort()
print(Fruits)

Fruits.reverse()
print(Fruits)

Fruits.clear()
print(Fruits)

Fruits= ["Banana", "Apple"]
Fruits2= ["Mango", "Orange"]
Fruits.extend(Fruits2)

# Example of tuple data type

Days= ("Monday", "Tuesday", "Wednesday")
print(Days[1])
print(Days.count("Monday"))
print(Days.index("Tuesday"))

# Example of set type
usernames = {"Alice", "Bob", "Charlie"}
print(usernames)
usernames.add("David")
print(usernames)

# Example of dictionary data type

GPS= {"Latitude": 40.7128, "Longitude": -74.0060}
print(GPS["Latitude"], GPS["Longitude"])

GPS["Altitude"] = 10
print(GPS)

GPS["GPSrate"] = 5
print(GPS)
