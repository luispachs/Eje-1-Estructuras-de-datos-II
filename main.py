"""
Diseño e implementación  de pilas y colas aplicadas a problemas reales
Activida de Eje 1
"""
from custom_queue import CustomQueue
from stack import Stack



print("Bienvenido. Sistema de administración de soliciudes")
print("Para ingresar una nueva solicitud, presione N")
print("Para mostrar las solicitudes pendientes, presiones M")
print("Para atender la siguiente solicitud, presione A")
print("Mostrar el numero de solicitudes, presione L")
print("Mostrar el historial de solicitudes atendidas, presione H")
print("Remover ultimo elemento del historial, presione D")
print("Mostrar primer elemento del historial, presione F")

print("para Salir, presione X")

requestList = CustomQueue()
requestHistorical = Stack()
key = None
while key != "X":

    key = str(input("Ingrese una opción: ")).upper()

    if key == "N":
        idStudent = input("Ingrese ID de estudiante: ")
        reason = input("Digite el motivo: ")
        request =(idStudent,reason)
        requestList.add(request)

    if key == "M":
        requestList.show()

    if key == "A":
        currentValue  = requestList.next()
        if currentValue != None:
            
            print(f"Solicitud de estudiante con id {currentValue[0]}, por motivo de {currentValue[1]}, fue atendida")
            requestHistorical.add(currentValue)

    if key == "L":
        length = requestList.length()
        print(f"Solicitudes pendiente: {length}")

    if key == "H":
        print(requestHistorical.show())
    if key == "D":
        requestHistorical.pop()
    if key == "F":
        print(requestHistorical.first())
    if key == "X":
        print("Bye!!")
        break
