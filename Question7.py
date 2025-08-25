input_list = [1, 2, 3, 4, 5, 6, 7, 8, 9]

chunk_size = len(input_list) // 3

chunk1 = input_list[0:chunk_size]
chunk2 = input_list[chunk_size:2*chunk_size]
chunk3 = input_list[2*chunk_size:3*chunk_size]

chunk1_reversed = chunk1[::-1]
chunk2_reversed = chunk2[::-1]
chunk3_reversed = chunk3[::-1]

print("Reversed chunks:")
print(chunk1_reversed)
print(chunk2_reversed)
print(chunk3_reversed)
