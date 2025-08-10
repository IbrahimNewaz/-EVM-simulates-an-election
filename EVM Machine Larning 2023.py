# Making A Robot for Electronic Voting Machine

print("Hello !!! Welcome To Electronic Voting Center ")
print("Dhaka WASA 9.NO Word ")
print("House Number From 221 To 298 \n")
house_number = int(input("Just Type Your House Number \n"))

if house_number >=221 and house_number <=298:
    print("Welcome to Center Sir!!!")
else:
    print("This is Not Your Voting Center Sir !!!")
    exit()

name = input("Type Your Name Below Please \n").strip().upper()
NID = int(input("Type Your NID Below Please \n"))
address = input("Type Your Full Address Below Please \n").strip().upper()
print("Be Advice " + name + " We Are Checking Your Giving Information")
print("Checking Has Been Done")

birth_year = input("Type Your Birth Year From Your NID Card Below Please \n")
age = 2025 - int(birth_year)
print(name + " You are " + str(age) + " Years Old \n ")

if age > 18:
    print("Welcome !!! " + name + " You Are The Eligible For Casting Your Vote ")

else:
    print("Sorry !!! " + name + " You Are Not The Eligible For Casting Your Vote ")
    exit()

print("For Casting Your Vote You Have To Choose Your Favorite Mark  ")
print("For The BAL You Have To Choose The '' A '' And For The BNP You Have To Choose The '' B '' ")

bal = "A"
bnp = "B"

casting_vote = input(name + " Type Your Favorite Mark ( A / B ) \n").strip().upper()

if casting_vote == "A":
    print("Thank You! For Your Vote. You Are Choosing As Your Favorite Mark Is 'A' ")
    print(name + " Your Vote Counting For BAL. Get Your Vote Casting Confirmation Slip Now")
else:
    print("Thank You! For Your Vote. You Are Choosing As Your Favorite Mark Is 'B' ")
    print(name + " Your Vote Counting For BNP. Get Your Vote Casting Confirmation Slip Now")


print("Be Advice " + name + " If Your Voting is Done , Don't Stay In Here Please ...")
print("Your Good Citizenship Will be Highly Appreciate Thank You. ")
exit()