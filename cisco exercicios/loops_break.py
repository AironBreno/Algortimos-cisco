#MEU CODIGO
#secret="chupacabra"
#while True:
    #name_flo=(input("digite o nome de um personagem flocorico brasileiro:"))
    #if name_flo == secret:
        #print("Você saiu do loop com sucesso")
        #break
    #if name_flo != secret:
        #continue
    #print(input("digite o nome de um personagem flocorico brasileiro:"))

#IA CODIGO

# Define a palavra secreta que fará o loop parar
secret = "chupacabra"

# Inicia um loop infinito (vai continuar até encontrar um break)
while True:
    # Pede ao usuário que digite o nome de um personagem folclórico
    name_flo = input("Digite o nome de um personagem folclórico brasileiro: ")
    
    # Verifica se a palavra digitada é igual à palavra secreta
    if name_flo == secret:
        # Se for, exibe a mensagem de sucesso
        print("Você saiu do loop com sucesso")
        # Encerra o loop com break
        break

    # Se não for igual à palavra secreta, o loop continua automaticamente
    # (não precisa de 'continue' porque não há mais nada para executar aqui)