spam_words = [

    "free",
    "ganaste",
    "win",
    "winner",
    "congratulations",
    "oferta",
    "money",
    "alibaba",
    "king iptv",
    "sale",
    "payment_declined",
    "Warning!",
    "cobranza",
    "click here",
    "buy now",
    "click aqui",
    "dinero",
    "aduanas",
    "feedex"

]

def detect_spam(text):
    text = text.lower()

    for word in spam_words:
        if word in text:
            return True
    return False