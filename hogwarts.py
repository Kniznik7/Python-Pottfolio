#hogwarts
#This program prompts user for a name and assigns that name to a house
#init
import time
import random

#Functions
def main():
    print("Welcome to Hogwats")
    name = input("What is thy name: ")
    time.sleep(1)
    print("..")
    time.sleep(1)
    print("....")
    time.sleep(1)
    print("......")
    print(house(name)) #house(name) will return one of the four houses
def house(name):
    if name == "Harry" or name == "Ron" or name == "Hermione":
        return ("Gryffindor")
    if name == "Newt" or name == "Nymphadora" or name == "Pomona":
        return ("Hufflepuff")
    if name == "Luna" or name == "Cho" or name == "Filius":
        return ("Ravenclaw")
    if name == "Voldemort" or name == "Draco" or name == "Severus":
        return ("Slytherin")
    else:
        num = int(random.randint(1,4))
        if num == (1):
            return ("Gryffindor")
        elif num == (2):
            return ("Hufflepuff")
        elif num == (3):
            return ("Ravenclaw")
        elif num == (4):
            return ("Slytherin")
#main
main()
