i = 1

while ( i <= 10):
   if(i % 3 == 0):
      i += 1
      continue   # continue skip that number
   print(i)
   i += 1

print ("outside the loop")