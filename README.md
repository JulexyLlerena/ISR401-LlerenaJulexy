# ISR-401: Repositorio personal

Repositorio personal de Llerena Abril Angelina Julexy.

## Contenido

| Carpeta | Actividad | Descripción |
|---|---|---|
| [`GA-EXP-02`](GA-EXP-02) | GA-SUM-02 (EXP-1): Evaluación de pares de exposición | Informes de evaluación de los equipos BCCH, CES y FNR |
| [`EV-PRAC-01`](EV-PRAC-01) | EV-PRAC-01: Transcripción fiel (caso FRÍOVAC) | Guía-rúbrica con la transcripción fiel de la prueba escrita a mano |
| [`FORM-TL-01`](FORM-TL-01) | FORM-TL-01 | Taller de identificación y clasificación de tipos de requisitos |
| [`TA-IND-01`](TA-IND-01) | TA-IND-01 | Actividad individual sobre tipos de requisitos |
| [`EV-PRAC-02`](EV-PRAC-02) | EV-PRAC-02: Transcripción fiel (caso «El Progreso») | Enunciado de la Parte P con la transcripción fiel de la prueba escrita a mano |
| [`TA-TAR-02`](TA-TAR-02) | TA-TAR-02: Priorización de requisitos con MoSCoW, Kano y votación ponderada | Informe de priorización con cálculos en Python y evidencias de los formularios |

## TA-TAR-02: Priorización de requisitos con MoSCoW, Kano y votación ponderada

`TA-TAR-02/main.tex` es el informe de la actividad, con la priorización de requisitos mediante MoSCoW, Kano y votación ponderada. Los datos, los resultados en CSV y el script `calculos.py` están en `TA-TAR-02/datos/`, y las preguntas de los formularios con el `MANIFIESTO.md` están en `TA-TAR-02/evidencias/`. El PDF compilado es `TA-TAR-02/main.pdf`. El detalle y la compilación están en [`TA-TAR-02/README.md`](TA-TAR-02/README.md).

## EV-PRAC-02: Transcripción fiel (caso «El Progreso»)

`EV-PRAC-02/main.tex` es la transcripción de EV-PRAC-02 — SUM (evaluación parcial de las unidades I y II) la prueba escrita a mano el 9 de diciembre de 2026, debajo de cada tarea respondida: T1 clasificación, T2 MoSCoW, T3 votación ponderada y T4 conflictos y negociación. Las fotografías de las hojas están en `EV-PRAC-02/evidencias/` (`hoja-01.jpg` a `hoja-05.jpg`) y el PDF compilado es `EV-PRAC-02/main.pdf`. El detalle y la compilación están en [`EV-PRAC-02/README.md`](EV-PRAC-02/README.md).

## GA-EXP-02: Evaluación de pares de exposición

Informes individuales de evaluación de las exposiciones de GA-SUM-02 (EXP-1): un informe por cada equipo observado (BCCH, CES y FNR). El detalle, las notas y la compilación están en [`GA-EXP-02/README.md`](GA-EXP-02/README.md).

## EV-PRAC-01: Transcripción fiel (caso FRÍOVAC)

`EV-PRAC-01/main.tex` es la guía-rúbrica del docente con la transcripción fiel de la prueba escrita a mano el 18 de noviembre de 2026, debajo de cada tarea respondida (T1 y T2). Las fotografías de las hojas están en `EV-PRAC-01/evidencias/` (`hoja-01.jpg` a `hoja-04.jpg`) y se incluyen en el anexo del PDF. El documento se elaboró y compiló en Overleaf.

## Estructura

```
ISR401-LlerenaJulexy/
├── README.md
├── TA-TAR-02/            informe de priorización de requisitos (ver TA-TAR-02/README.md)
├── EV-PRAC-02/           transcripción fiel de la prueba escrita a mano (ver EV-PRAC-02/README.md)
├── GA-EXP-02/            informes de evaluación de pares (BCCH, CES, FNR)
├── EV-PRAC-01/
│   ├── main.tex          archivo principal
│   ├── referencias.bib   referencias de la guía (natbib, estilo unsrtnat)
│   ├── main.pdf          PDF compilado
│   ├── figuras/          logoband.png (logo de la portada)
│   └── evidencias/       hoja-01.jpg, hoja-02.jpg, hoja-03.jpg, hoja-04.jpg
├── FORM-TL-01/
└── TA-IND-01/
```

## Cómo compilar en Overleaf

Configuración que debe tener el proyecto:

| Opción de Overleaf (Menú) | Valor |
|---|---|
| Compiler | pdfLaTeX |
| Main document | main.tex |
| TeX Live version | 2024 o la más reciente |

No se necesita instalar nada: todos los paquetes (inputenc, fontenc, helvet, geometry, graphicx, array, tabularx, longtable, pdflscape, colortbl, xcolor, enumitem, fancyhdr, lastpage, tcolorbox, amsmath, natbib, url, needspace, caption, hyperref) vienen incluidos en Overleaf.

### Pasos

1. En este repositorio de GitHub, pulsar el botón verde **Code → Download ZIP** y descomprimir el archivo.
2. Entrar a la carpeta `EV-PRAC-01` y comprimir su contenido (`main.tex`, `referencias.bib` y las carpetas `figuras` y `evidencias`) en un nuevo archivo `.zip`.
3. En Overleaf: **New Project → Upload Project** y subir ese `.zip`.
4. Abrir **Menú** (arriba a la izquierda) y comprobar que **Compiler** sea `pdfLaTeX` y **Main document** sea `main.tex`.
5. Pulsar **Recompilar**. Overleaf genera el PDF con la bibliografía: ejecuta pdfLaTeX y BibTeX automáticamente (estilo `unsrtnat`, definido en `main.tex`).

### Si algo falla

- **`File 'figuras/logoband.png' not found`:** la carpeta `figuras` debe quedar al mismo nivel que `main.tex`, con los nombres en minúsculas.
- **No se encuentran las imágenes del anexo:** la carpeta `evidencias` debe quedar al mismo nivel que `main.tex` y contener `hoja-01.jpg` a `hoja-04.jpg`.
- **Las referencias salen como [?]:** pulsar Recompilar otra vez, o en la flecha junto a Recompilar elegir **Recompile from scratch**.
- **Error con XeLaTeX o LuaLaTeX:** cambiar Compiler a `pdfLaTeX` en el Menú.

## Compilar en una computadora (alternativa)

Con TeX Live 2024 o posterior (o MiKTeX), desde la carpeta del repositorio clonado:

```
cd EV-PRAC-01
pdflatex main
bibtex main
pdflatex main
pdflatex main
```
