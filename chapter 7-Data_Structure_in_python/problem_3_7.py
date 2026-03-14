lst1 = list(map(int, input("Enter list: ").split(',')))
print(lst1)

lst2 = list(map(int,input("Enter list: ").split(',')))
print(lst2)

merge = lst1 + lst2 
merge.sort()
print(merge)








'''input() → takes input

split() → breaks by space

int → converts text to number

map() → applies int to every item

list() → makes it a list'''