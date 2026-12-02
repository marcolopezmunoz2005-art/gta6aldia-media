# GTA 6 al Día — Playbook (lo lee la tarea diaria)

Página fan sin cara de GTA 6. Todo en **español de España**. Zona horaria **Europe/Madrid**. Dueño: Marco.

## Cuentas (vidIQ, todas pueden publicar)
| Plataforma | Cuenta | platformAccountId |
|---|---|---|
| TikTok | @gta6.al.dia | _000MbgIJXoxoYrMWNXOPrJZPxOhREGyBGEi |
| Instagram (Creador) | @gta6.al_diaa | 29026053427037843 |
| YouTube | @gta6.al_diaa | UChq9EMd1wUIgkAcCJ2uOtUQ |

TikTok (elegido por Marco): privacyLevel PUBLIC_TO_EVERYONE, allowComment true, musicUsageConfirmed true. YouTube: público, categoryId 20 (Gaming).

## Ritmo
- 3 vídeos al día, elegidos por Marco entre **4 candidatos**. Horas por defecto **19:00 · 22:00 · 00:30** desde el 03/12 (ver "Horarios" en ROUTINE.md).
- Duración 14–20 s, **sin cierre** (final en bucle). Gancho visual + promesa en el primer segundo.

## Voz y presupuesto
- Voz: ElevenLabs, Antonio (castellano), voice_id 9iaRiYAiGlZImkI1Ruyh, modelo eleven_multilingual_v2. Plan Starter de Marco: 30.000 caracteres/mes → 4 candidatos/día renderizados (~26.000) + margen.
- **Máximo 225 caracteres de voz por vídeo (4 vídeos ≈ 900/día).** Nunca más de 1.000 al día (el 25/11 hay dos tandas: excepción puntual).
- vidIQ (plan gratis, 150 créditos/mes, se renuevan el 18): publicar e importar es gratis. No gastar créditos salvo para leer métricas de YouTube (5) cuando queden > 20.

## Estilo (lo que Marco pidió)
- Profesional, no "IA barata": cortes cada 1,3–1,9 s, sin franjas negras, textos cortos en 1–2 líneas que no se corten, sin cierre "SÍGUENOS" (el editor ya no lo pone salvo "outro": true).
- No repetir los mismos planos: el editor elige por etiquetas y prioriza los menos usados (state/usage.json).
- Pausas naturales entre frases (el editor ya mete 0,28 s).
- Caption de cada frase: lo esencial en MAYÚSCULAS, ≤ 22 caracteres por línea, máximo 2 líneas.
- Subtítulos palabra a palabra (la palabra que suena en amarillo) y movimiento distinto en cada plano: lo hace el editor.
- Clips propios de Marco (grabados en su consola) en gta6aldia-privado/clips/: son el mejor metraje (enseñan el truco de verdad y cuentan como contenido original). Usarlos siempre que encajen con el tema.

## Pilares de contenido
1. Trucos y "CÓMO…" verificados (dinero, policía, mapa, coches, Focus, misiones).
2. Secretos y easter eggs con al menos 2 fuentes.
3. Noticias oficiales (Rockstar, Take-Two, PlayStation, Xbox).
4. Comparativas (GTA 5 vs GTA 6), listas "3 cosas que…".
5. Preguntas para comentarios.

## Reglas (no negociables)
- Cada dato con fuente; en facts.md. Mínimo 2 fuentes para trucos/secretos de jugadores; 1 oficial para noticias.
- Nada de clips de otros streamers (decisión de Marco del 25/11), filtraciones, piratería, exploits, trucos para "jugar antes", rumores (salvo que Marco lo apruebe y empiece por "RUMOR:").
- Sin spoilers de la historia en ganchos ni miniaturas.
- Crédito en todos los textos: "📹 Imágenes: @RockstarGames · Página fan, sin relación con Rockstar Games".
- Nunca parecer cuenta oficial. Si alguien pide retirar algo: se retira el mismo día (takedowns.md).
- Publicar solo después del "sí" de Marco a los borradores (lo exige vidIQ).

## Textos
- TikTok/IG: gancho + 1 frase de valor + pregunta corta + crédito + 3–4 hashtags (#gta6 #gtavi #gta6españa + 1 del tema).
- YouTube: título ≤ 70 caracteres con gancho + " #shorts"; descripción con el dato y el crédito; 5 tags.

## Plan de crecimiento (02/12, con métricas reales de YouTube Studio y TikTok)
Datos (YouTube, 28 días): 25,5 K vistas, 54,8 h, +17 suscriptores, 99 % espectadores nuevos. Cada Short se queda en 1,0–1,4 K y no despega.
Audiencia: EE. UU. 20 %, México 19 %, Argentina 8,5 %, España 6 %, Chile 5 % → **~2/3 en América**. 25–44 años, 67 % hombres. 30 % del tiempo en TV.
Horas activas (Madrid): pico **22:00–02:00**, alto 19:00–03:00, muerto 06:00–13:00.
Lo que mejor retiene ("Se quedaron viendo" en YouTube): edificios 59 %, 3 reglas del dinero 58 % (y 5 suscriptores, el que más), 3 cosas de la poli 58 %, trucos 54 %.
Lo peor: noticias de récords/ventas y "come antes de salir" (28–33 %). TikTok: coche robado 1.827, 3 cosas 1.690, dinero bajo el mar 1.241.
Sin cierre se ve más: coche robado (sin cierre) 87 % visto vs 66–72 % con cierre.

### Reglas nuevas para cada vídeo
1. **Mínimo 1 tarjeta animada ("gfx") por vídeo** (nunca en la frase 1): "map" para ubicaciones, "steps" para combinaciones de botones,
   "reward" para dinero/recompensas, "versus" para comparativas, "list" para listas, "alert" para avisos. Es contenido original
   (protege del "contenido reutilizado" de YouTube) y explica mejor. Formato en pipeline/gfx/card.html. Ver specs de ejemplo.
2. Gancho: beneficio concreto o pérdida ("te hace perder dinero", "lo que nadie te dice") + imagen fuerte en el segundo 0. Objetivo:
   **≥ 60 % "se quedaron viendo"** en YouTube. Nada de récords de ventas ni curiosidades sin beneficio.
3. Prioridad de temas: dinero > coches > policía > listas "3 cosas que…" > secretos con recompensa > easter eggs. Noticias solo si son útiles (parches).
4. Final en bucle: la última frase enlaza con la primera. Sin "SÍGUENOS".
5. Series con número para crear hábito: "Secretos de GTA 6 #N", "Dinero fácil #N". Mismo gancho visual de la serie.
6. Vocabulario neutro (la mayoría es de América): "auto/coche", "policía" (no "poli"), "dinero", evitar "mola", "chaval", "vale".
7. Prueba de voz (03/12–09/12): alternar voz España (Antonio, 9iaRiYAiGlZImkI1Ruyh) y voz neutra latina (Francisco, EK54is7sa3aPFLD9BwCC)
   con "voice_id" en el spec. Comparar "se quedaron viendo" y suscriptores por voz al final de la semana.
8. Comentarios (0 en 28 posts): probar CTA concretos ("Comenta PARTE 2 y saco la siguiente") en 1 de cada 3 vídeos.

### Vídeo largo semanal — EN PAUSA (Marco, 02/12: "lo dejamos en la recámara"; no subir hasta que lo pida)
Recopilatorio de los Shorts de la semana en horizontal (pipeline/longform.py), 6–7 min, domingo 20:00, solo YouTube. Suma horas de vídeo
largo para el requisito de 4.000 h. Voz nueva mínima (intro + "Número N" + cierre). Ver ROUTINE.md sección 4b.
### Limpieza del canal (02/12)
Los vídeos ajenos al GTA (promo AquaTrack y "CABEZA INDESTRUCTIBLE") ya estaban en privado; se dejan así (no se borran).
Descripción del canal actualizada el 02/12 (sin "clips con crédito a sus creadores", que ya no hacemos).
