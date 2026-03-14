username = (input("Enter your username: "))
password = (input("Enter your password: "))

if (username == "admin") and (password == "pass"):
    print("Its login")

else :
    if (username != "admin") :
       print ("its wrong username") 
    else:
        print ("its wrong password ")
        


