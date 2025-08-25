start = 0
end = 10

previous_number = 0

print("Current Number | Previous Number | Sum")

for Current_number in range(start, end):
    total = Current_number + previous_number
    print(f"{Current_number : <15}{previous_number:<19}{total}")
    previous_number=Current_number