a  = int(input('digite um número : '))
primeiroA= a
while a != 0 and a > 0 :
	print (a)
	a = a - 1
print (f'{a}\nChegamos a zero')
b = int(input('outro número, repita se quiser '))
while b != primeiroA and b > primeiroA :
  print (b)
  if b > primeiroA :
    b = b-1
  elif b == 0:
    break
while b < primeiroA :
  print (b)
  b = b+1
print (f'{b}\nEspero ter lhe ajudado, eu do futuro')
