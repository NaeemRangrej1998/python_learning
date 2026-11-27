numbers = [34,54,67,21,78,97,45,44,80,19]
total = 0
for num in numbers:
   if num%2 == 0:
      total = total + num
      print (num)

print ("total of odd number",total)

#rang function

for num in range(1,11):
   print (num,end='')

for num in range(1,11,2):
   print (num)