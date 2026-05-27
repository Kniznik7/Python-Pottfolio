#Kacper
#Nickname
#Students ask the user a few questions about preferences give an outcome
#Fuctions
def nickname():
    print("Welcome to the Nickname Generator!!!")
    #collect 1st input from user
    temp = input("Do you prefer summer or winter? ")
    if temp == "winter":
        sweet = input("Do you prefer snow or hail? ")
        if sweet == "snow":
            drink = input("Do you prefer tea or coffee? ")
            if drink == "tea":
                print("Your nickname is Noelle!")
            else:
                print("Your nickname is Gabriel! ")
        else:
            weather = input("Do you prefer ice or water? ")
            if weather == "ice":
                print("Your nickname is Frost! ")
            else:
                print("Your nickname is Bianca! ")

    if temp == "summer":
        sweet = input("Do you prefer sun or rain? ")
        if sweet == "sun":
            drink = input("Do you prefer heat or cold? ")
            if drink == "heat":
                print("Your nickname is Solana!")
            else:
                print("Your nickname is Skye! ")
        else:
            weather = input("Do you prefer silence or noise? ")
            if weather == "ice":
                print("Your nickname is Rowan! ")
            else:
                print("Your nickname is Marisol! ")

#Main
nickname()
