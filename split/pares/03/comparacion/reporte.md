# Reporte — split_miedo_deuda.mp4

## Archivos y rol
- ABAJO (Guille): `IMG_0827.MOV`
- ARRIBA: `A03.mp4` (ver nombres originales en split/README.md)

## Tiempos
- Recorte de abajo desde 1.69 s (primera palabra en 0.00–0.05 s).
- T_FIN_FRASE (acústico, RMS 50 ms < −40 dBFS): 4.60 s.
- T_DESCONGELA = T_FIN_FRASE + 1.27 → frame 176 = 5.867 s.
- Tramo de arriba: 0.07 → 18.12 s («…busque un trabajo») + 0.11 s; total 721 frames (24.03 s).

## Frase del cuadro
«Por qué le tienes / MIEDO a la DEUDA?» — Montserrat ExtraBold 80 px, líneas de base [774, 868], anchos [719, 839] px.

## Recortes
- Abajo: escala 1.09 (1178x2092), recorte 1080x998 en x=98, y=656; cara ≈ 379 px de ancho.
- Arriba: escala 1.5 (1080x1920), recorte 1080x922 en x=0, y=231 (cara mediana del tramo).

## Criterios medidos (trabajo/verificar.py)
- ✅ **1_formato**: 1080x1920 30/1 h264 yuv420p aac 48000Hz 2ch
- ✅ **1_duracion**: 721 frames = 24.033s (esperado 24.030s)
- ✅ **2_sin_barras_negras**: luma máxima a lo largo del video de cada borde (arr: sup/inf/izq/der, abj: sup/inf/izq/der) = [126, 173, 199, 162, 88, 191, 162, 53]; mínimo en frames clave 28.2 (bajo 8 solo si el propio clip es oscuro en ese momento)
- ✅ **2_sin_separador**: desv. estándar fila 921 = 45.8 (no es una línea uniforme)
- ✅ **3_congelado**: máx diff frames 0..175 = 0.024; diff media en los 10 frames desde 176 = 3.894 (mín 0.093, máx 6.353; con fuentes de 25 fps 1 de cada 5 frames se repite)
- ✅ **4_T_DESCONGELA**: descongela en frame 176 = 5.867s; fin acústico 4.60s + 1.27 = 5.870s; voz empieza en 0.00s
- ✅ **5_cuadro_posicion**: caja x 26–1047, y 682–904
- ✅ **5_cuadro_presente_ausente**: frame 175: 79% blanco, dif. vs cuadro 0.2; frame 176: 17% blanco, dif. vs cuadro 112.8
- ✅ **5_texto**: 2 líneas, centro x 536 (536), línea más ancha 830px
- ✅ **5_ocr**: OCR «Por qué le tienes MIEDO a la DEUDA?» vs «Por qué le tienes MIEDO a la DEUDA?»: similitud sin acentos 1.000 (Tesseract confunde acentos en mayúsculas; la exactitud letra por letra la da la comparación de píxeles)
- ✅ **5_pixeles_vs_frase_aprobada**: diferencia media vs PNG de la frase aprobada (con acentos) = 0.22/255
- ✅ **6_loudness**: integrado -14.2 LUFS (ffmpeg) / -14.3 (pyloudnorm); true peak -1.4 dBTP
- ✅ **6_tramos**: Guille -14.3 LUFS, arriba -14.1 LUFS, diferencia 0.17 LU
- ✅ **6_transcripcion_tramos**: antes: «¿Ya se habían dado cuenta de esto? Esto está impresionante.» | después: «El que no se apalanca, no crece y no llega a ningún lado.  El que le tiene miedo a la deud…quede en su casa o se busque un trabajo.»
- ✅ **7_cara_guille**: centro x 50.2%, y 29.4% (293px), ancho 397px (n=11)
- ✅ **8_sin_extras**: sin música/SFX/zoom/transiciones/textos extra: el filtro solo hace trim, escala fija, recorte fijo, tpad, vstack y overlay del cuadro

## Notas
- La carpeta `spec/` de la referencia no venía en Drive: las capturas de `comparacion/` muestran solo el resultado (1 s, T_DESCONGELA−1, T_DESCONGELA, mitad, último frame).
- Clip de arriba vertical (no 16:9): se escala a 1080 de ancho y se recorta 922 de alto centrado en la cara; los subtítulos quemados del clip pueden quedar fuera o bajo el cuadro.
- Audio: pico real previo a limitar 1.3 dBTP; si pasaba de −1.2 se aplicó limitador de picos suave (5 ms).
- Cara de Guille de 379 px (objetivo 215 ±20 %): la toma original no permite achicarla sin barras, o se amplió para centrarla en x≈47 %.
