salary= float(input("Enter your Salary: "))

if ( salary < 30000):
    print ("5 % of salary is :",5 /100*salary)

elif (salary >= 30000 )and (salary <= 70000):
    print ("15 % of salary is :",15/100*salary) 

else:
    print ("25 % of salary is :", 25/100*salary)

