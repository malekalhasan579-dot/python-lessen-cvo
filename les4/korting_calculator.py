# geintegreerd_menu.py – gemaakt door [Malek]
while True:
    print("\n" + "="*45)
    print(" HOOFDMENU ERPM-SYSTEEM PRIMABOUW3 ")
    print("=" * 45)
    print("1) BTW-Calculator(Les3)")
    print("2) Kortingscqlculator(Les4)")
    print("3) Werf-& Stellingveiligheid(Les4)")
    print("4) Applicatie afsluiten")
    print("=" * 45)
    keuze = input("Maak uw keuze (1-4): ")
    if keuze == "1":
        print("\n--- [OPSTARTEN BTW-CALCULATOR] ---")
    elif keuze == "2":
        print("\n--- [OPSTARTEN KORTINGSCALCULATOR] ---")
    elif keuze == "3":
        print("\n--- [OPSTARTEN WERF-VEILIGHEID] ---")
    elif keuze == "4":
        print("\nBedankt voor het gebruiken van het PrimaBouw systeem. Tot ziens!")
        
    else:
        print("❌ Ongeldige keuze! Voer een cijfer van 1 tot en met 4 in.")