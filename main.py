val1 = 7
val2 = 5.5
val3 = "Hello"
val4 = True

val1 = str(val1)
print("This is now a string:" + val1)
val1 = float(val1)
print(val1)
val1 = bool(val1)
print(val1)

#An integer can be converted into a float, string, or boolean value.

val2 = int(val2)
print(val2)
val2 = str(val2)
print("This is now a string:" + val2)
val2 = bool(val2)
#A float can be converted into an integer, string, or boolean value.

val3 = int(val3)
print(val3)
val3 = float(val3)
print(val3)
val3 = bool(val3)
print(val3)

#A string can be converted into a boolean value, but NOT a string or integer value (unless the string was a number intself, not a phrase)

val4 = int(val4)
print(val4)
val4 = float(val4)
print(val4)
val4 = str(val4)
print(val4)

#A boolean value can be converted into an integer, a string, and a float.