#!/usr/bin/env python3
# Semana del 11 ene 2027, tanda 3 (vie 15, sáb 16 y dom 17) (Balvin, Creativo Kentra). Escribe los JSON de piezas/<fecha>/ y un manifiesto con los metadatos de QA.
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


TTV = TT
def valor(n, tema, titulo, texto, filas): return {"layout": "valor", "tema": tema, "num": n, "titulo": titulo, "texto": texto, "ejemplo": {"filas": filas}}
# ---------- VIERNES 15 ----------
d = "2027-01-15"
add(d, "01-historia", {"layout": "pregunta", "formato": "historia", "tema": "blanco", "kicker": "Cobros",
    "titulo": "¿Sabes qué te **deben hoy?**",
    "sub": "Fiados, abonos y facturas sin cobrar: sin una cifra a la vista, el dinero se queda en la calle.", "cta": CTA_Q},
    "funcionalidades", "pregunta de dolor con cifra pendiente", "¿Sabes qué te deben hoy?", "¿Sabes qué te deben",
    "pregunta, blanco, pregunta de dolor con cierre de quiz",
    M("@harveyrengifo en TikTok, «¿Sabes calcular si tu negocio es negocio?»", TT + "harveyrengifo/video/7716021065490746645", "abrir con una pregunta directa que el dueño no sabe responder con una cifra"))
add(d, "04-post", {"layout": "pizarra", "formato": "post", "tema": "verde", "kicker": "Viernes",
    "titulo": "4 cuentas **antes de cerrar** la semana",
    "lineas": [["Ventas", "3.150.000 pesos"], ["Gastos", "−2.300.000 pesos"], ["Te deben", "450.000 pesos", "res"], ["Debes pagar", "−600.000 pesos"]],
    "nota": "Con estas cuatro sabes\nsi la caja aguanta el lunes.", "cta": CTA_P},
    "habitos", "lista de viernes con cuatro cuentas de cierre", "4 cuentas antes de cerrar la semana", "4 cuentas antes de",
    "pizarra, verde, cuatro líneas con nota",
    M("Reel «5 pasos para ser estúpidamente bueno con tu dinero» en Instagram", IGR + "Dha1oHjyVeQ", "ordenar un hábito en pasos numerados y cortos"),
    "Antes de cerrar la semana, revisa cuánto vendiste, cuánto pagaste, cuánto te deben y cuánto debes.\nCon esas cuatro cifras sabes si el lunes empiezas con caja o con deudas. {CTA}\n" + HT + " #Habitos")
add(d, "02-carrusel", {"layout": "carrusel", "formato": "post", "tema": "claro", "slides": [
    {"layout": "portada", "tema": "claro", "kicker": "Mito o realidad", "titulo": "«Mi negocio es **muy chico** para llevar cuentas»", "sub": "Con un mes de 1.040.000 pesos de ventas, cada gasto pesa.", "visual": "none", "sinPildora": True},
    valor(1, "navy", "El mito", "«Vendo poco, no vale la pena anotar.»", [["Ventas del mes", "1.040.000 pesos"], ["Gastos", "−780.000 pesos", "rojo"], ["Te queda", "260.000 pesos"]]),
    valor(2, "claro", "La realidad: lo pequeño pesa más", "Seis mil pesos de gastos que olvidas cada día son un golpe grande.", [["6.000 pesos × 26 días", "156.000 pesos", "rojo"], ["Parte de lo que te queda", "60 %"]]),
    valor(3, "navy", "El tamaño no cambia la cuenta", "Entró, salió y quedó: los tres números son los mismos en cualquier negocio.", [["Entró", "1.040.000 pesos"], ["Salió", "780.000 pesos"], ["Quedó", "260.000 pesos"]]),
    valor(4, "claro", "Un error pesa más", "Un olvido de 100.000 pesos en un mes de 1.040.000 pesos es casi el 10 %.", [["Olvido de 100.000 pesos", "10 % de tus ventas", "rojo"]]),
    valor(5, "navy", "Empezar toma poco", "Anotar una venta toma unos segundos y el cierre del mes ya queda hecho.", [["Una venta", "15 segundos"], ["Cierre del mes", "Sin sorpresas"]]),
    {"layout": "ui", "tema": "claro", "kicker": "Así lo ves en Kentra", "titulo": "Tu negocio chico, **con cuentas claras**", "sub": "Entró, salió y te quedó, en una sola pantalla.", "app": {"negocio": "Tienda Esquina Chica", "mes": "Un mes", "ingresos": "$1.040.000", "gastos": "$780.000", "etiqueta": "Ganancia", "ganancia": "$260.000", "barras": [100, 75], "rojo": [1]}},
    cierre_mascota("verde", "Chico o grande,\ntus cuentas cuentan.", ["Cada venta anotada", "Cada gasto visible", "Tu ganancia clara"])]},
    "objeciones", "mito contra realidad con una cuenta de un negocio chico", "Mi negocio es muy chico para llevar cuentas", "«Mi negocio es muy",
    "carrusel: portada claro sin visual + valor navy/claro + ui claro + mascota verde",
    M("@eltriunfocorp en TikTok, «Conozco dueños de negocio que ganan mucho… y no tienen nada»", TT + "eltriunfocorp/video/7722254399132912927", "contradecir una idea común del dueño con una cuenta que lo demuestra"),
    "Un negocio que vende 1.040.000 pesos al mes y gasta 780.000 pesos deja 260.000 pesos.\nSi olvidas 6.000 pesos de gastos cada día, pierdes 156.000 pesos: el 60 % de lo que te queda.\nNo hay negocio demasiado chico para ver sus cuentas. {CTA}\n" + HT + " #Pymes")
add(d, "05-post", {"layout": "tweet", "formato": "post", "tema": "claro",
    "texto": "Dueño de negocio: **«mañana lo anoto».**", "pie": "Mañana son 14 ventas y 9 gastos que ya no recuerdas.", "cta": CTA_P},
    "marca", "tuit de humor de dueño que deja las cuentas para mañana", "Dueño de negocio: «mañana lo anoto»", "Dueño de negocio: «mañana",
    "tweet, claro, frase corta con pie",
    M("Reel «Empezar un negocio es prender una fogata con leña mojada» en Instagram", IGR + "DhEWXxFgodN", "una frase corta de dueño con humor que se reconoce al instante"),
    "«Mañana lo anoto» suena inocente. Al día siguiente son 14 ventas y 9 gastos que ya no recuerdas.\nAnota hoy lo de hoy. {CTA}\n" + HT)
add(d, "03-historia", {"layout": "encuesta", "formato": "historia", "tema": "marfil", "kicker": "Encuesta",
    "titulo": "¿Cuándo haces **tus cuentas?**", "opciones": ["Cada día", "Una vez por semana", "Cuando me acuerdo"],
    "nota": "Sea cuando sea, anotar a tiempo evita adivinar.", "cta": CTA_Q},
    "habitos", "encuesta abierta al dueño sobre cuándo hace sus cuentas", "¿Cuándo haces tus cuentas?", "¿Cuándo haces tus cuentas?",
    "encuesta, marfil, tres opciones con nota",
    M("@smartmenu en TikTok, «¿POR QUÉ NO VUELVEN?»", TT + "smartmenu/video/7719243183447608577", "abrir con una pregunta corta que el dueño responde por dentro"))
# ---------- SÁBADO 16 ----------
d = "2027-01-16"
add(d, "01-historia", {"layout": "frase", "formato": "historia", "tema": "verde", "kicker": "Una cifra",
    "frase": "Una cifra al día vale más que **un balance al año.**", "porque": "Si anotas cada día, el cierre del mes ya está hecho.", "cta": CTA_Q, "tamFrase": 84},
    "marca", "frase corta con cierre de cifra al día", "Una cifra al día vale más que un balance al año", "Una cifra al día",
    "frase, verde, frase grande con razón",
    M("Reel «LA TRAMPA DE SER AUTOEMPLEADO» en Instagram", IGR + "Dg_DzQcxogn", "una frase fuerte en texto grande que se entiende sin sonido"))
add(d, "04-post", {"layout": "versus", "formato": "post", "tema": "navy", "kicker": "Comparativa",
    "titulo": "Hoja de cálculo o **Kentra**",
    "izq": {"titulo": "Hoja de cálculo", "items": ["Fórmulas que fallan", "Una hoja por mes", "Ganancia al final"]},
    "der": {"titulo": "Kentra", "items": ["Todo se suma solo", "Un solo lugar", "Ganancia a la vista"]}, "cta": CTA_P},
    "kentra-vs-excel", "comparativa lado a lado hoja de cálculo contra Kentra", "Hoja de cálculo o Kentra", "Hoja de cálculo o",
    "versus, navy, dos columnas con tres puntos",
    M("Anuncio «Mira cuánto te queda cada mes» en la biblioteca de anuncios", AL + "1621824091003823", "poner el titular de ganancia a la vista contra el método anterior"),
    "Una hoja de cálculo sirve hasta que una fórmula se rompe o se te pasa copiar la hoja del mes.\nEn Kentra anotas y la ganancia se ve sola. {CTA}\n" + HT + " #Excel")
add(d, "02-carrusel", {"layout": "carrusel", "formato": "post", "tema": "claro", "slides": [
    {"layout": "portada", "tema": "noche", "kicker": "Sábado", "titulo": "5 minutos de sábado que **cambian tu lunes**", "sub": "Una semana de 2.450.000 pesos en ventas, paso a paso.", "visual": "none", "sinPildora": True},
    valor(1, "claro", "Suma lo que vendiste", "Todas las ventas de la semana, en una cifra.", [["Ventas de la semana", "2.450.000 pesos"]]),
    valor(2, "blanco", "Resta lo que gastaste", "Mercancía, arriendo, envíos y comisiones.", [["Gastos de la semana", "−1.760.000 pesos", "rojo"], ["Te queda", "690.000 pesos"]]),
    valor(3, "claro", "Revisa lo que te deben", "Una venta fiada aún no es plata en tu caja.", [["Por cobrar", "320.000 pesos"]]),
    valor(4, "blanco", "Aparta tu sueldo", "Lo primero que sale de lo que quedó es lo tuyo.", [["Te queda", "690.000 pesos"], ["Tu sueldo", "−300.000 pesos", "rojo"], ["Para el negocio", "390.000 pesos"]]),
    valor(5, "claro", "Escribe una meta para el lunes", "Una sola, con número.", [["Cobrar", "320.000 pesos"]]),
    {"layout": "ui", "tema": "marfil", "kicker": "Así lo ves en Kentra", "titulo": "Tu semana, **ya sumada**", "sub": "Ventas, gastos y ganancia sin armar la cuenta a mano.", "app": {"negocio": "Tienda Sábado", "mes": "Una semana", "ingresos": "$2.450.000", "gastos": "$1.760.000", "etiqueta": "Ganancia", "ganancia": "$690.000", "barras": [100, 72], "rojo": [1]}},
    cierre_mascota("navy", "Cierra el sábado\ny empieza el lunes claro.", ["Ventas sumadas", "Gastos a la vista", "Tu ganancia"])]},
    "habitos", "molde de lista guardable de cinco pasos de cierre semanal", "5 minutos de sábado que cambian tu lunes", "5 minutos de sábado",
    "carrusel: portada noche sin visual + valor claro/blanco + ui marfil + mascota navy",
    M("@elmedicodetusfinanzas en TikTok, «3 errores que no debes cometer»", TT + "elmedicodetusfinanzas/video/7719690483148147986", "ordenar una lista guardable de pasos concretos con cifras"),
    "Cinco minutos el sábado bastan para empezar el lunes sabiendo dónde estás.\nSuma lo vendido, resta lo gastado, mira lo que te deben, aparta tu sueldo y elige una meta con número. {CTA}\n" + HT + " #Habitos")
add(d, "05-post", {"layout": "reparto", "formato": "post", "tema": "claro", "kicker": "Mes de ejemplo",
    "titulo": "Un mes de 8.000.000 de pesos: **¿en qué se va?**", "total": "8.000.000 pesos",
    "partes": [["Te queda", "1.600.000 pesos", 20], ["Mercancía", "4.000.000 pesos", 50], ["Arriendo", "1.200.000 pesos", 15], ["Envíos y otros", "1.200.000 pesos", 15]],
    "cierre": "De 8.000.000 de pesos, 1.600.000 son tuyos.", "cta": CTA_P},
    "ganancia-real", "reparto de un mes de ventas por tipo de gasto", "Un mes de 8.000.000 de pesos: ¿en qué se va?", "Un mes de 8.000.000",
    "reparto, claro, cuatro partes con porcentajes",
    M("Reel «LAVADERO BARATO / LAVADERO PRO» en Instagram, dos negocios y su ganancia del día", IGR + "Dgps4BZpiH7", "repartir lo que entra hasta mostrar la parte que queda"),
    "Vender 8.000.000 de pesos no significa ganar 8.000.000 de pesos.\nLa mercancía se lleva la mitad y, con todos los gastos, quedan 1.600.000 pesos: el 20 %.\nMira a dónde se va cada parte. {CTA}\n" + HT + " #Margen")
add(d, "03-historia", {"layout": "captura", "formato": "historia", "tema": "navy", "kicker": "Cuentas por cobrar",
    "titulo": "Lo que te deben, **sin libreta**", "sub": "Cada monto con su fecha de vencimiento.",
    "captura": "movil-cuentas-lista-dic.png", "recorte": "0", "anchoCel": 800, "cta": CTA_H},
    "funcionalidades", "captura real de cuentas por cobrar con titular", "Lo que te deben, sin libreta", "Lo que te deben, sin",
    "captura, navy, pantalla de cuentas por cobrar",
    M("@publikalotips en TikTok, tutorial de cobro a clientes con la pantalla", TT + "publikalotips/video/7720063453506850068", "mostrar la pantalla real que resuelve el cobro sin explicación larga"))
# ---------- DOMINGO 17 ----------
d = "2027-01-17"
add(d, "01-historia", {"layout": "pregunta", "formato": "historia", "tema": "menta", "kicker": "Domingo",
    "titulo": "¿Qué número miras **primero el lunes?**",
    "sub": "Ventas, gastos o lo que te queda: el que elijas dice qué tan claro ves tu negocio.", "cta": CTA_Q},
    "habitos", "pregunta abierta de domingo sobre el primer número del lunes", "¿Qué número miras primero el lunes?", "¿Qué número miras primero",
    "pregunta, menta, pregunta abierta con cierre de quiz",
    M("@nestor.arranz en TikTok, entrevista a cámara con pregunta directa", TT + "nestor.arranz/video/7717398326521400584", "preguntar al dueño algo concreto y esperar su respuesta"))
add(d, "04-post", {"layout": "lista", "formato": "post", "tema": "blanco", "kicker": "Domingo",
    "titulo": "Cuánto vender **esta semana**, en 3 pasos",
    "items": ["Suma lo que pagas: 600.000 pesos", "Suma lo que quieres ganar: 400.000 pesos", "Divide entre 6 días: 166.667 pesos al día"],
    "cierre": "Tu meta del día: 166.667 pesos.", "cta": CTA_P},
    "habitos", "lista de tres pasos para fijar la meta de ventas de la semana", "Cuánto vender esta semana, en 3 pasos", "Cuánto vender esta semana,",
    "lista, blanco, tres pasos con cifra final",
    M("Reel «¿20 gallinas para un negocio?» en Instagram, reel de cálculo paso a paso", IGR + "DhHM4jwuOnI", "llegar a una meta con una cuenta corta que se puede repetir"),
    "Antes de empezar la semana, calcula cuánto necesitas vender.\nCon 600.000 pesos por pagar y 400.000 pesos que quieres ganar, la meta es 1.000.000 de pesos: 166.667 pesos cada día de seis. {CTA}\n" + HT + " #Metas")
add(d, "02-carrusel", {"layout": "carrusel", "formato": "post", "tema": "claro", "slides": [
    {"layout": "portada", "tema": "verde", "kicker": "Domingo", "titulo": "Tu semana 2 de 2027 **en una cuenta**", "sub": "Un negocio de ejemplo con 2.800.000 pesos de ventas.", "visual": "none", "sinPildora": True},
    valor(1, "navy", "Lo que entró", "Todas las ventas de la semana.", [["Ventas", "2.800.000 pesos"]]),
    valor(2, "claro", "Lo que salió", "Mercancía, arriendo, envíos y comisiones.", [["Mercancía", "−1.500.000 pesos", "rojo"], ["Arriendo y servicios", "−300.000 pesos", "rojo"], ["Envíos y comisiones", "−150.000 pesos", "rojo"]]),
    valor(3, "navy", "Lo que quedó", "Ventas menos gastos: lo que de verdad ganaste.", [["Ventas", "2.800.000 pesos"], ["Gastos", "−1.950.000 pesos", "rojo"], ["Te queda", "850.000 pesos"]]),
    valor(4, "claro", "Lo que aún no tienes", "Una parte de lo vendido está por cobrar.", [["Por cobrar", "400.000 pesos"], ["En caja hoy", "450.000 pesos"]]),
    valor(5, "navy", "Lo que haces con esto", "Una decisión con número para la semana 3.", [["Meta de la semana 3", "3.000.000 pesos"]]),
    {"layout": "ui", "tema": "claro", "kicker": "Así lo ves en Kentra", "titulo": "Tu semana, **en una pantalla**", "sub": "Lo que entró, lo que salió y lo que quedó.", "app": {"negocio": "Tienda Semana Dos", "mes": "Una semana", "ingresos": "$2.800.000", "gastos": "$1.950.000", "etiqueta": "Ganancia", "ganancia": "$850.000", "barras": [100, 70], "rojo": [1]}},
    cierre_mascota("verde", "Cierra la semana\ncon la cuenta hecha.", ["Lo que entró", "Lo que salió", "Lo que quedó"])]},
    "ganancia-real", "desglose de una semana de ventas hasta la ganancia", "Tu semana 2 de 2027 en una cuenta", "Tu semana 2 de",
    "carrusel: portada verde sin visual + valor navy/claro + ui claro + mascota verde",
    M("Reel «¿Cuánto tiene que facturar Mostaza para no perder esto?» en Instagram", IGR + "DhdKQwQNkPY", "ordenar una cuenta del negocio por pasos hasta la cifra final"),
    "Una semana de 2.800.000 pesos en ventas deja 850.000 pesos cuando los gastos suman 1.950.000 pesos.\nY de esa semana, 400.000 pesos aún están por cobrar: la caja de hoy es otra cifra.\nCierra tu semana con la cuenta hecha. {CTA}\n" + HT + " #Pymes")
add(d, "05-post", {"layout": "mito", "formato": "post", "tema": "claro", "kicker": "Mito o realidad",
    "mito": "«Si anoto todo, pierdo tiempo.»",
    "realidad": "Anotar una venta toma 15 segundos. Buscar un recibo perdido al cierre toma 15 minutos.",
    "nota": "El tiempo se pierde sin anotar.", "cta": CTA_P},
    "objeciones", "mito contra realidad con tiempos", "Si anoto todo pierdo tiempo", "«Si anoto todo, pierdo",
    "mito, claro, mito y realidad con tiempos",
    M("Reel «Si de verdad tuvieras hambre de hacerte rico…» en Instagram", IGR + "DhB4wK4xTxS", "contradecir una excusa común con una frase directa"),
    "Anotar una venta toma 15 segundos.\nBuscar un recibo perdido cuando cierras toma 15 minutos.\nEl tiempo se pierde cuando no anotas. {CTA}\n" + HT)
add(d, "03-historia", {"layout": "mascota", "formato": "historia", "tema": "noche", "kicker": "Domingo",
    "titulo": "Empieza con **la cuenta clara.**", "items": ["Lo que entró", "Lo que salió", "Lo que queda"],
    "mascota": "telefono", "tam": "media", "cta": CTA_H},
    "marca", "cierre de domingo con invitación y tres ideas", "Empieza con la cuenta clara", "Empieza con la cuenta",
    "mascota, noche, titular con tres ideas",
    M("Anuncio «Tu stock real, sin contar cajas» en la biblioteca de anuncios", AL + "2185435292104119", "decir lo que ves de golpe con una promesa corta y visible"))

def main():
    manifest = []
    for p in P:
        carpeta = os.path.join(ROOT, "piezas", p["fecha"])
        os.makedirs(carpeta, exist_ok=True)
        with open(os.path.join(carpeta, p["archivo"] + ".json"), "w", encoding="utf-8") as f:
            json.dump(p["json"], f, ensure_ascii=False, indent=1)
        j = p["json"]
        manifest.append({k: v for k, v in p.items() if k != "json"} | {"tipo": "carrusel" if j["layout"] == "carrusel" else ("historia" if j["formato"] == "historia" else "post"), "layout": j["layout"], "n_slides": len(j.get("slides", [])) if j["layout"] == "carrusel" else 1})
    with open(os.path.join(ROOT, "scripts", "semana-2027-01-11-t3.manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=1)
    print(len(manifest), "piezas escritas")
main()
