total = 0
total_item = []

while True:
    print("\n----- CUISINE MENU -----")
    print("1. Gujarati")
    print("2. Mexican")
    print("3. Chinese")
    print("4. Punjabi")
    print("5. Exit")

    choice = int(input("Select Cuisine: "))

    if choice == 1:
        print("\nGujarati Menu")
        print("1. Dhokla - Rs 20")
        print("2. Thepla - Rs 50")

        item = int(input("Select items"))
        qty = int(input("Enter Quantity"))

        if item == 1:
            total_item.append("Dhokla")
            total += 20 * qty 
        else :
            total_item.append("Thepla")
            total += 50 * qty
    elif choice == 2:
        print("\nMexican Menu")
        print("1. Tacos - Rs 70")
        print("2. Burrito - Rs 90")

        item = int(input("Select Item: "))
        qty = int(input("Enter Quantity: "))

        if item == 1 :
            total_item.append("Tacos")
            total += 70 * qty 
        else :
            total_item.append("Burrito")
            total += 90 * qty
    elif choice == 3:
        print("\nChinese Menu")
        print("1. Chinese Bhel - Rs 50")
        print("2. Noodles - Rs 40")

        item = int(input("Select Item: "))
        qty = int(input("Enter Quantity: "))

        if item == 1:
            total_item.append("Chinese Bhel")
            total += 50 * qty
        elif item == 2:
            total_item.append("Noodles")
            total += 40 * qty

    elif choice == 4:
        print("\nPunjabi Menu")
        print("1. Punjabi Chole - Rs 60")
        print("2. Punjabi Paneer - Rs 30")

        item = int(input("Select Item: "))
        qty = int(input("Enter Quantity: "))

        if item == 1:
            total_item.append("Punjabi Chole")
            total += 60 * qty
        elif item == 2:
            total_item.append("Punjabi Paneer")
            total += 30 * qty

    elif choice == 5:
        break
    
    else :
        print("Invalid choice")

print("\nSelected Items:", total_item)
print("Total Bill Amount ->", total)
print("Thank you 😊")


            
