#Codigo de red

class SistemaMonotono: #conclusiones y hechos
    def __init__(self):
        self.hechos = set()
        self.conclusiones = set()

    def agregar_hecho(self, hecho):
        self.hechos.add(hecho)

    def inferir(self): 
        # si (latencia alta) entonces una (posible falla)
        if "latencia_alta" in self.hechos:
            self.conclusiones.add("posible_falla")
        # si (posible falla) o (servidor caido) entonces (notifica a admin)
        if "posible_falla" in self.conclusiones or "servidor_caido" in self.hechos:
            self.conclusiones.add("notificar_administrador")

    def mostrar(self):
        print("hechos: ", sorted(self.hechos))
        print("conclusion: ", sorted(self.conclusiones))


class SistemaNoMonotono:
    def __init__(self):
        self.hechos = set()

    def agregar_hecho(self, hecho):
        self.hechos.add(hecho)

    def evaluar(self):
        # si (servidor encendido) entonces (servidor operativo)
        if "servidor_encendido" in self.hechos:
            # si (mantenimiento programado) o (disco lleno) entonces (servidor no operativo)
            if "mantenimiento_programado" in self.hechos or "disco_lleno" in self.hechos:
                return "servidor_NO_operativo"
            return "servidor_operativo"
        return "sin conclusion"


def demo_monotono():
    print("--------- monotono ---------")
    sistema = SistemaMonotono()

    sistema.agregar_hecho("latencia_alta")
    sistema.inferir()
    sistema.mostrar()

    sistema.agregar_hecho("conexion_restablecida")
    sistema.inferir()
    sistema.mostrar()

def demo_no_monotono():
    print("\n--------- no monotono ---------")
    sistema = SistemaNoMonotono()

    sistema.agregar_hecho("servidor_encendido")
    print("  conclusion:", sistema.evaluar())

    sistema.agregar_hecho("mantenimiento_programado")
    print("  conclusion:", sistema.evaluar())

    print("\n aqui la conclusion se corrige por la excepcion de mantenimiento programado, el sistema no es monotono")

def main():
    demo_monotono()
    demo_no_monotono()
main()