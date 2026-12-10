inventory = {
    "Laptop": 10,
    "Mouse": 30,
    "Keyboard": 10
}

item = input("Enter item: ")

if item in inventory:
    print("Available:", inventory[item])
else:
    print("Item not found")