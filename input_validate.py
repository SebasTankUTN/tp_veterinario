from modulo_salidas import *
from modulo_calculo import *

def creacion_matriz(valor: any, columnas: int, filas: int):
    """Crea una matriz con un valor determinado.

    Args:
        valor (any): el tipo de valor que contendra la matriz
        columnas (int): la cantidad de columna que tendra
        filas (int): la cantidad de filas que tendra

    Returns:
        List[list]: Matriz generada con las dimensiones y valores especificados.
    """
    matriz = [[valor] * columnas for _ in range(filas)]
    
    return matriz

def get_string_lower(mensaje: str, lower=True)->str:
    """Solicita al usuario el ingreso de una cadena numerica.

    Args:
        mensaje (str): Texto que se le muestra al usuario
        lower (bool, optional): Determinar si el valor lo requiere con la primera en mayuscula y lo demas en minuscula, True.

    Returns:
        str: La cadena ingresada.
    """
    cadena = input(mensaje)
    
    if lower == True:
        cadena = caracteres_validos(cadena)
    
    return cadena

def get_string_validate(mensaje: str, mensaje_error: str, vector: list,vector_a_mostrar, tema: str)->str:
    """Solicitar al usuario una cadena y valida con las condiciones establecidas.

    Args:
        mensaje (str): Texto que se le muestra al usuario
        mensaje_error (str): Texto que se le muestra al usuario para corregirlo
        vector (list): El vector es utilizado para mostrar los datos que contiene
        tema (str): Indica el tema principal del vector

    Returns:
        str: La cadena ingresado y validada de forma correcta
    """
    mostrar_datos(tema, lista = vector_a_mostrar)
    cadena = get_string_lower(mensaje)

    while encontrar_valor(valor = cadena, lista = vector) != True:
        print(mensaje_error)
        mostrar_datos(tema, lista = vector_a_mostrar)
        cadena = get_string_lower(mensaje)
    
    return cadena

def validar_numeros(cadena: str,minimo: int, maximo: int, maximo_2_cifras: int, bool_2_cifra=True)->bool:
    """Se le ingresa una cadena y verificar con codigo ascii si pertenece desde un numero hasta otro numero.

    Args:
        cadena (str): La entrada de datos que se ingreso
        minimo (int): el numero entero mas pequeño de una medicion
        maximo (int): el numero entero mas alto de una medicion
        maximo_2_cifras (int): el numero entero de dos cifras mas alto de una medicion
        bool_2_cifra (bool, optional): Si quiere realizar la operacion de medicion de dos cifras. Defaults to True.

    Returns:
        bool: Devuelve True si pertenece dentro de una medicion y False si no le pertenece.
    """
    encontro = False

    if len(cadena) == 1:
        numero = ord(cadena)    
        if numero >= minimo and numero <= maximo:
            encontro = True
    elif bool_2_cifra == True:
        if len(cadena) > 1:
            numero = str_a_int(cadena)
            if numero >= 10 and numero < maximo_2_cifras:
                encontro = True

    return encontro

def get_string_numero(mensaje: str, mensaje_error: str, maximo_2_cifras: int,bool_cifras = True)->str:
    """Solicita al usuario una cadena numero y valida si cumple con las condiciones establecidas.

    Args:
        mensaje (str): Texto que se le muestra al usuario
        mensaje_error (str): Texto que se le muestra al usuario para corregirlo
        maximo_2_cifras (int): el numero entero de dos cifras mas alto de una medicion en la validacion.
        bool_cifras (bool, optional): 
            Realizacion la medicion desde 1 hasta 4. Defaults to True.
            Realizacion la medicicion desde 1 hasta el maximo que se le indique. False.           

    Returns:
        str: la cadena ingresada con su validacion correctamente.
    """
    cadena = input(mensaje)

    if bool_cifras == True:
        while validar_numeros(cadena, minimo=49, maximo=52, maximo_2_cifras=maximo_2_cifras,bool_2_cifra=False) !=True: #Validacion opcion del menu 1 - 4.
            print(mensaje_error)
            cadena = input(mensaje)
    
    elif bool_cifras !=True:
        while validar_numeros(cadena, minimo=49, maximo=57, maximo_2_cifras = maximo_2_cifras, bool_2_cifra=True) !=True: #Validacion 1 - Maximo que le agreguemos.
            print(mensaje_error)
            cadena = input(mensaje)
    
    return cadena

def str_a_int(cadena: str):
    """convierte el tipo de datos de un cadena numerica a numero entero.

    Args:
        cadena (str): recibe una cadena de solamente numeros

    Returns:
        int: devuelve la cadena ingresada en numero entero.
    """
    numero = 0
    
    for i in range(len(cadena)):
        numero_ord = ord(cadena[i])
        numero = numero * 10 + (numero_ord - 48)
    
    return numero

def caracteres_validos(cadena: str) ->str:
    """Convierte la primera letra de cada palabra en mayuscula y el resto en minuscula utilizando codigo ascii.
        Respetando los espacios y guiones de la cadena

    Args:
        cadena (str): recibe una cadena de texto

    Returns:
        str: devuelve un nuevo string de cada palabra en mayuscula y las demas en minuscula
    """
    
    nueva_main = ''
    SUMA = 32
    nueva_palabra = True

    for i in range(len(cadena)):
        numero = ord(cadena[i])
        if numero == 32 or numero ==45:
            nueva_main += chr(numero)
            nueva_palabra = True
            continue
        elif nueva_palabra == True:
            if numero >= 65 and numero <= 90 or numero == 209 or numero == 193: #Mayuscula
                nueva_main+=chr(numero)
            else:
                nueva_main +=chr(numero-SUMA)
            nueva_palabra = False
        elif nueva_palabra == False:
            if numero >= 97 and numero <= 122 or numero == 241 or numero == 225: #Minuscula
                nueva_main+=chr(numero)
            else:
                nueva_main+=chr(numero+SUMA)

    return nueva_main

def encontrar_valor(valor: str, lista: list)->bool:
    """Verificar si un valor pertenece a una lista.

    Args:
        valor (str): Cadena a buscar dentro de una lista
        lista (list): Lista que utilizara para verificar si encuentra el valor

    Returns:
        bool:
        True = Si encuentra el valor en la lista.
        False = No encontro el valor en la lista
    """
    
    encontro  = False
    
    for j in range(len(lista)):
        if valor == lista [j]:
            encontro = True
            break

    return encontro

def elegir_veterinario(vector_veterinario: list, tema_vector: list)-> str:
    """Solicitar al usuario el nombre de un veterinario y validamos si se encuentra disponible utilizando la funcion get_string_validate.

    Args:
        vector_veterinario (list): Lista que se utilizara en la funcion get_string_validate para validar si pertenece al veterinaria.
        tema_vector (List): Lista que se utilizara para darle vista previa al usuario al momento de seleccionar sus intereses
    Returns:
        str: Devuelve el nombre ingresado del veterinario y la validacion correctamente.
    """
    cadena = get_string_validate(mensaje='\nIngrese el nombre del veterinario: ', mensaje_error='Veterinario Inexistente.', vector=vector_veterinario, vector_a_mostrar = tema_vector, tema ='\n====Veterinarios Disponibles====\n')

    return cadena



def elegir_servicios(vector_servicios: list)-> str:
    """Solicitar al usuario el nombre de un Servicio y validamos si se encuentra disponible utilizando la funcion get_string_validate.

    Args:
        vector_servicios (List): Lista que se utilizara en la funcion get_string_validate para validar si pertenece al veterinaria.
        tema_vector (List): Lista que se utilizara para darle vista previa al usuario al momento de seleccionar sus intereses
    Returns:
        str: Devuelve el servicio ingresado del veterinario y la validacion correctamente.
    """
    servicios_precios = ['Consulta General - $15000', 'Vacunacion - $20000', 'Control Post-Quirurgico - $30000']


    cadena = get_string_validate(mensaje='\nIngrese un servicio: ', mensaje_error='Servicio Inexistente.', vector=vector_servicios, vector_a_mostrar = servicios_precios,tema='\n====Servicios Disponibles====\n')

    return cadena



def cantidad_turnos()->str:
    """Solicitar al usuario la cantidad de turnos que necesita y validar si esta entre 1 - 10 con la funcion get_string_numero.

    Returns:
        str: Devuelve la cadena numerica validada correctamente
    """
    cadena = get_string_numero(mensaje='Ingrese la cantidad de turnos que desee: ', mensaje_error='Error, La cantidad de turnos debe de ser entre 1 - 10', maximo_2_cifras = 11, bool_cifras=False)
    
    return cadena

def fijador_precios(vector_precio: list,cadena: str)->str:
    """Determina el precio correspondiente según el servicio ingresado por el usuario.

    Args:
        vector_precio (list): Lista cuyos elemento tendran los precios de los servicios
        cadena (str): Cadena de texto que contendra que servicio ingreso el usuario

    Returns:
        str: Devuelve en formato cadena numerica el precio del servicio elegido.
    """
    match cadena:
        case 'Consulta General':
            precio = vector_precio[0]
        case 'Vacunacion':
            precio = vector_precio[1]
        case 'Control Post-Quirurgico':
            precio = vector_precio[2]
    
    return precio

def cargar_listado(matriz: list, valor_vet: str, valor_serv: str, valor_precio: str , valor_turno: str):
    """Cargar los datos de un veterinario, servicio, precio del servicio y la cantidad de turnos ingresado en la posicion vacia de una matriz

    Args:
        matriz (list): Determinar en donde se guardar los datos de una matriz
        valor_vet (str): Nombre del veterinario en formato cadena de texto
        valor_serv (str): Nombre del servicio en formato cadena de texto
        valor_precio (str): Precio del servicio en formato cadena numerica
        valor_turno (str): Cantidad de turnos en formato cadena numerica
    """
    i = 0
    while i < len(matriz) and matriz[i][0] != '':
        i += 1

    matriz[i][0] = valor_vet
    matriz[i][1] = valor_serv
    matriz[i][2] = valor_precio
    matriz[i][3] = valor_turno


def cargar_valor_lista_a_matriz(matriz: list, lista: list, indice: int, valor: int):
    """Cargar los valores de una lista en una columna especifica de una matriz si se cumple la condicion

    Args:
        matriz (list): Matriz de lista de listas donde se guardara los valores de la lista
        lista (list): Lista cuyos elementos estaran en una matriz
        indice (int): Determinar en que columna se guardara el valor de la lista en la matriz
        valor (int): Valor de referencia que debe coincidir para realizar la asignacion
    """
    for i in range(len(matriz)):
        if matriz[i][indice] == valor:
            matriz[i][indice] = lista[i]

def cargar_valor_matriz(matriz_a_cargar: list, matriz_a_exportar: list, indice: int, indice_exportar:int, valor: int):
    """Cargar los valores de una matriz (lista de listas) en una columna especifica de una matriz si se cumple la condicion

    Args:
        matriz_a_cargar (list): Matriz (lista de listas) donde se guardara los valores de la lista
        matriz_a_exportar (list): Matriz cuyos elemento se exportaran en la matriz a cargar
        indice (int): Determinar en que columna se guardara el valor de la matriz exportada en la matriz a cargar
        indice_exportar (int): Determinar en que columna se exportara el valor de la matriz a exportar en la matriz a cargar
        valor (int): Valor de referencia que debe coincidir para realizar la asignacion
    """
    for i in range(len(matriz_a_cargar)):
        if matriz_a_cargar[i][indice] == valor:
            matriz_a_cargar[i][indice] = matriz_a_exportar[i][indice_exportar]

def cargar_turnos(matriz: list, lista_nombre: list, valor_vet: str, valor_servicio:str, valor_turnos:str):
    """Cargar los nombre de los veterinarios y su cantidad de turnos por servicio.

    Args:
        matriz (list): Matriz donde se guardara los datos cargados
        lista_nombre (list): Lista de nombre de los veterinario que estan cargando en la matriz 
        valor_vet (str): Nombre del veterinario elegido
        valor_servicio (str): Nombre del servicio elegido
        valor_turnos (str): Cantidad de turnos ingresados
    """
    turno = cambiar_str_a_int(valor_turnos)
    
    indice_str_a_valor(matriz = matriz, valor=0)

    cargar_valor_lista_a_matriz(matriz, lista = lista_nombre, indice = 0, valor = '')

    estado = False
    
    for j in range(len(matriz)):
        if matriz [j][0] == valor_vet:
            estado = True
            match valor_servicio:
                case 'Consulta General':
                    matriz[j][1] += turno
                case 'Vacunacion':
                    matriz[j][2] += turno
                case _:
                    matriz[j][3] += turno
            if estado == True:
                break

def cambiar_str_a_int(cadena: str)->int:
    """Cambiar Los valores de cadena numero a un formato de numero entero.

    Args:
        cadena (str): La cadena numerica a cambiar por un nuevo formato

    Returns:
        int: Devuelve el cambio de formato de cadena numerica a numero entero.
    """
    estado = False
    if len(cadena) == 1:
        numero = ord(cadena)
        estado = True
    
    if estado == True:
        if numero >= 49 and numero <=57:
            nuevo_valor = numero - 48
    else:
        nuevo_valor = str_a_int(cadena)

    return nuevo_valor



def indice_str_a_valor(matriz: list, valor: any):
    """Reemplaza los valores una matriz de formato string a un formato determinado

    Args:
        matriz (list): Matriz (Lista de listas) donde se guardara los valores modificados
        valor (any): valor a determinar donde se guardara en la matriz
    """
    for i in range(len(matriz)):
        for j in range(1,len(matriz[0])):
            if matriz [i][j] == '':
                matriz[i][j] = valor

def lista_valor_a_int(lista:list):
    """Convierte todos los valores de una lista a numeros enteros utilizando la función str_a_int().

    Args:
        lista (list): Lista cuyos elementos son cadena numericas a convertir.
    """
    for k in range(len(lista)):
        lista[k] = str_a_int(lista[k])

def submenu_consultas(matriz: list, lista_precio: list, list_servicios: list):
    while True:
        Menu_opcion = get_string_numero(mensaje='\nMenu de opciones:\n\n1-Total de turnos por veterinario\n2-Promedio de turnos por servicio\n3-A-Z con total recaudado por veterinario\n4-Recaudación total acumulada\n5-% de cada servicio sobre el total de turnos\n6-Veterinario con menor turno\n7-Porcentaje de turnos por veterinario\n8-Servicio mas solicitado por veterinario\n9-El servicio que más recaudó en promedio\n10-Listado veterinario con mayor promedio del total recaudado\n11-Volver\n\nEliga Una Opcion: ', mensaje_error = 'Error, el valor ingresado debe ser entre 1-11', maximo_2_cifras = 12,bool_cifras=False)
        match Menu_opcion:    
            case '1':
                total_turnos_x_veterinarios(matriz)
            case '2':
                promedios_turnos(matriz)
            case '3':
                valor_final_serv(matriz,lista_precio)
            case '4':
                recaudacion_total(matriz,lista_precio)
            case '5':
                porcentaje_servicios(matriz)
            case '6':
                veterinario_menor_turnos(matriz)
            case '7':
                porcentaje_turnos(matriz)
            case '8':
                servicio_mas_solicitado(matriz)
            case '9':
                servicio_mayor_promedio(matriz,lista_precio,list_servicios)
            case '10':
                promedio_veterinario(matriz,lista_precio)
            case '11':
                break


def registrar_turnos(lista_precio: list, matriz_turnos: list, lista_vet: list, vector_serv: list):
    """Cargar los valores ingresados por el usuario de su reservación a una matriz y muestra al final un resumen de los datos e importe total.

    Args:
        lista_precio (list): Lista de precios que se utilizara para la funcion fijador precios.
        matriz_turnos (list): Matriz en donde se guardaran todos los valores ingresados.
        lista_vet (list): Lista de nombres de veterinarios que se utilizara para la funcion elegir_veterinario.
        vector_serv (list): Lista de nombres de servicios que se utilizara para la funcion elegir_Servicios.
        vector_servicios_precios (list): Lista de los servicios con sus precios a mostrar a los usuario
    """
    
    veterinario = elegir_veterinario(vector_veterinario = lista_vet, tema_vector = lista_vet)

    servicio = elegir_servicios(vector_servicios = vector_serv)
    
    precio = fijador_precios(vector_precio = lista_precio, cadena = servicio)
 
    
    turnos = cantidad_turnos()

    
    importe_final = calculo_total(turno = turnos, valor = precio)

    # cargar_listado(matriz = matriz, valor_vet = veterinario, valor_serv = servicio, valor_precio = precio, valor_turno = turnos)
    
    cargar_turnos(matriz = matriz_turnos, lista_nombre = lista_vet, valor_servicio = servicio, valor_turnos = turnos, valor_vet = veterinario)
    
    
    print('=====================RESERVACION============================')
    
    print(f'Veterinario: {veterinario}\nServicio: {servicio}\nPrecio del servicio: ${precio}\nCantidad De Turnos: {turnos}\n\nImporte Total: ${importe_final}')

    print('========================FIN=================================')