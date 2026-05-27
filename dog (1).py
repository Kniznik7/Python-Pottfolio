#Dog Breed (CREATE TASK)
#The purpose of my program is to help users choose a dog breed that meets their needs.

#Init
import webbrowser
import pandas as pd
data =  pd.read_csv('Dogs G.csv')
name = data["Name"].tolist()
breed = data["Breed Group"].tolist()
purp = data["BredFor"].tolist()
minw = data["Minimum Weight"].tolist()
maxw = data["Maximum Weight"].tolist()
minls = data["Minimum Life Span"].tolist()
maxls = data["Maximum Life Span"].tolist()
maxh = data["Maximum Height"].tolist()
minh = data["Minimum Height"].tolist()
temp = data["Temperament"].tolist()
pic = data["Image"].tolist()
filt = []
#Functions
def main():
    while True:
        pick = input("Do you want to pick a dog based on (Size),(Temperment), (Purpose), or (Exit):")
        if pick == "Size":
            size = input("Tiny, Small, Medium, or Large? ")
            GDS(size)
        if pick == "Temperment":
            breed =  input("What breed would you like? ")
            yuh(breed)
        if pick == "Purpose":
            bru = input("What purpose do you want from the dog? ")
            trt(bru)
        if pick == "Exit":
            break
def GDS(size):
    if size == "Tiny":
        for i in range (len(maxw)):
            if minw[i]<= 10:
                filt.append([i])
        print(filt)
        filt.clear()
        print(data.loc[[0,29,43,48,67,70,71,79,83,92,95]])
    if size == "Small":
        for i in range (len(maxw)):
            if 11<= minw[i] <= 25:
                filt.append([i])
        print(filt)
        filt.clear()
        print(data.loc[[8,11,16,18,20,28,32,37,39,42,47,56,76,78,80,82,87]])
    if size == "Medium":
        for i in range (len(maxw)):
            if 26 <= minw[i] <= 60:
                filt.append([i])
        print(filt)
        filt.clear()
        print(data.loc[[1,2,5,6,10,13,14,15,17,21,22,26,31,33,35,40,44,45,46,49,51,52,53,54,57,58,60,61,62,65,66,68,72,75,85,86,88,91,96,97,98,99]])
    if size == "Large":
        for i in range (len(maxw)):
            if minw[i]>= 60:
                filt.append([i])
        print(filt)
        filt.clear()
        print(data.loc[[3,4,7,9,12,19,23,24,25,27,30,34,36,38,41,50,59,63,64,69,73,74,77,81,89,90,93]])

def yuh(breed):
    for i in range(len(minh)):
        if breed in name[i]:
            filt.append([i])
            webbrowser.open(pic[i])
            print(temp[i])
    if len(filt) == 0:
        print("No dog found")
    else:
        print(filt)
    filt.clear()


def trt(bru):
    for i in range(len(temp)):
        if bru in purp[i]:
            print(name[i])



#Main
main()



#Dog Dataset
#Website Name: Code.org
#URL: https://code.org/en-US
#Dataset Source:https://thedogapi.com/en
