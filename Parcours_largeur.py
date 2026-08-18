import networkx as nx 
import matplotlib.pyplot as plt

def BFS (G , depart) :
    f = [] 
    couleur ={}
    pere = {}

    for sommet in G.nodes :
        couleur[sommet]= "blanc" 
        pere[sommet]= None

    f.append(depart)
    couleur[depart] = "gris"

    while len(f) > 0 :
        sommet = f[0] 
        for voisin in G.neighbors(sommet):
            if couleur[voisin] == "blanc" :
                f.append(voisin)
                couleur[voisin] = "gris"
                pere[voisin] =  sommet

        f.pop(0)
        couleur[sommet] = "noir"
    
    return(pere)
    