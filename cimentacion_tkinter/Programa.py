import tkinter as tk
from tkinter import ttk, messagebox

def seleccionar_cimentacion_gui():
    # ---------------------------------------------
    # FUNCIÓN PARA VALIDAR NÚMEROS
    # ---------------------------------------------
    def validar_float(valor, campo):
        try:
            return float(valor)
        except ValueError:
            messagebox.showerror("Error", f"El valor de '{campo}' debe ser numérico.")
            return None

    # ---------------------------------------------
    # PROCESAR DATOS
    # ---------------------------------------------
    def procesar():
        tipo_suelo = combo_suelo.get().lower()

        capacidad = validar_float(entry_capacidad.get(), "Capacidad portante")
        if capacidad is None: return

        carga = validar_float(entry_carga.get(), "Carga total de la estructura")
        if carga is None: return

        nivel_freatico = combo_nivel.get().lower()

        profundidad = validar_float(entry_profundidad.get(), "Profundidad de desplante")
        if profundidad is None: return

        # ------------------------------------------------------------
        # MATRIZ DE REGLAS
        # ------------------------------------------------------------
        reglas = [
            [
                tipo_suelo in ["rocoso", "denso"] and capacidad > 200 and carga < 2000,
                "Zapata aislada",
                "El suelo es competente y soporta cargas bajas o medias."
            ],
            [
                capacidad > 150 and carga >= 2000,
                "Zapata corrida",
                "Capacidad media-alta con cargas longitudinales importantes."
            ],
            [
                capacidad <= 150 and carga > 3000,
                "Losa de cimentación",
                "La capacidad portante es baja y las cargas son elevadas."
            ],
            [
                tipo_suelo in ["arcilla", "limo"] and capacidad < 120,
                "Pilotes",
                "El suelo es compresible y con poca capacidad portante."
            ],
            [
                nivel_freatico == "si" and profundidad > 3,
                "Pilotes o pilas",
                "El nivel freático impide excavación segura en cimentaciones superficiales."
            ]
        ]

        recomendacion = "Cimentación superficial (zapatas o losa)"
        motivo = "Los parámetros caen dentro de un rango intermedio."

        for regla in reglas:
            if regla[0]:
                recomendacion, motivo = regla[1], regla[2]
                break

        messagebox.showinfo(
            "Resultado final",
            f"Tipo de cimentación recomendado:\n  ➤ {recomendacion}\n\nMotivo:\n  ➤ {motivo}"
        )

    # ---------------------------------------------
    # VENTANA PRINCIPAL
    # ---------------------------------------------
    ventana = tk.Tk()
    ventana.title("Sistema de Selección del Tipo de Cimentación")
    ventana.geometry("500x480")
    ventana.resizable(False, False)
    ventana.configure(bg="#1E1E2E")  # fondo oscuro elegante

    # ---------------------------------------------
    # ESTILOS
    # ---------------------------------------------
    estilo = ttk.Style()
    estilo.theme_use("clam")

    estilo.configure(
        "TLabel",
        background="#1E1E2E",
        foreground="white",
        font=("Arial", 11)
    )

    estilo.configure(
        "TCombobox",
        fieldbackground="#2A2A3C",
        background="#2A2A3C",
        foreground="white",
        arrowcolor="white"
    )

    estilo.configure(
        "TEntry",
        fieldbackground="#2A2A3C",
        foreground="white",
        insertcolor="white"
    )

    estilo.map("TCombobox",
        fieldbackground=[("readonly", "#2A2A3C")],
        foreground=[("readonly", "white")]
    )

    # ---------------------------------------------
    # TÍTULO
    # ---------------------------------------------
    titulo = tk.Label(
        ventana,
        text="SELECCIÓN DEL TIPO DE CIMENTACIÓN",
        font=("Arial", 15, "bold"),
        bg="#1E1E2E",
        fg="#66D9EF"
    )
    titulo.pack(pady=15)

    # ---------------------------------------------
    # FRAME DE ENTRADAS
    # ---------------------------------------------
    frame = tk.Frame(ventana, bg="#1E1E2E")
    frame.pack(pady=10)

    # ------------------------------------------------------------
    # CAMPOS
    # ------------------------------------------------------------
    ttk.Label(frame, text="Tipo de suelo:").grid(row=0, column=0, sticky="w", pady=5)
    combo_suelo = ttk.Combobox(
        frame, values=["rocoso", "denso", "arcilla", "arena", "limo"], state="readonly"
    )
    combo_suelo.grid(row=0, column=1, pady=5)
    combo_suelo.current(0)

    ttk.Label(frame, text="Capacidad portante (kN/m²):").grid(row=1, column=0, sticky="w", pady=5)
    entry_capacidad = ttk.Entry(frame)
    entry_capacidad.grid(row=1, column=1, pady=5)

    ttk.Label(frame, text="Carga total (kN):").grid(row=2, column=0, sticky="w", pady=5)
    entry_carga = ttk.Entry(frame)
    entry_carga.grid(row=2, column=1, pady=5)

    ttk.Label(frame, text="Nivel freático alto:").grid(row=3, column=0, sticky="w", pady=5)
    combo_nivel = ttk.Combobox(frame, values=["si", "no"], state="readonly")
    combo_nivel.grid(row=3, column=1, pady=5)
    combo_nivel.current(1)

    ttk.Label(frame, text="Profundidad de desplante (m):").grid(row=4, column=0, sticky="w", pady=5)
    entry_profundidad = ttk.Entry(frame)
    entry_profundidad.grid(row=4, column=1, pady=5)

    # ---------------------------------------------
    # BOTÓN PROCESAR
    # ---------------------------------------------
    boton = tk.Button(
        ventana,
        text="Procesar recomendación",
        command=procesar,
        font=("Arial", 12, "bold"),
        bg="#5A9E6F",
        fg="white",
        activebackground="#4E8A62",
        width=25,
        height=2,
        relief="flat",
        cursor="hand2"
    )
    boton.pack(pady=25)

    ventana.mainloop()


# EJECUTAR INTERFAZ
seleccionar_cimentacion_gui()
