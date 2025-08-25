def is_first_and_last_same(number):
    if len(number) == 0:
        return False
    return number[0] == number[-1]

sample_list = [10,20,30,40,10]
Result = is_first_and_last_same(sample_list)
print("Resulat:",Result)