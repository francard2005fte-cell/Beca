import math
r = int(input("Enter the radius: "))
theta = (int(input("Enter the angle in degrees: "))) * 2*math.pi / 360

x = r * math.cos(theta)
y = r * math.sin(theta)
print("The Cartesian coordinates are: (", x, ",", y, ")") 
