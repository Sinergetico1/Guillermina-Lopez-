# Reporte — split_un_mes.mp4

## Archivos y rol
- ABAJO (Guille): `IMG_0799.MOV`
- ARRIBA: `A23.mp4` (ver nombres originales en split/README.md)

## Tiempos
- Recorte de abajo desde 1.24 s (primera palabra en 0.00–0.05 s).
- T_FIN_FRASE (acústico, RMS 50 ms < −40 dBFS): 3.05 s.
- T_DESCONGELA = T_FIN_FRASE + 1.27 → frame 130 = 4.333 s.
- Tramo de arriba: 0.00 → 34.54 s («…quedado pequeña») + 0.11 s; total 1169 frames (38.97 s).

## Frase del cuadro
«Regálate un MES y / todo puede CAMBIAR» — Montserrat ExtraBold 80 px, líneas de base [774, 868], anchos [791, 920] px.

## Recortes
- Abajo: escala 1.08 (1166x2074), recorte 1080x998 en x=86, y=846; cara ≈ 249 px de ancho.
- Arriba: escala 1.5 (1080x1920), recorte 1080x922 en x=0, y=60 (cara mediana del tramo).

## Criterios medidos (trabajo/verificar.py)
- ✅ **1_formato**: 1080x1920 30/1 h264 yuv420p aac 48000Hz 2ch
- ✅ **1_duracion**: 1169 frames = 38.967s (esperado 38.983s)
- ✅ **2_sin_barras_negras**: luma máxima a lo largo del video de cada borde (arr: sup/inf/izq/der, abj: sup/inf/izq/der) = [161, 127, 173, 195, 183, 104, 124, 201]; mínimo en frames clave 76.7 (bajo 8 solo si el propio clip es oscuro en ese momento)
- ✅ **2_sin_separador**: desv. estándar fila 921 = 52.1 (no es una línea uniforme)
- ✅ **3_congelado**: máx diff frames 0..129 = 0.023; diff media en los 10 frames desde 130 = 2.899 (mín 0.040, máx 4.481; con fuentes de 25 fps 1 de cada 5 frames se repite)
- ✅ **4_T_DESCONGELA**: descongela en frame 130 = 4.333s; fin acústico 3.05s + 1.27 = 4.320s; voz empieza en 0.00s
- ✅ **5_cuadro_posicion**: caja x 26–1047, y 682–905
- ✅ **5_cuadro_presente_ausente**: frame 129: 76% blanco, dif. vs cuadro 0.3; frame 130: 0% blanco, dif. vs cuadro 132.8
- ✅ **5_texto**: 2 líneas, centro x 534 (536), línea más ancha 918px
- ✅ **5_ocr**: OCR «Regálate un MES y todo puede CAMBIAR» vs «Regálate un MES y todo puede CAMBIAR»: similitud sin acentos 1.000 (Tesseract confunde acentos en mayúsculas; la exactitud letra por letra la da la comparación de píxeles)
- ✅ **5_pixeles_vs_frase_aprobada**: diferencia media vs PNG de la frase aprobada (con acentos) = 0.26/255
- ✅ **6_loudness**: integrado -14.0 LUFS (ffmpeg) / -14.0 (pyloudnorm); true peak -2.1 dBTP
- ✅ **6_tramos**: Guille -14.0 LUFS, arriba -14.0 LUFS, diferencia 0.02 LU
- ✅ **6_transcripcion_tramos**: antes: «¿Ya habían escuchado algo así? Me encantó.» | después: «Un mes, ya está, regálate un solo mes de actuar cada día como si ya fueras la persona que …ón tuya que ya se te ha quedado pequeña.»
- ✅ **7_cara_guille**: centro x 50.6%, y 30.1% (300px), ancho 247px (n=78)
- ✅ **8_sin_extras**: sin música/SFX/zoom/transiciones/textos extra: el filtro solo hace trim, escala fija, recorte fijo, tpad, vstack y overlay del cuadro

## Notas
- La carpeta `spec/` de la referencia no venía en Drive: las capturas de `comparacion/` muestran solo el resultado (1 s, T_DESCONGELA−1, T_DESCONGELA, mitad, último frame).
- Clip de arriba vertical (no 16:9): se escala a 1080 de ancho y se recorta 922 de alto centrado en la cara; los subtítulos quemados del clip pueden quedar fuera o bajo el cuadro.
- Audio: pico real previo a limitar 2.1 dBTP; si pasaba de −1.2 se aplicó limitador de picos suave (5 ms).
