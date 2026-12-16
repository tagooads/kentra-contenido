#!/usr/bin/env python3
# Semana del 28 dic 2026 (Balvin, Creativo Kentra). Tanda 1: lunes 28 y martes 29.
import json, os, re, sys

NB = " "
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
P = {}
def add(fecha, archivo, j, pilar, formato, gancho, primera, estilo, modela, caption=""):
    P[(fecha, archivo)] = dict(json=nb(j), pilar=pilar, formato=formato, gancho=gancho, primera_linea=primera, estilo=estilo, modela=modela, caption=caption)
def cierre_mascota(tema, titulo, items):
    return {"layout": "mascota", "tema": tema, "titulo": titulo, "items": items, "mascota": "app", "tam": "media", "cta": CTA_H}

# ---------------- LUNES 28 ----------------
d = "2026-12-28"
add(d, "01-historia", {"layout": "pregunta", "formato": "historia", "tema": "noche", "kicker": "Entre dueños",
    "titulo": "Por fuera, el negocio va bien. **Por dentro, no sé cuánto me queda.**",
    "sub": "Lo dice casi todo dueño en voz baja. Con 3 números se acaba.",
    "cta": CTA_Q},
    "ganancia-real", "confesión del dueño", "Por fuera, el negocio va bien. Por dentro, no sé cuánto me queda.", "Por fuera, el negocio va bien.",
    "pregunta, noche, frase enorme con respuesta corta",
    M("@pablovallarinoar en TikTok, «Te voy a contar algo que los dueños no decimos en voz alta» (44,5x su mediana)", "https://www.tiktok.com/@pablovallarinoar/video/7718180382981590292", "la confesión del dueño que identifica en el primer segundo"))

add(d, "04-post", {"layout": "tweet", "formato": "post", "tema": "noche",
    "texto": "Comprar en $100 y vender en $150 **no es ganar 50 %**.",
    "pie": "Ganas $50 sobre $150: es el 33 % de lo que cobras, y todavía faltan tus gastos.",
    "cta": CTA_P},
    "educacion", "regla contraintuitiva de precio", "Comprar en $100 y vender en $150 no es ganar 50 %", "Ganas $50, pero sobre lo que cobras es el 33 %.",
    "tweet, noche, tarjeta de publicación con frase fuerte",
    M("@kevinsalazarmkt en TikTok, «¿Y si subir tus precios un 10 % fuera la mejor decisión?» (512x su mediana)", "https://www.tiktok.com/@kevinsalazarmkt/video/7714728321052904725", "la regla de precios que contradice lo que se cree, en una línea"),
    "Ganas $50, pero sobre lo que cobras es el 33 %.\nLa cuenta: compraste en $100 y vendiste en $150. Tu margen es $50 ÷ $150 = 33 %, y de ahí todavía salen arriendo, empaques y domicilios.\nSaber tu margen real es la mitad de ponerle bien el precio. {CTA}\n" + HT + " #Precios")

add(d, "02-carrusel", {"layout": "carrusel", "formato": "post", "tema": "navy", "slides": [
    {"layout": "portada", "tema": "navy", "kicker": "Tres canales", "titulo": "Vendes lo mismo por $100.000. **Cuánto te queda cambia.**", "sub": "Tienda propia, plataforma de ventas y mayoreo, con las mismas cifras.", "visual": "none", "sinPildora": True},
    {"layout": "valor", "tema": "claro", "num": 1, "titulo": "En tu tienda", "texto": "Cobras el precio completo y no pagas comisión.", "ejemplo": {"filas": [["Precio", "$100.000"], ["Costo y empaque", "−$63.000", "rojo"], ["Te quedan", "$37.000"]]}},
    {"layout": "valor", "tema": "navy", "num": 2, "titulo": "En una plataforma de ventas", "texto": "Comisión del 15 % y un envío que absorbes de $10.000.", "ejemplo": {"filas": [["Precio", "$100.000"], ["Comisión y envío", "−$25.000", "rojo"], ["Costo y empaque", "−$63.000", "rojo"], ["Te quedan", "$12.000"]]}},
    {"layout": "valor", "tema": "claro", "num": 3, "titulo": "Al mayoreo", "texto": "Das $15.000 de descuento por docena, pero sin comisión ni envío.", "ejemplo": {"filas": [["Precio", "$85.000"], ["Costo y empaque", "−$63.000", "rojo"], ["Te quedan", "$22.000"]]}},
    {"layout": "valor", "tema": "navy", "num": 4, "titulo": "Lado a lado", "texto": "El mismo producto, tres resultados distintos.", "ejemplo": {"filas": [["Tienda", "$37.000"], ["Mayoreo", "$22.000"], ["Plataforma", "$12.000", "rojo"]]}},
    {"layout": "valor", "tema": "claro", "num": 5, "titulo": "Lo que debes mirar", "texto": "No dónde vendes más, sino dónde te queda más por cada venta.", "ejemplo": {"filas": [["Vendiste más en la plataforma", "10 ventas"], ["Pero te quedó", "$120.000"], ["Cinco ventas en tu tienda", "$185.000"]]}},
    {"layout": "captura", "tema": "marfil", "kicker": "Así lo ves en Kentra", "titulo": "Lo que **de verdad te queda**", "sub": "Saldo, por cobrar, por pagar y proyectado en una pantalla.", "captura": "movil-analisis-dic.png", "recorte": "560px"},
    cierre_mascota("verde", "Cada canal,\ncon su cuenta.", ["Ventas por canal", "Gastos anotados", "Lo que queda"])]},
    "educacion", "comparativa por canal con cifras", "Vendes lo mismo por $100.000. Cuánto te queda cambia.", "Vendes lo mismo por $100.000.",
    "carrusel: portada navy sin visual + valor claro/navy alternado + captura marfil + mascota verde",
    M("Bind México, «Al mayoreo ganas $1,500 / En Mercado Libre pierdes $225»", AL + "1484145203933764", "la comparativa por canal con la ganancia real de cada uno, con cifras propias"),
    "Vendes lo mismo por $100.000.\nTienda propia: te quedan $37.000. Mayoreo: $22.000. Plataforma de ventas, con comisión y envío: $12.000. Mismo producto, tres resultados.\nEn Kentra anotas cada venta y cada gasto y ves lo que de verdad te queda. {CTA}\n" + HT + " #TiendaOnline")

add(d, "05-post", {"layout": "mito", "formato": "post", "tema": "claro", "kicker": "Mito o realidad",
    "mito": "«Si vendo todos los días, estoy ganando.»",
    "realidad": "Puedes vender cada día y perder cada mes. Lo que cuenta es lo que queda después de costos y gastos.",
    "nota": "Vender es el primer número. Ganar es el último.",
    "cta": CTA_P},
    "objeciones", "mito vs realidad", "Si vendo todos los días, estoy ganando", "Vender cada día no es lo mismo que ganar.",
    "mito, claro, dos bloques mito y realidad",
    M("@negocioyemprendimientos en TikTok, «El negocio del gimnasio es que la gente pague y no vaya» (401x su mediana)", "https://www.tiktok.com/@negocioyemprendimientos/video/7717378071833103623", "la frase que contradice cómo se cree que gana un negocio"),
    "Vender cada día no es lo mismo que ganar.\nUn negocio puede tener caja movida todos los días y terminar el mes sin nada, porque el arriendo, los costos y los retiros se llevan lo que entró.\nMira el número del final, no solo el del principio. {CTA}\n" + HT + " #Pymes")

add(d, "03-historia", {"layout": "reto", "formato": "historia", "tema": "claro", "kicker": "Reto",
    "titulo": "Hoy vendiste $480.000, compraste insumos por $310.000 y pagaste $60.000 de domicilios. **¿Cuánto cerraste de verdad?**",
    "opciones": [{"texto": "$480.000"}, {"texto": "$110.000", "ok": True}, {"texto": "$170.000"}],
    "nota": "$480.000 − $310.000 − $60.000 = $110.000.",
    "cta": CTA_Q},
    "ganancia-real", "reto de cuánto cerraste hoy", "¿Cuánto cerraste de verdad hoy?", "Hoy vendiste $480.000",
    "reto, claro, pregunta con opciones A/B/C",
    M("@sabrinalugo.impulsa en TikTok, «Le digo a mi pareja cuánto cerré el día de hoy» (98,9x su mediana)", "https://www.tiktok.com/@sabrinalugo.impulsa/video/7717518054225087757", "decir en voz alta la cuenta del día con la cifra final"))

# ---------------- MARTES 29 ----------------
d = "2026-12-29"
add(d, "01-historia", {"layout": "lista", "formato": "historia", "tema": "verde", "kicker": "En pleno 2026",
    "titulo": "Tu negocio **en 5 aplicaciones** distintas",
    "items": [{"texto": "Ventas en una app", "tipo": "x"}, {"texto": "Gastos en una libreta", "tipo": "x"}, {"texto": "Cobros en el chat", "tipo": "x"}],
    "cierre": "En Kentra: todo en un solo lugar.",
    "cta": CTA_H, "tam": "grande"},
    "funcionalidades", "lista de dispersión con ✕", "Tu negocio en 5 aplicaciones distintas", "Tu negocio en 5 aplicaciones distintas",
    "lista, verde, tres señales con ✕ y cierre",
    M("@negociosconval en TikTok, «¿Cómo puede ser que en 2026 sigan manejando el negocio entre 5 aplicaciones?» (204x su mediana)", "https://www.tiktok.com/@negociosconval/video/7716351432525483284", "nombrar el dolor de la dispersión en el primer segundo"))

add(d, "04-post", {"layout": "tip", "formato": "post", "tema": "claro", "kicker": "Cada noche",
    "titulo": "3 números **para cerrar el día**",
    "items": ["Cuánto entró hoy", "Cuánto salió hoy", "Cuánto quedó"],
    "cierre": "Dos minutos al día valen más que una tarde de domingo.",
    "cta": CTA_P},
    "educacion", "tip numerado", "3 números para cerrar el día", "Antes de apagar la luz del negocio, tres números.",
    "tip, claro, pasos numerados (post)",
    M("@sabrinalugo.impulsa en TikTok, «Le digo a mi pareja cuánto cerré el día de hoy»", "https://www.tiktok.com/@sabrinalugo.impulsa/video/7717518054225087757", "la cuenta del día dicha con la cifra final"),
    "Antes de apagar la luz del negocio, tres números.\nCuánto entró, cuánto salió y cuánto quedó. Anotarlos cada noche toma dos minutos y evita enterarte del mes completo cuando ya no hay nada que corregir.\nEmpieza esta noche. {CTA}\n" + HT + " #NegocioPropio")

add(d, "02-carrusel", {"layout": "carrusel", "formato": "post", "tema": "claro", "slides": [
    {"layout": "portada", "tema": "claro", "kicker": "Tu resultado del mes", "titulo": "Lee tu mes **en 5 líneas**", "sub": "Del dinero que entró al que de verdad es tuyo.", "visual": "none", "sinPildora": True},
    {"layout": "valor", "tema": "navy", "num": 1, "titulo": "Lo que vendiste", "texto": "Todo lo que entró por ventas en el mes.", "ejemplo": {"filas": [["Ventas del mes", "$6.000.000"]]}},
    {"layout": "valor", "tema": "claro", "num": 2, "titulo": "Lo que costó producirlo", "texto": "Materiales, mercancía y empaques de lo que vendiste.", "ejemplo": {"filas": [["Ventas", "$6.000.000"], ["Costo de lo vendido", "−$3.300.000", "rojo"]]}},
    {"layout": "valor", "tema": "navy", "num": 3, "titulo": "Lo que sobra de las ventas", "texto": "Esto paga todo lo demás.", "ejemplo": {"filas": [["Ventas menos costo", "$2.700.000"]]}},
    {"layout": "valor", "tema": "claro", "num": 4, "titulo": "Lo que cuesta tener abierto", "texto": "Arriendo, servicios y ayuda, vendas o no.", "ejemplo": {"filas": [["Sobra de ventas", "$2.700.000"], ["Gastos fijos", "−$1.500.000", "rojo"]]}},
    {"layout": "valor", "tema": "navy", "num": 5, "titulo": "Lo que de verdad te queda", "texto": "Ese es tu resultado. Lo demás es ruido.", "ejemplo": {"filas": [["Resultado del mes", "$1.200.000"], ["De cada $100 vendidos", "$20"]]}, "cierre": "Tu resultado es el **20 %** de lo que vendes."},
    {"layout": "captura", "tema": "marfil", "kicker": "Así lo ves en Kentra", "titulo": "El resultado del mes, **a la vista**", "sub": "Ingresos, gastos y margen sin armar nada a mano.", "captura": "movil-resultados-dic.png", "recorte": "90px"},
    cierre_mascota("verde", "Tu mes,\nen un vistazo.", ["Ingresos y gastos", "Margen del mes", "Resultado final"])]},
    "educacion", "tutorial en pizarra: leer el resultado del mes", "Lee tu mes en 5 líneas", "Lee tu mes en 5 líneas.",
    "carrusel: portada claro sin visual + valor navy/claro alternado + captura marfil + mascota verde",
    M("@raquintetips en Instagram, «La importancia de saber leer el estado de resultados» (132x su mediana)", "https://www.instagram.com/reel/DgS_AXjsaey", "el ejemplo paso a paso de ingreso, costo y utilidad, sin jerga"),
    "Lee tu mes en 5 líneas.\nVendiste $6.000.000, producirlo costó $3.300.000 y tener abierto otros $1.500.000. Te quedaron $1.200.000: el 20 % de lo que vendes.\nKentra arma ese resultado solo con lo que anotas. {CTA}\n" + HT + " #Pymes")

add(d, "05-post", {"layout": "meme", "formato": "post", "tema": "marfil", "kicker": "Antes de surtir",
    "arriba": "Yo, antes de ir a surtir con la billetera llena:",
    "abajo": "Yo, al volver, sin anotar cuánto gasté:",
    "figura": "app", "globo": "¿Cuánto fue?",
    "cta": CTA_P},
    "ganancia-real", "meme de identificación", "Yo, antes de ir a surtir con la billetera llena", "La billetera va y viene; la cuenta, no.",
    "meme, marfil, dos escenas con la mascota",
    M("@arte.boutique en TikTok, «Todos los emprendedores antes de irse a surtir» (515x su mediana)", "https://www.tiktok.com/@arte.boutique/video/7716622486351236404", "el contraste billetera llena y vacía tras surtir"),
    "La billetera va y viene; la cuenta, no.\nSurtir es de las compras más grandes del mes, y es la que más se queda sin anotar. Sin ese número no sabes cuánto costó de verdad lo que vendes.\nAnota la compra el mismo día. {CTA}\n" + HT + " #NegocioPropio")

add(d, "03-historia", {"layout": "encuesta", "formato": "historia", "tema": "navy", "kicker": "Encuesta",
    "titulo": "¿Qué número **miras primero** en tu negocio?",
    "opciones": ["Lo que vendí", "Lo que gasté", "Lo que me queda"],
    "nota": "Mide en 2 minutos cómo están tus cuentas.",
    "cta": CTA_Q},
    "ganancia-real", "encuesta de hábito", "¿Qué número miras primero en tu negocio?", "¿Qué número miras primero",
    "encuesta, navy, tres opciones",
    M("@sabrinalugo.impulsa en TikTok, pregunta por el número del día", "https://www.tiktok.com/@sabrinalugo.impulsa/video/7717518054225087757", "preguntar por el número que cada dueño mira primero"))

if __name__ == "__main__":
    dias = sys.argv[1:] or sorted({k[0] for k in P})
    for (f, a), v in sorted(P.items()):
        if f not in dias: continue
        os.makedirs(f"piezas/{f}", exist_ok=True)
        with open(f"piezas/{f}/{a}.json", "w") as fh: json.dump(v["json"], fh, ensure_ascii=False, indent=1)
    meta = {f"{f}/{a}": {k: v[k] for k in v if k != "json"} | {"tipo": v["json"]["formato"] if v["json"]["layout"] != "carrusel" else "carrusel", "layout": v["json"]["layout"], "n": len(v["json"].get("slides", [])) or 1} for (f, a), v in P.items()}
    json.dump(meta, open("/tmp/meta-semana28.json", "w"), ensure_ascii=False, indent=1)
    print(len(P), "piezas;", sum(1 for k in P if k[0] in dias), "escritas")
