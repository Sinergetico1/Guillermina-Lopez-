# Reporte — split_dunning_kruger.mp4

## Archivos y rol
- ABAJO (Guille): `IMG_0806.MOV`
- ARRIBA: `A19.mp4` (ver nombres originales en split/README.md)

## Tiempos
- Recorte de abajo desde 0.68 s (primera palabra en 0.00–0.05 s).
- T_FIN_FRASE (acústico, RMS 50 ms < −40 dBFS): 3.50 s.
- T_DESCONGELA = T_FIN_FRASE + 1.27 → frame 143 = 4.767 s.
- Tramo de arriba: 0.00 → 28.02 s («…lo que ignora») + 0.11 s; total 987 frames (32.90 s).

## Frase del cuadro
«El que MENOS sabe / se cree EXPERTO» — Montserrat ExtraBold 80 px, líneas de base [774, 868], anchos [826, 726] px.

## Recortes
- Abajo: escala 1.06 (1144x2036), recorte 1080x998 en x=64, y=916; cara ≈ 266 px de ancho.
- Arriba: escala 1.5 (1080x1920), recorte 1080x922 en x=0, y=17 (cara mediana del tramo).

## Criterios medidos (trabajo/verificar.py)
- ✅ **1_formato**: 1080x1920 30/1 h264 yuv420p aac 48000Hz 2ch
- ✅ **1_duracion**: 987 frames = 32.900s (esperado 32.897s)
- ✅ **2_sin_barras_negras**: luma máxima a lo largo del video de cada borde (arr: sup/inf/izq/der, abj: sup/inf/izq/der) = [166, 132, 192, 168, 196, 107, 123, 70]; mínimo en frames clave 68.7 (bajo 8 solo si el propio clip es oscuro en ese momento)
- ✅ **2_sin_separador**: desv. estándar fila 921 = 42.1 (no es una línea uniforme)
- ✅ **3_congelado**: máx diff frames 0..142 = 0.022; diff media en los 10 frames desde 143 = 2.525 (mín 0.014, máx 4.084; con fuentes de 25 fps 1 de cada 5 frames se repite)
- ✅ **4_T_DESCONGELA**: descongela en frame 143 = 4.767s; fin acústico 3.50s + 1.27 = 4.770s; voz empieza en 0.00s
- ✅ **5_cuadro_posicion**: caja x 26–1047, y 682–905
- ✅ **5_cuadro_presente_ausente**: frame 142: 79% blanco, dif. vs cuadro 0.2; frame 143: 0% blanco, dif. vs cuadro 122.1
- ✅ **5_texto**: 2 líneas, centro x 538 (536), línea más ancha 818px
- ✅ **5_ocr**: OCR «El que MENOS sabe se cree EXPERTO» vs «El que MENOS sabe se cree EXPERTO»: similitud sin acentos 1.000 (Tesseract confunde acentos en mayúsculas; la exactitud letra por letra la da la comparación de píxeles)
- ✅ **5_pixeles_vs_frase_aprobada**: diferencia media vs PNG de la frase aprobada (con acentos) = 0.24/255
- ✅ **6_loudness**: integrado -14.0 LUFS (ffmpeg) / -14.1 (pyloudnorm); true peak -1.6 dBTP
- ✅ **6_tramos**: Guille -14.0 LUFS, arriba -14.0 LUFS, diferencia 0.00 LU
- ✅ **6_transcripcion_tramos**: antes: «Ya conocían esta información, está buenísima.» | después: «Hay personas que creen saberlo todo y son precisamente las que menos saben.  Y esto tiene … ni imaginar el tamaño de lo que ignora.»
- ✅ **7_cara_guille**: centro x 50.7%, y 30.4% (304px), ancho 264px (n=66)
- ✅ **8_sin_extras**: sin música/SFX/zoom/transiciones/textos extra: el filtro solo hace trim, escala fija, recorte fijo, tpad, vstack y overlay del cuadro

## Notas
- La carpeta `spec/` de la referencia no venía en Drive: las capturas de `comparacion/` muestran solo el resultado (1 s, T_DESCONGELA−1, T_DESCONGELA, mitad, último frame).
- Clip de arriba vertical (no 16:9): se escala a 1080 de ancho y se recorta 922 de alto centrado en la cara; los subtítulos quemados del clip pueden quedar fuera o bajo el cuadro.
- Audio: pico real previo a limitar 2.5 dBTP; si pasaba de −1.2 se aplicó limitador de picos suave (5 ms).
- Cara de Guille de 266 px (objetivo 215 ±20 %): la toma original no permite achicarla sin barras, o se amplió para centrarla en x≈47 %.
