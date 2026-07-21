import random

caracteres = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

nao_quer = input("Digite uma letra ou caractere que você não quer na senha: ")

caracteres_novos = ""

for caractere in caracteres:
    if caractere != nao_quer:
        caracteres_novos += caractere

comprimento = int(input("Digite o comprimento da senha: "))

senha = ''

for i in range(comprimento):
    caractere = random.choice(caracteres_novos)
    senha += caractere

print("Senha gerada:", senha)