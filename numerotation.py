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
num = {}
cpt = 1

def tous_les_sommets(driver):

    requete = """
    MATCH (s:Sommet)
    RETURN s.name AS nom
    """

    with driver.session() as session:
        resultat = session.run(requete)

        sommets = []
        for ligne in resultat:
            sommets.append(ligne["nom"])

        return sommets


def voisins(driver, nom):

    requete = """
    MATCH (s:Sommet)-[:LINK]-(v:Sommet)
    WHERE s.name = $nom
    RETURN v.name AS voisin
    """

    with driver.session() as session:
        resultat = session.run(requete,nom=nom)

        voisins = []
        for ligne in resultat:
            voisins.append(ligne["voisin"])
        return voisins


# DFS récursif
def DFSrec(driver, sommet):
    global cpt
    couleur[sommet] = "gris"

    for voisin in voisins(driver, sommet):
        if couleur[voisin] == "blanc":
            pere[voisin] = sommet
            DFSrec(driver, voisin)

    couleur[sommet] = "noir"
    num[sommet] = cpt
    cpt = cpt + 1



def DFSnum(driver):
    global cpt
    cpt = 1
    sommets = tous_les_sommets(driver)

    for sommet in sommets:
        couleur[sommet] = "blanc"
        pere[sommet] = None
        num[sommet] = None

    for sommet in sommets:
        if couleur[sommet] == "blanc":
            DFSrec(driver, sommet)



DFSnum(driver)
driver.close()



