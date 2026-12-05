# Reporte — split_copiar_formatos.mp4

## Archivos y rol
- ABAJO (Guille): `IMG_0828.MOV`
- ARRIBA: `A06.mp4` (ver nombres originales en split/README.md)

## Tiempos
- Recorte de abajo desde 0.87 s (primera palabra en 0.00–0.05 s).
- T_FIN_FRASE (acústico, RMS 50 ms < −40 dBFS): 3.00 s.
- T_DESCONGELA = T_FIN_FRASE + 1.27 → frame 128 = 4.267 s.
- Tramo de arriba: 0.00 → 44.00 s («…analizar patrones») + 0.11 s; total 1451 frames (48.37 s).

## Frase del cuadro
«Su primer MILLÓN fue / copiando FORMATOS» — Montserrat ExtraBold 80 px, líneas de base [774, 868], anchos [935, 904] px.

## Recortes
- Abajo: escala 1.0 (1080x1920), recorte 1080x998 en x=0, y=624; cara ≈ 299 px de ancho.
- Arriba: escala 1.5 (1080x1920), recorte 1080x922 en x=0, y=254 (cara mediana del tramo).

## Criterios medidos (trabajo/verificar.py)
- ✅ **1_formato**: 1080x1920 30/1 h264 yuv420p aac 48000Hz 2ch
- ✅ **1_duracion**: 1451 frames = 48.367s (esperado 48.377s)
- ✅ **2_sin_barras_negras**: luma máxima a lo largo del video de cada borde (arr: sup/inf/izq/der, abj: sup/inf/izq/der) = [98, 182, 117, 128, 83, 163, 144, 79]; mínimo en frames clave 32.4 (bajo 8 solo si el propio clip es oscuro en ese momento)
- ✅ **2_sin_separador**: desv. estándar fila 921 = 70.2 (no es una línea uniforme)
- ✅ **3_congelado**: máx diff frames 0..127 = 0.023; diff media en los 10 frames desde 128 = 6.837 (mín 0.115, máx 14.898; con fuentes de 25 fps 1 de cada 5 frames se repite)
- ✅ **4_T_DESCONGELA**: descongela en frame 128 = 4.267s; fin acústico 3.00s + 1.27 = 4.270s; voz empieza en 0.00s
- ✅ **5_cuadro_posicion**: caja x 27–1047, y 682–905
- ✅ **5_cuadro_presente_ausente**: frame 127: 75% blanco, dif. vs cuadro 0.2; frame 128: 53% blanco, dif. vs cuadro 107.6
- ✅ **5_texto**: 2 líneas, centro x 535 (536), línea más ancha 931px
- ✅ **5_ocr**: OCR «Su primer MILLÓN fue copiando FORMATOS» vs «Su primer MILLÓN fue copiando FORMATOS»: similitud sin acentos 1.000 (Tesseract confunde acentos en mayúsculas; la exactitud letra por letra la da la comparación de píxeles)
- ✅ **5_pixeles_vs_frase_aprobada**: diferencia media vs PNG de la frase aprobada (con acentos) = 0.24/255
- ✅ **6_loudness**: integrado -14.0 LUFS (ffmpeg) / -14.0 (pyloudnorm); true peak -1.5 dBTP
- ✅ **6_tramos**: Guille -14.1 LUFS, arriba -14.0 LUFS, diferencia 0.05 LU
- ✅ **6_transcripcion_tramos**: antes: «Miren nada más lo que me acabo de encontrar.» | después: «Yo toda la vida he cobeado formatos. Mi primer millón en infoproducto fue 2018 y  ¿qué hic… durante casi 10 años. Entonces analizar»
- ✅ **7_cara_guille**: centro x 49.8%, y 30.1% (300px), ancho 291px (n=91)
- ✅ **8_sin_extras**: sin música/SFX/zoom/transiciones/textos extra: el filtro solo hace trim, escala fija, recorte fijo, tpad, vstack y overlay del cuadro

## Notas
- La carpeta `spec/` de la referencia no venía en Drive: las capturas de `comparacion/` muestran solo el resultado (1 s, T_DESCONGELA−1, T_DESCONGELA, mitad, último frame).
- Clip de arriba vertical (no 16:9): se escala a 1080 de ancho y se recorta 922 de alto centrado en la cara; los subtítulos quemados del clip pueden quedar fuera o bajo el cuadro.
- Audio: pico real previo a limitar -0.6 dBTP; si pasaba de −1.2 se aplicó limitador de picos suave (5 ms).
- Cara de Guille de 299 px (objetivo 215 ±20 %): la toma original no permite achicarla sin barras, o se amplió para centrarla en x≈47 %.
