# Negozio Etsy: materiali pronti per host. Per aggiungere un prodotto: nuova riga qui, poi python3 build.py
SHOP = "https://www.etsy.com/shop/TurismoETecnologIA"
PRODOTTI = [
 ("4634376709", "Kit Host Completo: 8 strumenti", "Promozioni, calendario iCal, gestionale, welcome book, pulizie e altro in un unico pacchetto.", "23,90", "Kit"),
 ("4634374759", "Welcome Book casa vacanze", "Guida ospiti e guida della zona modificabile in Word.", "6,30", "Word"),
 ("4634380092", "8 cartelli casa vacanze", "Wi-Fi, vietato fumare, check-out, raccolta differenziata. Italiano e inglese.", "3,90", "PDF"),
 ("4634380932", "Inglese per host", "Dizionario e frasi pronte per parlare con gli ospiti.", "4,70", "PDF"),
 ("4634372121", "Calendario prenotazioni automatico", "Google Sheets che sincronizza gli iCal di Booking.com e Airbnb.", "7,90", "Sheets"),
 ("4634374246", "Calcolatore promozioni Booking.com", "Con calendario festività 2027. Excel e Google Sheets.", "6,30", "Excel"),
 ("4634377720", "Gestionale utili e contabilità", "Spese con IVA, costi fissi, inventario e utile reale.", "9,90", "Excel"),
 ("4634373709", "Kit pulizie casa vacanze", "Planning addetti e pagamenti in Excel + checklist da stampare.", "5,50", "Excel"),
 ("4634378790", "Rendiconto proprietari", "Report mensile per property manager con commissione e saldo.", "7,90", "Excel"),
]
T = {
 "it": dict(page="negozio.html", nav="Negozio", kick="Il negozio su Etsy", h="Materiali pronti per host",
  p="Modelli, fogli Excel e Google Sheets, welcome book e cartelli già fatti: li scarichi, li personalizzi e li usi subito nella tua casa vacanze.",
  buy="Vedi su Etsy", all="Vai al negozio Etsy →", note="Prodotti digitali, si scaricano subito dopo l'acquisto su Etsy. Nel negozio trovi anche i kit per matrimoni ed eventi."),
 "es": dict(page="tienda.html", nav="Tienda", kick="La tienda en Etsy", h="Materiales listos para anfitriones",
  p="Plantillas, hojas Excel y Google Sheets, welcome book y carteles ya hechos: los descargas, los personalizas y los usas enseguida en tu vivienda vacacional.",
  buy="Ver en Etsy", all="Ir a la tienda Etsy →", note="Productos digitales, en italiano (algunos también en inglés y español). Se descargan justo después de la compra en Etsy. En la tienda también hay kits para bodas y eventos."),
}
