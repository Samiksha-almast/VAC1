def countFreq(n: int, k: int) -> list[int]:
    freq={}
    for digit in str(n):
        digit=int(digit)
        freq[digit]=freq.get(digit,0)+1
    result=[]
    for digit in sorted(freq):
        if freq[digit]>=k:
            result.append(digit)
    return result