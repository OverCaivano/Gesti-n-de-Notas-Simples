from writer import Writer
from reader import Reader

writer = Writer()
reader = Reader()

while True:
    print("\n--- Menú de Notas ---")
    print("1. Agregar una nota")
    print("2. Ver todas las notas")
    print("0. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        nota = input("Escribí tu nota: ")
        writer.addNote(nota)
        print("Nota guardada.")

    elif opcion == "2":
        notas = reader.getAllNotes()
        if len(notas) == 0:
            print("No hay notas guardadas.")
        else:
            print("--- Notas ---")
            for i in range(len(notas)):
                print(f"{i + 1}. {notas[i].strip()}")

    elif opcion == "0":
        print("¡Hasta la proxima!")
        break

    else:
        print("Opción inválida.")