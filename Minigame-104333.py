#MMORPG

reponse = input("Voulez-vous commencer une aventure (oui/non) ? ")

if reponse.lower() == "oui":
    print("Bienvenue joueur")
elif reponse.lower() == "non":
    exit()
else:
    print("Je ne comprends pas votre message")
    
    
import random

# Définition du héros
heros = {
    "nom": "Arkon",
    "vie": 100,
    "force": 20,
    "defense": 10,
    "attaques": {
        "coup d'épée": 25,
        "boule de feu": 35
    },
    "esquive_chance": 0.2,
    "riposte_chance": 0.25,
    "riposte_dégâts": 15  # dégâts fixes pour riposte
}

# Ennemis
ennemis = [
    {"nom": "Garde Gobelin 1", "vie": 40, "attaque": 10},
    {"nom": "Garde Gobelin 2", "vie": 40, "attaque": 10},
    {"nom": "Boss Gobelin", "vie": 80, "attaque": 20}
]

def afficher_etat():
    print(f"\n💪 {heros['nom']} - Vie : {heros['vie']}")
    for ennemi in ennemis:
        if ennemi["vie"] > 0:
            print(f"👹 {ennemi['nom']} - Vie : {ennemi['vie']}")

# Combat
while heros["vie"] > 0 and any(e["vie"] > 0 for e in ennemis):
    afficher_etat()

    # --- Tour du joueur ---
    print("\nChoisis ton attaque :")
    for nom in heros["attaques"]:
        print(f"- {nom}")
    choix_attaque = input(">> ").lower()

    if choix_attaque not in heros["attaques"]:
        print("❌ Attaque invalide ! Tour perdu.")
    else:
        # Cibles disponibles
        cibles = [e for e in ennemis if e["vie"] > 0]
        print("\nChoisis une cible :")
        for i, cible in enumerate(cibles):
            print(f"{i + 1}. {cible['nom']} ({cible['vie']} PV)")

        try:
            choix = int(input(">> ")) - 1
            cible = cibles[choix]
            degats = heros["attaques"][choix_attaque]
            cible["vie"] -= degats
            print(f"\n🔥 Tu attaques {cible['nom']} avec {choix_attaque} ! ({degats} dégâts)")
            if cible["vie"] <= 0:
                print(f"☠️ {cible['nom']} est vaincu !")
        except:
            print("❌ Choix invalide. Tour perdu.")

    # --- Tour des ennemis ---
    for ennemi in ennemis:
        if ennemi["vie"] > 0:
            print(f"\n👹 {ennemi['nom']} attaque...")

            # Esquive ?
            if random.random() < heros["esquive_chance"]:
                print("🌀 Tu esquives l'attaque !")
                continue

            # Attaque subie
            degats = max(0, ennemi["attaque"] - heros["defense"] // 2)
            heros["vie"] -= degats
            print(f"💢 Tu subis {degats} dégâts.")

            # Riposte ?
            if random.random() < heros["riposte_chance"]:
                rip_dégâts = heros["riposte_dégâts"]
                ennemi["vie"] -= rip_dégâts
                print(f"⚔️ Tu ripostes contre {ennemi['nom']} ! (-{rip_dégâts} PV)")
                if ennemi["vie"] <= 0:
                    print(f"☠️ {ennemi['nom']} est vaincu par ta riposte !")

# Fin du combat
if heros["vie"] <= 0:
    print("\n💀 Tu es tombé au combat... GAME OVER.")
else:
    print("\n🏆 Tous les gobelins sont vaincus ! VICTOIRE !")