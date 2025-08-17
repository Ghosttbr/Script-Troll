while True:
    nome = input('Qual é seu nome? ')
    idade = input('Qual é sua idade? ')
    peso = input('Me diga seu numero favorito, que tal?? ')
    numero = input('Agora por fim, qual seu peso??? ')
    

    print("Seu nome:", nome)
    print("Sua idade:", idade)
    print("Seu Peso:", peso)
    print("Seu número:", numero)

    certeza = input('Está tudo certo? (sim/não) ').lower()


    if certeza == "não":
        print("Que bom que inseriu seus dados corretamente! \nSerão usados para os foguetes da SpaceX quando formos nos mudar para Marte e a terra explodir.\n Já que você colocou tudo certo, provavelmente \nnenhum acidente ocorrerá! ;) S2")
        break
    elif certeza == "sim":
        print("Ok, vamos começar novamente...\n")
    else:
        print("Resposta inválida! Digite apenas sim ou não.\n")
