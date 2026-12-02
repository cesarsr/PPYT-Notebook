import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", auto_download=["html"])


@app.cell(hide_code=True)
def _():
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
    # Introducción a los Cuadernos de Python con marimo

    **marimo** es un entorno de computación interactiva de código abierto y reactivo para Python que te permite escribir y ejecutar código, crear visualizaciones e incluir texto enriquecido, ecuaciones y elementos interactivos en un solo lugar.
    """)
    return

@app.cell
def _():
    # Asignamos valores y mostramos el resultado con Ctrl Enter
    x = 10
    y = 5
    print("x + y =", x + y)
    return

@app.cell
def _():
    # Celda A: Definimos la variable 'n'
    n = 5
    return (n,)

@app.cell
def _(n):
    # Celda B: Calculamos el doble de 'n'
    print("El doble de n es:", n * 2)
    return

if __name__ == "__main__":
    app.run()
