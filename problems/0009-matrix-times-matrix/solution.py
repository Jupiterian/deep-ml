def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    if len(a[0]) != len(b):
        return -1
    ## get b_transpose for simplicity's sake
    b_transpose = []
    for i in range(0, len(b[0])):
        col = []
        for row in b:
            col.append(row[i])
        b_transpose.append(col)

    # Test: return b_transpose

    product = []
    for row in a:
        pRow = []
        # forgot that i should use b_transpose for so long lmfao
        for row2 in b_transpose:
            element = 0
            for i in range(0, len(a[0])):
                element+=(row[i]*row2[i])
            pRow.append(element)
        product.append(pRow)
    return product