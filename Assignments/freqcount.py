def countFreq(n: int) -> list[int]:
    # Write your solution here
    freq = [0] * 10
    while n > 0:
        digit = n % 10
        freq[digit] += 1
        n //= 10
    return freq