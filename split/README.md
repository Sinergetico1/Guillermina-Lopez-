# Reels de pantalla dividida (Guille + clip comentado)

- Videos finales: `salida/split_<nombre>.mp4` (1080x1920, 30 fps, H.264 CRF 18, AAC 48 kHz 192 kbps).
- Cada par: `pares/<id>/params.json` (parámetros), `pares/<id>/comparacion/` (capturas + reporte.md con cada criterio medido).
- Scripts en `trabajo/`:
  - `transcribir.py` — faster-whisper medium, es, tiempos por palabra.
  - `analizar.py` / `analizar_lote.py` — voz (RMS 50 ms, −40 dBFS) y caras (OpenCV).
  - `plan.json` + `planificar.py` — pareja, tramo, frase → params.json.
  - `cuadro.py` — cuadro blanco con la frase (Montserrat ExtraBold).
  - `render.py` — ffmpeg: congelado (tpad), vstack, overlay del cuadro, audio normalizado por tramo a −14 LUFS.
  - `verificar.py` — mide los criterios. `lote_render.sh` corre render + verificación por par.
- Reproducir un par: `python trabajo/render.py pares/05/params.json && python trabajo/verificar.py pares/05/params.json`
  (las rutas de los clips en params.json apuntan a la carpeta donde se descargaron de Drive).
- Tomas de Guille no usadas: IMG_0784, IMG_0790, IMG_0803, IMG_0830, IMG_0835, IMG_0839; sin audio: IMG_0785, IMG_0787; contenido propio (no gancho): copy_35E3494E, copy_92C3B63D. Duplicadas en Drive: IMG_0819 (x2), IMG_0828 (x3), IMG_0834 (x3).

| # | Archivo | Abajo (Guille) | Arriba | Tramo de arriba | Frase del cuadro |
|---|---|---|---|---|---|
| 01 | `split_yokoi_limpieza.mp4` | IMG_0783 — «¿Ya vieron este video? Está buenísimo.» | A01 — Aprender a hacernos responsables de nuestros errores - Yokoi… | 0.0–22.2 s | Por qué LIMPIAR te / hace más PRÓSPERO? |
| 02 | `split_colaboracion_arriba.mp4` | IMG_0831 — «ya escucharon esta reflexión? está buenísima» | A02 — Arriba no hay guerra de egos.Arriba hay colaboración, sin m… | 0.0–42.4 s | Por qué ARRIBA no / hay COMPETENCIA? |
| 03 | `split_miedo_deuda.mp4` | IMG_0827 — «¿Ya se habían dado cuenta de esto? Esto está impresionante.» | A03 — Deuda no es el problema.El problema es que le tengas miedo.S… | 0.1–18.1 s | Por qué le tienes / MIEDO a la DEUDA? |
| 04 | `split_liderazgo_iluminar.mp4` | IMG_0795 — «no saben lo mucho que me hizo pensar este vídeo» | A04 — El verdadero sentido del liderazgo no consiste en brillar, s… | 0.0–20.9 s | Lideras para BRILLAR / o para ILUMINAR? |
| 05 | `split_taqueria_palazuelos.mp4` | IMG_0793 — «Esto que te voy a enseñar está a otro nivel.» | A05 — Esta fue la INCREÍBLE estrategia que usó Roberto Palazuelo… | 34.6–64.7 s | Lo que hizo VENDER / más a su TAQUERÍA |
| 06 | `split_copiar_formatos.mp4` | IMG_0828 — «miren nada más lo que me acabo de encontrar» | A06 — Gané mi primer millón copiando formatos ya validados.Episo… | 0.0–44.0 s | Su primer MILLÓN fue / copiando FORMATOS |
| 07 | `split_indicador_exito.mp4` | IMG_0822 — «Esto me encantó y quiero que ustedes también lo vean.» | A07 — Hay una etapa de cualquier proyecto que casi nadie enseña.E… | 0.0–38.1 s | La señal de que vas / a tener ÉXITO |
| 08 | `split_tres_amigos.mp4` | IMG_0837 — «ya vieron este mensaje me llego directo al corazón» | A08 — La calidad de tus relaciones importa mucho más que la canti… | 0.0–44.9 s | Solo necesitas estos / 3 tipos de AMIGOS |
| 09 | `split_hacer_caso.mp4` | IMG_0818 — «No saben lo que acabo de ver, tienen que verlo.» | A09 — Lo único que necesita tu empresa.mp4… | 116.5–147.0 s | Lo que de verdad / necesita tu EMPRESA |
| 10 | `split_encontrar_pasion.mp4` | IMG_0796 — «Ya vieron esto? Se los tenía que compartir.» | A10 — Los 3 pasos de @marioalonsopuig para encontrar tu pasión - … | 0.0–17.7 s | 3 pasos para / encontrar tu PASIÓN |
| 11 | `split_dinero_confianza.mp4` | IMG_0800 — «Espérense a ver esto porque está increíble.» | A11 — No se trata solo de trabajar más, sino de conseguir que las… | 0.0–34.9 s | El DINERO no va al / que más TRABAJA |
| 12 | `split_edad_emprender.mp4` | IMG_0792 — «Ya conocían esto, yo me quedé impresionada.» | A12 — Nunca es tarde para empezar a construir tu marca personal. D… | 0.0–44.2 s | Cuál es la mejor EDAD / para EMPRENDER? |
| 13 | `split_formatos_instagram.mp4` | IMG_0801 — «¿Ya vieron lo que acabo de encontrar? Está buenísimo.» | A13 — Puedes dedicar horas a crear contenido y seguir sin consegui… | 0.0–38.4 s | Lo estás haciendo MAL / en INSTAGRAM? |
| 14 | `split_amigo_sin_like.mp4` | IMG_0829 — «¿Ya vieron esto? Está para compartirlo con todo el mundo.» | A14 — Que nadie comente tus publicaciones no significa que nadie t… | 0.0–42.9 s | Ese AMIGO que ve / todo y no te da LIKE |
| 15 | `split_cierre_amarre.mp4` | IMG_0797 — «Esto está buenísimo y necesito que lo vean.» | A15 — Si aprendes mis técnicas de venta, lograrás todo lo que te… | 0.0–39.9 s | El CIERRE para que / siempre te digan SÍ |
| 16 | `split_voz_ventas.mp4` | IMG_0832 — «no saben cómo me impactó este vídeo» | A16 — Si conoces de ventas y practicas la técnica, la venta es tu… | 4.0–39.8 s | Cómo usar tu VOZ / para VENDER más |
| 17 | `split_nadie_te_controla.mp4` | IMG_0834 — «miren esto porque está buenísimo» | A17 — Una de las cosas más importantes que he aprendido con los a… | 0.0–44.5 s | Que NADIE pueda / CONTROLARTE nunca |
| 18 | `split_tres_personas_riqueza.mp4` | IMG_0836 — «Esto está brutal, tenía que compartirlo contigo.» | A18 — Una de las cosas que más me ha sorprendido después de tant… | 0.0–58.5 s | Las 3 personas que / atraen la RIQUEZA |
| 19 | `split_dunning_kruger.mp4` | IMG_0806 — «Ya conocían esta información, está buenísima.» | A19 — Una de las mejores cosas que puedes aprender es a sentirte c… | 0.0–28.0 s | El que MENOS sabe / se cree EXPERTO |
| 20 | `split_tres_trabajos_ceo.mp4` | IMG_0833 — «Ya vieron esto? De verdad que vale la pena.» | A20 — Uno de los mayores errores que veo en muchos emprendedores e… | 0.0–50.3 s | Los 3 únicos TRABAJOS / de un CEO |
| 21 | `split_cierre_poderoso.mp4` | IMG_0791 — «Me acabo de encontrar con algo que tienen que ver.» | A21 — Vender no siempre es insistir más.A veces es saber exactame… | 0.0–38.0 s | El CIERRE más / PODEROSO en ventas |
| 22 | `split_ya_eres_lider.mp4` | IMG_0819 — «Ya vieron este mensaje, está espectacular.» | A22 — Ya eres líder. Aunque no siempre lo creas, naciste con esa … | 0.0–34.6 s | Ya eres LÍDER, / aunque no lo creas |
| 23 | `split_un_mes.mp4` | IMG_0799 — «¿Ya habían escuchado algo así? Me encantó.» | A23 — ¿Cuántas veces te has dicho eso de «en enero empiezo» 😅Yo t… | 0.0–34.5 s | Regálate un MES y / todo puede CAMBIAR |
| 24 | `split_lo_quiero_pensar.mp4` | IMG_0838 — «No se pueden perder esto, está increíble.» | A24 — 🎙️Aprende a manejar objeciones #alexdey #motivación #ventas… | 0.0–49.4 s | Te dicen «lo quiero / PENSAR»? Haz esto |

## Verificación (trabajo/verificar.py, todos los criterios)

| # | Duración | T_DESCONGELA | LUFS (total / Guille / arriba) | True peak | Cara Guille (x, y) | Todo OK |
|---|---|---|---|---|---|---|
| 01 | 26.833 s | 4.567 s | -14.0 / -14.3 / -14.0 | -1.5 dBTP | 46.1 %, 30.2 % | ✅ |
| 02 | 47.333 s | 4.767 s | -14.1 / -14.8 / -14.1 | -1.4 dBTP | 48.0 %, 32.2 % | ✅ |
| 03 | 24.033 s | 5.867 s | -14.2 / -14.3 / -14.1 | -1.4 dBTP | 50.2 %, 29.4 % | ✅ |
| 04 | 26.133 s | 5.133 s | -14.2 / -14.2 / -14.1 | -1.4 dBTP | 51.7 %, 32.5 % | ✅ |
| 05 | 34.467 s | 4.267 s | -14.0 / -14.4 / -14.0 | -1.5 dBTP | 43.5 %, 30.3 % | ✅ |
| 06 | 48.367 s | 4.267 s | -14.0 / -14.1 / -14.0 | -1.5 dBTP | 49.8 %, 30.1 % | ✅ |
| 07 | 42.733 s | 4.533 s | -14.1 / -14.2 / -14.1 | -1.2 dBTP | 49.5 %, 30.5 % | ✅ |
| 08 | 50.900 s | 5.933 s | -14.1 / -14.4 / -14.1 | -1.3 dBTP | 50.4 %, 29.9 % | ✅ |
| 09 | 34.900 s | 4.333 s | -14.1 / -14.6 / -14.0 | -1.3 dBTP | 48.1 %, 30.3 % | ✅ |
| 10 | 22.467 s | 4.667 s | -14.4 / -14.2 / -14.5 | -1.4 dBTP | 49.3 %, 30.3 % | ✅ |
| 11 | 39.967 s | 4.967 s | -14.0 / -14.0 / -14.0 | -2.0 dBTP | 43.3 %, 31.4 % | ✅ |
| 12 | 48.767 s | 4.433 s | -14.2 / -15.1 / -14.1 | -1.3 dBTP | 47.0 %, 34.1 % | ✅ |
| 13 | 43.667 s | 5.167 s | -14.2 / -14.6 / -14.3 | -2.4 dBTP | 45.1 %, 30.1 % | ✅ |
| 14 | 48.167 s | 5.167 s | -14.3 / -14.4 / -14.4 | -2.3 dBTP | 47.5 %, 30.7 % | ✅ |
| 15 | 44.033 s | 4.067 s | -14.4 / -15.1 / -14.4 | -2.3 dBTP | 50.8 %, 30.5 % | ✅ |
| 16 | 40.333 s | 4.433 s | -14.0 / -14.0 / -14.0 | -2.1 dBTP | 46.0 %, 33.7 % | ✅ |
| 17 | 48.567 s | 3.933 s | -14.3 / -14.5 / -14.3 | -2.4 dBTP | 49.7 %, 31.3 % | ✅ |
| 18 | 62.967 s | 4.333 s | -14.0 / -14.5 / -14.0 | -2.2 dBTP | 50.3 %, 30.2 % | ✅ |
| 19 | 32.900 s | 4.767 s | -14.0 / -14.0 / -14.0 | -1.6 dBTP | 50.7 %, 30.4 % | ✅ |
| 20 | 54.967 s | 4.533 s | -14.0 / -14.0 / -14.0 | -2.1 dBTP | 50.2 %, 30.9 % | ✅ |
| 21 | 42.833 s | 4.733 s | -14.0 / -14.0 / -14.0 | -1.9 dBTP | 45.5 %, 34.1 % | ✅ |
| 22 | 39.733 s | 4.967 s | -13.9 / -14.0 / -14.0 | -2.1 dBTP | 50.7 %, 30.3 % | ✅ |
| 23 | 38.967 s | 4.333 s | -14.0 / -14.0 / -14.0 | -2.1 dBTP | 50.6 %, 30.1 % | ✅ |
| 24 | 54.100 s | 4.633 s | -14.0 / -14.0 / -14.0 | -1.9 dBTP | 50.6 %, 30.6 % | ✅ |
