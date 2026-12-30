list_temps = []
high_count = 0

while len(list_temps) < 5:
    value = input(f"Temperature: ")

    if value == "":
        break

    list_temps.append(int(value))

for temp in list_temps:
    if temp >= 85:
        high_count += 1
        print(f"OVERHEATING WARNING!!!")

print(len(list_temps))
list_temps.sort()
print(f"Lowest Temp: ", list_temps[0], f"Highest Temp: ", list_temps[-1])
print(f"Average Temperature: ", sum(list_temps)/len(list_temps)) #Average Temp

if high_count > 3:
    print(f"Failure!")