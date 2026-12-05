# Reporte — split_dinero_confianza.mp4

## Archivos y rol
- ABAJO (Guille): `IMG_0800.MOV`
- ARRIBA: `A11.mp4` (ver nombres originales en split/README.md)

## Tiempos
- Recorte de abajo desde 0.62 s (primera palabra en 0.00–0.05 s).
- T_FIN_FRASE (acústico, RMS 50 ms < −40 dBFS): 3.70 s.
- T_DESCONGELA = T_FIN_FRASE + 1.27 → frame 149 = 4.967 s.
- Tramo de arriba: 0.00 → 34.90 s («…antes de pedir nada») + 0.11 s; total 1199 frames (39.97 s).

## Frase del cuadro
«El DINERO no va al / que más TRABAJA» — Montserrat ExtraBold 80 px, líneas de base [774, 868], anchos [793, 791] px.

## Recortes
- Abajo: escala 1.0 (1080x1920), recorte 1080x998 en x=0, y=711; cara ≈ 244 px de ancho.
- Arriba: escala 1.5 (1080x1920), recorte 1080x922 en x=0, y=0 (cara mediana del tramo).

## Criterios medidos (trabajo/verificar.py)
- ✅ **1_formato**: 1080x1920 30/1 h264 yuv420p aac 48000Hz 2ch
- ✅ **1_duracion**: 1199 frames = 39.967s (esperado 39.977s)
- ✅ **2_sin_barras_negras**: luma máxima a lo largo del video de cada borde (arr: sup/inf/izq/der, abj: sup/inf/izq/der) = [135, 96, 109, 151, 142, 120, 126, 185]; mínimo en frames clave 84.8 (bajo 8 solo si el propio clip es oscuro en ese momento)
- ✅ **2_sin_separador**: desv. estándar fila 921 = 53.0 (no es una línea uniforme)
- ✅ **3_congelado**: máx diff frames 0..148 = 0.018; diff media en los 10 frames desde 149 = 3.637 (mín 0.013, máx 6.963; con fuentes de 25 fps 1 de cada 5 frames se repite)
- ✅ **4_T_DESCONGELA**: descongela en frame 149 = 4.967s; fin acústico 3.70s + 1.27 = 4.970s; voz empieza en 0.00s
- ✅ **5_cuadro_posicion**: caja x 26–1047, y 682–905
- ✅ **5_cuadro_presente_ausente**: frame 148: 79% blanco, dif. vs cuadro 0.2; frame 149: 0% blanco, dif. vs cuadro 142.1
- ✅ **5_texto**: 2 líneas, centro x 536 (536), línea más ancha 790px
- ✅ **5_ocr**: OCR «El DINERO no va al que más TRABAJA» vs «El DINERO no va al que más TRABAJA»: similitud sin acentos 1.000 (Tesseract confunde acentos en mayúsculas; la exactitud letra por letra la da la comparación de píxeles)
- ✅ **5_pixeles_vs_frase_aprobada**: diferencia media vs PNG de la frase aprobada (con acentos) = 0.25/255
- ✅ **6_loudness**: integrado -14.0 LUFS (ffmpeg) / -14.0 (pyloudnorm); true peak -2.0 dBTP
- ✅ **6_tramos**: Guille -14.0 LUFS, arriba -14.0 LUFS, diferencia 0.02 LU
- ✅ **6_transcripcion_tramos**: antes: «Espérense a ver esto porque está increíble.» | después: «Mira, digan lo que digan, el dinero está de verdad, te juro, por todas partes.  Pero te en…ue genera confianza antes de pedir nada.»
- ✅ **7_cara_guille**: centro x 43.3%, y 31.4% (313px), ancho 242px (n=77)
- ✅ **8_sin_extras**: sin música/SFX/zoom/transiciones/textos extra: el filtro solo hace trim, escala fija, recorte fijo, tpad, vstack y overlay del cuadro

## Notas
- La carpeta `spec/` de la referencia no venía en Drive: las capturas de `comparacion/` muestran solo el resultado (1 s, T_DESCONGELA−1, T_DESCONGELA, mitad, último frame).
- Clip de arriba vertical (no 16:9): se escala a 1080 de ancho y se recorta 922 de alto centrado en la cara; los subtítulos quemados del clip pueden quedar fuera o bajo el cuadro.
- Audio: pico real previo a limitar -0.1 dBTP; si pasaba de −1.2 se aplicó limitador de picos suave (5 ms).
