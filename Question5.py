list1 = [10,21,32,43,54,65]
list2 = [11,22,33,44,55,66]

odd_index_elements = [list1[i] for i in range(len(list1)) if i % 2 != 0]

even_index_elements = [list2[i] for i in range(len(list2)) if i % 2 == 0]

third_list = odd_index_elements + even_index_elements

print("Third List:",third_list)