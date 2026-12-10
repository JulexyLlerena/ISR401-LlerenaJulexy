# EV-PRAC-02: Transcripción fiel (caso «El Progreso»)

Estudiante: Llerena Abril Angelina Julexy · ISR-401 · Paralelo A

## Descripción

EV-PRAC-02 — SUM es la evaluación parcial de las unidades I y II de Ingeniería de Requerimientos (ISR-401, UTEQ), individual y presencial. Este trabajo corresponde a la Parte P, la prueba práctica escrita a mano en clase el 9 de diciembre de 2026 (1 hora 45 minutos, con documentos cerrados, sin teléfono ni computadora), sobre el caso de recolección de leche de la Asociación de Ganaderos «El Progreso» (Quevedo).

`main.tex` es el enunciado de la Parte P con la transcripción fiel de lo escrito a mano, debajo de cada tarea respondida y sin agregar, completar ni corregir nada, como pide la guía-rúbrica. Al final incluye la declaración de uso de inteligencia artificial, que no es parte de las hojas.

## Tareas transcritas

| Tarea | Qué se pide | Hojas |
|---|---|---|
| T1. Clasificación | Clasificar los 13 enunciados (R01 a R13) como funcional, no funcional (característica de ISO/IEC 25010:2023), restricción, requisito de dominio, de proceso o no requisito, con una justificación | 1 |
| T2. MoSCoW | Priorizar con MoSCoW los requisitos del producto, con justificación por requisito y sin pasar el 60 % en Must | 2 |
| T3. Votación ponderada | Calcular P = 0,4 G + 0,3 R + 0,2 Q + 0,1 S con la operación completa, ordenar y explicar diferencias con MoSCoW | 3 |
| T4. Conflictos y negociación | Identificar conflictos entre requisitos o interesados, con su tipo y una resolución argumentada, e indicar cómo cambia la tabla MoSCoW | 3 a 5 |

## Contenido

| Archivo o carpeta | Descripción |
|---|---|
| `main.tex` | Archivo principal |
| `main.pdf` | PDF compilado |
| `figuras/` | `logo-uteq.png` (logo del encabezado) |
| `evidencias/` | `hoja-01.jpg` a `hoja-05.jpg`, fotografías de las hojas escritas a mano |

Las fotografías de `evidencias/` son la evidencia de autoría y no se usan al compilar.

## Cómo compilar en Overleaf

Configuración que debe tener el proyecto:

| Opción de Overleaf (Menú) | Valor |
|---|---|
| Compiler | pdfLaTeX |
| Main document | main.tex |
| TeX Live version | 2024 o la más reciente |

No se necesita instalar nada: todos los paquetes (inputenc, fontenc, babel con spanish, helvet, geometry, graphicx, array, longtable, booktabs, colortbl, xcolor, fancyhdr, lastpage, tcolorbox) vienen incluidos en Overleaf. No usa bibliografía, así que no hace falta BibTeX.

### Pasos

1. En este repositorio de GitHub, pulsar el botón verde **Code → Download ZIP** y descomprimir el archivo.
2. Entrar a la carpeta `EV-PRAC-02` y comprimir su contenido (`main.tex` y las carpetas `figuras` y `evidencias`) en un nuevo archivo `.zip`.
3. En Overleaf: **New Project → Upload Project** y subir ese `.zip`.
4. Abrir **Menú** (arriba a la izquierda) y comprobar que **Compiler** sea `pdfLaTeX` y **Main document** sea `main.tex`.
5. Pulsar **Recompilar**. Para que el encabezado y el pie muestren bien «Página x de n», Overleaf ejecuta pdfLaTeX las veces necesarias.

### Si algo falla

- **`File 'figuras/logo-uteq.png' not found`:** la carpeta `figuras` debe quedar al mismo nivel que `main.tex`, con los nombres en minúsculas.
- **«Página x de ?» en el pie:** pulsar Recompilar otra vez, o en la flecha junto a Recompilar elegir **Recompile from scratch**.
- **Error con XeLaTeX o LuaLaTeX:** cambiar Compiler a `pdfLaTeX` en el Menú.

## Compilar en una computadora (alternativa)

Con TeX Live 2022 o posterior (o MiKTeX), con el paquete de español de babel instalado, desde la carpeta del repositorio clonado:

```
cd EV-PRAC-02
pdflatex main
pdflatex main
```

También sirve `latexmk -pdf main.tex`. Se ejecuta dos veces para resolver el número total de páginas del pie.
