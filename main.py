def one_odd_occurrence(arr):
    result = 0
    for num in arr:
        result ^= num
    return result   


array = []
array_size = int(input("Enter the size of the array: "))  
for i in range(array_size):
    element = int(input(f"Enter element {i + 1}: "))  
    array.append(element) 

print("number of 1 odd occurences is:", one_odd_occurrence(array))
