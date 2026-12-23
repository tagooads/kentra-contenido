#!/usr/bin/env python3
# Semana del 4 ene 2027 (Balvin, Creativo Kentra). Escribe los JSON de piezas/<fecha>/ y un manifiesto con los metadatos de QA.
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

# ===================== TANDA 1: lunes 4, martes 5, miércoles 6 =====================
# ---------- LUNES 4 ----------
d = "2027-01-04"
add(d, "01-historia", {"layout": "split", "formato": "historia", "tema": "noche", "kicker": "Enero",
    "arriba": {"kicker": "1 de enero", "texto": "«Este año sí voy a llevar las cuentas.»", "tam": 62, "play": False},
    "abajo": {"kicker": "31 de enero, la cuenta", "filas": [["Entraron", "9.000.000 pesos"], ["Salieron", "−7.800.000 pesos", "rojo"], ["Quedaron", "1.200.000 pesos", "res"]]},
    "nota": "Enero empieza igual para todos. El 31 se nota quién anotó.", "cta": CTA_Q},
    "ganancia-real", "pantalla dividida: enero 1 contra enero 31", "Enero empieza igual para todos; el 31 no", "Este año sí voy a llevar las cuentas",
    "split, noche, promesa arriba y cuenta abajo",
    M("Reel de pantalla dividida con cifra final", IGR + "Dgps4BZpiH7", "la pantalla dividida con la cifra final revelada abajo"))

add(d, "04-post", {"layout": "pregunta", "formato": "post", "tema": "blanco", "kicker": "Una venta",
    "titulo": "¿Cuánto ganaste **de verdad** con esta venta?",
    "sub": "Compras a 100.000 pesos, vendes a 150.000 y pagas 18.000 de flete y empaque. Ganas 32.000 pesos: el 21 %.",
    "cta": CTA_P},
    "educacion", "pregunta de margen con respuesta contraintuitiva", "¿Cuánto ganaste de verdad con esta venta?", "¿Cuánto ganaste de verdad con esta venta?",
    "pregunta, blanco, titular enorme con cuenta corta",
    M("@elmedicodetusfinanzas en TikTok, caso de caja convertido en lección", TT + "elmedicodetusfinanzas/video/7719690483148147986", "la pregunta de margen con una respuesta que sorprende"),
    "¿Cuánto ganaste de verdad con esta venta?\nCompraste a 100.000 pesos, vendiste a 150.000 y pagaste 18.000 pesos de flete y empaque. No ganaste 50.000 pesos: ganaste 32.000 pesos, el 21 % de lo que cobraste.\nHaz esta resta con cada venta. {CTA}\n" + HT + " #Precios")

add(d, "02-carrusel", {"layout": "carrusel", "formato": "post", "tema": "navy", "slides": [
    {"layout": "portada", "tema": "navy", "kicker": "Diciembre", "titulo": "Vendiste el doble en diciembre. **¿Ganaste el doble?**", "sub": "La cuenta de dos meses, lado a lado.", "visual": "none", "sinPildora": True},
    {"layout": "valor", "tema": "claro", "num": 1, "titulo": "Noviembre", "texto": "Un mes normal para el negocio.", "ejemplo": {"filas": [["Ventas", "6.000.000 pesos"], ["Costos y gastos", "−4.900.000 pesos", "rojo"], ["Te quedó", "1.100.000 pesos"]]}},
    {"layout": "valor", "tema": "navy", "num": 2, "titulo": "Diciembre", "texto": "Vendiste el doble, pero también gastaste más.", "ejemplo": {"filas": [["Ventas", "12.000.000 pesos"], ["Costos y gastos", "−10.500.000 pesos", "rojo"], ["Te quedó", "1.500.000 pesos"]]}},
    {"layout": "valor", "tema": "claro", "num": 3, "titulo": "Lo que cambió", "texto": "Las ventas subieron 100 %. La ganancia, solo 36 %.", "ejemplo": {"filas": [["Ventas", "+100 %"], ["Ganancia", "+36 %"]]}},
    {"layout": "valor", "tema": "navy", "num": 4, "titulo": "Por cada 100.000 pesos", "texto": "Mira cuánto se quedó contigo cada peso que vendiste.", "ejemplo": {"filas": [["En noviembre", "18.300 pesos"], ["En diciembre", "12.500 pesos", "rojo"]]}},
    {"layout": "captura", "tema": "marfil", "kicker": "Así lo ves en Kentra", "titulo": "Tus meses, **uno junto al otro**", "sub": "Ingresos, gastos y ganancia de cada mes en una pantalla.", "captura": "movil-resultados-nov.png", "recorte": "0"},
    cierre_mascota("verde", "Compara tus meses\ncon la cuenta.", ["Ventas por mes", "Gastos anotados", "Lo que queda"])]},
    "educacion", "mito vs realidad en siete láminas: vender más no es ganar más", "Vendiste el doble en diciembre. ¿Ganaste el doble?", "Vendiste el doble en diciembre.",
    "carrusel: portada navy sin visual + valor claro/navy alternado + captura marfil + mascota verde",
    M("Kame ERP, «¿Vendes y no ves la plata?»", AL + "1327058449560599", "la pregunta del dolor de vender y no ver la plata, resuelta con la cuenta de dos meses"),
    "Vendiste el doble en diciembre. ¿Ganaste el doble?\nVentas de 6.000.000 pesos contra 12.000.000 pesos, pero la ganancia pasó de 1.100.000 pesos a 1.500.000 pesos. Desliza y mira dónde se fue la diferencia.\nKentra te muestra tus meses juntos. {CTA}\n" + HT + " #Ventas")

add(d, "05-post", {"layout": "meme2", "formato": "post", "tema": "menta", "kicker": "4 de enero",
    "arriba": {"texto": "Dueño de negocio, 3 de enero: «Este año todo queda anotado.»", "globo": "Ya lo tengo resuelto", "objeto": "billetera", "figura": "telefono"},
    "abajo": {"texto": "Su libreta, 4 de enero:", "globo": "¿Esto qué era?", "objeto": "bolsa", "figura": "telefono", "confuso": True},
    "cta": CTA_P},
    "marca", "meme de calma contra caos", "Dueño de negocio: «ya tengo todo resuelto»", "Dueño de negocio, 3 de enero",
    "meme2, menta, dos paneles calma y caos",
    M("Reel de humor de calma contra caos", IGR + "Dg99U_LxRo2", "el contraste de dos escenas: lo que se dice y lo que pasa"),
    "El 3 de enero todo está bajo control. El 4, la libreta ya tiene tachones.\nUna anotación a la mano se pierde rápido; una anotación en Kentra se queda ordenada.\nEmpieza el año con las cuentas en un solo lugar. {CTA}\n" + HT + " #Humor")

add(d, "03-historia", {"layout": "pregunta", "formato": "historia", "tema": "verde", "kicker": "Ferretería",
    "titulo": "¿Tu ferretería sabe cuánto deja **cada tornillo?**",
    "sub": "Cuesta 210 pesos, lo vendes a 350: deja 140 pesos, el 40 %.",
    "cta": CTA_Q},
    "verticales", "pregunta de oficio: ferretería", "¿Tu ferretería sabe cuánto deja cada tornillo?", "¿Tu ferretería sabe cuánto deja cada tornillo?",
    "pregunta, verde, titular enorme con cuenta corta",
    M("Anuncio de Kame, titular por oficio", AL + "1415350130672911", "el titular que le habla a un oficio concreto con su producto de todos los días"))

# ---------- MARTES 5 ----------
d = "2027-01-05"
add(d, "01-historia", {"layout": "reto", "formato": "historia", "tema": "claro", "kicker": "Reto",
    "titulo": "Vendes 1.000.000 de pesos. Costo 55 %, gastos fijos 25 %, comisión 3 %. **¿Cuánto te queda?**",
    "opciones": [{"texto": "450.000 pesos"}, {"texto": "170.000 pesos", "ok": True}, {"texto": "250.000 pesos"}],
    "nota": "55 + 25 + 3 = 83 %. Te queda el 17 %.", "cta": CTA_Q},
    "ganancia-real", "reto: adivina cuánto te queda", "¿Cuánto te queda de 1.000.000 de pesos en ventas?", "Vendes 1.000.000 de pesos.",
    "reto, claro, tres opciones con respuesta en la nota",
    M("@fernysuplements1 en TikTok, precio y cifra grande en el primer segundo", TT + "fernysuplements1/video/7717802857138851092", "la cifra grande al inicio y la respuesta al final"))

add(d, "04-post", {"layout": "lista", "formato": "post", "tema": "marfil", "kicker": "Enero",
    "titulo": "3 gastos de enero **que no están en tu cuenta**",
    "items": ["Seguro del local: 120.000 pesos", "Licencia o permiso: 85.000 pesos", "Arreglo del local: 200.000 pesos"],
    "cierre": "Suman 405.000 pesos que nadie te avisó.", "cta": CTA_P},
    "habitos", "lista de gastos que se olvidan en enero", "3 gastos de enero que no están en tu cuenta", "3 gastos de enero que no están en tu cuenta",
    "lista, marfil, tres filas con cifra y cierre",
    M("Reel de desglose paso a paso con cifras visibles", IGR + "Dgq4sQqRtO7", "el desglose de una cuenta con cada cifra a la vista"),
    "3 gastos de enero que no están en tu cuenta.\nEl seguro del local, la renovación de un permiso y un arreglo que se aplazó: 120.000 pesos, 85.000 pesos y 200.000 pesos que llegan juntos.\nAnótalos hoy y no te sorprenden el día de pagar. {CTA}\n" + HT + " #Enero")

add(d, "02-carrusel", {"layout": "carrusel", "formato": "post", "tema": "claro", "slides": [
    {"layout": "portada", "tema": "claro", "kicker": "Primer mes", "titulo": "Tu primer mes del año **en 4 cuentas**", "sub": "Ventas, costo, gastos fijos y lo que queda.", "visual": "none", "sinPildora": True},
    {"layout": "valor", "tema": "navy", "num": 1, "titulo": "Lo que vendiste", "texto": "Todo lo que cobraste en el mes, sin restar nada.", "ejemplo": {"filas": [["Ventas del mes", "8.500.000 pesos"]]}},
    {"layout": "valor", "tema": "claro", "num": 2, "titulo": "Lo que costó vender", "texto": "La mercancía o los insumos de lo que vendiste.", "ejemplo": {"filas": [["Ventas", "8.500.000 pesos"], ["Costo de la mercancía", "−4.250.000 pesos", "rojo"], ["Quedan", "4.250.000 pesos"]]}},
    {"layout": "valor", "tema": "navy", "num": 3, "titulo": "Lo que pagas aunque no vendas", "texto": "Arriendo, servicios y ayuda: los gastos fijos.", "ejemplo": {"filas": [["Quedan", "4.250.000 pesos"], ["Gastos fijos", "−2.600.000 pesos", "rojo"], ["Te queda", "1.650.000 pesos"]]}},
    {"layout": "valor", "tema": "claro", "num": 4, "titulo": "Lo que de verdad es tuyo", "texto": "De cada 100.000 pesos que vendiste, te quedaron unos 19.400 pesos.", "ejemplo": {"filas": [["Ganancia", "1.650.000 pesos"], ["Sobre tus ventas", "19 %"]]}},
    {"layout": "captura", "tema": "marfil", "kicker": "Así lo ves en Kentra", "titulo": "Tu mes, **sin sumar a mano**", "sub": "Ingresos, gastos y lo que te quedó en una pantalla.", "captura": "movil-resultados-dic.png", "recorte": "90px"},
    cierre_mascota("verde", "Cierra tu primer mes\ncon la cuenta.", ["Ventas del mes", "Gastos fijos", "Lo que te quedó"])]},
    "educacion", "tutorial paso a paso: la cuenta del primer mes", "Tu primer mes del año en 4 cuentas", "Tu primer mes del año en 4 cuentas",
    "carrusel: portada claro sin visual + valor navy/claro alternado + captura marfil + mascota verde",
    M("@econom_ice en TikTok, negocio paso a paso con cifras", TT + "econom_ice/video/7718128014466288916", "la cuenta de un negocio explicada paso a paso, cifra por cifra"),
    "Tu primer mes del año en 4 cuentas.\nVentas de 8.500.000 pesos, costo de 4.250.000 pesos y gastos fijos de 2.600.000 pesos: te quedan 1.650.000 pesos. Desliza y hazlo con tus números.\nKentra hace estas cuatro cuentas por ti. {CTA}\n" + HT + " #PrimerMes")

add(d, "05-post", {"layout": "cita", "formato": "post", "tema": "blanco", "kicker": "Entre dueños",
    "titulo": "«Mi negocio no está quebrado. **Solo no sé cuánto me queda.**»",
    "sub": "La mayoría no tiene un problema de ventas. Tiene un problema de cuentas.", "cta": CTA_P},
    "marca", "tweet de dueño con la frase que todos piensan", "«Mi negocio no está quebrado. Solo no sé cuánto me queda.»", "Mi negocio no está quebrado.",
    "cita, blanco, frase enorme con una línea de apoyo",
    M("@elmedicodetusfinanzas en TikTok, caso de caja convertido en lección", TT + "elmedicodetusfinanzas/video/7719690483148147986", "la frase de un dueño que identifica en una línea y abre una lección"),
    "Mi negocio no está quebrado. Solo no sé cuánto me queda.\nLo dicen muchos dueños: venden, pagan y no saben si el mes cerró en positivo. Saberlo es cuestión de anotar, no de adivinar.\nEmpieza por anotar hoy. {CTA}\n" + HT + " #Pymes")

add(d, "03-historia", {"layout": "captura", "formato": "historia", "tema": "navy", "kicker": "Cuentas por cobrar",
    "titulo": "Quién te debe, **a la vista**", "sub": "Cada cuenta con su monto y su fecha de vencimiento.",
    "captura": "movil-cuentas-lista-dic.png", "recorte": "60px", "anchoCel": 800, "cta": CTA_Q},
    "funcionalidades", "captura real de Cuentas por cobrar", "Quién te debe, a la vista", "Quién te debe, a la vista",
    "captura, navy, celular con la pantalla real de cuentas",
    M("Anuncio de Alegra, «Tu cuenta te espera»", AL + "1640530910653069", "la línea corta que invita a volver a mirar lo pendiente"))

# ---------- MIÉRCOLES 6 ----------
d = "2027-01-06"
add(d, "01-historia", {"layout": "mito", "formato": "historia", "tema": "menta", "kicker": "Mito o realidad",
    "mito": "«Mi negocio es muy chico para llevar cuentas.»",
    "realidad": "Una tienda que vende 4.000.000 de pesos al mes puede perder 400.000 pesos sin darse cuenta.",
    "nota": "Entre más pequeño, más duele cada peso.", "cta": CTA_Q},
    "objeciones", "mito en una línea: soy muy chico", "«Mi negocio es muy chico para llevar cuentas»", "«Mi negocio es muy chico",
    "mito, menta, dos bloques mito y realidad",
    M("Reel de humor que contradice una idea común", IGR + "Dg99U_LxRo2", "la frase común que se desmiente con una cifra"))

add(d, "04-post", {"layout": "antes", "formato": "post", "tema": "marfil", "kicker": "Tu semana",
    "titulo": "La libreta de la semana **contra Kentra**",
    "antes": {"titulo": "Con libreta", "items": ["«Creo que gané»", "Faltan recibos", "El total no cuadra"]},
    "despues": {"titulo": "Con Kentra", "items": ["Vendiste 3.100.000 pesos", "Gastaste 2.460.000 pesos", "Te quedan 640.000 pesos"]},
    "cta": CTA_P},
    "ganancia-real", "comparativa antes y después de anotar", "Libreta de la semana contra Kentra de la semana", "La libreta de la semana contra Kentra",
    "antes, marfil, dos bloques apilados",
    M("Anuncio de Kame, asistente que interpreta los números", AL + "4536972789848009", "pasar de una sensación a una cifra clara de la semana"),
    "De «creo que gané» a una cifra exacta.\nCon la libreta: recibos que faltan y un total que no cuadra. Con Kentra: ventas de 3.100.000 pesos, gastos de 2.460.000 pesos y 640.000 pesos de ganancia en la semana.\nAnota una semana y compara. {CTA}\n" + HT + " #Orden")

add(d, "02-carrusel", {"layout": "carrusel", "formato": "post", "tema": "noche", "slides": [
    {"layout": "portada", "tema": "noche", "kicker": "Caja", "titulo": "4 errores de caja **que te cuestan el mes**", "sub": "Pasan en negocios que sí venden.", "visual": "none", "sinPildora": True},
    {"layout": "valor", "tema": "claro", "num": 1, "titulo": "Mezclar tu plata con la del negocio", "texto": "Retiras sin anotar y el mes parece mejor de lo que fue.", "ejemplo": {"filas": [["Ganancia que ves", "2.000.000 pesos"], ["Retiros sin anotar", "−1.400.000 pesos", "rojo"], ["Ganancia real", "600.000 pesos"]]}},
    {"layout": "valor", "tema": "navy", "num": 2, "titulo": "Fiar sin fecha de cobro", "texto": "Lo fiado cuenta como venta, pero no como plata.", "ejemplo": {"filas": [["Vendiste", "3.000.000 pesos"], ["Sin cobrar hace 40 días", "−900.000 pesos", "rojo"], ["En caja", "2.100.000 pesos"]]}},
    {"layout": "valor", "tema": "claro", "num": 3, "titulo": "Comprar de más", "texto": "Mercancía parada es plata quieta.", "ejemplo": {"filas": [["Compraste", "2.000.000 pesos"], ["Vendiste", "800.000 pesos"], ["Parado en estante", "1.200.000 pesos", "rojo"]]}},
    {"layout": "valor", "tema": "navy", "num": 4, "titulo": "Gastar antes de pagar lo fijo", "texto": "Si usas la venta del día, el arriendo llega sin plata.", "ejemplo": {"filas": [["Arriendo y servicios", "2.500.000 pesos"], ["Apartado", "1.800.000 pesos"], ["Te faltan", "700.000 pesos", "rojo"]]}},
    {"layout": "captura", "tema": "marfil", "kicker": "Así lo ves en Kentra", "titulo": "Cada venta, **anotada al momento**", "sub": "Eliges categoría, cuenta y monto.", "captura": "movil-registrar-venta-cuenta-principal.png", "recorte": "520px"},
    cierre_mascota("verde", "Cuida tu caja\ncon la cuenta.", ["Retiros anotados", "Lo que te deben", "Lo fijo del mes"])]},
    "educacion", "lista de 4 errores de caja con cifras", "4 errores de caja que te cuestan el mes", "4 errores de caja que te cuestan el mes",
    "carrusel: portada noche sin visual + valor claro/navy alternado + captura marfil + mascota verde",
    M("@elmedicodetusfinanzas en TikTok, errores de caja aplicables a cualquier negocio", TT + "elmedicodetusfinanzas/video/7719690483148147986", "errores de caja contados con una cifra cada uno"),
    "4 errores de caja que te cuestan el mes.\nMezclar tu plata con la del negocio, fiar sin fecha, comprar de más y gastar antes de pagar lo fijo, cada uno con su cuenta en pesos.\nKentra te muestra tu caja día a día. {CTA}\n" + HT + " #FlujoDeCaja")

add(d, "05-post", {"layout": "dato", "formato": "post", "tema": "verde", "kicker": "Tu margen",
    "titulo": "De cada 100.000 pesos que vendes, **¿cuánto es tuyo?**",
    "filas": [{"label": "Vendes", "valor": "100.000 pesos", "color": "gris"}, {"label": "Costo", "valor": "−58.000 pesos", "color": "rojo"}, {"label": "Fijos", "valor": "−24.000 pesos", "color": "rojo"}],
    "cierre": "Tuyos: **18.000 pesos**. El 18 %.", "cta": CTA_P},
    "ganancia-real", "dato grande con una cuenta y cifra final", "De cada 100.000 pesos que vendes, ¿cuánto es tuyo?", "De cada 100.000 pesos que vendes",
    "dato, verde, tres filas y cifra final",
    M("Reel de cifra final revelada al cierre", IGR + "Dgps4BZpiH7", "la cuenta en pantalla con la cifra final al terminar"),
    "De cada 100.000 pesos que vendes, ¿cuánto es tuyo?\nSi la mercancía cuesta 58.000 pesos y los gastos fijos 24.000 pesos, te quedan 18.000 pesos. El 18 % es tu ganancia real.\nCalcula la tuya con tus propios números. {CTA}\n" + HT + " #Margen")

add(d, "03-historia", {"layout": "encuesta", "formato": "historia", "tema": "blanco", "kicker": "Encuesta",
    "titulo": "¿Qué día vendes más? **¿Y cuál deja más?**",
    "opciones": ["El que más vendo", "El que más me deja", "No sé cuál es cuál"],
    "nota": "Un sábado vende 2.100.000 pesos y deja 210.000 pesos; un martes vende 900.000 y deja 270.000.", "cta": CTA_Q},
    "ganancia-real", "encuesta de ventas contra ganancia por día", "¿Qué día vendes más? ¿Y cuál deja más?", "¿Qué día vendes más?",
    "encuesta, blanco, tres opciones con dato abajo",
    M("@fernysuplements1 en TikTok, dato inesperado en el primer segundo", TT + "fernysuplements1/video/7717802857138851092", "el dato que sorprende desde el inicio y se explica abajo"))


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
    with open(os.path.join(ROOT, "scripts", "semana-2027-01-04.manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=1)
    print(len(manifest), "piezas escritas")
main()
