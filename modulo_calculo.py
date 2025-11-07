import modulo_salidas
import input_validate

def calculo_total(turno: str,valor: str)->int:
    """Calcular la cantidad total de turnos multiplicando por el precio del servicio elegido.

    Args:
        turno (str): Cantidad de turnos ingresado en formato cadena numerica
        valor (str): Precio del servicio seleccionado en formato cadena numerica

    Returns:
        int: Devuelve el resultado de la operacion total en formato entero.
    """
    cant_turnos = input_validate.str_a_int(turno)
    
    importe_final = cant_turnos * valor

    return importe_final

def suma_total_columna(matriz: list,indice: int):
    """Sumar todos los valores numericos de una columna especifica de una matriz.

    Args:
        matriz (list): Matriz cuyos elementos se utilizaran en la suma
        indice (int): Posicion de la columna de la matriz que se utilizaran en la suma

    Returns:
        _int_: Devuelve el resultado final de la suma. 
    """
    resultado = int(0)
    
    for i in range(len(matriz)):
        resultado += matriz[i][indice]
    
    return resultado

def division_columna(matriz: list, numero: int):
    """Divide un número por la cantidad de filas de una matriz.

    Args:
        matriz (list): matriz (Lista de listas) utilizada como referencia
        numero (_type_): Resultado de una operacion anterior

    Returns:
        _int_: Devuelve la operacion final de la division.
    """
    resultado = 0
    divisor = len(matriz)

    resultado = numero/divisor
    
    return resultado

def total_turnos_x_veterinarios(matriz: list, mostrar=True):
    """Calcular la cantidad total de turnos de cada veterinario.

    Args:
        matriz (list): Matriz (lista de listas) utilizada como referencia
        mostrar (bool, optional): Si es true, muestra un listado de la cantidad total de turnos de cada veterinario. Defaults to True.

    Returns:
        _List_: Devuelve una matriz que contiene los veterinarios y la cantidad total de turnos que tiene cada uno.
    """
    turnos_veterinarios = input_validate.creacion_matriz(valor = 0 , columnas=2, filas=len(matriz))

    input_validate.cargar_valor_matriz(matriz_a_cargar = turnos_veterinarios, matriz_a_exportar = matriz, indice = 0, indice_exportar = 0, valor = 0)

    for i in range(len(matriz)):
        turnos_veterinarios[i][1] = matriz[i][1] + matriz[i][2] + matriz[i][3]
    
    if mostrar == True:
        print(f'Veterinarios         |   Cantidad Total    |')  
        print(f'\n{'Nombres':20} | {'Turnos':^19} |')
        
        print('--------------------------------------------')

        
        for s in range(len(turnos_veterinarios)):
                print(f'{turnos_veterinarios[s][0]:20} | {turnos_veterinarios[s][1]:^20}|')
    
    return turnos_veterinarios
    


def promedios_turnos(matriz: list):
    """Calcula y muestra el promedio de turnos por servicio entre todos los veterinarios.

    Args:
        matriz (list): Matriz (lista de listas) utilizada como referencia.
    """
    valor_indice_1 = suma_total_columna(matriz, indice=1)
    valor_indice_2 = suma_total_columna(matriz, indice=2)
    valor_indice_3 = suma_total_columna(matriz, indice=3)

    consulta_general = division_columna(matriz, valor_indice_1)
    vacunacion = division_columna(matriz, valor_indice_2)
    control_post_quirurgico = division_columna(matriz, valor_indice_3)

    print(f'Promedios De Servicios:')
    print(f'Consulta General: {consulta_general}')
    print(f'Vacunacion: {vacunacion}')
    print(f'Control post-quirurgico: {control_post_quirurgico}')

def suma_total_fila(matriz: list):
    """Suma todos los valores de una matriz (excepto la primera columna). 

    Args:
        matriz (list): matriz (Lista de listas) utilizada como referencia

    Returns:
        _int_: devuelve el valor final de la operacion.
    """
    resultado = int(0)

    for i in range(len(matriz)):
        for j in range(1,len(matriz[0])):
            resultado += matriz[i][j]

    return resultado

def encontrar_minimo_maximo(matriz: list, estado = True) -> int:
    """Dependiendo del usuario la funcion determinar el valor maximo o minimo de una coleccion

    Args:
        matriz (list): Matriz (lista de listas) utilizada como referencia
        estado (bool, optional):Si es true Buscar el valor maximo de una coleccion. Defaults to True.
                                Si es false buscar el valor minimo de una coleccion.
    Returns:
        int: _description_
    """
    valor = 0
    bandera = True

    if estado == True: 
        for i in range(len(matriz)):
            if bandera == True or matriz[i][1] > valor: #Valor Maximo
                valor = matriz[i][1]
                bandera = False

    if estado == False:
        for i in range(len(matriz)):
            if bandera == True or matriz[i][1] < valor: # Valor Minimo
                valor = matriz[i][1]
                bandera = False

    return valor

def veterinario_menor_turnos(matriz: list):
    """Determinar los veterinarios que tienen la menor cantidad de turnos totales.

    Args:
        matriz (list): matriz (lista de lista) utilizada como referencia
    """
    listado_turnos = total_turnos_x_veterinarios(matriz,mostrar=False)
    
    menor_valor = encontrar_minimo_maximo(matriz = listado_turnos, estado=False)

    for encontrar in range(len(listado_turnos)):
        if listado_turnos[encontrar][1] == menor_valor:
            nombre = listado_turnos[encontrar][0]
            print(f'El Veterinario {nombre} tiene la menor o igual cantidad de turnos con un total de {menor_valor} turnos.') 

# def veterinario_menor_turnos(matriz: list):
#     """Determinar los veterinarios que tienen la menor cantidad de turnos totales.

#     Args:
#         matriz (list): matriz (lista de lista) utilizada como referencia
#     """
#     menor_turno = input_validate.creacion_matriz(valor = 0,columnas = 2,filas = len(matriz))
#     bandera = True

#     input_validate.cargar_valor_matriz(matriz_a_cargar = menor_turno, matriz_a_exportar = matriz, indice = 0, indice_exportar = 0, valor=0)
    
#     for j in range(len(matriz)):
#         menor_turno[j][1] = matriz[j][1] + matriz[j][2] + matriz[j][3]
    
#     for k in range(len(menor_turno)):
#         for s in range(1,len(menor_turno[k])):
#             if bandera == True or menor_turno[k][s] < menor:
#                 menor = menor_turno[k][s]
#                 bandera = False
    
#     for encontrar in range(len(menor_turno)):
#         if menor_turno[encontrar][1] == menor:
#             nombre = menor_turno[encontrar][0]
#             print(f'El Veterinario {nombre} tiene la menor cantidad de turnos con un total de {menor} turnos.') 

def multiplicacion_columnas(matriz: list, lista: list):
    """Multiplica las columnas numéricas de la matriz por los valores de la lista correspondiente.

    Args:
        matriz (list): matriz(lista de listas) utilizada como referencia
        lista (list): Lista utilizada como referencia
    """
    for j in range(len(matriz)):
            matriz[j][1] = matriz[j][1] * lista[0]
            matriz[j][2] = matriz[j][2] * lista[1]
            matriz[j][3] = matriz[j][3] * lista[2]

def valor_final_serv(matriz: list, lista_precio: list, mostrar=True):
    """Calcular la recaudacion total de generado de cada veterinario y lo muestra

    Args:
        matriz (list): Matriz(Lista de listas) con los turnos por servicio
        lista (list): lista de precio por servicio
        mostrar (bool, optional): Muestra los datos de la recaudacion de cada veterinario de forma ordenada. True.

    Returns:
        _List_: Matriz con los veterinarios y su recaudacion total.
    """
    nueva_matriz = input_validate.creacion_matriz(valor=0,columnas=2,filas=len(matriz))

    input_validate.cargar_valor_matriz(matriz_a_cargar = nueva_matriz, matriz_a_exportar = matriz, indice_exportar = 0, indice = 0, valor= 0)

    # for i in range(len(nueva_matriz)):
    #         if nueva_matriz[i][0] == 0:
    #             nueva_matriz[i][0] = matriz[i][0]
    
    for j in range(len(matriz)):
            nueva_matriz[j][1] = matriz[j][1] * lista_precio[0]+matriz[j][2] * lista_precio[1]+matriz[j][3] * lista_precio[2]

    modulo_salidas.ordenamiento_burbuja(nueva_matriz)

    if mostrar == True:
        print(f'Veterinarios         | Recaudacion         |')  
        print(f'\n{'Nombres':20} | {'$ Valor Final $':^19} |')
        
        print('--------------------------------------------')

        
        for s in range(len(nueva_matriz)):
                print(f'{nueva_matriz[s][0]:20} | {nueva_matriz[s][1]:^20}|')
    
    return nueva_matriz

# valor_final_serv(matriz_turnos,precios)

def porcentaje_division(resultado: float, divisor: float):
    """ Calcula el porcentaje de un número respecto a otro.

    Args:
        resultado (float): Numero flotante que se utiliza como dividendo
        divisor (float): Numero flotante que se utiliza como divisor

    Returns:
        _float_: Devuelve el resultado final de la operacion.
    """
    resultado_total = (resultado/divisor)*100

    return resultado_total

def recaudacion_total(matriz: list, lista: list, mostrar=True):
    """Calcular la recaudacion total de todos los veterinarios.

    Args:
        matriz (list): Matriz (lista de listas) utilizada para determinar el total de recaudacion de cada veterinario
        lista (list): Lista con los precios de los servicios
        mostrar (bool, optional): Si es True Muestra la recaudacion total de la veterinaria. Defaults to True.

    Returns:
        _type_: Devuelve el resultado final de la operacion.
    """
    matriz_recaudacion = valor_final_serv(matriz, lista, mostrar=False)

    resultado = suma_total_fila(matriz_recaudacion)

    if mostrar ==True:
        print(f'La recaudacion total de todos los veterinarios es de: ${resultado}')
        
    return resultado

# print(recaudacion_total(matriz_turnos,lista=precios))

def porcentaje_servicios(matriz: list):
    """Calcula y muestra el porcentaje de turnos por tipo de servicio respecto al total general de turnos.

    Args:
        matriz (list): Matriz (lista de listas) utilizada con la cantidad de total turnos por cada veterinario veterinario.
    """
    valor_indice_n1 = suma_total_columna(matriz, indice = 1)
    valor_indice_n2 = suma_total_columna(matriz, indice = 2)
    valor_indice_n3 = suma_total_columna(matriz, indice = 3)

    total_turnos = valor_indice_n1 + valor_indice_n2 + valor_indice_n3

    consulta_general = porcentaje_division(resultado = valor_indice_n1, divisor = total_turnos)
    vacunacion = porcentaje_division(resultado = valor_indice_n2,divisor = total_turnos)
    control_post_quirurgico = porcentaje_division(resultado = valor_indice_n3, divisor = total_turnos)
    
    print(f'Consulta General: % {consulta_general:5.2f}')
    print(f'Vacunacion: % {vacunacion:5.2f}')
    print(f'Control Post-Quirurgico: % {control_post_quirurgico:5.2f}')

def porcentaje_turnos(matriz: list):
    """Calcular el porcentaje de turnos de cada turnos por la cantidad total de turnos generales y lo muestra.

    Args:
        matriz (_list_): Matriz (lista de listas) utilizada para la suma de total de turnos generales.
    """
    nueva_matriz = input_validate.creacion_matriz(valor = 0,columnas = 2,filas = len(matriz))

    input_validate.cargar_valor_matriz(matriz_a_cargar = nueva_matriz, matriz_a_exportar = matriz, indice_exportar = 0, indice = 0, valor= 0)

    # for i in range(len(nueva_matriz)):
    #     if nueva_matriz[i][0] == 0:
    #         nueva_matriz[i][0] = matriz[i][0]
    
    total_turnos = suma_total_fila(matriz)

    for j in range(len(matriz)):
        nueva_matriz[j][1] = matriz[j][1] + matriz[j][2] + matriz[j][3]
    
    for k in range(len(nueva_matriz)):
        nueva_matriz[k][1] = porcentaje_division(resultado = nueva_matriz[k][1],divisor = total_turnos)
    
    print("\n================== PORCENTAJE DE TURNOS POR VETERINARIO ==================")
    print(f'\n{'Nombres':20} | {'% Porcentaje %':^19} |')

    print('--------------------------------------------')

        
    for s in range(len(nueva_matriz)):
                print(f'{nueva_matriz[s][0]:20} | {nueva_matriz[s][1]:^20.2f}|')


def servicio_mas_solicitado(matriz: list):
    """Calcular el servicio mas solicitado de cada veterinario respecto a la cantidad de turnos de cada uno de sus servicios

    Args:
        matriz (list): Matriz (lista de listas) utilizada para saber la cantidad de turnos de cada servicio y compra
    """
    for i in range(len(matriz)):
        estado = True
        contador = 1
        valor_maximo = 0
        for j in range(1,len(matriz[i])):
            if estado == True or matriz[i][j] > valor_maximo:
                valor_maximo = matriz [i][j]
                estado = False
            contador+=1
            if contador == len(matriz[0]):
                for k in range(1,len(matriz[i])):
                    if valor_maximo == matriz[i][k]:
                        match k:
                            case 1:
                                servicio = 'Consulta General'
                            case 2:
                                servicio = 'Vacunacion'
                            case 3:                                
                                servicio = 'Control Post-Quirurgico'
                        nombre = matriz[i][0]
                        print(f'El veterinario {nombre}, su servicio mas solicitado es {servicio} con un total de {valor_maximo} turnos. ')

def servicio_mayor_promedio(matriz: list, lista_precios: list, lista_serv: list):
    """Calcular el servicio que mas recaudio por promedio.

    Args:
        matriz (list): Matriz (lista de listas) utilizada para cargar los valores a una nueva matriz
        lista_precios (list): Lista utilizada para realizar la multiplicacion de los precios de los servicios con la cantidad total de turnos de cada servicio. 
        lista_serv (list): Lista utilizada para cargar los servicios en una nueva matriz.
    """
    nuevo_listado = input_validate.creacion_matriz(valor = '', columnas = len(matriz[0]), filas = len(matriz))

    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            nuevo_listado[i][j] = matriz[i][j]

    lista_promedios = input_validate.creacion_matriz(valor = 0, columnas = 2, filas = len(lista_serv))

    turnos_consulta_general = suma_total_columna(nuevo_listado, indice = 1)
    turnos_vacunacion = suma_total_columna(nuevo_listado, indice = 2)
    turnos_control_post_quirurgico = suma_total_columna(nuevo_listado, indice = 3)

    multiplicacion_columnas(nuevo_listado, lista_precios)

    consulta_general = suma_total_columna(nuevo_listado, indice = 1)
    vacunacion = suma_total_columna(nuevo_listado, indice = 2)
    control_post_quirurgico = suma_total_columna(nuevo_listado, indice = 3)

    for i in range(len(lista_promedios)):
        if lista_promedios[i][0] == 0:
            lista_promedios[i][0] = lista_serv [i]
            match i:
                case 0:
                    if turnos_consulta_general != 0:
                        lista_promedios[i][1] = consulta_general/turnos_consulta_general
                case 1:    
                    if turnos_vacunacion != 0:
                        lista_promedios[i][1] = vacunacion/turnos_vacunacion
                case 2:
                    if turnos_control_post_quirurgico != 0:
                        lista_promedios[i][1] = control_post_quirurgico/turnos_control_post_quirurgico
    maximo = 0
    estado = True
    for j in range(len(lista_promedios)):
            if estado == True or lista_promedios[j][1] > maximo:
                maximo = lista_promedios[j][1]
                nombre = lista_promedios[j][0]
                estado = False
        
    print(f'El Servicio con mayor promedio es {nombre} con un valor de ${maximo}')


def promedio_veterinario(matriz: list, lista_precio:list , mostrar=True):
    """Calcular el promedio de la recaudacion total de los veterinarios y muestra los veterinarios que superen la recaudacion promedio del total.

    Args:
        matriz (list): Matriz (lista de listas) utilizada para realizar operacion en distintas funciones.
        lista_precio (list): Lista de precio por servicio utilizada en una funcion. 
        mostrar (bool, optional): Si es true, Muestra los valores finales de la funcion. Defaults to True.
    """
    total = recaudacion_total(matriz, lista_precio, mostrar=False)
    
    promedio_total = division_columna(matriz, total)

    recaudacion_veterinarios = valor_final_serv(matriz , lista_precio, False)
    
    listado_veterinario_prom = []

    for i in range(len(recaudacion_veterinarios)):
            if recaudacion_veterinarios[i][1] > promedio_total:
                listado_veterinario_prom += [recaudacion_veterinarios[i]]
    if mostrar ==True:        
        print('Veterinarios      | Recaudacion Mayor Promedio |')  
        print(f'\n{'Nombres':17} |  {'$ Valor Final $':^23}   |')
            
        print('-----------------------------------------------')

            
        for s in range(len(listado_veterinario_prom)):
            print(f'{listado_veterinario_prom[s][0]:17} | {listado_veterinario_prom[s][1]:^23}    |')

matriz_turnos = [
    ["Neiner Maximiliano", 5, 3, 2],
    ["Villegas Octavio", 4, 2, 3],
    ["Cardozo Marina", 6, 4, 1],
    ["Baus Christian", 3, 5, 2],
    ["Luccheta Giovanni", 2, 4, 4],
    ["Fernández David", 5, 3, 3],
    ["Ochoa Gonzalo", 7, 2, 1],
    ["Gatto Catriel", 4, 3, 2],
    ["Fernández Mariano", 6, 4, 2],
    ["Bustos Gil Felipe", 3, 2, 4]
]

# def servicio_menor(matriz: list):
    
#     acumulador_consultas = 0
#     acumulador_vacunacion = 0
#     acumulador_control = 0


#     for i in range(1,len(matriz)):
#         for j in range(i+1,len(matriz[i])):
#             if i == 1:
#                 acumulador_consultas += matriz[1][i]-matriz[1][j]
#             elif i == 2:
#                 acumulador_vacunacion += matriz[2][i]-matriz[2][j]
#             else:
#                 acumulador_control += matriz[3][i]-matriz[3][j]
    
#     lista = [
#         ['consulta general',acumulador_consultas],
#         ['vacunacion',acumulador_vacunacion],
#         ['control post-quirurgico',acumulador_control] 
#     ]

#     maximo = 0
#     estado = True
#     for s in range(len(lista)):
#             if estado == True or lista[s][1] > maximo:
#                 maximo = lista[s][1]
#                 nombre = lista[s][0]
#                 estado = False

#     print(f'Servicio: {nombre} y {maximo}')

