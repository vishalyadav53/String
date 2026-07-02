def frequency(s):
    freq = {}

    for c in s:
        freq[c] = freq.get(c, 0) + 1

    for key, value in freq.items():
        print(f"{key} = {value}")


# Example
frequency("ccdddaaab")