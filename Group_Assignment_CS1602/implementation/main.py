import minimatrix as mm


# Test 6
def min2mul(m, n):
    X = mm.nrandom((m, n))
    w = mm.nrandom((n, 1))
    e = mm.nrandom((m, 1))
    e = e - mm.Matrix(dim=(m, 1), init_value=e.sum().data[0][0] / m)
    Y = X.dot(w) + e
    res1 = (X.T()).dot(X)
    res2 = res1.inverse()
    res3 = res2.dot(X.T())
    w_esti = res3.dot(Y)
    return w - w_esti

print(min2mul(1000,100))
