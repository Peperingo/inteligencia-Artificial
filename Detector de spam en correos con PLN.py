# Procesamiento de Lenguaje Natural - filtro de spam de correos


#pabralas que contienen correos de spam, el numero es el peso de spam
palabras_spam = {
    "gratis": 3,
    "gana": 3,
    "millones": 3,
    "dinero": 2,
    "urgente": 2,
    "oferta": 1,
    "descuento": 1,
    "click": 2,
    "felicidades": 2,
    "contraseña": 1,
    "credito": 2,
    "ganador": 3,
    "premio": 3,
}
#si llega a limite o mas se considera spam
LIMITE = 5

#limpiamos el texto de signos de puntuacion y demas cosas como letras mayusculas
def limpiar_texto(texto):
    texto = texto.lower()
    for signo in "¿?¡!.,;:$":
        texto = texto.replace(signo, " ") #aqui lo limpia
    return texto.split()

def revisar_correo(texto):
    palabras = limpiar_texto(texto)
    puntaje = 0
    encontradas = []

    # --SUMA DE LOS PUNTOS--
    for palabra in palabras:
        if palabra in palabras_spam:
            puntaje = puntaje + palabras_spam[palabra]
            encontradas.append(palabra)

    if puntaje >= LIMITE:
        resultado = "ES SPAM"
    else:
        resultado = "ES SEGURO"
    return resultado, puntaje, encontradas


# 2. PROBAMOS EL FILTRO CON VARIOS CORREOS
correos = [
    "¡Felicidades! Eres el ganador de un gran premio de 100 millónes de pesos. Da click en el siguiente link, es GRATIS",
    "Hola, mando el trabajo de procesamiento de lenguaje natural de la clase de IA",
    "¡URGENTE! necesitas confirmar tu contraseña, tu credito podria estar en peligro y perder tu cuenta ¡URGENTE!",
    "En estas fehcas decembrinas tenemos hasta un 20% De descuento en toda la tienda esta semana",
]

for correo in correos:
    resultado, puntaje, encontradas = revisar_correo(correo)
    print("Correo:", correo)
    print("  Palabras sospechosas:", encontradas)
    print("  Puntaje:", puntaje, "->", resultado)