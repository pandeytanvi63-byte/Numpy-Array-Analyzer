import numpy as np

n = int(input("Enter number of elements: "))
numbers = list(map(int, input("Enter the elements separated by spaces: ").split()))
if len(numbers) != n:
    print(f"Error: expected {n} numbers but got {len(numbers)}")
else:
    arr = np.array(numbers)
    print("Maximum:", np.max(arr))
    print("Minimum:", np.min(arr))
    print("Mean:", format(np.mean(arr), ".2f"))
    print("Elements at indices 1, 3, 5, ...:", arr[1::2])

    result = arr + 5
    print("Array after adding 5:", result)