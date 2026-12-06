# Problema 5: Cálculo de horas semanales y clasificación de jornada laboral

def calcular_y_clasificar_jornada(horas_semana):
    """
    Recibe una lista con las horas trabajadas de lunes a viernes.
    Retorna el total de horas y la clasificación de la jornada.
    """
    total_horas = 0
    for hora in horas_semana:
        total_horas += hora

    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total_horas, clasificacion


def main():
    # Matriz: [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
    matriz_horas = [
        ["Ana", 8, 8, 8, 8, 8],
        ["Carlos", 9, 9, 8, 9, 8],
        ["Lucía", 7, 8, 8, 7, 6],
        ["Mateo", 10, 8, 9, 8, 7]
    ]

    print("=== REPORTE SEMANAL DE JORNADA LABORAL ===\n")

    for fila in matriz_horas:
        nombre = fila[0]
        horas_dias = fila[1:]  # Toma de Lunes a Viernes

        total, jornada = calcular_y_clasificar_jornada(horas_dias)

        print(f"Recurso: {nombre} | Total horas: {total} | Clasificación: {jornada}")


if __name__ == "__main__":
    main()