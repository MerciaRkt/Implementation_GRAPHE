from neo4j import GraphDatabase

URI = "bolt://localhost:7687"
USER = "neo4j"
PASSWORD = "neo4j"

driver = GraphDatabase.driver(
    URI,
    auth=(USER, PASSWORD)
)


couleur = {}
pere = {}


def voisins(driver, nom):

    requete = """
    MATCH (s:Sommet)-[:LINK]-(v:Sommet)
    WHERE s.name = $nom
    RETURN v.name AS voisin
    """

    with driver.session() as session:

        resultat = session.run(requete, nom=nom)

        return [ligne["voisin"] for ligne in resultat]


def DFSrec(driver, sommet):
    couleur[sommet] = "gris"

    for voisin in voisins(driver, sommet):
        if couleur[voisin] == "blanc":
            pere[voisin] = sommet
            DFSrec(driver, voisin)
            
    couleur[sommet] = "noir"