def leftShift(arr: List[int], K: int) -> List[int]:
    n=len(arr)
    result=[]
    for i in range(n):
        if i+K<n:
            result.append(arr[i+K])
        else:
            result.append(0)
    return result