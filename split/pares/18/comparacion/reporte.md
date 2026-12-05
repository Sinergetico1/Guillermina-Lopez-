# Reporte — split_tres_personas_riqueza.mp4

## Archivos y rol
- ABAJO (Guille): `IMG_0836.MOV`
- ARRIBA: `A18.mp4` (ver nombres originales en split/README.md)

## Tiempos
- Recorte de abajo desde 0.93 s (primera palabra en 0.00–0.05 s).
- T_FIN_FRASE (acústico, RMS 50 ms < −40 dBFS): 3.05 s.
- T_DESCONGELA = T_FIN_FRASE + 1.27 → frame 130 = 4.333 s.
- Tramo de arriba: 0.00 → 58.54 s («…quien las busca») + 0.11 s; total 1889 frames (62.97 s).

## Frase del cuadro
«Las 3 personas que / atraen la RIQUEZA» — Montserrat ExtraBold 80 px, líneas de base [774, 868], anchos [813, 786] px.

## Recortes
- Abajo: escala 1.09 (1178x2092), recorte 1080x998 en x=98, y=587; cara ≈ 242 px de ancho.
- Arriba: escala 1.5 (1080x1920), recorte 1080x922 en x=0, y=58 (cara mediana del tramo).

## Criterios medidos (trabajo/verificar.py)
- ✅ **1_formato**: 1080x1920 30/1 h264 yuv420p aac 48000Hz 2ch
- ✅ **1_duracion**: 1889 frames = 62.967s (esperado 62.983s)
- ✅ **2_sin_barras_negras**: luma máxima a lo largo del video de cada borde (arr: sup/inf/izq/der, abj: sup/inf/izq/der) = [160, 117, 172, 171, 175, 96, 168, 85]; mínimo en frames clave 79.6 (bajo 8 solo si el propio clip es oscuro en ese momento)
- ✅ **2_sin_separador**: desv. estándar fila 921 = 55.2 (no es una línea uniforme)
- ✅ **3_congelado**: máx diff frames 0..129 = 0.020; diff media en los 10 frames desde 130 = 3.168 (mín 0.042, máx 4.592; con fuentes de 25 fps 1 de cada 5 frames se repite)
- ✅ **4_T_DESCONGELA**: descongela en frame 130 = 4.333s; fin acústico 3.05s + 1.27 = 4.320s; voz empieza en 0.00s
- ✅ **5_cuadro_posicion**: caja x 27–1047, y 682–905
- ✅ **5_cuadro_presente_ausente**: frame 129: 79% blanco, dif. vs cuadro 0.3; frame 130: 0% blanco, dif. vs cuadro 145.3
- ✅ **5_texto**: 2 líneas, centro x 538 (536), línea más ancha 805px
- ✅ **5_ocr**: OCR «Las 3 personas que atraen la RIQUEZA» vs «Las 3 personas que atraen la RIQUEZA»: similitud sin acentos 1.000 (Tesseract confunde acentos en mayúsculas; la exactitud letra por letra la da la comparación de píxeles)
- ✅ **5_pixeles_vs_frase_aprobada**: diferencia media vs PNG de la frase aprobada (con acentos) = 0.26/255
- ✅ **6_loudness**: integrado -14.0 LUFS (ffmpeg) / -14.0 (pyloudnorm); true peak -2.2 dBTP
- ✅ **6_tramos**: Guille -14.5 LUFS, arriba -14.0 LUFS, diferencia 0.52 LU
- ✅ **6_transcripcion_tramos**: antes: «Esto está brutal, tenía que compartirlo contigo.» | después: «La riqueza siempre se siente atraída por estos tres tipos de personas.  Escucha bien.  El … solo encuentra puertas quien las busca.»
- ✅ **7_cara_guille**: centro x 50.3%, y 30.2% (301px), ancho 240px (n=9)
- ✅ **8_sin_extras**: sin música/SFX/zoom/transiciones/textos extra: el filtro solo hace trim, escala fija, recorte fijo, tpad, vstack y overlay del cuadro

## Notas
- La carpeta `spec/` de la referencia no venía en Drive: las capturas de `comparacion/` muestran solo el resultado (1 s, T_DESCONGELA−1, T_DESCONGELA, mitad, último frame).
- Clip de arriba vertical (no 16:9): se escala a 1080 de ancho y se recorta 922 de alto centrado en la cara; los subtítulos quemados del clip pueden quedar fuera o bajo el cuadro.
- Audio: pico real previo a limitar 1.7 dBTP; si pasaba de −1.2 se aplicó limitador de picos suave (5 ms).
