Age = int(input("Enter your age: "))

if   (Age <= 13):
    print("Child")                # The gap of beginning of print is called Indentation
elif (Age >= 13) and (Age <= 18):
    print("Teenager")
elif (Age <= 18):
    print("Adult") 
else :
    print("Elders")           