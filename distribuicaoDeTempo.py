tempoDisponivel = (16 * 60) + 40 # 16 : 40 hrs
lazer = (5 * 60) + 40 # 5:40 hrs
treino = 40 # 40 min
visita = (3 * 60) #3 hrs
almoco = (1 * 60) + 30 # 1:30hrs
janta = (2 * 60) + 40 # 2:40hrs
estudo = (2 * 60) + 30
outros = tempoDisponivel - (lazer + treino + visita + almoco + janta + estudo)

print("Tempo gasto: ",lazer + treino + visita + almoco + janta + outros, "min")
print("\nTempo total: ", tempoDisponivel, "min")

def calculoDePorcentagem(parametro, nome):
 
    porcentagem = (parametro * 100)/ tempoDisponivel

    print("Tempo gasto em", nome ,"foi de: ", parametro, "min" , "foi :", porcentagem, "%")

calculoDePorcentagem(lazer, "lazer")
calculoDePorcentagem(treino, "treino")
calculoDePorcentagem(visita, "visita")
calculoDePorcentagem(almoco, 'almoço')
calculoDePorcentagem(janta, 'janta')
calculoDePorcentagem(outros,'outros')
calculoDePorcentagem(estudo,'estudo')