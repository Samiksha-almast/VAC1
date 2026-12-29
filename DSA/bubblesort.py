def bubble_sort(arr):

    n = len(arr)

    # Compare adjacent elements
    for i in range(n):

        for j in range(0, n-i-1):

            # Swap if elements are in wrong order
            if arr[j] > arr[j+1]:

                arr[j], arr[j+1] = arr[j+1], arr[j]

    return arr


def binary_search(arr, key):

    low = 0
    high = len(arr) - 1

    while low <= high:

        mid = low + (high - low) // 2

        if arr[mid] == key:
            return mid

        elif arr[mid] < key:
            low = mid + 1

        else:
            high = mid - 1

    return -1


# Main program

arr = list(map(int, input("Enter array elements: ").split()))

sorted_arr = bubble_sort(arr)

print("Sorted array:", sorted_arr)

# Binary Search

key = int(input("Enter element to search: "))

result = binary_search(sorted_arr, key)

if result != -1:
    print("Element found at index:", result)

else:
    print("Element not found")