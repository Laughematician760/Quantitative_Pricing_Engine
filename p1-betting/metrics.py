def max_drawdown(w):
    if len(w) < 1 or w[0] == 0 or not all(p >= 0 for p in w):
            raise ValueError("Prices list must be at least length one, have a nonzero first price, and have all entries nonnegative.")
    fraction_list = [0]
    peak = w[0]
    for i in range(len(w)-1):
        if peak <= w[i+1]:
            peak = w[i+1]
        else:
            fraction_list += [(peak-w[i+1])/peak]
    return max(fraction_list)

print(max_drawdown([1, 1.2, 0.9, 1.1, 0.6, 1.5]))   # expect 0.5
print(max_drawdown([1, 1, 2, 3, 3.5]))             # any non-decreasing path: expect 0