#Drink organizer (CREATE TASK)
#The purpose of my program is to help users choose a healthy drink choice and be able to understand drink nutrition facts.

#Init

import pandas as pd
data =  pd.read_csv('Beverages Nutrition - Sheet1.csv')

name = data["Name"].tolist()
type = data["Type"].tolist()
sufr = data["Sugar Free?"].tolist()
cal = data["Calories"].tolist()
fat = data["Fat (g)"].tolist()
carb = data["Carbohydrate (g)"].tolist()
sug = data["Sugars (g)"].tolist()
salt = data["Sodium (mg)"].tolist()
caf = data["Caffeine (mg)"].tolist()
serv = data["Serving Description (fl oz)"].tolist()
weig = data["200 Calorie Weight (g)"].tolist()
filt = []

#Functions

def main():
    while True:
        print("----------------------------------------------------------------------------------------------------------------------------------------------")
        print("Welcome to the V-info Machine!! ")
        print("----------------------------------------------------------------------------------------------------------------------------------------------")
        pick = input("Do you want to pick a drink based on its (N)utrotional facts, (S)ugar content, (P)rotein content, or (E)xit: ").strip().lower() #first user input
        print("----------------------------------------------------------------------------------------------------------------------------------------------")
        #second user input options with result of second input
        if pick == "p":
            size = input("(N)o, (L)ow, (Me)dium, (H)igh, or (M)ax Protein? ").strip().lower()
            print("----------------------------------------------------------------------------------------------------------------------------------------------")
            protein(size)
        if pick == "n":
            pop =  input("What drink do you want the nutritional facts for? ").title()
            print("----------------------------------------------------------------------------------------------------------------------------------------------")
            drink(pop)
        if pick == "s":
            num = input("What is the most amount of grams of sugar you would like in your drink per serving? ")
            print("----------------------------------------------------------------------------------------------------------------------------------------------")
            sugar(num)
        if pick == "e":
            break
def drink(nam):
    for i in range(len(fat)):
        if nam in name[i]:   #Takes a look if the drink the user chose is in the array and then
            print(data.loc[[i]])    #Prints the drinks nutrition facts based on that
            return
    print("Item Not Found")
def sugar(amount):
    amount = int(amount)
    for i in range(len(fat)):
        if amount >= sug[i]:      #Takes an input value from the user, then
            print(data.loc[[i]])    #Prints all drinks with the input sugar value

def protein(much):
    if much == "n":
        for i in range(len(fat)):           #Presents drinks with no protein
            if prot[i]== 0:
                print(data.loc[i])

    if much == "l":
        for i in range(len(fat)):            #Presents drinks with "Low" protein
            if 0.01<= prot[i]<= 1:
                print(data.loc[i])
    if much == "me":
        for i in range(len(fat)):            #Presents drinks with "Medium" protein
            if 1.01<= prot[i]<= 5:
                print(data.loc[i])
    if much == "h":
        for i in range(len(fat)):           #Presents drinks with "High" protein
            if 5.01<= prot[i]<= 100:
                print(data.loc[i])
    if much == "m":
        for i in range (len(fat)):          #Presents the drink with the highest protein content
            if max(prot) == prot[i]:
                print(data.loc[i])

#Main

main()

# Sources of information

#Beverage nutrition Dataset
#Dataset shared by code.org
#Website Name: USDA Food Data Central
#URL:https://docs.google.com/spreadsheets/d/1NZ1lewmZOnAYEAVaHbcuTeG_kSOH300jKEwB__cd5r8/edit?gid=0#gid=0
#Dataset Source:https://fdc.nal.usda.gov

