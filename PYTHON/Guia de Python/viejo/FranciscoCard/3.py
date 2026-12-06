list_1 = [
    # [1, 1, 1],
    # [2, 2, 1],
    [3, 4, 5],
    ] 
x = list_1[0][0]
y = list_1[0][1]
z = list_1[0][2]

if x == y:
    if x == z :
        print("equilateral")
    else:
        print ("isoseles")
else :
    print ("scalene")