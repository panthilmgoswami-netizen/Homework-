#typing the the amount of tempreture and storing it it in an variable
tempreture1=int(input("Enter the tempreture of day one: "))
#using if statement to determine that whether wearing sweater is usefull or useless
if tempreture1<30:
    print("It is good to wear a sweater.")
if tempreture1>30:
    print("It is too hot to wear a sweater.")
else:
    print("We can wear sweater if we want or if we dont want.")