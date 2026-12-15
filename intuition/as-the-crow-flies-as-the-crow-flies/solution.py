from math import sqrt
def distance(a, b):
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    l = []
    for i in range( len(a) ):
        x = a[i] - b[i];
        l.append(x)
    # return how far apart they are
    ans = 0
    for i in range(len(l)):
        ans += pow( l[i], 2);
    return sqrt(ans)
    pass
