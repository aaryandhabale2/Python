Text = ("coding in python is fun")
sum = 0
vowels = ['a','e','i','o','u']
for char in Text:
    if(char in vowels):
        sum  +=1
print(f"there are {sum} vowels in this sentences")        