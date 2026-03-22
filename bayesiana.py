P_D = 0.01 #probabilidade de ter uma doença x
P_nao_D = 1 - P_D #probavilidade de não ter uma doença x

P_S_dado_D = 0.90 # provabilidade de ter sintoma S se tiver a doença D
P_S_dado_nao_D = 0.5 #probabiliade de ter sintoma S sem a doença D

#probabilidade marginal da evidencia
P_S = (P_S_dado_D * P_D) + (P_S_dado_nao_D * P_nao_D)

#probabilidade a posteriori
#usar o teorema de bayes:

P_D_dado_S = (P_S_dado_D * P_D)/ P_S

print ("probabilidade de ter a doença: ", P_D)
print ("Probabiliade de ter o sintoma e ter a doença: ", P_S_dado_D)
print ("Probabilidade de ter o sintoma sem a doença: ", P_S_dado_nao_D)
print ("Probabilidade do sintoma ocorrer: ", P_S)
print ("provabilidade de ter a doença dado que tem o sintoma: ", P_D_dado_S)

