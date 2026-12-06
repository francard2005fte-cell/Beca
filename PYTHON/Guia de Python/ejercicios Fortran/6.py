import math
def pol(r, theta):

    x = r * math.cos(theta)
    y = r * math.sin(theta)
    print("The Cartesian coordinates are: (", x, ",", y, ")") 
    return x, y

r = int(input("Enter the radius: "))
theta = (int(input("Enter the angle in degrees: "))) * 2*math.pi / 360
pol(r,theta) 
