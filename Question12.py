numbers = [10,20,45,60,120,155,30,40,50]

for num in numbers:
    if num > 150:
        break
    if num % 5 == 0:
        print(num)