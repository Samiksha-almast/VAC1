def partition(arr, low, high):

    pivot = arr[low]

    i = low + 1
    j = high

    while True:

        # Find element greater than pivot
        while i <= high and arr[i] <= pivot:
            i += 1

        # Find element smaller than pivot
        while arr[j] > pivot:
            j -= 1

        # If pointers cross, stop
        if i >= j:
            break

        # Swap elements
        arr[i], arr[j] = arr[j], arr[i]

    # Place pivot in correct position
    arr[low], arr[j] = arr[j], arr[low]

    return j


def quick_sort(arr, low, high):

    if low < high:

        # Find pivot position
        p = partition(arr, low, high)

        # Sort left sub-array
        quick_sort(arr, low, p - 1)

        # Sort right sub-array
        quick_sort(arr, p + 1, high)


# Main program
arr = [6, 7, 70, 3, 2, 90, 45, 2]

print("Original Array:", arr)

quick_sort(arr, 0, len(arr) - 1)

print("Sorted Array:", arr)