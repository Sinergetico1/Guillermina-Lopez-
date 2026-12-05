# Reporte — split_tres_trabajos_ceo.mp4

## Archivos y rol
- ABAJO (Guille): `IMG_0833.MOV`
- ARRIBA: `A20.mp4` (ver nombres originales en split/README.md)

## Tiempos
- Recorte de abajo desde 0.44 s (primera palabra en 0.00–0.05 s).
- T_FIN_FRASE (acústico, RMS 50 ms < −40 dBFS): 3.25 s.
- T_DESCONGELA = T_FIN_FRASE + 1.27 → frame 136 = 4.533 s.
- Tramo de arriba: 0.00 → 50.32 s («…resuelven sin ti») + 0.11 s; total 1649 frames (54.97 s).

## Frase del cuadro
«Los 3 únicos TRABAJOS / de un CEO» — Montserrat ExtraBold 76 px, líneas de base [775, 864], anchos [957, 422] px.

## Recortes
- Abajo: escala 1.21 (1306x2324), recorte 1080x998 en x=226, y=1147; cara ≈ 306 px de ancho.
- Arriba: escala 1.5 (1080x1920), recorte 1080x922 en x=0, y=22 (cara mediana del tramo).

## Criterios medidos (trabajo/verificar.py)
- ✅ **1_formato**: 1080x1920 30/1 h264 yuv420p aac 48000Hz 2ch
- ✅ **1_duracion**: 1649 frames = 54.967s (esperado 54.963s)
- ✅ **2_sin_barras_negras**: luma máxima a lo largo del video de cada borde (arr: sup/inf/izq/der, abj: sup/inf/izq/der) = [217, 175, 253, 114, 155, 129, 190, 128]; mínimo en frames clave 90.8 (bajo 8 solo si el propio clip es oscuro en ese momento)
- ✅ **2_sin_separador**: desv. estándar fila 921 = 60.1 (no es una línea uniforme)
- ✅ **3_congelado**: máx diff frames 0..135 = 0.022; diff media en los 10 frames desde 136 = 4.510 (mín 0.008, máx 6.027; con fuentes de 25 fps 1 de cada 5 frames se repite)
- ✅ **4_T_DESCONGELA**: descongela en frame 136 = 4.533s; fin acústico 3.25s + 1.27 = 4.520s; voz empieza en 0.00s
- ✅ **5_cuadro_posicion**: caja x 26–1047, y 682–905
- ✅ **5_cuadro_presente_ausente**: frame 135: 83% blanco, dif. vs cuadro 0.2; frame 136: 0% blanco, dif. vs cuadro 150.7
- ✅ **5_texto**: 2 líneas, centro x 538 (536), línea más ancha 950px
- ✅ **5_ocr**: OCR «Los 3 únicos TRABAJOS de un CEO» vs «Los 3 únicos TRABAJOS de un CEO»: similitud sin acentos 1.000 (Tesseract confunde acentos en mayúsculas; la exactitud letra por letra la da la comparación de píxeles)
- ✅ **5_pixeles_vs_frase_aprobada**: diferencia media vs PNG de la frase aprobada (con acentos) = 0.22/255
- ✅ **6_loudness**: integrado -14.0 LUFS (ffmpeg) / -14.0 (pyloudnorm); true peak -2.1 dBTP
- ✅ **6_tramos**: Guille -14.0 LUFS, arriba -14.0 LUFS, diferencia 0.02 LU
- ✅ **6_transcripcion_tramos**: antes: «¿Ya vieron esto? De verdad que vale la pena.» | después: «Un CEO solo tiene tres trabajos, ninguno más.  Todo lo demás le pertenece a tu equipo.  Y …presente.  Lo demás lo resuelven sin ti.»
- ✅ **7_cara_guille**: centro x 50.2%, y 30.9% (308px), ancho 309px (n=59)
- ✅ **8_sin_extras**: sin música/SFX/zoom/transiciones/textos extra: el filtro solo hace trim, escala fija, recorte fijo, tpad, vstack y overlay del cuadro

## Notas
- La carpeta `spec/` de la referencia no venía en Drive: las capturas de `comparacion/` muestran solo el resultado (1 s, T_DESCONGELA−1, T_DESCONGELA, mitad, último frame).
- Clip de arriba vertical (no 16:9): se escala a 1080 de ancho y se recorta 922 de alto centrado en la cara; los subtítulos quemados del clip pueden quedar fuera o bajo el cuadro.
- Audio: pico real previo a limitar 4.1 dBTP; si pasaba de −1.2 se aplicó limitador de picos suave (5 ms).
- Cara de Guille de 306 px (objetivo 215 ±20 %): la toma original no permite achicarla sin barras, o se amplió para centrarla en x≈47 %.
