def replaceNegative(arr: List[int]) -> List[int]:
    for i in range(len(arr)):
        if arr[i] < 0:
            arr[i] = 0

    return arr