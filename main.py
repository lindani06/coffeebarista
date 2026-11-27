#COFFEE SHOP
#BUILD A ROBOT BARISTA

print("Hello, welcome to Lindoe coffee!!")
name=input("What is your name?\n").upper()

if name == "Ben":
    ask=input("Are you evil: ")
    if ask == "yes":
        print("You not welcome evil Ben!! go out.")
        exit()
    
    else:   
        print("Ohh! you the good Ben, come in please.")

else:   
    print("Hello,", name, "thank you so much for coming!")

menu = "Black coffee, Espresso, Latte, Tea"

print(name, "What would you like from our menu today? Here is what we are serving.\n", menu )

order=input()
if order== "Black coffee":
    price = 8
elif order== "Espresso":
    price= 6
elif order== "Latte":
    price= 5
elif order == "Tea":
    price= 3
else:
    print("Sorry, we dont serve that\n" + "Have a great day, goodbye")
    price=0
    exit()

print("That will be $" + str(price))
    
ask= int(input("How many many would you like?\n"))
total= price * ask  
print("Thank you, Your total is : $"+str(total))

print("OK", name, "we will have your",ask,order+"'s","ready")



name=input("name is:")
if not name == "Ben":
     print("You not welcome evil ben!! go out.")
else:   
     print("Ohh! you the good ben, come in please.")

if not name == "ben":
   print ("good")
else :
    print("bad")        