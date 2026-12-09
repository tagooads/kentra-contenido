#!/usr/bin/env python3
# Genera los JSON de la semana del 21 dic 2026 (Balvin, Creativo Kentra) y su metadata para cola_qa.json.
import json, os, re, sys

NB = " "
def nb(o):
    if isinstance(o, str):
        o = re.sub(r"(\d) (?=[A-Za-zÁÉÍÓÚáéíóúñ%])", lambda m: m.group(1) + NB, o)
        o = re.sub(r"\b(del|de|el|al|los|las|en|y|a|o) (?=\d)", lambda m: m.group(1) + NB, o)
        return o
    if isinstance(o, list): return [nb(x) for x in o]
    if isinstance(o, dict): return {k: (nb(v) if k not in ("captura", "recorte", "layout", "tema", "formato", "mascota", "figura", "visual") else v) for k, v in o.items()}
    return o

CTA_H = {"texto": "kentra.pro", "boton": True}
CTA_Q = {"texto": "kentra.pro/quiz", "boton": True}
CTA_P = {"texto": "kentra.pro", "boton": False}
HT = "#Kentra #FinanzasParaNegocios #Emprendedores"
def M(ref, url, tomo): return {"referencia": ref, "url": url, "que_tomo": tomo}
AL = "https://www.facebook.com/ads/library/?id="

P = {}  # (fecha, archivo) -> dict(json, meta)
def add(fecha, archivo, j, pilar, formato, gancho, primera, estilo, modela, caption=""):
    P[(fecha, archivo)] = dict(json=nb(j), pilar=pilar, formato=formato, gancho=gancho, primera_linea=primera, estilo=estilo, modela=modela, caption=caption)

def cierre_mascota(tema, titulo, items):
    return {"layout": "mascota", "tema": tema, "titulo": titulo, "items": items, "mascota": "app", "tam": "media", "cta": CTA_H}

# ---------------- LUNES 21 ----------------
d = "2026-12-21"
add(d, "01-historia", {"layout": "antes", "formato": "historia", "tema": "noche", "kicker": "Limpia el lente",
    "titulo": "Tu diciembre, **de borroso a nítido**",
    "antes": {"titulo": "A ojo", "items": ["«Creo que vendí unos $10 millones»", "Los gastos, más o menos", "¿Ganancia? Ni idea"]},
    "despues": {"titulo": "Anotado", "items": ["Vendiste $10.400.000", "Gastaste $7.150.000", "Te quedan $3.250.000"]},
    "cta": CTA_Q},
    "ganancia-real", "truco de la lente: de borroso a nítido", "Tu diciembre, de borroso a nítido", "«Creo que vendí unos $10 millones»",
    "antes, noche, dos bloques apilados (borroso arriba, nítido abajo)",
    M("que.es, trends de TikTok de diciembre 2026 (truco de la lente)", "https://www.que.es/2026/12/01/trends-tiktok-diciembre-2026/", "el paso de una toma borrosa a una nítida, aplicado a la cuenta del mes"))

add(d, "04-post", {"layout": "pregunta", "formato": "post", "tema": "verde", "kicker": "Inventario",
    "titulo": "¿El mismo producto, **anotado con 3 nombres**?",
    "sub": "«Filtro», «filtro aceite» y «FA-12» son lo mismo. Si tu inventario no lo sabe, nunca sabes cuántos te quedan.",
    "cta": CTA_P},
    "funcionalidades", "pregunta por oficio (inventario)", "¿El mismo producto, anotado con 3 nombres?", "Un producto, un nombre.",
    "pregunta, verde, pregunta enorme y respuesta corta",
    M("Bind México, «¿Nombres distintos p/ una pieza?»", AL + "1663326508608039", "la pregunta del dolor del inventario desordenado, llevada a cualquier negocio"),
    "Un producto, un nombre.\nCuando el mismo artículo aparece como «filtro», «filtro aceite» y «FA-12», el inventario se divide en tres y nunca cuadra con lo que hay en el estante.\nEn Kentra Pro cada producto tiene su ficha y ves cuántas unidades te quedan. {CTA}\n" + HT + " #Inventario #NegocioPropio")

add(d, "02-carrusel", {"layout": "carrusel", "formato": "post", "tema": "navy", "slides": [
    {"layout": "portada", "tema": "navy", "kicker": "Una historia con cifras", "titulo": "Vendió $38.000.000 en el año **y terminó debiendo**", "sub": "Un negocio de comidas, mes a mes. Desliza y mira dónde se fue el dinero.", "visual": "none", "sinPildora": True},
    {"layout": "valor", "tema": "claro", "num": 1, "titulo": "Las ventas iban bien", "texto": "Vendía en promedio $3.170.000 al mes. Cada mes un poco más.", "ejemplo": {"filas": [["Ventas del año", "$38.000.000"]]}},
    {"layout": "valor", "tema": "navy", "num": 2, "titulo": "El margen era del 35 %", "texto": "De cada $100.000 vendidos, $65.000 se iban en ingredientes y empaques.", "ejemplo": {"filas": [["Ventas", "$38.000.000"], ["Ingredientes y empaques", "−$24.700.000", "rojo"], ["Margen", "$13.300.000", "verde"]]}},
    {"layout": "valor", "tema": "claro", "num": 3, "titulo": "Los fijos no descansan", "texto": "Arriendo, servicios y un ayudante: $950.000 cada mes, vendiera o no.", "ejemplo": {"filas": [["Fijos del año", "−$11.400.000", "rojo"], ["Quedaban", "$1.900.000", "verde"]]}},
    {"layout": "valor", "tema": "navy", "num": 4, "titulo": "Y sacaba para la casa", "texto": "$250.000 al mes, sin anotarlos. Parecía poco.", "ejemplo": {"filas": [["Retiros del año", "−$3.000.000", "rojo"], ["Resultado", "−$1.100.000", "rojo"]]}, "cierre": "Faltaban **$1.100.000**: los cubrió con un crédito."},
    {"layout": "valor", "tema": "claro", "num": 5, "titulo": "Lo que debió mirar cada mes", "texto": "No las ventas: lo que quedaba después de fijos y retiros.", "ejemplo": {"filas": [["Quedaba al mes", "$158.000"], ["Sacaba al mes", "−$250.000", "rojo"]]}, "cierre": "Con ese dato en marzo, cambiaba en marzo."},
    {"layout": "captura", "tema": "marfil", "kicker": "Así lo ves en Kentra", "titulo": "El resultado del mes, **a la vista**", "sub": "Lo que te quedó en diciembre, en grande.", "captura": "movil-resultados-dic.png", "recorte": "90px"},
    cierre_mascota("verde", "Lo que queda,\ncada mes.", ["Ventas y gastos", "Retiros anotados", "Resultado del mes"])]},
    "educacion", "historia de un tropiezo con cifras", "Vendió $38.000.000 en el año y terminó debiendo", "Vender más no la salvó.",
    "carrusel: portada navy sin visual + valor claro/navy alternado + captura marfil + mascota verde",
    M("Kame ERP, «Evita problemas de liquidez en tu negocio»", AL + "2151904415424083", "el dolor de quedarse sin caja aunque se venda, contado como historia con el número final (patrón de Sky)"),
    "Vender más no la salvó.\nEn el carrusel: un negocio de comidas que vendió $38.000.000 en el año. Margen del 35 %, fijos de $950.000 al mes y $250.000 al mes para la casa sin anotar. Resultado: −$1.100.000 y un crédito.\nEl dato que lo cambiaba todo era uno: cuánto quedaba cada mes. {CTA}\n" + HT + " #Restaurantes #Pymes")

add(d, "05-post", {"layout": "tweet", "formato": "post", "tema": "blanco",
    "texto": "Un negocio sin números **es un pasatiempo caro**.",
    "pie": "Si no sabes cuánto te queda cada mes, no sabes si trabajas para ti o para tus gastos.",
    "cta": CTA_P},
    "ganancia-real", "postura corta", "Un negocio sin números es un pasatiempo caro", "Trabajar mucho no es lo mismo que ganar.",
    "tweet, blanco, tarjeta de publicación con frase fuerte",
    M("que.es, «Finfluencers y educación financiera: el consejo viral de TikTok»", "https://www.que.es/2026/11/21/finfluencers-educacion-financiera-tiktok/", "la frase financiera corta que se comparte"),
    "Trabajar mucho no es lo mismo que ganar.\nUn negocio que no sabe cuánto le queda cada mes puede pasar el año entero pagando cuentas sin dejarle nada al dueño.\nEmpieza por saber tu número de este mes. {CTA}\n" + HT + " #NegocioPropio")

add(d, "03-historia", {"layout": "reto", "formato": "historia", "tema": "verde", "kicker": "Reto",
    "titulo": "Tienes $1.200.000 hasta el 5 de enero y el 2 pagas $600.000 de arriendo. **¿Cuánto gastas al día?**",
    "opciones": [{"texto": "$80.000"}, {"texto": "$40.000", "ok": True}, {"texto": "$60.000"}],
    "nota": "Quedan $600.000 libres para 15 días: $40.000 al día.",
    "cta": CTA_Q},
    "educacion", "reto de cuánto gastar al día", "¿Cuánto gastas al día hasta el 5 de enero?", "Tienes $1.200.000 hasta el 5 de enero",
    "reto, verde, pregunta con opciones A/B/C",
    M("Zeta Finanzas Personales, «Cuánto te queda hasta la quincena»", AL + "1533792155390666", "la cuenta de cuánto queda hasta la próxima fecha, en un reto"))

# ---------------- MARTES 22 ----------------
d = "2026-12-22"
add(d, "01-historia", {"layout": "captura", "formato": "historia", "tema": "claro", "kicker": "Registrar venta",
    "titulo": "Una venta anotada: **monto, cuenta y listo**",
    "sub": "Sin cuaderno ni suma al final del día.",
    "captura": "movil-registrar-venta-sin-fecha.png", "recorte": "560px", "anchoCel": 800, "cta": CTA_H},
    "funcionalidades", "captura real: Registrar venta", "Una venta anotada: monto, cuenta y listo", "Una venta anotada",
    "captura, claro, celular grande con la pantalla real",
    M("Siigo, «¿Todavía causas facturas de forma manual?»", AL + "2187817728493308", "el contraste con el trabajo manual: aquí se ve lo poco que toma"))

add(d, "04-post", {"layout": "skit", "formato": "post", "tema": "marfil",
    "titulo": "Diciembre **vs. enero**",
    "a": {"nombre": "Diciembre"}, "b": {"nombre": "Enero"},
    "lineas": [["a", "Vendí muchísimo, después anoto."], ["b", "¿Y cuánto quedó para el arriendo?"], ["a", "…"]],
    "cta": CTA_P},
    "ganancia-real", "sketch: diciembre vs enero", "Diciembre vs. enero", "El tú de enero te va a hacer preguntas.",
    "skit, marfil, diálogo de dos voces",
    M("Chipax, «Parte enero con todo al día»", AL + "2215083225744086", "la promesa de empezar enero con los números al día, contada como diálogo"),
    "El tú de enero te va a hacer preguntas.\nEn diciembre todo se mueve rápido y anotar parece para después. En enero llega el arriendo y la pregunta es una sola: cuánto quedó.\nAnota hoy y en enero solo abres la app. {CTA}\n" + HT + " #NegocioPropio")

add(d, "02-carrusel", {"layout": "carrusel", "formato": "post", "tema": "verde", "slides": [
    {"layout": "portada", "tema": "verde", "kicker": "Decisión de fin de año", "titulo": "¿Abres el 31 o cierras? **La cuenta para decidir**", "sub": "4 números y sabes si vale la pena abrir.", "visual": "none", "sinPildora": True},
    {"layout": "valor", "tema": "claro", "num": 1, "titulo": "Lo que esperas vender", "texto": "Mira lo que vendiste el último día festivo, no un día normal.", "ejemplo": {"filas": [["Ventas esperadas", "$1.600.000"]]}},
    {"layout": "valor", "tema": "verdeoscuro", "num": 2, "titulo": "Lo que te deja esa venta", "texto": "Multiplica por tu margen. Si es del 40 %:", "ejemplo": {"filas": [["Margen 40 %", "$640.000", "verde"]]}},
    {"layout": "valor", "tema": "claro", "num": 3, "titulo": "Lo que cuesta abrir ese día", "texto": "Pago extra al equipo y servicios del día.", "ejemplo": {"filas": [["2 personas, pago extra", "−$180.000", "rojo"], ["Luz, gas y transporte", "−$40.000", "rojo"]]}},
    {"layout": "valor", "tema": "verdeoscuro", "num": 4, "titulo": "Lo que te queda", "texto": "Si vendes lo esperado, abrir sí paga.", "ejemplo": {"filas": [["Margen", "$640.000"], ["Costo de abrir", "−$220.000", "rojo"], ["Te queda", "$420.000", "verde"]]}, "cierre": "Si vendes $900.000, te quedan **$140.000**."},
    {"layout": "lista", "tema": "claro", "kicker": "Así lo llevas en Kentra", "titulo": "Tu decisión, **con datos**", "items": ["Ventas de cada día festivo", "Margen del mes", "Gastos de cada día, anotados"]},
    cierre_mascota("verde", "Abre o cierra,\ncon la cuenta.", ["Ventas por día", "Margen real", "Lo que queda"])]},
    "educacion", "decisión con la cuenta: abrir o cerrar el 31", "¿Abres el 31 o cierras? La cuenta para decidir", "No decidas por costumbre.",
    "carrusel: portada verde sin visual + valor claro/verde oscuro + lista claro + mascota verde",
    M("Alegra, «Decisiones basadas en datos reales»", AL + "1840768483484462", "decidir con datos y no por intuición, aplicado a una decisión concreta de fin de año"),
    "No decidas por costumbre.\nEn el carrusel: cómo saber si abrir el 31 te deja algo. Ventas esperadas de $1.600.000 con margen del 40 % = $640.000; abrir cuesta $220.000; te quedan $420.000. Si vendes $900.000, solo $140.000.\nCon tus ventas de cada día anotadas, la cuenta sale sola. {CTA}\n" + HT + " #Pymes")

add(d, "05-post", {"layout": "reparto", "formato": "post", "tema": "navy", "kicker": "Cocina por encargo",
    "titulo": "Cena de Navidad para 8: **lo que te deja**",
    "total": "$480.000",
    "partes": [["Te queda", "$144.000", 30], ["Ingredientes", "$240.000", 50], ["Empaques y envío", "$48.000", 10], ["Gas y horno", "$48.000", 10]],
    "cierre": "De $480.000 cobrados, $144.000 son tuyos.",
    "cta": CTA_P},
    "verticales", "desglose de un pedido de temporada", "Cena de Navidad para 8: lo que te deja", "Cobraste $480.000. Tuyos son $144.000.",
    "reparto, navy, barra apilada con leyenda",
    M("Kame ERP, «¿Conoces tu costo exacto?»", AL + "1879913309807607", "la pregunta del costo exacto, mostrada como reparto de un pedido"),
    "Cobraste $480.000. Tuyos son $144.000.\nUna cena por encargo para 8 personas: ingredientes $240.000, empaques y envío $48.000, gas y horno $48.000. Te queda el 30 %.\nAnota cada pedido con sus costos y sabes qué encargo te conviene. {CTA}\n" + HT + " #Restaurantes #NegocioPropio")

add(d, "03-historia", {"layout": "precio", "formato": "historia", "tema": "verdeoscuro", "kicker": "Kentra Pro",
    "titulo": "El regalo para tu negocio: **saber cuánto gana**",
    "plan": "Pro", "precio": "US$20", "periodo": "/mes",
    "nota": "Sin permanencia. Acceso inmediato.",
    "items": ["Hasta 2 negocios", "Importación con IA", "Inventario"],
    "cta": CTA_H},
    "precio", "precio como regalo", "El regalo para tu negocio: saber cuánto gana", "El regalo para tu negocio",
    "precio, verde oscuro, plan con precio grande (historia)",
    M("Kame ERP, «Aprovecha este mes»", AL + "1092332737177138", "el empujón de temporada para decidir este mes, sin descuento"))

# ---------------- MIÉRCOLES 23 ----------------
d = "2026-12-23"
add(d, "01-historia", {"layout": "chat", "formato": "historia", "tema": "claro", "kicker": "KentrAI",
    "titulo": "Pregúntale a KentrAI **sobre tu negocio**",
    "nombre": "KentrAI",
    "chat": [["yo", "¿Cuánto gasté en domicilios este mes?", "8:02"], ["cliente", "$312.000. Es el 9 % de tus gastos de diciembre.", "8:02"], ["yo", "¿Y en noviembre?", "8:03"], ["cliente", "$198.000. Subieron $114.000.", "8:03"]],
    "cierre": "Respuestas con tus propios números.",
    "cta": CTA_H},
    "funcionalidades", "chat con KentrAI", "Pregúntale a KentrAI sobre tu negocio", "¿Cuánto gasté en domicilios este mes?",
    "chat, claro, pantallazo de conversación",
    M("Kame ERP, «Tu analista financiero 24/7»", AL + "4536972789848009", "la promesa del analista que responde, mostrada con una respuesta concreta"))

add(d, "04-post", {"layout": "mito", "formato": "post", "tema": "navy", "kicker": "Mito o realidad",
    "mito": "«Las cuentas son solo para pagar impuestos.»",
    "realidad": "Sirven para saber qué producto te deja más, qué gasto cortar y cuánto puedes sacar para ti.",
    "nota": "Los impuestos son una vez al año. Las decisiones, todos los días.",
    "cta": CTA_P},
    "objeciones", "mito vs realidad", "«Las cuentas son solo para pagar impuestos»", "Llevar cuentas no es un trámite.",
    "mito, navy, mito tachado y realidad",
    M("Kame ERP, «¿Tu Operación Renta fue un caos?»", AL + "1490465033150362", "el dolor de la temporada de impuestos, usado para mostrar que las cuentas sirven todo el año"),
    "Llevar cuentas no es un trámite.\nCon tus ventas y gastos anotados sabes qué producto te deja más, qué gasto cortar y cuánto puedes sacar para ti sin dejar al negocio sin caja.\nKentra te muestra esos números cada día, no una vez al año. {CTA}\n" + HT + " #Pymes")

add(d, "02-carrusel", {"layout": "carrusel", "formato": "post", "tema": "noche", "slides": [
    {"layout": "portada", "tema": "noche", "kicker": "Flujo de caja", "titulo": "Arma tu flujo de enero **en 4 pasos**", "sub": "Una hoja, cuatro semanas y una sola pregunta: ¿alcanza?", "visual": "none", "sinPildora": True},
    {"layout": "valor", "tema": "claro", "num": 1, "titulo": "Empieza por lo que tienes hoy", "texto": "Suma lo que hay en caja y en tus cuentas.", "ejemplo": {"filas": [["Saldo de hoy", "$4.829.000"]]}},
    {"layout": "valor", "tema": "noche", "num": 2, "titulo": "Lo que entra cada semana", "texto": "Enero suele vender menos. Usa tus ventas de enero pasado, no las de diciembre.", "ejemplo": {"filas": [["Semana 1", "$900.000"], ["Semanas 2 a 4", "$1.300.000 c/u"]]}},
    {"layout": "valor", "tema": "claro", "num": 3, "titulo": "Lo que sale cada semana", "texto": "Pon cada pago en su semana: arriendo, proveedores, nómina, cuotas.", "ejemplo": {"filas": [["Semana 1", "−$3.100.000", "rojo"], ["Semana 2", "−$1.400.000", "rojo"]]}},
    {"layout": "valor", "tema": "noche", "num": 4, "titulo": "Busca la semana roja", "texto": "Resta semana a semana y mira dónde se acerca a cero.", "ejemplo": {"filas": [["Fin semana 1", "$2.629.000"], ["Fin semana 2", "$2.529.000", "verde"]]}, "cierre": "Si una semana queda en rojo, **mueve un pago hoy**, no ese día."},
    {"layout": "cita", "tema": "claro", "kicker": "La regla", "titulo": "Lo que vendiste en diciembre **también paga enero**.", "sub": "No lo gastes todo antes de que llegue la semana 1."},
    {"layout": "captura", "tema": "marfil", "kicker": "Así lo ves en Kentra", "titulo": "Tu saldo y lo que viene, **en una pantalla**", "sub": "Por cobrar, por pagar y saldo proyectado.", "captura": "movil-analisis-dic.png", "recorte": "560px"},
    cierre_mascota("verde", "Enero, sin\nsorpresas.", ["Saldo de hoy", "Por cobrar y por pagar", "Saldo proyectado"])]},
    "educacion", "flujo de caja de enero en 4 pasos", "Arma tu flujo de enero en 4 pasos", "Enero no avisa.",
    "carrusel: portada noche sin visual + valor claro/noche + cita claro + captura marfil + mascota verde",
    M("Kame ERP, descargable «Flujo de caja»", AL + "2771578516629868", "el flujo de caja como herramienta para enero, explicado paso a paso en vez de un descargable"),
    "Enero no avisa.\nEn el carrusel: saldo de hoy $4.829.000, entradas por semana de enero, pagos en su semana y la búsqueda de la semana roja. Si una semana se acerca a cero, mueve un pago hoy.\nEn Kentra ves saldo, por cobrar, por pagar y saldo proyectado en una pantalla. {CTA}\n" + HT + " #FlujoDeCaja #Pymes")

add(d, "05-post", {"layout": "meme", "formato": "post", "tema": "verde", "kicker": "23 de diciembre",
    "arriba": "Todos: «¿Y cómo te fue en diciembre?»",
    "abajo": "Yo, que vendí todo el mes sin anotar nada:",
    "figura": "app", "globo": "Bien… creo.",
    "cta": CTA_P},
    "ganancia-real", "meme de identificación", "—¿Cómo te fue en diciembre? —Bien… creo", "«Bien… creo» no es una cifra.",
    "meme, verde, tarjeta blanca arriba + figura con app + globo",
    M("Kame ERP, «¿Vendes y no ves la plata?»", AL + "1327058449560599", "el dolor de vender y no saber cuánto quedó, en clave de humor"),
    "«Bien… creo» no es una cifra.\nVender mucho en diciembre se siente bien, pero la respuesta real es cuánto te quedó después de pagar todo.\nAnota ventas y gastos y responde con un número. {CTA}\n" + HT + " #NegocioPropio")

add(d, "03-historia", {"layout": "encuesta", "formato": "historia", "tema": "marfil", "kicker": "Encuesta",
    "titulo": "¿Cuándo sabes **cuánto ganaste en el mes**?",
    "opciones": ["El día que cierra el mes", "Una o dos semanas después", "Nunca lo sé con certeza"],
    "nota": "Mide en 2 minutos cómo están tus cuentas.",
    "cta": CTA_Q},
    "ganancia-real", "encuesta de hábito", "¿Cuándo sabes cuánto ganaste en el mes?", "¿Cuándo sabes cuánto ganaste?",
    "encuesta, marfil, opciones con círculo",
    M("Bind México, test de control de inventario («Mide tu inventario en 2 min»)", AL + "1862701621430698", "el diagnóstico corto como cierre, llevado al quiz de Kentra"))

# ---------------- JUEVES 24 ----------------
d = "2026-12-24"
add(d, "01-historia", {"layout": "captura", "formato": "historia", "tema": "verdeoscuro", "kicker": "Cuentas",
    "titulo": "Lo que te deben y lo que debes, **en una pantalla**",
    "sub": "Por cobrar y por pagar, con lo pendiente de cada lado.",
    "captura": "movil-cuentas.png", "recorte": "780px", "anchoCel": 800, "cta": CTA_H},
    "funcionalidades", "captura real: Cuentas por cobrar y pagar", "Lo que te deben y lo que debes, en una pantalla", "Lo que te deben y lo que debes",
    "captura, verde oscuro, celular grande con la pantalla real",
    M("Siigo Pay, «Recibe tus pagos más rápido»", AL + "2113544066191363", "tener a la vista lo que te deben para cobrarlo a tiempo"))

add(d, "04-post", {"layout": "versus", "formato": "post", "tema": "claro",
    "titulo": "Lo que tu hoja de cálculo **no te dice**",
    "izq": {"titulo": "Excel", "items": ["Solo lo que sumaste", "Fórmulas borradas", "Pagos sin aviso"]},
    "der": {"titulo": "Kentra", "items": ["Lo que quedó, al día", "Cuentas solas", "Avisos de pagos"]},
    "cta": CTA_P},
    "kentra-vs-excel", "versus", "Lo que tu hoja de cálculo no te dice", "La hoja dice lo que le escribiste.",
    "versus, claro, dos columnas Excel vs Kentra",
    M("Bind México, «Según tu Excel, todo cuadra / según tu almacén, no tanto»", AL + "1485104390488714", "el contraste entre lo que dice la hoja y lo que pasa, en dos columnas"),
    "La hoja dice lo que le escribiste.\nA la izquierda, lo que pasa con la hoja de cálculo: lo vendido si alguien lo sumó, fórmulas borradas y pagos que vencen sin aviso. A la derecha, Kentra: lo que quedó al día, cuentas automáticas y avisos de lo que vence.\nDesde US$20/mes con Pro. {CTA}\n" + HT + " #Excel")

add(d, "02-carrusel", {"layout": "carrusel", "formato": "post", "tema": "marfil", "slides": [
    {"layout": "portada", "tema": "marfil", "kicker": "Sueldo del dueño", "titulo": "Págate un sueldo en 2027: **la cuenta en 5 pasos**", "sub": "Para dejar de sacar «lo que se pueda».", "visual": "none", "sinPildora": True},
    {"layout": "valor", "tema": "navy", "num": 1, "titulo": "Saca tu promedio", "texto": "Mira lo que le quedó al negocio cada mes de los últimos 6 meses y promédialo.", "ejemplo": {"filas": [["Queda en promedio", "$2.400.000"]]}},
    {"layout": "valor", "tema": "marfil", "num": 2, "titulo": "Separa una reserva", "texto": "El 20 % se queda para los meses flojos.", "ejemplo": {"filas": [["Reserva 20 %", "$480.000"]]}},
    {"layout": "valor", "tema": "navy", "num": 3, "titulo": "Fija tu sueldo", "texto": "El 60 % es tu sueldo. Mismo día, misma cifra, cada mes.", "ejemplo": {"filas": [["Sueldo 60 %", "$1.440.000", "verde"]]}},
    {"layout": "valor", "tema": "marfil", "num": 4, "titulo": "Lo demás, para el negocio", "texto": "El 20 % restante para crecer: equipo, mercancía, publicidad.", "ejemplo": {"filas": [["Para crecer 20 %", "$480.000"], ["Total", "$2.400.000"]]}},
    {"layout": "valor", "tema": "navy", "num": 5, "titulo": "Si el mes viene flojo", "texto": "La reserva completa tu sueldo. Si dos meses seguidos no alcanza, revisa el promedio.", "ejemplo": {"filas": [["Quedaron", "$1.100.000"], ["De la reserva", "$340.000"], ["Tu sueldo", "$1.440.000", "verde"]]}},
    {"layout": "lista", "tema": "marfil", "kicker": "Así lo llevas en Kentra", "titulo": "Tu sueldo, **como un gasto más**", "items": ["Tu sueldo anotado como gasto fijo", "Lo que queda después de pagarte", "La reserva en su propia cuenta"]},
    cierre_mascota("verde", "Primero tú,\ncon la cuenta.", ["Promedio de 6 meses", "Sueldo fijo", "Reserva aparte"])]},
    "educacion", "sueldo del dueño en 5 pasos", "Págate un sueldo en 2027: la cuenta en 5 pasos", "Sacar «lo que se pueda» no es un sueldo.",
    "carrusel: portada marfil sin visual + valor navy/marfil + lista marfil + mascota verde",
    M("Chipax, «Tus números siempre al día»", AL + "1149312631169939", "tener los números al día como base para una decisión del dueño: su sueldo"),
    "Sacar «lo que se pueda» no es un sueldo.\nEn el carrusel: promedio de lo que queda en 6 meses ($2.400.000), reserva del 20 % ($480.000), sueldo del 60 % ($1.440.000) y 20 % para crecer. Si un mes viene flojo, la reserva completa tu sueldo.\nEn Kentra tu sueldo queda como gasto fijo y ves lo que queda después. {CTA}\n" + HT + " #SueldoDelDueño")

add(d, "05-post", {"layout": "cita", "formato": "post", "tema": "verde", "kicker": "Nochebuena",
    "titulo": "Hoy la noche es para los tuyos. **Mañana, la cuenta.**",
    "sub": "Gracias por un año de trabajo. Si anotaste lo de hoy, el 26 empiezas sabiendo cuánto te quedó.",
    "cta": CTA_P},
    "ganancia-real", "saludo de Nochebuena", "Hoy la noche es para los tuyos. Mañana, la cuenta", "Hoy no se trabaja más.",
    "cita, verde, frase grande con barra de color",
    M("Hashtag #cierredeañoconéxito (TikTok)", "https://www.tiktok.com/tag/cierredea%C3%B1ocon%C3%A9xito", "el mensaje de temporada que invita a empezar el año con todo claro"),
    "Hoy no se trabaja más.\nA todos los que este año abrieron su negocio cada mañana: feliz Nochebuena. Que esta noche sea para la familia.\nCuando vuelvas, tus números te esperan en un solo lugar. {CTA}\n" + HT + " #FelizNavidad")

add(d, "03-historia", {"layout": "pregunta", "formato": "historia", "tema": "navy", "kicker": "24 de diciembre",
    "titulo": "**Feliz Navidad.**",
    "sub": "Gracias por elegir saber cuánto le queda a tu negocio. Nos vemos el 26.",
    "cta": CTA_H},
    "marca", "saludo de Navidad", "Feliz Navidad", "Feliz Navidad.",
    "pregunta, navy, saludo enorme + línea corta (historia)",
    M("Chipax, «Cierra el año con todo claro»", AL + "1678696800617746", "el saludo de temporada atado a tener los números claros"))

# ---------------- VIERNES 25 ----------------
d = "2026-12-25"
add(d, "01-historia", {"layout": "tweet", "formato": "historia", "tema": "blanco", "kicker": "Para guardar",
    "texto": "«Lo que no anoto **se gasta sin que lo vea**.»",
    "pie": "Un domicilio, un café, un repuesto: si no queda escrito, no sabes a dónde se fue.",
    "cta": CTA_H, "tamTexto": 74},
    "educacion", "frase para guardar", "Lo que no anoto se gasta sin que lo vea", "Lo que no anoto se gasta",
    "tweet, blanco, tarjeta de publicación (historia)",
    M("que.es, «Finfluencers y educación financiera»", "https://www.que.es/2026/11/21/finfluencers-educacion-financiera-tiktok/", "la frase corta de educación financiera que se guarda"))

add(d, "04-post", {"layout": "antes", "formato": "post", "tema": "menta", "kicker": "Revisar el mes",
    "titulo": "Revisar el mes: **de 3 horas a 3 minutos**",
    "antes": {"titulo": "Con libreta", "items": ["Sumas tres cuadernos", "Faltan recibos", "El total no cuadra"]},
    "despues": {"titulo": "Con Kentra", "items": ["El resultado al abrir la app", "Cada gasto en su categoría", "Lo que quedó, en grande"]},
    "cta": CTA_P},
    "funcionalidades", "antes / después de revisar el mes", "Revisar el mes: de 3 horas a 3 minutos", "Revisar el mes no debería costarte una tarde.",
    "antes, menta, antes/después apilados (post)",
    M("Alegra, «Reportes de ventas claros y simples»", AL + "1710037877202142", "la promesa del reporte simple, mostrada como antes y después"),
    "Revisar el mes no debería costarte una tarde.\nAntes: sumar cuadernos, buscar recibos y llegar a un total que no cuadra. Con Kentra: abres la app y ves el resultado del mes, cada gasto en su categoría y lo que quedó.\nEmpieza con lo de esta semana. {CTA}\n" + HT + " #Productividad")

add(d, "02-carrusel", {"layout": "carrusel", "formato": "post", "tema": "navy", "slides": [
    {"layout": "portada", "tema": "navy", "kicker": "Kentra Pro", "titulo": "Lo que trae Kentra Pro, **en 5 slides**", "sub": "Para quien ya decidió ordenar sus cuentas en 2027.", "visual": "none", "sinPildora": True},
    {"layout": "valor", "tema": "claro", "num": 1, "titulo": "Importación con IA", "texto": "Subes el extracto del banco o la factura (PDF, foto, Excel) y KentrAI la registra y categoriza.", "bullets": ["Extractos de cualquier banco", "Facturas en PDF o foto"]},
    {"layout": "valor", "tema": "navy", "num": 2, "titulo": "Reglas automáticas", "texto": "Le dices una vez que «Gas Norte» es servicios y lo clasifica solo cada mes.", "bullets": ["Menos tiempo anotando", "Categorías siempre iguales"]},
    {"layout": "valor", "tema": "claro", "num": 3, "titulo": "Créditos y cuotas", "texto": "Registras el crédito y ves cuánto debes, cuánto pagaste y cuándo vence la próxima cuota.", "bullets": ["Recordatorio de cuotas", "Saldo pendiente al día"]},
    {"layout": "valor", "tema": "navy", "num": 4, "titulo": "Inventario", "texto": "Cada producto con su ficha y sus unidades. Sabes qué te queda antes de pedir más.", "bullets": ["Unidades por producto", "Un nombre por producto"]},
    {"layout": "valor", "tema": "claro", "num": 5, "titulo": "Hasta 2 negocios", "texto": "Cada uno con sus cuentas, sus movimientos y su moneda. Y KentrAI para preguntar lo que quieras.", "bullets": ["Cuentas separadas", "Hasta 2 personas"]},
    {"layout": "captura", "tema": "marfil", "kicker": "Así lo ves en Kentra", "titulo": "Ingresos y gastos **del mes**", "sub": "Con cada movimiento contado.", "captura": "movil-resultados-dic.png", "recorte": "780px"},
    cierre_mascota("verde", "Pro: US$20\nal mes.", ["Importación con IA", "Inventario", "Hasta 2 negocios"])]},
    "funcionalidades", "100 % Kentra: lo que trae Pro", "Lo que trae Kentra Pro, en 5 slides", "Cinco cosas que hace Pro por ti.",
    "carrusel: portada navy sin visual + valor claro/navy con viñetas + captura marfil + mascota verde",
    M("Alegra, «Alegra Bot: tu asistente digital con IA»", AL + "1134414779350389", "presentar las funciones con IA una por una, con beneficio concreto"),
    "Cinco cosas que hace Pro por ti.\nEn el carrusel: importación de extractos y facturas con IA, reglas automáticas de categorías, créditos y cuotas, inventario y hasta 2 negocios con sus propias cuentas. KentrAI está incluido.\nKentra Pro: US$20/mes, sin permanencia. {CTA}\n" + HT + " #Pymes")

add(d, "05-post", {"layout": "recibo", "formato": "post", "tema": "noche", "kicker": "Después de Navidad",
    "titulo": "Un regalo devuelto: **lo que de verdad cuesta**",
    "negocio": "Devolución",
    "items": [["Envío de ida", "−$12.000"], ["Envío de vuelta", "−$12.000"], ["Empaque nuevo", "−$4.000"], ["Tu tiempo", "−$6.000"]],
    "total": ["Te costó", "−$34.000"],
    "cta": CTA_P},
    "verticales", "tiquete de una devolución", "Un regalo devuelto: lo que de verdad cuesta", "Una devolución no sale en ceros.",
    "recibo, noche, tiquete de papel con desglose",
    M("Kame ERP, «¿Conoces tu costo exacto?»", AL + "1879913309807607", "el costo exacto de algo que parece no costar nada: el cambio de un producto"),
    "Una devolución no sale en ceros.\nEnvío de ida $12.000, envío de vuelta $12.000, empaque nuevo $4.000 y tu hora en el cambio $6.000: $34.000 que salen de tu ganancia.\nAnota cada cambio como gasto y ves cuánto te cuestan al mes. {CTA}\n" + HT + " #TiendaOnline")

add(d, "03-historia", {"layout": "lista", "formato": "historia", "tema": "claro", "kicker": "Señales",
    "titulo": "3 señales de que tus cuentas **necesitan orden**",
    "items": [{"texto": "No sabes qué producto te deja más", "tipo": "x"}, {"texto": "Pagas lo de la casa con la caja", "tipo": "x"}, {"texto": "Te enteras tarde de lo que vence", "tipo": "x"}],
    "cta": CTA_Q, "tam": "grande"},
    "objeciones", "lista de señales con ✕", "3 señales de que tus cuentas necesitan orden", "No sabes qué producto te deja más",
    "lista con ✕, claro (historia)",
    M("Bind México, «¿Piezas repetidas entre sucursales?»", AL + "1737808481092468", "la señal concreta de desorden como pregunta que el dueño reconoce"))

# ---------------- SÁBADO 26 ----------------
d = "2026-12-26"
add(d, "01-historia", {"layout": "pregunta", "formato": "historia", "tema": "menta", "kicker": "26 de diciembre",
    "titulo": "Hoy es 26: ¿ya sabes **cuánto te dejó la Navidad**?",
    "sub": "Ventas del 20 al 24, menos lo que compraste para venderlas.",
    "cta": CTA_Q},
    "ganancia-real", "pregunta del día después", "Hoy es 26: ¿ya sabes cuánto te dejó la Navidad?", "Hoy es 26",
    "pregunta, menta, pregunta enorme (historia)",
    M("Kame ERP, «¿Vendes y no ves la plata?»", AL + "2188149522096261", "la pregunta del dolor, puesta el día después de las ventas fuertes"))

add(d, "04-post", {"layout": "pizarra", "formato": "post", "tema": "blanco", "kicker": "Meta de enero",
    "titulo": "¿Quieres que te queden **$2.000.000 en enero**?",
    "lineas": [["Lo que quieres ganar", "$2.000.000"], ["Gastos fijos del mes", "+$1.200.000"], ["Entre tu margen", "÷ 40 %"], ["Lo que debes vender", "$8.000.000", "res"]],
    "nota": "La meta no es vender más.\nEs saber cuánto vender.",
    "cta": CTA_P},
    "educacion", "meta de enero en una cuenta", "¿Quieres que te queden $2.000.000 en enero?", "Tu meta de ventas sale de una cuenta.",
    "pizarra, blanco, cuenta con resultado en círculo",
    M("Kame ERP, masterclass «Flujo de caja»", AL + "1508769877829201", "enseñar la cuenta paso a paso, en una pizarra en vez de una clase"),
    "Tu meta de ventas sale de una cuenta.\nSi quieres que te queden $2.000.000 y tus fijos son $1.200.000, suma $3.200.000 y divide entre tu margen (40 %): necesitas vender $8.000.000 en enero.\nCon tu margen real en Kentra, la meta es tuya, no un número al aire. {CTA}\n" + HT + " #Metas")

add(d, "02-carrusel", {"layout": "carrusel", "formato": "post", "tema": "claro", "slides": [
    {"layout": "portada", "tema": "claro", "kicker": "Salón de uñas", "titulo": "Un servicio de $30.000: **lo que te queda**", "sub": "5 costos que salen de cada cita.", "visual": "none", "sinPildora": True},
    {"layout": "valor", "tema": "verdeoscuro", "num": 1, "titulo": "Los materiales", "texto": "Esmalte, base, lima, algodón y removedor, por cita.", "ejemplo": {"filas": [["Cobras", "$30.000"], ["Materiales", "−$4.000", "rojo"]]}},
    {"layout": "valor", "tema": "claro", "num": 2, "titulo": "La comisión de quien atiende", "texto": "Si trabajas con una manicurista al 40 %, es su parte.", "ejemplo": {"filas": [["Comisión 40 %", "−$12.000", "rojo"]]}},
    {"layout": "valor", "tema": "verdeoscuro", "num": 3, "titulo": "El local, por cita", "texto": "Arriendo y servicios de $1.250.000 entre 250 citas al mes.", "ejemplo": {"filas": [["Local por cita", "−$5.000", "rojo"]]}},
    {"layout": "valor", "tema": "claro", "num": 4, "titulo": "Lo que se gasta sin verse", "texto": "Toallas, lavandería y desinfección.", "ejemplo": {"filas": [["Lavandería y aseo", "−$1.500", "rojo"]]}},
    {"layout": "valor", "tema": "verdeoscuro", "num": 5, "titulo": "Lo que te queda", "texto": "Suma todo y réstalo del precio.", "ejemplo": {"filas": [["Cobras", "$30.000"], ["Costos", "−$22.500", "rojo"], ["Te queda", "$7.500", "verde"]]}, "cierre": "No son $26.000: son **$7.500** por cita."},
    {"layout": "lista", "tema": "claro", "kicker": "Así lo llevas en Kentra", "titulo": "Cada cita, **con su cuenta**", "items": ["Servicios como ventas", "Comisiones como gasto aparte", "Margen real del mes"]},
    cierre_mascota("verde", "Cada cita,\ncon su cuenta.", ["Materiales", "Comisión y local", "Lo que queda"])]},
    "verticales", "salón de uñas: lo que deja un servicio", "Un servicio de $30.000: lo que te queda", "El servicio cuesta $30.000. Tuyos no son $26.000.",
    "carrusel: portada claro sin visual + valor verde oscuro/claro + lista claro + mascota verde",
    M("Bind México, titular por oficio («¿Nombres distintos p/ una pieza?»)", AL + "1663326508608039", "hablarle a un oficio concreto con su propio desglose (patrón de Sky: desglose de un negocio de barrio)"),
    "El servicio cuesta $30.000. Tuyos no son $26.000.\nEn el carrusel: materiales $4.000, comisión del 40 % $12.000, local $5.000 por cita y lavandería $1.500. Al dueño del salón le quedan $7.500 por cita.\nCon cada servicio y comisión anotados, ves tu margen real del mes. {CTA}\n" + HT + " #SalonDeBelleza #Uñas")

add(d, "05-post", {"layout": "dato", "formato": "post", "tema": "navy",
    "titulo": "Enero vende menos. **Tus fijos, no.**",
    "filas": [{"label": "Diciembre", "valor": "$8.000.000", "color": "gris"}, {"label": "Enero (−35 %)", "valor": "$5.200.000", "color": "gris"}, {"label": "Fijos", "valor": "$3.200.000", "color": "rojo", "grande": True, "nota": "Arriendo y nómina no bajan en enero"}],
    "cierre": "Guarda hoy una parte de diciembre para enero.",
    "cta": CTA_P},
    "ganancia-real", "dato: diciembre vs enero", "Enero vende menos. Tus fijos, no.", "Diciembre paga parte de enero.",
    "dato, navy, filas de cifras",
    M("Kame ERP, «Evita problemas de liquidez en tu negocio»", AL + "2151904415424083", "la caída de caja después de temporada, mostrada en tres cifras"),
    "Diciembre paga parte de enero.\nSi en diciembre vendiste $8.000.000 y enero cae 35 %, vendes $5.200.000. El arriendo y la nómina siguen en $3.200.000.\nCon tus fijos anotados en Kentra sabes cuánto guardar hoy. {CTA}\n" + HT + " #Pymes")

add(d, "03-historia", {"layout": "reto", "formato": "historia", "tema": "verde", "kicker": "Reto",
    "titulo": "Vendes $10.000.000 al 30 %. **¿Qué te deja más?**",
    "opciones": [{"texto": "Subir el precio 5 %", "ok": True}, {"texto": "Vender 5 % más"}, {"texto": "Lo mismo"}],
    "nota": "Precio +5 %: ganas $500.000 más. Volumen +5 %: $150.000.",
    "cta": CTA_Q},
    "educacion", "reto precio vs volumen", "¿Qué te deja más: subir el precio 5 % o vender 5 % más?", "Vendes $10.000.000 al 30 %",
    "reto, verde, opciones A/B/C (historia)",
    M("Alegra, «Decisiones basadas en datos reales»", AL + "1840768483484462", "decidir con la cuenta y no con la intuición, en un reto de dos caminos"))

# ---------------- DOMINGO 27 ----------------
d = "2026-12-27"
add(d, "01-historia", {"layout": "mito", "formato": "historia", "tema": "menta", "kicker": "Mito o realidad",
    "titulo": "Pequeño también cuenta",
    "mito": "«Mi negocio es muy pequeño para llevar cuentas.»",
    "realidad": "Entre más pequeño, menos margen para errores. Si mueve dinero cada mes, necesita su cuenta.",
    "cta": CTA_H},
    "objeciones", "mito vs realidad", "«Mi negocio es muy pequeño para llevar cuentas»", "Pequeño también cuenta",
    "mito, menta, mito tachado y realidad (historia)",
    M("Bind México, «¿Facturar al contratista es un lío?»", AL + "1148263577793556", "nombrar la objeción del dueño como pregunta y derribarla con una frase"))

add(d, "04-post", {"layout": "precio", "formato": "post", "tema": "claro", "kicker": "Para empezar 2027",
    "titulo": "Tu año, **importado por KentrAI**",
    "plan": "Arranque Inteligente", "precio": "US$29", "periodo": "pago único",
    "nota": "Incluye la radiografía financiera y un plan de 90 días con 3 acciones.",
    "items": ["Extractos de cualquier banco", "Facturas en PDF, foto o Excel", "Todo categorizado"],
    "cta": CTA_P},
    "precio", "precio de un add-on", "Tu año, importado por KentrAI", "No tienes que anotar el año a mano.",
    "precio, claro, plan con precio grande (post)",
    M("Alegra, «Alegra Bot: tu asistente digital con IA»", AL + "1134414779350389", "la IA que hace el trabajo pesado, con precio a la vista"),
    "No tienes que anotar el año a mano.\nCon el Arranque Inteligente, KentrAI importa tus extractos y facturas (PDF, fotos, Excel o CSV de cualquier banco), los categoriza y te entrega la radiografía financiera con un plan de 90 días. US$29, pago único.\nEmpiezas 2027 con tus números ordenados. {CTA}\n" + HT + " #InteligenciaArtificial")

add(d, "02-carrusel", {"layout": "carrusel", "formato": "post", "tema": "verdeoscuro", "slides": [
    {"layout": "portada", "tema": "verdeoscuro", "kicker": "Gastos hormiga", "titulo": "5 gastos hormiga que **se comen tu ganancia**", "sub": "Pequeños cada día. Grandes al final del mes.", "visual": "none", "sinPildora": True},
    {"layout": "valor", "tema": "claro", "num": 1, "titulo": "Los domicilios que pagas tú", "texto": "El envío de $5.000 que absorbes para no perder la venta.", "ejemplo": {"filas": [["2 al día, 30 días", "$300.000", "rojo"]]}},
    {"layout": "valor", "tema": "verdeoscuro", "num": 2, "titulo": "Las bolsas y empaques", "texto": "$1.200 por venta en bolsa, cinta y caja que no están en tu precio.", "ejemplo": {"filas": [["150 ventas al mes", "$180.000", "rojo"]]}},
    {"layout": "valor", "tema": "claro", "num": 3, "titulo": "Las recargas y datos", "texto": "El plan del celular con el que atiendes pedidos.", "ejemplo": {"filas": [["Al mes", "$60.000", "rojo"]]}},
    {"layout": "valor", "tema": "verdeoscuro", "num": 4, "titulo": "El café y el almuerzo del día", "texto": "$12.000 al día. Si sale de la caja, es un gasto del negocio.", "ejemplo": {"filas": [["26 días al mes", "$312.000", "rojo"]]}},
    {"layout": "valor", "tema": "claro", "num": 5, "titulo": "Las suscripciones olvidadas", "texto": "Apps y programas que ya no usas y se cobran solos.", "ejemplo": {"filas": [["2 apps, al mes", "$48.000", "rojo"], ["Las 5, al mes", "$900.000", "rojo"]]}, "cierre": "**$900.000** al mes, sin una sola compra grande."},
    {"layout": "lista", "tema": "verdeoscuro", "kicker": "Así lo llevas en Kentra", "titulo": "Lo pequeño, **a la vista**", "items": ["Cada gasto con su categoría", "Cuánto suma cada categoría al mes", "Reglas que clasifican solas"]},
    cierre_mascota("verde", "Que nada se\nvaya sin verse.", ["Gastos por categoría", "Total del mes", "Lo que queda"])]},
    "educacion", "gastos hormiga del negocio", "5 gastos hormiga que se comen tu ganancia", "Ninguno parece grande.",
    "carrusel: portada verde oscuro sin visual + valor claro/verde oscuro + lista verde oscuro + mascota verde",
    M("Alegra, «Reportes de ventas claros y simples»", AL + "1710037877202142", "ver el gasto por categoría con claridad, aplicado a los gastos pequeños"),
    "Ninguno parece grande.\nEn el carrusel: domicilios que absorbes ($300.000), empaques ($180.000), recargas ($60.000), café y almuerzo de la caja ($312.000) y apps sin usar ($48.000). Juntos: $900.000 al mes.\nEn Kentra cada gasto va a su categoría y ves cuánto suma cada una. {CTA}\n" + HT + " #GastosHormiga")

add(d, "05-post", {"layout": "tip", "formato": "post", "tema": "navy", "kicker": "Cobros de enero",
    "titulo": "3 formas de **cobrar más rápido** en enero",
    "items": ["Pide un anticipo al tomar el pedido", "Pon fecha de pago en cada cuenta", "Escribe un día antes de que venza"],
    "cierre": "Lo que te deben no paga el arriendo hasta que entra.",
    "cta": CTA_P},
    "educacion", "tip numerado", "3 formas de cobrar más rápido en enero", "En enero cada peso que te deben cuenta.",
    "tip, navy, pasos numerados (post)",
    M("Siigo Pay, «Recibe tus pagos más rápido»", AL + "2113544066191363", "la promesa de cobrar más rápido, convertida en 3 hábitos"),
    "En enero cada peso que te deben cuenta.\nTres hábitos: anticipo al tomar el pedido, fecha de pago en cada cuenta por cobrar y un recordatorio un día antes de que venza.\nEn Kentra cada cuenta por cobrar tiene su fecha y su saldo pendiente. {CTA}\n" + HT + " #Cobranza")

add(d, "03-historia", {"layout": "captura", "formato": "historia", "tema": "noche", "kicker": "Resultados",
    "titulo": "Diciembre casi cerrado: **¿ganando o perdiendo?**",
    "sub": "Ingresos, gastos y margen del mes, en una pantalla.",
    "captura": "movil-resultados-dic.png", "recorte": "600px", "anchoCel": 800, "cta": CTA_H},
    "funcionalidades", "captura real: Resultados de diciembre", "Diciembre casi cerrado: ¿ganando o perdiendo?", "Diciembre casi cerrado",
    "captura, noche, celular grande con la pantalla real",
    M("Alegra, «Tu cuenta te espera»", AL + "1640530910653069", "invitar a volver a mirar la cuenta, con el resultado del mes a la vista"))

if __name__ == "__main__":
    dias = sys.argv[1:] or sorted({k[0] for k in P})
    for (f, a), v in sorted(P.items()):
        if f not in dias: continue
        os.makedirs(f"piezas/{f}", exist_ok=True)
        with open(f"piezas/{f}/{a}.json", "w") as fh: json.dump(v["json"], fh, ensure_ascii=False, indent=1)
    meta = {f"{f}/{a}": {k: v[k] for k in v if k != "json"} | {"tipo": v["json"]["formato"] if v["json"]["layout"] != "carrusel" else "carrusel", "layout": v["json"]["layout"], "n": len(v["json"].get("slides", [])) or 1} for (f, a), v in P.items()}
    json.dump(meta, open("/tmp/meta-semana.json", "w"), ensure_ascii=False, indent=1)
    print(len(P), "piezas;", sum(1 for k in P if k[0] in dias), "escritas")
