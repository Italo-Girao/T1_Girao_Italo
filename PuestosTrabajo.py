class PuestoTrabajo:
    def __init__(self, codigo, descripcion, areaSolicitante, plazasRequeridas, sueldo):
        self.codigo = codigo
        self.descripcion = descripcion
        self.areaSolicitante = areaSolicitante
        self.plazasRequeridas = plazasRequeridas
        self.sueldo = sueldo

puestos = []

def validar_texto(texto):
    if len(texto) >= 3:
        return True
    return False

def existe_puesto(codigo, descripcion, areaSolicitante):
    for i in range(len(puestos)):
        if puestos[i].codigo == codigo:
            print("Codigo repetido")
            return True
        if puestos[i].descripcion == descripcion:
            print("Descripcion repetida")
            return True
        if puestos[i].areaSolicitante == areaSolicitante:
            print("Area solicitante repetida")
            return True
    return False

def agregarPuesto():
    print("\n--- AGREGAR ---")

    codigo = int(input("Codigo: "))
    descripcion = input("Descripcion: ")
    area = input("Area: ")
    plazas = int(input("Plazas: "))
    sueldo = float(input("Sueldo: "))

    if existe_puesto(codigo, descripcion, area):
        return

    if not validar_texto(descripcion) or not validar_texto(area):
        print("Texto inválido (mínimo 3 letras)")
        return

    if codigo <= 0 or plazas <= 0 or sueldo <= 0:
        print("Numeros deben ser > 0")
        return

    nuevo = PuestoTrabajo(codigo, descripcion, area, plazas, sueldo)
    puestos.append(nuevo)

    print("---- AGREGADO CORRECTAMENTE ----")

def mostrar_puesto(p):
    print("Codigo:", p.codigo)
    print("Descripcion:", p.descripcion)
    print("Area solicitante:", p.areaSolicitante)
    print("Plazas requeridas:", p.plazasRequeridas)
    print("Sueldo:", p.sueldo)
    print("------------------------")

def mostrarTodo():
    print("\n--- LISTA ---")

    if len(puestos) == 0:
        print("No hay puestos registrados")
    else:
        for i in range(len(puestos)):
            mostrar_puesto(puestos[i])

def ordenar_burbuja():
    n = len(puestos)

    for i in range(n - 1):
        for j in range(n - 1 - i):
            if puestos[j].codigo < puestos[j + 1].codigo:
                aux = puestos[j]
                puestos[j] = puestos[j + 1]
                puestos[j + 1] = aux

def borrarPuesto():
    print("\n--- BORRAR ---")

    codigo = int(input("Codigo a borrar: "))

    ordenar_burbuja()

    pos = -1

    for i in range(len(puestos)):
        if puestos[i].codigo == codigo:
            pos = i

    if pos == -1:
        print("No encontrado")
    else:
        puestos.pop(pos)
        print("Eliminado")

def ordenar_insercion():
    for i in range(1, len(puestos)):
        actual = puestos[i]
        j = i - 1

        while j >= 0 and puestos[j].sueldo < actual.sueldo:
            puestos[j + 1] = puestos[j]
            j -= 1

        puestos[j + 1] = actual

def busqueda_binaria(sueldo):
    izq = 0
    der = len(puestos) - 1

    while izq <= der:
        mid = (izq + der) // 2

        if puestos[mid].sueldo == sueldo:
            return mid
        elif puestos[mid].sueldo < sueldo:
            der = mid - 1
        else:
            izq = mid + 1

    return -1

def buscarSueldo():
    print("\n--- BUSCAR SUELDO ---")

    sueldo = float(input("Sueldo: "))

    ordenar_insercion()

    pos = busqueda_binaria(sueldo)

    if pos == -1:
        print("No encontrado")
    else:
        print("Encontrados:")

        i = pos

        while i >= 0 and puestos[i].sueldo == sueldo:
            i -= 1

        i += 1

        while i < len(puestos) and puestos[i].sueldo == sueldo:
            mostrar_puesto(puestos[i])
            i += 1

def ordenar_seleccion():
    n = len(puestos)

    for i in range(n - 1):
        mayor = i

        for j in range(i + 1, n):
            costo_j = puestos[j].plazasRequeridas * puestos[j].sueldo
            costo_mayor = puestos[mayor].plazasRequeridas * puestos[mayor].sueldo

            if costo_j > costo_mayor:
                mayor = j

        aux = puestos[i]
        puestos[i] = puestos[mayor]
        puestos[mayor] = aux

def puestosAContratar():
    print("\n--- CONTRATAR ---")

    dinero = float(input("Dinero: "))

    ordenar_seleccion()

    total = 0

    for i in range(len(puestos)):
        costo = puestos[i].plazasRequeridas * puestos[i].sueldo

        if total + costo <= dinero:
            mostrar_puesto(puestos[i])
            print("Costo:", costo)
            total += costo

    print("Total usado:", total)

def menu():
    op = 0

    while op != 6:
        print("\n1 Agregar")
        print("2 Mostrar")
        print("3 Borrar")
        print("4 Buscar sueldo")
        print("5 Contratar")
        print("6 Salir")

        op = int(input("Opcion: "))

        if op == 1:
            agregarPuesto()
        elif op == 2:
            mostrarTodo()
        elif op == 3:
            borrarPuesto()
        elif op == 4:
            buscarSueldo()
        elif op == 5:
            puestosAContratar()
        elif op == 6:
            print("Programa terminado")
        else:
            print("Opcion incorrecta")

menu()
