from Metodos import Metodos

class Principal:
    def menu(self):
        metodos = Metodos()
        while True:
            print ("-" *35)
            print ("MENU DE CALIFICACIONES DE LA FCI")
            print ("1. Ingresar estudiante y calificacion")
            print ("2. Ver registros con ZIP")
            print ("3. Redondear notas con MAP")
            print ("4. Aprobados con FILTER")
            print ("5. Reprobados con FILTER")
            print ("6. Promedio del curso con REDUCE")
            print ("7. Nota maxima con REDUCE")
            print ("8. Nota minima con REDUCE")
            print ("9. Salir")

            opcion = input("Ingrese una opcion: ")

            if opcion == "1":
                while True:
                    estudiante = input("Ingrese el nombre del estudiante: ")
                    try: 
                        calificacion = float(input("Ingrese la calificacion: "))
                        if calificacion < 0 or calificacion > 10:
                            print ("Error: Ingrese un valor entre 0 y 10*********")
                            continue
                        metodos.ingresar(estudiante, calificacion)
                        print (f"[{estudiante}, {calificacion}] agregado correctamente")
                    except ValueError:
                        print ("Error: La calificacion debe ser numerica*********")
                    continuar = input("Quiere ingresar otro estudiante? (S/N):").upper()
                    if continuar != "S":
                        break
            elif opcion == "2":
                if metodos.esta_vacia():
                    print ("No existen regiswtros")
                else: 
                    registros = metodos.combinar_zip()
                    print (f"Registros combinados con ZIP: \n{registros}")
            elif opcion == "3":
                if metodos.esta_vacia():
                    print ("No existen registros")
                else: 
                    registros_redondeados = metodos.combinar_redondeado_zip()
                    print (f"Registros combinados con MAP y ZIP: \n {registros_redondeados}")

            elif opcion == "4":
                if metodos.esta_vacia():
                    print ("No existen registros")
                else: 
                    aprobados = metodos.aprobados_filter()
                    print (f"Estudiantes aprobados: \n{aprobados}")
            elif opcion =="5":
                if metodos.esta_vacia():
                    print ("No existen registros")
                else:
                    reprobados = metodos.reprobados_filter()
                    print (f"Estudiantes reprobados: \n{reprobados}")
            elif opcion == "6":
                if metodos.esta_vacia():
                    print ("No existen registros")
                else:
                    promedio = metodos.promedio_reduce()
                    print (f"Promedio del curso de FCI: \n {promedio}")

            elif opcion =="7":
                if metodos.esta_vacia():
                    print ("No existen registros")
                else:
                    nota_maxima = metodos.nota_maxima_reduce()
                    print (f"La nota mas alta es: {nota_maxima}")

            elif opcion == "8":
                if metodos.esta_vacia():
                    print ("No existen registros")
                else: 
                    nota_menor = metodos.nota_menor_reduce()
                    print (f"La nota mas baja es: {nota_menor}")

            elif opcion == "9":
                print ("Saliendo....")
                break
            else:
                print ("Opcion incorrecta. Intente nuevamente")

if __name__ == "__main__":
    principal = Principal()
    principal.menu()
    
