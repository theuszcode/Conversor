#Conversor IMC
nome = input("Digite seu nome: ")
peso = float(input("Digite seu peso: "))
altura = float(input("Digite sua altura: "))
imc = peso / altura**2

#Resultado
print(f"{nome} tem {altura:.2f}m de altura, pesa {peso:.1f}kg e seu IMC é {imc:.2f}")

#Sua Faixa
if imc < 18.5:
    print("Abaixo do peso.")
elif imc < 25:
    print("Peso normal.")
elif imc < 30:
    print("Sobrepeso.")
else:
    print("Obesidade.")
