
# Initialiser le solde du compte
solde = 250000

# Message de bienvenue
print("=" * 40)
print("Bienvenue au DAB Python !")
print("=" * 40)

# Boucle principale du DAB
running = True
while running:
    # Afficher le menu
    print("\nVeuillez choisir une option :")
    print("1. Consulter le solde")
    print("2. Effectuer un dépôt")
    print("3. Effectuer un retrait")
    print("4. Quitter")
    
    # Obtenir le choix de l'utilisateur
    choice = input("\nEntrez votre choix (1-4) : ")
    
    # TODO: Gérer chaque option du menu
    # Utilisez if/elif/else pour vérifier le choix
    
    if choice == "1":
        # Consulter le solde
        # Afficher le solde actuel
        pass  # Remplacez ceci par votre code
        print(f"Votre solde est {solde}")
        
    elif choice == "2":
        # Dépôt
        # Demander le montant, l'ajouter au solde, afficher le nouveau solde
   
        depot = int(input("Effectuer le dépôt : "))
        solde = solde + depot
        print(f"Vous avez effectué un dépôt de {depot} FCFA")
        print(f"Nouveau solde : {solde} FCFA")
        

        
    elif choice == "3":
        # Retrait
        # Demander le montant
        # Vérifier si le solde est suffisant !
        # Si oui : soustraire et afficher le nouveau solde
        # Si non : afficher un message d'erreur
     
        retrait = int(input("Montant à retirer : "))

        if retrait > solde:
            print("Solde insuffisant")
        else:
            solde = solde - retrait
            print(f"Veuillez prendre votre argent : {retrait} FCFA")
            print(f"Nouveau solde : {solde} FCFA")

        
    elif choice == "4":
        # Quitter
        # Mettre running à False et afficher un message d'au revoir
        running = False
        print("Quitter")

        
    else:
        # Choix invalide
        print("Option invalide. Veuillez réessayer.")
    
    # TODO: Si l'utilisateur ne quitte pas, demander s'il veut continuer
    # S'il dit non, mettre running à False et dire au revoir
    # Demander si l'utilisateur veut continuer
    reponse = input("Voulez-vous continuer ? (oui/non) : ")

    if reponse.lower() == "non":
        running = False
        print("Au revoir et merci !")
    else:
        print("Retour au menu...")