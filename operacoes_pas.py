questoes = ["A", "B", "C", "D"]
A = 0
B = 1
C = 2
D = 3
def mensagem_inicial():
    print("Seja bem vinda, Clarissa, vamos humilhar o CEBRASPE com suas notas? Aperte qualquer tecla para continuar.")
    input()
    
def armazena_num_questoes(num_da_parte):
    print(f"Nesta parte, iremos armazenar quantas questões da parte {num_da_parte} há no total. Aperte qualquer tecla para continuar.")
    input()
    num_questoes = []
    for i in questoes:
        loop = True
        while loop:
            try:
                num = int(input(f"Diga o número de totais de questões da parte {num_da_parte} de tipo {i}: "))
                verif = input("Confirma este número? Aperte enter para continuar ou qualquer outra tecla para reescrever. ")
                print("")
                if(verif == ""):
                    num_questoes.append(num)
                    loop = False
            except ValueError:
                print("Erro de digitação. Reescreva, por favor!")
                print("")

    return num_questoes

def armazena_num_acertos(num_da_parte, num_questoes_tipo_d):
    print(f"Agora, temos que saber quantos acertos da parte {num_da_parte} você teve! Por isso, aperte qualquer tecla para continuar")
    input()
    num_acertos = []
    for i in questoes:
        loop = True
        while loop:
            if i != "D":
                try:
                    num = int(input(f"Diga o número de acertos da parte {num_da_parte} de tipo {i}: "))
                    verif = input("Confirma este número? Aperte enter para continuar ou qualquer outra tecla para reescrever. ")
                    print("")
                    if(verif == ""):
                        num_acertos.append(num)
                        loop = False
                except ValueError:
                    print("Erro de digitação. Reescreva, por favor!")
                    print("")
            else:
                nota_tipo_d = 0
                if(num_questoes_tipo_d > 0):
                    print(f"Iremos colocar todas as questões tipo D da parte {num_da_parte} da prova. Então, sempre coloque uma nota por vez", end ="")
                    print(" e lembre-se de que para colocar números decimais, temos que utilizar um ponto e não vírgula")
                    print("")
                for j in range(num_questoes_tipo_d):
                    loop_menor = True
                    while loop_menor:
                        try:
                            num = float(input(f"Diga a sua nota da questão {j + 1} de tipo {i}: "))
                            verif = input("Confirma este número? Aperte enter para continuar ou qualquer outra tecla para reescrever. ")
                            print("")
                            if(verif == ""):
                                nota_tipo_d += num
                                loop_menor = False
                        except:
                            print("Erro de digitação! Lembre-se de colocar um ponto na casa decimal!")
                            print("")
                num_acertos.append(nota_tipo_d)
                loop = False
    return num_acertos           
         
def armazena_num_erros(num_da_parte):
    print(f"Chegamos a parte mais crítica da conta: a de contar os erros da parte {num_da_parte}. Não fique desanimado(a),", end = "")
    print(" caso você não tenha ido muito bem. Ainda não há nada perdido. Lembre-se de que você", end = '')
    print(" é uma pessoa incrível e maravilhosa para se importar com isso!")
    print("")
    num_erros = []
    for i in questoes:
        loop = True
        while loop and i != "D":
            try:
                num = int(input(f"Diga o número de erros da parte {num_da_parte} de tipo {i}: "))
                verif = input("Confirma este número? Aperte enter para continuar ou qualquer outra tecla para reescrever. ")
                print("")
                if(verif == ""):
                    num_erros.append(num)
                    loop = False
            except ValueError:
                print("Erro de digitação. Reescreva, por favor!")
                print("")
                
                
    return num_erros

def calcula_nota_maxima(num_questoes):
    return num_questoes[A] + 2 * (num_questoes[B] + num_questoes[C]) + 3 * num_questoes[D]

def calcula_nota_aluno(num_acertos, num_erros):
    return (num_acertos[A] - num_erros[A]) + 2 * (num_acertos[B]) + 2 * (num_acertos[C] - (1/3) * (num_erros[C])) +  num_acertos[D]

def calcula_nota_parte(num_da_parte, num_questoes, num_acertos, num_erros):
    loop_maior = True
    while loop_maior:    
        maior_nota_possivel = calcula_nota_maxima(num_questoes)
        nota_do_aluno = calcula_nota_aluno(num_acertos, num_erros)
        nota_do_aluno = nota_do_aluno / maior_nota_possivel
        if num_da_parte == 1:
            return 10 * nota_do_aluno
        return 90 * nota_do_aluno
def mensagem_para_mostrar_notas(pontuacao_parte_1, pontuacao_parte_2):
    print("Agora, chegou o momento mais aguardado! Suas notas estão sendo calculadas...")
    print(f"Nota do aluno parte 1: {pontuacao_parte_1:.3f}")
    print(f"Nota do aluno parte 2: {pontuacao_parte_2:.3f}")
    print(f"Nota final {pontuacao_parte_1 + pontuacao_parte_2:.3f}") 
def main():
    loop = True
    while loop:
        mensagem_inicial()
        pontuacao_parte_1 = calcula_nota_parte(1)
        pontuacao_parte_2 = calcula_nota_parte(2)
        mensagem_para_mostrar_notas(pontuacao_parte_1, pontuacao_parte_2)
        verif = input("Deseja fazer uma nova consulta digite \"Sim\" para reiniciar ou enter para parar")
        if verif == '':
            loop = False

    
