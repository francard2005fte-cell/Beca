import math
a = int(input("Enter a value for a: "))
b = int(input("Enter a value for b: "))
c = int(input("Enter a value for c: "))

D = b ** 2 - (4 * a * c)


if D >= 0:
    x1 = (-b + math.sqrt(D)) / (2 * a)
    x2 = (-b - math.sqrt(D)) / (2 * a)
    print("las raices reales de ",a,"x^2 + ",b,"x + ",c," son: x1 = ", x1, "y x2 = ", x2)
else:
     x1 = (-b + math.sqrt(-D) * 1j) / (2 * a)   
     x2 = (-b - math.sqrt(-D) * 1j) / (2 * a)   
     print("las raices reales de ",a,"x^2 + ",b,"x + ",c," son: x1 = ", x1, "y x2 = ", x2)
