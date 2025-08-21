# jogo_adivinhacao.py

import random

numero_secreto = random.randint(1, 10)
tentativa = int(input("Tente adivinhar o número entre 1 e 10: "))

if tentativa == numero_secreto:
    print("Parabéns! Você acertou.")
else:
    print(f"Errou! O número era {numero_secreto}.")
