def procesar_recurso(nombre, horas_diarias):
    """
    Calcula el total de horas semanales y clasifica la jornada.
    Parámetros:
        nombre (str): Nombre del recurso.
        horas_diarias (list): Lista con las horas trabajadas de lunes a viernes.
    Retorna:
        tuple: (total_horas, clasificacion)
    """
    total = sum(horas_diarias)
    clasificacion = "Sobretiempo" if total > 40 else "Horario Estándar"
    return total, clasificacion


def main():
    # Matriz con 4 recursos: [Nombre, L, M, X, J, V]
    matriz = [
        ["Ana",    8, 8, 8, 8, 8],
        ["Luis",   9, 9, 9, 9, 5],
        ["Marta",  7, 8, 8, 8, 10],
        ["Carlos", 10, 10, 10, 10, 5]
    ]

    print("Reporte de horas semanales")
    print("-" * 35)
    for fila in matriz:
        nombre = fila[0]
        horas = fila[1:6]  # lunes a viernes
        total, clasificacion = procesar_recurso(nombre, horas)
        print(f"Recurso: {nombre:8} | Total: {total:2} h | Clasificación: {clasificacion}")

    # Verificar si alguien excedió las 40 horas
    excedidos = [fila[0] for fila in matriz if sum(fila[1:6]) > 40]
    if excedidos:
        print("\nAtención: los siguientes recursos tienen sobretiempo:")
        for nombre in excedidos:
            print(f" - {nombre}")


if __name__ == "__main__":
    main()
    