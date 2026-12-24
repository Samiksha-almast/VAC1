def rightShift(arr: List[int], K: int) -> List[int]:
    n=len(arr)
    result=[]
    for i in range(n):
        if i<K:
            result.append(0)
        else:
            result.append(arr[i-K])
    return result