# Convert a number to Roman numerals
unid = ["","I" ,"II","III","IV","V" ,"VI" ,"VII" ,"VIII" ,"IX"]
dec = ["","X" ,"XX","XXX" ,"XL" ,"L" ,"LX" ,"LXX" ,"LXXX" ,"XC"]
cent = ["","C" ,"CC"  ,"CCC" ,"CD" ,"D" ,"DC" ,"DCC" ,"DCCC" ,"CM"]
n = int(input("Enter a number: "))

u = n % 10
d = (n // 10) % 10
c = (n // 100) % 10 
# tomo las centenas, decenas y unidades y veo el divisor por 10
roman = cent[c] + dec[d] + unid[u]
print("The number in Roman numerals is:", roman)