def secondLargest(arr: List[int]) -> int:
    unique = list(set(arr))

    unique.sort(reverse=True)

    if len(unique) < 2:
        return -1

    return unique[1]