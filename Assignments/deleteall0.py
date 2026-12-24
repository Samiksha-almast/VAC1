def deleteAllOccurrences(arr: List[int], X: int) -> List[int]:
    result=[]
    for num in arr:
        if num!=X:
            result.append(num)
    while len(result)<len(arr):
        result.append(0)
    return result