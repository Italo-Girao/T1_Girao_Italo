puestos = []
def validar_texto(texto):
    if len(texto) >= 3:
        return True
    return False

def codigo_existe(codigo):
    for i in range(len(puestos)):
        if puestos[i][0] == codigo:
            return True
    return False

def agregarPuesto():
    print("\n--- AGREGAR ---")

    codigo = int(input("Codigo: "))

    if codigo_existe(codigo):
        print("Codigo repetido")
        return

    descripcion = input("Descripcion: ")
    area = input("Area: ")
    plazas = int(input("Plazas: "))
    sueldo = float(input("Sueldo: "))

    if not validar_texto(descripcion) or not validar_texto(area):
        print("Texto inválido (mínimo 3 letras)")
        return

    if codigo <= 0 or plazas <= 0 or sueldo <= 0:
        print("Numeros deben ser > 0")
        return

    puestos.append([codigo, descripcion, area, plazas, sueldo])
    print("---- AGREGADO CORRECTAMENTE ----")

def mostrarTodo():
    print("\n--- LISTA ---")

    for i in range(len(puestos)):
        print(puestos[i])

def ordenar_burbuja():
    n = len(puestos)

    for i in range(n - 1):
        for j in range(n - 1 - i):
            if puestos[j][0] < puestos[j + 1][0]:
                aux = puestos[j]
                puestos[j] = puestos[j + 1]
                puestos[j + 1] = aux

def borrarPuesto():
    print("\n--- BORRAR ---")

    codigo = int(input("Codigo a borrar: "))

    ordenar_burbuja()

    pos = -1

    for i in range(len(puestos)):
        if puestos[i][0] == codigo:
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

        while j >= 0 and puestos[j][4] < actual[4]:
            puestos[j + 1] = puestos[j]
            j -= 1

        puestos[j + 1] = actual

def busqueda_binaria(sueldo):
    izq = 0
    der = len(puestos) - 1

    while izq <= der:
        mid = (izq + der) // 2

        if puestos[mid][4] == sueldo:
            return mid
        elif puestos[mid][4] < sueldo:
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
        while i >= 0 and puestos[i][4] == sueldo:
            i -= 1
        i += 1

        while i < len(puestos) and puestos[i][4] == sueldo:
            print(puestos[i])
            i += 1

def ordenar_seleccion():
    n = len(puestos)

    for i in range(n - 1):
        menor = i

        for j in range(i + 1, n):
            costo_j = puestos[j][3] * puestos[j][4]
            costo_menor = puestos[menor][3] * puestos[menor][4]

            if costo_j < costo_menor:
                menor = j

        aux = puestos[i]
        puestos[i] = puestos[menor]
        puestos[menor] = aux

def puestosAContratar():
    print("\n--- CONTRATAR ---")

    dinero = float(input("Dinero: "))

    ordenar_seleccion()

    total = 0

    for i in range(len(puestos)):
        costo = puestos[i][3] * puestos[i][4]

        if total + costo <= dinero:
            print(puestos[i], "Costo:", costo)
            total += costo

    print("Total usado:", total)

def cargar():
    puestos.append([1, "Programador", "TI", 2, 2500])
    puestos.append([2, "Diseñador", "Marketing", 1, 1800])
    puestos.append([3, "Analista", "Finanzas", 3, 2200])
    puestos.append([4, "Soporte", "TI", 2, 1500])
    puestos.append([5, "Ventas", "Comercial", 4, 1200])
    puestos.append([6, "Supervisor", "Operaciones", 1, 3000])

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

menu()
