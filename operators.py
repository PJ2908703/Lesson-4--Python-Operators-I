field1 = 6767
field2 = 2222
field3 = 2267
field4 = 6722
field5 = 2200
field6 = 6700
field7 = 67
field8 = 22

total = field1 + field2 + field3 + field4 + field5 + field6 + field7 + field8

average = total/5

print("Total harvest     :", total, "kg")
print("Average per field :", average,"kg")

price_per_kg = 20

earnings = price_per_kg*total
print("Total earnings   :TK", earnings)

bags = total //25
leftover = total%25

print("Total bags    :", bags)
print("Leftovers     :",leftover)


last_year = 1000
print("Better than last year? :",total>last_year)
print("Same as Last year? :",total==last_year)
print("At least as good? :",total>=last_year)

total+=30
print("After bonus crop :", total,"kg")

total-=15

print("After seed reserves :", total,"kg")
print("Final bags packed:", bags)