# 1) Create dictionaries

# Empty dictionary
empty_dict = {}

# Dictionary with integer keys
int_keys_dict = {1: "One", 2: "Two", 3: "Three"}

# Dictionary with mixed keys
mixed_dict = {"name": "Sukanya", 1: "ID", (2, 3): "Tuple Key"}

# Simple details dictionary
student = {
    "name": "Sukanya",
    "age": 22,
    "course": "BTech"
}

print("Initial Dictionaries:")
print("Empty:", empty_dict)
print("Integer Keys:", int_keys_dict)
print("Mixed Keys:", mixed_dict)
print("Student:", student)


# 2) Access values

# Using dict[key]
print("\nAccess using dict[key]:", student["name"])

# Using get()
print("Access using get():", student.get("age"))


# 3) Update and add

# Update existing key
student["age"] = 23

# Add new key-value pair
student["city"] = "Bangalore"

print("\nAfter update and add:", student)


# 4) Remove and clear

# Remove a key using pop()
student.pop("course")
print("\nAfter pop:", student)

# Access a value using get()
print("Access after pop (course):", student.get("course"))  # will return None

# Clear all items
student.clear()
print("After clear:", student)