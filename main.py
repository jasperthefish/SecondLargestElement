array = []
array_length = int(input("Enter the length of the array: "))
for p in range(array_length):
    element = int(input("Enter an element: "))
    array.append(element)
array.sort()

print(f"In the array {array}, the largest number is {array[array_length-1]} and the second largest number is {array[array_length-2]}.")