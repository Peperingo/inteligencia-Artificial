# Teorema bayes maquinas
priori_A = 0.45
priori_B = 0.30
priori_C = 0.25

# probabilidades de pieza defectuosa
defectuosa_A = 0.03
defectuosa_B = 0.04
defectuosa_C = 0.05
# Posterior = (priori) * (probabilidad/marginal)
def teorema_bayes(priori_A, priori_B, priori_C, defectuosa_A, defectuosa_B, defectuosa_C):
    # probabilidad total 
    # (de que una pieza sea defectuosa)
    proba_total = (priori_A * defectuosa_A) + (priori_B * defectuosa_B) + (priori_C * defectuosa_C)

    #posterior para cada máquina (si la pieza salio defectuosa)
    posterior_A = (priori_A * defectuosa_A) / proba_total
    posterior_B = (priori_B * defectuosa_B) / proba_total
    posterior_C = (priori_C * defectuosa_C) / proba_total

    return proba_total, posterior_A, posterior_B, posterior_C

proba_total, posterior_A, posterior_B, posterior_C = teorema_bayes(priori_A, priori_B, priori_C, defectuosa_A, defectuosa_B, defectuosa_C )

print("probabilidad que una pieza al azar sea defectuosa:")
print(f"pieza Defectuosa = {proba_total * 100:.2f}%)")

print("\nproba de pieza defectuosa de cada maquina:")
print(f"maquina A: {posterior_A * 100:.2f}%")
print(f"maquina B: {posterior_B * 100:.2f}%")
print(f"maquina C: {posterior_C * 100:.2f}%")

print("\nla maquina con mayor probabilidad de pieza defectuosa:")
if posterior_A > posterior_B and posterior_A > posterior_C:
    print("la mauina A")
elif posterior_B > posterior_A and posterior_B > posterior_C:
    print("la mauina B")
else:
    print("la mauina C")
    