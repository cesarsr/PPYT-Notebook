import marimo

__generated_with = "0.25.2"
app = marimo.App(auto_download=["html"])


@app.cell(hide_code=True)
def _():
    import marimo as mo

    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Introducción a los Cuadernos de Python con marimo

    **marimo** es un entorno de computación interactiva de código abierto y reactivo para Python que te permite escribir y ejecutar código, crear visualizaciones e incluir texto enriquecido, ecuaciones y elementos interactivos en un solo lugar.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## ¿Qué es un cuaderno marimo?

    - Un **cuaderno (notebook)** está compuesto por **celdas** que pueden contener código Python, texto enriquecido (**Markdown**), ecuaciones matemáticas ($\LaTeX$) y salidas visuales (gráficos, tablas e interfaces interactivas).
    - Es ampliamente utilizado para **análisis de datos**, **investigación científica**, **enseñanza** y **creación de prototipos**.
    - A diferencia de los cuadernos tradicionales, los cuadernos de marimo se guardan como archivos puros de Python (`.py`), fáciles de versionar con Git y ejecutar como scripts o aplicaciones web.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## ¿Por qué usar marimo?

    - **Exploración interactiva y reactiva:** Cuando modificas una variable o interactúas con un control visual, todas las celdas que dependen de ella se actualizan automáticamente.
    - Prototipado rápido y experimentación.
    - **Investigación 100% reproducible:** Combina código, explicaciones y resultados sin "estado oculto". El cuaderno siempre refleja exactamente lo que muestra el código en pantalla.
    - **Ejecución versátil:** Funciona en la nube (por ejemplo, en **Molab** sin instalar nada en tu computadora) o de forma local desde tu terminal o editor como VS Code.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Componentes básicos

    - **Celdas de código:** Ejecutan código Python. La última expresión de una celda (o lo que pases a `print()`) se muestra como salida.
    - **Celdas Markdown:** Permiten dar formato al texto, agregar encabezados, listas, imágenes y ecuaciones usando `mo.md(...)` o cambiando la vista de la celda a Markdown.
    - **Salidas (Outputs):** Visibles debajo de la celda de código por defecto (pueden mostrarse encima de la celda de código según tu configuración).
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Atajos de teclado útiles



    | **Atajo de teclado**                                   | **Acción**                                            |
    | :------------------------------------------------------ | :----------------------------------------------------- |
    | **`Ctrl/Cmd` + `Enter`**       | Ejecutar la celda actual sin pasar a la siguiente     |
    | **`Shift` + `Enter`**                                  | Ejecutar la celda actual y pasar a la siguiente abajo |
    | **`Ctrl/Cmd` + `Shift` + `R`** | Ejecutar todas las celdas pendientes del cuaderno     |
    | **`Ctrl/Cmd` + `K`**                       | Abrir la paleta de comandos                           |
    | **`Ctrl/Cmd` + `Shift` + `H`**  | Abrir atajos de teclado                               |
    | **`Ctrl/Cmd` + `S`**              | Guardar los cambios en tu cuaderno                    |
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    ## 1. Ejemplo de Celda de Código

    No te preocupes si aún no conoces todos los detalles de Python; aprenderás paso a paso en los módulos del curso. Aquí asignamos dos variables (`x` e `y`) y mostramos su suma:
    """)
    return


@app.cell
def _():
    # Asignamos valores y mostramos el resultado de la division con Ctrl Enter
    x = 19
    y = 4
    print("x / y =", x / y)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    ## 2. Ejemplo de Celda Markdown

    En marimo, el texto enriquecido se escribe convirtiendo la celda al modo Markdown desde el menú de la celda. Puedes usar `#` para encabezados, `*cursiva*`, `**negrita**` y signos de dólar `$$` para ecuaciones en $\LaTeX$.

    Haz doble clic en la celda de abajo o selecciona **Show code** (la opción con el ícono del ojo) en el menú de la celda de abajo para ver cómo está escrita y edítala si deseas probar:
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Este es un encabezado de ejemplo.
    **Linea adicional**

    Puedes escribir texto en *cursiva*, en **negrita** e incluso añadir ecuaciones conocidas:

    $$A = \pi r^2$$
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    ## 3. El Orden de las Celdas y la Reactividad

    En otros cuadernos (como Jupyter), el orden manual en que ejecutas las celdas importa muchísimo: ejecutar celdas en desorden o sobrescribir variables en varias celdas suele causar errores (`NameError`) o resultados inconsistentes.

    **En marimo, esto se resuelve gracias a la ejecución reactiva:**

    1. **Actualización automática (Tipo hoja de cálculo):** marimo analiza qué variables define cada celda y cuáles utiliza. Cuando ejecutas una celda donde cambia una variable, marimo actualiza automáticamente todas las demás celdas que dependen de ella.
    2. **El orden visual en la página no rompe tu código:** Puedes colocar una celda con el resultado arriba y la definición abajo; marimo sabe en qué orden lógico ejecutarlas.
    3. **Regla de oro (Variables únicas):** En marimo, **no puedes definir la misma variable global en dos celdas distintas**. Cada variable tiene una única celda de origen para garantizar que siempre sepas cuál es su valor real.

    ### Ejemplo práctico de reactividad

    Observa las dos celdas siguientes (`Celda A` y `Celda B`).<br>
    Prueba cambiar el valor de `n = 15` a `n = 8` en la **Celda A** y presiona `Ctrl` `Enter`. ¡Verás cómo la **Celda B** se actualiza sola sin que tengas que volver a ejecutarla manualmente!
    """)
    return


@app.cell
def _():
    # Celda A: Definimos la variable 'n' 
    n = 15
    return (n,)


@app.cell
def _(n):
    # Celda B: Calculamos el doble de 'n' 
    print("El doble de n es:", n * 2)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Interactividad nativa con controles visuales (`mo.ui`)

    Como marimo es reactivo, también podemos usar controles interactivos como deslizadores (*sliders*). Mueve el control deslizante de abajo y observa cómo la celda siguiente recalcula el resultado en tiempo real:
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    factor = mo.ui.slider(start=1, stop=20, value=5, label="Selecciona un número:") 
    factor
    return (factor,)


@app.cell(hide_code=True)
def _(factor, mo):
    mo.md(f"""
    El número seleccionado es **{factor.value}** y su cuadrado es **{factor.value ** 2}**.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    ## 4. Descargar, Exportar y Guardar el Cuaderno

    ### Guardar el cuaderno
    - Puedes guardar tus cambios haciendo clic en el ícono de **Guardar (disquete)** en la barra del cuaderno o usando el atajo `Ctrl` `S` (Windows/Linux) o `Cmd` `S` (Mac).
    - Si estás trabajando en un cuaderno compartido de solo lectura en la nube (como en **Molab**), puedes crear tu propia copia editable o descargarlo a tu computadora.

    ### Descargar y exportar
    Desde el menú del cuaderno (esquina superior derecha), puedes:
    1. **Descargar el código (`.py`):** Guarda el archivo original de Python en tu equipo.
    2. **Exportar como HTML o PDF:** Ideal para compartir tus resultados o entregar tareas en un formato estático de lectura.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    ## 5. Información Complementaria (Opcional)

    ### Operaciones con celdas
    Al pasar el cursor sobre una celda o hacer clic en el botón de acciones (`...`) en el borde de la celda, puedes:
    - **Agregar celdas:** Con los botones `+` arriba o abajo de la celda actual.
    - **Mover celdas:** Arrastrándolas o usando las opciones de subir/bajar celda.
    - **Dividir o combinar celdas** y
    - **Ocultar el código** (`Hide code`) para dejar solo el texto o resultado visible.
    - **Deshacer eliminación:** Si borras una celda por accidente con el ícono de papelera, puedes recuperarla desde el botón de deshacer.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### El Kernel (Motor de Python) y cómo reiniciarlo
    El **kernel** es el motor computacional (el intérprete de Python) que ejecuta el código de tu cuaderno en segundo plano.
    - A diferencia de otros entornos donde debes reiniciar el kernel constantemente porque las variables quedan "sucias" en memoria, **marimo mantiene la memoria limpia automáticamente** (si borras una celda o una variable, también se elimina de la memoria).
    - Sin embargo, si ejecutas un bucle infinito por error o deseas reiniciar toda la sesión desde cero, puedes ir al menú del cuaderno y seleccionar **Restart kernel** (Reiniciar kernel).

    ---
    ### ¡Felicitaciones por completar este tutorial sobre cuadernos marimo!
    Ya tienes todo listo para explorar, experimentar con código Python y comenzar con los módulos prácticos del curso.
    """)
    return


if __name__ == "__main__":
    app.run()
