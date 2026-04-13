numero = [1,2,3,4,5,6,7,8,9,10,11,12,13]

'''for num in numeros :
 print(num)'''

#lista de numeros

'''for num in range (1,101):
 if (num %2 ==0):
  print(num)'''

#interando sobre uma string

'''for letras in "Roberto":
 print(letras)'''

#repetindo usando while 

'''soma = 0 
numeros = (1,500)
i = 0
while soma < 100:
    soma += numeros[i]
    i +=1
print(soma)''' 

#break:parar o loop
#continue: proximo loop
#pass: não faz nada

soma = 0
x = 0
while x < 1000 :
    x+=1
    if x%3==0:
        print(x)
        soma+=x
    else:
        if x%5==0:
            pass
        else:
            print("buscando...")
            continue
    if soma > 300:
        print(soma)
        break