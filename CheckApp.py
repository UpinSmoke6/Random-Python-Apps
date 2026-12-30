list_num = [0] * 8 # Creates a list of 8 numbers

#For loop to assign 8 numbers via input
for i in range (8):
    list_num[i] = int(input(f"Enter Number {i + 1}: "))

#Conditionals of 2 19's and 3 5's
condition1 = list_num.count(19) == 2
condition2 = list_num.count(5) == 3


#If Statements
if condition1:
    print(True)
else:
    print(False)

if condition2:
    print(True)
else:
    print(False)

if condition1 and condition2:
    print(True)
else:
    print(False)

#Print list
print(list_num)