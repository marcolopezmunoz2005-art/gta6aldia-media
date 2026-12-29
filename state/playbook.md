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
- 3 vídeos al día, elegidos por Marco entre **4 candidatos**. Horas por defecto **16:00 · 20:00 · 22:00** desde el 30/12 (revisión semanal del 28/12: la audiencia está en YouTube sobre todo de 20:00 a 22:59 y "muy pocos" de 07:00 a 12:59; las listas de noche hicieron 1.637 vistas · 58,7 % frente a 1.176 · 44,3 % a las 12:00). Antes: 12:00 · 16:00 · 20:00 (15–29/12). Ver "Horarios" en ROUTINE.md.
- Duración 14–20 s, **sin cierre** (final en bucle). Gancho visual + promesa en el primer segundo.

## Voz y presupuesto
- Voz: ElevenLabs, Antonio (castellano), voice_id 9iaRiYAiGlZImkI1Ruyh, modelo eleven_multilingual_v2. **Siempre Antonio** (prueba de voz cerrada el 14/12: ganó por poco a Francisco). Plan Starter de Marco: 30.000 caracteres/mes → 4 candidatos/día renderizados (~26.000) + margen.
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
3. Prioridad de temas: dinero > coches > policía > listas "3 cosas que…" > secretos con recompensa > easter eggs. Formato que más rinde (14/12): lista de errores/pérdidas. Noticias solo si son útiles (parches).
4. Final en bucle: la última frase enlaza con la primera. Sin "SÍGUENOS".
5. Series con número para crear hábito: "Secretos de GTA 6 #N", "Dinero fácil #N". Mismo gancho visual de la serie.
6. Vocabulario neutro (la mayoría es de América): "auto/coche", "policía" (no "poli"), "dinero", evitar "mola", "chaval", "vale".
7. ~~Prueba de voz~~ CERRADA el 14/12: gana Antonio (38 % vs 36 % retenido, +6 vs +4 suscriptores, TikTok 1.030 vs 806). Todos los vídeos con Antonio.
8. ~~CTA "Comenta PARTE N"~~ retirado el 14/12 (0 comentarios en 30 Shorts). Última frase: pregunta de elegir entre dos, sin CTA.

### Reglas de la revisión semanal del 14/12 (mandan sobre las de arriba si chocan)
9. **Mínimo 1 vídeo al día con gancho de ERROR o PÉRDIDA en lista** ("3 errores que te hacen PERDER dinero": 1,8 K vistas, 49 % retenido, 4,8 h; el mejor del mes).
10. **Sin numeración "Dinero fácil #N"** en gancho ni título (4 de 8 se ahogaron, < 500 vistas). El dinero sigue primero, con cifra concreta o pérdida en el gancho.
11. **Sin ganchos "X GRATIS" de objetos** (armas, autos, lanzacohetes: 22–25 % retenido). Recompensa = cifra en $ o error que evitas.
12. ~~Prueba de la tarjeta tardía~~ CERRADA el 21/12 sin ganador: decide el formato (lista), no la posición. Mínimo 1 tarjeta; en las listas, siempre en la frase 4.
13. "Se quedaron viendo" bajó de 42 % a 35 % en una semana: objetivo inmediato **≥ 45 %** (semana 14–20/12: 40,5 % en Studio).

### Reglas de la revisión semanal del 21/12 (mandan sobre las de arriba si chocan)
14. **Primero el stock.** Sin publicar desde el 15/12 el canal pasó de 3.784 vistas al día a 5. Mientras haya 4 o más vídeos terminados sin publicar, los candidatos salen del stock y no se gasta voz (excepción: parche o noticia útil del día).
15. **2 listas de errores/pérdidas al día** (candidatos 1 y 3) + 1 de dinero con cifra concreta (candidato 2). Listas: 1.520 vistas y 53 % retenido; el resto, 1.101 y 40 %.
16. **Prueba 22–28/12: la hora de la lista** (una a las 12:00 y otra a las 20:00 el mismo día). Horas sin cambios: 12:00 · 16:00 · 20:00.
17. **Plantilla de lista:** "3 errores que te hacen PERDER…", gancho en el rótulo con la frase 1 sin caption, 1 sola tarjeta en la frase 4, Antonio, 16–18 s.
18. Noticias: solo como candidato 4, salvo parche que cambie algo al jugador.
19. Mensaje diario a Marco: los 3 vídeos por nombre con su hora y "Responde SÍ y publico estos 3". Sin respuesta no se publica nada (igual que siempre).
20. "Se quedaron viendo": comparar solo el dato de YouTube Studio; el cociente de vidIQ sale más bajo (48 % frente a 57,1 % en el mismo vídeo).

### Reglas de la revisión semanal del 28/12 (mandan sobre las de arriba si chocan)
21. **Horas 16:00 · 20:00 · 22:00** (sustituye a la regla 16 y a las 12:00 · 16:00 · 20:00). Las 2 listas a las 20:00 y a las 22:00; el dinero con cifra a las 16:00.
22. **Gancho de lista con la cosa concreta que pierdes** (policía, auto, "al acabar el cap. N"): 1.505–1.518 vistas y 53–60 % se quedaron. Nada de verbos abstractos sin objeto ("3 errores que ARRUINAN tu robo": 38,9 %).
23. **Candidato 2 = dinero con cifra grande (≥ 20.000 $) en un sitio fijo** (cocodrilo 28.250 $: 1.508 · 54,2 %). Fuera eventos aleatorios sin sitio fijo (accidente: 974 · 35,4 %) y listas de códigos/secretos sin pérdida (39,1 %).
24. **Recordatorio**: si a las 13:00 Marco no ha elegido, la rutina diaria (que ya programa ella misma con send_later) le manda UN recordatorio corto con los 3 nombres y horas. Sigue sin publicarse nada sin su "sí".
25. **Prueba 29/12–04/01: lista a las 20:00 vs lista a las 22:00** (mismo formato; alternar). La prueba de la hora de la lista (22–28/12) se cerró: gana la noche.

### Vídeo largo semanal — EN PAUSA (Marco, 02/12: "lo dejamos en la recámara"; no subir hasta que lo pida)
Recopilatorio de los Shorts de la semana en horizontal (pipeline/longform.py), 6–7 min, domingo 20:00, solo YouTube. Suma horas de vídeo
largo para el requisito de 4.000 h. Voz nueva mínima (intro + "Número N" + cierre). Ver ROUTINE.md sección 4b.
### Limpieza del canal (02/12)
Los vídeos ajenos al GTA (promo AquaTrack y "CABEZA INDESTRUCTIBLE") ya estaban en privado; se dejan así (no se borran).
Descripción del canal actualizada el 02/12 (sin "clips con crédito a sus creadores", que ya no hacemos).
