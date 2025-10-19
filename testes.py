#função para calcular a nota de ctp
def cal_ctp(atp1,atp2):
	nota=(0.15*atp1 + 0.15*atp2)/0.3
	return nota 

# função para calcular a nota de cp
def cal_cp(api,apf):
	if api > apf: 
		c_pratica=(0.2*api+0.5*apf)/0.7
	else:
		c_pratica= apf 
	return c_pratica


def cal_calc(t1,t2,mt1,mt2):
	if (t1 + t2)/2 >= (mt1+mt2)/2:
		notaF = 0.5 * t1 + 0.5* t2
	else:
		notaF = 0.45* t1 + 0.45*t2 + 0.05*mt1 + 0.05*mt2
	return notaF



#pedir para escolher que media quer fazer
print ("Para fazer a média de FP prime 0; CALC prime 1; ALGA prime 2; IECI prime 3 e para ISD prime 4")
escolha = int(input(""))
if escolha == 0:
#para FP
	print("Vamos calcular a média de FP:")
	#ap1 é a retirada do t a mesma coisa com a variavel ai, é a retirada do p neste caso 
	ap1= float(input("Qual foi a nota de da atp1: "))
	ap2= float(input("Qual foi a nota de da atp2: "))
	ctp = cal_ctp(ap1,ap2)
	
	ai= float(input("Qual foi a nota de da api: "))
	af =float(input("Qual foi a nota de da apf: "))
	cp = cal_cp(ai,af)
	#este while serve para o programa não acabar, nem aceitar valores maiores que 20em qualquer nota
	while ap1 > 20 or ap2 > 20 or ai> 20 or af >20:
		print("Introduziste os números errados, não podem ser maiores que 20")
		ap1= float(input("Qual foi a nota de da atp1: "))
		ap2= float(input("Qual foi a nota de da atp2: "))
		ai= float(input("Qual foi a nota de da api: "))
		af =float(input("Qual foi a nota de da apf: "))
		ctp = cal_ctp(ap1,ap2)
		cp = cal_cp(ai,af)
	
	
	
	#cálculo da nota final de fp 
	notaFP = round(0.30 * ctp + 0.70* cp)
	print("A nota final de FP é {}".format(notaFP))

#nota para calc

elif escolha == 1:
#para calc
	print("Vamos calcular a média de CALC:")
	t1= float(input("Qual foi a nota do T1: "))
	t2 = float(input("Qual foi a nota do T2: "))
	mt1 = float(input("Qual foi a nota do MT1: "))
	mt2 = float(input("Qual foi a nota do MT2: "))
	nota_calc = cal_calc(t1,t2,mt1,mt2)
	print(nota_calc)



elif escolha == 2:
#para alga
	print("alga")


elif escolha == 3:
#para ieci
	print("ieci")


else:
#para ISD
	print("isd")

