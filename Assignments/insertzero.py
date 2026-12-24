def insertZeroAfterEveryElement(arr: List[int] ) -> List[int]:
    result=[]
    for num in arr:
        result.append(num)
        result.append(0)
    return result[:len(arr)]