from POO.clases.ejercicio1_poo import Ejercicio1
from POO.clases.ejercicio2_poo import Ejercicio2
from POO.clases.ejercicio3_poo import Ejercicio3
from POO.clases.ejercicio4_poo import Ejercicio4


def menu_principal():
    while True:
        print("Menú Principal")
        print("1 - Ejercicio 1")
        print("2 - Ejercicio 2")
        print("3 - Ejercicio 3")
        print("4 - Ejercicio 4")
        print("5 - Salir")
        op = int(input("Elija una opcion:"))

        match(op):
            case 1:
                test=Ejercicio1()
                test.leerdatos()
                test.realizarcalculos()
                test.mostrarresultados()
            case 2:
                test=Ejercicio2()
                test.verificar_contraseña()
            case 3:
                test=Ejercicio3()
                test.solicitar_palabra()
            case 4:
                test=Ejercicio4()
                test.leerdatos()
                test.realizar_calculos()
                test.mostrar_resultados()
            case 5:
                break
            case _:
                print("Opcion no válida")