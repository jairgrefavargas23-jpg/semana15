
contactos = {}

contactos["Juan"] = "1501072837"
contactos["Maria"] = "0987654321"
contactos["Pedro"] = "0971112233"

print("Lista de contactos:")
for nombre, numero in contactos.items():
    print(nombre, ":", numero)

buscar = input("Ingrese el nombre del contacto a buscar: ")
if buscar in contactos:
    print("Número:", contactos[buscar])
else:
    print("Contacto no encontrado")

eliminar = input("Ingrese el nombre del contacto a eliminar: ")
if eliminar in contactos:
    del contactos[eliminar]
    print("Contacto eliminado")
else:
    print("No existe ese contacto")

print("Contactos actualizados:")
for nombre, numero in contactos.items():
    print(nombre, ":", numero)