# App mostrate nel sito. "buy" = Stripe Payment Link; "url" = sito esterno (nessun acquisto).
# Per aggiungere un'app: nuova voce qui, poi python3 build.py
APPS = [
 dict(slug="flyguide", nome="FlyGuide", prezzo="1,99", buy="https://buy.stripe.com/6oU9AU0hf66D9L31oE8og02",
  shots=["flyguide-1.jpg", "flyguide-2.jpg", "flyguide-3.jpg"],
  it=dict(card="La tua guida di viaggio che funziona anche senza internet: mappa della città, cosa vedere, dove mangiare e il tuo itinerario giorno per giorno, sempre sul telefono, anche in aereo.", sub="La guida di viaggio che funziona anche offline.",
   p="Scegli la città, salva tutto sul telefono e parti: mappa, luoghi da vedere, dove mangiare, consigli, trasporti e il tuo itinerario restano disponibili anche senza internet, in aereo, in treno o all'estero senza roaming.",
   come=[("Acquista", "Pagamento unico e sicuro con Stripe, nessun abbonamento."), ("Prepara il viaggio", "Apri l'app quando sei connesso e salva quello che ti serve."), ("Viaggia offline", "Consulta tutto anche senza internet, quando ti serve davvero.")],
   cosa=["Mappa offline della città con filtri (imperdibili, cultura, arte…)", "Guida: da vedere, mangiare, itinerari e consigli", "Itinerario giorno per giorno: mattina, pranzo, pomeriggio, cena", "FlyQuiz: quiz, bandiere e bussola, anche offline", "Si installa sul telefono come un'app, pagamento unico"]),
  es=dict(card="Tu guía de viaje que funciona sin internet: mapa de la ciudad, qué ver, dónde comer y tu itinerario día a día, siempre en el móvil, también en el avión.", sub="La guía de viaje que funciona también sin conexión.",
   p="Elige la ciudad, guarda todo en el móvil y viaja: mapa, lugares que ver, dónde comer, consejos, transporte y tu itinerario siguen disponibles sin internet, en el avión, en el tren o en el extranjero sin roaming.",
   come=[("Compra", "Pago único y seguro con Stripe, sin suscripción."), ("Prepara el viaje", "Abre la app cuando tengas conexión y guarda lo que necesitas."), ("Viaja sin conexión", "Consulta todo sin internet, cuando de verdad lo necesitas.")],
   cosa=["Mapa sin conexión de la ciudad con filtros (imprescindibles, cultura, arte…)", "Guía: qué ver, dónde comer, itinerarios y consejos", "Itinerario día a día: mañana, comida, tarde, cena", "FlyQuiz: preguntas, banderas y brújula, también sin conexión", "Se instala en el móvil como una app, pago único"])),
 dict(slug="idiom-app", nome="IdiomApp Host", prezzo="1,99", buy="https://buy.stripe.com/8x23cw9RP52z7CVd7m8og03",
  it=dict(card="Il corso di inglese per chi accoglie turisti: prenotazioni, check-in, problemi e check-out con le frasi vere degli ospiti. Lezioni brevi e a gioco, anche offline.", sub="L'inglese che ti serve davvero per parlare con i tuoi ospiti.",
   p="English for Tourism & Hospitality: un corso di inglese A1 per host, B&B, receptionist e property manager, dall'italiano o dallo spagnolo. Si impara giocando con Rolly, la valigia guida, pochi minuti al giorno.",
   come=[("Acquista", "Pagamento unico e sicuro con Stripe, nessun abbonamento."), ("Crea il tuo profilo", "Nome e PIN: ognuno ha il suo progresso, anche in famiglia o nel team."), ("Gioca ogni giorno", "Lezioni brevi, sfida lampo quotidiana, punti e serie di giorni.")],
   cosa=["10 fasi e 61 lezioni: prenotazioni, check-in, problemi, pagamenti, check-out", "306 frasi e 102 domande vere degli ospiti", "Esercizi «Cosa ti dice l'ospite?» e «Cosa gli rispondi?», con voce in inglese", "10 dialoghi completi host-ospite e 11 bonus di conversazione", "Funziona anche offline e si installa sul telefono"]),
  es=dict(card="El curso de inglés para quien recibe turistas: reservas, check-in, problemas y check-out con frases reales de huéspedes. Lecciones cortas y en forma de juego, también sin conexión.", sub="El inglés que de verdad necesitas para hablar con tus huéspedes.",
   p="English for Tourism & Hospitality: un curso de inglés A1 para anfitriones, B&B, recepcionistas y property managers, desde el español o el italiano. Se aprende jugando con Rolly, la maleta guía, pocos minutos al día.",
   come=[("Compra", "Pago único y seguro con Stripe, sin suscripción."), ("Crea tu perfil", "Nombre y PIN: cada uno con su progreso, también en familia o en el equipo."), ("Juega cada día", "Lecciones cortas, desafío relámpago diario, puntos y racha.")],
   cosa=["10 fases y 61 lecciones: reservas, check-in, problemas, pagos, check-out", "306 frases y 102 preguntas reales de huéspedes", "Ejercicios «¿Qué te dice el huésped?» y «¿Qué le contestas?», con voz en inglés", "10 diálogos completos anfitrión-huésped y 11 bonus de conversación", "Funciona sin conexión y se instala en el móvil"])),
 dict(slug="geoguest", nome="GeoGuest", url="https://geoguestpro.eu",
  it=dict(card="Scopri come le intelligenze artificiali (ChatGPT, Gemini, Perplexity) vedono il tuo alloggio e cosa migliorare: report di visibilità in PDF e contenuti social, senza abbonamento.", sub="Strumenti per host e ospiti, pensati per chi gestisce case vacanza."),
  es=dict(card="Descubre cómo ven tu alojamiento las inteligencias artificiales (ChatGPT, Gemini, Perplexity) y qué mejorar: informe de visibilidad en PDF y contenidos para redes, sin suscripción.", sub="Herramientas para anfitriones y huéspedes, pensadas para quien gestiona viviendas vacacionales.")),
]
T = {
 "it": dict(shots="Come si vede", dir="app", how="Come funziona", get="Cosa ottieni", buy="Acquista ora", once="pagamento unico", safe="Pagamento sicuro con Stripe: carta, Apple Pay, Google Pay e altri metodi.", visit="Vai al sito", see="Scopri e acquista"),
 "es": dict(shots="Así se ve", dir="app", how="Cómo funciona", get="Qué obtienes", buy="Comprar ahora", once="pago único", safe="Pago seguro con Stripe: tarjeta, Apple Pay, Google Pay y otros métodos.", visit="Ir a la web", see="Descubre y compra"),
}
