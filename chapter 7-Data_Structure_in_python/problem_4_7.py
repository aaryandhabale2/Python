t = (1,2,3,4,5,6,7,8,9,10)

even_tuple = tuple(x for x in t if x % 2 == 0)

odd_tuple = tuple(x for x in t if x % 2 != 0)

print( "Even number in tuple : ",even_tuple)
print("odd number in tuple : ",odd_tuple)
