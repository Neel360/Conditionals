cost_price = int(input("How much did this cost? "))
selling_price = int(input("How much are you selling it for? "))

if (selling_price - cost_price) > 0:
    print(f"You have made a profit of {selling_price - cost_price}! :)")
elif (selling_price - cost_price) < 0:
    print(f"You have made a loss of {selling_price - cost_price}! :(")
elif (selling_price - cost_price) == 0:
    print(f"You have not gained/lost any money! :|")
else:
    print("Invalid")