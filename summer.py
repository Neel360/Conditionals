temp = int(input("How many degrees is it outside? (answer in celcius, only giving the number without the °C): "))

if temp <= 5:
    print("Wear a jacket and a jumper.")
elif temp <= 10:
    print("Wear a light jacket and a light jumper.")
elif temp <= 15:
    print("You dont need a jacket! Just wear a long-sleeves shirt.")
elif temp <= 30:
    print("Wear a t-shirt")
else:
    print("Invalid / Way too hot, so stay indoors with a t-shirt")