# b)

def value(a, k):
    w = 0
    for i in range(k + 1):
        w = w * 2 + a[i]
    return w

print(value([1,0,0,1,0,0], 5))