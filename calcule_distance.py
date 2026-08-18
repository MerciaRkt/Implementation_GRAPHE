from neo4j import GraphDatabase

URI = "bolt://localhost:7687"
USER = "neo4j"
PASSWORD = "neo4j"

driver = GraphDatabase.driver(
    URI,
    auth=(USER, PASSWORD)
)

def voisins(driver, nom):

    requete = """
    MATCH (s:Sommet)-[:LINK]-(v:Sommet)
    WHERE s.name = $nom
    RETURN v.name AS voisin
    """

    with driver.session() as session:

        resultat = session.run(requete, nom=nom)

        return [ligne["voisin"] for ligne in resultat]


def tous_les_sommets(driver):

    requete = """
    MATCH (s:Sommet)
    RETURN s.name AS nom
    """

    with driver.session() as session:

        resultat = session.run(requete)

        return [ligne["nom"] for ligne in resultat]








def calculeDistances(driver, depart):

    f = []
    couleur = {}
    distance = {}
    pere = {}

    sommets = tous_les_sommets(driver)

    for sommet in sommets:
        couleur[sommet] = "blanc"
        distance[sommet] = float("inf")
        pere[sommet] = None

    f.append(depart)
    couleur[depart] = "gris"
    distance[depart] = 0

    while len(f) > 0:
        sk = f[0]
        for si in voisins(driver, sk):
            if couleur[si] == "blanc":
                f.append(si)
                couleur[si] = "gris"
                distance[si] = distance[sk] + 1
                pere[si] = sk

        f.pop(0)
        couleur[sk] = "noir"

    return distance

