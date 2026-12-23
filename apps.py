# App mostrate nel sito. "buy" = Stripe Payment Link; "url" = sito esterno (nessun acquisto).
# Per aggiungere un'app: nuova voce qui, poi python3 build.py
APPS = [
 dict(slug="flyguide", nome="FlyGuide", prezzo="1,99", buy="https://buy.stripe.com/6oU9AU0hf66D9L31oE8og02",
  it=dict(sub="La guida di viaggio che funziona anche offline.",
   p="FlyGuide raccoglie le informazioni utili del tuo viaggio in un'unica app che resta disponibile anche senza connessione: in aereo, all'estero senza roaming o dove il segnale non arriva.",
   come=[("Acquista", "Pagamento unico e sicuro con Stripe, nessun abbonamento."), ("Prepara il viaggio", "Apri l'app quando sei connesso e salva quello che ti serve."), ("Viaggia offline", "Consulta tutto anche senza internet, quando ti serve davvero.")],
   cosa=["Funziona anche senza connessione", "Pensata per chi viaggia, anche per la prima volta", "Pagamento unico, senza abbonamento", "Aggiornamenti inclusi"]),
  es=dict(sub="La guía de viaje que funciona también sin conexión.",
   p="FlyGuide reúne la información útil de tu viaje en una sola app que sigue disponible sin conexión: en el avión, en el extranjero sin roaming o donde no llega la cobertura.",
   come=[("Compra", "Pago único y seguro con Stripe, sin suscripción."), ("Prepara el viaje", "Abre la app cuando tengas conexión y guarda lo que necesitas."), ("Viaja sin conexión", "Consulta todo sin internet, cuando de verdad lo necesitas.")],
   cosa=["Funciona sin conexión", "Pensada para quien viaja, también por primera vez", "Pago único, sin suscripción", "Actualizaciones incluidas"])),
 dict(slug="idiom-app", nome="Idiom App", prezzo="1,99", buy="https://buy.stripe.com/8x23cw9RP52z7CVd7m8og03",
  it=dict(sub="Impara le lingue con piccole sfide quotidiane.",
   p="Idiom App ti fa imparare una lingua pochi minuti al giorno, con sfide brevi e frasi utili per viaggiare e per accogliere meglio gli ospiti stranieri.",
   come=[("Acquista", "Pagamento unico e sicuro con Stripe, nessun abbonamento."), ("Scegli la lingua", "Parti dal tuo livello, anche da zero."), ("Una sfida al giorno", "Pochi minuti, frasi vere, progressi che vedi.")],
   cosa=["Sfide brevi ogni giorno", "Frasi utili per viaggi e accoglienza", "Pagamento unico, senza abbonamento", "Aggiornamenti inclusi"]),
  es=dict(sub="Aprende idiomas con pequeños retos diarios.",
   p="Idiom App te ayuda a aprender un idioma en pocos minutos al día, con retos breves y frases útiles para viajar y recibir mejor a huéspedes extranjeros.",
   come=[("Compra", "Pago único y seguro con Stripe, sin suscripción."), ("Elige el idioma", "Empieza desde tu nivel, también desde cero."), ("Un reto al día", "Pocos minutos, frases reales, progresos que se notan.")],
   cosa=["Retos breves cada día", "Frases útiles para viajes y acogida", "Pago único, sin suscripción", "Actualizaciones incluidas"])),
 dict(slug="geoguest", nome="GeoGuest", url="https://geoguestpro.eu",
  it=dict(sub="Strumenti per host e ospiti, pensati per chi gestisce case vacanza."),
  es=dict(sub="Herramientas para anfitriones y huéspedes, pensadas para quien gestiona viviendas vacacionales.")),
]
T = {
 "it": dict(dir="app", how="Come funziona", get="Cosa ottieni", buy="Acquista ora", once="pagamento unico", safe="Pagamento sicuro con Stripe: carta, Apple Pay, Google Pay e altri metodi.", visit="Vai al sito", see="Scopri e acquista"),
 "es": dict(dir="app", how="Cómo funciona", get="Qué obtienes", buy="Comprar ahora", once="pago único", safe="Pago seguro con Stripe: tarjeta, Apple Pay, Google Pay y otros métodos.", visit="Ir a la web", see="Descubre y compra"),
}
