#!/usr/bin/env python3
# Semana del 11 ene 2027, tanda 1 (lun 11 y mar 12) (Balvin, Creativo Kentra). Escribe los JSON de piezas/<fecha>/ y un manifiesto con los metadatos de QA.
# Uso: python3 scripts/semana-2027-01-04.py [tanda]   (sin argumento: todas las tandas definidas)
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NB = " "
def nb(o):
    if isinstance(o, str):
        o = re.sub(r"(\d) (?=[A-Za-zÁÉÍÓÚáéíóúñ%])", lambda m: m.group(1) + NB, o)
        o = re.sub(r"\b(del|de|el|al|los|las|en|y|a|o) (?=\d)", lambda m: m.group(1) + NB, o)
        return o
    if isinstance(o, list): return [nb(x) for x in o]
    if isinstance(o, dict): return {k: (nb(v) if k not in ("captura", "recorte", "layout", "tema", "formato", "mascota", "figura", "visual", "objeto") else v) for k, v in o.items()}
    return o

CTA_H = {"texto": "Entra a kentra.pro y empieza hoy", "boton": True}
CTA_Q = {"texto": "kentra.pro/quiz", "boton": True}
CTA_P = {"texto": "Entra a kentra.pro y empieza hoy", "boton": False}
HT = "#Kentra #FinanzasParaNegocios #Emprendedores"
AL = "https://www.facebook.com/ads/library/?id="
IGR = "https://www.instagram.com/reel/"
TT = "https://www.tiktok.com/@"
P = []
def M(ref, url, tomo): return {"referencia": ref, "url": url, "que_tomo": tomo}
def add(fecha, archivo, j, pilar, formato, gancho, primera, estilo, modela, caption=""):
    P.append(dict(fecha=fecha, archivo=archivo, json=nb(j), pilar=pilar, formato=formato, gancho=gancho,
                  primera_linea=primera, estilo=estilo, modela=modela, caption=nb(caption) if caption else ""))
def cierre_mascota(tema, titulo, items):
    return {"layout": "mascota", "tema": tema, "titulo": titulo, "items": items, "mascota": "telefono", "tam": "media", "cta": CTA_H}


def NOTE(*a): pass
SOY = "Calcula lo que deja cada venta."
# ---------- LUNES 11 ----------
d = "2027-01-11"
add(d, "01-historia", {"layout": "chat", "formato": "historia", "tema": "claro", "kicker": "KentrAI",
    "titulo": "Pregúntale a **tu semana**", "nombre": "KentrAI",
    "chat": [["yo", "¿Cuánto vendí la semana pasada?", "08:01"], ["cliente", "Vendiste 4.200.000 pesos.", "08:01"], ["yo", "¿Y cuánto me quedó?", "08:02"], ["cliente", "Te quedaron 1.150.000 pesos: el 27 %.", "08:02"]],
    "cierre": "Respuestas con tus propios números.", "cta": CTA_H},
    "funcionalidades", "conversación con el asistente sobre la semana", "Pregúntale a tu semana", "Pregúntale a tu semana",
    "chat, claro, conversación con KentrAI sobre ventas y lo que queda",
    M("Anuncio de asistente que interpreta tus números", AL + "4536972789848009", "un asistente que responde con la cifra exacta en pocas líneas"))
add(d, "04-post", {"layout": "dato", "formato": "post", "tema": "claro", "kicker": "Domicilios",
    "titulo": "Un domicilio de 12.000 pesos: **¿cuánto te queda?**",
    "filas": [{"label": "Cobras", "valor": "12.000 pesos", "color": "gris"}, {"label": "Producto", "valor": "−5.200 pesos", "color": "rojo"}, {"label": "Envío", "valor": "−3.700 pesos", "color": "rojo"}],
    "cierre": "Te quedan **3.100 pesos**. El 26 %.", "cta": CTA_P},
    "ganancia-real", "resta de costos uno a uno hasta la cifra final", "Un domicilio de 12.000 pesos: ¿cuánto te queda?", "Un domicilio de 12.000 pesos",
    "dato, claro, tres filas y cifra final",
    M("@nolosabias2 en Instagram, el caso del flete que resta gastos uno a uno", IGR + "DhRCyJuzu0t", "restar cada gasto en pantalla hasta llegar a lo que de verdad queda"),
    "Un domicilio de 12.000 pesos no deja 12.000 pesos.\nCobras 12.000 pesos, el producto cuesta 5.200 pesos y el envío con el empaque 3.700 pesos: te quedan 3.100 pesos, un 26 %.\nCalcula lo que deja cada venta. {CTA}\n" + HT + " #Margen")
add(d, "02-carrusel", {"layout": "carrusel", "formato": "post", "tema": "claro", "slides": [
    {"layout": "portada", "tema": "claro", "kicker": "Inversión", "titulo": "Compraste 600.000 pesos de mercancía. **¿Cuándo la recuperas?**", "sub": "Una cuenta en 5 pasos.", "visual": "none", "sinPildora": True},
    {"layout": "valor", "tema": "navy", "num": 1, "titulo": "Lo que pagaste", "texto": "100 unidades compradas antes de vender la primera.", "ejemplo": {"filas": [["Mercancía", "600.000 pesos"]]}},
    {"layout": "valor", "tema": "claro", "num": 2, "titulo": "Lo que deja cada unidad", "texto": "Precio de venta menos lo que te costó.", "ejemplo": {"filas": [["Vendes a", "10.000 pesos"], ["Te costó", "−6.000 pesos", "rojo"], ["Te deja", "4.000 pesos"]]}},
    {"layout": "valor", "tema": "navy", "num": 3, "titulo": "Cuándo recuperas lo pagado", "texto": "Cuando las ventas igualan la inversión: 600.000 ÷ 10.000.", "ejemplo": {"filas": [["Unidades vendidas", "60"], ["Ventas", "600.000 pesos"]]}},
    {"layout": "valor", "tema": "claro", "num": 4, "titulo": "Cuántos días toma", "texto": "Divide las unidades entre lo que vendes al día.", "ejemplo": {"filas": [["Vendes al día", "5 unidades"], ["Días para recuperar", "12 días"]]}},
    {"layout": "valor", "tema": "navy", "num": 5, "titulo": "Lo que queda al vender todo", "texto": "Desde la unidad 61, lo que entra es ganancia.", "ejemplo": {"filas": [["Ventas", "1.000.000 pesos"], ["Inversión", "−600.000 pesos", "rojo"], ["Ganancia", "400.000 pesos"]]}},
    {"layout": "ui", "tema": "marfil", "kicker": "Así lo ves en Kentra", "titulo": "Tu inversión, **ya calculada**", "sub": "Ventas, costo y lo que quedó en una pantalla.", "app": {"negocio": "Tienda Nube Verde", "mes": "Lote", "ingresos": "$1.000.000", "gastos": "$600.000", "etiqueta": "Ganancia", "ganancia": "$400.000", "barras": [100, 60], "rojo": [1]}},
    cierre_mascota("verde", "Sabe cuándo\nrecuperas lo que invertiste.", ["Ventas de cada lote", "Costo anotado", "Tu ganancia"])]},
    "educacion", "cuenta de recuperación de una inversión en 5 pasos", "Compraste 600.000 pesos de mercancía. ¿Cuándo la recuperas?", "Compraste 600.000 pesos de mercancía.",
    "carrusel: portada claro sin visual + valor navy/claro alternado + ui marfil + mascota verde",
    M("@mundoinexplika en Instagram, explainer con la cifra de inversión en el segundo 0", IGR + "DhRTMMPhSJN", "abrir con la cifra de inversión y contar en cuánto se recupera"),
    "Compraste 600.000 pesos de mercancía. ¿Cuándo la recuperas?\nSi cada unidad deja 4.000 pesos y vendes a 10.000 pesos, recuperas la inversión al vender 60 unidades. A 5 por día, en 12 días.\nHaz la cuenta de tu próximo lote. {CTA}\n" + HT + " #Inversion")
add(d, "05-post", {"layout": "tweet", "formato": "post", "tema": "noche",
    "texto": "El precio amigo **se paga de tu bolsillo.**",
    "pie": "Si te cuesta 17.000 pesos y lo vendes a 20.000 pesos con 15 % de descuento, te quedan 0 pesos.",
    "cta": CTA_P},
    "objeciones", "frase fuerte sobre el precio amigo con la cuenta", "El precio amigo se paga de tu bolsillo", "El precio amigo se paga",
    "tweet, noche, frase y cuenta en una línea",
    M("@juradonegocios en TikTok, «Nunca permitas el precio amigo»", TT + "juradonegocios/video/7721525678201425165", "una prohibición corta sobre precio con la cuenta que la respalda"),
    "El precio amigo se paga de tu bolsillo.\nSi un producto te cuesta 17.000 pesos y lo vendes a 20.000 pesos con 15 % de descuento, cobras 17.000 pesos: ganas 0 pesos.\nSabe cuánto te queda antes de dar un descuento. {CTA}\n" + HT + " #Precios")
add(d, "03-historia", {"layout": "encuesta", "formato": "historia", "tema": "claro", "kicker": "Encuesta",
    "titulo": "¿Cuánto le **subiste al precio** en enero?",
    "opciones": ["Nada todavía", "Entre 1 % y 5 %", "Más de 5 %"],
    "nota": "Antes de decidir, haz la cuenta de cuánto te queda.", "cta": CTA_Q},
    "educacion", "encuesta abierta sobre subir precios en enero", "¿Cuánto le subiste al precio en enero?", "¿Cuánto le subiste al precio",
    "encuesta, claro, tres opciones",
    M("@mister_krax en TikTok, pregunta abierta a la audiencia sobre sus ventas", TT + "mister_krax/video/7721250841377656072", "una pregunta directa al dueño cuyas respuestas hacen el contenido"))
# ---------- MARTES 12 ----------
d = "2027-01-12"
add(d, "01-historia", {"layout": "split", "formato": "historia", "tema": "verde", "kicker": "Ventas",
    "arriba": {"kicker": "Lo que dice la cabeza", "texto": "«Vendí 10.000.000 de pesos este mes.»", "tam": 62, "play": False},
    "abajo": {"kicker": "Lo que dice la cuenta", "filas": [["Entraron", "10.000.000 pesos"], ["Salieron", "−9.200.000 pesos", "rojo"], ["Quedaron", "800.000 pesos", "res"]]},
    "nota": "Vender mucho no es lo mismo que ganar mucho.", "cta": CTA_Q},
    "ganancia-real", "pantalla dividida: lo que dice la cabeza contra la cuenta", "Vendí 10.000.000 de pesos este mes", "«Vendí 10.000.000 de pesos",
    "split, verde, frase arriba y cuenta abajo",
    M("@suenaencocoteo en TikTok, ingreso contra lo que queda", TT + "suenaencocoteo/video/7721848951439215894", "pantalla dividida entre lo que se factura y lo que queda"))
add(d, "04-post", {"layout": "lista", "formato": "post", "tema": "marfil", "kicker": "Cuando algo cambia",
    "titulo": "Cambió una regla. **¿Qué cuentas rehaces?**",
    "items": ["El margen de cada producto", "El precio mínimo al que vendes", "Lo que apartas cada mes"],
    "cierre": "Cuando algo cambia, vuelve a mirar tu cuenta.", "cta": CTA_P},
    "educacion", "lista de cuentas para rehacer cuando cambia una norma", "Cambió una regla. ¿Qué cuentas rehaces?", "Cambió una regla.",
    "lista, marfil, tres cuentas y cierre",
    M("@mal_menor en TikTok, la noticia explicada como «qué cambia para ti»", TT + "mal_menor/video/7720657967921564935", "traducir una noticia de la semana a lo que significa para la caja del dueño"),
    "Cuando cambia una regla, la cuenta de tu negocio se mueve.\nVuelve a mirar tres cosas: el margen de cada producto, el precio mínimo al que puedes vender y lo que apartas cada mes.\nHazlo con tus cifras al día. {CTA}\n" + HT + " #Pymes")
add(d, "02-carrusel", {"layout": "carrusel", "formato": "post", "tema": "claro", "slides": [
    {"layout": "portada", "tema": "noche", "kicker": "Meta del mes", "titulo": "¿Cuántas ventas necesitas **para ganar 3.000.000 de pesos?**", "sub": "Cuatro cuentas y una cifra por día.", "visual": "none", "sinPildora": True},
    {"layout": "valor", "tema": "claro", "num": 1, "titulo": "Lo que deja cada venta", "texto": "Precio de venta menos lo que cuesta producirla.", "ejemplo": {"filas": [["Vendes a", "25.000 pesos"], ["Te cuesta", "−14.000 pesos", "rojo"], ["Te deja", "11.000 pesos"]]}},
    {"layout": "valor", "tema": "blanco", "num": 2, "titulo": "Tus gastos fijos", "texto": "Lo que pagas aunque no vendas: arriendo y servicios.", "ejemplo": {"filas": [["Gastos fijos", "1.800.000 pesos"]]}},
    {"layout": "valor", "tema": "claro", "num": 3, "titulo": "Suma tu meta", "texto": "Lo que debes cubrir es gastos fijos más lo que quieres ganar.", "ejemplo": {"filas": [["Gastos fijos", "1.800.000 pesos"], ["Meta", "3.000.000 pesos"], ["Por cubrir", "4.800.000 pesos"]]}},
    {"layout": "valor", "tema": "blanco", "num": 4, "titulo": "Divide entre lo que deja cada venta", "texto": "4.800.000 ÷ 11.000, redondeado hacia arriba.", "ejemplo": {"filas": [["Ventas del mes", "437"]]}},
    {"layout": "valor", "tema": "claro", "num": 5, "titulo": "Tradúcelo al día", "texto": "437 ventas entre 30 días.", "ejemplo": {"filas": [["Ventas al día", "15"]]}},
    {"layout": "ui", "tema": "marfil", "kicker": "Así lo ves en Kentra", "titulo": "Tu avance del mes, **sin calculadora**", "sub": "Ingresos, gastos y lo que llevas ganado.", "app": {"negocio": "Estudio Luna", "mes": "Mes", "ingresos": "$10.900.000", "gastos": "$7.900.000", "etiqueta": "Ganancia", "ganancia": "$3.000.000", "barras": [100, 72], "rojo": [1]}},
    cierre_mascota("navy", "Ponle número\na tu meta.", ["Ventas por día", "Gastos fijos", "Tu ganancia"])]},
    "ganancia-real", "cuenta paso a paso de cuántas ventas necesitas para una meta", "¿Cuántas ventas necesitas para ganar 3.000.000 de pesos?", "¿Cuántas ventas necesitas para ganar",
    "carrusel: portada noche sin visual + valor claro/blanco + ui marfil + mascota navy",
    M("@avicola.los.maitenes en Instagram, pregunta retórica y cuenta simple de un negocio", IGR + "DhHM4jwuOnI", "abrir con una pregunta de negocio y resolverla con una cuenta de ingresos menos costos"),
    "¿Cuántas ventas necesitas para ganar 3.000.000 de pesos?\nSi cada venta de 25.000 pesos te deja 11.000 pesos y pagas 1.800.000 pesos de fijos, necesitas 437 ventas al mes: unas 15 por día.\nHaz la cuenta con tu precio. {CTA}\n" + HT + " #Metas")
add(d, "05-post", {"layout": "cita", "formato": "post", "tema": "verde",
    "titulo": "Si diciembre fue duro, **enero no se gana adivinando.**",
    "sub": "Anota esta semana lo que entra y lo que sale. En siete días ya sabes dónde estás.",
    "mascota": "none", "cta": CTA_P},
    "marca", "frase de empatía con el dueño después de diciembre", "Si diciembre fue duro, enero no se gana adivinando", "Si diciembre fue duro,",
    "cita, verde, frase y un paso concreto",
    M("@orlandosinpermiso en Instagram, empatía con el dueño en diciembre", IGR + "DhO4REKxRKB", "validar el cansancio del dueño en el primer segundo, sin vender"),
    "Si diciembre fue duro, enero no se gana adivinando.\nAnota esta semana lo que entra y lo que sale. En siete días ya sabes dónde estás parado.\nEmpieza hoy con tus cuentas. {CTA}\n" + HT + " #Enero")
add(d, "03-historia", {"layout": "lista", "formato": "historia", "tema": "claro", "kicker": "Precios",
    "titulo": "3 preguntas **antes de subir un precio**",
    "items": ["¿Cuánto me cuesta cada unidad?", "¿Cuánto me queda hoy?", "¿Cuánto me quedaría con 5 % más?"],
    "cierre": "Con las tres respuestas decides sin miedo.", "cta": CTA_Q},
    "educacion", "lista de 3 preguntas antes de subir un precio", "3 preguntas antes de subir un precio", "3 preguntas antes de subir",
    "lista, claro, tres preguntas con cierre",
    M("@capazeroo en TikTok, tabla de precios que hace trampa", TT + "capazeroo/video/7721525839736737031", "pocos puntos guardables sobre precios en el primer segundo"))

def main():
    manifest = []
    for p in P:
        carpeta = os.path.join(ROOT, "piezas", p["fecha"])
        os.makedirs(carpeta, exist_ok=True)
        with open(os.path.join(carpeta, p["archivo"] + ".json"), "w", encoding="utf-8") as f:
            json.dump(p["json"], f, ensure_ascii=False, indent=1)
        j = p["json"]
        manifest.append({k: v for k, v in p.items() if k != "json"} | {"tipo": "carrusel" if j["layout"] == "carrusel" else ("historia" if j["formato"] == "historia" else "post"), "layout": j["layout"], "n_slides": len(j.get("slides", []))})
    with open(os.path.join(ROOT, "scripts", "semana-2027-01-11.manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=1)
    print(len(manifest), "piezas escritas")
main()
