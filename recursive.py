def recursive_search(arr, target, index=0):

    if index >= len(arr):
        return -1

    if arr[index] == target:
        return index

    return recursive_search(arr, target, index+1)


numbers = [3,5,9,10,13,18]

num = int(input("Enter number: "))

result = recursive_search(numbers, num)

if result != -1:
    print("Found at index", result)
else:
    print("Not found")