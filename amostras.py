import pandas as pd #manipular dados e fazer amostragens
import numpy as np 
import random

# coleta de dados simulada
populacao_alunos = pd.DataFrame({
    'ID': range(1,101),
    'Curso' : ['engenharia'] * 30 + ['medicina'] * 40 + ['direito'] * 30,
    'Nota_Final' : np.random.randint(50,101,100)
})

print(populacao_alunos.head())
print("tamanho total da população:", len(populacao_alunos),' alunos')
print("distribuição de cursos na população:", populacao_alunos['Curso'].value_counts())

print("\n descrição estatística básica da nota final na população:")
print(populacao_alunos['Nota_Final'].describe()) #media,devio padrão, min, max, quartis

#=== amostragem simples (AAS)===

tamanho_amostra_aas= 20
amostra_aas= populacao_alunos.sample(n=tamanho_amostra_aas, random_state=42)

print("\n amostra aleatória simples: ", tamanho_amostra_aas)
print(amostra_aas.head())
print("media de nota final na amostra AAS:", amostra_aas['Nota_Final'].mean())
print("Distribuição de cursos na Amostra AAS: ", amostra_aas['Curso'].value_counts())
print("A distribuição de cursos pode não ser proporcional a população na AAS")

amostra_estratificada = populacao_alunos.groupby('Curso').apply(
    lambda x: x.sample(frac=tamanho_amostra_aas / len(populacao_alunos), random_state=42)
).reset_index(drop=True)

print(f"\n3.2. Amostra Estratificada (n={len(amostra_estratificada)}):")
print(amostra_estratificada.head())
print(f"Média da Nota Final na Amostra Estratificada: {amostra_estratificada['Nota_Final'].mean():.2f}")
print(f"Distribuição de cursos na Amostra Estratificada:\n{amostra_estratificada['Curso'].value_counts(normalize=True)}")
print(f"(Observe que a distribuição de cursos é bem próxima à da população na estratificada)")

# --- 4. Interpretação dos Resultados ---
print("\n--- 4. Interpretação dos Resultados ---")
print(f"Média da Nota Final da População Inteira: {populacao_alunos['Nota_Final'].mean():.2f}")
print(f"Média da Nota Final da Amostra AAS: {amostra_aas['Nota_Final'].mean():.2f}")
print(f"Média da Nota Final da Amostra Estratificada: {amostra_estratificada['Nota_Final'].mean():.2f}")