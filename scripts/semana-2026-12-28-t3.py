#!/usr/bin/env python3
# Semana del 28 dic 2026 (Balvin, Creativo Kentra). Tanda 3: viernes 1, sábado 2 y domingo 3 ene.
import json, os, sys, importlib.util
spec = importlib.util.spec_from_file_location("t1", os.path.join(os.path.dirname(__file__), "semana-2026-12-28.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
add, M, CTA_H, CTA_Q, CTA_P, HT, AL, cierre_mascota = m.add, m.M, m.CTA_H, m.CTA_Q, m.CTA_P, m.HT, m.AL, m.cierre_mascota
P = m.P; P.clear()

# ---------------- VIERNES 1 ENE ----------------
d = "2027-01-01"
add(d, "01-historia", {"layout": "frase", "formato": "historia", "tema": "marfil", "kicker": "1 de enero",
    "frase": "Este año no voy a adivinar cuánto me queda. **Lo voy a saber.**",
    "porque": "Una predicción para 2027: el dueño que anota cada día decide con números.",
    "cta": CTA_H, "tamFrase": 84},
    "ganancia-real", "propósito de año nuevo con una predicción", "Este año no voy a adivinar cuánto me queda.", "Este año no voy a adivinar",
    "frase, marfil, frase grande con una línea de apoyo",
    M("Instagram Reels Trends diciembre 2026 (mean.ceo), recap con predicciones 2027", "https://blog.mean.ceo/instagram-reels-trends-december-2026/", "la predicción para 2027 dicha en una frase, aplicada a la cuenta del negocio"))

add(d, "04-post", {"layout": "tweet", "formato": "post", "tema": "blanco",
    "texto": "Enero es el mes en que **te llega la cuenta de diciembre.**",
    "pie": "Lo vendido se gastó, lo cobrado se pagó y lo fiado todavía no entra. Mírala antes del 5.",
    "cta": CTA_P},
    "educacion", "tarjeta de enero con la cuenta pendiente", "Enero es el mes en que te llega la cuenta de diciembre", "Lo que vendiste en diciembre ya se movió.",
    "tweet, blanco, tarjeta de publicación con frase fuerte",
    M("Kame ERP, «No repitas el colapso tributario»", AL + "1152404071009566", "el miedo a repetir un mal momento del año, dicho en una línea con orden de actuar"),
    "Lo que vendiste en diciembre ya se movió.\nUna parte se fue en proveedores, otra en arriendo y otra sigue en manos de clientes que aún no pagan. Enero muestra cuánto de todo eso fue tuyo.\nMira tu cuenta antes de que llegue el primer pago del mes. {CTA}\n" + HT + " #Enero")

add(d, "02-carrusel", {"layout": "carrusel", "formato": "post", "tema": "claro", "slides": [
    {"layout": "portada", "tema": "claro", "kicker": "Costos de enero", "titulo": "¿Quién paga el alza de costos? **Tú, si no lo calculas.**", "sub": "Un proveedor sube 8 % y tu precio sigue igual.", "visual": "none", "sinPildora": True},
    {"layout": "valor", "tema": "navy", "num": 1, "titulo": "Lo que pagabas", "texto": "Un producto que te costaba $50.000 y vendías en $80.000.", "ejemplo": {"filas": [["Precio", "$80.000"], ["Costo", "−$50.000", "rojo"], ["Te quedaba", "$30.000"]]}},
    {"layout": "valor", "tema": "claro", "num": 2, "titulo": "El proveedor sube 8 %", "texto": "Tu precio no se mueve, tu costo sí.", "ejemplo": {"filas": [["Costo nuevo", "−$54.000", "rojo"], ["Te queda", "$26.000"]]}},
    {"layout": "valor", "tema": "navy", "num": 3, "titulo": "Lo que pierdes al mes", "texto": "Con 100 ventas al mes, el alza se come tu ganancia.", "ejemplo": {"filas": [["Antes", "$3.000.000"], ["Ahora", "$2.600.000"], ["Pierdes", "−$400.000", "rojo"]]}},
    {"layout": "valor", "tema": "claro", "num": 4, "titulo": "Lo que necesitas subir", "texto": "Para recuperar tus $30.000 de ganancia, el precio debe llegar a $84.000.", "ejemplo": {"filas": [["Costo nuevo", "$54.000"], ["Precio para recuperar", "$84.000"], ["Alza al cliente", "+5 %"]]}},
    {"layout": "valor", "tema": "navy", "num": 5, "titulo": "Una decisión, no un susto", "texto": "Subes un poco, cambias de proveedor o ajustas el tamaño. Pero con la cuenta delante.", "ejemplo": {"filas": [["Subir 5 %", "+$400.000"], ["Otro proveedor", "+$250.000"]]}},
    {"layout": "captura", "tema": "marfil", "kicker": "Así lo ves en Kentra", "titulo": "Tu margen, **mes a mes**", "sub": "Ingresos, gastos y lo que te queda.", "captura": "movil-resultados-nov.png", "recorte": "382px"},
    cierre_mascota("verde", "Sube tu precio\ncon la cuenta.", ["Costos al día", "Margen por mes", "Decisiones con números"])]},
    "educacion", "alza de costos de enero con la cuenta del precio", "¿Quién paga el alza de costos? Tú, si no lo calculas.", "¿Quién paga el alza de costos?",
    "carrusel: portada claro sin visual + valor navy/claro alternado + captura marfil + mascota verde",
    M("Bind México, «¿Quién paga el alza de costos?»", AL + "2343643756175803", "la pregunta de enero sobre el alza de costos, resuelta con una cuenta de precio"),
    "¿Quién paga el alza de costos?\nUn proveedor sube 8 % y, si tu precio no se mueve, la diferencia sale de tu ganancia: $400.000 al mes con 100 ventas. El carrusel lo calcula paso a paso con cifras de ejemplo.\nKentra te muestra tu margen cada mes para decidir a tiempo. {CTA}\n" + HT + " #Precios")

add(d, "05-post", {"layout": "recibo", "formato": "post", "tema": "marfil", "kicker": "Una venta cualquiera",
    "titulo": "Vendiste $85.000. **¿Cuánto fue tuyo?**", "negocio": "Venta del día",
    "items": [["Cobraste", "$85.000"], ["Costo del producto", "−$41.000"], ["Comisión de pago", "−$2.500"], ["Domicilio", "−$7.000"]],
    "total": ["Te quedó", "$34.500"], "cta": CTA_P},
    "ganancia-real", "recibo de una venta con lo que queda", "Vendiste $85.000. ¿Cuánto fue tuyo?", "De $85.000 cobrados, $34.500 son tuyos.",
    "recibo, marfil, cuatro filas y total",
    M("@sabrinalugo.impulsa en TikTok, «Le digo a mi pareja cuánto cerré el día de hoy» (98,9x su mediana)", "https://www.tiktok.com/@sabrinalugo.impulsa/video/7717518054225087757", "la cuenta dicha en voz alta con la cifra final al terminar"),
    "De $85.000 cobrados, $34.500 son tuyos.\nResta el costo del producto, la comisión de pago y el domicilio y verás que la venta no es el número que entra, sino el que queda.\nHaz esta resta con cada venta del año. {CTA}\n" + HT + " #GananciaReal")

add(d, "03-historia", {"layout": "captura", "formato": "historia", "tema": "claro", "kicker": "Cuentas por cobrar",
    "titulo": "Lo que te deben, **a la vista**", "sub": "Quién te debe y cuánto, sin buscar en el chat.",
    "captura": "movil-cuentas-lista-dic.png", "recorte": "60px", "anchoCel": 800, "cta": CTA_H},
    "funcionalidades", "captura real de cuentas por cobrar", "Lo que te deben, a la vista", "Lo que te deben, a la vista",
    "captura, claro, celular con la pantalla real de cuentas",
    M("Alegra, «Tu cuenta te espera»", AL + "1640530910653069", "invitar a volver a mirar la cuenta, con lo pendiente a la vista"))

# ---------------- SÁBADO 2 ENE ----------------
d = "2027-01-02"
add(d, "01-historia", {"layout": "encuesta", "formato": "historia", "tema": "blanco", "kicker": "Encuesta",
    "titulo": "¿Sabes cuánto **te queda hasta el 15?**",
    "opciones": ["Sí, al peso", "Más o menos", "Ni idea"],
    "nota": "Mide en 2 minutos cómo están tus cuentas.", "cta": CTA_Q},
    "ganancia-real", "encuesta de cuánto te queda hasta mitad de mes", "¿Sabes cuánto te queda hasta el 15?", "¿Sabes cuánto te queda",
    "encuesta, blanco, tres opciones",
    M("Zeta Finanzas Personales, «Cuánto te queda hasta la quincena»", AL + "1533792155390666", "la pregunta de cuánto queda en un horizonte corto"))

add(d, "04-post", {"layout": "split", "formato": "post", "tema": "blanco", "kicker": "Clientes",
    "arriba": {"kicker": "Lo que dices", "texto": "«Necesito clientes nuevos.»", "tam": 72, "play": False},
    "abajo": {"kicker": "La cuenta de 20 ventas de $50.000", "filas": [["20 clientes nuevos", "−$240.000"], ["20 que vuelven", "−$20.000"], ["Diferencia a tu favor", "$220.000", "res"]]},
    "cta": CTA_P, "ajustar": True},
    "educacion", "clientes nuevos contra clientes que vuelven", "Necesito clientes nuevos", "Un cliente nuevo cuesta más que uno que vuelve.",
    "split, blanco, frase arriba y cuenta abajo",
    M("Alegra, «Tu cuenta te espera»", AL + "1640530910653069", "invitar a volver a quien ya compró, con la cuenta de lo que cuesta cada camino"),
    "Un cliente nuevo cuesta más que uno que vuelve.\nEn publicidad, conseguir 20 clientes nuevos cuesta $240.000; escribirle a 20 que ya te compraron, $20.000. La diferencia de $220.000 es lo que dejas de ganar si solo miras hacia afuera.\nAnota quién te compra y cuándo vuelve. {CTA}\n" + HT + " #Clientes")

add(d, "02-carrusel", {"layout": "carrusel", "formato": "post", "tema": "noche", "slides": [
    {"layout": "portada", "tema": "noche", "kicker": "Tu plata", "titulo": "4 cajones **para lo que te queda del mes**", "sub": "Antes de gastarlo, repártelo.", "visual": "none", "sinPildora": True},
    {"layout": "valor", "tema": "claro", "num": 1, "titulo": "Primero, lo que ya debes", "texto": "Pagos pendientes y compromisos del mes salen antes que todo.", "ejemplo": {"filas": [["Te quedó", "$2.000.000"], ["Pagos pendientes", "−$600.000", "rojo"]]}},
    {"layout": "valor", "tema": "navy", "num": 2, "titulo": "Segundo, una reserva", "texto": "Un colchón para el mes flojo. Empieza con el 10 %.", "ejemplo": {"filas": [["Reserva", "$200.000"], ["Meta", "1 mes de gastos fijos"]]}},
    {"layout": "valor", "tema": "claro", "num": 3, "titulo": "Tercero, el negocio", "texto": "Mercancía, equipos o publicidad para crecer.", "ejemplo": {"filas": [["Para crecer", "$400.000"], ["Queda para ti", "$800.000"]]}},
    {"layout": "valor", "tema": "navy", "num": 4, "titulo": "Cuarto, lo tuyo", "texto": "Lo que queda es tu pago. Si no sale ninguno, el negocio no alcanza.", "ejemplo": {"filas": [["Para ti", "$800.000"], ["Del total", "40 %"]]}},
    {"layout": "valor", "tema": "claro", "num": 5, "titulo": "Un cajón por mes", "texto": "Revisa los cuatro a fin de mes y ajusta.", "ejemplo": {"filas": [["Pagos", "$600.000"], ["Reserva", "$200.000"], ["Negocio", "$400.000"], ["Tú", "$800.000"]]}},
    {"layout": "captura", "tema": "marfil", "kicker": "Así lo ves en Kentra", "titulo": "Lo que va a quedar, **antes de gastarlo**", "sub": "La proyección de tu caja en una pantalla.", "captura": "movil-analisis-23nov.png", "recorte": "560px"},
    cierre_mascota("verde", "Reparte tu mes\ncon la cuenta.", ["Lo que te quedó", "Lo que debes", "Lo que puedes usar"])]},
    "educacion", "reparto de lo que queda en cuatro cajones", "4 cajones para lo que te queda del mes", "4 cajones para lo que te queda del mes.",
    "carrusel: portada noche sin visual + valor claro/navy alternado + captura marfil + mascota verde",
    M("Kame ERP, «Evita problemas de liquidez»", AL + "1327058449560599", "la preocupación por tener plata cuando toca pagar, resuelta con un reparto simple"),
    "4 cajones para lo que te queda del mes.\nPagos pendientes, una reserva, el negocio y lo tuyo, con un ejemplo de $2.000.000 repartido paso a paso.\nKentra te muestra cuánto te queda antes de gastarlo. {CTA}\n" + HT + " #FlujoDeCaja")

add(d, "05-post", {"layout": "pregunta", "formato": "post", "tema": "blanco", "kicker": "Tu tiempo",
    "titulo": "¿Cuánto vale **una hora de tu trabajo?**",
    "sub": "Si te quedan $2.000.000 al mes por 208 horas, tu hora vale unos $9.600.",
    "cta": CTA_P},
    "ganancia-real", "cuánto vale una hora de tu trabajo", "¿Cuánto vale una hora de tu trabajo?", "¿Cuánto vale una hora de tu trabajo?",
    "pregunta, blanco, titular enorme con cuenta corta",
    M("@danielyssauri en Instagram, «Trabajar más no significa ganar más» (82,9x su mediana)", "https://www.instagram.com/reel/DgjWQ1SKbdR", "la pregunta que pasa de cuánto trabajas a cuánto te queda por hora"),
    "¿Cuánto vale una hora de tu trabajo?\nSi al mes te quedan $2.000.000 y trabajas 208 horas, cada hora te deja unos $9.600. Es la cifra que te dice si una venta pequeña vale tu tiempo.\nCalcúlala con lo que de verdad te queda. {CTA}\n" + HT + " #TuTiempo")

add(d, "03-historia", {"layout": "captura", "formato": "historia", "tema": "verde", "kicker": "Resultados",
    "titulo": "El resultado del mes, **sin sumar a mano**", "sub": "Ingresos, gastos y margen en una pantalla.",
    "captura": "movil-resultados.png", "recorte": "470px", "anchoCel": 800, "cta": CTA_H},
    "funcionalidades", "captura real de Resultados", "El resultado del mes, sin sumar a mano", "El resultado del mes, sin sumar a mano",
    "captura, verde, celular con la pantalla real de Resultados",
    M("@negociosconval en TikTok, «Negocios que manejan todo entre 5 aplicaciones» (204x su mediana)", "https://www.tiktok.com/@negociosconval/video/7716351432525483284", "la demo de una sola app donde se anota todo"))

# ---------------- DOMINGO 3 ENE ----------------
d = "2027-01-03"
add(d, "01-historia", {"layout": "reto", "formato": "historia", "tema": "noche", "kicker": "Reto",
    "titulo": "Vendiste 30 prendas a $25.000 y te devolvieron 3. **¿Cuánto cobraste de verdad?**",
    "opciones": [{"texto": "$750.000"}, {"texto": "$675.000", "ok": True}, {"texto": "$725.000"}],
    "nota": "27 × $25.000 = $675.000.", "cta": CTA_Q},
    "ganancia-real", "reto de ventas con devoluciones", "¿Cuánto cobraste de verdad?", "Vendiste 30 prendas a $25.000",
    "reto, noche, tres opciones con respuesta en la nota",
    M("@sabrinalugo.impulsa en TikTok, «Le digo a mi pareja cuánto cerré el día de hoy» (98,9x su mediana)", "https://www.tiktok.com/@sabrinalugo.impulsa/video/7717518054225087757", "sumar y restar a viva voz hasta la cifra final"))

add(d, "04-post", {"layout": "lista", "formato": "post", "tema": "claro", "kicker": "Domingo",
    "titulo": "Tu domingo de 10 minutos: **4 cosas antes del lunes**",
    "items": ["Lo que cobraste esta semana", "Lo que debes pagar el lunes", "El gasto que más subió", "Cuánto te quedó"],
    "cierre": "Diez minutos hoy te ahorran un susto mañana.", "cta": CTA_P},
    "habitos", "lista de revisión del domingo", "Tu domingo de 10 minutos", "Diez minutos el domingo cambian tu lunes.",
    "lista, claro, cuatro pasos con cierre",
    M("Chipax, «Parte el 2027 en orden»", AL + "1652034002759744", "la promesa de arrancar en orden, convertida en una rutina corta"),
    "Diez minutos el domingo cambian tu lunes.\nRevisa lo que cobraste, lo que debes pagar, el gasto que más subió y cuánto te quedó de la semana.\nCon Kentra esas cuatro cosas ya están en pantalla. {CTA}\n" + HT + " #Rutina")

add(d, "02-carrusel", {"layout": "carrusel", "formato": "post", "tema": "blanco", "slides": [
    {"layout": "portada", "tema": "blanco", "kicker": "Capital de trabajo", "titulo": "¿Cuánta plata necesita tu negocio **para respirar?**", "sub": "Una cuenta en 4 pasos, con cifras de ejemplo.", "visual": "none", "sinPildora": True},
    {"layout": "valor", "tema": "navy", "num": 1, "titulo": "Un mes de gastos fijos", "texto": "Arriendo, servicios y ayuda, vendas o no.", "ejemplo": {"filas": [["Arriendo", "$1.200.000"], ["Servicios y ayuda", "$1.300.000"], ["Un mes de fijos", "$2.500.000"]]}},
    {"layout": "valor", "tema": "claro", "num": 2, "titulo": "El inventario que rota", "texto": "La mercancía que repones cada mes para poder vender.", "ejemplo": {"filas": [["Reposición mensual", "$3.000.000"]]}},
    {"layout": "valor", "tema": "navy", "num": 3, "titulo": "Lo que tardas en cobrar", "texto": "Si fías a 15 días, tu plata sale antes de volver.", "ejemplo": {"filas": [["Fiado del mes", "$1.500.000"], ["Tarda en volver", "15 días"]]}},
    {"layout": "valor", "tema": "claro", "num": 4, "titulo": "Súmalo", "texto": "Ese es el colchón mínimo para no frenar el negocio.", "ejemplo": {"filas": [["Fijos", "$2.500.000"], ["Inventario", "$3.000.000"], ["Fiado", "$1.500.000"], ["Capital de trabajo", "$7.000.000"]]}},
    {"layout": "valor", "tema": "navy", "num": 5, "titulo": "¿Cuánto tienes hoy?", "texto": "Si tienes $4.000.000, te faltan $3.000.000: vende al contado o fía menos.", "ejemplo": {"filas": [["Necesitas", "$7.000.000"], ["Tienes", "$4.000.000"], ["Te faltan", "$3.000.000", "rojo"]]}},
    {"layout": "captura", "tema": "marfil", "kicker": "Así lo ves en Kentra", "titulo": "Lo que debes y lo que **te deben**", "sub": "Cuentas por pagar y por cobrar en una pantalla.", "captura": "movil-cuentas.png", "recorte": "560px"},
    cierre_mascota("navy", "Respira con\ntu cuenta clara.", ["Lo que debes", "Lo que te deben", "Lo que tienes"])]},
    "educacion", "capital de trabajo en cuatro pasos", "¿Cuánta plata necesita tu negocio para respirar?", "¿Cuánta plata necesita tu negocio para respirar?",
    "carrusel: portada blanco sin visual + valor navy/claro alternado + captura marfil + mascota navy",
    M("Kame ERP, «¿Vendes y no ves la plata?»", AL + "1327058449560599", "la pregunta del dolor de caja, resuelta con una cuenta de colchón mínimo"),
    "¿Cuánta plata necesita tu negocio para respirar?\nGastos fijos de un mes, inventario que rota y plata fiada: con un ejemplo, $7.000.000 de capital de trabajo, paso a paso.\nKentra te muestra lo que debes y lo que te deben. {CTA}\n" + HT + " #CapitalDeTrabajo")

add(d, "05-post", {"layout": "reparto", "formato": "post", "tema": "marfil", "kicker": "Tienda de ropa",
    "titulo": "Un mes de $6.000.000: **¿en qué se va?**", "total": "$6.000.000",
    "partes": [["Te queda", "$1.200.000", 20], ["Mercancía", "$3.000.000", 50], ["Arriendo y servicios", "$1.200.000", 20], ["Publicidad", "$600.000", 10]],
    "cierre": "De $6.000.000 vendidos, $1.200.000 son tuyos.", "cta": CTA_P},
    "ganancia-real", "reparto de un mes de ventas", "Un mes de $6.000.000: ¿en qué se va?", "¿En qué se va un mes de $6.000.000?",
    "reparto, marfil, barra apilada con cuatro partes",
    M("@capitaljoven0 en Instagram, «Cuánto sacas si abres una barbería con tu bro» (110x su mediana)", "https://www.instagram.com/reel/DgldrTEN2s8", "las partes de un ingreso hasta llegar a lo que queda"),
    "¿En qué se va un mes de $6.000.000?\nMitad en mercancía, una quinta parte en arriendo y servicios, un décimo en publicidad. Lo que queda: $1.200.000.\nVe cada parte de tu mes antes de que se vaya. {CTA}\n" + HT + " #Ventas")

add(d, "03-historia", {"layout": "captura", "formato": "historia", "tema": "navy", "kicker": "Movimientos",
    "titulo": "Cada movimiento, **en su lugar**", "sub": "Ventas, pagos y transferencias, anotados.",
    "captura": "movil-movimientos-19dic.png", "recorte": "60px", "anchoCel": 800, "cta": CTA_H},
    "funcionalidades", "captura real de movimientos", "Cada movimiento, en su lugar", "Cada movimiento, en su lugar",
    "captura, navy, celular con la pantalla real de movimientos",
    M("Siigo, «Todo tu negocio en un solo lugar»", AL + "1155808200562838", "la promesa de ver todo en un solo lugar, mostrada con la pantalla real"))

if __name__ == "__main__":
    for (f, a), v in sorted(P.items()):
        os.makedirs(f"piezas/{f}", exist_ok=True)
        json.dump(v["json"], open(f"piezas/{f}/{a}.json", "w"), ensure_ascii=False, indent=1)
    meta = {f"{f}/{a}": {k: v[k] for k in v if k != "json"} | {"tipo": v["json"]["formato"] if v["json"]["layout"] != "carrusel" else "carrusel", "layout": v["json"]["layout"], "n": len(v["json"].get("slides", [])) or 1} for (f, a), v in P.items()}
    json.dump(meta, open("/tmp/meta-t3.json", "w"), ensure_ascii=False, indent=1)
