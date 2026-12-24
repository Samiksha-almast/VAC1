def deleteAtIndex(arr: List[int], P: int) -> List[int]:
    arr.pop(P)
    arr.append(0)
    return arr