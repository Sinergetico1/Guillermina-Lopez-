# Reporte — split_amigo_sin_like.mp4

## Archivos y rol
- ABAJO (Guille): `IMG_0829.MOV`
- ARRIBA: `A14.mp4` (ver nombres originales en split/README.md)

## Tiempos
- Recorte de abajo desde 0.85 s (primera palabra en 0.00–0.05 s).
- T_FIN_FRASE (acústico, RMS 50 ms < −40 dBFS): 3.90 s.
- T_DESCONGELA = T_FIN_FRASE + 1.27 → frame 155 = 5.167 s.
- Tramo de arriba: 0.00 → 42.88 s («…alguien seas tú») + 0.11 s; total 1445 frames (48.17 s).

## Frase del cuadro
«Ese AMIGO que ve / todo y no te da LIKE» — Montserrat ExtraBold 80 px, líneas de base [774, 868], anchos [776, 854] px.

## Recortes
- Abajo: escala 1.0 (1080x1920), recorte 1080x998 en x=0, y=597; cara ≈ 291 px de ancho.
- Arriba: escala 1.5 (1080x1920), recorte 1080x922 en x=0, y=34 (cara mediana del tramo).

## Criterios medidos (trabajo/verificar.py)
- ✅ **1_formato**: 1080x1920 30/1 h264 yuv420p aac 48000Hz 2ch
- ✅ **1_duracion**: 1445 frames = 48.167s (esperado 48.157s)
- ✅ **2_sin_barras_negras**: luma máxima a lo largo del video de cada borde (arr: sup/inf/izq/der, abj: sup/inf/izq/der) = [211, 138, 142, 169, 80, 144, 98, 114]; mínimo en frames clave 38.1 (bajo 8 solo si el propio clip es oscuro en ese momento)
- ✅ **2_sin_separador**: desv. estándar fila 921 = 30.3 (no es una línea uniforme)
- ✅ **3_congelado**: máx diff frames 0..154 = 0.016; diff media en los 10 frames desde 155 = 4.693 (mín 0.014, máx 7.429; con fuentes de 25 fps 1 de cada 5 frames se repite)
- ✅ **4_T_DESCONGELA**: descongela en frame 155 = 5.167s; fin acústico 3.90s + 1.27 = 5.170s; voz empieza en 0.00s
- ✅ **5_cuadro_posicion**: caja x 26–1047, y 682–905
- ✅ **5_cuadro_presente_ausente**: frame 154: 79% blanco, dif. vs cuadro 0.3; frame 155: 0% blanco, dif. vs cuadro 150.8
- ✅ **5_texto**: 2 líneas, centro x 534 (536), línea más ancha 850px
- ✅ **5_ocr**: OCR «Ese AMIGO que ve todo y no te da LIKE» vs «Ese AMIGO que ve todo y no te da LIKE»: similitud sin acentos 1.000 (Tesseract confunde acentos en mayúsculas; la exactitud letra por letra la da la comparación de píxeles)
- ✅ **5_pixeles_vs_frase_aprobada**: diferencia media vs PNG de la frase aprobada (con acentos) = 0.27/255
- ✅ **6_loudness**: integrado -14.3 LUFS (ffmpeg) / -14.3 (pyloudnorm); true peak -2.3 dBTP
- ✅ **6_tramos**: Guille -14.4 LUFS, arriba -14.4 LUFS, diferencia 0.03 LU
- ✅ **6_transcripcion_tramos**: antes: «¿Ya vieron esto? Está para compartirlo con todo el mundo.» | después: «Mucho, mucho cuidado con ese amigo que ve todo tu contenido pero nunca te da like.  Lo ve …guien que hace eso, ese alguien seas tú.»
- ✅ **7_cara_guille**: centro x 47.5%, y 30.7% (306px), ancho 268px (n=38)
- ✅ **8_sin_extras**: sin música/SFX/zoom/transiciones/textos extra: el filtro solo hace trim, escala fija, recorte fijo, tpad, vstack y overlay del cuadro

## Notas
- La carpeta `spec/` de la referencia no venía en Drive: las capturas de `comparacion/` muestran solo el resultado (1 s, T_DESCONGELA−1, T_DESCONGELA, mitad, último frame).
- Clip de arriba vertical (no 16:9): se escala a 1080 de ancho y se recorta 922 de alto centrado en la cara; los subtítulos quemados del clip pueden quedar fuera o bajo el cuadro.
- Audio: pico real previo a limitar 2.8 dBTP; si pasaba de −1.2 se aplicó limitador de picos suave (5 ms).
- Cara de Guille de 291 px (objetivo 215 ±20 %): la toma original no permite achicarla sin barras, o se amplió para centrarla en x≈47 %.
