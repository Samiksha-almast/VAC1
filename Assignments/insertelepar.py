def  insertAtPosition(arr: List[int], X: int, P: int) -> List[int]:
    arr.insert(P,X)
    arr.pop()
    return arr