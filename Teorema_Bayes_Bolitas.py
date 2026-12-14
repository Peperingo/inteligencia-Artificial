# Todos los codigo de IA
# # Realizar mediante teorema de bayes un algoritmo que obtenga la probabilidad de ser obtenida la bola de cierto color de una de 3 urnas, la urna A tiene 3 bolas rojas y 5 negras, la urna B tiene 2 bolas rojas y 1 negras, la urna C tiene 2 bolas rojas y 3 negras

import numpy as np

prori_A = 1 / 3
prori_B = 1 / 3
prori_C = 1 / 3

probabilidad_A = 3 / (3 + 5)  
probabilidad_B = 2 / (2 + 1)  
probabilidad_C = 2 / (2 + 3)

def teorema_bayes(prori_A, prori_B, prori_C, probabilidad_A, probabilidad_B, probabilidad_C):
    # Calcular la probabilidad total de obtener la bola roja
    proba_total = (prori_A * probabilidad_A) + (prori_B * probabilidad_B) + (prori_C * probabilidad_C)
    
    # Calcular la probabilidad posterior para cada urna
    posterior_A = (prori_A * probabilidad_A) / proba_total
    posterior_B = (prori_B * probabilidad_B) / proba_total
    posterior_C = (prori_C * probabilidad_C) / proba_total
    
    return posterior_A, posterior_B, posterior_C
print("Probabilidad de obtener la bola roja de la urna A, B y C respectivamente:")
posterior_A, posterior_B, posterior_C = teorema_bayes(prori_A, prori_B, prori_C, probabilidad_A, probabilidad_B, probabilidad_C)
print(f"Urna A: {posterior_A}")
print(f"Urna B: {posterior_B}")
print(f"Urna C: {posterior_C}")

#imprimir resultados en porcentaje
print("\nProbabilidad de obtener la bola roja de la urna A, B y C respectivamente en porcentaje:")
print(f"Urna A: {posterior_A * 100:.2f}%")
print(f"Urna B: {posterior_B * 100:.2f}%")
print(f"Urna C: {posterior_C * 100:.2f}%")

