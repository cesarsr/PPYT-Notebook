# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "marimo>=0.23.4",
#     "matplotlib==3.10.8",
# ]
# ///

import marimo

__generated_with = "0.23.5"
app = marimo.App(
    width="medium",
    css_file="/usr/local/_marimo/custom.css",
    auto_download=["html"],
)


@app.cell
def _():
    # Celda 1: Presentación 
    print("=== MI PRIMER PROYECTO EN MOLAB ===") 
    print("Nombre del estudiante: Aurelio") 
    print("Curso: Programación con Python I")
    return


@app.cell
def _():
    # Celda 2: Cálculos básicos
    a = 10
    b = 20
    resultado = a + b
    print(f"La suma de {a} + {b} = {resultado}")
    return


app._unparsable_cell(
    r"""
    # Celda 3: Trabajando con listas
    frutas = ["manzana", "banana", "naranja"]
    print("Mis frutas favoritas:")
    for fruta in frutas:
    """,
    name="_"
)


@app.cell
def _():
    # Celda 4: Gráfico simple
    import matplotlib.pyplot as plt
    x = [1, 2, 3, 4, 5]
    y = [2, 4, 6, 8, 10]

    plt.plot(x, y, 'bo-')
    plt.title('Mi primer gráfico')
    plt.xlabel('X')
    plt.ylabel('Y')
    plt.show()
    return


if __name__ == "__main__":
    app.run()
