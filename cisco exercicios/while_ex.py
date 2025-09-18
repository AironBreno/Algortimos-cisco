secret_number = 777

print(
"""
+===================================+
| Bem vindo ao meu jogo, trouxa!    |
| Insira um número inteiro          |
| e adivinhar o número que tenho    |
| escolhidos para você.             |
| Então, qual é o número secreto?   |
+===================================+
""")

n = int(input("digite seu numero ;D ahahahaha : "))

while n != secret_number:
    print("Ha ha! Você está preso no meu loop!")
    n = int(input("digite seu numero ;D ahahahaha : "))

# Quando o número for igual, o loop acaba, e essa parte roda:
print("Muito bem, trouxa! Você está livre agora.")
