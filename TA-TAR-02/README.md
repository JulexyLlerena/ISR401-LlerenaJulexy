# TA-TAR-02: priorización de requisitos con MoSCoW, Kano y votación ponderada

Ingeniería de Requerimientos (ISR-401), UTEQ, Carrera de Software, cuarto nivel, paralelo A.

- **Estudiante:** Llerena Abril Angelina Julexy
- **Dominio asignado (sorteo, dominio 12):** Restaurante con entrega a domicilio
- **Modalidad:** individual
- **Fecha límite de los commits:** miércoles 16 de diciembre de 2026, 23:59

## Informe entregado

| Actividad | Tema | PDF | LaTeX |
|---|---|---|---|
| TA-TAR-02 | Priorización de requisitos con MoSCoW, Kano y votación ponderada | [main.pdf](https://github.com/JulexyLlerena/ISR401-LlerenaJulexy/blob/main/TA-TAR-02/main.pdf) | [main.tex](https://github.com/JulexyLlerena/ISR401-LlerenaJulexy/blob/main/TA-TAR-02/main.tex) |

## Resumen de lo realizado

- 20 requisitos según ISO/IEC/IEEE 29148: 12 funcionales (RF-01 a RF-12) y 8 de calidad cuantificados (RC-01 a RC-08).
- MoSCoW con justificación de una línea y esfuerzo estimado. El grupo *Must* suma 52 de 92 puntos (56,5 %), por debajo del límite de 60 %.
- Kano: 8 características evaluadas por 6 personas reales (participantes P01 a P06).
- Votación ponderada: 3 personas reales repartieron 100 puntos entre los 20 requisitos.
- Comparación de los tres órdenes y correlación de Spearman entre MoSCoW y la votación (ρ = 0,76).
- Lista priorizada final de la primera versión (16 requisitos) y justificación de los 4 que quedan fuera.
- Declaración de uso de inteligencia artificial y referencias en estilo IEEE.

## Organización de la carpeta

```
TA-TAR-02/
├── main.tex                              archivo principal del informe
├── main.pdf                              PDF compilado
├── referencias.bib                       referencias (BibTeX, estilo IEEEtran)
├── README.md
├── datos/
│   ├── respuestas_Kano.csv               respuestas originales del cuestionario Kano
│   ├── respuestas_Votacion_Ponderada.csv respuestas originales de la votación
│   ├── resultados_moscow.csv             categorías, esfuerzos y justificaciones
│   ├── resultados_kano.csv               clasificación y conteo por característica
│   ├── resultados_votacion.csv           puntos individuales, totales y rangos
│   ├── correlacion_spearman.csv          rangos, diferencias y resultado de Spearman
│   └── calculos.py                       reproduce los cálculos desde los CSV
└── evidencias/
    ├── encuesta_Kano.pdf                 preguntas del formulario Kano
    ├── encuesta_Votacion_Ponderada.pdf   preguntas del formulario de votación
    └── MANIFIESTO.md                     registro de participantes sin datos personales
```

## Cálculos (reproducibles desde los CSV)

Requiere Python 3.8 o superior, sin bibliotecas externas. Desde la carpeta `TA-TAR-02`:

```
python datos/calculos.py
```

El script lee los CSV de `datos/` y muestra la clasificación Kano, los totales y el orden de la votación y la correlación de Spearman.

## Compilar el informe

- **Archivo principal:** `main.tex`
- **Compilador:** pdfLaTeX, con BibTeX para las referencias (estilo `IEEEtran`)
- **Resultado:** `main.pdf`

### Dependencias

- TeX Live completo (recomendado: en Ubuntu o Debian, `sudo apt install texlive-full`) o MiKTeX, que descarga los paquetes que faltan.
- Si se usa una instalación parcial de TeX Live, se necesitan como mínimo estos paquetes de Ubuntu o Debian: `texlive-latex-recommended`, `texlive-latex-extra`, `texlive-fonts-recommended`, `texlive-science`, `texlive-publishers` (estilo `IEEEtran.bst`) y `texlive-lang-spanish` (babel en español).
- Los paquetes de LaTeX que usa `main.tex` son los declarados en su preámbulo (entre ellos `xltabular`, `booktabs`, `siunitx`, `csvsimple`, `makecell` y `hyperref`).
- El informe no usa imágenes: para compilar bastan `main.tex` y `referencias.bib`.
- Para los cálculos: Python 3.8 o superior, sin bibliotecas externas.

### Compilar en una computadora

Con el repositorio clonado, desde la carpeta `TA-TAR-02` y en este orden:

```
pdflatex main
bibtex main
pdflatex main
pdflatex main
```

### Compilar en Overleaf (alternativa)

Configuración que debe tener el proyecto:

| Opción de Overleaf (Menú) | Valor |
|---|---|
| Compiler | pdfLaTeX |
| Main document | main.tex |
| TeX Live version | 2024 o la más reciente |

Overleaf ya incluye los paquetes, babel en español y `IEEEtran.bst`, por lo que no hay que instalar nada.

1. En el repositorio de GitHub, pulsar **Code → Download ZIP** y descomprimir el archivo.
2. Comprimir `main.tex` y `referencias.bib` de la carpeta `TA-TAR-02` en un nuevo `.zip`.
3. En Overleaf: **New Project → Upload Project** y subir ese `.zip`.
4. Abrir **Menú** y comprobar que **Compiler** sea `pdfLaTeX` y **Main document** sea `main.tex`.
5. Pulsar **Recompilar**. Overleaf ejecuta pdfLaTeX y BibTeX automáticamente.

### Si algo falla

- **Las referencias salen como [?]:** ejecutar de nuevo la secuencia completa (`pdflatex`, `bibtex`, `pdflatex`, `pdflatex`) o, en Overleaf, elegir **Recompile from scratch**.
- **`IEEEtran.bst` no se encuentra:** instalar `texlive-publishers` (o el paquete equivalente de MiKTeX).
- **Error de idioma en babel:** instalar `texlive-lang-spanish`.
- **Falta un paquete de LaTeX (por ejemplo `siunitx` o `xltabular`):** instalar `texlive-science` y `texlive-latex-extra`, o usar TeX Live completo.
- **Error con XeLaTeX o LuaLaTeX:** cambiar el compilador a `pdfLaTeX`.
- **Tildes o ñ con caracteres raros:** comprobar que los archivos estén en UTF-8.
