# Module de facturation - version "legacy".
# Écrit vite, il fonctionne à peu près... mais il contient des bugs
# et il est difficile à lire. C'est exprès : c'est votre terrain de jeu !


def calcul_facture(l, t, c=None):
    s = 0
    if not l :
        raise ValueError("La liste est vide")
    #pour chaque item la somme s = prix de x * quantité de x
    for x in l:
        s = s + x[1] * x[2]
    #réduction pour les commandes de plus de 100€
    if s >= 100:
        if s > 500:
            s = s * 0.90
        else:
            s = s * 0.95
    #réductions liées au statut
    if t == "pro":
        s = s * 0.92
    elif t == "fidele":
        s = s * 0.97
    elif t == "standard":
        s = s
    else:
        raise ValueError("type client inconnu")
    #codes promo
    if c == "SOLDES":
        s = s * 0.85
    elif c is not None and c != "BIENVENUE":
        raise ValueError("code promo inconnu")
    #frais de livraison
    if s < 50:
        s = s + 5.9
    #tva
    s = s * 1.2
    if c == "BIENVENUE":
        s = s - 10
    return int(s * 100) / 100


def resume_facture(l, t, c=None):
    s = 0
    for x in l:
        s = s + x[1] * x[2]
    r = 0
    if s > 100:
        if s > 500:
            r = 10
        else:
            r = 5
    return ("Sous-total: " + str(s) + " EUR, remise volume: " + str(r)
            + "%, total TTC: " + str(calcul_facture(l, t, c)) + " EUR")
