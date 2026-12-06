n = str(input("ingresa el nombre"))
a = str(input("ingresa el apellido"))
list = [n,a]
z = n[0]
x = a[0]
y= n[1:]
t= a[1:]
print("el nombre es:", z.upper() + y.lower() , x.upper() + t.lower() )
print(f"el nombre es:{n}, {a}")