#!/usr/bin/env python3
# Semana del 4 ene 2027, tanda 2 (vie 8 a dom 10) (Balvin, Creativo Kentra). Escribe los JSON de piezas/<fecha>/ y un manifiesto con los metadatos de QA.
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
# ---------- VIERNES 8 ----------
d = "2027-01-08"
add(d, "01-historia", {"layout": "pregunta", "formato": "historia", "tema": "menta", "kicker": "Inventario",
    "titulo": "¿Tu inventario dice lo mismo que tu estante?",
    "sub": "El sistema dice 48 unidades. En el estante hay 41. Esas 7 unidades ya se pagaron y no están.", "cta": CTA_Q},
    "funcionalidades", "pregunta de dolor: inventario contra estante", "¿Tu inventario dice lo mismo que tu estante?", "¿Tu inventario dice lo mismo",
    "pregunta, menta, titular y diferencia de unidades",
    M("Anuncio de Alegra, pregunta de un dolor muy concreto", AL + "1415350130672911", "una pregunta corta sobre un dolor concreto, con la cifra que lo prueba"))
add(d, "04-post", {"layout": "mito", "formato": "post", "tema": "blanco", "kicker": "Mito o realidad",
    "mito": "«Si subo 5 % el precio, pierdo clientes.»",
    "realidad": "Con 100 clientes a 20.000 pesos, subir a 21.000 pesos y perder 3 deja 37.000 pesos más al mes.",
    "nota": "100 × 20.000 = 2.000.000 pesos. 97 × 21.000 = 2.037.000 pesos.", "cta": CTA_P},
    "objeciones", "mito vs realidad: subir el precio 5 %", "«Si subo 5 % el precio, pierdo clientes»", "«Si subo 5 % el precio",
    "mito, blanco, mito y realidad con la cuenta abajo",
    M("@fernysuplements1 en TikTok, precio en pantalla con la cuenta que retiene", TT + "fernysuplements1/video/7717802857138851092", "el precio y la cuenta en pantalla desde el primer segundo"),
    "«Si subo 5 % el precio, pierdo clientes.»\nCon 100 clientes a 20.000 pesos entran 2.000.000 pesos. Si subes a 21.000 pesos y se van 3, entran 2.037.000 pesos: 37.000 pesos más.\nHaz tu cuenta antes de decidir. {CTA}\n" + HT + " #Precios")
add(d, "02-carrusel", {"layout": "carrusel", "formato": "post", "tema": "claro", "slides": [
    {"layout": "portada", "tema": "verde", "kicker": "Resultados", "titulo": "Cómo leer tu mes **en 2 minutos**", "sub": "Tres números y un porcentaje.", "visual": "none", "sinPildora": True},
    {"layout": "valor", "tema": "claro", "num": 1, "titulo": "Lo que entró", "texto": "Suma todo lo que vendiste en el mes.", "ejemplo": {"filas": [["Ingresos", "6.459.000 pesos"]]}},
    {"layout": "valor", "tema": "blanco", "num": 2, "titulo": "Lo que salió", "texto": "Costos y gastos juntos, sin dejar nada por fuera.", "ejemplo": {"filas": [["Gastos", "−3.745.000 pesos", "rojo"]]}},
    {"layout": "valor", "tema": "claro", "num": 3, "titulo": "Lo que te quedó", "texto": "Resta lo que salió de lo que entró.", "ejemplo": {"filas": [["Ingresos", "6.459.000 pesos"], ["Gastos", "−3.745.000 pesos", "rojo"], ["Te quedó", "2.714.000 pesos"]]}},
    {"layout": "valor", "tema": "blanco", "num": 4, "titulo": "Tu margen", "texto": "Divide lo que te quedó entre lo que entró: 2.714.000 ÷ 6.459.000.", "ejemplo": {"filas": [["Margen", "42 %"]]}},
    {"layout": "ui", "tema": "marfil", "kicker": "Así lo ves en Kentra", "titulo": "Tu mes, **ya calculado**", "sub": "Ingresos, gastos y lo que te quedó, sin sumar a mano.", "app": {"negocio": "Café La Esquina", "mes": "Mes", "ingresos": "$6.459.000", "gastos": "$3.745.000", "etiqueta": "Ganancia", "ganancia": "$2.714.000", "barras": [100, 58], "rojo": [1]}},
    cierre_mascota("navy", "Lee tu mes\nen dos minutos.", ["Ingresos del mes", "Gastos anotados", "Tu margen"])]},
    "funcionalidades", "tutorial: cómo leer Resultados en 4 pasos", "Cómo leer tu mes en 2 minutos", "Cómo leer tu mes en 2 minutos",
    "carrusel: portada verde sin visual + valor claro/blanco + ui marfil + mascota navy",
    M("Anuncio de asistente que explica tus números", AL + "4536972789848009", "explicar los números del negocio paso a paso"),
    "Cómo leer tu mes en 2 minutos.\nIngresos 6.459.000 pesos, gastos 3.745.000 pesos, te quedaron 2.714.000 pesos: un margen del 42 %.\nKentra te hace esta cuenta sola. {CTA}\n" + HT + " #Margen")
add(d, "05-post", {"layout": "recibo", "formato": "post", "tema": "navy", "kicker": "Una semana",
    "titulo": "Tu semana, **en un recibo**", "negocio": "Semana de ventas",
    "items": [["Ventas", "2.300.000 pesos"], ["Costo", "−1.280.000 pesos"], ["Gastos", "−520.000 pesos"]],
    "total": ["Te quedó", "500.000 pesos"], "cta": CTA_P},
    "ganancia-real", "recibo de lo que queda de una semana", "Tu semana, en un recibo", "Tu semana, en un recibo",
    "recibo, navy, tres filas y total",
    M("Anuncio de cuenta de lo que de verdad queda", AL + "1327058449560599", "una cuenta corta que termina en lo que de verdad queda"),
    "Tu semana, en un recibo.\nVentas 2.300.000 pesos, costo 1.280.000 pesos, gastos 520.000 pesos: te quedaron 500.000 pesos.\nHazlo cada viernes. {CTA}\n" + HT + " #GananciaReal")
add(d, "03-historia", {"layout": "reto", "formato": "historia", "tema": "verde", "kicker": "Reto",
    "titulo": "Un pan se vende a 2.000 pesos. Harina, mantequilla y gas suman 1.100 pesos. **¿Cuánto deja?**",
    "opciones": [{"texto": "1.100 pesos"}, {"texto": "900 pesos", "ok": True}, {"texto": "2.000 pesos"}],
    "nota": "2.000 − 1.100 = 900 pesos, antes de arriendo y sueldo.", "cta": CTA_Q},
    "verticales", "reto de oficio: cuánto deja cada pan", "¿Cuánto deja cada pan de 2.000 pesos?", "Un pan se vende a 2.000 pesos.",
    "reto, verde, tres opciones con respuesta en la nota",
    M("@econom_ice en TikTok, cifras de un producto cotidiano", TT + "econom_ice/video/7718128014466288916", "las cifras de un producto del día a día contadas en pantalla"))
# ---------- SÁBADO 9 ----------
d = "2027-01-09"
add(d, "01-historia", {"layout": "pregunta", "formato": "historia", "tema": "claro", "kicker": "Pregunta de un seguidor",
    "titulo": "«¿Cuánto debo pagarme yo?»",
    "sub": "Si el negocio deja 4.200.000 pesos al mes, págate 1.800.000 pesos y deja el resto en la caja.", "cta": CTA_Q},
    "educacion", "respuesta a una pregunta de seguidor: sueldo del dueño", "«¿Cuánto debo pagarme yo?»", "«¿Cuánto debo pagarme yo?»",
    "pregunta, claro, pregunta entre comillas y regla simple",
    M("@elmedicodetusfinanzas en TikTok, regla simple de caja", TT + "elmedicodetusfinanzas/video/7719690483148147986", "una regla simple con cifras que responde una duda frecuente"))
add(d, "04-post", {"layout": "versus", "formato": "post", "tema": "marfil",
    "titulo": "Libreta: 20 minutos. **Kentra: 2 minutos.**",
    "izq": {"titulo": "Libreta", "items": ["Suma a mano", "No cuadra", "Cierre tarde"]},
    "der": {"titulo": "Kentra", "items": ["Todo sumado", "Venta anotada", "Cierre rápido"]},
    "cta": CTA_P},
    "kentra-vs-excel", "comparativa libreta contra Kentra con tiempos", "Libreta: 20 minutos. Kentra: 2 minutos.", "Libreta: 20 minutos.",
    "versus, marfil, dos columnas libreta y Kentra",
    M("Anuncio de asistente 24/7", AL + "4536972789848009", "la comparación directa de tiempo y esfuerzo"),
    "Libreta: 20 minutos. Kentra: 2 minutos.\nCerrar el día a mano toma un rato y deja cifras que no cuadran. Con Kentra cada venta ya está anotada y el cierre sale solo.\nPruébalo hoy. {CTA}\n" + HT + " #Productividad")
add(d, "02-carrusel", {"layout": "carrusel", "formato": "post", "tema": "claro", "slides": [
    {"layout": "portada", "tema": "noche", "kicker": "Sábado", "titulo": "5 preguntas **para tu sábado de cuentas**", "sub": "Con una cifra cada una.", "visual": "none", "sinPildora": True},
    {"layout": "valor", "tema": "claro", "num": 1, "titulo": "¿Cuánto entró?", "texto": "Suma las ventas de la semana.", "ejemplo": {"filas": [["Ventas", "5.800.000 pesos"]]}},
    {"layout": "valor", "tema": "blanco", "num": 2, "titulo": "¿Cuánto salió?", "texto": "Costos, arriendo y gastos de la semana.", "ejemplo": {"filas": [["Gastos", "−4.100.000 pesos", "rojo"]]}},
    {"layout": "valor", "tema": "claro", "num": 3, "titulo": "¿Cuánto me debieron?", "texto": "Lo vendido a crédito que aún no llega.", "ejemplo": {"filas": [["Por cobrar", "900.000 pesos"]]}},
    {"layout": "valor", "tema": "blanco", "num": 4, "titulo": "¿Cuánto debo?", "texto": "Lo que tienes que pagar pronto.", "ejemplo": {"filas": [["Por pagar", "−1.300.000 pesos", "rojo"]]}},
    {"layout": "valor", "tema": "claro", "num": 5, "titulo": "¿Cuánto queda?", "texto": "Entró menos salió.", "ejemplo": {"filas": [["Entró", "5.800.000 pesos"], ["Salió", "−4.100.000 pesos", "rojo"], ["Queda", "1.700.000 pesos"]]}},
    {"layout": "ui", "tema": "marfil", "kicker": "Así lo ves en Kentra", "titulo": "Las 5 respuestas, **en una pantalla**", "sub": "Lo que entró, lo que salió y lo que queda.", "app": {"negocio": "Tienda Nube Verde", "mes": "Semana", "ingresos": "$5.800.000", "gastos": "$4.100.000", "etiqueta": "Queda", "ganancia": "$1.700.000", "barras": [100, 71], "rojo": [1]}},
    cierre_mascota("verde", "Haz tus cuentas\nen minutos.", ["Ventas de la semana", "Lo que te deben", "Lo que debes"])]},
    "habitos", "lista de 5 preguntas para el sábado", "5 preguntas para tu sábado de cuentas", "5 preguntas para tu sábado",
    "carrusel: portada noche sin visual + valor claro/blanco + ui marfil + mascota verde",
    M("Anuncio de Alegra, «Tu cuenta te espera»", AL + "1640530910653069", "una línea corta que invita a volver a revisar lo pendiente"),
    "5 preguntas para tu sábado de cuentas.\n¿Cuánto entró? ¿Cuánto salió? ¿Cuánto me debieron? ¿Cuánto debo? ¿Cuánto queda? Cada una con su cifra.\nResponde las cinco en menos de 15 minutos. {CTA}\n" + HT + " #Habitos")
add(d, "05-post", {"layout": "meme2", "formato": "post", "tema": "blanco", "kicker": "Fin de semana",
    "arriba": {"texto": "Cuenta mental: «me fue bien»", "globo": "Vendí harto", "objeto": "billetera", "figura": "telefono"},
    "abajo": {"texto": "Cuenta real: ventas 5.000.000 pesos, gastos 5.300.000 pesos", "globo": "¿Y la plata?", "objeto": "bolsa", "figura": "telefono", "confuso": True},
    "cta": CTA_P},
    "marca", "meme de dos paneles: cuenta mental contra cuenta real", "Cuenta mental: «me fue bien»", "Cuenta mental: «me fue",
    "meme2, blanco, dos paneles cuenta mental y cuenta real",
    M("Reel de humor de calma contra caos", IGR + "Dg99U_LxRo2", "el contraste entre lo que se cree y lo que pasa, con una cifra"),
    "Cuenta mental: «me fue bien». Cuenta real: ventas de 5.000.000 pesos y gastos de 5.300.000 pesos.\nLa diferencia se ve cuando anotas todo. {CTA}\n" + HT + " #Humor")
add(d, "03-historia", {"layout": "captura", "formato": "historia", "tema": "verde", "kicker": "Análisis",
    "titulo": "Tu saldo, lo que te deben **y lo que debes**", "sub": "Saldo actual, por cobrar, por pagar y proyectado.",
    "captura": "movil-analisis-dic.png", "recorte": "560px", "anchoCel": 800, "cta": CTA_Q},
    "funcionalidades", "captura real de Análisis: saldo proyectado", "Tu saldo, lo que te deben y lo que debes", "Tu saldo, lo que te deben",
    "captura, verde, celular con la pantalla real de Análisis",
    M("Anuncio de Alegra, pregunta de un dolor concreto", AL + "1415350130672911", "ordenar lo que importa en una sola pantalla"))
# ---------- DOMINGO 10 ----------
d = "2027-01-10"
add(d, "01-historia", {"layout": "encuesta", "formato": "historia", "tema": "navy", "kicker": "Encuesta",
    "titulo": "¿Revisas tus números **el domingo**?",
    "opciones": ["Sí, cada domingo", "Cuando me acuerdo", "Casi nunca"],
    "nota": "10 minutos el domingo te ahorran sorpresas el lunes.", "cta": CTA_Q},
    "habitos", "encuesta de domingo", "¿Revisas tus números el domingo?", "¿Revisas tus números el domingo?",
    "encuesta, navy, tres opciones",
    M("Anuncio de cuenta de lo que de verdad queda", AL + "1327058449560599", "la pregunta del dolor con opciones para responder"))
add(d, "04-post", {"layout": "pizarra", "formato": "post", "tema": "claro", "kicker": "Domingo",
    "titulo": "Antes de la semana: **3 números** que mirar",
    "lineas": [["Lo que vendiste", "2.800.000 pesos"], ["Lo que gastaste", "−2.050.000 pesos"], ["Lo que te deben", "600.000 pesos", "res"]],
    "nota": "Con los tres sabes\nsi la semana cierra con caja.", "cta": CTA_P},
    "habitos", "lista del domingo con 3 números", "Antes de la semana: 3 números que mirar", "Antes de la semana: 3 números",
    "pizarra, claro, tres líneas con cifras",
    M("@elmedicodetusfinanzas en TikTok, lección aplicable en 3 pasos", TT + "elmedicodetusfinanzas/video/7719690483148147986", "una lección en tres pasos que se puede hacer hoy"),
    "Antes de la semana: 3 números que mirar.\nLo que vendiste (2.800.000 pesos), lo que gastaste (2.050.000 pesos) y lo que te deben (600.000 pesos).\nTe toma 10 minutos. {CTA}\n" + HT + " #Habitos")
add(d, "02-carrusel", {"layout": "carrusel", "formato": "post", "tema": "claro", "slides": [
    {"layout": "portada", "tema": "marfil", "kicker": "Primera semana", "titulo": "Tu primera semana de 2027 **en una cuenta**", "sub": "De lo que vendiste a lo que de verdad quedó.", "visual": "none", "sinPildora": True},
    {"layout": "valor", "tema": "navy", "num": 1, "titulo": "Lo que vendiste", "texto": "Todo lo que entró del 4 al 10 de enero.", "ejemplo": {"filas": [["Ventas", "3.100.000 pesos"]]}},
    {"layout": "valor", "tema": "claro", "num": 2, "titulo": "Lo que costó lo vendido", "texto": "Mercancía y materiales de esas ventas.", "ejemplo": {"filas": [["Costo", "−1.650.000 pesos", "rojo"]]}},
    {"layout": "valor", "tema": "navy", "num": 3, "titulo": "Tus gastos de la semana", "texto": "Arriendo, servicios y transporte.", "ejemplo": {"filas": [["Gastos", "−580.000 pesos", "rojo"]]}},
    {"layout": "valor", "tema": "claro", "num": 4, "titulo": "Lo que quedó", "texto": "Ventas menos costo y gastos.", "ejemplo": {"filas": [["Ventas", "3.100.000 pesos"], ["Costo y gastos", "−2.230.000 pesos", "rojo"], ["Quedó (28 %)", "870.000 pesos"]]}},
    {"layout": "ui", "tema": "marfil", "kicker": "Así lo ves en Kentra", "titulo": "Tu semana, **sin sumar a mano**", "sub": "Ventas, gastos y lo que quedó en una pantalla.", "app": {"negocio": "Estudio Luna", "mes": "Semana 1", "ingresos": "$3.100.000", "gastos": "$2.230.000", "etiqueta": "Quedó", "ganancia": "$870.000", "barras": [100, 72], "rojo": [1]}},
    cierre_mascota("verde", "Empieza el año\ncon tus cuentas.", ["Ventas de cada semana", "Gastos anotados", "Tu margen"])]},
    "ganancia-real", "balance de la primera semana del año con cifras", "Tu primera semana de 2027 en una cuenta", "Tu primera semana de 2027",
    "carrusel: portada marfil sin visual + valor navy/claro + ui marfil + mascota verde",
    M("Reel de desglose con cifras visibles", IGR + "Dgq4sQqRtO7", "un desglose paso a paso con cada cifra a la vista"),
    "Tu primera semana de 2027 en una cuenta.\nVendiste 3.100.000 pesos, el costo fue 1.650.000 pesos y los gastos 580.000 pesos: quedaron 870.000 pesos, un 28 %.\nHaz la tuya. {CTA}\n" + HT + " #GananciaReal")
add(d, "05-post", {"layout": "pregunta", "formato": "post", "tema": "menta", "kicker": "Oportunidad",
    "titulo": "¿Y si lo que más vendes es lo que menos deja?",
    "sub": "A: 60 ventas × 4.000 pesos = 240.000 pesos. B: 20 ventas × 19.000 pesos = 380.000 pesos.", "cta": CTA_P},
    "educacion", "pregunta de oportunidad: vender más contra dejar más", "¿Y si lo que más vendes es lo que menos deja?", "¿Y si lo que más vendes",
    "pregunta, menta, titular y dos productos comparados",
    M("@fernysuplements1 en TikTok, precio en pantalla que retiene", TT + "fernysuplements1/video/7717802857138851092", "las cifras de dos productos en pantalla para comparar"),
    "¿Y si lo que más vendes es lo que menos deja?\nEl producto A vende 60 y deja 4.000 pesos cada uno: 240.000 pesos. El B vende 20 y deja 19.000 pesos cada uno: 380.000 pesos.\nMira el margen de cada producto. {CTA}\n" + HT + " #Margen")
add(d, "03-historia", {"layout": "frase", "formato": "historia", "tema": "noche", "kicker": "Cierre de semana",
    "frase": "Una semana ordenada vale más que **un mes de memoria.**",
    "porque": "Anota hoy y el lunes empiezas sabiendo dónde estás.", "cta": CTA_Q, "tamFrase": 84},
    "marca", "frase de cierre de semana", "Una semana ordenada vale más que un mes de memoria", "Una semana ordenada vale",
    "frase, noche, frase grande con cierre",
    M("Reel de cierre con cifra y loop", IGR + "Dgps4BZpiH7", "un cierre corto que invita a volver la semana siguiente"))

# ===================== ESCRITURA =====================
def main():
    sel = None
    manifest = []
    for p in P:
        carpeta = os.path.join(ROOT, "piezas", p["fecha"])
        os.makedirs(carpeta, exist_ok=True)
        with open(os.path.join(carpeta, p["archivo"] + ".json"), "w", encoding="utf-8") as f:
            json.dump(p["json"], f, ensure_ascii=False, indent=1)
        manifest.append({k: v for k, v in p.items() if k != "json"} | {"tipo": "carrusel" if p["json"]["layout"] == "carrusel" else ("historia" if p["json"]["formato"] == "historia" else "post"), "layout": p["json"]["layout"], "n_slides": len(p["json"].get("slides", [])) if p["json"]["layout"] == "carrusel" else 1})
    with open(os.path.join(ROOT, "scripts", "semana-2027-01-04-t2.manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=1)
    print(len(manifest), "piezas escritas")
main()
