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
	
#definir as funções para calc 	
def cal_calc(t1,t2,mt1,mt2):
	if (t1 + t2)/2 >= (mt1+mt2)/2:
		notaF = round(0.5 * t1 + 0.5* t2)
	else:
		notaF = round(0.45* t1 + 0.45*t2 + 0.05*mt1 + 0.05*mt2)
	return notaF

#nota de alga
def cal_alga(t1,t2):
	nota_al = round(0.5* t1 + 0.5 * t2)
	return nota_al

#para ieci
def cal_media (g1,g2,g3):
	media = (g1+g2+g3)/3
	return media

def cal_ieci(ga,ta,pf,te):
	nota_ie = round(0.2*ga + 0.3*ta + 0.3*pf +0.2*te)
	return nota_ie	


def cal_isd(tp1,tp2,tp3,s1,s2):
	nota_is = round(0.2*tp1+0.2*tp2+0.2*tp3+0.2*s1+0.2*s2)
	return nota_is


#pedir para escolher que media quer fazer

print ("Para fazer a média de FP prime 0; CALC prime 1; ALGA prime 2; IECI prime 3 e para ISD prime 4.")
print("As notas inseridas devem estar entre o 0 e o 20, para inserir casas decimais utiliza o ponto, não a vírgula.")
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
#este while serve para garantir que o programa não aceita números maiores que 20 nas notas nem simplesmente se desliga obrigando o utilizador a começar de novo	
	while ap1 > 20 or ap2 > 20 or ai> 20 or af >20:
		print("Introduziste os números errados, não podem ser maiores que 20.\nTenta outra vez:")
		ap1= float(input("Qual foi a nota de da atp1: "))
		ap2= float(input("Qual foi a nota de da atp2: "))
		ai= float(input("Qual foi a nota de da api: "))
		af =float(input("Qual foi a nota de da apf: "))
		ctp = cal_ctp(ap1,ap2)
		cp = cal_cp(ai,af)

#cálculo da nota final de fp	
	notaFP = round(0.30 * ctp + 0.70* cp)
	print("A nota final de FP é {}".format(notaFP))


elif escolha == 1:
#para calc
	print("Vamos calcular a média de CALC:")
	t1= float(input("Qual foi a nota do T1: "))
	t2 = float(input("Qual foi a nota do T2: "))
	mt1 = float(input("Qual foi a nota do MT1: "))
	mt2 = float(input("Qual foi a nota do MT2: "))
	nota_calc = cal_calc(t1,t2,mt1,mt2)
	while t1 > 20 or t2 > 20 or mt1> 20 or mt2 >20:
		print("Introduziste os números errados, não podem ser maiores que 20.\nTenta outra vez:")
		t1= float(input("Qual foi a nota do T1: "))
		t2 = float(input("Qual foi a nota do T2: "))
		mt1 = float(input("Qual foi a nota do MT1: "))
		mt2 = float(input("Qual foi a nota do MT2: "))
		nota_calc = cal_calc(t1,t2,mt1,mt2)
	
	print("A nota final de CALC é {}".format(nota_calc))
	


elif escolha == 2:
#para alga
	print("Vamos calcular a média de ALGA:")
	T1 = float(input("Qual foi a nota do T1: "))
	T2 = float(input("Qual foi a nota do T2: "))
	nota_alga = cal_alga(T1,T2)
	while T1 > 20 or T2 > 20:
		print("Introduziste os números errados, não podem ser maiores que 20.\nTenta outra vez:")
		T1 = float(input("Qual foi a nota do T1: "))
		T2 = float(input("Qual foi a nota do T2: "))
		nota_alga = cal_alga(T1,T2)
	print("A nota final de ALGA é {}".format(nota_alga))


elif escolha == 3:
#para ieci
	print("Vamos calcular a média de IECI:")
	g1= float(input("Qual foi a nota do Guião 1: "))
	g2= float(input("Qual foi a nota do Guião 2: "))
	g3= float(input("Qual foi a nota do Guião 3: "))
	media= cal_media(g1,g2,g3)
	ta = float(input("Qual foi a nota do Trabalho de aprofundamento: "))
	pf= float(input("Qual foi a nota do projeto final: "))
	te= float(input("Qual foi a nota do Teste: "))
	nota_ieci = cal_ieci(media,ta,pf,te)
	while g1 > 20 or ta > 20 or pf> 20 or te >20 or g2 > 20 or g3 > 20:
		print("Introduziste os números errados, não podem ser maiores que 20.\nTenta outra vez:")
		g1= float(input("Qual foi a nota do Guião 1: "))
		g2= float(input("Qual foi a nota do Guião 2: "))
		g3= float(input("Qual foi a nota do Guião 3: "))
		media= cal_media(g1,g2,g3)
		ta = float(input("Qual foi a nota do Trabalho de aprofundamento: "))
		pf= float(input("Qual foi a nota do projeto final: "))
		te= float(input("Qual foi a nota do Teste: "))
		nota_ieci = cal_ieci(media,ta,pf,te)
	print("A nota final de IECI é {}".format(nota_ieci))


else:
#para ISD
	print("Vamos calcular a média de ISD:")
	tp1= float(input("Qual foi a nota do Teste Prático 1: "))
	tp2= float(input("Qual foi a nota do Teste Prático 2: "))
	tp3= float(input("Qual foi a nota do Teste Prático 3: "))
	s1= float(input("Qual foi a nota do problema de simulação 1: "))
	s2= float(input("Qual foi a nota do problema de simulação 2: "))
	nota_isd= cal_isd(tp1,tp2,tp3,s1,s2)
	while tp1 > 20 or tp2> 20 or tp3> 20 or s1 >20 or s2 > 20:
		print("Introduziste os números errados, não podem ser maiores que 20.\nTenta outra vez:")
		tp1= float(input("Qual foi a nota do Teste Prático 1: "))
		tp2= float(input("Qual foi a nota do Teste Prático 2: "))
		tp3= float(input("Qual foi a nota do Teste Prático 3: "))
		s1= float(input("Qual foi a nota do problema de simulação 1: "))
		s2= float(input("Qual foi a nota do problema de simulação 2: "))
		nota_isd= cal_isd(tp1,tp2,tp3,s1,s2)
	print("A nota final de ISD é {}".format(nota_isd))
	
