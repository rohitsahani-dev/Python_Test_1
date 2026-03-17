class car:
    def __init__(myObj,model,brand,year,price):
        myObj.model = model
        myObj.brand = brand
        myObj.year = year
        myObj.price = price

    def myModel(myObj):
        return (f"The car info are :\nModel : {myObj.model}\nBrand : {myObj.brand}\nYear : {myObj.year}\nPrice : {myObj.price}")

    def welcome(myObj):
        info = myObj.myModel()
        print(f"Welcome to our car store : \n{info}")

car1 = car("Corolla", "Toyota", 2020, "$19,500")
car1 = car("Model 3", "Tesla", 2020, "$37,990")
car2 = car("Model S", "Tesla", 2020, "$79,990") 

#we can also change the property
##car1.year = 2026
##print(car1.year)


print("We have three different cars please choose a model :")
print("Toyota : 1")
print("Tesla : 2")
print("Tesla 2 : 1")

n = input("Enter number : ")
if n==1:
    car1.welcome()
elif n==2:
    car2.welcome()
elif n ==3:
    car3.welcome()
else:
    print("Enter number between 1 to 3")
