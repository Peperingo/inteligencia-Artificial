#BASE DE HECHOS

# Lo que sabemos hoy del clima
# Palabra suasdas: calor, frio, humedad_alta, viento_fuerte

hechos = ["frio", "humedad_alta", "viento_fuerte"]


#REGLAS
#Cada regla tiene 3 partes que son
#[nombre, 
# lo que se necesita (SI), 
# lo que se concluye (ENTONCES)] (se peude agregar una de (NO))

reglas = [
    ["R1", ["humedad_alta", "viento_fuerte"], "va_a_llover"],
    ["R2", ["va_a_llover"],                   "llevar_paraguas"],
    ["R3", ["calor", "humedad_alta"],         "calor_humedo"],
    ["R4", ["calor_humedo"],                  "beber_agua"],
    ["R5", ["frio", "viento_fuerte"],         "se_siente_mas_frio"],
    ["R6", ["se_siente_mas_frio"],            "abrigarse_bien"],
    ["R7", ["frio", "humedad_alta"],          "niebla"],
    ["R8", ["niebla"],                    "cuidado_al_manejar"],
]

#MOTOR

# revisa las reglas una por una
# si una regla cumple todo lo que necesita, se dispara y su conclusion se agrega a la base de hechos
# repite todo hasta que termine

def motor(hechos, reglas):
    paso = 1
    hay_algo_nuevo = True

    while hay_algo_nuevo:
        hay_algo_nuevo = False

        for regla in reglas:
            nombre = regla[0]
            necesita = regla[1]
            conclusion = regla[2]

            # si ya sabemos la conclusion, nos saltamos la regla
            if conclusion in hechos:
                continue

            #revisamos si todo lo que necesita esta en los hechos
            se_cumple = True
            for cosa in necesita:
                if cosa not in hechos:
                    se_cumple = False

            # si es que se cumple, disparamos la regla
            if se_cumple:
                hechos.append(conclusion)
                print("paso no.:", paso, "-> se dispara", nombre)
                print("   SI", necesita, "ENTONCES", conclusion)
                paso = paso + 1
                hay_algo_nuevo = True

    return hechos


# ejecucion
print("-- SISTEMA DE CLIMA --")
print("Hechos iniciales:", hechos)
print()

resultado = motor(hechos, reglas)

print()
print("Reporte final")
print("Hechos finales:", resultado)