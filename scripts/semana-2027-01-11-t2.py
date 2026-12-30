#!/usr/bin/env python3
# Semana del 11 ene 2027, tanda 2 (mié 13 y jue 14) (Balvin, Creativo Kentra). Escribe los JSON de piezas/<fecha>/ y un manifiesto con los metadatos de QA.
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

# ---------- MIÉRCOLES 13 ----------
d = "2027-01-13"
add(d, "01-historia", {"layout": "mito", "formato": "historia", "tema": "menta", "kicker": "Mito o realidad",
    "mito": "«Para llevar mis cuentas necesito saber de finanzas.»",
    "realidad": "Con tres números ya las llevas: lo que entró, lo que salió y lo que te quedó. Eso lo sabes hoy.",
    "nota": "Empezar es más simple que aprender.", "cta": CTA_H},
    "objeciones", "mito en una línea contra una idea común", "Para llevar cuentas necesito saber de finanzas", "«Para llevar mis cuentas",
    "mito, menta, mito y realidad con cierre",
    M("@mister_krax en TikTok, hablarle al dueño con su duda en el primer segundo", TT + "mister_krax/video/7721250841377656072", "abrir con la duda exacta del dueño y contestarla sin tecnicismos"))
add(d, "04-post", {"layout": "recibo", "formato": "post", "tema": "marfil", "kicker": "Una venta",
    "titulo": "Una camiseta de 45.000 pesos, **en un recibo**", "negocio": "Venta",
    "items": [["Precio", "45.000 pesos"], ["Prenda", "−22.000 pesos"], ["Empaque y pago", "−3.100 pesos"], ["Envío", "−6.000 pesos"]],
    "total": ["Te queda", "13.900 pesos"], "cta": CTA_P},
    "ganancia-real", "recibo de una venta con resta hasta la cifra final", "Una camiseta de 45.000 pesos, en un recibo", "Una camiseta de 45.000 pesos",
    "recibo, marfil, cinco filas y total",
    M("@nolosabias2 en Instagram, el caso del flete que resta gastos uno a uno", IGR + "DhRCyJuzu0t", "restar cada gasto hasta mostrar lo que de verdad queda"),
    "Una camiseta de 45.000 pesos no te deja 45.000 pesos.\nDescuenta la prenda, el empaque, la comisión de pago y el envío: te quedan 13.900 pesos, un 31 %.\nMira cada venta así. {CTA}\n" + HT + " #Margen")
add(d, "02-carrusel", {"layout": "carrusel", "formato": "post", "tema": "marfil", "slides": [
    {"layout": "portada", "tema": "marfil", "kicker": "Margen", "titulo": "5 gastos pequeños que **se comen tu margen**", "sub": "Una venta de 20.000 pesos, sin rodeos.", "visual": "none", "sinPildora": True},
    {"layout": "valor", "tema": "navy", "num": 1, "titulo": "El empaque", "texto": "Bolsa, caja y cinta: casi nadie lo anota.", "ejemplo": {"filas": [["Venta", "20.000 pesos"], ["Costo del producto", "−11.000 pesos", "rojo"], ["Empaque", "−900 pesos", "rojo"]]}},
    {"layout": "valor", "tema": "claro", "num": 2, "titulo": "La comisión de pago", "texto": "Cada pago con tarjeta o enlace cobra un porcentaje.", "ejemplo": {"filas": [["Comisión del 3,5 %", "−700 pesos", "rojo"]]}},
    {"layout": "valor", "tema": "navy", "num": 3, "titulo": "El mensaje que atrae la venta", "texto": "La publicidad también se reparte entre las ventas.", "ejemplo": {"filas": [["Publicidad por venta", "−1.200 pesos", "rojo"]]}},
    {"layout": "valor", "tema": "claro", "num": 4, "titulo": "Las devoluciones", "texto": "Una de cada diez vuelve: su costo se reparte.", "ejemplo": {"filas": [["Devoluciones por venta", "−600 pesos", "rojo"]]}},
    {"layout": "valor", "tema": "navy", "num": 5, "titulo": "El transporte del surtido", "texto": "Llevar la mercancía al local también cuesta.", "ejemplo": {"filas": [["Transporte por venta", "−800 pesos", "rojo"], ["Margen que te queda", "4.800 pesos"]]}},
    {"layout": "ui", "tema": "claro", "kicker": "Así lo ves en Kentra", "titulo": "Cada gasto pequeño, **a la vista**", "sub": "100 ventas: lo que entró, lo que salió y lo que quedó.", "app": {"negocio": "Tienda Esquina Nova", "mes": "100 ventas", "ingresos": "$2.000.000", "gastos": "$1.520.000", "etiqueta": "Ganancia", "ganancia": "$480.000", "barras": [100, 76], "rojo": [1]}},
    cierre_mascota("verde", "Que ningún gasto\npequeño se te pase.", ["Cada gasto anotado", "Tu margen real", "Tu ganancia"])]},
    "educacion", "cinco gastos pequeños que reducen el margen de una venta", "5 gastos pequeños que se comen tu margen", "5 gastos pequeños que",
    "carrusel: portada marfil sin visual + valor navy/claro + ui claro + mascota verde",
    M("@mundoinexplika en Instagram, cuenta apilada con la cifra visible desde el segundo 0", IGR + "DhRTMMPhSJN", "apilar cada costo pequeño hasta la cifra que queda"),
    "Una venta de 20.000 pesos con un producto de 11.000 pesos parece dejar 9.000 pesos.\nPero el empaque, la comisión de pago, la publicidad, las devoluciones y el transporte suman 4.200 pesos: el margen real es 4.800 pesos.\nAnota cada gasto pequeño. {CTA}\n" + HT + " #Margen")
add(d, "05-post", {"layout": "meme2", "formato": "post", "tema": "navy", "kicker": "Enero",
    "arriba": {"texto": "Yo, el 2 de enero, con la billetera llena y planes de orden:", "globo": "Este año anoto todo", "objeto": "billetera", "figura": "app"},
    "abajo": {"texto": "Yo, en la tercera semana, con la bolsa de recibos sin abrir:", "globo": "¿Y esto qué era?", "objeto": "bolsa", "figura": "telefono", "confuso": True},
    "cta": CTA_P},
    "marca", "meme de dos paneles: el plan de enero contra los recibos sin anotar", "Lo que planeé en enero, lo que anoté", "Yo, el 2 de enero,",
    "meme2, navy, dos paneles billetera y bolsa",
    M("Anuncio de test de inventario de Bind México, entrada con humor de caos contra orden", AL + "1207096221767281", "contrastar el plan ordenado con el caos real en dos escenas"),
    "El 2 de enero todos anotamos todo. En la tercera semana, la bolsa de recibos ya manda.\nUna cifra al día basta para no perder el hilo. {CTA}\n" + HT)
add(d, "03-historia", {"layout": "pregunta", "formato": "historia", "tema": "verde", "kicker": "Restaurantes",
    "titulo": "¿Cuánto deja **un almuerzo de 18.000 pesos?**",
    "sub": "Producto, gas, ayudante y empaque: súmalos y mira lo que queda.", "cta": CTA_Q},
    "verticales", "pregunta de oficio con un producto cotidiano", "¿Cuánto deja un almuerzo de 18.000 pesos?", "¿Cuánto deja un almuerzo",
    "pregunta, verde, pregunta de oficio con cuatro costos",
    M("@juradonegocios en TikTok, tema de cuánto cobrar y cuánto te queda", TT + "juradonegocios/video/7721525678201425165", "poner el precio de un producto de barrio frente a lo que de verdad deja"))
# ---------- JUEVES 14 ----------
d = "2027-01-14"
add(d, "01-historia", {"layout": "captura", "formato": "historia", "tema": "claro", "kicker": "Resultados",
    "titulo": "Tu mes en **una pantalla**", "sub": "Lo que entró, lo que salió y lo que quedó.",
    "captura": "movil-resultados-dic.png", "recorte": "0", "cta": CTA_H},
    "funcionalidades", "pantalla real de Resultados como prueba", "Tu mes en una pantalla", "Tu mes en una",
    "captura, claro, pantalla de Resultados con titular",
    M("Anuncio de asistente que interpreta números, panel que resume el mes", AL + "4536972789848009", "mostrar una pantalla que resume el mes sin explicación larga"))
add(d, "04-post", {"layout": "antes", "formato": "post", "tema": "blanco", "kicker": "Cierre del día",
    "titulo": "Cierre del día: **40 minutos / 4 minutos**",
    "antes": {"titulo": "Con libreta", "items": ["Sumas ventas a mano", "Buscas el recibo perdido", "Dudas del total"]},
    "despues": {"titulo": "Con Kentra", "items": ["Todo anotado en el día", "El total, a la vista", "Cierras y te vas"]},
    "cta": CTA_P},
    "ganancia-real", "comparativa de tiempo en el cierre del día", "Cierre del día: 40 minutos / 4 minutos", "Cierre del día: 40",
    "antes, blanco, dos columnas con tres puntos",
    M("@mundoinexplika en Instagram, contraste de dos escalas con tiempos visibles", IGR + "DhRTMMPhSJN", "contrastar dos tiempos con la misma tarea"),
    "Cerrar el día con libreta puede tomar 40 minutos. Con las ventas anotadas en el día, el cierre toma 4 minutos.\nMira lo que queda y sigue con tu noche. {CTA}\n" + HT)
add(d, "02-carrusel", {"layout": "carrusel", "formato": "post", "tema": "claro", "slides": [
    {"layout": "portada", "tema": "verde", "kicker": "Precios", "titulo": "Cómo poner precio **sin adivinar**", "sub": "Cuatro pasos con un producto de 10.000 pesos de costo.", "visual": "none", "sinPildora": True},
    {"layout": "valor", "tema": "claro", "num": 1, "titulo": "Suma lo que te cuesta", "texto": "Producto, empaque y envío en una sola cifra.", "ejemplo": {"filas": [["Producto", "8.000 pesos"], ["Empaque", "700 pesos"], ["Envío", "1.300 pesos"], ["Costo total", "10.000 pesos"]]}},
    {"layout": "valor", "tema": "blanco", "num": 2, "titulo": "Decide lo que debe quedarte", "texto": "Un porcentaje del precio final, no del costo.", "ejemplo": {"filas": [["Quieres que te quede", "30 % del precio"]]}},
    {"layout": "valor", "tema": "claro", "num": 3, "titulo": "Divide, no sumes", "texto": "Costo entre 0,70: 10.000 ÷ 0,70.", "ejemplo": {"filas": [["Precio", "14.300 pesos"]]}},
    {"layout": "valor", "tema": "blanco", "num": 4, "titulo": "La trampa de sumar 30 %", "texto": "Si le sumas 30 % al costo, el precio es 13.000 pesos y te quedan 3.000 pesos: solo el 23 % de lo que cobras.", "ejemplo": {"filas": [["Precio sumando 30 %", "13.000 pesos"], ["Te queda", "23 %"]]}},
    {"layout": "valor", "tema": "claro", "num": 5, "titulo": "Pruébalo con un descuento", "texto": "Con 10 % de descuento sobre 14.300 pesos.", "ejemplo": {"filas": [["Cobras", "12.870 pesos"], ["Te queda", "2.870 pesos"]]}},
    {"layout": "ui", "tema": "marfil", "kicker": "Así lo ves en Kentra", "titulo": "Tu precio, **con su ganancia**", "sub": "100 ventas a 14.300 pesos: lo que entró y lo que quedó.", "app": {"negocio": "Tienda Pasos", "mes": "100 ventas", "ingresos": "$1.430.000", "gastos": "$1.000.000", "etiqueta": "Ganancia", "ganancia": "$430.000", "barras": [100, 70], "rojo": [1]}},
    cierre_mascota("navy", "Pon precio\ncon la cuenta hecha.", ["Costo total", "Tu porcentaje", "Tu ganancia"])]},
    "educacion", "pasos para poner precio con un porcentaje de ganancia sobre el precio", "Cómo poner precio sin adivinar", "Cómo poner precio sin",
    "carrusel: portada verde sin visual + valor claro/blanco + ui marfil + mascota navy",
    M("@capazeroo en TikTok, tabla de precios que hace trampa", TT + "capazeroo/video/7721525839736737031", "mostrar la trampa de sumar un porcentaje al costo con una tabla"),
    "Un producto de 10.000 pesos de costo no se cobra a 13.000 pesos si quieres que te quede el 30 %.\nSi divides el costo entre 0,70 el precio es 14.300 pesos y la ganancia sí queda en 30 %.\nHaz la cuenta con tus productos. {CTA}\n" + HT + " #Precios")
add(d, "05-post", {"layout": "dato", "formato": "post", "tema": "navy", "kicker": "Descuentos",
    "titulo": "100.000 pesos con descuento: **¿cuánto queda?**",
    "filas": [{"label": "Vendes", "valor": "100.000 pesos", "color": "gris"}, {"label": "Costos", "valor": "−70.000 pesos", "color": "rojo"}, {"label": "Rebaja", "valor": "−15.000 pesos", "color": "rojo"}],
    "cierre": "Quedan **15.000 pesos**: la mitad.", "cta": CTA_P},
    "educacion", "dato grande con cifra al cierre sobre el efecto de un descuento", "100.000 pesos con descuento: ¿cuánto queda?", "100.000 pesos con descuento:",
    "dato, navy, tres filas y cifra final",
    M("@juradonegocios en TikTok, prohibición sobre el precio con tensión social", TT + "juradonegocios/video/7721525678201425165", "mostrar el costo escondido de ceder en el precio"),
    "Un descuento de 15 % parece pequeño, pero si tus costos son 70.000 pesos de cada 100.000 pesos, pasas de ganar 30.000 pesos a ganar 15.000 pesos.\nAntes de dar un descuento, haz la cuenta. {CTA}\n" + HT + " #Precios")
add(d, "03-historia", {"layout": "reto", "formato": "historia", "tema": "menta", "kicker": "Reto",
    "titulo": "Un tinte de 90.000 pesos usa 35.000 pesos de producto y 20.000 pesos de ayudante. **¿Cuánto te deja?**",
    "opciones": [{"texto": "55.000 pesos"}, {"texto": "35.000 pesos", "ok": True}, {"texto": "20.000 pesos"}],
    "nota": "90.000 − 35.000 − 20.000 = 35.000 pesos.", "cta": CTA_Q},
    "verticales", "reto de oficio con cifras de un servicio cotidiano", "¿Cuánto deja un tinte de 90.000 pesos?", "Un tinte de 90.000 pesos",
    "reto, menta, tres opciones con respuesta",
    M("@mister_krax en TikTok, pregunta directa al dueño del oficio", TT + "mister_krax/video/7721250841377656072", "preguntar a un dueño de oficio con una cuenta que puede resolver"))

def main():
    manifest = []
    for p in P:
        carpeta = os.path.join(ROOT, "piezas", p["fecha"])
        os.makedirs(carpeta, exist_ok=True)
        with open(os.path.join(carpeta, p["archivo"] + ".json"), "w", encoding="utf-8") as f:
            json.dump(p["json"], f, ensure_ascii=False, indent=1)
        j = p["json"]
        manifest.append({k: v for k, v in p.items() if k != "json"} | {"tipo": "carrusel" if j["layout"] == "carrusel" else ("historia" if j["formato"] == "historia" else "post"), "layout": j["layout"], "n_slides": len(j.get("slides", [])) if j["layout"] == "carrusel" else 1})
    with open(os.path.join(ROOT, "scripts", "semana-2027-01-11-t2.manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=1)
    print(len(manifest), "piezas escritas")
main()
