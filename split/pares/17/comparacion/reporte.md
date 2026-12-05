# Reporte — split_nadie_te_controla.mp4

## Archivos y rol
- ABAJO (Guille): `IMG_0834.MOV`
- ARRIBA: `A17.mp4` (ver nombres originales en split/README.md)

## Tiempos
- Recorte de abajo desde 0.58 s (primera palabra en 0.00–0.05 s).
- T_FIN_FRASE (acústico, RMS 50 ms < −40 dBFS): 2.65 s.
- T_DESCONGELA = T_FIN_FRASE + 1.27 → frame 118 = 3.933 s.
- Tramo de arriba: 0.00 → 44.54 s («…a la primera») + 0.11 s; total 1457 frames (48.57 s).

## Frase del cuadro
«Que NADIE pueda / CONTROLARTE nunca» — Montserrat ExtraBold 80 px, líneas de base [774, 868], anchos [764, 930] px.

## Recortes
- Abajo: escala 1.12 (1210x2150), recorte 1080x998 en x=130, y=942; cara ≈ 296 px de ancho.
- Arriba: escala 1.5 (1080x1920), recorte 1080x922 en x=0, y=60 (cara mediana del tramo).

## Criterios medidos (trabajo/verificar.py)
- ✅ **1_formato**: 1080x1920 30/1 h264 yuv420p aac 48000Hz 2ch
- ✅ **1_duracion**: 1457 frames = 48.567s (esperado 48.583s)
- ✅ **2_sin_barras_negras**: luma máxima a lo largo del video de cada borde (arr: sup/inf/izq/der, abj: sup/inf/izq/der) = [161, 130, 173, 186, 216, 138, 208, 163]; mínimo en frames clave 115.1 (bajo 8 solo si el propio clip es oscuro en ese momento)
- ✅ **2_sin_separador**: desv. estándar fila 921 = 46.1 (no es una línea uniforme)
- ✅ **3_congelado**: máx diff frames 0..117 = 0.018; diff media en los 10 frames desde 118 = 1.214 (mín 0.081, máx 2.259; con fuentes de 25 fps 1 de cada 5 frames se repite)
- ✅ **4_T_DESCONGELA**: descongela en frame 118 = 3.933s; fin acústico 2.65s + 1.27 = 3.920s; voz empieza en 0.00s
- ✅ **5_cuadro_posicion**: caja x 26–1047, y 682–905
- ✅ **5_cuadro_presente_ausente**: frame 117: 77% blanco, dif. vs cuadro 0.3; frame 118: 0% blanco, dif. vs cuadro 134.1
- ✅ **5_texto**: 2 líneas, centro x 534 (536), línea más ancha 922px
- ✅ **5_ocr**: OCR «Que NADIE pueda CONTROLARTE nunca» vs «Que NADIE pueda CONTROLARTE nunca»: similitud sin acentos 1.000 (Tesseract confunde acentos en mayúsculas; la exactitud letra por letra la da la comparación de píxeles)
- ✅ **5_pixeles_vs_frase_aprobada**: diferencia media vs PNG de la frase aprobada (con acentos) = 0.26/255
- ✅ **6_loudness**: integrado -14.3 LUFS (ffmpeg) / -14.3 (pyloudnorm); true peak -2.4 dBTP
- ✅ **6_tramos**: Guille -14.5 LUFS, arriba -14.3 LUFS, diferencia 0.27 LU
- ✅ **6_transcripcion_tramos**: antes: «Miren esto porque está buenísimo.» | después: «Nadie, de verdad, te lo juro, jamás en la vida nadie podrá controlarte si aprendes  estos …te respeta la va a aceptar a la primera.»
- ✅ **7_cara_guille**: centro x 49.7%, y 31.3% (312px), ancho 302px (n=91)
- ✅ **8_sin_extras**: sin música/SFX/zoom/transiciones/textos extra: el filtro solo hace trim, escala fija, recorte fijo, tpad, vstack y overlay del cuadro

## Notas
- La carpeta `spec/` de la referencia no venía en Drive: las capturas de `comparacion/` muestran solo el resultado (1 s, T_DESCONGELA−1, T_DESCONGELA, mitad, último frame).
- Clip de arriba vertical (no 16:9): se escala a 1080 de ancho y se recorta 922 de alto centrado en la cara; los subtítulos quemados del clip pueden quedar fuera o bajo el cuadro.
- Audio: pico real previo a limitar 0.4 dBTP; si pasaba de −1.2 se aplicó limitador de picos suave (5 ms).
- Cara de Guille de 296 px (objetivo 215 ±20 %): la toma original no permite achicarla sin barras, o se amplió para centrarla en x≈47 %.
