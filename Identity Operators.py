a = [10, 20, 30]
b = a
c = [10, 20, 30]

print(a is b)
print(a is c)
print(a == c)


# Why?
# - a is b → Both variables refer to the same list object.
# - a is c → They refer to different list objects.
# - a == c → Their contents are equal.
# Remember:
# - == checks whether values are equal.
# - is checks whether both variables refer to the same object.
