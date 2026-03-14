color = (input("Enter the color :- "))

match color :
    case  "Green":
        print("Go")
    case  "Red":
        print("Stop")
    case  "Yellow":
        print("Look")
    case _:
        print("Color not match")    
