# GA-EXP-02: Informes de evaluación de pares

Informes individuales de evaluación de las exposiciones de **GA-SUM-02 (EXP-1)**, asignatura **ISR-401**.

- **Evaluadora:** Llerena Abril Angelina Julexy
- **Equipo de la evaluadora:** AALM (no evaluado)
- **Fecha:** 1 de diciembre de 2026

## Informes entregados

Un informe por cada equipo observado, con su nota sugerida según la fórmula de la guía.

| Equipo | Tema exposición | Nota | PDF | LaTeX |
|---|---|---|---|---|
| BCCH | IA generativa como apoyo a la elicitación: capacidades, límites y riesgos | 7,38 | [main.pdf](https://github.com/JulexyLlerena/ISR401-LlerenaJulexy/blob/main/GA-EXP-02/BCCH/main.pdf) | [main.tex](https://github.com/JulexyLlerena/ISR401-LlerenaJulexy/blob/main/GA-EXP-02/BCCH/main.tex) |
| CES | Gestión de requisitos con ReqView: Sistema de Tutorías y Seguimiento Académico | 8,75 | [main.pdf](https://github.com/JulexyLlerena/ISR401-LlerenaJulexy/blob/main/GA-EXP-02/CES/main.pdf) | [main.tex](https://github.com/JulexyLlerena/ISR401-LlerenaJulexy/blob/main/GA-EXP-02/CES/main.tex) |
| FNR | Técnicas de elicitación y herramientas automatizadas de apoyo a la IR: demostración con StrictDoc sobre el PFC Pauly Creative's Craft | 8,63 | [main.pdf](https://github.com/JulexyLlerena/ISR401-LlerenaJulexy/blob/main/GA-EXP-02/FNR/main.pdf) | [main.tex](https://github.com/JulexyLlerena/ISR401-LlerenaJulexy/blob/main/GA-EXP-02/FNR/main.tex) |

## Organización de la carpeta

```text
GA-EXP-02/
├── BCCH/   (main.tex, main.pdf)
├── CES/    (main.tex, main.pdf)
├── FNR/    (main.tex, main.pdf)
└── README.md
```

## Qué trae cada informe

1. **S1. Identificación:** evaluadora, equipos, tema, actividad y fecha.
2. **S2. Registro de indicadores:** nivel de 0 a 4 y evidencia observable para D1 a D6.
3. **S3. Nota sugerida:** cálculo con los pesos de la guía.
4. **S4. Retroalimentación:** un punto fuerte y un aspecto a mejorar.

## Cálculo de la nota

Pesos: D1 = 10, D2 = 20, D3 = 15, D4 = 20, D5 = 25, D6 = 10.

```text
Nota = (10·n1 + 20·n2 + 15·n3 + 20·n4 + 25·n5 + 10·n6) / 4 × 10/100
```

Niveles: 4 excelente, 3 bueno, 2 aceptable, 1 insuficiente, 0 ausente o no observable.

## Compilar los informes

Los informes usan pdfLaTeX. Cada uno es un archivo `main.tex` independiente que no necesita imágenes ni bibliografía, por lo que basta con compilar ese archivo. Los PDF ya compilados están en el repositorio.

### Compilar en Overleaf

Configuración que debe tener el proyecto:

| Opción de Overleaf (Menú) | Valor |
|---|---|
| Compiler | pdfLaTeX |
| Main document | main.tex |
| TeX Live version | 2024 o la más reciente |

No se necesita instalar nada: los paquetes que usan los informes (inputenc, fontenc, babel, mathptmx, geometry, array, tabularx, amsmath y titlesec) vienen incluidos en Overleaf.

#### Pasos

Repetir para cada equipo (BCCH, CES y FNR):

1. En Overleaf: **New Project → Blank Project**.
2. Abrir el `main.tex` del proyecto y reemplazar su contenido por el `main.tex` de la carpeta del equipo (por ejemplo, `GA-EXP-02/BCCH/main.tex`). También se puede usar **Upload** y subir ese archivo.
3. Abrir **Menú** (arriba a la izquierda) y comprobar que **Compiler** sea `pdfLaTeX` y **Main document** sea `main.tex`.
4. Pulsar **Recompilar**.
5. Descargar el PDF con **Download PDF** y guardarlo como `main.pdf` en la carpeta del equipo.

#### Si algo falla

- **Error con XeLaTeX o LuaLaTeX:** cambiar Compiler a `pdfLaTeX` en el Menú.
- **Tildes o ñ con caracteres raros:** comprobar que el archivo esté en UTF-8 (Overleaf lo usa por defecto).
- **El informe pasa de 2 páginas:** la guía pide de 1 a 2 páginas; revisar que el `.tex` sea la versión final.

### Compilar en una computadora (alternativa)

Con TeX Live o MiKTeX instalado:

```bash
git clone https://github.com/JulexyLlerena/ISR401-LlerenaJulexy.git
cd ISR401-LlerenaJulexy/GA-EXP-02/BCCH   # o CES, o FNR
pdflatex main.tex
```
