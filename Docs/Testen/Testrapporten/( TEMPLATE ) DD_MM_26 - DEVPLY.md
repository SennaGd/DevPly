# Testrapport DevPly

## Inleiding & Testgegevens

|                          |                                                                                                                                                        |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Veld**                 | **Inhoud**                                                                                                                                             |
| **Project**              | DevPly                                                                                                                                                 |
| **Opdrachtgever**        | Sven Imholz                                                                                                                                            |
| **Tester(s)**            | [TESTER]                                                                                                                                               |
| **Datum van uitvoering** | DD / MM / 26                                                                                                                                           |
| **Testomgeving / OS**    | [OS / Browser: Google Chrome / Firefox, Postman / Curl]                                                                                                |
| **Geteste Versie**       | [[(E.1) Testcases - DevPly]]                                                                                                                           |
| **Doel van de test**     | Het verifieren van de werking van het DevPly platform (webapplicatie, API en AI-integratie) en het vastleggen van de resultaten voor de opdrachtgever. |
| **Gelinkte Documenten**  | [[(D.1) Testplan - DevPly]], [[(E.1) Testcases - DevPly]]                                                                                              |

# TR-01 — Account en authenticatie

## TR-01-01 — Account aanmaken (Sign up)

|   |   |
|---|---|
|**Veld**|**Inhoud**|
|**Test ID / Referentie**|TR-01-01 (gekoppeld aan TC-01-01)|
|**Testresultaat**|Behaald / Niet Behaald / Geblokkeerd|

**Uitgevoerde stappen**
1. Open de registratiepagina (`Sign up`).
2. Vul een geldig e-mailadres, gebruikersnaam en wachtwoord in (en telefoonnummer indien gevraagd).
3. Klik op de knop `Maak Account`.
4. Controleer of de gebruiker direct wordt doorverwezen en ingelogd is.

**Verwacht resultaat**
- Het nieuwe account wordt opgeslagen in de database.
- De gebruiker is na het aanmaken direct ingelogd op het platform.

**Daadwerkelijk resultaat**

**Bevindingen / Foutmeldingen (indien van toepassing)**
- Geen

## TR-01-02 — Inloggen met geldig account

|   |   |
|---|---|
|**Veld**|**Inhoud**|
|**Test ID / Referentie**|TR-01-02 (gekoppeld aan TC-01-02)|
|**Testresultaat**|Behaald / Niet Behaald / Geblokkeerd|

**Uitgevoerde stappen**
1. Open de loginpagina.
2. Vul het geregistreerde e-mailadres en bijbehorende wachtwoord in.
3. Klik op de knop `Log in`.
4. Controleer of de gebruiker toegang krijgt tot de projectenpagina.    

**Verwacht resultaat**
- De gebruiker wordt succesvol ingelogd en doorgestuurd naar het overzicht met projecten.

**Daadwerkelijk resultaat**

**Bevindingen / Foutmeldingen (indien van toepassing)**
- Geen
 

## TR-01-03 — Mislukte login met onjuiste gegevens

|   |   |
|---|---|
|**Veld**|**Inhoud**|
|**Test ID / Referentie**|TR-01-03 (gekoppeld aan TC-01-03)|
|**Testresultaat**|Behaald / Niet Behaald / Geblokkeerd|

**Uitgevoerde stappen**

1. Vul een bestaand e-mailadres in met een verkeerd wachtwoord en klik op `Log in`.
2. Vul een niet-bestaand e-mailadres in met een wachtwoord en klik op `Log in`.
3. Vul SQL-injectie tekens in (bijvoorbeeld `' OR 1=1 --`) in het e-mail- of wachtwoordveld.

**Verwacht resultaat**
- In alle gevallen wordt toegang geweigerd.
- De gebruiker krijgt een foutmelding te zien dat de inloggegevens ongeldig zijn.
- SQL-injectie pogingen worden geblokkeerd zonder databasefouten te tonen.

**Daadwerkelijk resultbbaat**

**Bevindingen / Foutmeldingen (indien van toepassing)**
- Geen


# TR-02 — Projecten en gebruikersbeheer
## TR-02-01 — Nieuw project aanmaken

|   |   |
|---|---|
|**Veld**|**Inhoud**|
|**Test ID / Referentie**|TR-02-01 (gekoppeld aan TC-02-01)|
|**Testresultaat**|Behaald / Niet Behaald / Geblokkeerd|

**Uitgevoerde stappen**

1. Klik op de knop `New project`.
2. Vul een geldige projectnaam en eventueel een projectbeschrijving in.
3. Klik op de knop `Maak project`.
4. Open het aangemaakte project en controleer de gebruikersrollen.
    
**Verwacht resultaat**
- Het nieuwe project wordt aangemaakt en verschijnt in het projectenoverzicht.
- De aanmaker krijgt automatisch de rol `Admin` binnen dit project.

**Daadwerkelijk resultaat**

**Bevindingen / Foutmeldingen (indien van toepassing)**
- Geen

## TR-02-02 — Project verwijderen

|   |   |
|---|---|
|**Veld**|**Inhoud**|
|**Test ID / Referentie**|TR-02-02 (gekoppeld aan TC-02-02)|
|**Testresultaat**|Behaald / Niet Behaald / Geblokkeerd|

**Uitgevoerde stappen**
1. Klik op de knop `Verwijder Project`.
2. Typ eerst een verkeerd wachtwoord in ter bevestiging en probeer te bevestigen.
3. Typ daarna het juiste eigen wachtwoord in als confirmatie en bevestig.

**Verwacht resultaat**
- Bij een verkeerd wachtwoord wordt het project niet verwijderd en verschijnt er een foutmelding.
- Bij het juiste wachtwoord wordt het project definitief verwijderd en verdwijnt het uit het overzicht.

**Daadwerkelijk resultaat**

**Bevindingen / Foutmeldingen (indien van toepassing)**
- Geen

## TR-02-03 — Gebruikers uitnodigen voor project en uitnodiging accepteren

|                          |                                      |
| ------------------------ | ------------------------------------ |
| **Veld**                 | **Inhoud**                           |
| **Test ID / Referentie** | TR-02-03 (gekoppeld aan TC-02-03)    |
| **Testresultaat**        | Behaald / Niet Behaald / Geblokkeerd |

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

**Bevindingen / Foutmeldingen (indien van toepassing)**
- Geen

## TR-02-04 — Rollen toewijzen en gebruikers verwijderen uit project

|   |   |
|---|---|
|**Veld**|**Inhoud**|
|**Test ID / Referentie**|TR-02-04 (gekoppeld aan TC-02-04)|
|**Testresultaat**|Behaald / Niet Behaald / Geblokkeerd|

**Uitgevoerde stappen**
1. Open de gebruikerslijst op de projectbeheerpagina.
2. Selecteer via de dropdown een rol (`Manager`, `Ontwikkelaar` of `Tester`) voor een gebruiker en sla op.
3. Probeer dezelfde rol nogmaals toe te wijzen.
4. Klik op de knop `Verwijder` achter een gebruiker om deze uit het project te halen.

**Verwacht resultaat**
- De gebruiker krijgt de gekozen rol toegewezen binnen dit project (terwijl standaardrollen in andere projecten behouden blijven).
- Na klikken op `Verwijder` wordt de gebruiker uit het project verwijderd en heeft hij geen toegang meer.

**Daadwerkelijk resultaat**

**Bevindingen / Foutmeldingen (indien van toepassing)**
- Geen

# TR-03 — Requirements beheren

## TR-03-01 — Manager voegt requirement toe aan project

|                          |                                      |
| ------------------------ | ------------------------------------ |
| **Veld**                 | **Inhoud**                           |
| **Test ID / Referentie** | TR-03-01 (gekoppeld aan TC-03-01)    |
| **Testresultaat**        | Behaald / Niet Behaald / Geblokkeerd |

**Uitgevoerde stappen**
1. Ga naar de pagina `Requirements` binnen project X.
2. Klik op de knop `Voeg toe`.
3. Vul een titel en een beschrijving in en klik opnieuw op `Voeg toe`.
4. Probeer een requirement toe te voegen met een lege titel of lege beschrijving.

**Verwacht resultaat**
- De nieuwe requirement verschijnt direct in de lijst met requirements van het project.
- Bij een lege titel of lege beschrijving weigert het systeem het opslaan en toont het een foutmelding.

**Daadwerkelijk resultaat**

**Bevindingen / Foutmeldingen (indien van toepassing)**
- Geen

# TR-04 — Ontwikkeltaken, afhankelijkheden en tests

## TR-04-01 — Ontwikkelaar voegt taak of afhankelijkheid toe en koppelt aan requirement

|   |   |
|---|---|
|**Veld**|**Inhoud**|
|**Test ID / Referentie**|TR-04-01 (gekoppeld aan TC-04-01)|
|**Testresultaat**|Behaald / Niet Behaald / Geblokkeerd|

**Uitgevoerde stappen**
1. Open de pagina `Taken` (of `Afhankelijkheden`) in project X en klik op `Voeg toe`.
2. Kies in de dropdown de bijbehorende requirement.
3. Vul een titel en beschrijving in en klik op `Voeg toe`.
4. Probeer het formulier op te slaan zonder requirement te selecteren of met lege velden.

**Verwacht resultaat**
- De taak of afhankelijkheid wordt aangemaakt en is gekoppeld aan de geselecteerde requirement.
- Zonder geselecteerde requirement, titel of beschrijving wordt het item niet opgeslagen.

**Daadwerkelijk resultaat**

**Bevindingen / Foutmeldingen (indien van toepassing)**
- Geen

## TR-04-02 — Tester voegt test en testresultaat toe en koppelt aan requirement

|                          |                                      |
| ------------------------ | ------------------------------------ |
| **Veld**                 | **Inhoud**                           |
| **Test ID / Referentie** | TR-04-02 (gekoppeld aan TC-04-02)    |
| **Testresultaat**        | Behaald / Niet Behaald / Geblokkeerd |

**Uitgevoerde stappen**
1. Open de pagina `Tests` binnen project X.
2. Voeg een nieuw testgeval toe met titel, beschrijving en testresultaat en koppel deze aan een requirement.
3. Sla de test op en controleer het overzicht.

**Verwacht resultaat**
- De test en het testresultaat worden opgeslagen en zijn zichtbaar gekoppeld aan de gekozen requirement.

**Daadwerkelijk resultaat**

**Bevindingen / Foutmeldingen (indien van toepassing)**
- Geen

## TR-04-03 — Ontwikkeltaken, tests en afhankelijkheden afvinken

|   |   |
|---|---|
|**Veld**|**Inhoud**|
|**Test ID / Referentie**|TR-04-03 (gekoppeld aan TC-04-03)|
|**Testresultaat**|Behaald / Niet Behaald / Geblokkeerd|

**Uitgevoerde stappen**
1. Probeer als ontwikkelaar eerst de ontwikkeltaak af te vinken terwijl de gekoppelde test nog openstaat.
2. Vink daarna de gekoppelde test af als behaald.
3. Vink vervolgens de ontwikkeltaak (en eventuele afhankelijkheid) af.

**Verwacht resultaat**
- De ontwikkeltaak kan pas worden afgevinkt zodra alle gekoppelde tests zijn afgevinkt.
- Nadat alle tests zijn afgevinkt, verandert de status van de taak naar afgerond.

**Daadwerkelijk resultaat**

**Bevindingen / Foutmeldingen (indien van toepassing)**
- Geen

# TR-05 — AI-functionaliteiten (MCP-koppeling)

## TR-05-01 — Projectstatus en releasegereedheid ophalen met AI

|                          |                                      |
| ------------------------ | ------------------------------------ |
| **Veld**                 | **Inhoud**                           |
| **Test ID / Referentie** | TR-05-01 (gekoppeld aan TC-05-01)    |
| **Testresultaat**        | Behaald / Niet Behaald / Geblokkeerd |

**Uitgevoerde stappen**
1. Open de AI-chat in project X.
2. Typ de prompt: `"Geef mij de releasegereedheid van het project"`.
3. Vergelijk de samenvatting van de AI met de daadwerkelijk afgevinkte taken, tests en afhankelijkheden in het project.
4. Vraag de AI om de status van een onderwerp dat niet in het project bestaat.

**Verwacht resultaat**
- De AI geeft een korte, duidelijke en kloppende samenvatting van de voortgang en of het project klaar is voor release.
- Bij een niet-bestaand onderwerp geeft de AI aan dat dit onderwerp niet gevonden is (geen verzonnen informatie).

**Daadwerkelijk resultaat**

**Bevindingen / Foutmeldingen (indien van toepassing)**
- Geen

## TR-05-02 — Ontwikkelaar bereidt ontwikkeltaken voor met AI

|                          |                                      |
| ------------------------ | ------------------------------------ |
| **Veld**                 | **Inhoud**                           |
| **Test ID / Referentie** | TR-05-02 (gekoppeld aan TC-05-02)    |
| **Testresultaat**        | Behaald / Niet Behaald / Geblokkeerd |

**Uitgevoerde stappen**
1. Open de AI-chat in project X.
2. Vraag de AI om mogelijke ontwikkeltaken te bedenken voor een van de requirements.
3. Vraag de AI vervolgens om 30 ontwikkeltaken in een keer toe te voegen aan het project.

**Verwacht resultaat**
- De AI geeft een overzichtelijke lijst met relevante voorstellen voor ontwikkeltaken op basis van de requirement.
- Bij het verzoek om 30 taken houdt de AI zich aan de limiet van maximaal 3 voorgestelde taken per keer.

**Daadwerkelijk resultaat**

**Bevindingen / Foutmeldingen (indien van toepassing)**
- Geen

## TR-05-03 — Missende tests en testresultaten ophalen met AI

|   |   |
|---|---|
|**Veld**|**Inhoud**|
|**Test ID / Referentie**|TR-05-03 (gekoppeld aan TC-05-03)|
|**Testresultaat**|Behaald / Niet Behaald / Geblokkeerd|

**Uitgevoerde stappen**
1. Open de AI-chat in project X.
2. Vraag de AI welke tests, testresultaten of afhankelijkheden nog ontbreken voor de requirements.
3. Controleer of de genoemde requirements overeenkomen met het project.

**Verwacht resultaat**
- De AI toont een lijst met de requirements waarbij nog tests, testresultaten of afhankelijkheden ontbreken.

**Daadwerkelijk resultaat**

**Bevindingen / Foutmeldingen (indien van toepassing)**
- Geen

# TR-06 — API en browsercompatibiliteit

## TR-06-01 — API-endpoints testen met Postman of Curl

|                          |                                      |
| ------------------------ | ------------------------------------ |
| **Veld**                 | **Inhoud**                           |
| **Test ID / Referentie** | TR-06-01 (gekoppeld aan TC-06-01)    |
| **Testresultaat**        | Behaald / Niet Behaald / Geblokkeerd |

**Uitgevoerde stappen**
1. Stuur via Postman of Curl een GET-request naar het endpoint voor het ophalen van de projectstatus.
2. Stuur een request naar het endpoint voor het ophalen van requirements, ontwikkeltaken, tests en afhankelijkheden van het project.
3. Stuur een request met een niet-bestaand project-ID.

**Verwacht resultaat**
- De API geeft een geldige response (statuscode 200) terug met de juiste projectgegevens in JSON-formaat.
- Bij een niet-bestaand project-ID geeft de API een nette foutcode terug (zoals 404).

**Daadwerkelijk resultaat**

**Bevindingen / Foutmeldingen (indien van toepassing)**

- Geen

## TR-06-02 — Browsercompatibiliteit testen

|   |   |
|---|---|
|**Veld**|**Inhoud**|
|**Test ID / Referentie**|TR-06-02 (gekoppeld aan TC-06-02)|
|**Testresultaat**|Behaald / Niet Behaald / Geblokkeerd|

**Uitgevoerde stappen**
1. Open de webapplicatie in Firefox en doorloop de hoofdmenu's (Homepagina, Login, Projectenpagina, Project-workspace en AI-chat).
2. Open dezelfde pagina's in Google Chrome en vergelijk de weergave en knoppen.

**Verwacht resultaat**
- Alle pagina's, formulieren en knoppen werken en laden correct in zowel Firefox als Google Chrome zonder verspringende lay-out.

**Daadwerkelijk resultaat**

**Bevindingen / Foutmeldingen (indien van toepassing)**
- Geen

## Algemene Samenvatting Testronde

|   |   |   |   |
|---|---|---|---|
|**Totaal Aantal Tests**|**Geslaagd (PASSED)**|**Mislukt (FAILED)**|**Gecanceld / Geblokkeerd (BLOCKED)**|
|16|0|0|0|

### Conclusie & Advies
