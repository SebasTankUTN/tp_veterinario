import input_validate
import modulo_calculo
import modulo_salidas

veterinarios = ['Neiner Maximiliano','Villegas Octavio','Cardozo Marina','Baus Christian','Luccheta Giovanni','Fernández David','Ochoa Gonzalo','Gatto Catriel','Fernández Mariano','Bustos Gil Felipe']

servicios = ['Consulta General','Vacunacion','Control Post-Quirurgico']

precios = ['15000','20000','30000']

input_validate.lista_valor_a_int(precios)

turnos = input_validate.creacion_matriz(valor='',columnas = 4, filas = 10)

# matriz_turnos = [
#     ["Neiner Maximiliano", 5, 3, 2],
#     ["Villegas Octavio", 4, 2, 3],
#     ["Cardozo Marina", 6, 4, 1],
#     ["Baus Christian", 3, 5, 2],
#     ["Luccheta Giovanni", 2, 4, 4],
#     ["Fernández David", 5, 3, 3],
#     ["Ochoa Gonzalo", 7, 2, 1],
#     ["Gatto Catriel", 4, 3, 2],
#     ["Fernández Mariano", 6, 4, 2],
#     ["Bustos Gil Felipe", 3, 2, 4]
# ]


seguir = 'si'

datos_cargados = False
while seguir == 'si':
    Menu = input_validate.get_string_numero(mensaje ='\nMenu de opciones:\n\n1-Registrar un turno\n2-Mostrar Todos Los Datos\n3-Consultas\n4-Salir del menu\n\nEliga Una Opcion: ', mensaje_error ='Error, el valor ingresado debe ser entre 1-4', maximo_2_cifras = 10, bool_cifras=True)
    match Menu:
        case '1':
            input_validate.registrar_turnos(lista_precio = precios, matriz_turnos = turnos, lista_vet = veterinarios, vector_serv = servicios)
            datos_cargados = True
        case '4':
            seguir = 'no'
        case _:
            if datos_cargados == True:
                if Menu == '2':
                    modulo_salidas.listado_turnos(turnos)
                else:
                    input_validate.submenu_consultas(matriz = turnos, lista_precio = precios, list_servicios = servicios)
            else:
                print('Error, Primero debe registrar un turno para que sea muestren los datos.')

