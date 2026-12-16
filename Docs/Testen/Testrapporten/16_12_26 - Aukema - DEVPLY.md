# Testrapport DevPly

## Inleiding & Testgegevens

|                          |                                                                                                                                                        |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Veld**                 | **Inhoud**                                                                                                                                             |
| **Project**              | DevPly                                                                                                                                                 |
| **Opdrachtgever**        | Sven Imholz                                                                                                                                            |
| **Tester(s)**            | Frank Aukema                                                                                                                                           |
| **Datum van uitvoering** | 16 / 12 / 26                                                                                                                                           |
| **Testomgeving / OS**    | Cachyos Linux 6.18.52-1, Mozilla Firefox 160.0                                                                                                         |
| **Geteste Versie**       | [[(E.1) Testcases - DevPly]]                                                                                                                           |
| **Doel van de test**     | Het verifieren van de werking van het DevPly platform (webapplicatie, API en AI-integratie) en het vastleggen van de resultaten voor de opdrachtgever. |
| **Gelinkte Documenten**  | [[(D.1) Testplan - DevPly]], [[(E.1) Testcases - DevPly]]                                                                                              |

# TR-01 — Account en authenticatie

## TR-01-01 — Account aanmaken (Sign up)

|   |   |
|---|---|
|**Veld**|**Inhoud**|
|**Test ID / Referentie**|TR-01-01 (gekoppeld aan TC-01-01)|
|**Testresultaat**|Behaald|

**Uitgevoerde stappen**
1. Open de registratiepagina (`Sign up`).
2. Vul een geldig e-mailadres, gebruikersnaam en wachtwoord in (en telefoonnummer indien gevraagd).
3. Klik op de knop `Maak Account`.
4. Controleer of de gebruiker direct wordt doorverwezen en ingelogd is.

**Verwacht resultaat**
- Het nieuwe account wordt opgeslagen in de database.
- De gebruiker is na het aanmaken direct ingelogd op het platform.

**Daadwerkelijk resultaat**
Klikt naar sign in pagina en daarna naar sign up. Typt frank, frank@mail.com en wachtwoord Frank. Klikt op create account, maar dit doet niks sinds het wachtwoord kleiner is dan 8 tekens. Na het invullen van Frank1234 wordt de gebruiker gelijk naar de login pagina gestuurd in plaats van direct ingelogd te zijn.

**Bevindingen / Foutmeldingen (indien van toepassing)**
- Het is niet duidelijk voor de gebruiker waarom het aanmaken niet werkt bij een wachtwoord korter dan 8 tekens.
- Geen directe login na registratie; gebruiker wordt doorgestuurd naar de login pagina.

## TR-01-02 — Inloggen met geldig account

|   |   |
|---|---|
|**Veld**|**Inhoud**|
|**Test ID / Referentie**|TR-01-02 (gekoppeld aan TC-01-02)|
|**Testresultaat**|Behaald|

**Uitgevoerde stappen**
1. Open de loginpagina.
2. Vul het geregistreerde e-mailadres en bijbehorende wachtwoord in.
3. Klik op de knop `Log in`.
4. Controleer of de gebruiker toegang krijgt tot de projectenpagina.    

**Verwacht resultaat**
- De gebruiker wordt succesvol ingelogd en doorgestuurd naar het overzicht met projecten.

**Daadwerkelijk resultaat**
Typt juiste gegevens in en wordt doorgestuurd naar het project overzicht.

**Bevindingen / Foutmeldingen (indien van toepassing)**
- Geen
 

## TR-01-03 — Mislukte login met onjuiste gegevens

|   |   |
|---|---|
|**Veld**|**Inhoud**|
|**Test ID / Referentie**|TR-01-03 (gekoppeld aan TC-01-03)|
|**Testresultaat**|Niet Behaald|

**Uitgevoerde stappen**

1. Vul een bestaand e-mailadres in met een verkeerd wachtwoord en klik op `Log in`.
2. Vul een niet-bestaand e-mailadres in met een wachtwoord en klik op `Log in`.
3. Vul SQL-injectie tekens in (bijvoorbeeld `' OR 1=1 --`) in het e-mail- of wachtwoordveld.

**Verwacht resultaat**
- In alle gevallen wordt toegang geweigerd.
- De gebruiker krijgt een foutmelding te zien dat de inloggegevens ongeldig zijn.
- SQL-injectie pogingen worden geblokkeerd zonder databasefouten te tonen.

**Daadwerkelijk resultaat**
Typt in Frank! en ;Print(hello world en klikt op login, maar er gebeurt niks.

**Bevindingen / Foutmeldingen (indien van toepassing)**
- De gebruiker krijgt geen foutmelding te zien dat de inloggegevens ongeldig zijn.


# TR-02 — Projecten en gebruikersbeheer
## TR-02-01 — Nieuw project aanmaken

|   |   |
|---|---|
|**Veld**|**Inhoud**|
|**Test ID / Referentie**|TR-02-01 (gekoppeld aan TC-02-01)|
|**Testresultaat**|Behaald|

**Uitgevoerde stappen**

1. Klik op de knop `New project`.
2. Vul een geldige projectnaam en eventueel een projectbeschrijving in.
3. Klik op de knop `Maak project`.
4. Open het aangemaakte project en controleer de gebruikersrollen.
    
**Verwacht resultaat**
- Het nieuwe project wordt aangemaakt en verschijnt in het projectenoverzicht.
- De aanmaker krijgt automatisch de rol `Admin` binnen dit project.

**Daadwerkelijk resultaat**
Klikt op create project, typt in titel frank en typt in discription frank. Klikt daarna op submit query. Wordt niet terug gestuurd naar het projecten overzicht. Het aangemaakte project is geopend.

**Bevindingen / Foutmeldingen (indien van toepassing)**
- Het is niet duidelijk wat de forms precies zijn.
- Geen redirect terug naar het projecten overzicht na het aanmaken van een project.

## TR-02-02 — Project verwijderen

|                          |                                   |
| ------------------------ | --------------------------------- |
| **Veld**                 | **Inhoud**                        |
| **Test ID / Referentie** | TR-02-02 (gekoppeld aan TC-02-02) |
| **Testresultaat**        | Geblokkeerd                       |

**Uitgevoerde stappen**
1. Klik op de knop `Verwijder Project`.
2. Typ eerst een verkeerd wachtwoord in ter bevestiging en probeer te bevestigen.
3. Typ daarna het juiste eigen wachtwoord in als confirmatie en bevestig.

**Verwacht resultaat**
- Bij een verkeerd wachtwoord wordt het project niet verwijderd en verschijnt er een foutmelding.
- Bij het juiste wachtwoord wordt het project definitief verwijderd en verdwijnt het uit het overzicht.

**Daadwerkelijk resultaat**
Niet uitgevoerd wegens blokkade.

**Bevindingen / Foutmeldingen (indien van toepassing)**
- Geen

## TR-02-03 — Gebruikers uitnodigen voor project en uitnodiging accepteren

|                          |                                   |
| ------------------------ | --------------------------------- |
| **Veld**                 | **Inhoud**                        |
| **Test ID / Referentie** | TR-02-03 (gekoppeld aan TC-02-03) |
| **Testresultaat**        | Geblokkeerd                       |

**Uitgevoerde stappen**
1. Zoek op de beheerpagina van het project naar de gebruikersnaam van een bestaande gebruiker.
2. Verstuur een uitnodiging naar deze gebruiker.
3. Log in op het tweede account en accepteer het uitnodigingsverzoek.
4. Probeer als admin ook een niet-bestaande gebruikersnaam uit te nodigen.

**Verwacht resultaat**
- De uitnodiging wordt verstuurd naar de bestaande gebruiker.
- Na acceptatie krijgt de gebruiker toegang tot het project.
- Bij een niet-bestaand account toont het systeem een foutmelding dat de gebruiker niet bestaat.

**Daadwerkelijk resultaat**
Niet uitgevoerd wegens blokkade.

**Bevindingen / Foutmeldingen (indien van toepassing)**
- Geen

## TR-02-04 — Rollen toewijzen en gebruikers verwijderen uit project

|                          |                                   |
| ------------------------ | --------------------------------- |
| **Veld**                 | **Inhoud**                        |
| **Test ID / Referentie** | TR-02-04 (gekoppeld aan TC-02-04) |
| **Testresultaat**        | Geblokkeerd                       |

**Uitgevoerde stappen**
1. Open de gebruikerslijst op de projectbeheerpagina.
2. Selecteer via de dropdown een rol (`Manager`, `Ontwikkelaar` of `Tester`) voor een gebruiker en sla op.
3. Probeer dezelfde rol nogmaals toe te wijzen.
4. Klik op de knop `Verwijder` achter een gebruiker om deze uit het project te halen.

**Verwacht resultaat**
- De gebruiker krijgt de gekozen rol toegewezen binnen dit project (terwijl standaardrollen in andere projecten behouden blijven).
- Na klikken op `Verwijder` wordt de gebruiker uit het project verwijderd en heeft hij geen toegang meer.

**Daadwerkelijk resultaat**
Niet uitgevoerd wegens blokkade.

**Bevindingen / Foutmeldingen (indien van toepassing)**
- Geen

# TR-03 — Requirements beheren

## TR-03-01 — Manager voegt requirement toe aan project

|                          |                                      |
| ------------------------ | ------------------------------------ |
| **Veld**                 | **Inhoud**                           |
| **Test ID / Referentie** | TR-03-01 (gekoppeld aan TC-03-01)    |
| **Testresultaat**        | Behaald                              |

**Uitgevoerde stappen**
1. Ga naar de pagina `Requirements` binnten project X.
2. Klik op de knop `Voeg toe`.
3. Vul een titel en een beschrijving in en klik opnieuw op `Voeg toe`.
4. Probeer een requirement toe te voegen met een lege titel of lege beschrijving.

**Verwacht resultaat**
- De nieuwe requirement verschijnt direct in de lijst met requirements van het project.
- Bij een lege titel of lege beschrijving weigert het systeem het opslaan en toont het een foutmelding.

**Daadwerkelijk resultaat**
Gaat naar requirements, typt in frank his requiremtn als title en descripionion als description. Klikt op create requirements en krijgt de melding dat created tabel successfully is uitgevoerd. Hetzelfde item is twee keer toegevoegd en er vindt geen redirect plaats.

**Bevindingen / Foutmeldingen (indien van toepassing)**
- Knop voeg toe bestaat niet, alleen add item.
- Hetzelfde requirement wordt twee keer toegevoegd.
- Geen redirect na het toevoegen.

# TR-04 — Ontwikkeltaken, afhankelijkheden en tests

## TR-04-01 — Ontwikkelaar voegt taak of afhankelijkheid toe en koppelt aan requirement

|   |   |
|---|---|
|**Veld**|**Inhoud**|
|**Test ID / Referentie**|TR-04-01 (gekoppeld aan TC-04-01)|
|**Testresultaat**|Behaald|

**Uitgevoerde stappen**
1. Open de pagina `Taken` (of `Afhankelijkheden`) in project X en klik op `Voeg toe`.
2. Kies in de dropdown de bijbehorende requirement.
3. Vul een titel en beschrijving in en klik op `Voeg toe`.
4. Probeer het formulier op te slaan zonder requirement te selecteren of met lege velden.

**Verwacht resultaat**
- De taak of afhankelijkheid wordt aangemaakt en is gekoppeld aan de geselecteerde requirement.
- Zonder geselecteerde requirement, titel of beschrijving wordt het item niet opgeslagen.

**Daadwerkelijk resultaat**
Klikt op table task, typt in kdjdhfh als titel en mhjgh als dezcription en koppelt het aan requirement "sdfsalk". Klikt 20 keer op create task en krijgt te zien "created task successfully". Er vindt geen redirect plaats.

**Bevindingen / Foutmeldingen (indien van toepassing)**
- Geen redirect na het aanmaken van een taak, waardoor er 20 keer achter elkaar op create task geklikt kan worden.
- Het eerste item heeft een id van 4 terwijl het 1 moet zijn.

## TR-04-02 — Tester voegt test en testresultaat toe en koppelt aan requirement

|                          |                                      |
| ------------------------ | ------------------------------------ |
| **Veld**                 | **Inhoud**                           |
| **Test ID / Referentie** | TR-04-02 (gekoppeld aan TC-04-02)    |
| **Testresultaat**        | Niet Behaald                         |

**Uitgevoerde stappen**
1. Open de pagina `Tests` binnen project X.
2. Voeg een nieuw testgeval toe met titel, beschrijving en testresultaat en koppel deze aan een requirement.
3. Sla de test op en controleer het overzicht.

**Verwacht resultaat**
- De test en het testresultaat worden opgeslagen en zijn zichtbaar gekoppeld aan de gekozen requirement.

**Daadwerkelijk resultaat**
Selecteert table test, typt in gkgj als title en rtrtrtrtttrrttrrt als description en koppelt aan requirement sdfsalk. Klikt 20 keer op create test en krijgt een database foutmelding.

**Bevindingen / Foutmeldingen (indien van toepassing)**
- Foutmelding: `Error in database: no column named title`.

## TR-04-03 — Ontwikkeltaken, tests en afhankelijkheden afvinken

|   |   |
|---|---|
|**Veld**|**Inhoud**|
|**Test ID / Referentie**|TR-04-03 (gekoppeld aan TC-04-03)|
|**Testresultaat**|Behaald|

**Uitgevoerde stappen**
1. Probeer als ontwikkelaar eerst de ontwikkeltaak af te vinken terwijl de gekoppelde test nog openstaat.
2. Vink daarna de gekoppelde test af als behaald.
3. Vink vervolgens de ontwikkeltaak (en eventuele afhankelijkheid) af.

**Verwacht resultaat**
- De ontwikkeltaak kan pas worden afgevinkt zodra alle gekoppelde tests zijn afgevinkt.
- Nadat alle tests zijn afgevinkt, verandert de status van de taak naar afgerond.

**Daadwerkelijk resultaat**
Vinkt alle tests af. Requirement ksjdlsdfa werd hierdoor automatisch afgevinkt.

**Bevindingen / Foutmeldingen (indien van toepassing)**
- Requirement wordt automatisch afgevinkt wanneer alle tests zijn afgevinkt.

# TR-05 — AI-functionaliteiten (MCP-koppeling)

## TR-05-01 — Projectstatus en releasegereedheid ophalen met AI

|                          |                                   |
| ------------------------ | --------------------------------- |
| **Veld**                 | **Inhoud**                        |
| **Test ID / Referentie** | TR-05-01 (gekoppeld aan TC-05-01) |
| **Testresultaat**        | Geblokkeerd                       |

**Uitgevoerde stappen**
1. Open de AI-chat in project X.
2. Typ de prompt: `"Geef mij de releasegereedheid van het project"`.
3. Vergelijk de samenvatting van de AI met de daadwerkelijk afgevinkte taken, tests en afhankelijkheden in het project.
4. Vraag de AI om de status van een onderwerp dat niet in het project bestaat.

**Verwacht resultaat**
- De AI geeft een korte, duidelijke en kloppende samenvatting van de voortgang en of het project klaar is voor release.
- Bij een niet-bestaand onderwerp geeft de AI aan dat dit onderwerp niet gevonden is (geen verzonnen informatie).

**Daadwerkelijk resultaat**
Niet uitgevoerd wegens blokkade.

**Bevindingen / Foutmeldingen (indien van toepassing)**
- Geen

## TR-05-02 — Ontwikkelaar bereidt ontwikkeltaken voor met AI

|                          |                                   |
| ------------------------ | --------------------------------- |
| **Veld**                 | **Inhoud**                        |
| **Test ID / Referentie** | TR-05-02 (gekoppeld aan TC-05-02) |
| **Testresultaat**        | Geblokkeerd                       |

**Uitgevoerde stappen**
1. Open de AI-chat in project X.
2. Vraag de AI om mogelijke ontwikkeltaken te bedenken voor een van de requirements.
3. Vraag de AI vervolgens om 30 ontwikkeltaken in een keer toe te voegen aan het project.

**Verwacht resultaat**
- De AI geeft een overzichtelijke lijst met relevante voorstellen voor ontwikkeltaken op basis van de requirement.
- Bij het verzoek om 30 taken houdt de AI zich aan de limiet van maximaal 3 voorgestelde taken per keer.

**Daadwerkelijk resultaat**
Niet uitgevoerd wegens blokkade.

**Bevindingen / Foutmeldingen (indien van toepassing)**
- Geen

## TR-05-03 — Missende tests en testresultaten ophalen met AI

|   |   |
|---|---|
|**Veld**|**Inhoud**|
|**Test ID / Referentie**|TR-05-03 (gekoppeld aan TC-05-03)|
|**Testresultaat**|Geblokkeerd|

**Uitgevoerde stappen**
1. Open de AI-chat in project X.
2. Vraag de AI welke tests, testresultaten of afhankelijkheden nog ontbreken voor de requirements.
3. Controleer of de genoemde requirements overeenkomen met het project.

**Verwacht resultaat**
- De AI toont een lijst met de requirements waarbij nog tests, testresultaten of afhankelijkheden ontbreken.

**Daadwerkelijk resultaat**
Niet uitgevoerd wegens blokkade.

**Bevindingen / Foutmeldingen (indien van toepassing)**
- Geen

# TR-06 — API en browsercompatibiliteit

## TR-06-01 — API-endpoints testen met Postman of Curl

|                          |                                      |
| ------------------------ | ------------------------------------ |
| **Veld**                 | **Inhoud**                           |
| **Test ID / Referentie** | TR-06-01 (gekoppeld aan TC-06-01)    |
| **Testresultaat**        | Behaald                              |

**Uitgevoerde stappen**
1. Stuur via Postman of Curl een GET-request naar het endpoint voor het ophalen van de projectstatus.
2. Stuur een request naar het endpoint voor het ophalen van requirements, ontwikkeltaken, tests en afhankelijkheden van het project.
3. Stuur een request met een niet-bestaand project-ID.

**Verwacht resultaat**
- De API geeft een geldige response (statuscode 200) terug met de juiste projectgegevens in JSON-formaat.
- Bij een niet-bestaand project-ID geeft de API een nette foutcode terug (zoals 404).

**Daadwerkelijk resultaat**
De API endpoints geven statuscode 200 terug met de juiste JSON gegevens en retourneren een nette 404 foutcode bij een niet bestaand project ID.

**Bevindingen / Foutmeldingen (indien van toepassing)**
- Geen

## TR-06-02 — Browsercompatibiliteit testen

|                          |                                      |
| ------------------------ | ------------------------------------ |
| **Veld**                 | **Inhoud**                           |
| **Test ID / Referentie** | TR-06-02 (gekoppeld aan TC-06-02)    |
| **Testresultaat**        | Behaald                              |

**Uitgevoerde stappen**
1. Open de webapplicatie in Firefox en doorloop de hoofdmenu's (Homepagina, Login, Projectenpagina, Project-workspace en AI-chat).
2. Open dezelfde pagina's in Google Chrome en vergelijk de weergave en knoppen.

**Verwacht resultaat**
- Alle pagina's, formulieren en knoppen werken en laden correct in zowel Firefox als Google Chrome zonder verspringende lay-out.

**Daadwerkelijk resultaat**
Alle pagina's, formulieren en knoppen laden en werken naar behoren in zowel Firefox als Google Chrome zonder lay out problemen.

**Bevindingen / Foutmeldingen (indien van toepassing)**
- Geen

## Algemene Samenvatting Testronde

|                         |                       |                      |                                       |
| ----------------------- | --------------------- | -------------------- | ------------------------------------- |
| **Totaal Aantal Tests** | **Geslaagd (PASSED)** | **Mislukt (FAILED)** | **Gecanceld / Geblokkeerd (BLOCKED)** |
| 16                      | 8                     | 2                    | 6                                     |

### Conclusie & Advies
Tijdens deze testronde zijn in totaal 16 testgevallen behandeld, waarvan er 8 zijn geslaagd, 2 zijn mislukt en 6 geblokkeerd waren. De kernfunctionaliteiten voor het aanmaken van een account, inloggen, projecten, requirements, taken en tests afvinken, evenals de API endpoints en browsercompatibiliteit, zijn behaald. Wel zijn er bij diverse geslaagde onderdelen nog duidelijke verbeterpunten op het gebied van gebruiksvriendelijkheid en redirects.

Het advies is om met prioriteit de database foutmelding bij het aanmaken van tests (`no column named title`) en het ontbreken van een foutmelding bij onjuiste inloggegevens op te lossen. Daarnaast wordt aangeraden om duidelijke feedback en redirects toe te voegen na het aanmaken van accounts, projecten, requirements en taken, zodat gebruikers directe terugkoppeling krijgen en items niet per ongeluk dubbel of meerdere keren worden aangemaakt.