# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "marimo",
# ]
# ///

import marimo

__generated_with = "0.23.0"
app = marimo.App(
    width="medium",
    css_file="/usr/local/_marimo/custom.css",
    auto_download=["html"],
)


@app.cell
def _():
    import marimo as mo

    return


@app.cell
def _():
    distancia = float(input("Ingrese la distancia recorrida en km.:"))
    tiempo    = float(input("Ingrese el tiempo de viaje en horas:"))
    velocidad = distancia/tiempo
    print(f"La velocidad promedio alcanzada durante el viaje es {velocidad:.2f} km/hora", )
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
