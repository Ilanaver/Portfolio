# Bitácora

Una entrada por tarea o sesión de trabajo, la más nueva arriba. Fechas de Argentina.
El título de cada entrada es PÚBLICO (aparece en el portfolio en español); el cuerpo no.

---

## 06/12/2026 — Imagen en la tarjeta de los videos verticales y voz del video en español corregida

**Cambios**
- `config/proyectos_extra/imagenes/videos-faceless.png`: composición 16:10 de tres cuadros de los videos de ejemplo
  (sin metadatos) para la tarjeta del inicio, como el resto de los proyectos; la página del proyecto sigue mostrando
  el video. Texto alternativo en ES y EN.
- Descripción del video en español corregida (aviso de Ilán): la voz es generada, no grabada.

---

## 05/12/2026 — Video de ejemplo por idioma en la página de un proyecto

**Cambios**
- Campo `video` opcional en `PORTFOLIO.md` y en proyectos sin repo (`archivo`, `poster`, `archivo_en`,
  `poster_en`, `descripcion`, `descripcion_en`): el video de español en `/es/` y el de inglés en `/en/` (sin versión
  en inglés, `/en/` usa el de español). En los extras, los archivos van en `videos/`. En repos privados no se publica
  (aviso), porque no pasa por la aprobación por hash.
- `scripts/preparar_video.py` (local, con ffmpeg): recodifica a H.264 liviano para web (lado corto 720 px,
  `faststart`), saca todos los metadatos (incluido el comentario del editor y la etiqueta del encoder) y genera el
  póster en WebP. El Action no recodifica: `portfolio/videos.py` valida (caja `ftyp`, ≤ 8 MB), reprocesa el póster sin
  metadatos y copia a `public/proyectos/<slug>-<idioma>.mp4` solo si cambió. La limpieza de huérfanos cubre los MP4.
- Front: `VideoProyecto` (con `preload="none"`, póster y descripción como epígrafe) en el lugar de la portada de
  la página del proyecto; oculto en el CV impreso. Esquemas de entrada y salida con el video opcional.
- Videos de muestra (pedido y aprobación de Ilán, con el nombre del canal visible): español 2,4 MB y 45 s;
  inglés 1,7 MB y 31 s.
- Tests nuevos de video (validación, inglés de respaldo, sin reescrituras, limpieza, normalización): `pytest`
  146 OK. Probado en local con Chromium y los headers de producción: cada idioma reproduce su video, sin errores
  de la CSP.

---

## 05/12/2026 — Headers de seguridad en todo el sitio

**Cambios**
- Revisión de seguridad: HTTPS válido (TLS 1.3, HSTS, http → https), sin secretos en el historial, sin datos
  privados versionados, `npm audit` y `pip-audit` sin vulnerabilidades, escaneo de secretos y bloqueo de push
  activos en GitHub. Faltaban headers de seguridad.
- `vercel.json`: para todas las rutas, `Content-Security-Policy` (todo desde el propio dominio; `'unsafe-inline'`
  en scripts y estilos por la redirección de `/` y los estilos en línea; `frame-ancestors 'none'`,
  `object-src 'none'`, `form-action 'none'`), `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`,
  `Referrer-Policy: strict-origin-when-cross-origin` y `Permissions-Policy` sin cámara, micrófono, ubicación,
  pagos ni USB.
- Probado en local con Chromium y los headers aplicados: redirección por idioma, páginas de proyecto, 404,
  filtros y descarga del CV funcionan; ninguna violación de la CSP.

---

## 05/12/2026 — Simulador del Mundial: aciertos del pronóstico previo y durante el torneo

**Cambios**
- `config/proyectos_extra/simulador-mundial-2026.md` (pedido de Ilán): "Resultado" / "Outcome" con los aciertos del
  pronóstico previo al primer partido (11 de 12 ganadores de grupo, 5 de 8 cuartofinalistas, 3 de 4
  semifinalistas y la final exacta) y tres hitos fechados nuevos en ES y EN: fase de grupos (11/12 ganadores,
  orden exacto de 5 grupos, 19 de 24 clasificados directos), dieciseisavos con la versión del 30/06 (13 de 16,
  Noruega sobre Costa de Marfil, dos marcadores exactos) y semifinales (3 de 4, España sobre Francia).
- Conteos verificados con un script contra las salidas guardadas del proyecto (11/06 y 30/06) y los resultados
  publicados de cada fase.

---

## 05/12/2026 — Simulador del Mundial: la predicción previa contra el resultado real

**Cambios**
- `config/proyectos_extra/simulador-mundial-2026.md` (pedido de Ilán): "Resultado" / "Outcome" reescritos (743 y
  666 caracteres) con lo que el modelo proyectaba antes del primer partido y cómo terminó: la final real
  España–Argentina era su cuadro más probable, con España ganándole a Francia en semifinales; daba a Argentina
  51 a 49 en la final y ganó España 1-0 en el alargue. También que da para cada partido la probabilidad de cada
  resultado y el marcador más probable.
- Hito 2026-07-19 en ES y EN; `fecha_fin` y `ultima_actividad` pasan a 2026-07 (mes de la final).
- Datos verificados contra las salidas guardadas del proyecto (`probabilidades_mundial2026.csv` del 10/06 y el
  cuadro por defecto del 11/06) y contra los resultados publicados de semifinales y final.

---

## 05/12/2026 — Redirección de la dirección vieja corregida para todas las páginas

**Problema**
- Después del deploy, en la dirección `*.vercel.app` vieja solo redirigían los PDF del CV (308); `/` y las páginas
  (`/es/`, `/es/p/ibit/`) seguían respondiendo 200.

**Causa**
- La regla usaba `/:ruta*`, que no coincide con rutas que terminan en `/`. Todas las páginas del sitio terminan
  así (`trailingSlash: true`); los PDF no, por eso esos sí redirigían.

**Arreglo**
- `vercel.json`: `source` `/(.*)` y `destination` `https://ilan.averbuch.com.ar/$1`, con la misma condición de host.

---

## 05/12/2026 — El sitio pasa a ilan.averbuch.com.ar y la dirección vieja redirige

**Cambios**
- CNAME `ilan` cargado en el DNS del dominio familiar (con OK del titular). Vercel lo dio por bien configurado,
  pero no emitía el certificado (handshake TLS cortado con `curl` y OpenSSL después de más de 10 minutos, con HTTP
  respondiendo 200 y sin CAA que lo bloquee). Se pidió el certificado a mano por la API de Vercel
  (`cert_fKHkFOwrm7TYuJAgaGZn4QFx`, renovación automática) y `https://ilan.averbuch.com.ar/es/` pasó a 200.
- Push de `ce57f4c` (URL de producción nueva).
- `vercel.json`: redirección permanente (308) de todo pedido con host `portfolio-eight-blond-udezm8x9wj.vercel.app`
  a la misma ruta en `https://ilan.averbuch.com.ar`, para que los links ya compartidos sigan andando.

---

## 05/12/2026 — Dirección propia del sitio: ilan.averbuch.com.ar

**Cambios**
- Dominio `ilan.averbuch.com.ar` agregado al proyecto de Vercel (pedido de Ilán; gratis, subdominio del dominio
  familiar). Vercel lo da por verificado; falta el registro CNAME en el DNS del dominio.
- `URL_PRODUCCION` (`plugins/meta-comun.js`) pasa a `https://ilan.averbuch.com.ar`: canonical, hreflang, Open Graph
  y la URL del CV impreso. También el link de la demo en `PORTFOLIO.md`, el README y la URL en el `CLAUDE.md`
  global de Ilán. Build: canonical `https://ilan.averbuch.com.ar/es/`. `pytest`: 138 OK.

**Pendiente**
- CNAME en el DNS; después, push y redirección de la URL `*.vercel.app` vieja a la nueva.

---

## 05/12/2026 — Simulador del Mundial 2026 como proyecto sin repo

**Cambios**
- `config/proyectos_extra/simulador-mundial-2026.md` (aprobado por Ilán): proyecto local terminado (jun 2026),
  sin demo ni repo, con descripción, idea original, resultado e hitos en español e inglés. Fechas de los hitos según
  las fechas de los archivos (el proyecto no tiene historial de git).
- Imagen en `config/proyectos_extra/imagenes/`: composición 16:10 de dos gráficos del propio proyecto (probabilidad
  de ser campeón y curva de calibración), sin metadatos, aprobada por Ilán antes del commit.
- `config/etiquetas.yml`: NumPy, SciPy y matplotlib (datos).
- `pytest`: 138 OK. `validar_datos.py` OK.

---

## 05/12/2026 — Links externos en pestaña nueva, nombre del CV descargado y primer año de UCEMA

**Cambios**
- Links externos (GitHub, LinkedIn, demos / "Ver página", repos, links adicionales y la portada con link) con
  `target="_blank" rel="noopener noreferrer"` desde un helper único (`ENLACE_EXTERNO`), con aviso "se abre en una
  pestaña nueva" para lectores de pantalla. Los internos y el `mailto:` siguen en la misma ventana.
- UCEMA (`config/perfil.yml`): "Primer año aprobado · Promedio: 9,00" / "First year completed · GPA: 9.0/10".

**Problema**
- El CV se seguía guardando como `cv-es.pdf` / `cv-en.pdf` aunque el botón tenía `download` con el nombre nuevo.
  Reproducido en producción con Chromium (Playwright): nombre sugerido `cv-es.pdf` y `cv-en.pdf`.

**Causa**
- Vercel responde los PDF con `Content-Disposition: inline; filename="cv-es.pdf"`, y Chrome usa el nombre de ese
  header antes que el del atributo `download`.

**Arreglo**
- `vercel.json`: `Content-Disposition` propio para cada PDF (`inline; filename="CV-Ilan-Averbuch.pdf"` e
  `inline; filename="Ilan-Averbuch-CV.pdf"`): se sigue viendo en el navegador y se guarda con el nombre nuevo.
  Probado con un servidor local que imita los headers de Vercel: Chromium baja `CV-Ilan-Averbuch.pdf` e
  `Ilan-Averbuch-CV.pdf`. `pytest`: 138 OK.

**Pendiente**
- Confirmar en producción, después del push, que Vercel aplica el header nuevo.

---

## 03/12/2026 — LinkedIn en el encabezado y en el CV impreso

**Cambios**
- `config/perfil.yml` → `perfil.json`: `contacto.linkedin` con la URL de Ilán. El encabezado ya lo mostraba cuando
  existe (al lado del correo y de GitHub; en el CV impreso, con la URL visible).
- `chequear_links.py`: el HTTP 999 pasa a "no verificable", como 403/429. LinkedIn contesta así a los bots
  (probado: 999), y sin esto el chequeo semanal lo habría marcado como caído y abierto un issue. Test nuevo.
  `pytest`: 138 OK.

---

## 03/12/2026 — Capturas de tres proyectos publicadas y log del commit del bot sin nombres de archivos

**Cambios**
- Push del portfolio (`93b12de..decd0d5`) y de las fichas aprobadas de tres repos privados (descripción nueva,
  aclaración de herramienta privada, `tipo_demo: sitio`, capturas manuales con `imagen.aprobada`).
- Corrida manual 47223438162 en verde: commit del bot `43e28db` con las tres capturas en WebP (1200 y 600), los
  estudios nuevos y `tipo_demo`. Vercel lo desplegó (success). En producción: estudios en ES y EN, correo visible,
  descarga como `CV-Ilan-Averbuch.pdf` / `Ilan-Averbuch-CV.pdf`, sin sección de contacto al final, "View site"
  y portada con link en ibit, y la aclaración de herramienta privada en el scanner.

**Problema**
- El log de esa corrida listaba los WebP nuevos con su slug (`create mode … public/proyectos/<slug>-1200.webp`),
  incluidos los de proyectos privados. Los slugs ya son públicos (URLs del sitio y archivos del repo), pero §4.4
  pide que ningún log los nombre.

**Causa**
- `git commit` del paso "Commit y push" imprime la lista de archivos creados; esa salida no pasa por el filtro de
  redacción.

**Arreglo**
- `git commit -q` en `actualizar-datos.yml`. `actionlint` sin observaciones.

**Pendiente**
- URL de LinkedIn para `config/perfil.yml` (llegó el texto de ejemplo sin reemplazar).

---

## 03/12/2026 — Contacto en el encabezado, estudios del CV y botón "Ver página"

**Cambios**
- CV: el botón descarga `CV-Ilan-Averbuch.pdf` (ES) e `Ilan-Averbuch-CV.pdf` (EN); el nombre sale de i18n.
- Encabezado: el link de correo muestra la dirección. LinkedIn ya está soportado y aparece cuando
  `contacto.linkedin` tenga la URL (hoy está en `null`).
- Inicio: se quitó la sección Contacto del final (y su link en la navegación); Estudios pasa antes que
  "Problemas que resolví".
- Estudios (`config/perfil.yml`): suma el programa en Israel y la secundaria con la redacción y las fechas del CV
  de cada idioma. Los estudios aceptan fechas de solo año (`AAAA`); se muestran como en el CV: institución,
  título y período (un solo año si empieza y termina igual).
- Etiquetas: en escritorio los filtros van un grupo por renglón con el rótulo en columna fija; en la ficha, rótulo
  y primera línea alineados por la línea de base.
- `links.tipo_demo` (`demo` | `sitio`, opcional) en `PORTFOLIO.md`, plantilla, esquemas, parser y salida:
  con `sitio` el botón dice "Ver página" / "View site". En la página de un proyecto con link, la imagen de
  portada abre ese link.
- Tests nuevos (tipo_demo y estudios con solo año). `pytest`: 137 OK. Vista previa local en 1280 px y 375 px.

**Pendiente**
- Fichas y capturas nuevas de tres proyectos privados, preparadas sin push hasta la revisión de Ilán.

---

## 20/11/2026 — El botón de CV descarga el CV propio de Ilán en cada idioma

**Cambios**
- Con OK explícito de Ilán para publicarlos tal cual (incluidos foto y teléfono): sus CV en español e inglés en
  `config/cv/cv-es.pdf` y `config/cv/cv-en.pdf` (una página A4 cada uno).
- `generar_cv.py`, modo "CV propio": si están los dos PDF en `config/cv/`, no se genera nada; se copian byte a
  byte a `public/cv/` (sin tocar metadatos), se completa `cv_pdf` y se borra `huella.txt`. Pasa también con
  `--chequear`, que devuelve `regenerar=false`, así el workflow no instala Node ni Chromium para el CV. Con un solo
  idioma presente, avisa y sigue generando el CV como antes.
- Tests: copia idéntica y perfil completo, sin reescritura si no cambió, CV incompleto ignorado y `--chequear`.
  `pytest`: 134 OK. Verificado en local: los dos PDF de `public/cv/` son idénticos a los originales.

---

## 20/11/2026 — Cierre de la Fase 3: seis proyectos publicados y regla global del portfolio

**Cambios**
- Paso 47: la sección "Portfolio y bitácora" (aprobada por Ilán) quedó al final de su `CLAUDE.md` global. Los hitos
  normales se agregan solos y se avisan en el resumen; los arreglos se proponen antes de commitearlos; los
  cambios de visibilidad, bitácora, captura automática y aprobación de capturas necesitan su OK.
- Paso 48: limpieza de `.revision/` (material de los checkpoints y borradores ya publicados; local, fuera de git).
  El workflow opcional de `repository_dispatch` (§4.7) no se agregó: Ilán no lo pidió y el cron de 6 h alcanza.
- Estado final: 6 proyectos en el sitio. Cuatro activos desde sus repos (Scanner DCA, ibit, Rivot y este
  portfolio), Money Minds terminado (con captura manual) y videos verticales como proyecto sin repo. Quedaron
  afuera por decisión de Ilán los TPs, los sitios de práctica, cuatro repos más y las automatizaciones de Make.com.

**Pendiente**
- Nada del plan. Mantenimiento: renovar el token antes del 2027-11-16 (avisa un issue 14 días antes).

---

## 20/11/2026 — Proyectos terminados muestran su fecha de fin como última actividad

**Cambios**
- `generar_datos.py`: `ultima_actividad_de()`. Si el proyecto está `terminado` y tiene `fecha_fin`, su
  `ultima_actividad` es el mes de `fecha_fin`; si no, sigue siendo el mes del último push (o el valor a mano en
  los proyectos sin repo). Decisión de Ilán: editar la ficha de un proyecto viejo no tiene que hacerlo parecer
  reciente (Money Minds figuraba nov 2026 y terminó en abr 2025).
- Tests: el proyecto terminado de prueba pasa de 2026-11 a 2025-09 (su `fecha_fin`); el activo sigue el push.
  `pytest`: 130 OK.
- Paso 46 cerrado: Ilán deja afuera las automatizaciones de Make.com (la de Rivot ya está en su ficha; el resto
  son flujos personales). Se borró el borrador local.

---

## 20/11/2026 — Money Minds y videos verticales publicados en el sitio

**Cambios**
- Ilán corrigió la visibilidad de los dos repos de Money Minds (frontend público, backend privado). Push de
  `74918ff` (`96b52fa..74918ff`).
- Corrida del push 44742670718 en verde: commit del bot `1bf965a` "datos: actualización automática (6 proyectos)"
  con los WebP de Money Minds (1200 y 600), su huella de captura manual, los 6 proyectos y el CV regenerado. Sin
  advertencias ni issues; el log no tiene nombres privados. Vercel desplegó `1bf965a` (success).
- Corrida manual 44742841464: sin cambios, sin commit ni deploy.
- Producción: `/es/p/money-minds/` y `/en/p/money-minds/` 200 con la captura WebP, el alt en cada idioma y el link a
  su repo; `/es/p/videos-faceless/` y `/en/p/videos-faceless/` 200 con placeholder; las dos tarjetas en el inicio.

**Pendiente**
- "Última actividad" de Money Minds sale nov 2026 (sale del último push, que fue el del `PORTFOLIO.md`), aunque el
  proyecto terminó en abr 2025. Para decidir con Ilán.
- Paso 46: el extra de las automatizaciones de Make.com (faltan los datos). Esta entrada sube en el próximo push.

---

## 20/11/2026 — Ficha de Money Minds en su repo y proyecto sin repo de videos verticales

**Cambios**
- Money Minds (aprobado por Ilán): `PORTFOLIO.md` y `docs/portfolio/captura.png` pusheados a su repo (sin bitácora
  nueva). La captura es una composición 16:10 de tres pantallas de celular con datos de prueba, sin barras de
  estado ni de navegación y sin metadatos.
- `config/etiquetas.yml`: Render (infra), YouTube Data API (automatización), Claude Code, faster-whisper,
  edge-tts y Kokoro (IA) y FFmpeg (sin categoría).
- `config/proyectos_extra/videos-faceless.md` (aprobado por Ilán): activo, sin demo, sin link ni nombre del canal,
  con placeholder.
- Corrida en seco contra la API real: 6 proyectos; el extra y sus etiquetas validan sin avisos.

**Problema**
- En la corrida en seco, el repo de Money Minds figura como privado (clave `priv-…`) y su captura no se publica
  (`imagen_sin_aprobar`); el repo del backend sigue público.

**Pendiente**
- Decisión de Ilán sobre la visibilidad de los dos repos antes del push de este commit.

---

## 19/11/2026 — Primeros tres proyectos leídos de sus repos y semilla eliminada

**Cambios**
- Paso 43 (aprobado por Ilán): `PORTFOLIO.md` en los tres repos privados de la Fase 1, con los textos ya
  publicados y la "Original idea" en inglés del proyecto que no la tenía. Push a cada repo; en el que tiene
  bitácora, entrada en su formato propio (sin migrarlo); en los otros dos no se creó bitácora. Su `tests` quedó
  en verde y no se disparó ningún otro workflow (uno de ellos se redesplegó en Vercel, sin cambios).
- Corrida manual 44624109375 en verde: el Action leyó los tres archivos sin advertencias ni issues; el log no
  tiene ningún nombre privado ni clave. Commit del bot `9e47e54`: solo cambian la "Original idea" en inglés
  nueva y `ultima_actividad` de dos proyectos (2026-09/10 → 2026-11, porque sale del último push y el último
  push fue el del `PORTFOLIO.md`), que reordena los activos.
- Paso 44 del plan: borrados `config/proyectos_semilla.json`, `leer_semilla`, `sumar_semilla` y su uso en
  `generar_datos.py`. Los tests de `salida.py` usan ahora `scripts/tests/fixtures/proyectos_publicados.json`
  (los mismos tres proyectos, públicos y válidos); el test integral ya no espera proyectos de la semilla.
- Corrida en seco contra la API real sin semilla: `proyectos.json` sale idéntico byte a byte al publicado.
  `pytest`: 128 OK. `validar_datos.py` OK.

---

## 18/11/2026 — Checkpoint 2 aprobado y hito de la actualización automática

**Cambios**
- Ilán aprobó el checkpoint 2: llegaron los 4 mensajes de Telegram (advertencias, falla y los dos resueltos) y
  los textos del `PORTFOLIO.md` del portfolio.
- `PORTFOLIO.md`: hito del 18/11 en `## Hitos` y `## Milestones` sobre la actualización automática (sincronización
  cada 6 h con GitHub Actions, capturas con Playwright, CV en PDF y avisos por Telegram e issues).
- CV de 2 páginas: decisión de Ilán, no se toca el diseño ni la paginación (va a subir su propio CV más adelante).

---

## 18/11/2026 — Pruebas de la Fase 2 en GitHub: datos, capturas, CV, alertas y links

**Cambios**
- Paso 41: Ilán cargó `GH_TOKEN_LECTURA`, `TELEGRAM_TOKEN_ALERTAS`, `TELEGRAM_CHAT_ALERTAS` y la variable
  `TOKEN_VENCE` (2027-11-16).
- Paso 42, en orden:
  1. Datos + captura + PDF: lo hizo la corrida del push 44311588368 (la demo del portfolio era nueva, así que
     tocaba captura): commit del bot `d4c592b` con la captura del portfolio en ES y EN, los 2 PDF y `cv_pdf`;
     Vercel lo desplegó (success). Un push posterior de la bitácora generó `2ea4c89` (títulos + PDF), también
     desplegado.
  2. Corrida manual con `capturas: si` (44312350705): "captura sin cambio visible", `regenerar=false`, sin
     commit ni deploy.
  3. `falla_repo` (44312525565): el proyecto quedó igual, issue #1 "Advertencias en los datos" + Telegram (sin
     `::warning` de envío). Hoy el único repo con `PORTFOLIO.md` es público, así que la redacción de privados
     en vivo queda para la Fase 3 (en tests sí está cubierta).
  4. `falla_total` (44312657049): job en rojo en "Generar datos", sin commit, issue #2 "Falló la actualización
     del portfolio" + Telegram.
  5. Corrida normal (44312810211): #1 y #2 cerrados solos ("Sin pendientes…" / "Resuelto en la corrida…") +
     Telegram de resuelto.
  6. `chequear-links` (44312954961): 4 links, ninguno caído ni no verificable; sin issue.
- Producción: `/es/`, `/en/`, `/es/p/portfolio/` y `/en/p/portfolio/` 200 con la ficha, la captura (WebP
  ES/EN 200, Open Graph con la captura) y la bitácora con ancla; `/cv/cv-es.pdf` y `/cv/cv-en.pdf` 200
  `application/pdf` y el botón apunta al PDF de cada idioma. Los 3 workflows quedan activos.

**Pendiente**
- Checkpoint 2: OK de Ilán, textos del `PORTFOLIO.md` del portfolio, confirmar que llegaron los mensajes de
  Telegram y decidir el CV de 2 páginas. Esta entrada sube en el próximo push.

---

## 18/11/2026 — Primera corrida automática publicada y test aislado del resumen de Actions

**Cambios**
- Corrida 44311588368 de `actualizar-datos` (push de `c5eb67c`) en verde en 1 min: leyó los repos con el token
  fine-grained, sacó la captura del propio portfolio (dos imágenes: ES y EN), generó el CV en PDF y el bot
  commiteó `d4c592b` "datos: actualización automática (4 proyectos)". Alertas: sin issues (`sin_cambios` en
  falla, datos y token); keepalive sin advertencias.

**Problema**
- `verificar` (run 44311588422) falló: `test_probar_falla_total_no_escribe` esperaba "Falla total" en el log y
  lo encontró vacío. En local pasaba.

**Causa**
- En Actions existe `GITHUB_STEP_SUMMARY`: `escribir_resumen()` escribe en ese archivo y no en la salida.

**Arreglo**
- Fixture `autouse` en `test_generar_datos.py` que quita `GITHUB_STEP_SUMMARY`. Probado en local con la
  variable definida: 129 OK.

**Pendiente**
- El CV generado en el runner ocupa 2 páginas (la segunda solo con el tercer problema resuelto); en Windows con 3
  proyectos entraba en 1. Para decidir en el checkpoint 2.

---

## 18/11/2026 — Workflow de actualización corregido: ruta temporal fuera del contexto del job

**Problema**
- Primer push de la Fase 2 (`a20a8db..f1d7fa8`): `actualizar-datos` falló en 0 s, sin jobs (run 44311305393),
  con "Invalid workflow file: (Line: 46, Col: 15): Unrecognized named-value: 'runner'".

**Causa**
- `env: ESTADO: ${{ runner.temp }}/estado.json` a nivel de job: el contexto `runner` solo existe dentro de los
  pasos. La simulación local corría los scripts, no el YAML, así que no lo detectó.

**Arreglo**
- Un paso inicial escribe `ESTADO=$RUNNER_TEMP/estado.json` en `$GITHUB_ENV`. Los tres workflows pasan
  `actionlint` sin observaciones (se usa local, no queda en `requirements`).

---

## 17/11/2026 — Nombres de repos privados quitados del código antes de publicarlo

**Problema**
- Revisión previa al push de los pasos 21–40: comentarios y tests nombraban repos privados y proyectos locales
  como ejemplos (docstring de `bitacora.py`, un comentario de `identidad.py` y dos tests).

**Causa**
- Se usaron los repos reales del plan como ejemplos de los formatos de bitácora y de slugs.

**Arreglo**
- Reemplazados por ejemplos genéricos y reescrito el historial local `7bed018..HEAD` (`git filter-branch
  --tree-filter`), sin push de por medio: ningún commit de la Fase 2 contiene esos nombres (verificado sobre los
  archivos y sobre el diff de todo el rango). Respaldo del historial anterior en un bundle fuera del repo.
- `pytest`: 129 OK.

---

## 17/11/2026 — Ficha bilingüe del propio portfolio

**Cambios**
- Paso 40: `PORTFOLIO.md` en la raíz: `visible: true`, `mostrar_bitacora: true` (publica fecha + título de las
  10 entradas más nuevas de esta bitácora, solo en `/es/`), slug `portfolio`, `links.demo` = el propio sitio
  (repo público → captura automática; el inicio redirige por idioma, así que salen dos capturas, ES y EN),
  descripción, idea original, resultado y dos hitos (uno de tipo arreglo) en los dos idiomas.
- Valida sin advertencias y el proyecto armado pasa el esquema de salida. Títulos de bitácora revisados: ninguno
  tiene nombres de terceros, montos, URLs ni secretos.
- `actualizar-datos.yml`: también corre con push a `PORTFOLIO.md` y `BITACORA.md`.

**Pendiente**
- Textos de la ficha (descripción, idea, resultado, hitos) para que Ilán los apruebe en el checkpoint 2. Se
  publica recién cuando el Action lea este archivo de la rama `main` en GitHub (después del push).

---

## 17/11/2026 — Workflow de actualización automática con commit solo si cambió algo

**Cambios**
- Paso 39: `.github/workflows/actualizar-datos.yml`. Disparadores: cron `23 */6 * * *`, `workflow_dispatch`
  (inputs `probar_alertas`: no/falla_total/falla_repo y `capturas`: no/si, entre comillas para que YAML no los
  lea como booleanos), push a `config/**`, `scripts/**` y `plantillas/**` en `main`, y `repository_dispatch`
  `proyecto-actualizado`. `permissions: contents/issues/actions: write`; `concurrency` sin cancelar.
- Pasos: Python 3.12 → `generar_datos.py` (inputs pasados por variables de entorno, no interpolados en el
  script) → `generar_cv.py --chequear` → Node 24 + `npm ci` + `generar_cv.py` solo si cambió la huella →
  commit como `github-actions[bot]` "datos: actualización automática (N proyectos)" solo si `git status
  --porcelain` de `src/datos/`, `public/proyectos/` y `public/cv/` no está vacío (si el push choca, `pull
  --rebase` y reintento) → alertas (`if: always()`, con el resultado de cada paso) → keepalive con
  `PUT …/workflows/<archivo>/enable` para los dos workflows programados.
- Chromium se instala solo cuando la corrida lo necesita: `capturas_auto.abrir_navegador()` lo descarga si no
  está (con `--with-deps` en Linux) y reintenta.
- Simulación local de la secuencia en un clon temporal, dos veces: la primera commitea los 2 PDF, `huella.txt` y
  `cv_pdf` en `perfil.json`; la segunda termina en "Sin cambios en los datos: no hay commit ni deploy".

**Problema**
- En la simulación, el paso de commit falló con `fatal: pathspec 'public/proyectos' did not match any files`.

**Causa**
- `git add` con una ruta que todavía no existe (sin capturas, `public/proyectos/` no se crea) corta el comando
  entero.

**Arreglo**
- `git add` por carpeta, solo para las que existen.

---

## 17/11/2026 — Verificación automática en cada push y PR

**Cambios**
- Paso 38: `.github/workflows/verificar.yml` (push y PR; `contents: read`; cancela corridas viejas de la misma
  rama): Python 3.12 con caché de pip, `requirements-dev.txt`, Chromium de Playwright (para que los tests de
  capturas corran y no se salteen), `pytest`, `validar_datos.py`, Node 24 con caché de npm, `npm ci` y
  `npm run build`.
- Los mismos pasos en local: `pytest` 129 OK, `validar_datos.py` OK, build con 2 inicios y 6 páginas de proyecto.

---

## 17/11/2026 — Auditoría local de repos, claves opacas y aprobación de capturas

**Cambios**
- Paso 37: `scripts/auditar_repos.py` (solo local, usa `gh`; avisa en la salida que nombra privados). Tabla clave
  opaca → repo con visibilidad, si tiene `PORTFOLIO.md`, si valida (con el detalle), si es visible, inglés
  faltante, slug, `captura_auto`, bitácora y estado de la captura manual (pública, aprobada, SIN APROBAR o
  CAMBIÓ con los dos hashes). Proyectos extra con validación y aviso de desactualizado.
- `--hash-imagen <repo>`: descarga la captura a una carpeta temporal, muestra tipo real y tamaño y da el hash de
  12 caracteres para `imagen.aprobada`, con el recordatorio de revisarla antes.
- Corrida real: 37 repos, ninguno con `PORTFOLIO.md` todavía. Tests con `gh` simulado. `pytest`: 129 OK.

---

## 17/11/2026 — Chequeo semanal de links caídos

**Cambios**
- Paso 36: `scripts/chequear_links.py` y `.github/workflows/chequear-links.yml` (lunes 12:41 UTC +
  `workflow_dispatch`; `contents: read`, `issues: write`; sin token de lectura).
- Revisa demo, repo y otros links de cada proyecto y GitHub/LinkedIn del perfil, desde el JSON publicado. GET
  con timeout de 15 s; 2 reintentos ante error de red, timeout o 5xx; 4xx no se reintenta; 403/429 van a una
  lista aparte de "no verificables" que no abre el issue.
- Issue `Links caídos` (`alerta-links`) con la misma lógica de lista que las advertencias (se edita solo si
  cambia, se cierra cuando todo responde) + Telegram. Públicos con su URL; privados solo como
  `priv-… — link_caido (link demo — HTTP 404)`, y sus textos se registran en el filtro de redacción.
- Tests con sesión HTTP simulada. Corrida local real (`--sin-issues`): 2 links, ninguno caído. `pytest`: 124 OK.

---

## 17/11/2026 — CV en PDF generado con la hoja de impresión del sitio

**Cambios**
- Paso 35: `scripts/generar_cv.py`. Huella SHA-256 de `src/**`, `es/`, `en/`, `index.html`, `plugins/**` y
  `package-lock.json` (sin `src/datos/huellas.json`; finales de línea normalizados a LF). Si coincide con
  `public/cv/huella.txt` y los dos PDF existen, no hace nada. Modo `--chequear` que escribe
  `regenerar=true|false` en `GITHUB_OUTPUT` para que el workflow instale Node solo cuando hace falta.
- Si cambió: `npm run build`, servidor HTTP local sobre `dist/`, Playwright abre `/es/` y `/en/` (espera red
  quieta y fuentes) y genera los PDF A4 con el tamaño de página del CSS; se escriben a `.tmp` y recién al
  final reemplazan a los publicados; `cv_pdf` en `perfil.json`; la huella se calcula después de tocar el perfil
  para que la corrida siguiente no regenere otra vez.
- Si falla: se borran los temporales, quedan los PDF anteriores, `::warning::` y advertencia `cv_pdf_fallido`
  en el estado (va al issue de advertencias); sale con 0.
- El botón "Descargar CV" ya bajaba el PDF cuando existe `cv_pdf` (con impresión como respaldo) desde el paso 8.
- Prueba local en una carpeta temporal: build + 2 PDF en ~11 s, 1 página A4 cada uno, mismo contenido que el
  CV impreso; la segunda verificación da `regenerar=false`. Tests de huella, decisión y falla. `pytest`: 120 OK.

---

## 17/11/2026 — Alertas por issue y por Telegram con el mismo texto

**Cambios**
- Paso 34: `scripts/portfolio/alertas.py`, `scripts/portfolio/telegram.py` y la entrada
  `scripts/enviar_alertas.py` (paso final del workflow, `if: always()`).
- Issues con etiqueta propia (se crea si falta), uno abierto por tipo: `alerta-actualizacion` (abre o comenta
  "Volvió a fallar" con la corrida y el paso que falló; se cierra solo con "Resuelto en la corrida X"),
  `alerta-datos` (lista ordenada de advertencias; se edita solo si cambia, comparando una huella oculta en el
  cuerpo; se cierra cuando no hay advertencias), `alerta-token` (≤ 14 días; título con la fecha; pasos de
  renovación; se cierra con una fecha > 14 días). La misma lógica de lista sirve para `alerta-links`.
- Telegram solo cuando un issue se abre, cambia, vuelve a fallar o se resuelve. Si falta configurarlo o falla
  el envío: `::warning::` sin token ni chat, y el job no falla. Todo título, cuerpo, comentario y mensaje pasa
  por el filtro de redacción.
- Tests con la API de issues y Telegram simuladas, incluido un repo privado registrado que no aparece en ningún
  issue, comentario ni mensaje. `pytest`: 116 OK.

---

## 17/11/2026 — Generador de datos de punta a punta y perfil desde YAML

**Cambios**
- Paso 33: `scripts/generar_datos.py` (entrada del Action). Lista de repos → claves opacas → registro de todos
  los nombres privados en el filtro de redacción → cada repo con `PORTFOLIO.md` y cada extra en su propio `try`
  (archivo, bitácora, captura manual) → capturas automáticas → simulacros → versión anterior por proyecto,
  umbral de la mitad, choques de slugs, semilla, orden → validación contra el esquema de salida → escritura.
  Falla de la lista, lista vacía, salida inválida o simulacro `falla_total` → código 1 sin escribir nada.
- Opciones `--evento`, `--capturas si|no`, `--probar-alertas no|falla_total|falla_repo` y `--estado` (JSON para
  las alertas). Capturas: todas si `capturas: si` o en la corrida programada de las 09 UTC (acepta hasta las
  10:59 por atrasos del cron); en el resto, solo los proyectos cuya demo cambió. La falla simulada elige un
  privado (para probar la redacción) y no cuenta para el umbral de la mitad.
- Advertencias al issue solo de los tipos de §4.5; inglés faltante, etiquetas fuera del catálogo y bitácora sin
  títulos van solo al resumen (`GITHUB_STEP_SUMMARY`). Todo sale por `imprimir()` / `REDACTOR`.
- `config/perfil.yml` + `scripts/portfolio/perfil.py` → `perfil.json` (sale idéntico al de la Fase 1);
  `cv_pdf` se completa solo cuando existen los dos PDF. `src/datos/huellas.json` vacío commiteado para que la
  primera corrida no genere un commit solo por crearlo.
- `test_generar_datos.py` con una API simulada (público completo, privado válido, privado con bitácora ilegible,
  privado sin archivo): salida, orden, sin cambios en la segunda corrida (archivos sin tocar), versión anterior
  ante falla, simulacros, lista vacía, token inválido, extras; ningún nombre privado en log, resumen ni estado.
- Corrida en seco contra la API real (credencial de `gh`, salida a una carpeta temporal): 37 repos leídos,
  ningún `PORTFOLIO.md` todavía → los 3 de la semilla; `proyectos.json` sale idéntico byte a byte al publicado.
- `pytest`: 109 OK.

**Pendiente**
- Prueba con el token fine-grained de Ilán (paso 41): confirma que lee `PORTFOLIO.md` de privados por GraphQL y
  que la API manda el vencimiento.

---

## 17/11/2026 — Armado de proyectos.json con versión anterior por proyecto y escritura estable

**Cambios**
- Paso 32: `scripts/portfolio/salida.py`. Armado campo por campo (lista blanca del esquema de salida: nada de
  `visible`, `captura_auto` ni `aprobada`); link al repo solo si es `auto` y público; etiquetas normalizadas.
- §4.3: falla de un proyecto → su última versión publicada, buscada por clave opaca (si no tenía, no entra), con
  advertencia por tipo; más de la mitad de los intentados con falla → `ErrorFallaTotal` (exactamente la mitad no).
- Choques de slugs (actuales y anteriores): vuelve a su versión anterior el proyecto que introdujo el choque
  (nuevo o con slugs cambiados); si no tenía versión, sale.
- Semilla: los 3 proyectos de la Fase 1 pasan a `config/proyectos_semilla.json` (transitorio, se borra en el paso
  44); se suman solo si ningún repo publicó su clave ni su slug.
- Orden: destacados, activos, `ultima_actividad` descendente, desempate por slug. Escritura con claves
  ordenadas, sangría 2, LF y sin fecha; si el contenido no cambió, el archivo no se toca. Limpieza de WebP
  huérfanos en `public/proyectos/`. Huellas de capturas manuales en `src/datos/huellas.json`.
- `src/datos/proyectos.json` reescrito con ese formato: mismo contenido (verificado), solo cambia la sangría,
  para que la primera corrida del bot no traiga un diff de formato.
- Tests: esquema, privado, falla con y sin versión anterior, umbral de la mitad, choques, semilla, orden,
  escritura idéntica byte a byte y limpieza de imágenes. `validar_datos.py` OK. `pytest`: 100 OK.

---

## 17/11/2026 — Lectura de proyectos sin repo

**Cambios**
- Paso 31: `scripts/portfolio/proyectos_extra.py`. Lee `config/proyectos_extra/*.md` (la carpeta puede no
  existir) con el mismo parser que `PORTFOLIO.md` y el esquema `proyecto_extra`; clave `extra-<slug>`; el nombre
  del archivo tiene que coincidir con el slug (clave estable); la captura manual se lee solo de `imagenes/`
  (se rechaza `..` que salga de la carpeta); `esta_desactualizado()` para el aviso de `auditar_repos.py`
  (activo con `ultima_actividad` de hace más de 6 meses).
- Fixtures: un proyecto extra inventado con imagen y uno con el nombre de archivo equivocado. `pytest`: 89 OK.

---

## 17/11/2026 — Capturas automáticas con Playwright y comparación de píxeles calibrada

**Cambios**
- Paso 30: `config/capturas.yml` (ventana 1280×800, escala 1, red quieta + 2 s, tope 30 s, `es-AR`/`en-US`,
  comparación a 320 px en grises, diferencia > 24 niveles en más del 1,5 %, hora de la corrida diaria) y
  `scripts/portfolio/capturas_auto.py`: dos capturas por proyecto (locale + `Accept-Language`, tema claro,
  animaciones desactivadas); HTTP ≥ 400, redirección a otro dominio (se ignora `www.`), tope o error del
  navegador → `ErrorCaptura` por motivo, sin la URL; una sola imagen si ES y EN no se ven distintas; solo se
  reescribe la variante que cambió de forma visible contra el WebP publicado; mismo WebP sin metadatos.
- Tests contra páginas locales servidas por un servidor HTTP del test: fija → sin cambio (y sin escribir), cambio
  chico invisible → sin cambio, cambio visible → reemplazo, bilingüe → dos imágenes, HTTP 500 y redirección
  afuera → error sin archivos, sitio caído → error por tipo. Chromium de Playwright instalado en local.
- Calibración con 3 páginas reales públicas (inicio del portfolio, una página de proyecto y la demo pública de
  Proyecto_BD): ruido entre dos capturas iguales 0,000 %; captura nueva contra el WebP publicado 0,000 %;
  inicio del portfolio ES vs EN 6,9 % (→ dos imágenes); página de proyecto en un solo idioma 0,000 %; en las
  páginas locales, cambio de un dígito 0,002 % y rediseño 99 %. Los umbrales del plan quedan como están.
- `pytest`: 83 OK.

**Pendiente**
- Si una demo con contenido en vivo (precios, relojes) supera el 1,5 % cada día, se ajusta en `capturas.yml`.

---

## 17/11/2026 — Capturas manuales: aprobación por hash, sin metadatos y en WebP

**Cambios**
- Paso 29: `scripts/portfolio/imagenes.py`. Tipo real por los bytes iniciales (PNG, JPEG, WebP; la extensión no
  cuenta), ≤ 5 MB, ancho ≥ 800 px, orientación EXIF aplicada. En privados solo se procesa si `aprobada` ==
  primeros 12 del SHA-256 del archivo; si no, `imagen_sin_aprobar` y no se escribe nada.
- Metadatos: se copian solo los píxeles a una imagen nueva (sin EXIF, GPS, ICC ni XMP) y se guarda WebP
  (calidad 82) en 1200 y 600 px de ancho, sin agrandar las que miden entre 800 y 1200. Helpers compartidos con
  las capturas automáticas (variantes por idioma `<slug>-es-…`/`-en-…`).
- Sin reproceso si la huella del origen coincide con la anterior y los WebP existen (la huella se guardará en
  `src/datos/huellas.json`, paso 32).
- Tests: tipo real, >5 MB, angosta, privado sin aprobar / con hash viejo / aprobado, EXIF con GPS eliminado,
  sin reescritura si no cambió, salida idéntica byte a byte. `pytest`: 77 OK.

---

## 17/11/2026 — Cliente de la API de GitHub con reintentos y errores sin URLs

**Cambios**
- Paso 28: `scripts/portfolio/api_github.py`. GraphQL paginado (50 por página) con `id`, nombre, privado,
  archivado, `createdAt`, `pushedAt`, `url`, dueño y el texto de `HEAD:PORTFOLIO.md`; REST genérico (lo usarán
  alertas y keepalive) y `leer_archivo` en crudo para bitácoras y capturas manuales.
- Reintentos (3, espera 2/4/8 s o la de `Retry-After`, tope 60 s) ante 5xx, 429, límite de uso (403 con
  `x-ratelimit-remaining: 0` o límite secundario), timeout y errores de red. 401/404 no se reintentan.
- Errores como `ErrorGitHub(tipo, código)` (`token_invalido`, `no_encontrado`, `timeout`, `error_graphql`, …),
  lanzados `from None`: ni el mensaje ni la cadena de excepciones llevan la URL. Errores de GraphQL = falla.
- Vencimiento del token desde `github-authentication-token-expiration` (→ `AAAA-MM-DD`).
- Tests con sesión simulada (sin red). La consulta GraphQL se probó contra la API real con `gh` (solo
  conteos): 37 repos en una página, ninguno con `PORTFOLIO.md` todavía. `pytest`: 67 OK.

---

## 17/11/2026 — Claves opacas y filtro de redacción de logs, issues y mensajes

**Cambios**
- Paso 27: `scripts/portfolio/identidad.py`. Clave opaca = prefijo + 8 hex de `sha256(id de nodo)`:
  `priv-` en privados, `pub-` en públicos y `extra-<slug>` en proyectos sin repo. Se verificó con `gh` que la
  fórmula reproduce las 3 claves publicadas en la Fase 1 y que los 37 repos dan 37 claves distintas.
- Decisión sobre `pub-` (pendiente del paso 4): mismo cálculo que en privados, porque el id de nodo no cambia si
  el repo se renombra; así la versión anterior de un proyecto (§4.3) se encuentra aunque cambie nombre o slug.
- `Redactor`: reemplaza (sin distinguir mayúsculas, los textos más largos primero) nombre del repo privado,
  `dueño/repo`, slug, slugs anteriores, nombre ES/EN y URL de demo por la clave; tapa siempre tokens con forma
  de PAT de GitHub, token de bot de Telegram y encabezados `Authorization`. `imprimir()` y un gancho de
  excepciones que imprime los tracebacks no previstos ya redactados.
- Tests con un repo privado de prueba, incluido un traceback real en un subproceso. `pytest`: 58 OK.

---

## 17/11/2026 — Catálogo de etiquetas y normalización de tecnologías

**Cambios**
- Paso 26: `config/etiquetas.yml` con 43 etiquetas (las 19 publicadas hoy más el stack de los repos de §7.1:
  C#, SQL, Next.js, Node.js, Neon, Playwright, etc.), cada una con categoría y alias. `categoria: null` =
  conocida pero sin categoría (Google Calendar y pytest, como hoy en el sitio).
- `scripts/portfolio/etiquetas.py`: comparación sin mayúsculas ni espacios repetidos, sin repetidos por nombre
  canónico; fuera del catálogo → tal cual y sin categoría, y se devuelve aparte para la advertencia. El catálogo
  falla si un alias se repite o una categoría no existe.
- Test de que las 19 etiquetas publicadas hoy salen idénticas al normalizarlas. `pytest`: 51 OK.

---

## 17/11/2026 — Parser de bitácoras que solo lee fecha y título

**Cambios**
- Paso 25: `scripts/portfolio/bitacora.py`. Solo mira encabezados `##`/`###` (fuera de bloques de código) que
  empiezan con fecha válida: formato único `DD/MM/AAAA — Título`, A `DD/MM/AAAA (día)` (sin título → no se
  publica), B `AAAA-MM-DD — Título` y C `### AAAA-MM-DD — Título`. Al título solo se le quita el formato
  Markdown y se recorta a 100 caracteres. Más nuevas primero, hasta `max_entradas`. Bitácora sin títulos →
  advertencia `bitacora_sin_titulos`.
- Fixtures inventados de los 4 formatos con marcas `CUERPO_*`, un token falso, una URL y un monto en el cuerpo;
  test de que nada de eso aparece en la salida. `pytest`: 46 OK.

---

## 17/11/2026 — Plantillas bilingües de PORTFOLIO.md y BITACORA.md

**Cambios**
- Paso 24: `plantillas/PORTFOLIO.md` con los comentarios de §2.3 (`visible: false`, `mostrar_bitacora: false`,
  `slugs_anteriores: []`, `captura_auto` comentado con la regla de privados, `imagen` comentada con el aviso de
  aprobación por hash) y las secciones en inglés incluidas y vacías. `plantillas/BITACORA.md` en formato único.
- `test_plantillas.py`: el template completado valida con los defaults seguros; sin completar también parsea; el
  template de bitácora no produce entradas.

---

## 17/11/2026 — Lectura y validación del archivo estándar PORTFOLIO.md

**Cambios**
- Paso 23: `scripts/portfolio/archivo_estandar.py`. Frontmatter YAML con un cargador que deja las fechas como
  texto; validación contra `esquema_portfolio.json`; secciones `## Idea original`/`## Original idea`,
  `## Resultado`/`## Outcome`, `## Hitos`/`## Milestones` (cualquier otra se ignora); hitos
  `- AAAA-MM-DD — texto` con marca `[arreglo]`/`[fix]`, más nuevos primero; comentarios HTML fuera.
- Defaults: `slug` desde el nombre del repo (minúsculas, lo que no sea `[a-z0-9]` → guion), `fecha_inicio` =
  `createdAt`, `nombre_en` = `nombre`; repo privado → `links.repo` null y `captura_auto` false salvo valor
  explícito.
- Inglés faltante = advertencia por tipo (`falta_ingles:descripcion_en`, etc.), sin texto del repo. Errores con
  tipo `no_valida` y detalle aparte (el detalle solo se muestra en local o en repos públicos).
- Tests: válido completo, sin inglés, privado, los 7 inválidos del plan y 5 más (sin frontmatter, sin cierre,
  fecha imposible, sin idea original, YAML roto). `pytest`: 34 OK.

---

## 17/11/2026 — Esquema del archivo estándar PORTFOLIO.md y de proyectos sin repo

**Cambios**
- Paso 22: `config/esquema_portfolio.json` (JSON Schema 2020-12) con dos definiciones: `portfolio_repo` y
  `proyecto_extra`. `additionalProperties: false` en todo (un campo mal escrito es error, no se ignora). Campos
  `_en` opcionales, `captura_auto`, `imagen.*` opcional (`aprobada` = 12 hex), `slugs_anteriores`, `bitacora.*`;
  `terminado` exige `fecha_fin` y `activo` la prohíbe; rutas relativas sin `/` inicial ni `..`.
- Proyectos sin repo (§2.5): `slug`, `fecha_inicio` y `ultima_actividad` obligatorios, `links.repo` solo `null`,
  `mostrar_bitacora` solo `false`, sin `bitacora` y con la imagen dentro de `imagenes/`.
- Las reglas que dependen del contexto (privado/público, slug actual dentro de `slugs_anteriores`, `aprobada`
  obligatoria en privados) quedan para `archivo_estandar.py`.
- `test_esquema_portfolio.py`: 2 válidos y 17 inválidos. `pytest`: 20 OK.

---

## 17/11/2026 — Arranque de la Fase 2: paquete de scripts y pytest

**Cambios**
- Paso 21: paquete `scripts/portfolio/` (rutas base del repo), `scripts/tests/` con una prueba mínima y
  `pytest.ini` (`pythonpath = scripts`). `requirements.txt` completo con versiones fijas (jsonschema, PyYAML,
  requests, Pillow, playwright) y `requirements-dev.txt` que suma pytest (para `verificar.yml`).
- `pytest`: 1 test OK.

---

## 17/11/2026 — Fase 1 verificada en producción

**Cambios**
- Deploy de `a20a8db` en READY. En producción: `/es/` y `/en/p/rivot/` sirven title, descripción, Open Graph
  (con imagen 1200×630), `twitter:card`, canonical y hreflang es/en/x-default con la URL definitiva, y el HTML
  pre-renderizado (`<h1>` presente sin JS). `/_vercel/insights/script.js` responde 200 y registra la vista
  (`/_vercel/insights/view` 200); consola del navegador sin mensajes.
- Rutas: `/` 200, `/es` → 308 a `/es/`, páginas de proyecto 200, imágenes OG y favicon 200, ruta inexistente →
  404 bilingüe, `/README.md` y `src/datos/…` 404 (no se publican). `/assets/` con
  `Cache-Control: public, max-age=31536000, immutable`.
- Lighthouse móvil sobre producción: performance `/` 99, `/es/` 99, `/en/` 98, `/es/p/scanner-dca/` 100,
  `/en/p/rivot/` 98; accesibilidad, buenas prácticas y SEO 100 en las cinco.
- CV impreso desde producción: 1 página A4 en ES y en EN, con la URL del sitio.

**Pendiente**
- Revisión de Ilán del checkpoint antes de arrancar la Fase 2. Esta entrada sube en el próximo push.

---

## 17/11/2026 — Sitio publicado en Vercel con su URL definitiva

**Cambios**
- Paso 20 cerrado: Ilán conectó el repo a Vercel y activó Web Analytics (incluido en Hobby sin costo). El
  primer deploy de producción (`ae8dc98`) quedó en estado READY.
- URL base fija en `plugins/meta-comun.js` (`URL_PRODUCCION`), usada en canonical, hreflang, Open Graph y en la
  URL que muestra el CV impreso. Se confirmó con la API de Vercel que es el dominio de producción del proyecto
  (no la URL de un deploy). Se puede forzar otra con `SITIO_URL`. Antes se tomaba de
  `VERCEL_PROJECT_PRODUCTION_URL` y en local salía `localhost:4173`.
- README con el link al sitio.
- `validar_datos.py` OK; `npm run build` OK, sin `localhost` en el HTML generado.

---

## 17/11/2026 — Primer push del portfolio a GitHub

**Cambios**
- Paso 20 (parte de Claude): remote `origin` y primer push de `main` al repo público (raíz..`ae8dc98`,
  21 commits). Antes del push: `validar_datos.py` OK y `npm run build` OK (2 inicios y 6 páginas de proyecto
  pre-renderizados).

**Pendiente**
- Ilán: conectar Vercel y activar Web Analytics (paso 20). Después, checkpoint de la Fase 1 con el link.
- Esta entrada sube en el próximo push.

---

## 17/11/2026 — Repo preparado para publicarse: plan solo local y autor sin mail personal

**Problema**
- El repo de GitHub es público y `PLAN.md` (commiteado desde el primer commit) nombra repos privados y
  detalles internos. Los commits tenían como autor un mail personal.

**Causa**
- El plan se escribió como documento interno y se versionó junto con el código; el autor salía de la
  configuración global de git.

**Arreglo**
- Con OK de Ilán, antes del primer push: `PLAN.md` sale de todo el historial (`git filter-branch
  --index-filter`), queda en `.gitignore` y sigue en la copia local. Autor y committer de los 20 commits pasan
  a la dirección noreply de GitHub, que queda configurada solo en este repo. README y CLAUDE.md aclaran que el
  plan es local. Respaldo del historial anterior en un bundle fuera del repo.

---

## 17/11/2026 — Inicio y páginas de proyecto pre-renderizados en el build

**Cambios**
- Desvío aprobado por Ilán (PLAN v5.2): `src/entrada-servidor.jsx` con `renderToString`; `npm run build` suma
  `vite build --ssr src/entrada-servidor.jsx` (salida en `dist-servidor/`, ignorada por git) y
  `paginas_proyecto.mjs` escribe el HTML completo del inicio (ES y EN) y de las 6 páginas de proyecto dentro de
  `<div id="root">`. `main.jsx` hidrata con `hydrateRoot` si hay HTML previo y usa `createRoot` en desarrollo.
- Para que servidor y cliente coincidan: el selector de idioma toma sus rutas del contexto (antes leía
  `window.location`) y la lista de proyectos arranca sin filtros y aplica los de la URL en un `useEffect`.
- `vite.config.js` separa las opciones del build del cliente y del de servidor.
- Se quitó el contenido básico pre-renderizado de las páginas de proyecto: ahora va la página entera.
- CSS en línea (`<style>`) en el inicio, las páginas de proyecto y el 404.
- Verificado sobre `dist/`: sin errores de hidratación en consola en `/es/`, `/en/` (también con
  `?estado=activo&tag=python`) y en páginas de proyecto de los dos idiomas; las fechas de `Intl` salen iguales
  en Node y en el navegador ("sept 2026", "Sep 2026"); los filtros de la URL se aplican después de hidratar. El
  modo desarrollo sigue funcionando.
- Lighthouse móvil (vista previa local): `/` 95–96 (tres corridas), `/es/` 97, `/en/` 98, `/es/p/scanner-dca/`
  97, `/en/p/rivot/` 97 en performance; accesibilidad 100 y SEO 100 en todas.

**Problema**
- Solo con el pre-renderizado, `/` daba 93 y el resto 95–96.

**Causa**
- Dos hojas CSS bloqueaban el primer pintado (~1 s estimado) y `/` suma el salto por idioma a `/es/` o `/en/`
  (~0,6 s), que el plan pide así.

**Arreglo**
- CSS en línea en el post-build. El salto de `/` queda como está.

**Pendiente**
- La única consola con errores es el 404 de `/_vercel/insights/script.js`, esperado fuera de Vercel.

---

## 17/11/2026 — Sitio revisado desde un Android real

**Cambios**
- Paso 19 cerrado: Ilán probó el sitio desde su Android por el túnel HTTPS y anda bien.
- Túnel de Cloudflare y vista previa de `127.0.0.1:4174` apagados (los procesos `cloudflared` y `vite preview`
  quedaban vivos al cortar la tarea; se cerraron a mano y se verificó que no queda nada escuchando).

---

## 17/11/2026 — Túnel HTTPS temporal para probar el sitio desde el celular

**Problema**
- Desde el Android no abría `http://10.201.1.189:5174/es/`.

**Causa**
- No era el servidor ni el firewall: Vite escuchaba en `::` (IPv4 e IPv6), respondía 200 por la IP de LAN
  desde la PC, y el Firewall de Windows permite Node.js en red Pública sin reglas de bloqueo. La red es el
  Wi-Fi de la facultad, que casi seguro aísla a los clientes entre sí (AP isolation).

**Arreglo**
- Túnel temporal de Cloudflare (`npx cloudflared tunnel --url …`, sin cuenta) hacia `vite preview` de `dist/`
  en `127.0.0.1:4174`, **no** hacia el servidor de desarrollo: ese sirve cualquier archivo del proyecto
  (`/PLAN.md`, `/BITACORA.md`, `.revision/` daban 200) y el túnel lo habría hecho público. Por el túnel,
  `/es/` y `/en/p/rivot/` dan 200; `/PLAN.md`, `/BITACORA.md`, `.revision/…` y `src/datos/…` dan 404.
- `vite.config.js`: `preview.allowedHosts: ['.trycloudflare.com']` para que la vista previa acepte ese host.

**Pendiente**
- El túnel muestra el último `npm run build`, no los cambios en vivo. Se apaga cuando termine la prueba.

---

## 17/11/2026 — Servidor de desarrollo accesible desde la red local para probar en celular

**Cambios**
- Paso 19 (preparación): configuración `portfolio-dev-red` en `.claude/launch.json` (`vite --host`, puerto
  5174) para abrir el sitio desde un Android en la misma red Wi-Fi. Material de revisión del checkpoint
  (capturas, CV impreso, textos) en `.revision/`, fuera del repo.

**Pendiente**
- Que Ilán pruebe desde su Android y confirme (el paso 19 queda abierto hasta entonces).

---

## 17/11/2026 — Caché por carpeta en Vercel y build completo verificado

**Cambios**
- Paso 18: `vercel.json` con framework Vite, `npm run build`, salida `dist`, `trailingSlash: true` y caché por
  carpeta: `/assets/` 1 año inmutable; `/proyectos/` 1 día + `stale-while-revalidate` de 7 días; `/cv/` sin
  caché (revalida siempre).
- Verificación del build servido desde `dist/` con un slug anterior de prueba (`slug-de-prueba`) y 2 entradas
  de bitácora de prueba en Scanner DCA: `/es/p/slug-de-prueba/?tag=x#bitacora` → `/es/p/scanner-dca/?tag=x#bitacora`
  y `/en/p/slug-de-prueba/?a=1#y` → `/en/p/scanner-dca/?a=1#y`; en `/es/` la línea de tiempo mezcla hitos y
  bitácora con ancla `#bitacora`; en `/en/` aparece "+ 2 development log entries (in Spanish)" con link a
  `/es/p/scanner-dca/#bitacora`; una ruta inexistente da 404 y `404.html` tiene los dos idiomas. Los datos de
  prueba se sacaron y se volvió a generar `dist/` (0 redirecciones).
- Lighthouse móvil (vista previa local): accesibilidad 100, SEO 100 y buenas prácticas 96 en `/es/`, `/en/` y
  `/es/p/scanner-dca/`; performance 91 / 92 / 98.
- Selector de idioma: el nombre accesible pasa a "ES (Español)" en vez de `aria-label="Español"`
  (Lighthouse marcaba que no coincidía con el texto visible).

**Problema**
- Performance del inicio en 91–92, debajo del objetivo de 95 del plan (§5.8).

**Causa**
- El inicio se dibuja recién cuando carga el JS (~84 kB gzip con React): primer pintado en 2,2 s con la red
  móvil simulada.

**Pendiente**
- Decisión de Ilán: pre-renderizar el inicio y las páginas de proyecto en el build (`react-dom/server`) para
  que el HTML llegue armado. Es un desvío del plan (§5.1 pide solo contenido básico en las páginas de
  proyecto), así que no se hizo sin su OK.

---

## 17/11/2026 — Ajustes de celular y accesibilidad en inicio y páginas de proyecto

**Cambios**
- Paso 17: revisión a 360 y 412 px en `/es/`, `/en/` y tres páginas de proyecto en los dos idiomas: sin scroll
  horizontal (`scrollWidth` = 360) y sin elementos que se salgan, salvo la barra de filtros, que scrollea a
  propósito.
- Táctiles: el nombre en el encabezado de las páginas de proyecto pasa a 44 px (medía 31). Los nombres de las
  tarjetas miden menos, pero el área táctil es la tarjeta entera.
- Placeholder con nombres largos: piso de letra 14 px (era 18); con 48 y 63 caracteres entra en 2 líneas sin
  cortarse.
- Accesibilidad: un `h1` por página y `h2`/`h3` en orden; foco visible de 2 px; `lang="es"` en todo texto que
  cae al español en `/en/`; `aria-pressed` en filtros, `aria-current` en el idioma activo, `aria-live` en el
  contador; placeholder y marcadores decorativos con `aria-hidden`; contraste ≥ 7:1 en texto principal.

**Problema**
- Las capturas de Edge headless a 360/412 px salían cortadas a la derecha y una salió en blanco.

**Causa**
- Edge headless no baja de ~500 px de ancho de ventana. La captura en blanco coincidió con el servidor de
  desarrollo recargando por un cambio de datos.

**Arreglo**
- Capturas con la página dentro de un iframe del ancho pedido; las mediciones se hicieron en el navegador
  integrado con el viewport emulado a 360 px.

**Pendiente**
- Prueba real desde el Android de Ilán (paso 19).

---

## 17/11/2026 — Analítica de visitas sin cookies

**Cambios**
- Paso 16: `@vercel/analytics@2.0.1` con `<Analytics />` en la raíz de `App.jsx`, presente en el inicio y en
  las páginas de proyecto. Sin cookies ni banner. En producción carga `/_vercel/insights/script.js`.
- El componente quedó incluido en el commit del paso 12 (`792a81e`), al reescribir `App.jsx`; este paso solo
  verifica el bundle y lo registra.

**Pendiente**
- Activar Web Analytics en el proyecto de Vercel (lo hace Ilán, paso 20). En `npm run preview` el script da
  404: es lo esperado fuera de Vercel.

---

## 17/11/2026 — CV imprimible en A4 desde el inicio, en los dos idiomas

**Cambios**
- Paso 15: `src/impresion.css` (`@media print`, sin capa para ganarle a Tailwind): A4 con márgenes de
  12 × 15 mm, colores en tinta, sin grilla; oculta selector, botones, navegación, filtros, tarjetas,
  capturas y placeholders. Orden del CV: encabezado con correo, GitHub y URL del portfolio en texto; sobre mí;
  estudios; stack en una línea por categoría; proyectos (destacados con descripción y tecnologías, el resto
  en una línea, sin filtros); los 3 problemas más recientes.
- `ProyectosCV` (solo impresión) en `ListaProyectos`; la URL del sitio llega al front con `define`
  (`__SITIO_URL__`).
- Verificado imprimiendo a PDF con Edge headless: ES y EN entran en 1 página A4.

**Problema**
- La primera versión ocupaba 2 páginas (el tercer problema pasaba sola a la segunda).

**Causa**
- Cuerpo a 10 pt con márgenes de 14 × 16 mm.

**Arreglo**
- Cuerpo a 9,5 pt y márgenes de 12 × 15 mm: entra en 1 página en los dos idiomas.

**Pendiente**
- En local la URL del portfolio sale `localhost:4173`; en Vercel toma sola el dominio de producción.

---

## 17/11/2026 — Sección de stack calculada desde los proyectos

**Cambios**
- Paso 14: `Stack` agrupa tecnologías y servicios por categoría (con "Otros" para las que no tienen) y
  muestra cuántos proyectos usan cada una; cada etiqueta lleva a `?tag=<clave>#proyectos` (lista filtrada).
- Chips de filtro más bajos en escritorio (36 px); en celular siguen en 44 px.

---

## 17/11/2026 — Sección "Problemas que resolví" desde los hitos de arreglo

**Cambios**
- Paso 13: `ProblemasResueltos` junta los hitos `arreglo` de todos los proyectos (más nuevos arriba), con el
  proyecto y link a su página. Si el texto tiene la forma "problema → causa → arreglo", se muestra en tres
  renglones rotulados (Problema / Causa / Arreglo, con mayúscula inicial); si no, tal cual. En `/en/` usa los
  Milestones `[fix]` o, si faltan, los Hitos marcados "ES". Si no hay arreglos, la sección y su link en la
  navegación no aparecen.
- Verificado en `/en/`: 6 arreglos de los 3 proyectos, en orden de fecha.

---

## 17/11/2026 — Página propia de cada proyecto con línea de tiempo

**Cambios**
- Paso 12: vista `PaginaProyecto` (volver con el historial si se llegó desde el sitio, captura o placeholder
  grande, ficha técnica, idea original vs. resultado lado a lado en escritorio, línea de tiempo) y
  `LineaDeTiempo` (en `/es/` hitos + bitácora juntos con ancla `#bitacora`; en `/en/` Milestones o Hitos
  marcados, y el enlace "+ N development log entries (in Spanish)").
- `scripts/paginas_proyecto.mjs` (post-build): `dist/<idioma>/p/<slug>/index.html` con `data-vista`,
  `data-slug`, meta propio (title, descripción, OG con su captura o la imagen por defecto, hreflang,
  canonical) y contenido básico pre-renderizado; páginas de redirección para `slugs_anteriores` (meta refresh +
  canonical + noindex + `location.replace` que conserva `?query` y `#ancla` + link visible).
- En desarrollo, el plugin arma `/<idioma>/p/<slug>/` al vuelo con un middleware.
- `main.jsx`/`App.jsx` eligen la vista según `data-vista`.
- Verificado: el build genera 6 páginas; `/en/p/rivot/` muestra la idea original en español con la marca "ES".

**Pendiente**
- Probar una redirección de slug anterior y la bitácora en la línea de tiempo con datos de prueba (paso 18).

---

## 17/11/2026 — Filtros por estado y etiqueta guardados en la URL

**Cambios**
- Paso 11: `Filtros` (chips con `aria-pressed`, 44 px, agrupados por estado y por categoría; barra fija con
  scroll horizontal en celular, en varias líneas en escritorio; contador con `aria-live`; "Limpiar filtros").
  `ListaProyectos` lee los filtros de la URL al cargar, descarta claves inexistentes y escribe con
  `history.replaceState` (`?tag=telegram,vercel&estado=activo`), conservando el `#ancla`.
- Criterio: dentro de etiquetas y dentro de estados, cualquiera de las elegidas (O); entre estado y
  etiquetas, las dos condiciones (Y).
- Verificado en el navegador: `?tag=telegram,inexistente` → 2 proyectos; + Vercel → 3; los cambios quedan en
  la URL; "Limpiar" vuelve a `/es/#proyectos`.

---

## 17/11/2026 — Tarjetas de proyecto con placeholder de ficha técnica

**Cambios**
- Paso 10: `TarjetaProyecto` (toda la tarjeta lleva a la página del proyecto; los links externos quedan por
  encima), `FichaTecnica` con campos rotulados en mono, `PlaceholderCaptura` (16:10, grilla marcada, nombre
  en Plex Mono que se achica según el largo, hasta 4 tecnologías + "+N", estado en la esquina,
  `aria-hidden`), `Captura` lista para WebP 600/1200 con `width`/`height` fijos, `ImagenProyecto` (captura o
  placeholder), `IndicadorEstado`, `Etiqueta`. Los destacados ocupan dos columnas en escritorio.
- `src/lib/filtros.js`: claves de etiqueta, agrupado por categoría con conteo, filtros en la URL.

**Problema**
- Las clases propias de CSS les ganaban a las utilidades de Tailwind (ej. color de links).
- En el placeholder, el nombre y los chips quedaban corridos y la grilla salía gigante.
- Los párrafos de "Sobre mí" salían pegados.

**Causa**
- Los estilos sin capa tienen prioridad sobre `@layer utilities` de Tailwind v4.
- Las unidades `cqi` de un elemento se resuelven contra su contenedor *ancestro*, no contra sí mismo.
- `space-y-*` pierde contra `m-0` de los hijos.

**Arreglo**
- Estilos propios dentro de `@layer components`. Relleno del placeholder en un hijo `placeholder__interior`
  y grilla con porcentajes (16 × 10). `flex flex-col gap-*` en vez de `space-y-*`.

**Pendiente**
- `Captura` se prueba con la primera captura real en la Fase 2 (según el plan).

---

## 17/11/2026 — Meta por idioma, hreflang y cambio de idioma que conserva filtros y ancla

**Cambios**
- Paso 9: plugin `plugins/meta-idioma.js` (`transformIndexHtml`) con `<title>`, descripción, Open Graph,
  `hreflang` es/en/x-default y `canonical` para `/`, `/es/` y `/en/` (`/` canónica a `/es/`); reemplaza los
  textos `{{es:clave}}` de `404.html` y del `<noscript>` de `/`. Helpers compartidos en
  `plugins/meta-comun.js` (también los usará `paginas_proyecto.mjs`).
- La URL del sitio sale de `SITIO_URL` o, en Vercel, de `VERCEL_PROJECT_PRODUCTION_URL` (sin configurar nada).
- Imágenes Open Graph por defecto `public/og-es.png` y `og-en.png` (1200×630), generadas con Edge headless.
- Verificado en el navegador: `/?tag=python#sobre-mi` → `/es/?tag=python#sobre-mi` (navegador en `es-419`);
  el selector lleva a `/en/?tag=python#about` y guarda `idioma=en`.

**Problema**
- El primer build falló: `Falta la clave de traducción: raiz.ir_es`.

**Causa**
- El `<noscript>` de `index.html` usaba claves que no existían en los archivos de traducción.

**Arreglo**
- Pasa a usar `raiz.ir` en cada idioma. El build falla a propósito ante una clave faltante.

---

## 17/11/2026 — Encabezado con selector de idioma, botón de CV y secciones fijas

**Cambios**
- Paso 8: `Encabezado` (nombre, titular, links de correo y GitHub, navegación por secciones con scroll
  horizontal, link "saltar al contenido"), `SelectorIdioma` ES | EN (44 px, `aria-current`), `BotonCV`
  (`window.print()`; si existe `cv_pdf`, descarga el PDF), `SobreMi`, `Estudios`, `Contacto` y `Seccion`
  (anclas por idioma). `TextoIdioma` + `MarcaSoloEspanol` para textos que en `/en/` caen al español.
- `src/lib/textos.js` (texto por idioma con fallback, hitos según §3.4) y `src/lib/url.js` (anclas
  `sobre-mi`↔`about`, etc., ruta en el otro idioma).
- `.claude/launch.json` con los servidores de desarrollo y de vista previa.
- Verificado en el navegador: `/es/` renderiza sin desborde horizontal a 1024 px.

---

## 17/11/2026 — Tokens de diseño de cuaderno de ingeniería, claro y oscuro

**Cambios**
- Paso 7: `src/index.css` con variables de color (papel, tinta, línea, un acento azul, estados) para claro y
  oscuro según el sistema, expuestas a Tailwind con `@theme inline`; IBM Plex Sans (400/500/600) y Mono
  (400/500) auto-hosteadas con Fontsource, solo el subconjunto latino; grilla de fondo de 24 px; clases del
  placeholder 16:10 (tamaños con unidades de contenedor `cqi`), de la línea de tiempo (círculo = hito,
  rombo = arreglo, guion = bitácora) y de la página 404.
- Contraste del texto principal y del acento sobre el fondo ≥ 7:1 en los dos temas.

---

## 17/11/2026 — Datos iniciales: tres proyectos y perfil en ES/EN

**Cambios**
- Paso 5: `src/datos/proyectos.json` a mano con Scanner DCA, Rivot e ibit. Textos ES/EN redactados desde sus
  README y el historial de commits; hitos con arreglos (2 por proyecto); sin imagen (placeholder);
  `slugs_anteriores: []`; claves opacas calculadas local con `gh` (sha256 del id de nodo). Rivot queda a
  propósito sin `Original idea` en inglés para ver el fallback.
- Paso 6: `src/datos/perfil.json` (titular, sobre mí en dos párrafos, estudios, contacto, `cv_pdf: null`).
- `validar_datos.py`: OK.

**Pendiente**
- Para revisar en el checkpoint: todos los textos; las causas de dos arreglos inferidas de los commits (Rivot
  14/10 e ibit 02/08); la fecha de inicio en la UCEMA (puse 2026-03); ibit y Rivot como `activo`; nombre en
  inglés "DCA Scanner".

---

## 17/11/2026 — Esquema de salida y validador de datos

**Cambios**
- Paso 4: `config/esquema_salida.json` (JSON Schema 2020-12, `additionalProperties: false` en todo): textos
  `{es, en}`, clave opaca, `origen`, `ultima_actividad` mensual, `slugs_anteriores`, imagen opcional
  (`manual`/`auto`, archivos por idioma), hitos `hito`/`arreglo`, bitácora solo fecha + título, `cv_pdf`.
  Reglas extra: `terminado` exige `fecha_fin`, `activo` la prohíbe, un repo privado no puede tener
  `links.repo`, un proyecto extra no tiene repo ni bitácora.
- `scripts/validar_datos.py`: esquema + paridad de claves `es.json`/`en.json` + slugs únicos entre actuales y
  anteriores + claves opacas únicas. `requirements.txt` con `jsonschema==4.26.0`.
- Prueba: 10 casos inválidos armados en memoria (link de repo en privado, `terminado` sin fin, campo extra,
  slug anterior que choca, `http://`, cuerpo de bitácora, etc.): los 10 se detectan.

**Pendiente**
- La clave de repos públicos (`pub-` + 8 hex) no está definida en el plan; el esquema la acepta y se confirma
  en la Fase 2.

---

## 17/11/2026 — Textos de interfaz en archivos de traducción ES/EN

**Cambios**
- Paso 3: `src/i18n/es.json` y `en.json` con todas las claves de la interfaz; `crearTraductor(idioma)` con
  interpolación (`{cantidad}` formateado con `Intl.NumberFormat`) y plural `_uno`/`_otros`; clave faltante →
  `[clave]` en desarrollo y español en producción; `IdiomaContexto` + `useIdioma()`; `guardarIdioma()` con
  try/catch. `src/lib/fechas.js` con `Intl.DateTimeFormat` (`es-AR`/`en-US`) en UTC.
- Prueba rápida con `ssrLoadModule` de Vite: plurales, miles (`3.400` / `3,400`) y fechas correctas.

**Problema**
- El script de prueba no encontraba `vite` al correr desde la carpeta temporal.

**Causa**
- Node resuelve paquetes desde la carpeta del script, no desde el directorio actual.

**Arreglo**
- Import con ruta absoluta `file:///…/node_modules/vite`. Solo afecta al script de prueba (no está en el repo).

---

## 17/11/2026 — Proyecto Vite + React + Tailwind con entradas por idioma

**Cambios**
- Paso 2: Vite 8.3.8, React 19.3.1, Tailwind 4.3.5 (`@tailwindcss/vite`), versiones fijas. Entradas `/`,
  `/es/`, `/en/` y `404.html` (con `appType: 'mpa'`); `npm run build` = `vite build` + `paginas_proyecto.mjs`
  (por ahora vacío). `.gitattributes` con `eol=lf` para que Windows no convierta los finales de línea.
- `/` elige idioma con un script en línea (elección guardada → idioma del navegador) y, sin JS, va a `/es/`.

**Pendiente**
- Plugin `meta-idioma` y textos del 404 desde i18n (pasos 3 y 9).

---

## 17/11/2026 — Capturas automáticas desactivadas por defecto en repos privados

**Cambios**
- `PLAN.md` pasa a v5.1: en repos privados `captura_auto` es `false` por defecto. Las capturas de privados
  pasan siempre por la aprobación de Ilán por hash. Actualizados §2.1 (esquema), §2.3 (template), §2.4
  (reglas de capturas), §4.2 (paso 6 del Action) y §7.2 (instrucción para el `CLAUDE.md` global).

**Pendiente**
- ibit es privado y el plan (§7.1, paso 43) prevé su captura automática desde la demo: con el default nuevo
  queda en placeholder salvo que Ilán decida `captura_auto: true` en la Fase 3.

---

## 17/11/2026 — Arranque del repo del portfolio

**Cambios**
- Paso 1 de la Fase 1: `git init` (rama `main`), `.gitignore`, `README.md`, `CLAUDE.md` del repo con las
  convenciones y esta bitácora en formato único.

---
