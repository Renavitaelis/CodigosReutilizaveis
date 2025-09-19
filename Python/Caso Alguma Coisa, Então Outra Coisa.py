print ('Aqui, vamos aprender a usar o "se/caso"')
batata = float(input('Numa escala de 0 a 10, qual o nível da sua dor? '))
if batata >=8 :
	print ('Está com muita dor')
elif batata < 8 and batata > 5 :
  print ('Está com dor, mas não muita')
elif batata == 0 :
  print('Que ótimo, não sente dor')
else :
		print ('Quase não sente')
print ('\nLembre-se, todo "se não" deve estar alinhado ao seu "se"')
print ('Um elif pode existir sem um else, mas não pode existir sem um if')
print ('elif serve para testar multiplas situações')
