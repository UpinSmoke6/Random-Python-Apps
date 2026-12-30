list_num = []

while len(list_num) != 8:
    value = input(f"Enter a number: ")

    if value == "":
        break

    list_num.append(int(value))

if len(list_num) == 8 and list_num.count(list_num[-4]) == 3:
    print(True)
else:
    print(False)
    print(len(list_num))

print(list_num[-4:-3])