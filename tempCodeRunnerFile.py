menu = {
    'Pizza':80,
    'Coffee':30,
    'Cold Drink':50,
    'Patties':60,
    'Noodle':100,
    'Pasta':100,
}
print("You Are Welcome To Our Cafe")
print("What would you like to order today?")
print("Pizza: Rs 80\nCoffee: Rs 30\nCold Drink: Rs 50\nPatties: Rs 60\nNoodle: Rs 100\nPasta: Rs 100")

order_total = 0
item_1 =input("Enter the name of item you want to order : ")
if item_1 in menu:
    order_total  += menu[item_1] 
    print(f"Your item {item_1} has been added to your order")
else:
    print(f"Ordered item {item_1} is not avalaible yet!")

another_order = input("Do you want to add another item? (Yes/No) ")
if another_order == "Yes":
    item_2 =input("Enter the name of item you want to order : ")
    if item_2 in menu:
        order_total += menu[item_2]
        print(f"Your item {item_2} has been added to your order")
    else:
        print(f"Ordered item {item_2} is not avalaible")

print(f"The total amount of items to pay {order_total}")



