#!/usr/bin/env python3
# Semana del 28 dic 2026 (Balvin, Creativo Kentra). Tanda 2: miércoles 30 y jueves 31.
import json, os, sys, importlib.util
spec = importlib.util.spec_from_file_location("t1", os.path.join(os.path.dirname(__file__), "semana-2026-12-28.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
add, M, CTA_H, CTA_Q, CTA_P, HT, AL, cierre_mascota = m.add, m.M, m.CTA_H, m.CTA_Q, m.CTA_P, m.HT, m.AL, m.cierre_mascota
P = m.P; P.clear()

# ---------------- MIÉRCOLES 30 ----------------
d = "2026-12-30"
add(d, "01-historia", {"layout": "dato", "formato": "historia", "tema": "navy", "kicker": "Barbería",
    "titulo": "Cuánto le queda al dueño de una barbería",
    "filas": [{"label": "Cortes", "valor": "$7.200.000", "color": "gris"}, {"label": "Gastos", "valor": "−$5.100.000", "color": "rojo"}, {"label": "Le queda", "valor": "$2.100.000", "color": "verde"}],
    "cierre": "Lo que entra no es lo que queda.",
    "cta": CTA_H},
    "verticales", "explicador de la cuenta de un negocio", "Cuánto le queda al dueño de una barbería", "Cuánto le queda al dueño",
    "dato, navy, tres filas con cifra final",
    M("@capitaljoven0 en Instagram, «Cuánto sacas si abres una barbería con tu bro» (110x su mediana)", "https://www.instagram.com/reel/DgldrTEN2s8", "ingreso, gasto y lo que queda de un negocio de barrio con cifras"))

add(d, "04-post", {"layout": "cita", "formato": "post", "tema": "claro",
    "titulo": "Un precio de $19.900 no es un truco: **es un número que se recuerda.**",
    "sub": "Pero el truco no paga el arriendo. Lo que paga es saber cuánto te queda de esos $19.900.",
    "mascota": "none", "cta": CTA_P},
    "educacion", "dato curioso de precios", "Un precio de $19.900 no es un truco", "Terminar un precio en 900 tiene un porqué.",
    "cita, claro, frase con subtítulo sin mascota",
    M("@starlinmys en Instagram, «Por esto los precios son 0.99 y no 1.00» (59,5x su mediana)", "https://www.instagram.com/reel/Dg0IpNNTdUp", "el dato curioso de precios cotidianos que la gente comparte"),
    "Terminar un precio en 900 tiene un porqué.\nEl cerebro lee $19.900 más cerca de $19.000 que de $20.000, y por eso tantos negocios lo usan. Pero lo que importa es lo que queda después de costos y gastos de ese precio.\nPonle precio con tu cuenta delante. {CTA}\n" + HT + " #Precios")

add(d, "02-carrusel", {"layout": "carrusel", "formato": "post", "tema": "verde", "slides": [
    {"layout": "portada", "tema": "verde", "kicker": "Tu 2026", "titulo": "5 preguntas **para cerrar tu año**", "sub": "Respóndelas con números antes del 1 de enero.", "visual": "none", "sinPildora": True},
    {"layout": "valor", "tema": "claro", "num": 1, "titulo": "¿Cuánto vendiste?", "texto": "Suma los doce meses, no los que recuerdas.", "ejemplo": {"filas": [["Ventas del año", "$62.400.000"]]}},
    {"layout": "valor", "tema": "navy", "num": 2, "titulo": "¿Cuánto te costó vender?", "texto": "Mercancía, materiales y comisiones del año.", "ejemplo": {"filas": [["Ventas", "$62.400.000"], ["Costo de lo vendido", "−$34.300.000", "rojo"]]}},
    {"layout": "valor", "tema": "claro", "num": 3, "titulo": "¿Cuánto cuesta estar abierto?", "texto": "Arriendo, servicios y ayuda, vendas o no.", "ejemplo": {"filas": [["Sobra de ventas", "$28.100.000"], ["Gastos fijos", "−$18.000.000", "rojo"]]}},
    {"layout": "valor", "tema": "navy", "num": 4, "titulo": "¿Cuánto te quedó?", "texto": "Ese es tu año, sin adornos.", "ejemplo": {"filas": [["Te quedó", "$10.100.000"], ["De cada $100 vendidos", "$16"]]}},
    {"layout": "valor", "tema": "claro", "num": 5, "titulo": "¿Qué cambias en 2027?", "texto": "Una sola decisión con números: precio, un gasto fijo o un canal.", "ejemplo": {"filas": [["Precio +5 %", "+$3.120.000"], ["Menos un fijo", "+$1.800.000"]]}},
    {"layout": "captura", "tema": "marfil", "kicker": "Así lo ves en Kentra", "titulo": "El mes, **en una pantalla**", "sub": "Lo que entró, lo que salió y lo que te quedó.", "captura": "movil-movimientos-dic.png", "recorte": "90px"},
    cierre_mascota("navy", "Cierra el año\ncon tu cuenta.", ["Ventas y gastos", "Resultado del mes", "Tu año a la vista"])]},
    "educacion", "recap de fin de año con preguntas", "5 preguntas para cerrar tu año", "5 preguntas para cerrar tu año.",
    "carrusel: portada verde sin visual + valor claro/navy alternado + captura marfil + mascota navy",
    M("Instagram Reels Trends diciembre 2026 (mean.ceo), recap de fin de año con lecciones y predicciones", "https://blog.mean.ceo/instagram-reels-trends-december-2026/", "el recap de fin de año, aplicado a la cuenta del negocio con una decisión para 2027"),
    "5 preguntas para cerrar tu año.\nVentas del año, costo de vender, gastos fijos, lo que te quedó y una decisión para 2027, con un ejemplo en cifras para que lo hagas con las tuyas.\nEn Kentra esas cifras salen de lo que anotas cada día. {CTA}\n" + HT + " #CierreDeAño")

add(d, "05-post", {"layout": "dato", "formato": "post", "tema": "navy", "kicker": "Punto de equilibrio",
    "titulo": "¿Cuánto vender al día para no perder?",
    "filas": [{"label": "Gastos fijos", "valor": "$3.000.000", "color": "gris"}, {"label": "Por cada $1.000", "valor": "$400", "color": "gris"}, {"label": "Vende al mes", "valor": "$7.500.000", "color": "verde"}],
    "cierre": "Con $400 por cada $1.000, son unos $250.000 al día. Debajo, trabajas para el local.",
    "cta": CTA_P},
    "educacion", "punto de equilibrio con cifras", "¿Cuánto vender al día para no perder?", "Hay una línea debajo de la cual pierdes.",
    "dato, navy, tres filas con resultado grande",
    M("@alex.lopez.e en TikTok, «Abrir una tortillería cuesta $540,000 y quiebra si no vendes 133 kilos al día» (242x su mediana)", "https://www.tiktok.com/@alex.lopez.e/video/7710280706097745159", "la cifra de equilibrio al día en el primer segundo"),
    "Hay una línea debajo de la cual pierdes.\nCon $3.000.000 de gastos fijos y $400 que te quedan por cada $1.000 vendidos, necesitas vender $7.500.000 al mes, unos $250.000 diarios, solo para quedar en cero.\nConoce tu línea y vigílala cada semana. {CTA}\n" + HT + " #PuntoDeEquilibrio")

add(d, "03-historia", {"layout": "chat", "formato": "historia", "tema": "navy", "kicker": "KentrAI",
    "titulo": "Pregúntale a **tu año**",
    "nombre": "KentrAI",
    "chat": [["yo", "¿Cuál fue mi mes más flojo?", "19:02"], ["cliente", "Febrero: te quedaron $210.000.", "19:02"], ["yo", "¿Y el gasto que más subió?", "19:03"], ["cliente", "Domicilios: de $180.000 a $320.000 al mes.", "19:03"]],
    "cierre": "Respuestas con tus propios números.",
    "cta": CTA_H},
    "funcionalidades", "preguntas listas para KentrAI", "Dos preguntas para cerrar el año", "Dos preguntas para cerrar el año",
    "chat, navy, conversación con KentrAI sobre el año",
    M("Siigo, descargable «prompts listos para usar» (IA)", AL + "1488453143491182", "la lista de preguntas listas para la IA, con la versión de Kentra sobre tus números"))

# ---------------- JUEVES 31 ----------------
d = "2026-12-31"
add(d, "01-historia", {"layout": "cita", "formato": "historia", "tema": "noche",
    "titulo": "Esta noche cierra el año. **Tu cuenta de enero abre mañana.**",
    "sub": "Anota hoy lo último que entró y salió.",
    "mascota": "none", "cta": CTA_H},
    "marca", "frase de cierre de año", "Esta noche cierra el año. Tu cuenta de enero abre mañana.", "Esta noche cierra el año.",
    "cita, noche, frase doble sin mascota",
    M("Chipax, «Parte el 2027 en orden» (2 variantes)", AL + "1652034002759744", "el paso del cierre de año a la promesa de enero, dicho en dos tiempos"))

add(d, "04-post", {"layout": "ui", "formato": "post", "tema": "claro", "kicker": "Tu año",
    "titulo": "Tu año, en una sola pantalla",
    "app": {"negocio": "Tienda La Esquina", "mes": "Diciembre", "ingresos": "$9.800.000", "gastos": "$7.100.000", "ganancia": "$2.700.000", "barras": [40, 55, 50, 65, 60, 80, 95], "rojo": [0]},
    "cierre": "Lo que entró, lo que salió y lo que te quedó.",
    "cta": CTA_P},
    "funcionalidades", "pantalla de la app del mes", "Tu año, en una sola pantalla", "Diciembre casi cerrado, y se ve así.",
    "ui, claro, tarjeta de la app con barras de la semana",
    M("Chipax, «Cierra el año con todo claro»", AL + "1678696800617746", "la promesa de cerrar el año con todo claro, mostrada con una pantalla real de la app"),
    "Diciembre casi cerrado, y se ve así.\nLa pantalla muestra lo que entró ($9.800.000), lo que salió ($7.100.000) y lo que te quedó ($2.700.000), con las barras de los últimos días. Datos de ejemplo.\nEn Kentra la ves siempre al día. {CTA}\n" + HT + " #CierreDeAño")

add(d, "02-carrusel", {"layout": "carrusel", "formato": "post", "tema": "navy", "slides": [
    {"layout": "portada", "tema": "navy", "kicker": "Enero", "titulo": "Tu primera semana de enero **en 5 pasos**", "sub": "Para arrancar el año sabiendo dónde estás.", "visual": "none", "sinPildora": True},
    {"layout": "valor", "tema": "claro", "num": 1, "titulo": "Anota el saldo inicial", "texto": "Cuánto tienes en caja y en bancos el 1 de enero.", "ejemplo": {"filas": [["Caja", "$850.000"], ["Banco", "$3.900.000"], ["Saldo inicial", "$4.750.000"]]}},
    {"layout": "valor", "tema": "navy", "num": 2, "titulo": "Lista lo que debes pagar", "texto": "Con fecha, para que ningún pago te sorprenda.", "ejemplo": {"filas": [["Arriendo, 5 de enero", "$1.500.000"], ["Proveedor, 12 de enero", "$900.000"]]}},
    {"layout": "valor", "tema": "claro", "num": 3, "titulo": "Lista lo que te deben", "texto": "Cobra pronto: enero vende menos que diciembre.", "ejemplo": {"filas": [["Clientes por cobrar", "$1.200.000"], ["Vencido hace 30 días", "$350.000", "rojo"]]}},
    {"layout": "valor", "tema": "navy", "num": 4, "titulo": "Fija tu meta del mes", "texto": "Cuánto quieres que te quede, no cuánto vender.", "ejemplo": {"filas": [["Meta de lo que te queda", "$1.500.000"], ["Gastos fijos", "$3.000.000"]]}},
    {"layout": "valor", "tema": "claro", "num": 5, "titulo": "Revisa cada viernes", "texto": "Diez minutos: entró, salió y cuánto queda.", "ejemplo": {"filas": [["Entró", "$2.100.000"], ["Salió", "−$1.650.000", "rojo"], ["Quedó", "$450.000"]]}},
    {"layout": "captura", "tema": "marfil", "kicker": "Así lo ves en Kentra", "titulo": "Lo que debes y lo que **te deben**", "sub": "Cuentas por pagar y por cobrar en una pantalla.", "captura": "movil-cuentas-pagar-dic.png", "recorte": "60px"},
    cierre_mascota("verde", "Enero,\ncon la cuenta clara.", ["Saldo inicial", "Pagos y cobros", "Resultado del mes"])]},
    "educacion", "plan de la primera semana de enero", "Tu primera semana de enero en 5 pasos", "Tu primera semana de enero en 5 pasos.",
    "carrusel: portada navy sin visual + valor claro/navy alternado + captura marfil + mascota verde",
    M("Chipax, «Parte el 2027 en orden»", AL + "1652034002759744", "la promesa de arrancar enero en orden, convertida en pasos con cifras"),
    "Tu primera semana de enero en 5 pasos.\nSaldo inicial, pagos, cobros, meta del mes y revisión de los viernes, con un ejemplo en cifras de cada paso.\nKentra lleva esas cuentas contigo desde el primer día. {CTA}\n" + HT + " #Enero2027")

add(d, "05-post", {"layout": "mascota", "formato": "post", "tema": "verde",
    "titulo": "Gracias por este año. **Que el 2027 te deje más de lo que entra.**",
    "sub": "Feliz año nuevo de parte de todo el equipo de Kentra.",
    "mascota": "app", "cta": CTA_P},
    "marca", "saludo de año nuevo", "Gracias por este año", "Cerramos 2026 con una sola idea.",
    "mascota, verde, saludo con la mascota y el celular",
    M("#cierredeañoconéxito en TikTok, mensajes de cierre de año de las marcas", "https://www.tiktok.com/tag/cierredea%C3%B1ocon%C3%A9xito", "el saludo de cierre de año con una idea para el siguiente"),
    "Cerramos 2026 con una sola idea.\nQue en 2027 sepas cada mes cuánto te quedó, no solo cuánto vendiste. Gracias por acompañarnos este año.\nFeliz año nuevo. {CTA}\n" + HT)

add(d, "03-historia", {"layout": "pregunta", "formato": "historia", "tema": "verde", "kicker": "Para 2027",
    "titulo": "¿Cuánto quieres que **te quede** cada mes?",
    "sub": "Ponle número esta noche. Hacerlo toma un minuto.",
    "cta": CTA_Q},
    "ganancia-real", "meta de lo que te queda en 2027", "¿Cuánto quieres que te quede cada mes?", "¿Cuánto quieres que te quede",
    "pregunta, verde, titular enorme con subtítulo",
    M("@danielyssauri en Instagram, «Trabajar más no significa ganar más» (82,9x su mediana)", "https://www.instagram.com/reel/DgjWQ1SKbdR", "la pregunta que lleva de cuánto vendes a cuánto te queda"))

if __name__ == "__main__":
    for (f, a), v in sorted(P.items()):
        os.makedirs(f"piezas/{f}", exist_ok=True)
        json.dump(v["json"], open(f"piezas/{f}/{a}.json", "w"), ensure_ascii=False, indent=1)
    meta = {f"{f}/{a}": {k: v[k] for k in v if k != "json"} | {"tipo": v["json"]["formato"] if v["json"]["layout"] != "carrusel" else "carrusel", "layout": v["json"]["layout"], "n": len(v["json"].get("slides", [])) or 1} for (f, a), v in P.items()}
    json.dump(meta, open("/tmp/meta-t2.json", "w"), ensure_ascii=False, indent=1)
