# Tarjetas animadas ("gfx" dentro de una frase del spec)

- map:    {"type":"map","pill":"📍 UBICACIÓN","title":"Detrás de la licorería","place":"Three Sheets Liquor","area":"Key Lento · Los Cayos","seed":11}
- steps:  {"type":"steps","pill":"🎮 CÓMO SE HACE","title":"Piloto automático","steps":["Marca un destino","Mantén [↓] en la cruceta","Pulsa [OPTIONS]","Mantén (○) para arrancar"]}
          [texto] = tecla rectangular, (texto) = botón redondo.
- reward: {"type":"reward","pill":"💰 RECOMPENSA","title":"La cartera del perro","value":1200,"prefix":"+","sub":"Gambit Bay · tírale la pelota"}
- versus: {"type":"versus","pill":"⚔️ GTA 5 vs GTA 6","title":"Saltos acrobáticos","items":[{"label":"GTA 5","v":50},{"label":"GTA 6","v":130}]}
- list:   {"type":"list","pill":"✅ CHECKLIST","title":"Antes de un golpe","items":["Silenciador","Ropa de recambio en el maletero","Coche sin rastreador"]}
- alert:  {"type":"alert","pill":"⚠️ OJO","title":"Si mueres, pierdes TODO el dinero que llevas"}
El mapa es un plano estilizado (no es el mapa real): sirve para situar, no para guiar paso a paso. Nunca usar en la frase 1.
Mientras se ve una tarjeta, el editor desenfoca el fondo y oculta los subtítulos de esa frase (la tarjeta ya lleva la info).
