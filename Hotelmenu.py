#Define the menu of restaurant 
menu = {
    'Pizza':50,
    'Pasta':60,
    'Burger':60,
    'Salad':80,
    'Coffee':90,
    
}
#Greet
print("Welcome to APPNA Restaurant")
print("Pizza: Rs50\n Pasta:Rs60\n Burger:Rs60\n Salad:Rs80\n Coffee:Rs90")

Order_Total = 0


Item_1 = input("Enter the name of Item you want to order = ")
if Item_1 in menu:
    Order_Total += menu[Item_1]     #0 + 50
    print(f"Your Item {Item_1} has been added to your order")

else:
    print(f"Please order something else we can server you")

Another_Order = input("Do you want to add another item? (yes/no)")
if Another_Order == "yes":
    Item_2 = input("Enter the name of second item = ")
    if Item_2 in menu:
       Order_Total += menu[Item_2]
       print(f"Item {Item_2} has been added to order")
    else:
       print(f"Ordered item {Item_2} is not avaialable!")

print(f"The Total amount of items to pay is {Order_Total}")

print("***Thak you***")






