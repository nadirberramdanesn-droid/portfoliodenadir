import random

# ===============================
# Classe mère : Catamaran
# ===============================

class Catamaran:

    def __init__(self, nom, categorie):
        self.nom = nom
        self.categorie = categorie

    # accesseurs
    def get_nom(self):
        return self.nom

    def get_categorie(self):
        return self.categorie

    # mutateurs
    def set_nom(self, nom):
        self.nom = nom

    def set_categorie(self, categorie):
        self.categorie = categorie

    # afficher caractéristiques
    def afficheCaracteristiquesCatamaran(self, typeCatamaran):

        print("------ Catamaran ------")
        print("Nom :", self.nom)
        print("Catégorie :", self.categorie)
        print("Type :", typeCatamaran)

    # catamaran prêt
    def afficheCatamaranPret(self):
        print("Le catamaran", self.nom, "est prêt à prendre la mer !")

    # nombre passagers aléatoire
    def trouverNbPassager(self):
        return random.randint(0,15)

    # nombre équipage aléatoire
    def trouverUnEquipage(self):
        return random.randint(0,8)



# ===============================
# Classe fille : Catamaran_loisir
# ===============================

class Catamaran_loisir(Catamaran):

    def __init__(self, nom, categorie, voileEnroulante, coqueRotomoulee):

        super().__init__(nom,categorie)

        self.voileEnroulante = voileEnroulante
        self.coqueRotomoulee = coqueRotomoulee

    # accesseurs
    def get_voile(self):
        return self.voileEnroulante

    def get_coque(self):
        return self.coqueRotomoulee

    # mutateurs
    def set_voile(self, voile):
        self.voileEnroulante = voile

    def set_coque(self, coque):
        self.coqueRotomoulee = coque


    # traitement équipage
    def traiterEquipageCatamaran_loisir(self):

        equipage = self.trouverUnEquipage()

        if 1 <= equipage <= 3:
            print("Les membres d’équipage sont composés de",equipage,"personnes")
            return True

        elif equipage > 3:
            print("Nombre d’équipage supérieur au nombre requis : équipage refusé")
            return False

        else:
            print("Pas de navigateur pour ce catamaran")
            return False


    # traitement passagers
    def traiterPassagersCatamaran_loisirs(self):

        passagers = self.trouverNbPassager()

        if 1 <= passagers <= 12:
            print(passagers,"passagers ont pris place à bord")
            return True

        elif passagers > 12:
            print("nombre passagers refusés, Catamaran complet")
            return False

        else:
            print("Pas de passager à transporter")
            return False


    # afficher caractéristiques
    def afficherCaracterisqueCatamaran_loisir(self):

        self.afficheCaracteristiquesCatamaran("Loisir")

        print("Voile enroulante :", self.voileEnroulante)
        print("Coque rotomoulée :", self.coqueRotomoulee)

        equipageOK = self.traiterEquipageCatamaran_loisir()
        passagerOK = self.traiterPassagersCatamaran_loisirs()

        if equipageOK and passagerOK:
            self.afficheCatamaranPret()



# ===============================
# Classe fille : Catamaran_sportif
# ===============================

class Catamaran_sportif(Catamaran):

    def __init__(self, nom, categorie, foc, derivesPivotantes, grandeVoile):

        super().__init__(nom,categorie)

        self.foc = foc
        self.derivesPivotantes = derivesPivotantes
        self.grandeVoile = grandeVoile


    # accesseurs
    def get_foc(self):
        return self.foc

    def get_derives(self):
        return self.derivesPivotantes

    def get_grandeVoile(self):
        return self.grandeVoile


    # mutateurs
    def set_foc(self, foc):
        self.foc = foc

    def set_derives(self, derives):
        self.derivesPivotantes = derives

    def set_grandeVoile(self, voile):
        self.grandeVoile = voile


    # traitement équipage
    def traiterEquipageCatamaran_sportif(self):

        equipage = self.trouverUnEquipage()

        if 1 <= equipage <= 6:
            print("Les membres d’équipage sont composés de",equipage,"personnes")
            return True

        elif equipage > 6:
            print("Nombre d’équipage supérieur au nombre requis : équipage refusé")
            return False

        else:
            print("Pas de navigateurs disponibles")
            return False


    # afficher caractéristiques
    def afficherCaracterisqueCatamaran_sportif(self):

        self.afficheCaracteristiquesCatamaran("Sportif")

        print("Foc :", self.foc)
        print("Dérives pivotantes :", self.derivesPivotantes)
        print("Grande voile :", self.grandeVoile)

        equipageOK = self.traiterEquipageCatamaran_sportif()

        if equipageOK:
            self.afficheCatamaranPret()



# ===============================
# Programme principal
# ===============================

def programmePrincipal():

    print("===== Flotte Catamarans =====")


    # flotte loisir
    cat1 = Catamaran_loisir("Catamaran Bleu","B",True,True)
    cat2 = Catamaran_loisir("Catamaran Océan","B",True,True)


    # flotte sportif
    cat3 = Catamaran_sportif("Catamaran Rouge","B",True,True,True)


    flotte = [cat1,cat2,cat3]


    for cat in flotte:

        print("\n")

        if isinstance(cat,Catamaran_loisir):

            cat.afficherCaracterisqueCatamaran_loisir()

        elif isinstance(cat,Catamaran_sportif):

            cat.afficherCaracterisqueCatamaran_sportif()

        else:

            print("Type de Catamaran inconnu")



programmePrincipal()