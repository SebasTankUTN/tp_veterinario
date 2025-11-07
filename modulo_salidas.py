from modulo_calculo import *
from modulo_salidas import *

def mostrar_matriz(matriz: list):
    """Muestra una Matriz (lista de listas) en formato tabular por consola.

    Args:
        matriz (list): Matriz a mostrar, representada como una lista de listas
    """
    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            print(f'{matriz[i][j]}',end=' ')
            print()

def mostrar_lista (lista: list):
    """Muestra los elemento de una lista en formato tabular por consola

    Args:
        lista (list): Lista cuyo elemento se le mostraran al usuario
    """
    for i in range(len(lista)):
        print(lista[i],end=' ')
        print()


def mostrar_datos(Tema: str,lista: list):
    """Muestra un título y los datos asociados de una lista

    Args:
        Tema (str): Cadena de texto indicando el tema principal de una lista
        lista (list): Una lista que se mostraran al usuario por formato tabular por consola.
    """
    print(Tema)
    
    mostrar_lista(lista)

def mostrado_listado(matriz: list):
    """Muestra los datos de una matriz que contiene un registro de los veterinarios  Ordenados A-Z con la cantidad de turnos total que tiene de cada servicio con su precio correspondiente.

    Args:
        matriz (list): Matriz a mostrar
    """
    ordenamiento_burbuja(matriz)

    print('\nVeterinario          | Servicio                  | Precio     | Turnos')

    print('----------------------------------------------------------------------------')

    for i in range(len(matriz)):
        if matriz [i][0] !='':
            print(f'{matriz[i][0]:20} | {matriz[i][1]:25} | {matriz[i][2]:10} | {matriz[i][3]:10}')


def listado_turnos(matriz: list):
    """Muestra los datos de una matriz que contiene un registro de los veterinarios  Ordenados A-Z con la cantidad de turnos total que tiene de cada servicio con su precio correspondiente. 

    Args:
        matriz (list): Matriz a mostrar
    """
    ordenamiento_burbuja(matriz)

    print('=====================================LISTADO DE TURNOS=========================================')
    print(f'Veterinarios         |                             Servicios                                   |')  
    print(f'\n{'Nombres':20} | {'Consulta General':^19} | {'Vacunacion':^19}  | {'Control Post Quirurgico':^15}    |')

    print('-----------------------------------------------------------------------------------------------')

    for i in range(len(matriz)):
        if matriz [i][0] !='':
            print(f'{matriz[i][0]:20} | {matriz[i][1]:^19} | {matriz[i][2]:^19}  | {matriz[i][3]:^20}       |')
            
    print('                                                   Turnos                                      |')
    print('-----------------------------------------------------------------------------------------------')
    print('                     |       $15000        |        $20000        |        $30000              |')
    print('                                                   Precios                                     |        ')
    print('-----------------------------------------------------------------------------------------------')
    print('=====================================FIN DEL LISTADO===========================================')


def ordenamiento_burbuja(vector: list) -> None:
    """Ordena alfabeticamente los elementos de una lista utilizando el metodo burbuja.

    Args:
        vector (list): Lista de elementos que se realizara el orden de menor a mayor
    """
    
    for j in range(len(vector)):
        hubo_swap = False
        
        for i in range(len(vector) - 1 - j):
            if vector[i] > vector[i + 1]:
                aux = vector[i]
                vector[i] = vector[i + 1]
                vector[i + 1] = aux
                hubo_swap = True
        
        if hubo_swap == False:
            break


 