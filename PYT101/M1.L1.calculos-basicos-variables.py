import marimo

__generated_with = "0.25.2"
app = marimo.App(
    app_title="Notebook",
    layout_file="layouts/notebook.slides.json",
    css_file="/usr/local/_marimo/custom.css",
    auto_download=["html"],
)


@app.cell(hide_code=True)
def _():
    # %% [markdown]
    # 🎨 Tema visual activado — Video Accesible
    # Esta celda inyecta el estilo de presentación del curso. Es la primera celda de cada lección.

    # %%
    import marimo as mo

    css = """
    /* ============================================================
       Tema "JupyterLab + Video Accesible" para marimo / molab
       Autor: curso Programación con Python I
       Uso:
         A) Stylus → regla para molab.marimo.io → pegar todo este archivo
         B) Celda de apertura del cuaderno (ver celda_inicio.py)
       Nota: usa SOLO la variable pública --marimo-monospace-font y
       selectores de etiqueta estándar (p, pre, h1...) para máxima
       robustez ante actualizaciones de marimo/molab.
       ============================================================ */

    @import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:ital,wght@0,400;0,600;1,400&family=Inter:wght@400;600;700&display=swap');

    :root {
      /* Familias tipográficas (variables públicas y estables de marimo) */
      --marimo-text-font: 'Inter', 'Segoe UI', system-ui, sans-serif;
      --marimo-heading-font: 'Inter', 'Segoe UI', system-ui, sans-serif;
      --marimo-monospace-font: 'JetBrains Mono', 'Cascadia Code', 'SF Mono', Consolas, monospace;

      /* Paleta alto contraste (claro / oscuro) */
      --video-fg:        light-dark(#111111, #f2f2f2);
      --video-fg-soft:   light-dark(#333333, #d9d9d9);
      --video-bg-celda:  light-dark(#f7f7f7, #1e1e24);
      --video-borde:     light-dark(#c8c8c8, #3a3a44);
      --video-acento:    light-dark(#2166ac, #6cb2f5);   /* azul JupyterLab */
      --video-exito:     light-dark(#1a7f37, #4ade80);
      --video-advert:    light-dark(#9a6700, #f0b429);
      --video-error:     light-dark(#cf222e, #ff7b72);
    }

    /* ---------- 1. TIPOGRAFÍA GRANDE Y LEGIBLE (video) ---------- */

    body, .paragraph, p, li, td, th {
      font-size: 1.2rem;
      line-height: 1.7;
      color: var(--video-fg);
    }

    strong, b { color: var(--video-fg); font-weight: 700; }

    /* Código proporcional en títulos respecto a la nueva base */
    h1 code, h2 code, h3 code, h4 code, h5 code, h6 code {
       font-size: 0.75em !important; 
       font-weight: inherit !important;
       display: inline-block !important;
    }

    h1 { font-size: 2.2rem; font-weight: 700; margin: 1.1em 0 0.6em; }
    h2 { font-size: 1.75rem; font-weight: 700; margin: 1em 0 0.5em; }
    h3 { font-size: 1.45rem; font-weight: 600; margin: 0.9em 0 0.4em; }
    h4 { font-size: 1.25rem; font-weight: 600; }

    /* Enlaces con contraste y subrayado visible */
    a {
      color: var(--video-acento);
      text-decoration: underline;
      text-underline-offset: 3px;
    }

    /* ---------- 2. CÓDIGO: look JupyterLab ---------- */

    pre, code, kbd, samp {
      font-family: var(--marimo-monospace-font);
      font-size: 0.9rem;  /* Original 1.05rem afecta el tamaño de salida y codigo */
      line-height: 1.6;
      color: var(--video-fg);
    }

    /* Bloques de código con fondo tipo JupyterLab */
    pre {
      background: var(--video-bg-celda);
      border: 1px solid var(--video-borde);
      border-left: 4px solid var(--video-acento);
      border-radius: 6px;
      padding: 0.1em 1.1em; /* original 0.9em 1.1em afecta padding de la salida resultado */
      overflow-x: auto;
    }

    /* Código en línea resaltado */
    code {
      background: var(--video-bg-celda);
      border: 1px solid var(--video-borde);
      border-radius: 4px;
      padding: 0.1em 0.35em;
    }

    pre code { background: transparent; border: none; padding: 0; }

    /* ---------- 3. CELDAS: aire de JupyterLab ---------- */

    /* Tarjeta suave alrededor del contenido de cada celda
       (best-effort: el contenedor interno puede cambiar de nombre) */
    section, article, [data-cell], .marimo-cell {
      border-radius: 3px;
    }

    /* Salidas: algo mas pequenas que el codigo (acompanan, no dominan).
       !important necesario porque los estilos internos de molab ganan
       la especificidad en el area de salida. */
    [data-cell-role='output'], .output, .marimo-output,
    .marimo-output *, [class*='output'], [class*='Output'] {
      font-size: 1.05rem !important;
      font-weight: 500 !important;
      color: var(--video-fg);
    }

    /* Excepcion: la PROSA markdown vive dentro del mismo contenedor de salida
       en marimo. Se restaura al tamaño grande de lectura para video;
       los resultados planos de codigo se quedan en 1.05rem. */
    .marimo-output p, .marimo-output li, .marimo-output .paragraph,
    .output p, .output li, .output .paragraph,
    [data-cell-role='output'] p, [data-cell-role='output'] li,
    [data-cell-role='output'] .paragraph {
      font-size: 1.2rem !important;
      line-height: 1.7 !important;
      font-weight: 400 !important;
    }
    /* Nota: SIN borde lateral en salidas. En marimo, las celdas markdown
       tambien renderizan su contenido como 'output': un borde aqui pegaria
       en todo. La distincion visual de la salida la da el tamano/peso. */
    /* Tablas y texto largo dentro de salidas: ligeramente menor */
    [data-cell-role='output'] table, .output table, .marimo-output table {
      font-size: 0.95rem !important;
    }

    /* ---------- 4. TABLAS legibles ---------- */
    /*
    table {
      border-collapse: collapse;
      font-size: 1.1rem;
      margin: 1em 0;
    }

    th, td {
      border: 1px solid var(--video-borde);
      padding: 0.5em 0.9em;
    }

    th {
      background: var(--video-bg-celda);
      font-weight: 700;
    }

    tr:nth-child(even) td {
      background: color-mix(in srgb, var(--video-bg-celda) 60%, transparent);
    }
    *()
    /* ---------- 5. ADORNOS DE ACCESIBILIDAD ---------- */

    ::selection {
      background: var(--video-acento);
      color: #ffffff;
    }

    /* Citas y avisos llamativos */
    blockquote {
      border-left: 4px solid var(--video-advert);
      background: var(--video-bg-celda);
      margin: 1em 0;
      padding: 0.6em 1em;
      font-size: 1.15rem;
    }

    /* Línea horizontal clara */
    hr {
      border: none;
      border-top: 2px solid var(--video-borde);
      margin: 1.5em 0;
    }

    /* ---------- 6. MODO CLARO "JupyterLab puro" (opcional) ----------
       Si grabas SIEMPRE en tema claro y quieres el fondo grisáceo
       característico de JupyterLab, descomenta el bloque: */

    /*
    html { background: #ececec; }
    body { background: #ffffff; }
    */

    /* ---------- 7. Resumen de cambios para producción ----------
       - Texto base 1.2rem (≈ 19px a zoom 100 %; ≈ 24 px a zoom 125 %)
       - Código 1.05rem mono espaciada con borde azul estilo Jupyter
       - Salidas a 1rem (algo menor que el codigo), peso medio, sin bordes decorativos
       - Contraste AA+: #111 sobre blanco / #f2f2f2 sobre oscuro
       ============================================================ */

    """

    # Inyecta el CSS en el cuaderno (funciona en molab y en marimo local).
    # Alternativa para la pantalla del instructor: extension Stylus con molab-jupyterlab.css
    mo.Html("<style>" + css + "</style>")
    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # L 1.1.1 — Cálculos básicos

    **Programación con Python I — Fundamentos · Módulo 1 · Unidad 1.1**

    En esta primera lección comenzaremos a trabajar con Python escribiendo expresiones y observando sus resultados.

    > **Cómo ejecutar una celda:** Haz clic dentro de la celda y presiona **Ctrl + Enter** (Windows / Linux) o **Cmd + Enter** (Mac).
    > Si la última línea de la celda es una expresión el resultado aparecerá automáticamente debajo. No necesitas nada más por ahora.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Objetivos

    Al finalizar podrás:

    - realizar operaciones matemáticas con Python;
    - utilizar `+`, `-`, `*`, `/`, `//`, `%` y `**`;
    - comprender el orden de las operaciones;
    - distinguir entre `int` y `float`;
    - consultar tipos con `type()`;
    - convertir valores con `int()` y `float()`;
    - asignar valores a variables;
    - distinguir entre utilizar una variable y reasignarla;
    - reconocer la naturaleza reactiva de marimo.

    > **Importante:** todavía no estudiaremos las reglas para elegir nombres de variables. Por eso utilizaremos nombres sencillos como `x`.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    #📖1. Operaciones Matemáticas Básicas

    Python puede realizar operaciones matemáticas básicas y otras especialmente útiles en programación.

    | Operación | Símbolo |
    |---|---|
    | Suma | `+` |
    | Resta | `-` |
    | Multiplicación | `*` |
    | División | `/` |
    | División entera | `//` |
    | Módulo o residuo | `%` |
    | Potenciación | `**` |

    `/` realiza una división normal. `//` realiza división entera y `%` devuelve el residuo. `**` calcula potencias.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ##1.1 Las Operaciones Básicas

    Predice mentalmente los resultados de:

    | `7 + 2` | `7 * 2` | `7 // 2` |
    | :-----: | :-----: | :------: |
    | `7 - 2` | `7 / 2` | `7 % 2`  |
    |         |         | `7 ** 2` |

    Después ejecuta las siguientes celdas y compara.
    """)
    return


@app.cell
def _():
    # Suma 
    7 + 2
    return


@app.cell
def _():
    # Resta
    7 - 2
    return


@app.cell
def _():
    # Multiplicación
    7 * 2
    return


@app.cell
def _():
    # División (convencional)
    7 / 2
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    >👉 El resultado de la división `7 / 2` es `3.5` , no es `3`
    En Python la división (barra simple `/`) siempre devuelve un número decimal, aunque el resultado sea exacto.
    `10 / 2` da `5.0`, no `5`.
    """)
    return


@app.cell
def _():
    # División entera
    7 // 2
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    >👉 El resultado de la división entera `7 // 2 = 3` es el entero antes del punto decimal del resultado de la división, sin redondeo.
    `7 // 2` da `3`, no `3.5`.
    Compara:
    `/` → siempre decimal: `7 / 2 = 3.5`
    `//` → siempre entero: `7 // 2 = 3`
    """)
    return


@app.cell
def _():
    # Módulo o residuo
    7 % 2
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > El símbolo `%` en Python no representa el porcentaje.
    > Se llama módulo y devuelve el residuo de una división entera.
    > **¿Cómo funciona?**
    >
    > `7 // 2 = 3` con residuo  `1`<br>  porque `7 = 3 × 2 + 1`<br>
    >
    > La división entera `//` te da el `3`.<br>
    > El módulo `%` te da el residuo: `1`.
    """)
    return


@app.cell
def _():
    return


@app.cell
def _():
    # Potenciación
    7 ** 2
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    $$7^2 = 7 * 7 = 49$$

    > 👉 El símbolo `**` no es universal para la elevación a una potencia, pero debería serlo. Por definición, la elevación a una potencia es una multiplicación repetida. Utilizar el símbolo `*` dos veces indica una multiplicación repetida.
    > Es conciso, rápido y eficiente.<br>
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 1.2 Orden de las operaciones

    Python sigue el orden general de las matemáticas:

    1. paréntesis;
    2. potencias;
    3. multiplicación y división;
    4. suma y resta.

    Cuando tengas dudas, los paréntesis ayudan a hacer explícita la intención de la expresión.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ##1.3 Ejercicio: El orden de las operaciones

    Practica las operaciones matemáticas y su orden de ejecución.

    ------

    1. Resta `5` elevado a la tercera potencia de `100` y divide el resultado entre `5`.
    """)
    return


@app.cell
def _():
    (100 - 5 ** 3) / 5
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Resultado esperado: **`-5.0`**

    ------

    2. Suma `6` al residuo de `15` dividido entre `4`.
    """)
    return


@app.cell
def _():
    6 + 15 % 4
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Resultado esperado: **`9`**

    ------

    3. Suma `2` elevado a la segunda potencia al resultado de la división entera de `24` entre `4`.
    """)
    return


@app.cell
def _():
    2 ** 2 + 24 // 4
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Resultado esperado: **`10`**

    ------

    Has utilizado Python como calculadora aplicando operaciones y orden de ejecución.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 1.4 Espaciado: código que se puede leer

    Los espacios alrededor de los operadores **no afectan el resultado**,
    pero sí afectan la legibilidad. Ejecuta estas dos celdas:
    """)
    return


@app.cell
def _():
    # Sin espacios — funciona, pero es difícil de leer
    5+2*-3
    return


@app.cell
def _():
    # Con espacios — mismo resultado, mucho más claro
    5 + 2 * -3
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Las dos expresiones dan el mismo resultado: `-1`.

    **Convención Python (PEP 8):** un espacio antes y después de cada operador.

    Adopta esta convención desde hoy. El código que escribes ahora
    lo vas a leer más adelante — querrás entenderlo rápido.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---

    # 2. Números enteros y decimales

    En Python, `6` y `6.0` representan el mismo número matemáticamente, pero son de tipos diferentes:

    - `6` es `int` (entero).
    - `6.0` es `float` (decimal).

    En Python, existen distintos tipos de datos para representar números según sus características:

    - **Enteros (`int`)**: *int* es la abreviatura de *integer*. Incluye todos los números enteros positivos, negativos y el cero (sin componentes decimales).
      - *Ejemplos:* `3`, `-2`, `47`, `10000`.
    - **Decimales (`float`)**: Se utiliza para representar números con punto decimal, incluyendo cualquier número que se puede expresar como una fracción.
      - *Ejemplos:* `3.0`, `-2.0`, `47.45`, `200.001`.

    Podemos consultar el tipo con `type()`.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    #2.1 Ejercicio: Tipos `int` y `float`

    Cómo determinar los tipos y, a continuación, modificarlos en nuestro código de Python.

    1. ¿Qué tipo tiene `6`?
    """)
    return


@app.cell
def _():
    type(6)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    El resultado es `int`.

    ------

    2. ¿Qué tipo tiene `6.0`?
    """)
    return


@app.cell
def _():
    type(6.0)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    El resultado es `float`.

    ------

    3. Suma `5` y `3.14`. Predice el resultado antes de ejecutar.
    """)
    return


@app.cell
def _():
    5 + 3.14
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    El resultado es `8.14`, un `float`.



    >Del resultado se deduce claramente que al combinar un número entero (`int`) y un decimal (`float`), el resultado obtenido es siempre un decimal (`float`). Esto tiene sentido: si Python devolviera un número entero (por ejemplo, `8`), se perdería información decimal. Siempre que es posible, Python convierte los tipos automáticamente para preservar la información.

    > Sin embargo, también es posible cambiar de tipo de forma explícita utilizando el `tipo` como palabra clave.

    ------

    4. Convierte `7.999999999` a `int`.
    """)
    return


@app.cell
def _():
    int(7.999999999)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    El resultado es `7`; la parte decimal se elimina.

    ------

    5. Convierte `6` a `float`.
    """)
    return


@app.cell
def _():
    float(6)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    El resultado es `6.0`.

    ------

    #### 📄 Nota: Los Errores en Python (¡No les temas!)

    En la programación, los errores no se deben temer. Son comunes no solo para quienes comienzan, sino para todos los desarrolladores.

    Por ahora, si obtienes un error, revisa tu código con cuidado e inténtalo de nuevo.

    Cuando estás comenzando con un nuevo lenguaje, muchos de los errores se denominan **"errores de sintaxis"** (*syntax errors*). Un error de sintaxis significa que Python no puede compilar el código que escribiste porque es gramaticalmente incorrecto. Por ejemplo, no puedes escribir el símbolo `/` después del símbolo `*` como en `3 * / 4`.

    Aprenderás habilidades muy importantes para manejar errores a lo largo de este curso.

    > **¡Tranquilidad absoluta!** Los errores de Python en los cuadernos `marimo` de `molab` **no harán que tu computadora falle** ni causarán problemas graves, más allá de la imposibilidad temporal de ejecutar código Python en ese momento.

    ------

    #📖 3. Asignación de Variables

    Una **variable** es un nombre que le pones a un valor, como una etiqueta
    que apunta a un objeto. En lugar de escribir el valor cada vez que lo
    necesitas, lo usas a través de su nombre; y si el valor cambia, solo lo
    cambias en un lugar.

    La asignación tiene esta forma: `nombre = valor`
    """)
    return


@app.cell
def _():
    edad = 21
    return (edad,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    El nombre de variable va a la izquierda del signo `=` y el valor a la derecha.
    Al ejecutar la celda, Python asigna el valor `21` a la variable `edad` pero no muestra nada.
    Sin salida — eso es correcto. La última línea de la celda no contiene una expresión.

    Al revés (`21 = edad`) Python marca un error: no se puede asignar un número a un nombre.

    Para usar la variable, escríbela en una operación:
    """)
    return


@app.cell
def _(edad):
    edad + 1
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > **Cómo funciona la salida automática de una celda:**
    > La expresión o valor de la última línea de la celda se presenta en la salida automática de la celda.

    Por ahora utilizaremos nombres sencillos como `x`. El tema de las reglas para nombrar variables se estudiará posteriormente.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # 3.1 Ejercicio: Asignando variables

    Ejemplos de asignación de algunos valores a variables.

    1. Asignar `2` a `x`, luego sumar `1` a la variable `x`.
    """)
    return


@app.cell
def _():
    x = 2
    x + 1
    return (x,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Una vez que se añade `1` al valor de `x,` el resultado es `3`. Pero ahora pregunta: ¿cambió `x`?

    > *El signo* `=` *en Python* **no** *es una igualdad matemática.*
    > *Es una instrucción:* *"asigna este valor a esta variable".*
    > `x + 1` *no es una instrucción de asignación — solo calcula.*

    2. Comprueba el valor de `x` introduciendo `x` en una celda y ejecutando el código:
    """)
    return


@app.cell
def _(x):
    x
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    El valor de **`x` sigue siendo `2`.**

    3. Cambiar la variable `y` al valor `3.0`, hacer `y` igual a `y+1` y comprobar el valor de `y`:
    """)
    return


@app.cell
def _(x):
    # x mantiene el valor 2
    y = x
    y = 3.0
    y = y + 1
    y
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    El resultado final es **`4.0`**.



    En este paso cambiamos el valor de `y` asignándole `y + 1`. Esto es válido en Python gracias al **orden de lectura de derecha a izquierda** en la asignación:

    ```python
    y = y + 1
    ```

    1. Primero se calcula el lado derecho: `y + 1` → `3.0 + 1` → `4.0`
    2. Luego ese resultado se guarda en la variable del lado izquierdo: `y`

    Como el cálculo ocurre *antes* de la asignación, no hay problema en que `y` aparezca en ambos lados: en el lado derecho se usa su valor **anterior**; en el izquierdo recibe el valor **nuevo**.

    ##### Ideas clave

    - **Una variable puede reasignarse en términos de su valor anterior.** Es una herramienta muy poderosa que los programadores usan constantemente (contadores, acumuladores, actualización de estados).
    - **El tipo de la variable puede cambiar.** `y` comenzó siendo `int` (entero) y terminó siendo `float` (decimal). Python lo permite porque es de **tipado dinámico**: el tipo lo tiene el *valor*, no la variable; el nombre simplemente se religa al nuevo objeto.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > #####👉 Nota pythonica
    >
    > Incrementar una variable en `1` es tan frecuente en programación que existe la forma abreviada.<br>
    > En lugar de escribir `x = x + 1`, en Python puedes esribir `x += 1`
    >


    ```python
     x += 1       # equivale exactamente a: x = x + 1
    ```
    """)
    return


@app.cell
def _():
    z = 15
    z = z - 15.0
    z
    return (z,)


@app.cell
def _(z):
    type(z)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Marimo en acción — modifica `x`

    Busca la celda que contiene:

    ```python
    x = 2
    ```

    Cambia `2` por `10` y ejecuta esa celda.

    Observa cómo cambia el resultado de la celda que utiliza `x`.

    Esta es una característica fundamental de un cuaderno reactivo: cuando cambia una variable, se actualizan las celdas que dependen de ella.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Reflexión final

    1. ¿Qué símbolo utilizamos para calcular una potencia?
    2. ¿Qué diferencia hay entre `/` y `//`?
    3. ¿Qué devuelve `%`?
    4. ¿Qué diferencia existe entre `6` y `6.0`?
    5. ¿Para qué sirve `type()`?
    6. ¿Qué significa `x = 2`?
    7. ¿Qué diferencia hay entre `x + 1` y `x = x + 1`?
    8. ¿Qué ocurre en marimo cuando cambia una variable de la que depende otra celda?
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Resumen

    En esta lección utilizaste Python como calculadora, practicaste operaciones y orden de operaciones, trabajaste con `int` y `float`, consultaste tipos con `type()`, realizaste conversiones y comenzaste a trabajar con variables.

    También aprendiste una diferencia fundamental entre **usar** una variable y **reasignarla**, y comenzaste a experimentar con la naturaleza reactiva de marimo.

    **Importante:** `print()` todavía no forma parte de esta lección. Se introducirá posteriormente, cuando corresponda al material del curso.
    """)
    return


if __name__ == "__main__":
    app.run()
