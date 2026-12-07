# Fase 5 - Evaluación Final POA
# Fundamentos de Programación
# Estudiante: Wilson Adrian Vergel Arzuza
# Grupo: 213022_392
# Problema 1: Nivel de compromiso de clientes

import tkinter as tk

# Cada fila guarda el ID del cliente, la duración en segundos y los clics.
sesiones = [
    [101, 240, 12],
    [102, 45, 5],
    [104, 210, 10],
    [105, 90, 2],
    [103, 120, 6],
    [106, 180, 8]
]


def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def mostrar_informe():
    ventana = tk.Tk()
    ventana.title("Problema 1 | Compromiso de clientes")
    ventana.configure(bg="#EEF3F8")
    ventana.resizable(False, False)

    # La cabecera y la tabla se organizan de arriba hacia abajo con pack.
    tk.Label(
        ventana, text="Compromiso de clientes", bg="#163252", fg="white",
        font=("Segoe UI", 22, "bold"), padx=32, pady=18
    ).pack(fill="x")
    tk.Label(
        ventana, text="Wilson Adrian Vergel Arzuza  •  Grupo 213022_392",
        bg="#EEF3F8", fg="#334B66", font=("Segoe UI", 10)
    ).pack(pady=(12, 14))

    tabla = tk.Frame(ventana, bg="#EEF3F8")
    tabla.pack(padx=24)

    # grid ubica cada celda según su fila y su columna.
    titulos = ["ID del cliente", "Duración (s)", "Clics", "Compromiso"]
    for columna, titulo in enumerate(titulos):
        tk.Label(
            tabla, text=titulo, width=15, bg="#25486E", fg="white",
            font=("Segoe UI", 10, "bold"), pady=9
        ).grid(row=0, column=columna, sticky="nsew")

    colores = {"Alto": "#D6F2E7", "Medio": "#FFF0C6", "Bajo": "#FADDE4"}
    totales = {"Alto": 0, "Medio": 0, "Bajo": 0}

    for fila, sesion in enumerate(sesiones, start=1):
        id_cliente, duracion, clics = sesion
        nivel = clasificar_compromiso(duracion, clics)
        totales[nivel] += 1

        datos = [id_cliente, duracion, clics, nivel]
        fondo_fila = "white" if fila % 2 == 1 else "#E2EAF4"
        for columna, dato in enumerate(datos):
            fondo = colores[nivel] if columna == 3 else fondo_fila
            tk.Label(
                tabla, text=dato, bg=fondo, fg="#163252",
                font=("Segoe UI", 11), pady=8
            ).grid(row=fila, column=columna, sticky="nsew")

    resumen = tk.Frame(ventana, bg="#EEF3F8")
    resumen.pack(pady=16)
    for nivel in totales:
        tk.Label(
            resumen, text=f"{nivel}  {totales[nivel]}", width=11,
            bg=colores[nivel], fg="#163252", font=("Segoe UI", 10, "bold"),
            pady=6
        ).pack(side="left", padx=4)

    tk.Button(
        ventana, text="Finalizar", command=ventana.destroy, width=12,
        bg="#163252", fg="white", font=("Segoe UI", 10), cursor="hand2"
    ).pack(pady=(0, 16))
    ventana.mainloop()


if __name__ == "__main__":
    mostrar_informe()
