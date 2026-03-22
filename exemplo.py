import random
populacao_notas = [6.5 ,7.0 ,8.0 ,5.5 ,9.0 ,7.5 ,6.0 ,8.5 ,7.0 ,9.5 ,6.0 ,5.0 ,7.0 ,8.0 ,9.0]

print("=== nossa população ===")
print("população: ", populacao_notas)
print("tamanho da população: ",len(populacao_notas))
#calcula a media da população
media_populacao = round(sum(populacao_notas)/len(populacao_notas),3)
print("media da populaçao: ", media_populacao)

#tirando a amostra
tamanho_amostra = 5

amostra_notas = random.sample(populacao_notas, tamanho_amostra)

print("=== nossa amostra ===")
print("amostra: ", amostra_notas)
print("tamanho da amostra: ",len(amostra_notas))
#calculo da media da amostra
media_amostra = round(sum(amostra_notas)/len(amostra_notas),3)
print("media da amostra: ", media_amostra)

print("diferença das medias: ", round(media_populacao - media_amostra,3))