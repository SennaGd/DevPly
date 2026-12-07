# Testplan DevPly
Datum 04 / 11 / 2026

## Inleiding

Het doel van dit testplan is het vaststellen van de teststrategie, de benodigde middelen en de planning van het testen. Dit document dient als richtlijn/gids voor de software ontikkelaars die er voor zullen zorgen dat het development- en releaseplatform "DevPly" voldoet aan alle gestelde eisen uit het functioneel en technisch ontwerp. Dit document is opgesteld voor de testers, ontwikkelaars en de opdrachtgever.

## Opdrachtsformulering
Het doel van het testen is valideren dat gebruikers accounts en projecten kunnen aanmaken, andere gebruikers kunnen uitnodigen en rollen kunnen toewijzen. Daarnaast wordt getoetst of managers requirements kunnen aanmaken, ontwikkelaars en testers hier taken, afhankelijkheden en testresultaten aan kunnen koppelen en afvinken, en of de AI agent via de MCP koppeling correct de projectstatus, releasegereedheid, ontwikkeltaken en missende tests kan ophalen.

De tijdsduur van het testen verschilt per rol van de tester (Admin, Manager, Ontwikkelaar of Tester) en bedraagt circa 20 tot 30 minuten per testsessie. Er wordt gekeken naar zowel de webapplicatie in de browser als de achterliggende API endpoints.

## Rapportage
Zodra er wordt getest zullen er twee documenten worden aangemaakt dit zijn: het testrapport en het testresultaat. Deze documenten dienen als overzicht voor de product owner, opdrachtgever en software ontwikkelaars

In het testrapport wordt beschreven wat er is gebeurd tijdens het testen, waarom dit zo is gebeurd en of dit de gewenste situatie is die volgens de testcases beschreven staat. Door het schrijven van de testrapporten kunnen software-ontwikkelaars de software steeds verder verbeteren. Ook krijgt de product-owner/opdrachtgever zo een goed inzicht in wat er is gebeurd tijdens het testen.

Het testresultaat is een samenvatting van de behaalde en niet-behaalde testcases. Hierin wordt beschreven wat er wel en niet goed ging tijdens het testen.

Het testrapport wordt door een software-ontwikkelaar bijgehouden tijdens het testen. Hierbij zal hij de acties van de tester beschrijven. Elk testrapport krijgt een unieke identificatie volgens het template: **Dag-Maand-Rapportnummer**.

## Afbakening
Het systeem dat wordt getest is de webapplicatie DevPly en de bijbehorende FastAPI backend inclusief AI-integratie. In de [Opdrachtsformulering](#opdrachtsformulering "null") wordt beschreven wat er wordt getest. Voor het uitvoeren van de testen dient het document `[[(E.1) Testcases - DevPly]]` erbij te worden gehouden.

Belangrijke informatie:

1. De tester maakt gebruik van zijn of haar eigen laptop of pc met toegang tot een webbrowser (Google Chrome of Firefox).
2. De tester krijgt een of meerdere rollen binnen een project om alle functionaliteiten te testen: Gebruiker/Admin, Manager, Ontwikkelaar en Tester.

**Gebruiker / Admin:** De tester kan een account aanmaken, inloggen, een nieuw project starten of verwijderen, gebruikers uitnodigen of verwijderen uit het project en rollen toewijzen aan teamleden.

**Manager:** De tester kan binnen een project requirements aanmaken en beheren, en via de AI-chat de projectstatus en releasegereedheid opvragen.

**Ontwikkelaar:** De tester kan ontwikkeltaken en afhankelijkheden toevoegen, deze koppelen aan requirements, taken afvinken en de AI gebruiken om nieuwe ontwikkeltaken voor te bereiden.

**Tester:** De tester kan tests en testresultaten toevoegen en koppelen aan requirements, tests afvinken en via de AI ontbrekende tests of testresultaten ophalen.

## Taken en Verantwoordelijkheden
- **Tester:** Voert de opdrachten uit zoals beschreven in de testcases en geeft feedback bij afwijkingen of foutmeldingen.
- **Software-ontwikkelaar / Testgever (Senna Draaijer):** Begeleidt de test, documenteert de acties van de tester in het testrapport, stelt het testresultaat op en lost gevonden bugs op.
- **Product Owner / Opdrachtgever (Sven Imholz):** Test tweewekelijks mee tijdens de testrondes, beoordeelt de testresultaten en bepaalt of het product akkoord is voor oplevering.

## Overzicht producten, kwaliteitseisen en stopcriteria
**Hieronder bevindt zich een samengevatte lijst van de testcases, de tester zal moeten testen op al deze cases.**

Als stopcriterium geldt dat een testronde tijdelijk wordt gestopt zodra een kritieke fout (zoals het niet kunnen inloggen, vastlopen van de database of een beveiligingslek zoals SQL-injectie) verder testen onmogelijk maakt. Het product is klaar voor oplevering wanneer alle Must-Have testcases uit de MoSCoW-tabel succesvol zijn behaald.

##### TC-01-01 - Account aanmaken | Gebruiker
De tester gaat naar de registratiepagina, vult een geldig e-mailadres, gebruikersnaam en wachtwoord in en controleert of het account wordt aangemaakt en direct is ingelogd.

##### TC-01-02 - Inloggen met geldig account | Gebruiker
De tester krijgt accountgegevens en logt via de inlogpagina in om toegang te krijgen tot het platform en de projectenpagina.

##### TC-01-03 - Mislukte login met onjuiste gegevens | Gebruiker
De tester probeert in te loggen met een fout wachtwoord, een niet-bestaand e-mailadres of ongeldige tekens (SQL-injectie) en controleert of toegang wordt geweigerd met een foutmelding.

##### TC-02-01 - Nieuw project aanmaken | Gebruiker / Admin
De tester maakt op de projectenpagina een nieuw project aan en controleert of hij automatisch de rol admin krijgt binnen dit project.

##### TC-02-02 - Project verwijderen | Admin
De tester gaat naar de beheerpagina van een project, klikt op project verwijderen en bevestigt dit met zijn eigen wachtwoord.

##### TC-02-03 - Gebruikers uitnodigen en uitnodiging accepteren | Admin & Gebruiker
De tester nodigt als admin een bestaande gebruiker uit op gebruikersnaam. De uitgenodigde gebruiker accepteert (of weigert) de uitnodiging.

##### TC-02-04 - Rollen toewijzen en gebruikers verwijderen uit project | Admin
De tester geeft een gebruiker binnen het project de rol Manager, Ontwikkelaar of Tester via de dropdown en test het verwijderen van een gebruiker uit het project.

##### TC-03-01 - Requirement toevoegen aan project | Manager
De tester voegt als manager een nieuwe requirement met titel en beschrijving toe aan het project en test ook wat er gebeurt bij lege velden.

##### TC-04-01 - Ontwikkeltaken en afhankelijkheden toevoegen en koppelen | Ontwikkelaar
De tester maakt als ontwikkelaar een taak of afhankelijkheid aan en koppelt deze via de dropdown aan een bestaande requirement.

##### TC-04-02 - Tests en testresultaten toevoegen en koppelen | Tester
De tester voegt op de testpagina een testgeval en testresultaat toe en koppelt deze aan een requirement.

##### TC-04-03 - Ontwikkeltaken, tests en afhankelijkheden afvinken | Ontwikkelaar & Tester
De tester vinkt afgeronde tests en taken af en controleert of een taak pas afgevinkt kan worden wanneer de gekoppelde tests zijn afgerond.

##### TC-05-01 - Projectstatus en releasegereedheid ophalen met AI | Admin / Manager / Tester
De tester vraagt via de AI-chat op de projectpagina naar de status en releasegereedheid van het project en controleert of het antwoord klopt met de werkelijke voortgang.

##### TC-05-02 - Ontwikkeltaken voorbereiden met AI | Ontwikkelaar
De tester vraagt de AI om mogelijke ontwikkeltaken voor te bereiden op basis van de requirements in het project.

##### TC-05-03 - Missende tests en testresultaten ophalen met AI | Ontwikkelaar / Tester
De tester vraagt de AI welke tests of testresultaten nog ontbreken voor de requirements in het project.

##### TC-06-01 - API-endpoints testen | Ontwikkelaar
De tester stuurt requests naar de FastAPI endpoints via Postman of Curl om te controleren of projectstatussen en projectgegevens correct worden opgehaald.

##### TC-06-02 - Browsercompatibiliteit testen | Tester
De tester controleert of de webapplicatie zonder layout fouten of kapotte functies werkt in zowel Firefox als Google Chrome.

## Testomgeving
De tester maakt gebruik van een eigen laptop of pc met internetverbinding en een moderne webbrowser (Google Chrome en/of Firefox). De webapplicatie (SvelteKit) en de backend API (Python FastAPI met MCP-koppeling) draaien op de testomgeving waarvan de link voorafgaand aan de test wordt gedeeld door de testgever. Voor het testen van de API worden Postman of Curl gebruikt.

## Versiebeheer
Voor elke test wordt er een nieuw document opgesteld door de testgever. Hierin worden de datum, het rapportnummer en de naam van de tester vastgelegd om dubbele bestanden of verwarring te voorkomen.