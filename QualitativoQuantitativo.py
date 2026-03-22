import collections #para contar frequencia de dados qualitativos
import numpy as np # para calculos numericos (media, devio padrao)
import matplotlib.pyplot as plt # para criar graficos (histogramas)

print("=== tipos de dados estatísticos: ===")

# === dados qualitativos ===

# dados qualitativos nominais
cores_favoritas = ["azul","verde","vermelho","azul","amarelo","verde","azul","vermelho"]
print("cores favoritas: ", cores_favoritas)
#conta quantas vezes cada cor apareceu
frequencia_cores = collections.Counter(cores_favoritas)
print("frequencia de cores:", frequencia_cores)
print("moda (cor mais comum):", frequencia_cores.most_common(1)[0][0])

# === dados quantitativos (numericos) ===
numero_filhos = [0,1,2,1,3,0,1,2,1,0,2]
print("numero de filhos:", numero_filhos)

# quantitativo continuo
altura_cm = [175.5,168.2,180.0,172.1,165.9,178.5,170.0,181.3]
print("lista de alturas:", altura_cm)

print("\n ==== estatisitica descritiva da altura ====")

#adicinando os dados como parametro a biblioteca para analise
dados_para_analise = np.array(altura_cm)

media = np.mean(dados_para_analise)
mediana = np.median(dados_para_analise)

from scipy import stats
try:
    moda = stats.mode(dados_para_analise)[0][0]
except:
    moda = "nao aplicavel ou multiplos valores"

print(" \n media das alturas: ", round(media,1))
print(" \n mediana das alturas: ", mediana)
print(" \n moda das alturas: ", moda)

# ====visualização dos dados ====

plt.figure(figsize=(8, 5))
plt.hist(dados_para_analise,bins=4, edgecolor ='black', alpha = 0.7, color='purple')
plt.title("mistograma das alturas")
plt.xlabel("altura")
plt.ylabel("frequência")
plt.axvline(media,color='red',linestyle='dashed',linewidth=1,label=f"media:{media: .2f}")
plt.legend()
plt.grid(axis='y',alpha=0.75)
plt.show()