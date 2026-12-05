# Reporte — split_yokoi_limpieza.mp4

## Archivos y rol
- ABAJO (Guille): `IMG_0783.MOV`
- ARRIBA: `A01.mp4` (ver nombres originales en split/README.md)

## Tiempos
- Recorte de abajo desde 0.95 s (primera palabra en 0.00–0.05 s).
- T_FIN_FRASE (acústico, RMS 50 ms < −40 dBFS): 3.30 s.
- T_DESCONGELA = T_FIN_FRASE + 1.27 → frame 137 = 4.567 s.
- Tramo de arriba: 0.00 → 22.16 s («…no evadirlo») + 0.11 s; total 805 frames (26.83 s).

## Frase del cuadro
«Por qué LIMPIAR te / hace más PRÓSPERO?» — Montserrat ExtraBold 80 px, líneas de base [774, 868], anchos [824, 951] px.

## Recortes
- Abajo: {'sw': 1080, 'sh': 1920, 'x': 0, 'y': 752}
- Arriba: {'sw': 1080, 'sh': 1920, 'x': 0, 'y': 116}

## Criterios medidos (trabajo/verificar.py)
- ✅ **1_formato**: 1080x1920 30/1 h264 yuv420p aac 48000Hz 2ch
- ✅ **1_duracion**: 805 frames = 26.833s (esperado 26.837s)
- ✅ **2_sin_barras_negras**: luma máxima a lo largo del video de cada borde (arr: sup/inf/izq/der, abj: sup/inf/izq/der) = [165, 146, 177, 177, 218, 151, 158, 174]; mínimo en frames clave 13.2 (bajo 8 solo si el propio clip es oscuro en ese momento)
- ✅ **2_sin_separador**: desv. estándar fila 921 = 52.1 (no es una línea uniforme)
- ✅ **3_congelado**: máx diff frames 0..136 = 0.026; diff media en los 10 frames desde 137 = 9.924 (mín 8.187, máx 11.947; con fuentes de 25 fps 1 de cada 5 frames se repite)
- ✅ **4_T_DESCONGELA**: descongela en frame 137 = 4.567s; fin acústico 3.30s + 1.27 = 4.570s; voz empieza en 0.05s
- ✅ **5_cuadro_posicion**: caja x 25–1047, y 682–905
- ✅ **5_cuadro_presente_ausente**: frame 136: 76% blanco, dif. vs cuadro 0.3; frame 137: 0% blanco, dif. vs cuadro 147.4
- ✅ **5_texto**: 2 líneas, centro x 536 (536), línea más ancha 942px
- ✅ **5_ocr**: OCR «Por qué LIMPIAR te hace más PROSPERO?» vs «Por qué LIMPIAR te hace más PRÓSPERO?»: similitud sin acentos 1.000 (Tesseract confunde acentos en mayúsculas; la exactitud letra por letra la da la comparación de píxeles)
- ✅ **5_pixeles_vs_frase_aprobada**: diferencia media vs PNG de la frase aprobada (con acentos) = 0.27/255
- ✅ **6_loudness**: integrado -14.0 LUFS (ffmpeg) / -14.1 (pyloudnorm); true peak -1.5 dBTP
- ✅ **6_tramos**: Guille -14.3 LUFS, arriba -14.0 LUFS, diferencia 0.27 LU
- ✅ **6_transcripcion_tramos**: antes: «¿Ya vieron este video?  Está buenísimo» | después: «te voy a decir por qué hay una conexión entre la prosperidad y la limpieza  una persona qu…yo lo hice, voy a limpiarlo, no evadirlo»
- ✅ **7_cara_guille**: centro x 46.1%, y 30.2% (302px), ancho 256px (n=54)
- ✅ **8_sin_extras**: sin música/SFX/zoom/transiciones/textos extra: el filtro solo hace trim, escala fija, recorte fijo, tpad, vstack y overlay del cuadro

## Notas
- La carpeta `spec/` de la referencia no venía en Drive: las capturas de `comparacion/` muestran solo el resultado (1 s, T_DESCONGELA−1, T_DESCONGELA, mitad, último frame).
- Clip de arriba vertical (no 16:9): se escala a 1080 de ancho y se recorta 922 de alto centrado en la cara; los subtítulos quemados del clip pueden quedar fuera o bajo el cuadro.
- Audio: pico real previo a limitar 1.0 dBTP; si pasaba de −1.2 se aplicó limitador de picos suave (5 ms).
