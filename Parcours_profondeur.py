def DFS (G . depart) :
    p = []
    pere = {}
    couleur = {}

    for sommet in G.nodes() :
        pere[sommet] = None 
        couleur[sommet] = "blanc"

    p.append(depart)
    couleur[depart] = "gris"

    while len(p) > 0 :
        sommet = p[-1]
        trouve = False

        for voisin in G.neighbors(sommet) : 
            if couleur[voisin] == "blanc":
                p.append(voisin)
                couleur[voisin] = "gris"
                pere[voisin] = sommet

                trouve = True 
                break

        if trouve == False :
                p.pop()
                couleur[sommet] = "noir"   

    return (pere)
