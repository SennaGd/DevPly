Gespreksverslag Imholz - DevPly

Datum: 09 / 12 / 2026  
Tijd: 13:20 -> 11:35  
Locatie: Firda Harste 4-6, Lokaal: C111  
Aanwezig: Sven Imholz ( Productowner )  
Auteur: Senna Draaijer


dit gesprek vond plaats om de voortgang vast te stellen voor het development- en releaseplatform project, hierbij wordt het project aan de productowner getoont waar we grondig over de gemaakte aanpassingen praten.

Tijdens het gesprek liet ik aan Imholz zien dat ik een ontwerp in het project heb geimplementeerd en dit aan hem zou laten zien. Als eerste liet ik de homepagina zien hierbij toonde ik de verschillende knoppen en functies. Hierna ging ik naar de "sign up" pagina waarbij ik liet zien dat gebruikers een account kunnen aanmaken, toen ik op de knop "sign up" klikte ging ik direct naar de login pagina. Hier vroeg ik aan Imholz of het juist was om de gebruiker naar de inlog pagina te sturen in plaats van direct al ingelogd. Hij reageerde hierop met dat het niet erg was om het zo te houden, hierbij gaf hij als voorbeeld dat gebruikers hun email moeten verifieeren om in te kunnen loggen. Alleen dan zonder email verificatie (Ik vroeg ook of er een email verificatie in moest, maar dat was niet nodig). Daarna ging ik verder en liet hem zien dat een nieuwe gebruiker geen projecten heeft aangezien het een "nieuw" account is. Ook liet ik zien dat als een gebruiker ingelogd was zal de applicatie ook aanpassen, hierbij was op de homepagina de knop van "sign up" naar "projects" gewijzigd. Daarbij wordt ook de header gewijzigd met een "projects" knop en account informatie. Een probleem met het inloggen was dat de header niet automatisch zich aanpast wanneer de gebruiker is ingelogd hiervoor moest je ook nog de pagina herladen. Ik stelde hier ook voor dat ik dit zou oplossen aangezien het niet hoort dat je naar de inlog/registratie pagina kan gaan wanneer je al ingelogd bent. Op de "sign up pagina" en de "homepagina" waren er knoppen die mee bewegen met de cursor. Ik vertelde aan Imholz dat ik het eruit zal halen aangezien het niet heel gebruikersvriendelijk is, Imholz vertelde aan mij dat ze wel mee mogen bewegen alleen een stuk minder dan dat ze nu doen.

Na het laten zien van de registratie ging ik uitloggen uit het net aangemaakte account, hierbij moest ik helemaal in de inspect element om mijn login token te verwijderen. Ik vertelde aan Imholz dat ik hier een uitlog knop in zou bouwen sinds het heel onhandig is om het steeds zo handmatig te doen. 

Hierna logde ik in op een account dat wel projecten heeft, aangezien de knop om een project aan te maken nog niet werkte ook vertelde ik aan Imholz dat ik hier aan zou werken. Op de dashboard van de gebruiker was een project te zien die ik ook bezocht. Op de project pagina was een overzicht te zien van het project, met alle requirements, taken en tests. Hierbij liet ik ook zien dat je kan scrollen op de panelen die dit bevatten. Hierbij kan je alle requirements, taken en tests zien zonder een onoverzichtelijk beeld te geven. Ik vertelde ook aan Imholz dat de navigatie van de items (requirements, etc.) er ook was alleen dat de knop met "W" nog een work in progress is, ik vertelde dat deze knoppen net als de header mee gaan op basis de pagina waar de gebruiker op zit. Ook liet ik zien dat de requirements pas compleet zullen zijn wanneer alle taken voltooid waren. Alleen hierbij vertelde Imholz mij dat de tests geslaagd moeten zijn voordat de requirement af is, zonder test kan je je requirement ook nooit halen. 


**Verbetervoorstellen**
1. Header word niet automatisch geupdate waarop ik tegen sven zei: dit hoort niet zo en zal ik oplossen aangezien het onoverzichtelijk is voor de gebruiker.
2. Uitlog knop in te bouwen sinds het uitloggen heel onpraktisch gedaan werd. 
3. De test moet geslaagd zijn en dan is je requirement af
zonder test kan je je requirement nooit halen
4. knoppen die de cursor volgen afleidend waren van de gebruiker waarop Imholz mij vertelde dat de knoppen mogen de cursor volgen maar niet heel veel


**Aanpassingen documentatie**
- (C.1) "Use-Cases": Ontwikkelaars kunnen taken of afhankelijkheden afvinken
	Verwijderd: De taak kan pas afgevinkt worden zodra alle tests ook zijn afgevinkt verwijderd.
- (D.1) TC-04-03 
	Verwijderd: Controleert of een taak pas afgevinkt kan worden wanneer de gekoppelde tests zijn afgerond.

