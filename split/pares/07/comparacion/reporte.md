# Reporte — split_indicador_exito.mp4

## Archivos y rol
- ABAJO (Guille): `IMG_0822.MOV`
- ARRIBA: `A07.mp4` (ver nombres originales en split/README.md)

## Tiempos
- Recorte de abajo desde 1.00 s (primera palabra en 0.00–0.05 s).
- T_FIN_FRASE (acústico, RMS 50 ms < −40 dBFS): 3.25 s.
- T_DESCONGELA = T_FIN_FRASE + 1.27 → frame 136 = 4.533 s.
- Tramo de arriba: 0.00 → 38.08 s («…no es un no») + 0.11 s; total 1282 frames (42.73 s).

## Frase del cuadro
«La señal de que vas / a tener ÉXITO» — Montserrat ExtraBold 80 px, líneas de base [774, 868], anchos [830, 581] px.

## Recortes
- Abajo: escala 1.0 (1080x1920), recorte 1080x998 en x=0, y=653; cara ≈ 285 px de ancho.
- Arriba: escala 1.5 (1080x1920), recorte 1080x922 en x=0, y=31 (cara mediana del tramo).

## Criterios medidos (trabajo/verificar.py)
- ✅ **1_formato**: 1080x1920 30/1 h264 yuv420p aac 48000Hz 2ch
- ✅ **1_duracion**: 1282 frames = 42.733s (esperado 42.723s)
- ✅ **2_sin_barras_negras**: luma máxima a lo largo del video de cada borde (arr: sup/inf/izq/der, abj: sup/inf/izq/der) = [191, 150, 199, 165, 198, 131, 164, 144]; mínimo en frames clave 107.7 (bajo 8 solo si el propio clip es oscuro en ese momento)
- ✅ **2_sin_separador**: desv. estándar fila 921 = 44.6 (no es una línea uniforme)
- ✅ **3_congelado**: máx diff frames 0..135 = 0.015; diff media en los 10 frames desde 136 = 1.857 (mín 0.019, máx 2.821; con fuentes de 25 fps 1 de cada 5 frames se repite)
- ✅ **4_T_DESCONGELA**: descongela en frame 136 = 4.533s; fin acústico 3.25s + 1.27 = 4.520s; voz empieza en 0.00s
- ✅ **5_cuadro_posicion**: caja x 26–1047, y 682–905
- ✅ **5_cuadro_presente_ausente**: frame 135: 82% blanco, dif. vs cuadro 0.2; frame 136: 0% blanco, dif. vs cuadro 121.5
- ✅ **5_texto**: 2 líneas, centro x 538 (536), línea más ancha 822px
- ✅ **5_ocr**: OCR «La señal de que vas a tener EXITO» vs «La señal de que vas a tener ÉXITO»: similitud sin acentos 1.000 (Tesseract confunde acentos en mayúsculas; la exactitud letra por letra la da la comparación de píxeles)
- ✅ **5_pixeles_vs_frase_aprobada**: diferencia media vs PNG de la frase aprobada (con acentos) = 0.24/255
- ✅ **6_loudness**: integrado -14.1 LUFS (ffmpeg) / -14.1 (pyloudnorm); true peak -1.2 dBTP
- ✅ **6_tramos**: Guille -14.2 LUFS, arriba -14.1 LUFS, diferencia 0.12 LU
- ✅ **6_transcripcion_tramos**: antes: «Esto me encantó y quiero que ustedes también lo vean.» | después: «El mayor indicador de que vas a tener éxito en la vida es este, escúchame bien.  No es tu …espuesta.  Pero el silencio no es un no.»
- ✅ **7_cara_guille**: centro x 49.5%, y 30.5% (305px), ancho 286px (n=84)
- ✅ **8_sin_extras**: sin música/SFX/zoom/transiciones/textos extra: el filtro solo hace trim, escala fija, recorte fijo, tpad, vstack y overlay del cuadro

## Notas
- La carpeta `spec/` de la referencia no venía en Drive: las capturas de `comparacion/` muestran solo el resultado (1 s, T_DESCONGELA−1, T_DESCONGELA, mitad, último frame).
- Clip de arriba vertical (no 16:9): se escala a 1080 de ancho y se recorta 922 de alto centrado en la cara; los subtítulos quemados del clip pueden quedar fuera o bajo el cuadro.
- Audio: pico real previo a limitar -0.1 dBTP; si pasaba de −1.2 se aplicó limitador de picos suave (5 ms).
- Cara de Guille de 285 px (objetivo 215 ±20 %): la toma original no permite achicarla sin barras, o se amplió para centrarla en x≈47 %.
