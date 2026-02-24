# menu_management.py

def add_item(menu, item):
    if item not in menu:
        menu.append(item)
    return menu


def remove_item(menu, item):
    if item in menu:
        menu.remove(item)
    else:
        print(item, "not found in menu.")
    return menu


def check_availability(menu, item):
    if item in menu:
        return item + " is available"
    else:
        return item + " is not available"


menu = ["Pizza", "Burger", "Pasta", "Salad"]

menu = add_item(menu, "Tacos")
menu = remove_item(menu, "Salad")

print("Updated menu:", menu)
print("Availability:", check_availability(menu, "Pizza"))