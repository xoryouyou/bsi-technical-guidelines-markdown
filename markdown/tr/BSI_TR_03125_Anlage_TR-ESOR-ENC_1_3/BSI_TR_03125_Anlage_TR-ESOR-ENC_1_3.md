---
source: "tr/BSI_TR_03125_Anlage_TR-ESOR-ENC_1_3.pdf"
doc: "BSI_TR_03125_Anlage_TR-ESOR-ENC_1_3"
pages: 105
sha256: "20f1e9491ea85c74cb991ef6986f5630918c14b17ac9ba3f1716f44b14354395"
converter: "baidu/Unlimited-OCR-2 (transformers 4.57.1, revision 5632329a32e1)"
figures: 42
converted: 2026-12-06
---

## Inhaltsverzeichnis

- [Inhalt](#inhalt)
- [Abbildungen](#abbildungen)
- [1 Einführung](#1-einf-hrung)
- [2 Übersicht](#2-bersicht)
- [HINWEIS 1](#hinweis-1)
- [3 Profilierung](#3-profilierung)
- [Hinweis!](#hinweis)
- [3.1 Profilspezifische Anforderungen](#3-1-profilspezifische-anforderungen)
- [3.2 TR-ESOR-ENC-Architektur](#3-2-tr-esor-enc-architektur)
- [3.3 Zugriff auf die verschlüsselten Dokumente](#3-3-zugriff-auf-die-verschl-sselten-dokumente)
- [3.4 Angepasste Prozesse gem. [TR-ESOR-ENC]](#3-4-angepasste-prozesse-gem-tr-esor-enc)
- [Hinweis zur der nachfolgenden Abbildung 8:](#hinweis-zur-der-nachfolgenden-abbildung-8)
- [3.4.3 Ändern der bewahrten Daten](#3-4-3-ndern-der-bewahrten-daten)
- [Hinweis zur der nachfolgenden Abbildung 10:](#hinweis-zur-der-nachfolgenden-abbildung-10)
- [3.4.4 Rückgabe der technischen Beweisdaten](#3-4-4-r-ckgabe-der-technischen-beweisdaten)
- [3.4.5 Prüfen der beweisrelevanten Daten und technischen Beweisdaten](#3-4-5-pr-fen-der-beweisrelevanten-daten-und-technischen-beweisdaten)
- [3.4.6 Vernichten von Archivinformationspaketen, inkl. Daten](#3-4-6-vernichten-von-archivinformationspaketen-inkl-daten)
- [3.4.7 Erneuerung des Hashbaums](#3-4-7-erneuerung-des-hashbaums)
- [3.4.8 Erneuerung des Schlüsselmaterials](#3-4-8-erneuerung-des-schl-sselmaterials)
- [3.4.9.1 Erweiterung der Zugriffsberechtigung](#3-4-9-1-erweiterung-der-zugriffsberechtigung)
- [3.4.9.2 Einschränkung der Zugriffsberechtigung](#3-4-9-2-einschr-nkung-der-zugriffsberechtigung)
- [3.5 Profilierung der verwendeten Schnittstellen [TR-ESOR-E]](#3-5-profilierung-der-verwendeten-schnittstellen-tr-esor-e)
- [3.5.1 Die Schnittstelle TR-S.3'](#3-5-1-die-schnittstelle-tr-s-3)
- [3.5.1.2.1 DecryptRequest](#3-5-1-2-1-decryptrequest)
- [3.5.2.1 Delete-Funktion](#3-5-2-1-delete-funktion)
- [3.5.3.1 Eingabeparameter: ArchiveDeletionRequest](#3-5-3-1-eingabeparameter-archivedeletionrequest)
- [Hinweis!](#hinweis)
- [3.6.2 Referenz auf ein Z-AIP](#3-6-2-referenz-auf-ein-z-aip)
- [3.6.3 Aufbau eines Z-AIP](#3-6-3-aufbau-eines-z-aip)
- [Abbildung 23: Struktur eines Z-AIP – Beispiel (vereinfachte Darstellung)](#abbildung-23-struktur-eines-z-aip-beispiel-vereinfachte-darstellung)
- [5.1 Einführung](#5-1-einf-hrung)
- [5.2 Architektur (VS-NfD reduziert)](#5-2-architektur-vs-nfd-reduziert)
- [5.3.1 Ablage elektronischer Unterlagen (VS-NfD reduziert)](#5-3-1-ablage-elektronischer-unterlagen-vs-nfd-reduziert)
- [5.3.2 Abfrage der bewahrten Daten (VS-NfD reduziert)](#5-3-2-abfrage-der-bewahrten-daten-vs-nfd-reduziert)
- [5.3.3 Ändern der bewahrten Daten (VS-NfD reduziert)](#5-3-3-ndern-der-bewahrten-daten-vs-nfd-reduziert)
- [5.3.5 Prüfen der beweisrelevanten Daten und technischen Beweisdaten (VS-NfD reduziert)](#5-3-5-pr-fen-der-beweisrelevanten-daten-und-technischen-beweisdaten-vs-nfd-reduziert)
- [5.3.7 Erneuerung des Hashbaums (VS-NfD reduziert)](#5-3-7-erneuerung-des-hashbaums-vs-nfd-reduziert)
- [5.3.8 Erneuerung des Schlüsselmaterials (VS-NfD reduziert)](#5-3-8-erneuerung-des-schl-sselmaterials-vs-nfd-reduziert)
- [5.3.8.1 Erneuerung der symmetrischen Verschlüsselungsschlüssel (VS-NfD reduziert)](#5-3-8-1-erneuerung-der-symmetrischen-verschl-sselungsschl-ssel-vs-nfd-reduziert)
- [5.3.8.2 Erneuerung der asymmetrischen Zugriffsberechtigungsschlüssel (VS-NfD reduziert)](#5-3-8-2-erneuerung-der-asymmetrischen-zugriffsberechtigungsschl-ssel-vs-nfd-reduziert)
- [5.4.1 Die Schnittstelle TR-S.1' (VS-NfD reduziert)](#5-4-1-die-schnittstelle-tr-s-1-vs-nfd-reduziert)
- [5.4.1.1.2 VerifyResponse (VS-NfD reduziert)](#5-4-1-1-2-verifyresponse-vs-nfd-reduziert)
- [5.4.2.1 Berechnung eines Hashwerts (VS-NfD reduziert)](#5-4-2-1-berechnung-eines-hashwerts-vs-nfd-reduziert)
- [5.5.1 Aufbau von D-AIP (VS-NfD reduziert)](#5-5-1-aufbau-von-d-aip-vs-nfd-reduziert)
- [6 Anhang – Beispielhafter Anwendungsfall BNotK [informativ]](#6-anhang-beispielhafter-anwendungsfall-bnotk-informativ)
- [6.1 Allgemeines](#6-1-allgemeines)
- [6.2 Aufbau](#6-2-aufbau)
- [6.3 Anwendungsfälle](#6-3-anwendungsf-lle)
- [6.3.2 Abruf verschlüsselter Dokumente](#6-3-2-abruf-verschl-sselter-dokumente)
- [6.3.3 Umschlüsselung verschlüsselter Dokumente](#6-3-3-umschl-sselung-verschl-sselter-dokumente)
- [6.4 Datenfluss](#6-4-datenfluss)

<!-- page: 0 -->

# BSI Technische Richtlinie 03125 Beweiswerterhaltung kryptographisch signierter Dokumente

Anlage TR-ESOR-ENC: Profil für die Aufbewahrung von verschlüsselten Inhalten

Bezeichnung Profil für die Aufbewahrung von verschlüsselten Inhalten

Kürzel BSI TR-ESOR-ENC

Version 1.3

Datum 29.04.2025

![Figure](images/image_000000_fd98a9eed257b0ec.png)

<!-- page: 1 -->

Bundesamt für Sicherheit in der Informationstechnik

Postfach 20 03 63

53133 Bonn

Tel.: +49 22899 9582-0

E-Mail: tresor@bsi.bund.de

Internet: https://www.bsi.bund.de

Copyright © Bundesamt für Sicherheit in der Informationstechnik 2025

<!-- page: 2 -->

## Inhalt

1 Einführung....7

2 Übersicht....10

3 Profilierung....13

3.1 Profilspezifische Anforderungen ....13

3.2 TR-ESOR-ENC-Architektur....14

3.3 Zugriff auf die verschlüsselten Dokumente....16

3.4 Angepasste Prozesse gem. [TR-ESOR-ENC]....17

3.4.1 Ablage elektronischer Unterlagen ....19

3.4.2 Abfrage der bewahrten Daten....26

3.4.3 Ändern der bewahrten Daten....28

3.4.4 Rückgabe der technischen Beweisdaten....35

3.4.5 Prüfen der beweisrelevanten Daten und technischen Beweisdaten 36

3.4.6 Vernichten von Archivinformationspaketen, inkl. Daten....41

3.4.7 Erneuerung des Hashbaums....44

3.4.8 Erneuerung des Schlüsselmaterials....48

3.4.9 Änderung der Zugriffsberechtigung inkl. Entfernung der alten Zugriffsberechtigung......61

3.5 Profilierung der verwendeten Schnittstellen [TR-ESOR-E]......67

3.5.1 Die Schnittstelle TR-S.3'......68

3.5.2 Schnittstelle des lokalen Up-Download-Moduls....75

3.5.3 Schnittstelle TR-S.5' 77

3.6 Profilierung der notwendigen Datenformate [TR-ESOR-F] 77

3.6.1 Rollenreferenzen für Zugriffssteuerung....78

3.6.2 Referenz auf ein Z-AIP....79

3.6.3 Aufbau eines Z-AIP 80

3.6.4 Aufbau von D-AIP 81

3.6.5 Referenz auf das Klartextdokument (DLRef) 82

4 Abkürzungsverzeichnis....83

5 Anhang – Umgang mit VS-NfD eingestufter Information 84

5.1 Einführung....84

5.2 Architektur (VS-NfD reduziert)....85

5.3 Prozesse (VS-NfD reduziert) 87

5.3.1 Ablage elektronischer Unterlagen (VS-NfD reduziert)....87

5.3.2 Abfrage der bewahrten Daten (VS-NfD reduziert) 89

5.3.3 Ändern der bewahrten Daten (VS-NfD reduziert)....89

5.3.4 Rückgabe der technischen Beweisdaten (VS-NfD reduziert)....90

5.3.5 Prüfen der beweisrelevanten Daten und technischen Beweisdaten (VS-NfD reduziert) ......90

<!-- page: 3 -->

5.3.6 Vernichten von Archivinformationspaketen, inkl. Daten (VS-NfD reduziert)....91

5.3.7 Erneuerung des Hashbaums (VS-NfD reduziert)....92

5.3.8 Erneuerung des Schlüsselmaterials (VS-NfD reduziert)....93

5.3.9 Änderung der Zugriffsberechtigung inkl. Entfernung der alten Zugriffsberechtigung (VS-NfD reduziert)....95

5.4 Schnittstellen (VS-NfD reduziert)....95

5.4.1 Die Schnittstelle TR-S.1' (VS-NfD reduziert)....95

5.4.2 Die Schnittstelle TR-S.3' (VS-NfD reduziert)....96

5.5 Datenformate (VS-NfD reduziert)....97

5.5.1 Aufbau von D-AIP (VS-NfD reduziert)....97

5.5.2 Referenzen auf Klartextdokumente (VS-NfD reduziert)....98

6 Anhang – Beispielhafter Anwendungsfall BNotK [informativ]......99

6.1 Allgemeines....99

6.2 Aufbau....99

6.3 Anwendungsfälle 100

6.3.1 Initiale Ablage....100

6.3.2 Abruf verschlüsselter Dokumente....101

6.3.3 Umschlüsselung verschlüsselter Dokumente 101

6.4 Datenfluss....101

7 Anhang – XML-Schema-Definition.... 103

<!-- page: 4 -->

## Abbildungen

Abbildung 1: Schematische Darstellung der IT-Referenzarchitektur mit TR-S.4. 8

Abbildung 2: Schematische Darstellung der IT-Referenzarchitektur mit TR-S.512. 8

Abbildung 3: Basisarchitektur [TR-ESOR-ENC].... 14

Abbildung 4: Grobe Architektur der lokalen TR-ESOR-Middleware.... 15

Abbildung 5: Schematische Darstellung der IT-Referenzarchitektur mit TR-S.4 gem. [TR-ESOR-ENC]...... 15

Abbildung 6: Schematische Darstellung der IT-Referenzarchitektur mit TR-S.512 gem. [TR-ESOR-ENC]...... 16

Abbildung 7: Steuerung des Zugriffs auf einzelnen verschlüsselten Dokumenten – Beispiel. 17

Abbildung 8: Ablage gem. [TR-ESOR-ENC].... 20

Abbildung 9: Abfrage inkl. Entschlüsselung gem. [TR-ESOR-ENC]. 26

Abbildung 10: Änderung gem. [TR-ESOR-ENC].... 29

Abbildung 11: Verifikation der Beweisdaten gem. [TR-ESOR-ENC]. 36

Abbildung 12: Vernichten von AIPs inkl. zugehörigen Daten gem. [TR-ESOR-ENC]. 41

Abbildung 13: Hashwertberechnung bei Hashbaumerneuerung gem. [TR-ESOR-ENC]. 45

Abbildung 14: Migration eines D-AIP im Zuge der Erneuerung der symmetrischen Schlüssel - Beispiel. 49

Abbildung 15: Erneuerung der symmetrischen Schlüssel gem. [TR-ESOR-ENC]. 51

Abbildung 16: Erneuerung der asymmetrischen Schlüssel gem. [TR-ESOR-ENC]. 59

Abbildung 17: Erweiterung der Zugriffsberechtigung gem. [TR-ESOR-ENC]....62

Abbildung 18: Einschränkung der Zugriffsberechtigung gem. [TR-ESOR-ENC]. 65

Abbildung 19: Umsetzung der IT-Referenzarchitektur von [TR-ESOR-ENC] auf Basis von TR-S.4. ...... 67

Abbildung 20: Umsetzung der IT-Referenzarchitektur von [TR-ESOR-ENC] auf Basis von TR-S.512. ...... 68

Abbildung 21: Definition der Rollenreferenzen als xaip:RecipientInfos-XML-Struktur....78

Abbildung 22: Definition des AccessControlAIPReference-Elements. 79

Abbildung 23: Struktur eines Z-AIP – Beispiel (vereinfachte Darstellung)....80

Abbildung 24: Struktur eines D-AIP – Beispiel. 81

Abbildung 25: Beispielhafter Anwendungsfall: Speicherung VS-NfD-Information in einem nicht VS-TR-ESOR. 84

Abbildung 26: Speicherung VS-NfD-Information in einem nicht VS-TR-ESOR gem. [TR-ESOR-ENC] - Standardansatz. 84

Abbildung 27: Speicherung VS-NfD-Information in einem nicht VS-TR-ESOR gem. [TR-ESOR-ENC], reduzierter Ansatz....85

Abbildung 28: Schematische Darstellung der IT-Referenzarchitektur mit TR-S.4 gem. [TR-ESOR-ENC], reduziert....86

Abbildung 29: Schematische Darstellung der IT-Referenzarchitektur mit TR-S.512 gem. [TR-ESOR-ENC], reduziert....86

Abbildung 30: Ablage gem. [TR-ESOR-ENC] (VS-NfD reduziert). 87

Abbildung 31: Änderung gem. [TR-ESOR-ENC] (VS-NfD reduziert)....89

Abbildung 32: Verifikation der Beweisdaten gem. [TR-ESOR-ENC] (VS-NfD reduziert)....90

Abbildung 33: Vernichten von AIPs inkl. zugehörigen Daten gem. [TR-ESOR-ENC] (VS-NfD reduziert)...... 91

Abbildung 34: Hashwertberechnung bei Hashbaumerneuerung gem. [TR-ESOR-ENC] (VS-NfD reduziert).... 92

Abbildung 35: Erneuerung der symmetrischen Schlüssel gem. [TR-ESOR-ENC] (VS-NfD reduziert).... 93

Abbildung 36: Erneuerung der asymmetrischen Schlüssel gem. [TR-ESOR-ENC] (VS-NfD reduziert). ...... 94

Abbildung 37: Einschränkung der Zugriffsberechtigung gem. [TR-ESOR-ENC] (VS-NfD reduziert).... 95

Abbildung 38: Beispiel eines D-AIP mit zwei enc:PlainTextProxy-Elementen (VS-NfD reduziert)...... 98

Abbildung 39: Struktur des enc:PlainTextProxy-Element gem. [TR-ESOR-ENC] (VS-NfD reduziert)... 98

Abbildung 40: Vereinfachte Darstellung der Architektur des Urkundenarchivs der Notare.... 100

<!-- page: 5 -->

# Tabellen

Tabelle 1: Erklärung zu Artefakten in Ablaufdiagrammen. 19

Tabelle 2: Ablage elektronischer Unterlagen – Beschreibung zur Abbildung 8. 25

Tabelle 3: Abfrage inkl. Entschlüsselung – Beschreibung zur Abbildung 9. 28

Tabelle 4: Änderung der bewahrten Daten – Beschreibung zur Abbildung 10 ...... 35

Tabelle 5: Verifikation der Beweisdaten – Beschreibung zur Abbildung 11. 41

Tabelle 6: Vernichten der aufbewahrten Daten – Beschreibung zur Abbildung 12. 44

Tabelle 7: Hashwertberechnung bei der Hashbaumerneuerung – Beschreibung zur Abbildung 13...... 48

Tabelle 8: Erneuerung der symmetrischen Schlüssel - Beschreibung zur Abbildung 15. 58

Tabelle 9: Erneuerung der asymmetrischen Schlüssel - Beschreibung zur Abbildung 15 ...... 61

Tabelle 10: Erweiterung der Zugriffsberechtigung - Beschreibung zur Abbildung 17. 64

Tabelle 11: Einschränkung der Zugriffsberechtigung – Beschreibung zur Abbildung 18. 67

Tabelle 12: Änderungen in der Abbildung 30 bezogen auf die Abbildung 8. 88

Tabelle 13: Änderungen in der Abbildung 31 bezogen auf die Abbildung 10. 90

Tabelle 14: Änderungen in Abbildung 32 bezogen auf Abbildung 11....91

Tabelle 15: Änderungen in der Abbildung 33 bezogen auf Abbildung 12....91

Tabelle 16: Änderungen in der Abbildung 34 bezogen auf die Abbildung 13. 92

Tabelle 17: Änderungen in der Abbildung 35 bezogen auf die Abbildung 15. 94

Tabelle 18: Änderungen in der Abbildung 36 bezogen auf die Abbildung 16. 94

Tabelle 19: Änderung in der Abbildung 37 bezogen auf die Abbildung 17....95

<!-- page: 6 -->

## 1 Einführung

Ziel der Technischen Richtlinie „Beweiswerterhaltung kryptographisch signierter Dokumente“ ist die Spezifikation sicherheitstechnischer Anforderungen für den langfristigen Beweiswerterhalt von kryptographisch signierten elektronischen Dokumenten und Daten nebst zugehörigen elektronischen Verwaltungsdaten (Metadaten).

Eine für diese Zwecke definierte Middleware (TR-ESOR-Middleware) im Sinn dieser Richtlinie umfasst alle diejenigen Module (M) und Schnittstellen (S), die zur Sicherung und zum Erhalt der Authentizität und zum Nachweis der Integrität der aufbewahrten Dokumente und Daten eingesetzt werden.

Die im Hauptdokument dieser Technischen Richtlinie (vgl. [TR-ESOR]) vorgestellte Referenzarchitektur besteht aus den nachfolgend beschriebenen Schnittstellen, Funktionen und logischen Einheiten:

- der TR-S.4- oder ETSI TS 119 512-Schnittstelle TR-S.512 in der Profilierung [TR-ESOR-TRANS] der TR-ESOR-Middleware, die dazu dient, die TR-ESOR-Middleware in die bestehende IT- und Infrastrukturlandschaft einzubetten;

- dem „ArchiSafe-Modul“ (vgl. [TR-ESOR-M.1]), welches den Informationsfluss in der Middleware regelt, die Sicherheitsanforderungen an die Schnittstellen zu den IT-Anwendungen umsetzt und für eine Entkopplung von Anwendungssystemen und ECM-/Langzeitspeicher sorgt;

- dem „Krypto“-Modul (vgl. [TR-ESOR-M.2]) nebst den zugehörigen Schnittstellen TR-S.1 und TR-S.3, das alle erforderlichen Funktionen zur Berechnung von Hashwerten, zur Prüfung elektronischer Signaturen bzw. Siegel bzw. Zeitstempel, zur Nachprüfung elektronischer Zertifikate und zum Einholen qualifizierter Zeitstempel sowie (optional) elektronischer Signaturen bzw. Siegel für die Middleware zur Verfügung stellt. Darüber hinaus kann es Funktionen zur Ver- und Entschlüsselung von Daten und Dokumenten zur Verfügung stellen;

- dem „ArchiSig-Modul“ (vgl. [TR-ESOR-M.3]) mit der Schnittstelle TR-S.6, das die erforderlichen Funktionen für die Beweiswerterhaltung der digital signierten Unterlagen bereitstellt;

- einem ECM-/Langzeitspeicher mit den Schnittstellen TR-S.2 und TR-S.5, der die physische Archivierung/Aufbewahrung und auch das Speichern der beweiswerterhaltenden Zusatzdaten übernimmt.

Dieser ECM-/Langzeitspeicher ist nicht mehr direkt Teil der Technischen Richtlinie, gleichwohl werden über die beiden Schnittstellen, die noch Teil der TR-ESOR-Middleware sind, Anforderungen daran gestellt.

Ebenso wenig ist die Applikationsschicht, die auch einen XML-Adapter enthalten kann, direkter Teil der Technischen Richtlinie, auch wenn dieser XML-Adapter als Teil einer Middleware implementiert werden kann.

Die empfohlene IT-Referenzarchitektur ist in Abbildung 1 und Abbildung 2 dargestellt und besteht im Wesentlichen aus den in [TR-ESOR], Kap. 7 grob beschriebenen logischen Komponenten und Schnittstellen. Diese werden in Anhängen zur TR weiter detailliert.

Die Grafik zeigt zudem die externen Komponenten und Systeme an, die das Bild vervollständigen. Grundsätzlich wird als obere Schnittstelle der TR-ESOR-Middleware entweder die TR-S.4-Schnittstelle gemäß [TR-ESOR-E], die in Abbildung 1 dargestellt ist, oder die TR-S.512-Schnittstelle gemäß [ETSI TS 119 512] in der Profilierung [TR-ESOR-TRANS], die in Abbildung 2 gezeigt wird, unterstützt.

<!-- page: 7 -->

![Figure](images/image_000001_aa549973b87d7b5a.png)

![Abbildung 1: Schematische Darstellung der IT-Referenzarchitektur mit TR-S.4.](images/image_000002_8b70a5bd55201bba.png)

*Abbildung 1: Schematische Darstellung der IT-Referenzarchitektur mit TR-S.4.*

Die in Abbildung 1 bzw. Abbildung 2 dargestellte IT-Referenzarchitektur orientiert sich an der ArchiSafe Referenzarchitektur und soll die logische (funktionale) Interoperabilität künftiger Produkte mit den Zielen und Anforderungen der Technischen Richtlinie ermöglichen und unterstützen.

<!-- page: 8 -->

Sofern der optionale XML-Adapter und/oder der optionale TR-ESOR-512-Transformerat $ ^{1} $ vorhanden sind, können beide in folgenden Ausprägungen vorliegen:

- Jeweils eigenständige Komponente mit Schnittstellen zur Applikation sowie zum ArchiSafe-Modul

- Jeweils eigenständige Komponente, jedoch Teil der Applikation mit Schnittstelle zum ArchiSafe-Modul

- XML-Adapter und TR-ESOR-512-Transformerat als eine gemeinsame Komponente, die beide Teile enthält mit Schnittstellen zur Applikation sowie zum ArchiSafe-Modul

- XML-Adapter und TR-ESOR-512-Transformerat als eine gemeinsame Komponente, die beide Teile enthält und Teil der Applikation ist, mit Schnittstelle zum ArchiSafe-Modul.

Der “ETSI TS119512 TR-ESOR Transformerator” ermöglicht Bewahrungsdiensten gemäß [eIDAS-VO], empfangene ETSI TS119512 (V1.1.2) Nachrichten $ ^{2} $ in TR-S4 Nachrichten zu transformieren. Diese Nachrichten können dann an ein angeschlossenen TR-ESOR-System $ ^{3} $ geschickt werden, ohne irgendwelche Änderungen dieses TR-ESOR-Systems.

Der Einsatz des TR-ESOR-512-Transformators wird EMPFOHLEN, sofern das TR-ESOR-Produkt mit einer TR-S.4-Schnittstelle in Europa zum Einsatz kommt und Interoperabilität mit europäischen (qualifizierten) Bewahrungsdiensten und Bewahrungsprodukten hergestellt werden soll.

Diese Technische Richtlinie ist modular aufgebaut und spezifiziert in einzelnen Anlagen zum Hauptdokument die funktionalen und sicherheitstechnischen Anforderungen an die erforderlichen IT-Komponenten und Schnittstellen der TR-ESOR-Middleware. Die Spezifikationen sind strikt plattform-, produkt-, und herstellerunabhängig.

Das vorliegende Dokument trägt die Bezeichnung „Anlage TR-ESOR-ENC“ und erweitert sowie konkretisiert die Anforderungen, Datenformate, Protokolle und Architektur für die beweiswerterhaltende Aufbewahrung kryptografisch signierter Daten und Dokumente speziell für die Anwendungsfälle, in denen die Daten bzw. Dokument zusätzlich verschlüsselt aufbewahrt werden müssen. Insbesondere der Anwendungsfall, in dem das zentrale Aufbewahrungssystem die aufzubewahrenden Inhalte im Klartext nicht verarbeiten darf, stellt die Grundlage für dieses Profil dar. Die entsprechenden profilspezifischen Anforderungen und Annahmen werden hierzu im Kap. 3.1 beschrieben. Als zwei möglichen Anwendungsfälle wurden die Ablage von VS-NfD-eingestufter Information in einem nicht VS-NfD-zugelassenen TR-ESOR-System (vgl. Kap. 5), sowie der Umgang mit Notarurkunden (vgl. Kap. 6) vorgestellt. Das Notarurkunden Szenario wurde bereits umgesetzt und ist bei der Bundesnotarkammer im Einsatz.

$ ^{1} $  Siehe „Freier ETSI TS 119512 TR-ESOR Transformator unter einer Open Source Lizenz“.

$ ^{2} $  In der Profilierung von [TR-ESOR-TRANS

$ ^{3} $  Siehe https://www.bsi.bund.de/EN/tr-esor oder https://www.bsi.bund.de/DE/tr-esor.

<!-- page: 9 -->

## 2 Übersicht

Nicht nur die öffentliche Verwaltung, auch Unternehmen stehen zunehmend vor der Herausforderung, für immer mehr elektronisch erzeugte, verarbeitete und gespeicherte Dokumente und Daten zunehmend neben der Verfügbarkeit, der Lesbarkeit sowie Integrität und Authentizität auch die Vertraulichkeit langfristig zu gewährleisten $ ^{4} $ .

In einigen Anwendungsfällen kann es daher dazu kommen, dass in einem [TR-ESOR]-System die aufzubewahrenden Daten nicht im Klartext sondern nur verschlüsselt verarbeiten werden dürfen, z. B. als verschlüsselte Ablage von Informationen der Einstufung VS-NfD, ohne dass für das TR-ESOR-System eine VS-NfD konforme Infrastruktur aufgebaut worden ist (Stichwort: VS-NfD-eingestufte Daten, vgl. hierzu Kap. 5), oder falls diese Daten generell nur durch bestimmte Personen einsehbar sind (Beispiel: Notarurkunden).

Um die geforderte Vertraulichkeit der zu schützenden Daten zu gewährleisten, werden diese im Vorfeld der Ablage im [TR-ESOR]-System durch den Datenerzeuger im Rahmen der Applikationsschicht bzw. im XML-Adapter entsprechend verschlüsselt.

Der hier spezifizierte Lösungsansatz geht davon aus, dass die verschlüsselten Archivdatenobjekte oder die Archivdatenobjekte der Einstufung VS-NfD seitens des Datenerzeugers bzw. der anbietenden Stellen (VSA-konform), im Rahmen Ihrer Applikationsschicht bzw. im XML-Adapter $ ^{5} $ zu verschlüsseln sind, dann als verschlüsselte Daten an den beauftragten IT-Dienstleister für den Betrieb des TR-ESOR-Systems zu übermitteln sind und dort entsprechend der technischen Vorgaben an das TR-ESOR-System übergeben werden und von TR-ESOR hinsichtlich der Beweiswerterhaltung bearbeitet werden und verschlüsselt im ECM-/Langzeitspeicher abgelegt werden.

So hat der Datenerzeuger bzw. die anbietende Stelle die ausschließliche Kontrolle über seine/ihre Daten.

Der Datenerzeuger bzw. die anbietende Stelle kann die Kontrolle über seine/ihre Daten auch einem Nachfolger oder zusätzlich Berechtigten übergeben.

Der Datenerzeuger bzw. die anbietende Stelle wird im folgenden Text auch Zugriffsberechtigter genannt.

Die Verschlüsselung hat aber zur Folge, dass das [TR-ESOR]-System bestimmte Anforderungen (z. B. Signaturprüfung etc.) nicht erfüllen kann und der schützende Bewahrungsmechanismus sich ausschließlich auf die verschlüsselten Daten und nicht die Klartextdaten beziehen würde (es können die Hashwerte ausschließlich über die verschlüsselten Daten berechnet werden, die Klartextdaten liegen dem [TR-ESOR]-System nicht vor).

Nachfolgende Abschnitte dieses Dokuments beschreiben diesen vorgenannten Ansatz und zeigen auf, welche Teile der [TR-ESOR]-Spezifikation in welchem Umfang abgeändert bzw. ergänzt werden müssen, um den o.g. Anforderungen gerecht zu werden.

## HINWEIS 1

In der vorliegenden TR-ESOR-Version 1.3 werden die zwei Begriffe „(beweiswerterhaltende) Langzeitspeicherung“ und „(beweiswerterhaltende) Bewahrung“ synonym verwendet. Ebenso werden die zwei Begriffe „Archivinformationspaket (AIP)“ und „Archivdatenobjekt“ sowie die Begriffe „aufbewahren“ und „archivieren“ synonym verwendet.

$ ^{4} $  REGULATION OF THE EUROPEAN PARLIAMENT AND OF THE COUNCIL amending Regulation (EU) No 237 910/2014 as regards establishing the European Digital Identity Framework, Brussels, 11 April 2024, 238 European Union, PE-CONS 68/1/23 REV 1, Article 3 (48).

$ ^{5} $  Siehe Abbildung 1 bzw. 2.

<!-- page: 10 -->

# HINWEIS 2

TR-ESOR spezifiziert ein Bewahrungsprodukt (engl. Preservation Product) gemäß [ETSI SR 019 510], [ETSI TS 119 511] und [ETSI TS 119 512] und [eIDAS-VO].

Die TR 03125 TR-ESOR ist in [ETSI SR 019 510] in den Kapiteln 4.7.3, 5.2 und B3.2 beschrieben.

Die in TR-ESOR erforderlichen grundlegenden Bewahrungstechniken, z. B. das Bewahrungsprotokoll, das Beweisdaten-Format Evidence Record, die Archivdaten-Format (L)XAIP und ASiC-AIP sind in [ETSI TS 119 512] als normative Elemente enthalten.

# HINWEIS 3

Die obere TR-ESOR-Eingangsschnittstelle TR-S.4 oder die TS119512-Eingangsschnittstelle TR-S.512 gemäß der „Preservation-API“ in [ETSI TS 119 512] in der Profilierung von [TR-ESOR-TRANS], die logisch äquivalent zur Eingangsschnittstelle TR-S.4 gem. [TR_ESOR-E] ist, wie in der Tabelle 3 in [TR-ESOR-E], Kapitel 4.1 dargestellt, muss benutzt werden. Eine andere Eingangsschnittstelle anstelle von TR-S.4 bzw. TR-S.512 ist nicht erlaubt (vgl. A7.1-1 in [TR-ESOR]).

# HINWEIS 4

In der vorliegenden TR-ESOR-Version 1.3 umfasst der Begriff „Archivinformationspaket“ (AIP) in allen TR-ESOR-Anhängen:

a) das Archivdatenobjekt „XAIP“ gemäß [TR-ESOR-F], Kap. 3.1 als auch

b) das logische XAIP „LXAIP“ gemäß [TR-ESOR-F], Kap. 3.2 und

c) das „ASiC-AIP“ gemäß [TR-ESOR-F], Kap. 3.3 auf Basis von [ETSI EN 319162-1].

In TR-ESOR Version V1.3 wird zwischen XAIP, LXAIP und ASiC-AIP differenziert.

Mit (L)XAIP wird XAIP oder LXAIP bezeichnet.

# HINWEIS 5

In dieser TR-ESOR Version 1.3 ist “BIN” beschränkt auf die folgenden Bewahrungsobjekt-Formate (engl. preservation object formats):

- CAdES gemäß [ETSI TS 119 512], Annex A.1.1 (http://uri.etsi.org/ades/CAdES). Sofern kein MIME Type gesetzt ist, wird als Default application/cms verwendet;

- XAdES gemäß [ETSI TS 119 512], Annex A.1.2 (http://uri.etsi.org/ades/XAdES). Sofern kein MIME Type gesetzt ist, wird als Default application/xml verwendet;

- PAdES gemäß [ETSI TS 119 512], Annex A.1.3 (http://uri.etsi.org/ades/PAdES). Sofern kein MIME Type gesetzt ist, wird als Default application/pdf verwendet;

- ASiC-E gemäß [ETSI TS 119 512], Annex A.1.4 (http://uri.etsi.org/ades/ASiC/type/ASiC-E). Sofern kein MIME Type gesetzt ist, wird als Default application/vnd.etsi.asic-e+zip verwendet;

- ASiC-S gemäß [ETSI EN 319 512] (http://uri.etsi.org/ades/ASiC/type/ASiC-S). Sofern kein MIME Type gesetzt ist, wird als Default application/vnd.etsi.asic-s+zip verwendet.

- DigestList gemäß [ETSI TS 119 512], Annex A.1.6 (http://uri.etsi.org/19512/format/DigestList). Sofern kein MIME Type gesetzt ist, wird als Default application/xml verwendet;

- ASiC-ERS (in TR-ESOR v1.3 mit ASiC-AIP bezeichnet) gemäß [BSI TR-ESOR-F] Kap. 3.3 und gemäß [ETSI TS 119 512], Annex A.3.1 (http://uri.etsi.org/ades/ASiC/type/ASiC-ERS).

Im Falle Upload/Download-Funktion ist zusätzlich nachfolgendes Format erlaubt:

- Binärdaten (BIN) als “Octet Stream”, die ausschließlich in den ECM-/Langzeitspeicher mit “Upload-Request” gespeichert werden, – aber nur, sofern:

- a) verbunden mit einem korrespondierenden LAIP und dort referenziert gem. [TR-ESOR-F], Kap. 3.2,

- b) ggf. mit "Download-Request" ausgelesen werden- verbunden mit einem korrespondierenden LAIP, das mit der ArchiveRetrieval-Funktion ausgelesen wurde, oder eingebettet in einem XAIP und ausgelesen mit der „ArchiveRetrieval“-Funktion.

- c) Der Upload von XAIP, oder LAIP, oder ASiC-AIP ist nicht zugelassen.

# HINWEIS 6

Im folgenden Text umfasst der Begriff „Digitale Signatur“:

- „fortgeschrittene elektronische Signaturen“ gemäß [eIDAS-VO], Artikel 3 Nr. 11,

- „qualifizierte elektronische Signaturen“ gemäß [eIDAS-VO], Artikel 3 Nr. 12,

<!-- page: 11 -->

- „fortgeschrittenen elektronische Siegel“ gemäß [eIDAS-VO], Artikel 3 Nr. 26 und

- „qualifizierte elektronische Siegel“ gemäß [eIDAS-VO], Artikel 3 Nr. 27.

Insofern umfasst der Begriff „digital signierte Dokumente“ sowohl solche, die fortgeschrittene elektronische Signaturen oder Siegel bzw. qualifizierte elektronische Signaturen oder Siegel tragen.

Mit dem Begriff der „kryptographisch signierten Dokumente“ sind in dieser TR neben:

- den gemäß [eIDAS-VO], Artikel 3 Nr. 12 qualifiziert signierten,

- den gemäß [eIDAS-VO], Artikel 3 Nr. 27 qualifiziert gesiegelten oder

- den gemäß [eIDAS-VO], Artikel 3 Nr. 34 qualifiziert zeitgestempelten Dokumenten (im Sinne der eIDAS-Verordnung)

auch Dokumente:

- mit einer fortgeschrittenen Signatur gemäß [eIDAS-VO], Artikel 3 Nr. 11 oder

- mit einem fortgeschrittenen Siegel gemäß [eIDAS-VO], Artikel 3 Nr. 26 oder

- mit einem elektronischen Zeitstempel gemäß [eIDAS-VO], Artikel 3 Nr. 33 erfasst, wie sie oft in der internen Kommunikation von Behörden entstehen.

Nicht gemeint sind hier Dokumente mit einfachen Signaturen oder Siegeln basierend auf anderen (z. B. nicht-kryptographischen) Verfahren.

<!-- page: 12 -->

## 3 Profilierung

Nachfolgend werden die notwendigen Anpassungen und Erweiterungen an TR-ESOR-Architektur, -Prozessen, -Anforderungen, dargestellt.

## Hinweis!

Gem. [TR-ESOR] werden zwei unterschiedlichen Eingangsschnittstellen TR-S.4 und TR-S.512 unterstützt. Nachfolgend wird für die Beschreibung dieses Profil (ohne Einschränkung der Allgemeinheit) ausschließlich die TR-S.4-Schnittstelle verwendet. Die verwendeten Funktionen der TR-S.4-Schnittstelle können im Falle des beabsichtigten Einsatzes der TR-S.512-Schnittstelle mit Hilfe der im [TR-ESOR-E], Kap. 4 definierten Abbildung entsprechend ersetzt werden.

## 3.1 Profilspezifische Anforderungen

Folgende wesentliche fachliche Anforderungen müssen erfüllt werden:

A.1 Die Berechtigung zum Zugriff auf die zu schützenden Dokumente $ ^{6} $  muss kryptographisch abgebildet werden. Der Einsatz von hybriden Verschlüsselungsverfahren und entsprechender Zertifikate wird hierzu empfohlen (vgl. [RFC5652], Kap. 6). Die Granularität der Berechtigungen muss dem Anwendungsfall angepasst werden (vgl. hierzu Kap 4). Die Berechtigung kann sich im Laufe der Bewahrung ändern. Es können neue Berechtigungen erteilt oder bestehende zurückgezogen werden.

A.2 Der Zugriff auf die zu schützende Information im Klartext darf ausschließlich unter voller Kontrolle eines Zugriffsberechtigten erfolgen. Insbesondere die zentrale TR-ESOR-Middleware darf zu keinem Zeitpunkt der Bewahrung einen Zugriff auf die zu schützende Klartextinformation erhalten $ ^{7} $ . Es dürfen ausschließlich verschlüsselte zu schützenden Informationen in der zentralen TR-ESOR-Middleware abgelegt werden.

A.3 Für die Berechnung der für den Aufbau eines Hashbaums benötigten Hashwerte muss die Klartextinformation herangezogen werden.

A.4 Die im Klartext lokal vorliegende Signaturobjekte müssen vor der Ablage einer erfolgreichen Prüfung unterzogen werden. Die Prüfdaten müssen zusammen mit den Signaturobjekten zur Aufbewahrung abgelegt werden.

Folgende weitere abgeleitete Anforderungen müssen erfüllt werden:

A.5 Die für die Zugriffsregelung mittels Verschlüsselung eingesetzte asymmetrische Kryptographie (vgl. A.1) wird nicht durch die Middleware überwacht. Die entsprechende Überwachung muss hierfür durch die im Anwendungsfall führende Fachanwendung (bzw. eine Drittanwendung) zugesichert werden. Die dafür notwendige Unterstützung innerhalb der Middleware ist im Kap. 3.4.8.2 dargestellt.

A.6 Die für die Zugriffsregelung eingesetzte symmetrische Kryptographie (vgl. A.1) wird nicht durch die Middleware überwacht. Die entsprechende Überwachung muss hierfür durch die im Anwendungsfall führende Fachanwendung (bzw. eine Drittanwendung) zugesichert werden. Die dafür notwendige Unterstützung innerhalb der Middleware ist im Kap. 3.4.8.1 beschrieben.

$ ^{6} $  Grundsätzlich ist es nicht limitiert, dass nur die Datenobjekte verschlüsselt abgelegt werden. Es ist durchaus möglich, dass auch Metadaten und/oder Credentials bei Bedarf gleichwohl verschlüsselt abgelegt werden. Ein AIP darf sowohl verschlüsselte als auch unverschlüsselte Objekte gleichermaßen beinhalten.

$ ^{7} $  Sollte die zentrale TR-ESOR-Middleware die verschlüsselten Objekte zentral entschlüsseln dürfen, so ist der Anwendungsfall bereits mit aktuellen Mitteln unter der Verwendung der korrespondierenden Transformation-Elemente zu bewältigen (vgl. hierzu [TR-ESOR-F], Kap. 3.1.4).

<!-- page: 13 -->

# Hinweis!

Die Erneuerung der kryptographischen Schlüssel muss stets vor dem Ablauf ihrer Sicherheitseignung erfolgen.

A.7 Die eingesetzte TR-ESOR-Middleware muss das AIP-Format LXAIP vollumfänglich unterstützen. Einige Daten, insbesondere die Referenzen auf die ausschließlich lokal gehaltenen Dokumente, können nur auf diesem Weg abgebildet werden.

## 3.2 TR-ESOR-ENC-Architektur

Um den Anforderungen aus dem Kap. 3.1 gerecht zu werden, wurde unabhängig von der Art der Eingangsschnittstelle, hier TR-S.4 oder TR-S.512, eine einheitliche Basisarchitektur für [TR-ESOR-ENC] erarbeitet (siehe Abbildung 3). Diese erweitert die im [TR-ESOR], Kap. 3.3, Abbildung 1 dargestellte allgemeine Basisarchitektur TR-ESOR.

![Figure](images/image_000003_8d0d54e77f3976da.png)

Zusätzlich zu der zentral gelegenen Komponente TR-ESOR-Middleware kommt eine lokale TR-ESOR-Middleware Komponente hinzu. Die beiden Komponenten kommunizieren miteinander. Der grobe Aufbau der lokalen TR-ESOR-Middleware ist in Abbildung 4 dargestellt. Diese Komponente besteht aus drei Modulen:

- Lokales Krypto-Modul – gem. [TR-ESOR-M.2] – stellt eine lokale Instanz von [TR-ESOR-M.2]-konformer Implementierung dar, die lokal die Berechnung der Hashwerte und Prüfung der elektronischen Signaturen/Zeitstempel und Siegel (auch lokal oder via einem dedizierten Prüfservice) übernimmt. Dieses Modul bietet entsprechende Schnittstellen TR-S.1'und TR-S.3', die das gleiche Verhalten wie die Schnittstellen TR-S.1 und TR-S.3 in der zentralen TR-ESOR-Middleware aufweisen (vgl. hierzu [TR-ESOR-E], Kap. 5.1 und 5.3).

- Lokales Up-/Download-Modul – übernimmt die lokale Ablage der Daten und Dokumente im Klartext.

- Lokaler ECM-/Langzeitspeicher – bietet die beiden Schnittstellen TR-S.2' und TR-S.5', welche das Verhalten der entsprechenden Schnittstellen TR-S.2 und TR-S.5 implementieren (vgl. hierzu [TR-ESOR-E], Kap. 5.2 und 5.4).

<!-- page: 14 -->

![Figure](images/image_000004_9f4ee249ab21b3ae.png)

Um die Anforderung A.1 zu erfüllen, benötigt das lokale Krypto-Modul zusätzlich die Fähigkeiten zum Ver- und Entschlüsseln der aufzubewahrenden Information.

A.8 Das lokale Krypto-Modul muss die Funktionen zur Verschlüsselung und Entschlüsselung und somit zur Steuerung des Zugriffs auf die Information beinhalten. Die Funktionen müssen gem. der Vorgaben aus dem Kap. 3.5 umgesetzt werden

In der Abbildung 5 wird eine von der Abbildung 1 abgeleitete Architektur für [TR-ESOR-ENC] (inkl. die lokale Anteile dargestellt in der Abbildung 4) mit der Eingangsschnittstelle TR-S.4 dargestellt.

![Abbildung 4: Grobe Architektur der lokalen TR-ESOR-Middleware $ ^{8} $](images/image_000005_cd04af3f56a37f19.png)

*Abbildung 4: Grobe Architektur der lokalen TR-ESOR-Middleware $ ^{8} $*

$ ^{8} $  Eine angepasste Architektur für den Anwendungsfall „Umgang mit VS-NfD-eingestufter Information“ ist dem Anhang im Kapitel 5 zu entnehmen.

<!-- page: 15 -->

In der Abbildung 6 ist eine von der Abbildung 2 abgeleitete Architektur für [TR-ESOR-ENC] (inkl. der lokalen Anteile, dargestellt in der Abbildung 4) mit der Eingangsschnittstelle TR-S.512 dargestellt.

![Figure](images/image_000006_50e53927076a51e5.png)

Die Kommunikation zwischen dem Krypto-Modul und dem lokalen Krypto-Modul muss folgende Anforderungen erfüllen:

A.9 Die Authentizität der beiden Kommunikationsenden muss hinreichend geprüft werden. Es muss die beiderseitige Authentifizierung der Kommunikation-Partner erfolgen $ ^{9} $ .

A.10 Die Vertraulichkeit der Kommunikation muss hinreichend zugesichert werden.

## 3.3 Zugriff auf die verschlüsselten Dokumente

Grundsätzlich kann eine beliebige Anzahl von verschlüsselten Dokumenten im Archivinformationspaket (AIP) abgelegt werden. Auch die Zuordnung der für Zugriff berechtigten Rollen kann je nach verschlüsseltem Dokument unterschiedlich sein. In der Abbildung 7 ist eine beispielhafte Darstellung einer Zuordnung zwischen den verschlüsselten Dokumenten aus einem Datenobjekte-AIP (D-AIP) $ ^{10} $ und den zugriffsberechtigten Rollen, die in korrespondierenden Zugriffssteuerung-AIPs (Z-AIP) $ ^{10} $ abgelegt werden. Es müssen dabei folgende Anforderungen erfüllt werden:

$ ^{9} $  Vgl. hierzu auch [TR-ESOR], Kap. 7.2, A7.2-2.

$ ^{10} $  Es handelt sich dabei um ein (L)XAIP, das einen bestimmten in diesem Kapitel definierter Aufbau aufweist.

<!-- page: 16 -->

A.11 Jede zugriffsberechtigte Rolle muss mindestens über ein asymmetrisches Schlüsselpaar (Kpub und Kpriv) alleine verfügen. Unter der Verwendung dieses Schlüsselpaares wird die Zugriffssteuerung umgesetzt.

A.12 Jedem einzelnen verschlüsselten Dokument im Datenobjekt-AIP muss genau ein Zugriffssteuerung-AIP zugewiesen werden.

A.13 Ein Zugriffssteuerung-AIP kann mehreren verschlüsselten Dokumenten eines Datenobjekt-AIP zugewiesen werden

![Figure](images/image_000007_f627621324443b9c.png)

Die Verknüpfung zwischen einzelnen verschlüsselten Dokumenten und den korrespondierenden Zugriffssteuerung-AIPs werden mit Hilfe von innerhalb Metadaten abgelegten Datenstrukturen hergestellt. So ordnet beispielsweise (vgl. Abbildung 7) das Metadatenobjekt mit der ID MDO-001 den beiden verschlüsselten Dokumenten mit IDs D001 und D002 das Z-AIP mit der AOID AOID-RI-100 zu. Auf diese Weise wird ausgedrückt, dass die innerhalb von diesem Z-AIP abgelegten Referenzen auf Rollen Benutzer A, Benutzer B, Benutzer C und Benutzer D die verschlüsselte Dokumente D001 und D002 entschlüsseln können. Das verschlüsselte Dokument D003 kann dagegen durch die Rollen Benutzer D, Benutzer E und Benutzer F aus dem Z-AIP mit der AOID AOID-RI-102 entschlüsselt werden. Somit kann die Rolle Benutzer D alle drei Dokumente aus dem D-AIP mit der AOID AOID-DOK-001 entschlüsseln und darf auf die Information zugreifen.

## 3.4 Angepasste Prozesse gem. [TR-ESOR-ENC]

Folgende [TR-ESOR]-Prozesse müssen gem. [TR-ESOR-ENC] angepasst werden:

• Ablage elektronischer Unterlagen (vgl. Kap. 3.4.1),

- Ändern der bewahrten Unterlagen (vgl. Kap. 3.4.2),

- Prüfen der beweisrelevanten Daten und technischen Beweisdaten (vgl. Kap. 3.4.5),

• Erneuerung des Hashbaums (vgl. Kap. 3.4.7).

Die nachfolgende Tabelle 1 erklärt die in nachfolgenden Ablaufdiagrammen verwendeten Artefakte und korrespondierende Namensgebung.

<table><tr><td>Artefakt</td><td>Erklärung</td></tr><tr><td>D</td><td>Ein beliebiges Dokument im Klartext (nicht verschlüsselt).</td></tr><tr><td>Denc</td><td>Ein mit einem symmetrischen Schlüssel verschlüsseltes Klartextdokument D.</td></tr></table>

<!-- page: 17 -->

<table><tr><td>Artefakt</td><td>Erklärung</td></tr><tr><td>Kenc</td><td>Ein für die Dokumentenverschlüsselung verwendeter symmetrischer Verschlüsselungsschlüssel.</td></tr><tr><td>Kpub</td><td>Der öffentliche Schlüssel des für die Zugriffssteuerung verwendeten asymmetrischen Schlüsselpaars (z.B. Kpub1 und Kpriv1).</td></tr><tr><td>Kpriv</td><td>Der private Schlüssel des für die Zugriffssteuerung verwendeten asymmetrischen Schlüsselpaars (z.B. Kpub1 und Kpriv1).</td></tr></table>

<!-- page: 18 -->

<table><tr><td>Artefakt</td><td>Erklärung</td></tr><tr><td>Kenc* oder Kenc*</td><td>Ein im Zuge der Neuverschlüsselung erzeugter symmetrischer Schlüssel für das Dokument D oder D&#x27;.</td></tr><tr><td>Denc* oder Denc*</td><td>Ein mit dem Kenc* oder Kenc* neuverschlüsseltes Dokument D oder D&#x27;.</td></tr><tr><td>RecipientInfo* bzw. RecipientInfo*</td><td>RecipientInfo bzw. RecipientInfo nach der erfolgten Neuverschlüsselung der geschützten Dokumente, z. B. D.</td></tr><tr><td>RecipientInfos* bzw. RecipientInfos*</td><td>RecipientInfos bzw. RecipientInfos nach der erfolgten Neuverschlüsselung der geschützten Dokumente, z. B. D.</td></tr><tr><td>ReXAIP* bzw. ReXAIP+*</td><td>ReXAIP bzw. ReXAIP+ nach der erfolgten Neuverschlüsselung der geschützten Dokumente, z. B. D.</td></tr><tr><td>LXAIP* bzw. LXAIP+*</td><td>LXAIP bzw. LXAIP++ nach der erfolgten Neuverschlüsselung der geschützten Dokumente, z. B. D.</td></tr></table>

Tabelle 1: Erklärung zu Artefakten in Ablaufdiagrammen.

# 3.4.1 Ablage elektronischer Unterlagen

In der Abbildung 8 ist in einem Sequenzdiagramm ein Ablauf der Ablage eines Klartextdokuments D gem. [TR-ESOR-ENC] dargestellt (vgl. auch [TR-ESOR], Kap. 7.5.1). Dabei ist zu beachten, dass im Falle der Ablage von mehreren solchen Klartextdokumenten die entsprechenden Schritte für jedes Dokument wiederholt werden müssen.

## Hinweis zur der nachfolgenden Abbildung 8:

Es wird davon ausgegangen, dass die Applikation die entsprechende Zuteilung der Zugriffsberechtigung auf die verschlüsselten Daten steuert.

Die Ablage wird in drei Einzelphasen verteilt:

- Lokale Initialisierung – (Schritte 1 bis 13) die in der lokalen Middleware stattzufindenden Vorbereitungen,

- Ablage der Zugriffsrechte – (Schritte 14 bis 27) die zentrale Ablage der Zugriffsrechte,

- Ablage der Daten – (Schritte 28 bis 63) die zentrale Ablage der zu schützenden Daten.

<!-- page: 19 -->

![Figure](images/image_000008_1858e97a04d920ae.png)

Die nachfolgende Tabelle 2 beschreibt die einzelnen Schritte, dargestellt in der Abbildung 8.

<table><tr><td>Nr.</td><td>Aufruf</td><td>Beschreibung</td></tr><tr><td>1.</td><td>Ablegen(D)</td><td>Der Nutzer initiiert die Ablage eines neuen signierten Dokuments. Es wird das Dokument D übergeben.</td></tr><tr><td>2.</td><td>Upload(D)</td><td>Die Applikation initiiert einen Upload vom Klartextdokument D an der Schnittstelle zum lokalen Up-/Download-Modul.</td></tr></table>

<!-- page: 20 -->

<table><tr><td>Nr.</td><td>Aufruf</td><td>Beschreibung</td></tr><tr><td>3.</td><td>ArchiveSubmissionRequest(D)</td><td>Das lokale Up-/Download-Modul ruft die ArchiveSubmission-Funktion an der TR-S.2-Schnittstelle vom lokalen ECM/Langzeitspeicher auf und übergibt das Klartextdokument D.</td></tr><tr><td>4.</td><td>Speichern(D) → DLRef</td><td>Der lokale ECM/Langzeitspeicher erzeugt eine Referenz DLRef für das lokal gespeicherte Klartextdokument D und legt dieses unter DLRef Referenz ab.</td></tr><tr><td>5.</td><td>Return(DLRef)</td><td>Die erzeugte Referenz (DLRef) auf das lokal abgelegte Klartextdokument D wurde an das lokale Up-/Download-Modul zurückgegeben.</td></tr><tr><td>6.</td><td>Return(DLRef)</td><td>Das lokale Up-/Download-Modul gibt die Referenz auf das lokal abgelegt Klartextdokument D an die Applikation zurück.</td></tr><tr><td>7.</td><td>EncryptRequest(D, Kpub1, Kpub2)</td><td>Die Applikation steuert das lokale Krypto-Modul an, um die hybride Verschlüsselung des Dokuments via die TR-S.3&#x27; Schnittstelle zu initiieren. Es wird das Klartextdokument D und zwei öffentliche Schlüssel (X509-Zertifikate) der zwei berechtigten Benutzer Kpub1 und Kpub2 übergeben.</td></tr><tr><td>8.</td><td>GenSymKey()→Kenc</td><td>Das lokale Krypto-Modul leitet einen symmetrischen Schlüssel für die Verschlüsselung ab. Ausgabe Kenc - symmetrische Verschlüsselungsschlüssel.</td></tr><tr><td>9.</td><td>Encrypt(D, Kenc) → Denc</td><td>Das lokale Krypto-Modul verschlüsselt D mit dem generierten Schlüssel Kenc. Ergebnis ist ein verschlüsseltes Dokument Denc.</td></tr><tr><td>10.</td><td>EncryptSymKey(Kenc, Kpub1) → RecipientInfo1</td><td>Das lokale Krypto-Modul verschlüsselt den generierten symmetrischen Verschlüsselungsschlüssel Kenc mit dem asymmetrischen öffentlichen Schlüssel des Nutzers Kpub1. Das Ergebnis ist eine Struktur RecipientInfo1.</td></tr><tr><td>11.</td><td>EncryptSymKey(Kenc, Kpub2) → RecipientInfo2</td><td>Das lokale Krypto-Modul verschlüsselt den generierten symmetrischen Verschlüsselungsschlüssel Kenc mit dem asymmetrischen öffentlichen Schlüssel des Nutzers Kpub2. Das Ergebnis ist eine Struktur RecipientInfo2.</td></tr><tr><td>12.</td><td>CreateRecipientInfos(RecipientInfo1, RecipientInfo2) → RecipientInfos</td><td>Das lokale Krypto-Modul legt die beiden erzeugten RecipientInfo1 und RecipientInfo2 in eine gemeinsame Struktur RecipientInfos, inkl. weiterer Daten, wie z. B. Schlüsselverschlüsselungsalgorithmus.</td></tr><tr><td>13.</td><td>Return(Denc, RecipientInfos)</td><td>Antwort auf den Schritt 2., das lokale Krypto-Modul liefert das verschlüsselte Dokument D als Denc und die korrespondierende(n) RecipientInfo-Struktur(en) als Zugriffsberechtigung an die Applikation zurück.</td></tr></table>

<!-- page: 21 -->

<table><tr><td>Nr.</td><td>Aufruf</td><td>Beschreibung</td></tr><tr><td>14.</td><td>Ablegen(DLRef, Denc, RecipientInfos)</td><td>Die Applikation initiiert die Ablage der Informationen am XML-Adapter und übergibt die Referenz auf das lokal gespeicherte Klartextdokument D (DLRef), das verschlüsselte Dokument Denc und die RecipientInfo-Struktur.</td></tr><tr><td>15.</td><td>BaueRecipXAIP(RecipientInfos) → ReXAIP</td><td>Der XML-Adapter erzeugt ein XAIP (ReXAIP) und legt darin die erhaltene RecipientInfo-Struktur ab.</td></tr><tr><td>16.</td><td>ArchiveSubmissionRequest(ReXAIP)</td><td>Der XML-Adapter ruft die Funktion ArchiveSubmission-Funktion an der TR-S.4-Schnittstelle (ArchiSafe-Modul) der zentralen Middleware auf und übergibt das erzeugte ReXAIP.</td></tr><tr><td>17.</td><td>ArchiveSubmissionRequest(ReXAIP)</td><td>Das ArchiSafe-Modul ruft die ArchiveSubmission-Funktion an der TR-S.6-Schnittstelle auf und übergibt das ReXAIP.</td></tr><tr><td>18.</td><td>ErzeugeAOID() → ReAOID</td><td>Das ArchiSig-Modul erzeugt eine ReAOID für ReXAIP.</td></tr><tr><td>19.</td><td>EintragenAOID(ReAOID, ReXAIP) → ReXAIP+</td><td>Das ArchiSig-Modul trägt die erzeugte ReAOID in das ReXAIP i ein. Es entsteht ein ReXAIP+.</td></tr><tr><td>20.</td><td>KanonisiereLXAIP(ReXAIP+) → K(ReXAIP+)</td><td>Das ArchiSig-Modul kanonisiert das ReXAIP+, es entsteht ein K (ReXAIP+).</td></tr><tr><td>21.</td><td>HashRequest(RecipientInfos)</td><td>Das ArchiSige-Modul ruft die Hash-Funktion an der TR-S.3-Schnittstelle (ArchiSig-Modul) auf, um den Hashwert über die aus dem K (ReXAIP+) entnommene RecipientInfos-Struktur zu berechnen.</td></tr><tr><td>22.</td><td>Return(H(RecipientInfos))</td><td>Es wird der Hashwert H(RecipientInfos) zurückgeliefert.</td></tr><tr><td>23.</td><td>Speichern(ReA OID, H(RecipientInfos))</td><td>Das ArchiSig-Modul speichert die ReA OID und H(RecipientInfos) in internen Datenstrukturen und aktualisiert den Hashbaum.</td></tr><tr><td>24.</td><td>ArchiveSubmissionRequest(ReXAIP+)</td><td>Das ArchiSig-Modul ruf die ArchiveSubmission-Funktion an der TR-S.2-Schnittstelle (ECM/Langzeitspeicher) auf, um die ReXAIP+ im Speicher persistent abzulegen.</td></tr><tr><td>25.</td><td>Return(ReAOID)</td><td>Das ECM/Langzeitspeicher-Modul liefert die ReAOID als Bestätigung der erfolgreichen Speicherung des korrespondierenden ReXAIP+ an das ArchiSig-Modul zurück.</td></tr><tr><td>26.</td><td>Return(ReAOID)</td><td>Das ArchiSig-Modul liefert die ReAOID als Bestätigung der erfolgreichen Verarbeitung des korrespondierenden ReXAIP+ an das ArchiSafe-Modul zurück.</td></tr><tr><td>27.</td><td>Return(ReAOID)</td><td>Das ArchiSafe-Modul liefert die ReAOID an die Applikation zurück, als Bestätigung der erfolgreichen Ablage vom ReXAIP+ im die zentrale Middleware.</td></tr></table>

<!-- page: 22 -->

<table><tr><td>Nr.</td><td>Aufruf</td><td>Beschreibung</td></tr><tr><td>28.</td><td>BaueLXAIP(Denc, DLRef, ReAOID) → LXAIP</td><td>Der XML-Adapter baut ein LXAIP zusammen, welches das verschlüsselte Klartextdokument Denc, die Referenz auf das lokal gespeicherte Klartextdokument D (DLRef), und die Referenz auf die zuvor abgelegte XAIP mit den Zugriffsberechtigungen (ReXAIP), nämlich ReAOID beinhaltet.</td></tr><tr><td>29.</td><td>ArchiveSubmissionRequest(LXAIP)</td><td>Der XML-Adapter ruft an der TR-S.4-Schnittstelle der zentralen Middleware (das ArchiSafe-Modul) die ArchiveSubmission-Funktion auf und übergibt das erzeugte LXAIP.</td></tr><tr><td>30.</td><td>VerifyRequest(DLRef)</td><td>Das ArchiSafe-Modul ermittelt, dass es sich u.a. um eine lokal auflösbare Referenz (DLRef) handelt und ruft die Verify-Funktion an der TR-S.1-Schnittstelle des zentralen Krypto Moduls auf und übergibt DLRef.</td></tr><tr><td>31.</td><td>VerifyRequest(DLRef)</td><td>Das zentrale Krypto-Modul ruft die Verify-Funktion an der TR-S.1&#x27;-Schnittstelle des lokalen Krypto-Moduls auf und übergibt die Referenz auf das lokal gespeicherte Klartextdokument (DLRef).</td></tr><tr><td>32.</td><td>ArchiveRetrievalRequest(DLRef)</td><td>Das lokale Krypto-Modul ruft die ArchiveRetrieval-Funktion an der TR-S.5&#x27;-Schnittstelle des lokalen ECM/Langzeitspeicher-Moduls auf und übergibt die lokale Referenz auf das Klartextdokument, DLRef.</td></tr><tr><td>33.</td><td>Return(D)</td><td>Das lokale ECM/Langzeitspeicher-Modul ermittelt das zu der lokalen Referenz DLRef zugehörige Klartextdokument und liefert dieses an das lokale Krypto-Modul zurück.</td></tr><tr><td>34.</td><td>VerifyRequest(D) → VR(D)</td><td>Das lokale Krypto-Modul verifiziert die Signaturen/Siegl/Zeitstempel, die auf dem Klartextdokument D eingebracht worden sind und liefert das Verifikationsprotokoll VR (D).</td></tr><tr><td>35.</td><td>HoleOCSP(DSigCert)</td><td>Das lokale Krypto-Modul ermittelt während der Verifikation der kryptographischen Artefakte, die an das Dokument D angebracht worden sind, die Sperrstatus der relevanten Zertifikate, indem die korrespondierende Schnittstelle (OCSP) des VDA angesprochen wird.</td></tr><tr><td>36.</td><td>Return(OCSP(DSigCert))</td><td>Der VDA liefert entsprechend Status zu angefragten Zertifikaten zurück (OCSP (DSigCert) etc.).</td></tr><tr><td>37.</td><td>Return(VR(D))</td><td>Das lokale Krypto-Modul liefert an das zentrale Krypto-Modul das Verifikationsprotokoll über die Validierung des Klartextdokument inkl. der darin enthaltenen kryptographischen Artefakte zurück.</td></tr><tr><td>38.</td><td>Return(VR(D))</td><td>Das zentrale Krypto-Modul liefert das Verifikationsprotokoll VR(D) an das zentrale ArchiSafe-Modul zurück.</td></tr></table>

<!-- page: 23 -->

<table><tr><td>Nr.</td><td>Aufruf</td><td>Beschreibung</td></tr><tr><td>39.</td><td>Einbetten(VR(D),LXAIP) → LXAIP+</td><td>Das zentrale ArchiSafe-Modul bettet das erhaltene Verifikationsprotokoll in das vorhandenen LXAIP ein. Das Ergebnis ist LXAIP+.</td></tr><tr><td>40.</td><td>ArchiveSubmissionRequest(LXAIP+)</td><td>Das zentrale ArchiSafe-Modul ruft die ArchiveSubmission-Funktion an der TR-S.6-Schnittstelle des zentralen ArchiSig-Moduls auf und übergibt das LXAIP+.</td></tr><tr><td>41.</td><td>ErzeugeAOID() → AOID</td><td>Das zentrale ArchiSig-Modul erzeugt eine neue AOID.</td></tr><tr><td>42.</td><td>EintragenAOID(AOID,LXAIP) → LXAIP++</td><td>Das zentrale ArchiSig-Modul trägt die neu generierte AOID in das LXAIP in das VersionManifest-Element ein. Es entsteht eine LXAIP++.</td></tr><tr><td>43.</td><td>KanonisiereLXAIP(LXAIP++) → K(LXAIP++)</td><td>Das zentrale ArchiSig-Modul kanonisiert das LXAIP++ und es entsteht ein K (LXAIP++).</td></tr><tr><td>44.</td><td>HashRequest(Denc)</td><td>Das zentrale ArchiSig-Modul ruft die Hash-Funktion an der TR-S.3-Schnittstelle des zentralen Krypto-Moduls auf und übergibt das verschlüsselte Dokument Denc.</td></tr><tr><td>45.</td><td>Return(H(Denc))</td><td>Das zentrale Krypto-Modul liefert den Hashwert H (Denc) über das verschlüsselte Element Denc zurück.</td></tr><tr><td>46.</td><td>HashRequest(VR(D))</td><td>Das zentrale ArchiSig-Modul ruft die Hash-Funktion an der TR-S.3-Schnittstelle des zentralen Krypto-Moduls auf und übergibt das Verifikationsprotokoll über das Klardokument D.</td></tr><tr><td>47.</td><td>Return(H(VR(D)))</td><td>Das zentrale Krypto-Modul liefert den Hashwert über das Verifikationsprotokoll vom Klartextdokument D, H (VR (D)), zurück.</td></tr><tr><td>48.</td><td>HashRequest(ReAOID)</td><td>Das zentrale ArchiSig-Modul ruft die Hash-Funktion an der TR-S.3-Schnittstelle des Krypto-Moduls auf und übergibt die ReAOID, vom zuvor abgelegten ReXAIP, das die Zugriffsberechtigung auf die verschlüsselten Inhalte hält.</td></tr><tr><td>49.</td><td>Return(H(ReAOID))</td><td>Das zentrale Krypto-Modul liefert den Hashwert H (ReAOID) über die ReAOID, vom zuvor abgelegten ReXAIP, welches die Zugriffsberechtigung auf die verschlüsselten Inhalte hält.</td></tr><tr><td>50.</td><td>HashRequest(DLRef)</td><td>Das zentrale ArchiSig-Modul ruft die Hash-Funktion an der TR-S.3-Schnittstelle des zentralen Krypto-Moduls auf und übergibt die Referenz DLRef auf das zuvor lokal abgelegte Klartextdokument D.</td></tr><tr><td>51.</td><td>HashRequest(DLRef)</td><td>Das zentrale Krypto-Modul ruft die Hash-Funktion an der TR-S.3&#x27; Schnittstelle des lokalen Krypto-Moduls auf und übergibt die Referenz DLRef auf das zuvor lokal abgelegte Klartextdokument D.</td></tr></table>

<!-- page: 24 -->

<table><tr><td>Nr.</td><td>Aufruf</td><td>Beschreibung</td></tr><tr><td>52.</td><td>ArchiveRetrievalRequest(DLRef)</td><td>Das lokale Krypto-Modul ruft die ArchiveRetrieval-Funktion an der TR-S.5&#x27;-Schnittstelle des lokalen ECM/Langzeitspeichers auf und übergibt die Referenz DLRef auf das zuvor lokal abgelegte Klartextdokument D.</td></tr><tr><td>53.</td><td>Return(D)</td><td>Der lokale ECM/Langzeitspeicher liefert das Klartextdokument D an das lokale Krypto-Modul zurück.</td></tr><tr><td>54.</td><td>HashRequest(D) → H(D)</td><td>Das lokale Krypto-Modul ruft die eigene Hash-Funktion auf und berechnet den Hashwert H(D) über das Klartextdokument D.</td></tr><tr><td>55.</td><td>Return(H(D))</td><td>Das lokale Krypto-Modul liefert den Hashwert H(D) an das zentrale Krypto-Modul der zentralen Middleware zurück.</td></tr><tr><td>56.</td><td>Return(H(D))</td><td>Das zentrale Krypto-Modul liefert den Hashwert H(D) an das zentrale ArchiSig-Modul zurück.</td></tr><tr><td>57.</td><td>Speichern(AOID, H(Denc),H(D), H(VR(D), H(ReAOID))</td><td>Das zentrale ArchiSig-Modul speichert die AOID, H (Denc), H (D), H (VR (D)), H (ReAOID) in internen Datenstrukturen und aktualisiert den Hashbaum.</td></tr><tr><td>58.</td><td>ArchiveSubmissionRequest(LXAIP++)</td><td>Das zentrale ArchiSig-Modul ruf die ArchiveSubmission-Funktion an der TR-S.2-Schnittstelle des zentralen ECM/Langzeitspeichers auf, um die LXAIP++ im Speicher persistent abzulegen.</td></tr><tr><td>59.</td><td>Return(AOID)</td><td>Der zentrale ECM/Langzeitspeicher liefert die AOID als Bestätigung der erfolgreichen Speicherung des korrespondierenden LXAIP++ an das zentrale ArchiSig-Modul zurück.</td></tr><tr><td>60.</td><td>Return(AOID)</td><td>Das zentrale ArchiSig-Modul liefert die AOID als Bestätigung der erfolgreichen Verarbeitung des korrespondierenden LXAIP++ an das zentrale ArchiSafe-Modul zurück.</td></tr><tr><td>61.</td><td>Return(AOID)</td><td>Das zentrale ArchiSafe-Modul liefert die AOID an den XML-Adapter zurück als Bestätigung der erfolgreichen Ablage vom LXAIP++ im die zentrale Middleware.</td></tr><tr><td>62.</td><td>Return(AOID)</td><td>Der XML-Adapter liefert die AOID an die Applikation zurück.</td></tr><tr><td>63.</td><td>Return(AOID)</td><td>Die Applikation liefert die AOID an den Nutzer zurück.</td></tr></table>

Tabelle 2: Ablage elektronischer Unterlagen – Beschreibung zur Abbildung 8.

# Hinweis!

Sollten weitere Datenobjekte schutzbedürftige Information beinhalten, so müssen diese auch (analog zum Klartextdokument D) verschlüsselt abgelegt werden. Das könnte z. B. auf das im Schritt 37 ermittelte Verifikationsprotokoll VR(D) zutreffen, das in einem solchen Fall vor der Rückgabe an das zentrale Krypto-Modul verschlüsselt werden müsste. Die nachgelagerte Hashwertberechnung über VR(D) müsste analog zum Muster im Schritten 50 bis 56 erfolgen.

<!-- page: 25 -->

# 3.4.2 Abfrage der bewahrten Daten

Abhängig von der Art der abzurufenden Daten muss die dazugehörige Vorgehensweise unterschieden werden:

• Die Klartextdokumente werden lokal via die lokale Download-Schnittstelle unter der Verwendung der beim Upload erhaltenen lokalen Referenz z. B. DLRef ermittelt.

- Das komplette LXAIP (D-AIP) kann mit Hilfe der dazugehörigen AOID via die TR-S.4- oder TR-S.512-Schnittstelle aus der zentralen Middleware ermittelt werden. Dieses beinhaltet die verschlüsselten Dokumente sowie lokale Referenzen auf die Klartextdokumente und das entsprechende RecipientInfos-Element (gespeichert in korrespondierenden ReXAIP (Z-AIP)). Hierzu gilt:

- die Klartextdokumente werden wie im 1. Punkt beschrieben ermittelt,

- anderenfalls werden die korrespondierenden berechtigten Rollen ermittelt (RecipientInfos-Element aus dem zugehörigen ReXAIP), das passende RecipientInfo-Element gefunden, mit Hilfe des vorhandenen und vorgelegten privaten Schlüsselmaterials (z. B. Kpriv1 auf einer Smartcard) der aus dem RecipientInfo-Element kommende symmetrische Schlüssel entschlüsselt und in einem nachkommenden Schritt die im LXAIP vorliegenden verschlüsselten Daten entschlüsselt (vgl. Abbildung 9).

![Figure](images/image_000009_e965857688b0e0c3.png)

Die nachfolgende Tabelle 3 beschreibt die einzelnen Schritte, dargestellt in der Abbildung 9.

<table><tr><td>Nr.</td><td>Aufruf</td><td>Beschreibung</td></tr><tr><td>1.</td><td>Retrieve(AOID)</td><td>Der Nutzer initiiert die Abfrage der Dokumente aus einem LXAIP (D-AIP) mit einem AOID AOID. Zusätzlich könnte auch eine Version des LXAIP übergeben werden.</td></tr><tr><td>2.</td><td>Retrieve(AOID)</td><td>Die Applikation delegiert die Abfrage an den XML-Adapter.</td></tr><tr><td>3.</td><td>ArchiveRetrievalRequest(AOID)</td><td>Der XML-Adapter ruft die ArchiveRetrieval-Funktion an der TR-S.4-Schnittstelle des zentralen ArchiSafe-Moduls auf und übergibt die AOID, um die korrespondierende LXAIP (D-AIP) abzurufen.</td></tr></table>

<!-- page: 26 -->

<table><tr><td>Nr.</td><td>Aufruf</td><td>Beschreibung</td></tr><tr><td>4.</td><td>RetrievalRequest(AOID)</td><td>Das zentrale ArchiSafe-Modul ruft die ArchiveRetrieval-Funktion an der TR-S.5-Schnittstelle vom zentralen ECM/Langzeitspeicher auf und übergibt die AOID auf.</td></tr><tr><td>5.</td><td>ObtainLXAIP(AOID) → LXAIP++</td><td>Der zentrale ECM/Langzeitspeicher ermittelt intern das zu der übergegebenen AOID AOID zugehörige LXAIP++.</td></tr><tr><td>6.</td><td>Return(LXAIP++)</td><td>Der zentrale ECM/Langzeitspeicher liefert das ermittelte LXAIP++ an das zentrale ArchiSafe-Modul zurück.</td></tr><tr><td>7.</td><td>Return(LXAIP++)</td><td>Das zentrale ArchiSafe-Modul liefert das LXAIP++ an den XML-Adapter zurück.</td></tr><tr><td>8.</td><td>GetRecipientInfosRef(LXAIP++) → ReAOID</td><td>Der XML-Adapter extrahiert die Referenz (AOID) auf das XAIP (Z-AIP) mit den zugehörigen RecipientInfos, nämlich ReAOID.</td></tr><tr><td>9.</td><td>ArchiveRetrivalRequest(ReAOID)</td><td>Der XML-Adapter ruft die ArchiveRetrival-Funktion an der TR-S.4-Schnittstelle des zentralen ArchiSafe-Moduls auf und übergibt ReAOID, um das XAIP mit dem korrespondierenden RecipientInfos-Element zu ermitteln.</td></tr><tr><td>10.</td><td>ArchiveRetrivalRequest(ReAOID)</td><td>Das zentrale ArchiSafe-Modul ruft die ArchiveRetrival-Funktion an der TR-S.5-Schnittstelle vom zentralen ECM/Langzeitspeicher auf und übergibt ReAOID.</td></tr><tr><td>11.</td><td>ObtainLXAIP(ReAOID) → ReXAIP+</td><td>Der zentrale ECM/Langzeitspeicher ermittelt intern das zu der übergegebenen ReAOID zugehörige ReXAIP.</td></tr><tr><td>12.</td><td>Return(ReXAIP+)</td><td>Der zentrale ECM/Langzeitspeicher liefert das ermittelte ReXAIP an das zentrale ArchiSafe-Modul zurück.</td></tr><tr><td>13.</td><td>Return(ReXAIP+)</td><td>Das zentrale ArchiSafe-Modul liefert das ReXAIP an den XML-Adapter zurück.</td></tr><tr><td>14.</td><td>GetRecipientInfos(ReXAIP+) → RecipientInfos</td><td>Der XML-Adapter extrahiert die RecipientInfos aus dem erhaltenen ReXAIP.</td></tr><tr><td>15.</td><td>GetDocuments(LXAIP++) → (Denc, DLRef, VR(D))</td><td>Der XML-Adapter extrahiert die relevanten Daten aus dem zuvor erhaltenen LXAIP++:• Denc – verschlüsseltes Klartextdokument,• DLRef – lokale Referenz auf das Klartextdokument D,• VR(D) – Prüfbericht zu im Klartextdokument D enthaltenen Signaturen.</td></tr><tr><td>16.</td><td>DecryptRequest(Denc, RecipientInfos)</td><td>Der XML-Adapter ruft die Decrypt-Funktion an der TR-S.3‘-Schnittstelle des lokalen Krypto-Moduls auf und übergibt das verschlüsselte Dokument Denc sowie die ermittelten RecipientInfos, um das Klartextdokument D zu erhalten.</td></tr></table>

<!-- page: 27 -->

<table><tr><td>Nr.</td><td>Aufruf</td><td>Beschreibung</td></tr><tr><td>17.</td><td>DecryptSymKey(RecipientInfos, Kpriv1) → Kenc</td><td>Das lokale Krypto-Modul identifiziert die passende RecipientInfo-Struktur und ermittelt den zugehörigen, benötigten privaten Schlüssel Kpriv1\( ^{11} \). Mit Hilfe von Kpriv1 wird der in der RecipientInfo-Struktur mitenthaltene symmetrische Schlüssel entschlüsselt → Kenc.</td></tr><tr><td>18.</td><td>Decrypt(Denc, Kenc) → D</td><td>Das lokale Krypto-Modul entschlüsselt mit dem im Schritt 17 ermittelten symmetrischen Schlüssel Kenc, das verschlüsselte Dokument Denc und erhält somit das Klartextdokument D.</td></tr><tr><td>19.</td><td>Return(D)</td><td>Das lokale Krypto-Modul liefert das entschlüsselte Klartextdokument D an den XML-Adapter zurück.</td></tr><tr><td>20.</td><td>Return(D, VR(D))</td><td>Das lokale Krypto-Modul liefert das Klartextdokument D und (optional) den zugehörigen Signaturprüfbericht VR (D) an die Applikation zurück.</td></tr><tr><td>21.</td><td>Return(D, VR(D))</td><td>Der XML-Adapter liefert das Klartextdokument D und (optional) den zugehörigen Signaturprüfbericht VR (D) an den Nutzer zurück.</td></tr></table>

Tabelle 3: Abfrage inkl. Entschlüsselung – Beschreibung zur Abbildung 9.

## 3.4.3 Ändern der bewahrten Daten

Mit Hilfe der ArchiveUpdate-Funktion wird eine neue Version der bereits abgelegten Objekte erzeugt. Hierbei werden die bereits abgelegten Daten nicht verändert, sondern es werden lediglich die veränderten Daten in einer neuen Version hinzugefügt.

Abhängig davon, welche Daten geändert werden, müssen unterschiedliche Abläufe angewandt werden:

- Die verschlüsselten Daten, z. B. das verschlüsselte Dokument Denc. In dem Fall muss der in der Abbildung 10 definierte Ablauf benutzt werden. Insbesondere muss folgende Anforderung berücksichtigt werden:

A.14 Es muss die Auswirkung der Änderung-Operation auf die Einhaltung der Regeln der Zugriffssteuerung auf die verschlüsselten Anteile bewertet werden. Die ArchiveUpdate $ ^{12} $ - bzw. UpdatePOC $ ^{13} $ -Funktion gem. [TR-ESOR] kann die bereits vorhandenen Daten eines LXAIP nicht ändern und auch im Falle einer Nichtberücksichtigung in der neuen Version bleibt das logisch gelöschte Dokument in der vorherigen Version des LXAIP bestehen und kann grundsätzlich abgerufen werden. Das Risiko eines nicht (mehr) befugten Zugriffs muss daher bewertet werden und es müssen entsprechende Maßnahmen implementiert werden. Es wird die Durchführung einer Risikoanalyse empfohlen.

- Sonstige Daten – hierzu muss der bereits in [TR-ESOR], Kap. 7.5.2 definierte Ablauf angewandt werden.

$ ^{11} $  Der korrespondierende private Schlüssel, kann beispielweise auf einer Smartcard liegen und anhand der in der RecipientInfo-Struktur abgelegten Daten identifiziert werden. Die Nutzung vom Kpriv1 muss entsprechend z. B. durch die Eingabe der PIN durch den Inhaber und dessen erfolgten Authentifizierung im Nachgang autorisiert werden.

$ ^{12} $  Siehe TR-S.4-Schnittstelle gemäß [TR-ESOR-E], Kap. 3.2

$ ^{13} $  Siehe TR-S.512-Schnittstelle gemäß [TR-ESOR-E], Kap. 4.1

<!-- page: 28 -->

## Hinweis zur der nachfolgenden Abbildung 10:

Es wird davon ausgegangen, dass die führende Applikation die entsprechende Zuteilung der Zugriffsberechtigung auf die verschlüsselten Daten steuert.

![Figure](images/image_000010_7022dc0c34b5b6ca.png)

Die nachfolgende Tabelle 4 beschreibt die einzelnen Schritte, dargestellt in der Abbildung 10.

<!-- page: 29 -->

<table><tr><td>Nr.</td><td>Aufruf</td><td>Beschreibung</td></tr><tr><td>1.</td><td>Update(AOID,D&#x27;)</td><td>Der Nutzer initiiert die Aktualisierung des Klartextdokuments D mit einem Klartextdokument D&#x27; in der Applikation.</td></tr><tr><td>2.</td><td>EncryptRequest(D&#x27;,Kpub1,Kpub2)</td><td>Die Applikation steuert das lokale Krypto-Modul an, um die Verschlüsselung des Dokuments via die TR-S.3&#x27;-Schnittstelle zu initiieren. Es werden das Klartextdokument D&#x27; und zwei öffentliche Schlüssel (X509-Zertifikate) der berechtigten Nutzer Kpub1 und Kpub2 übergeben.</td></tr><tr><td>3.</td><td>.GenSymKey() → Kenc&#x27;</td><td>Das lokale Krypto-Modul leitet einen symmetrischen Schlüssel für die Verschlüsselung ab. Ausgabe Kenc&#x27; – symmetrische Verschlüsselungsschlüssel.</td></tr><tr><td>4.</td><td>Encrypt(D&#x27;, Kenc&#x27;) → Denc&#x27;</td><td>Das lokale Krypto-Modul verschlüsselt D&#x27; mit dem generierten Schlüssel Kenc&#x27;. Ergebnis ist ein verschlüsseltes Dokument Denc&#x27;.</td></tr><tr><td>5.</td><td>EncryptSymKey(Kenc&#x27;, Kpub1) → RecipientInfo1&#x27;</td><td>Das lokale Krypto-Modul verschlüsselt den generierten symmetrischen Verschlüsselungsschlüssel Kenc&#x27; mit dem asymmetrischen öffentlichen Schlüssel des Nutzers Kpub1&#x27;. Das Ergebnis ist eine Struktur RecipientInfo1&#x27;.</td></tr><tr><td>6.</td><td>EncryptSymKey(Kenc&#x27;, Kpub2) → RecipientInfo2&#x27;</td><td>Das lokale Krypto-Modul verschlüsselt den generierten symmetrischen Verschlüsselungsschlüssel Kenc&#x27; mit dem asymmetrischen öffentlichen Schlüssel des Nutzers Kpub2&#x27;. Das Ergebnis ist eine Struktur RecipientInfo2&#x27;.</td></tr><tr><td>7.</td><td>CreateRecipientInfos(RecipientInfo1&#x27;, RecipientInfo2&#x27;) → RecipientInfos&#x27;</td><td>Das lokale Krypto-Modul legt die beiden erzeugten RecipientInfo1&#x27; und RecipientInfo2&#x27; in eine gemeinsame Struktur RecipientInfos&#x27;, inkl. weiterer Daten, wie z. B. Schlüsselverschlüsselungsalgorithmus.</td></tr><tr><td>8.</td><td>Return(Denc&#x27;, RecipientInfos&#x27;)</td><td>Antwort auf den Schritt 2., das lokale Krypto-Modul liefert das verschlüsselte Dokument D&#x27; als Denc&#x27; und die korrespondierende RecipientInfo&#x27;-Struktur als Zugriffsberechtigung an die Applikation zurück.</td></tr><tr><td>9.</td><td>Update(D&#x27;, Denc&#x27;, RecipientInfos&#x27;)</td><td>Die Applikation ruft die Update-Funktion des XML- Adapters auf und übergibt die zu aktualisierenden Daten:• D&#x27; – angepasste Klartextdokument D,• Denc&#x27; – verschlüsseltes Klartextdokument D&#x27;,• RecipientInfos&#x27; – die Struktur mit der Zugriffsberechtigungen.</td></tr><tr><td>10.</td><td>BaueRecipXAIP(RecipientInfos&#x27;) → ReXAIP&#x27;</td><td>Der XML-Adapter erzeugt ein XAIP (ReXAIP&#x27;) und legt darin die erhaltene RecipientInfo&#x27;-Struktur ab.</td></tr></table>

<!-- page: 30 -->

<table><tr><td>Nr.</td><td>Aufruf</td><td>Beschreibung</td></tr><tr><td>11.</td><td>ArchiveSubmissionRequest(ReXAIP&#x27;)</td><td>Der XML-Adapter ruft die ArchiveSubmission-Funktion an der TR-S.4 Schnittstelle des zentralen ArchiSafe-Moduls auf und übergibt das erzeugte ReXAIP&#x27;.</td></tr><tr><td>12.</td><td>ArchiveSubmissionRequest(ReXAIP&#x27;)</td><td>Das zentrale ArchiSafe-Modul ruft die ArchiveSubmission-Funktion an der TR-S.6-Schnittstelle auf und übergibt das ReXAIP&#x27;.</td></tr><tr><td>13.</td><td>ErzeugeAOID() → ReAOID&#x27;</td><td>Das zentrale ArchiSafe-Modul erzeugt eine ReAOID&#x27; für ReXAIP&#x27;.</td></tr><tr><td>14.</td><td>EintragenAOID(ReAOID&#x27;, ReXAIP&#x27;) → ReXAIP+&#x27;</td><td>Das zentrale ArchiSafe-Modul trägt die erzeugte ReAOID&#x27; in das ReXAIP&#x27; in das VersionManifest-Element ein. Es entsteht ein ReXAIP+&#x27;.</td></tr><tr><td>15.</td><td>KanonisiereLXAIP(ReXAIP+&#x27;) → K(ReXAIP+&#x27;)</td><td>Das zentrale ArchiSafe-Modul kanonisiert das ReXAIP+&#x27;, es entsteht ein K(ReXAIP+&#x27;).</td></tr><tr><td>16.</td><td>HashRequest(RecipientInfos&#x27;)</td><td>Das zentrale ArchiSafe-Modul ruft die Hash-Funktion an der TR-S.3-Schnittstelle (ArchiSig-Modul), um den Hashwert über die aus dem K(ReXAIP+&#x27;) entnommene RecipientInfos &#x27;-Struktur zu berechnen.</td></tr><tr><td>17.</td><td>Return(H(RecipientInfos&#x27;))</td><td>Es wird der Hashwert H(RecipientInfos&#x27;) zurückgeliefert.</td></tr><tr><td>18.</td><td>Speichern(ReAOID&#x27;, H(RecipientInfos&#x27;))</td><td>Das zentrale ArchiSig-Modul speichert die ReAOID&#x27; und H(RecipientInfos&#x27;) in internen Datenstrukturen und aktualisiert den Hashbaum.</td></tr><tr><td>19.</td><td>ArchiveSubmissionRequest(ReXAIP+&#x27;)</td><td>Das zentrale ArchiSig-Modul ruf die ArchiveSubmission-Funktion an der TR-S.2-Schnittstelle des zentralen ECM/Langzeitspeichers auf, um die ReXAIP+&#x27; im Speicher persistent abzulegen.</td></tr><tr><td>20.</td><td>Return(ReAOID&#x27;)</td><td>Das zentrale ECM/Langzeitspeicher-Modul liefert die ReAOID&#x27; als Bestätigung der erfolgreichen Speicherung des korrespondierenden ReXAIP+&#x27; an das zentrale ArchiSig-Modul zurück.</td></tr><tr><td>21.</td><td>Return(ReAOID&#x27;)</td><td>Das zentrale ArchiSig-Modul liefert die ReAOID&#x27; als Bestätigung der erfolgreichen Verarbeitung des korrespondierenden ReXAIP+&#x27; an das zentrale ArchiSafe-Modul zurück.</td></tr><tr><td>22.</td><td>Return(ReAOID&#x27;)</td><td>Das zentrale ArchiSafe-Modul liefert die ReAOID&#x27; an die Applikation zurück, als Bestätigung der erfolgreichen Ablage vom ReXAIP+&#x27; in die zentrale Middleware.</td></tr><tr><td>23.</td><td>Upload(D&#x27;)</td><td>Die Applikation initiiert einen Upload vom Klartextdokument D&#x27; an der Schnittstelle zum lokalen Up-/Download-Modul.</td></tr></table>

<!-- page: 31 -->

<table><tr><td>Nr.</td><td>Aufruf</td><td>Beschreibung</td></tr><tr><td>24.</td><td>ArchiveSubmissionRequest(D&#x27;)</td><td>Das lokale Up-/Download-Modul ruft die ArchiveSubmission-Funktion an der TR-S.2 Schnittstelle vom lokalen ECM/Langzeitspeicher auf und übergibt das Klartextdokument D&#x27;.</td></tr><tr><td>25.</td><td>Speichern(D&#x27;) → DLRef&#x27;</td><td>Der lokale ECM/Langzeitspeicher erzeugt eine Referenz DLRef&#x27; für das lokal gespeicherte Klartextdokument D&#x27; und legt dieses unter DLRef&#x27; Referenz ab.</td></tr><tr><td>26.</td><td>Return(DLRef&#x27;)</td><td>Die erzeugte Referenz (DLRef&#x27;) auf das lokal abgelegte Klartextdokument D&#x27; wurde an das lokale Up-/Download-Modul zurückgegeben.</td></tr><tr><td>27.</td><td>Return(DLRef&#x27;)</td><td>Das lokale Up-/Download-Modul gibt die Referenz DLRef&#x27; auf das lokal abgelegt Klartextdokument D&#x27; an die Applikation zurück.</td></tr><tr><td>28.</td><td>ArchiveRetrivalRequest(AOID)</td><td>Der XML-Adapter ruf die ArchiveRetrival-Funktion an der TR-S.4-Schnittstelle des zentralen ArchiSafe-Moduls auf und übergibt die AOID.</td></tr><tr><td>29.</td><td>ArchiveRetrivalRequest(AOID)</td><td>Das zentrale ArchiSafe-Modul ruft die ArchiveRetrival-Funktion an der TR-S.5-Schnittstelle des zentralen ECM/Langzeitspeichers auf und übergibt die AOID.</td></tr><tr><td>30.</td><td>ObtainLXAIP(AOID) → LXAIP++</td><td>Der zentrale ECM/Langzeitspeicher ermittelt das zur AOID zugehörige D-AIP LXAIP++ in der Version V001.</td></tr><tr><td>31.</td><td>Return(LXAIP++)</td><td>Der zentrale ECM/Langzeitspeicher liefert das im 30. Schritt ermittelte LXAIP++ an das zentrale ArchiSafe-Modul zurück.</td></tr><tr><td>32.</td><td>Return(LXAIP++)</td><td>Das zentrale ArchiSafe-Modul liefert das LXAIP++ an den XML-Adapter zurück.</td></tr><tr><td>33.</td><td>BaueDLXAIP(Denc&#x27;, DLRef&#x27;, ReAOID&#x27;, LXAIP++) → DLXAIP&#x27;</td><td>-Der XML-Adapter erstellt basierend auf LXAIP++ ein DLXAIP&#x27; für die Version V002 und legt darin folgende Objekte ab:• Denc&#x27; - verschlüsseltes Klartextdokument D&#x27;,• DLRef&#x27; - lokale Referenz auf Klartextdokument D&#x27;,• ReAOID&#x27; - Referenz auf die zugehörige Z-AIP.</td></tr><tr><td>34.</td><td>ArchiveUpdateRequest(DLXAIP&#x27;)</td><td>Der XML-Adapter ruft die ArchiveUpdate-Funktion an der TR-S.4-Schnittstelle des zentralen ArchiSafe-Moduls auf und übergibt das im Schritt 33 erstellte DLXAIP&#x27;.</td></tr><tr><td>35.</td><td>VerifyRequest(DLRef&#x27;)</td><td>Das zentrale ArchiSafe-Modul ermittelt, dass es sich u.a. um eine lokal auflösbare Referenz (DLRef&#x27;) handelt, ruft die Verify-Funktion an der TR-S.1 Schnittstelle des zentralen Krypto Moduls auf und übergibt DLRef&#x27;.</td></tr></table>

<!-- page: 32 -->

<table><tr><td>Nr.</td><td>Aufruf</td><td>Beschreibung</td></tr><tr><td>36.</td><td>VerifyRequest(DLRef&#x27;)</td><td>Das zentrale Krypto-Modul ruft die Verify-Funktion an der TR-S.1&#x27;-Schnittstelle des lokalen Krypto-Moduls auf und übergibt die Referenz auf das lokal gespeicherte Klartextdokument (DLRef&#x27;).</td></tr><tr><td>37.</td><td>ArchiveRetrievalRequest(DLRef&#x27;)</td><td>Das lokale Krypto-Modul ruft die ArchiveRetrieval-Funktion an der TR-S.5&#x27;-Schnittstelle des lokalen ECM/Langzeitspeicher-Moduls auf und übergibt die lokale Referenz auf das Klartextdokument, DLRef&#x27;.</td></tr><tr><td>38.</td><td>Return(D&#x27;)</td><td>Das lokale ECM/Langzeitspeicher-Modul ermittelt das zu der lokalen Referenz DLRef&#x27; zugehörige Klartextdokument D&#x27; und liefert dieses an das lokale Krypto-Modul zurück.</td></tr><tr><td>39.</td><td>VerifyRequest(D&#x27;) → VR(D&#x27;)</td><td>Das lokale Krypto-Modul verifiziert die Signaturen/Siegl/Zeitstempel, die auf dem Klartextdokument D&#x27; eingebracht worden sind und liefert das Verifikationsprotokoll VR(D&#x27;).</td></tr><tr><td>40.</td><td>HoleOCSP(DSigCert&#x27;)</td><td>Das lokale Krypto-Modul ermittelt während der Verifikation der kryptographischen Artefakte, die an das Dokument D&#x27; angebracht worden sind, die Sperrstatus der relevanten Zertifikate, indem die korrespondierende Schnittstelle (OCSP) des VDA angesprochen wird.</td></tr><tr><td>41.</td><td>Return(OCSP(DSigCert&#x27;))</td><td>Der VDA liefert die entsprechend Status zu den angefragten Zertifikaten zurück (OCSP(DSigCert&#x27;) etc.).</td></tr><tr><td>42.</td><td>Return(VR(D&#x27;))</td><td>Das lokale Krypto-Modul liefert an das zentrale Krypto-Modul das Verifikationsprotokoll VR(D&#x27;) über die Validierung des Klartextdokument D&#x27; inkl. der darin enthaltenen kryptographischen Artefakte zurück.</td></tr><tr><td>43.</td><td>Return(VR(D&#x27;))</td><td>Das zentrale Krypto-Modul liefert das Verifikationsprotokoll VR(D&#x27;) an das zentrale ArchiSafe-Modul zurück.</td></tr><tr><td>44.</td><td>Einbetten(VR(D&#x27;),DLXAIP&#x27;) → DLXAIP+&#x27;</td><td>Das zentrale ArchiSafe-Modul bettet das erhaltene Verifikationsprotokoll in das vorhandenen LXAIP&#x27; ein. Das Ergebnis ist LXAIP+&#x27;.</td></tr><tr><td>45.</td><td>ArchiveUpdateRequest(DLXAIP+&#x27;)</td><td>Das zentrale ArchiSafe-Modul ruft die ArchiveUpdate-Funktion an der TR-S.6-Schnittstelle des zentralen ArchiSig-Moduls auf und übergibt das im Schritt 44 erzeugte LXAIP+&#x27;.</td></tr><tr><td>46.</td><td>ArchiveRetrievalRequest(AOID, all)</td><td>Das zentrale ArchiSig-Modul ruft ArchiveRetrieval-Funktion an der TR-S.2-Schnittstelle des zentralen ECM/Langzeitspeichers auf und übergibt die AOID, sowie Flag „all“, um alle Versionen des D-AIP zu ermitteln.</td></tr></table>

<!-- page: 33 -->

<table><tr><td>Nr.</td><td>Aufruf</td><td>Beschreibung</td></tr><tr><td>47.</td><td>Return(LXAIP++)</td><td>Der zentrale ECM/Langzeitspeicher ermittelt und liefert das LXAIP++ an das zentrale ArchiSig-Modul zurück.</td></tr><tr><td>48.</td><td>Einbetten(DLXAIP+&#x27;,LXAIP++) → LXAIP++&#x27;</td><td>Das zentrale ArchiSig-Modul integriert die im DLXAIP+&#x27; vorhandene Version V002 in das vorliegende LXAIP++. Es entsteht LXAIP++&#x27;.</td></tr><tr><td>49.</td><td>KanonisiereLXAIP(LXAIP+&#x27;): K(LXAIP++)</td><td>Das zentrale ArchiSig-Modul kanonisiert das LXAIP++&#x27;. Es entsteht ein K (LXAIP++&#x27;).</td></tr><tr><td>50.</td><td>HashRequest(Denc&#x27;)</td><td>Das zentrale ArchiSig-Modul ruft die Hash-Funktion an der TR-S.3-Schnittstelle des zentralen Krypto-Moduls auf und übergibt das verschlüsselte Dokument Denc&#x27;.</td></tr><tr><td>51.</td><td>Return(H(Denc&#x27;))</td><td>Das zentrale Krypto-Modul liefert den Hashwert H (Denc&#x27;) über das verschlüsselte Element Denc&#x27; zurück.</td></tr><tr><td>52.</td><td>HashRequest(VR(D&#x27;))</td><td>Das zentrale ArchiSig-Modul ruft die Hash-Funktion an der TR-S.3-Schnittstelle des zentralen Krypto-Moduls auf und übergibt das Verifikationsprotokoll VR (D&#x27;) über das Klardokument D&#x27;.</td></tr><tr><td>53.</td><td>Return(H(VR(D&#x27;)))</td><td>Das zentrale Krypto-Modul liefert den Hashwert über das Verifikationsprotokoll vom Klartextdokument D&#x27;, H (R (D&#x27;)), zurück.</td></tr><tr><td>54.</td><td>HashRequest(ReAOID&#x27;)</td><td>Das zentrale ArchiSig-Modul ruft die Hash-Funktion an der TR-S.3-Schnittstelle des zentralen Krypto-Moduls auf und übergibt die ReAOID&#x27;, vom zuvor abgelegten ReXAIP&#x27;, das die Zugriffsberechtigung auf die verschlüsselten Inhalte hält.</td></tr><tr><td>55.</td><td>Return(H(ReAOID&#x27;))</td><td>Das zentrale Krypto-Modul liefert den Hashwert H (ReAOID&#x27;) über die ReAOID&#x27;, vom zuvor abgelegten ReXAIP&#x27;, welches die Zugriffsberechtigung auf die verschlüsselten Inhalte hält.</td></tr><tr><td>56.</td><td>HashRequest(DLRef&#x27;)</td><td>Das zentrale ArchiSig-Modul ruft die Hash-Funktion an der TR-S.3-Schnittstelle des zentralen Krypto-Moduls auf und übergibt die Referenz, DLRef&#x27;, auf das zuvor lokal abgelegte Klartextdokument D&#x27;.</td></tr><tr><td>57.</td><td>HashRequest(DLRef&#x27;)</td><td>Das zentrale Krypto-Modul ruft die Hash-Funktion an der TR-S.3&#x27; Schnittstelle des lokalen Krypto-Moduls auf und übergibt die Referenz, DLRef&#x27;, auf das zuvor lokal abgelegte KlartextdokUMENT D&#x27;.</td></tr><tr><td>58.</td><td>ArchiveRetrievalRequest(DLRef&#x27;)</td><td>Das lokale Krypto-Modul ruft die ArchiveRetrieval-Funktion an der TR-S.5&#x27;-Schnittstelle des lokalen ECM/Langzeitspeichers auf und übergibt die Referenz, DLRef&#x27;, auf das zuvor lokal abgelegte Klartextdokument D&#x27;.</td></tr></table>

<!-- page: 34 -->

<table><tr><td>Nr.</td><td>Aufruf</td><td>Beschreibung</td></tr><tr><td>59.</td><td>Return(D&#x27;)</td><td>Der lokale ECM/Langzeitspeicher liefert das Klartextdokument D&#x27; an das lokale Krypto-Modul zurück.</td></tr><tr><td>60.</td><td>HashRequest(D&#x27;) → H(D&#x27;)</td><td>Das lokale Krypto-Modul ruft die eigene Hash-Funktion auf und berechnet den Hashwert H(D&#x27;) über das Klartextdokument D&#x27;.</td></tr><tr><td>61.</td><td>Return(H(D&#x27;))</td><td>Das lokale Krypto-Modul liefert den Hashwert H(D&#x27;) an das zentrale Krypto-Modul der zentralen Middleware zurück.</td></tr><tr><td>62.</td><td>Return(H(D&#x27;))</td><td>Das zentrale Krypto-Modul liefert den Hashwert H(D&#x27;) an das zentrale ArchiSig-Modul zurück.</td></tr><tr><td>63.</td><td>Speichern(AOID, H(Denc&#x27;),H(D&#x27;), H(VR(D&#x27;), H(ReAOID&#x27;))</td><td>Das zentrale ArchiSig-Modul speichert die AOID, H(Denc&#x27;), H(D&#x27;), H(VR(D&#x27;)), H(ReAOID&#x27;) in internen Datenstrukturen und aktualisiert den Hashbaum.</td></tr><tr><td>64.</td><td>ArchiveUpdateRequest(DLXAI P++&#x27;)</td><td>Das zentrale ArchiSig-Modul ruf die ArchiveUpdate-Funktion an der TR-S.2-Schnittstelle des zentralen ECM/Langzeitspeichers auf, um die DLXAIP++&#x27; im Speicher persistent abzulegen.</td></tr><tr><td>65.</td><td>Speichern(DLXAI P++&#x27;) → V002</td><td>Der zentrale ECM-Langzeitspeicher speichert DLXAIP++&#x27; und liefert die neue Version V002 als Bestätigung.</td></tr><tr><td>66.</td><td>Return(V002)</td><td>Der zentrale ECM/Langzeitspeicher liefert die V002 als Bestätigung der erfolgreichen Speicherung des korrespondierenden DLXAIP++&#x27; an das zentrale ArchiSig-Modul zurück.</td></tr><tr><td>67.</td><td>Return(V002)</td><td>Das zentrale ArchiSig-Modul liefert die V002 als Bestätigung der erfolgreichen Verarbeitung des korrespondierenden DLXAIP++&#x27; an das zentrale ArchiSafe-Modul zurück.</td></tr><tr><td>68.</td><td>Return(V002)</td><td>Das zentrale ArchiSafe-Modul liefert die V002 an den XML-Adapter zurück, als Bestätigung der erfolgreichen Ablage vom DLXAIP++&#x27; in der zentralen Middleware .</td></tr><tr><td>69.</td><td>Return(AOID, V002)</td><td>Der XML-Adapter liefert die AOID und V002 an die Applikation zurück.</td></tr><tr><td>70.</td><td>Return(AOID, V002)</td><td>Die Applikation liefert die AOID und V002 an den Nutzer zurück.</td></tr></table>

Tabelle 4: Änderung der bewahrten Daten – Beschreibung zur Abbildung 10

## 3.4.4 Rückgabe der technischen Beweisdaten

Die technischen Beweisdaten werden unter Verwendung des Standardprozesses der zentralen TR-ESOR-Middleware ermittelt (vgl. [TR-ESOR], Kap. 7.5.4). Es müssen dabei folgende Evidence Records abgerufen werden:

- Der zu dem D-AIP zugehörige Evidence Record, vgl. hierzu das D-AIP mit der AOID AOID-DOK-001 in der Abbildung 7,

<!-- page: 35 -->

- Die zu den allen Z-AIPs zugehörigen Evidence Records, die aus dem führenden D-AIP referenziert werden, vgl. hierzu die beiden Z-AIPs mit den AOIDs AOID-RI-100 und AOID-RI-102 in der Abbildung 7.

Bezogen auf die oben zitierte Abbildung 7 müssen alle drei Evidence Records abgerufen werden, damit die gesamte Konstellation D-AIP und zugehörige Z-AIPs verifiziert werden können:

• ER-AOID-DOK-001 – schützt das D-AIP, mit der AOID: AOID-DOK-001,

• ER-AOID-RI-100 – schützt das Z-AIP mit der AOID: AOID-RI-100,

• ER-AOID-RI-102 – schützt das Z-AIP, mit der AOID: AOID-RI-102.

Bezogen auf den Ablauf aus der Abbildung 8 sind das zwei Evidence Records:

• ER-V1-LXAIP++ - schützt das initiale (die Version V001) LXAIP++ (D-AIP),

• ER-V1-ReXAIP+ - schützt das initiale (die Version V001) ReXAIP (Z-AIP).

## 3.4.5 Prüfen der beweisrelevanten Daten und technischen Beweisdaten

Da für die Prüfung der technischen Beweisdaten auch die Hashwerte für die Klartextdokumente berechnet werden müssen, muss bei der Verwendung der Verify- bzw. ValidateEvidence-Funktion an der TR-S.4, bzw. TR-S.512-Schnittstelle der zentralen Middleware der in der Abbildung 11 dargestellte Ablauf angewandt werden.

![Figure](images/image_000011_b82acf76379c9028.png)

Die nachfolgende Tabelle 5 beschreibt die einzelnen Schritte, dargestellt in der Abbildung 11.

<!-- page: 36 -->

<table><tr><td>Nr.</td><td>Aufruf</td><td>Beschreibung</td></tr><tr><td>1.</td><td>Verify(AOID)</td><td>Der Nutzer initiiert an der Applikation-Schnittstelle eine Prüfung der letzten Version eines D-AIP, die mit der Hilfe einer AOID AOID referenziert wird.</td></tr><tr><td>2.</td><td>Verify(AOID)</td><td>Die Applikation leitet diesen Aufruf an den XML-Adapter transparent weiter.</td></tr><tr><td>3.</td><td>ArchiveRetrievalRequest(AOID)</td><td>Der XML-Adapter ruft die ArchiveRetrieval-Funktion an der TR-S.4-Schnittstelle des zentralen ArchiSafe-Moduls auf und übergibt die AOID.</td></tr><tr><td>4.</td><td>ArchiveRetrievalRequest(AOID)</td><td>Das zentrale ArchiSafe-Modul ruft die ArchiveRetrieval-Funktion an der TR-S.5-Schnittstelle des zentralen ECM/Langzeitspeichers auf und übergibt die AOID.</td></tr><tr><td>5.</td><td>ObtainLXAIP(AOID) → LXAIP++</td><td>Der zentrale ECM/Langzeitspeicher ermittelt im Speicher das zur AOID zugehörende D-AIP, nämlich LXAIP++.</td></tr><tr><td>6.</td><td>Return(LXAIP++)</td><td>Der zentrale ECM/Langzeitspeicher liefert das LXAIP++ an das zentrale ArchiSafe-Modul zurück.</td></tr><tr><td>7.</td><td>Return(LXAIP++)</td><td>Das zentrale ArchiSafe-Modul liefert das LXAIP++ an den XML-Adapter zurück.</td></tr><tr><td>8.</td><td>GetRecipientInfosRef(LXAIP++) → ReAOID</td><td>Der XML-Adapter ermittelt die Referenzen auf zugehörige Z-AIPs aus dem LXAIP++. In diesem Fall wird einzelne Referenz ermittelt: ReAOID.</td></tr><tr><td>9.</td><td>ArchiveRetrievalRequest(ReAOID)</td><td>Der XML-Adapter ruft die ArchiveRetrieval-Funktion an der TR-S.4-Schnittstelle des zentralen ArchiSafe-Moduls auf und übergibt die ReAOID.</td></tr><tr><td>10.</td><td>ArchiveRetrievalRequest(ReAOID)</td><td>Das zentrale ArchiSafe-Modul ruft die ArchiveRetrieval-Funktion an der TR-S.5-Schnittstelle des zentralen ECM/Langzeitspeichers auf und übergibt die ReAOID.</td></tr><tr><td>11.</td><td>ObtainLXAIP(ReAOID) → ReXAIP+</td><td>Der zentrale ECM/Langzeitspeicher ermittelt im Speicher das zur ReAOID zugehörende D-AIP, nämlich ReXAIP+.</td></tr><tr><td>12.</td><td>Return(ReXAIP+)</td><td>Der zentrale ECM/Langzeitspeicher liefert das ReXAIP+ an das zentrale ArchiSafe-Modul zurück.</td></tr><tr><td>13.</td><td>Return(ReXAIP+)</td><td>Das zentrale ArchiSafe-Modul liefert das ReXAIP+ an den XML-Adapter zurück.</td></tr><tr><td>14.</td><td>ArchiveEvidenceRequest(AOID)</td><td>Der XML-Adapter ruft die ArchiveEvidence-Funktion an der TR-S.4-Schnittstelle des zentralen ArchiSafe-Moduls auf und übergibt die AOID.</td></tr><tr><td>15.</td><td>ArchiveEvidenceRequest(AOID)</td><td>Das zentrale ArchiSafe-Modul ruft die ArchiveEvidence-Funktion an der TR-S.6-Schnittstelle des zentralen ArchiSig-Moduls auf und übergibt die AOID.</td></tr></table>

<!-- page: 37 -->

<table><tr><td>Nr.</td><td>Aufruf</td><td>Beschreibung</td></tr><tr><td>16.</td><td>ObtainER(AOID) → ER-V1-LXAIP++</td><td>Das zentrale ArchiSig-Modul ermittelt den zur AOID gehörenden Evidence Record, ER-V1-LXAIP++. Der Evidence Record schützt die letzte Version V001 des LXAIP++</td></tr><tr><td>17.</td><td>Return(ER-V1-LXAIP++)</td><td>Das zentrale ArchiSig-Modul liefert den ermittelten Evidence Record ER-V1-LXAIP++ an das zentrale ArchiSafe-Modul zurück.</td></tr><tr><td>18.</td><td>Return(ER-V1-LXAIP++)</td><td>Das zentrale ArchiSafe-Modul liefert den Evidence Record ER-V1-LXAIP++ an den XML-Adapter zurück.</td></tr><tr><td>19.</td><td>ArchiveEvidenceRequest(ReAOID)</td><td>Der XML-Adapter ruft die ArchiveEvidence-Funktion an der TR-S.4-Schnittselle des zentralen ArchiSafe-Moduls auf und übergibt die ReAOID.</td></tr><tr><td>20.</td><td>ArchiveEvidenceRequest(ReAOID)</td><td>Das zentrale ArchiSafe-Modul ruft die ArchiveEvidence-Funktion an der TR-S.6-Schnittstelle des zentralen ArchiSig-Moduls auf und übergibt die ReAOID.</td></tr><tr><td>21.</td><td>ObtainER(ReAOID) → ER-V1-ReXAIP+</td><td>Das zentrale ArchiSig-Modul ermittelt den zur ReAOID gehörenden Evidence Record, ER-V1-ReXAIP+. Der Evidence Record schützt die letzte Version V001 des ReXAIP+</td></tr><tr><td>22.</td><td>Return(ER-V1-ReXAIP+)</td><td>Das zentrale ArchiSig-Modul liefert den ermittelten Evidence Record ER-V1-ReXAIP+ an das zentrale ArchiSafe-Modul zurück.</td></tr><tr><td>23.</td><td>Return(ER-V1-ReXAIP+)</td><td>Das zentrale ArchiSafe-Modul liefert den Evidence Record ER-V1-ReXAIP+ an den XML-Adapter zurück.</td></tr><tr><td>24.</td><td>VerifyRequest(ReXAIP+, ER-V1-ReXAIP+)</td><td>Der XML-Adapter ruft die Verify-Funktion an der TR-S.4-Schnittstelle des zentralen ArchiSafe-Moduls auf und übergibt das im Schritt 13 ermittelte ReXAIP+ zusammen mit dem im Schritt 23 ermittelten ER-V1-ReXAIP+.</td></tr><tr><td>25.</td><td>VerifyRequest(ReXAIP+, ER-V1-ReXAIP+)</td><td>Das zentrale ArchiSafe-Modul ruft die Verify-Funktion an der TR-S.1-Schnittstelle des zentralen Krypto-Moduls auf und übergibt das ReXAIP+ mit den zugehörigen Evidence Record ER-V1-ReXAIP+.</td></tr><tr><td>26.</td><td>KanonisiereLXAIP(ReXAIP+) → K(ReXAIP+)</td><td>Das zentrale Krypto-Modul kanonisiert das ReXAIP+, es entsteht ein K(ReXAIP+).</td></tr><tr><td>27.</td><td>ExtractRecipientInfos(K(ReXAIP+)) → RecipientInfos</td><td>Das zentrale Krypto-Modul extrahiert das RecipientInfos-Element aus dem K(ReXAIP+).</td></tr><tr><td>28.</td><td>HashRequest(RecipientInfos) → H(RecipientInfos)</td><td>Das zentrale Krypto-Modul berechnet den Hashwert über das in Schritt 27 extrahierte RecipientInfos-Element: H(RecipientInfos).</td></tr></table>

<!-- page: 38 -->

<table><tr><td>Nr.</td><td>Aufruf</td><td>Beschreibung</td></tr><tr><td>29.</td><td>VerifyDigests(H(RecipientInfos), ER-V1-ReXAIP+) → OK</td><td>Das zentrale Krypto-Modul verifiziert den in Schritt 28 berechneten Hashwert H (RecipientInfos) gegenüber dem übergebenen Evidence Record ER-V1-ReXAIP+. Es wird die mathematische Korrektheit des Hashbaumes geprüft. Das Prüfergebnis ist positiv.</td></tr><tr><td>30.</td><td>VerifyTSP(ER-V1-ReXAIP+) → OK</td><td>Das zentrale Krypto-Modul verifiziert den Zeitstempel des Evidence Records ER-V1-ReXAIP+, inkl. Prüfung der Zertifikatskette bis zum Vertrauensanker14. Das Prüfergebnis ist positiv.</td></tr><tr><td>31.</td><td>Return(OK)</td><td>Da die beiden Prüfergebnisse aus den Schritten 29 und 30 positiv ausgefallen sind, liefert das zentrale Krypto-Modul ein positives Prüfergebnis an das zentrale ArchiSafe-Modul zurück.</td></tr><tr><td>32.</td><td>Return(OK)</td><td>Das zentrale ArchiSafe-Modul liefert das positive Prüfergebnis an den XML-Adapter zurück. Die Unversehrtheit des Z-AIP ReXAIP+ wurde bestätigt.</td></tr><tr><td>33.</td><td>VerifyRequest(LXAIP++, ER-V1-LXAIP++)</td><td>Der XML-Adapter ruft die Verify-Funktion an der TR-S.4-Schnittstelle des zentralen ArchiSafe-Moduls auf und übergibt das in Schritt 7 ermittelte LXAIP++ zusammen mit dem in Schritt 18 ermittelten ER-V1-LXAIP++.</td></tr><tr><td>34.</td><td>VerifyRequest(LXAIP++, ER-V1-LXAIP++)</td><td>Das zentrale ArchiSafe-Modul ruft die Verify-Funktion an der TR-S.1-Schnittstelle des zentralen Krypto-Moduls auf und übergibt das LXAIP++ mit dem zugehörigen Evidence Record ER-V1-LXAIP++.</td></tr><tr><td>35.</td><td>KanonisiereLXAIP(LXAIP++) → K(LXAIP++)</td><td>Das zentrale Krypto-Modul kanonisiert das LXAIP++, es entsteht ein K (LXAIP++).</td></tr><tr><td>36.</td><td>ExtractHashedObjects(K(LXAIP+)) → (Denc, VR(D), ReAOID, DLRef)</td><td>Das zentrale Krypto-Modul extrahiert die durch die ProtectedObjectPointer-Elemente referenzierten Objekte aus dem K (LXAIP++). Es werden folgende Elemente extrahiert:• Denc – das verschlüsselte Klartextdokument D,• VR(D) – Prüfbericht zu den im Klartextdokument D enthaltenen Signaturen,• ReAOID – Referenz auf die zugehörige Z-AIPs,• DLRef – Referenz auf das lokal gespeicherte Klartextdokument D.</td></tr><tr><td>37.</td><td>HashRequest(Denc) → H(Denc)</td><td>Das zentrale Krypto-Modul berechnet den Hashwert über das in Schritt 36 extrahierte Objekt Denc: H (Denc).</td></tr><tr><td>38.</td><td>HashRequest(VR(D)) → H(VR(D))</td><td>Das zentrale Krypto-Modul berechnet den Hashwert über das in Schritt 36 extrahierte Objekt VR (D): H (VR (D)).</td></tr></table>

$ ^{14} $  Die Prüfung der Kette kann innerhalb der Middleware durch eine Verifikationskomponente erfolgen, oder an ein Verifikationsdienst (VDA) delegiert werden.

<!-- page: 39 -->

<table><tr><td>Nr.</td><td>Aufruf</td><td>Beschreibung</td></tr><tr><td>39.</td><td>HashRequest(ReAOID) → H(ReAOID)</td><td>Das zentrale Krypto-Modul berechnet den Hashwert über das in Schritt 36 extrahierte Objekt ReAOID: H (ReAOID).</td></tr><tr><td>40.</td><td>HashRequest(DLRef)</td><td>Das zentrale Krypto-Modul ruft die Hash-Funktion an der TR-S.3&#x27;-Schnittstelle des lokalen Krypto-Moduls auf und übergibt die Referenz DLRef auf das lokal gespeicherte Klartextdokument D. Der benötigte Hashwert über das Klartextdokument D muss lokal berechnet werden.</td></tr><tr><td>41.</td><td>ArchiveRetrievalRequest(DLRef)</td><td>Das lokale Krypto-Modul ruft die ArchiveRetrieval-Funktion an der TR-S.5&#x27;-Schnittstelle des lokalen ECM/Langzeitspeichers auf, um das durch die DLRef referenzierte Klartextdokument D zu ermitteln.</td></tr><tr><td>42.</td><td>Return(D)</td><td>Das lokale ECM/Langzeitspeicher liefert das angefragte Klartextdokument D an das lokale Krypto-Modul zurück.</td></tr><tr><td>43.</td><td>HashRequest(D) → H(D)</td><td>Das lokale Krypto-Modul berechnet den Hashwert über das in Schritt 42 ermittelte Klartextdokument D, H(D).</td></tr><tr><td>44.</td><td>Return(H(D))</td><td>Das lokale Krypto-Modul liefert den in Schritt 43 berechneten Hashwert H(D) an das zentrale Krypto-Modul zurück.</td></tr><tr><td>45.</td><td>VerifyDigests(H(Denc), H(D), H(VR(D)), H(ReAOID), ER-V1-LXAIP++) → OK</td><td>Das zentrale Krypto-Modul verifiziert die in den Schritten 37, 38, 39 und 43 berechneten Hashwerte H(Denc), H(VR(D), H(ReAOID), H(D) gegenüber den übergebenen Evidence Record ER-V1-LXAIP++. Es wird die mathematische Korrektheit des Hashbaumes geprüft. Das Prüfergebnis ist positiv.</td></tr><tr><td>46.</td><td>VerifyTSP(ER-V1-LXAIP++) → OK</td><td>Das zentrale Krypto-Modul verifiziert den Zeitstempel des Evidence Records ER-V1-LXAIP++, inkl. Prüfung der Zertifikatskette bis zum Vertrauensanker14. Das Prüfergebnis ist positiv.</td></tr><tr><td>47.</td><td>Return(OK)</td><td>Da die beiden Prüfergebnisse aus den Schritten 45 und 46 positiv ausgefallen sind, liefert das zentrale Krypto-Modul ein positives Prüfgesamtergebnis an das zentrale ArchiSafe-Modul zurück.</td></tr><tr><td>48.</td><td>Return(OK)</td><td>Das zentrale ArchiSafe-Modul liefert das positive Prüfergebnis an den XML-Adapter zurück. Die Unversehrtheit des D-AIP LXAIP++ wurde bestätigt.</td></tr><tr><td>49.</td><td>Return(OK)</td><td>Da die Unversehrtheit sowohl des D-AIP (Schritt 48) als auch des zugehörigen Z-AIP (Schritt 32) bestätigt worden sind, liefert der XML-Adapter ein positives Prüfergebnis der Verifikation an die Applikation zurück.</td></tr></table>

<!-- page: 40 -->

<table><tr><td>Nr.</td><td>Aufruf</td><td>Beschreibung</td></tr><tr><td>50.</td><td>Return(OK)</td><td>Die Applikation leitet das positive Prüfergebnis an den Nutzer weiter.</td></tr></table>

Tabelle 5: Verifikation der Beweisdaten – Beschreibung zur Abbildung 11.

Grundsätzlich kann die Unversehrtheit der einzelnen Klartextdokumente auch lokal erfolgen. Für diesen Grund muss der zum korrespondierenden D-AIP zugehörende Evidence Record aus der zentralen Middleware abgerufen werden (siehe dazu Kap. 3.4.4) und zur Prüfung des besagten Klartextdokuments mit Hilfe eines lokalen verfügbaren Verifikationswerkzeugs (z.B. BSI-ErVerifyTool) herangezogen werden. Bezogen auf die TR-S.4-Schnittstelle und den Beispielablauf aus der Abbildung 8 ergibt das die folgenden Schritte (Klartextdokument D liegt bereits lokal vor):

- ArchiveEvidence (AOID, V001) → ER-V1-LXAIP++,

- Verify(D, ER-V1-LXAIP++) → ResultMajor: OK.

## 3.4.6 Vernichten von Archivinformationspaketen, inkl. Daten

Da die relevanten Daten verteilt gespeichert werden (sowohl in lokalen als auch in zentralen ECM/Langzeitspeichern) muss die führende Applikation die entsprechende Logik umsetzen, um die AIPs inkl. zugehörigen Daten restlos zu vernichten.

A.15 Um die lokal aufbewahrten Klartextdokumente löschen zu können muss die Schnittstelle des lokalen Up/Download-Moduls um eine Delete-Funktion erweitert werden (vgl. hierzu Kap. 3.5.2) $ ^{15} $ .

![Figure](images/image_000012_79b378bdb5492eb7.png)

Die nachfolgende Tabelle 6 beschreibt die einzelnen Schritte, dargestellt in der Abbildung 12.

$ ^{15} $  Ein direkter Zugriff auf den lokalen ECM/Langzeitspeicher ist zwar gegeben, es ist aber ausschließlich ein lesender Zugriff gestattet (vgl. Abbildung 1 und Abbildung 2)

<!-- page: 41 -->

<table><tr><td>Nr.</td><td>Aufruf</td><td>Beschreibung</td></tr><tr><td>1.</td><td>Vernichten(AOID)</td><td>Nutzer initiiert das Vernichten eines D-AIP mit der AOID, AOID in der Applikation Diese Operation impliziert die Vernichtung aller zugehörigen Z-AIPs sowie aller lokal gespeicherten Klartextdokumente. Die Gesamtoperation muss durch die Applikation bzw. XML-Adapter (als deren Teil) orchestriert werden.</td></tr><tr><td>2.</td><td>Vernichten(AOID)</td><td>Die Applikation ruft die Vernichten-Funktion an der Schnittstelle zum XML-Adapter auf und übergibt die AOID.</td></tr><tr><td>3.</td><td>ArchiveRetrievalRequest(AOID)</td><td>Der XML-Adapter ruft die ArchiveRetrieval-Funktion an der TR-S.4-Schnittstelle des zentralen ArchiSafe-Moduls auf und übergibt die AOID.</td></tr><tr><td>4.</td><td>ArchiveRetrievalRequest(AOID)</td><td>Das zentrale ArchiSafe-Modul ruft die ArchiveRetrieval-Funktion an der TR-S.5-Schnittstelle des zentralen ECM/Langzeitspeichers auf und übergibt die AOID.</td></tr><tr><td>5.</td><td>ObtainLXAIP(AOID) → LXAIP++&#x27;</td><td>Der zentrale ECM/Langzeitspeicher ermittelt die zugehörige LXAIP++&#x27;, das die Versionen V001 und V002 beinhaltet.</td></tr><tr><td>6.</td><td>Return(LXAIP++)</td><td>Der zentrale ECM/Langzeitspeicher gibt das ermittelte LXAIP++&#x27; an das zentrale ArchiSafe-Modul zurück.</td></tr><tr><td>7.</td><td>Return(LXAIP++)</td><td>Das zentrale ArchiSafe-Modul gibt das ermittelte LXAIP++&#x27; an den XML-Adapter zurück.</td></tr><tr><td>8.</td><td>GetRecipientInfosRef(LXAIP++) -&gt; ReAOID, ReAOID&#x27;</td><td>Der XML-Adapter ermittelt aus dem LXAIP++&#x27; die Referenzen auf die zugehörigen Z-AIPs. Für jede enthaltende Version wird eine Referenz ermittelt: ReAOID und ReAOID&#x27;.</td></tr><tr><td>9.</td><td>ArchiveRetrievalRequest(ReAOID)</td><td>Der XML-Adapter ruft die ArchiveRetrieval-Funktion an der TR-S.4-Schnittstelle des zentralen ArchiSafe-Moduls auf und übergibt die ReAOID.</td></tr><tr><td>10.</td><td>ArchiveRetrievalRequest(ReAOID)</td><td>Das zentrale ArchiSafe-Modul ruft die ArchiveRetrieval-Funktion an der TR-S.5-Schnittstelle des zentralen ECM/Langzeitspeicher auf und übergibt die ReAOID.</td></tr><tr><td>11.</td><td>ObtainLXAIP(ReAOID) → ReXAIP+</td><td>Der zentrale ECM/Langzeitspeicher ermittelt die zugehörige ReXAIP+.</td></tr><tr><td>12.</td><td>Return(ReXAIP+)</td><td>Der zentrale ECM/Langzeitspeicher gibt das ermittelte ReXAIP+ an das lokale ArchiSafe-Modul zurück.</td></tr><tr><td>13.</td><td>Return(ReXAIP+)</td><td>Das zentrale ArchiSafe-Modul gibt das ermittelte ReXAIP+ an den XML-Adapter zurück.</td></tr><tr><td>14.</td><td>ArchiveRetrievalRequest(ReAOID&#x27;)</td><td>Der XML-Adapter ruft die ArchiveRetrieval-Funktion an der TR-S.4-Schnittstelle des zentralen ArchiSafe-Moduls auf und übergibt die ReAOID&#x27;.</td></tr></table>

<!-- page: 42 -->

<table><tr><td>Nr.</td><td>Aufruf</td><td>Beschreibung</td></tr><tr><td>15.</td><td>ArchiveRetrievalRequest(ReAOID)\( ^{4} \)</td><td>Das zentrale ArchiSafe-Modul ruft die ArchiveRetrieval-Funktion an der TR-S.5-Schnittstelle des zentralen ECM/Langzeitspeichers auf und übergibt die ReAOID\( ^{4} \).</td></tr><tr><td>16.</td><td>ObtainLXAIP(ReAOID\( ^{4} \)) → ReXAIP+\( ^{4} \)</td><td>Der zentrale ECM/Langzeitspeicher ermittelt die zugehörige ReXAIP+\( ^{4} \).</td></tr><tr><td>17.</td><td>Return(ReXAIP+\( ^{4} \))</td><td>Der zentrale ECM/Langzeitspeicher gibt das ermittelte ReXAIP+\( ^{4} \) an das zentrale ArchiSafe-Modul zurück.</td></tr><tr><td>18.</td><td>Return(ReXAIP+\( ^{4} \))</td><td>Das zentrale ArchiSafe-Modul gibt das ermittelte ReXAIP+\( ^{4} \) an den XML-Adapter zurück.</td></tr><tr><td>19.</td><td>GetDocReferences(LXAIP++\( ^{4} \)) → DLRef, DLRef\( ^{4} \)</td><td>Der XML-Adapter ermittelt alle in LXAIP++\( ^{4} \) vorkommenden Referenzen auf lokal gespeicherte Klartextdokumente. Das sind DLRef aus der Version V001 und DLRef\( ^{4} \) aus der Version V002.</td></tr><tr><td>20.</td><td>ArchiveDeleteRequest(AOID)</td><td>Der XML-Adapter ruft die ArchiveDelete-Funktion an der TR-S.4-Schnittstelle des zentralen ArchiSafe-Moduls auf und übergibt die AOID.Ab hier wird der Standardablauf angewandt, vgl. [TR-ESOR], Kap. 7.5.5, Schritt 2.</td></tr><tr><td>21.</td><td>Return(OK)</td><td>Das zentrale ArchiSafe-Modul bestätigt die erfolgreiche Löschung des D-AIPs mit der AOID AOID. Es wurden alle Versionen des D-AIPs vernichtet.</td></tr><tr><td>22.</td><td>ArchiveDeletionRequest(ReAOID)</td><td>Der XML-Adapter ruft die ArchiveDeletion-Funktion an der TR-S.4-Schnittstelle des zentralen ArchiSafe-Moduls auf und übergibt die ReAOID.Ab hier wird der Standardablauf angewandt, vgl. [TR-ESOR], Kap. 7.5.5, Schritt 2.</td></tr><tr><td>23.</td><td>Return(OK)</td><td>Das zentrale ArchiSafe-Modul bestätigt die erfolgreiche Löschung des Z-AIP mit der AOID ReAOID.</td></tr><tr><td>24.</td><td>ArchiveDeletionRequest(ReAOID&#x27;)</td><td>Der XML-Adapter ruft die ArchiveDeletion-Funktion an der TR-S.4-Schnittstelle des zentralen ArchiSafe-Moduls auf und übergibt die ReAOID&#x27;.Ab hier wird der Standardablauf angewandt, vgl. [TR-ESOR], Kap. 7.5.5, Schritt 2.</td></tr><tr><td>25.</td><td>Return(OK)</td><td>Das zentrale ArchiSafe-Modul bestätigt die erfolgreiche Löschung des Z-AIP mit der AOID ReAOID.</td></tr><tr><td>26.</td><td>Delete(DLRef)</td><td>Der XML-Adapter ruft die Delete-Funktion des lokalen Up/Download-Moduls auf und übergibt die Referenz DLRef auf ein lokal gespeichertes Klartextdokument D.</td></tr><tr><td>27.</td><td>ArchiveDeletionRequest(DLRef)</td><td>Das lokale Up/Download-Modul ruft die ArchiveDeletion-Funktion an der TR-S.5&#x27;-Schnittstelle des lokalen ECM/Langzeitspeichers auf und übergibt die Referenz DLRef auf ein lokal gespeichertes Klartextdokument D.</td></tr></table>

<!-- page: 43 -->

<table><tr><td>Nr.</td><td>Aufruf</td><td>Beschreibung</td></tr><tr><td>28.</td><td>ResolveReference(DLRef) → D</td><td>Der lokale ECM/Langzeitspeicher löst die Referenz DLRef auf und ermittelt das zugehörige Klartextdokument D im Speicher.</td></tr><tr><td>29.</td><td>Delete(D) → OK</td><td>Der lokale ECM/Langzeitspeicher löscht das Klartextdokument D erfolgreich aus dem Speicher.</td></tr><tr><td>30.</td><td>Return(OK)</td><td>Der lokale ECM/Langzeitspeicher bestätigt gegenüber dem lokalen Up/Download-Modul die erfolgreiche Löschung der referenzierten Klartextdokument D.</td></tr><tr><td>31.</td><td>Return(OK)</td><td>Das lokale Up/Download-Modul bestätigt gegenüber dem XML-Adapter die erfolgreiche Löschung der referenzierten Klartextdokument D.</td></tr><tr><td>32.</td><td>Delete(DLRef)</td><td>Der XML-Adapter ruft die Delete-Funktion des lokalen Up/Download-Moduls auf und übergibt die Referenz DLRef auf ein lokal gespeichertes Klartextdokument D.</td></tr><tr><td>33.</td><td>ArchiveDeletionRequest(DLRef)</td><td>Das lokale Up/Download-Modul ruft die ArchiveDeletion-Funktion an der TR-S.5&#x27;-Schnittstelle des lokalen ECM/Langzeitspeichers auf und übergibt die Referenz DLRef auf ein lokal gespeichertes Klartextdokument D.</td></tr><tr><td>34.</td><td>ResolveReference(DLRef) → D&#x27;</td><td>Der lokale ECM/Langzeitspeicher löst die Referenz DLRef auf und ermittelt das zugehörige Klartextdokument D&#x27; im Speicher.</td></tr><tr><td>,&#x27;35.</td><td>Delete(D&#x27;) → OK</td><td>Der lokale ECM/Langzeitspeicher löscht das Klartextdokument D&#x27; erfolgreich aus dem Speicher.</td></tr><tr><td>36.</td><td>Return(OK)</td><td>Der lokale ECM/Langzeitspeicher bestätigt gegenüber dem lokalen Up/Download-Modul die erfolgreiche Löschung der referenzierten Klartextdokument D&#x27;.</td></tr><tr><td>37.</td><td>Return(OK)</td><td>Das lokale Up/Download-Modul bestätigt gegenüber dem XML-Adapter die erfolgreiche Löschung der referenzierten Klartextdokument D&#x27;.</td></tr><tr><td>38.</td><td>Return(OK)</td><td>Alle AIPs und zugehörige Daten (lokal und zentral) wurden erfolgreich gelöscht. Der XML-Adapter bestätigt gegenüber der Applikation die erfolgreiche Vernichtung der Daten.</td></tr><tr><td>39.</td><td>Return(OK)</td><td>Die Applikation bestätigt dem Nutzer die erfolgreiche Vernichtung der Daten.</td></tr></table>

Tabelle 6: Vernichten der aufbewahrten Daten – Beschreibung zur Abbildung 12.

## 3.4.7 Erneuerung des Hashbaums

Im Falle der Hashbaumereuerung müssen die Hashwerte aller geschützten Daten, sowohl zentral als auch lokal gespeicherten, mit Hilfe eines neuen Hashalgorithmus berechnet werden. Das impliziert, dass bedingt durch den Speicherort der Daten auch die Werteberechnungen zentral bzw. lokal erfolgen müssen.

<!-- page: 44 -->

Der in der Abbildung 13 dargestellte exemplarische Ablauf der Hashwertberechnung bei der Hashbaumerneuerung erweitert den im [TR-ESOR-M.3], Kap. 2.4.4 beschriebenen Prozess.

A.16 Der 2. Schritt im ursprünglichen Ablauf gem. [TR-ESOR-M.3], Kap. 2.4.4 muss gem. dem Ablauf in der Abbildung 13, für jede bekannte AOID erfolgen. Übrigen Schritte des Ablaufs aus [TR-ESOR-M.3], Kap. 2.4.4, zuvor und nach dem 2. Schritt bleiben unberührt.

![Figure](images/image_000013_64e7f06e8a988109.png)

Die nachfolgende Tabelle 7 beschreibt die einzelnen Schritte, dargestellt in der Abbildung 13.

<table><tr><td>Nr.</td><td>Aufruf</td><td>Beschreibung</td></tr></table>

1. Rehash(H') → OK

Die Rehash-Funktion des zentralen ArchiSig-Moduls wird initiiert, um mit Hilfe des vorgegebenen Hashalgorithmus H` den gesamten gespeicherten Hashbaum zu erneuern.

2. NextAOID() → AOID

Die NextAOID-Funktion des zentralen ArchiSig-Moduls liefert die AOID des nächsten (L)XAIP, hier AOID, um dessen Hashwerte zu erneuern.

<!-- page: 45 -->

<table><tr><td>Nr.</td><td>Aufruf</td><td>Beschreibung</td></tr><tr><td>3.</td><td>ArchiveRetrievalRequest(AOID, all)</td><td>Das zentrale ArchiSig-Modul ruft die ArchiveRetrieval-Funktion an der TR-S.2-Schnittstelle vom ECM/Langzeitspeicher auf und übergibt die AOID. Es werden alle Versionen angefordert.</td></tr><tr><td>4.</td><td>ObtainLXAIP(AOID) → LXAIP++&#x27;</td><td>Der ECM/Langzeitspeicher ermittelt intern das zu der übergegebenen AOID AOID zugehörige LXAIP++, inkl. aller Versionen V001 und V002</td></tr><tr><td>,5.</td><td>Return(LXAIP++)</td><td>Der ECM/Langzeitspeicher liefert das ermittelte LXAIP++&#x27; an das zentrale ArchiSig-Modul zurück.</td></tr><tr><td>6.</td><td>KanonisiereLXAIP(LXAIP++) → K(LXAIP++)</td><td>Das zentrale ArchiSig-Modul kanonisiert das LXAIP++&#x27;. Es entsteht ein K (LXAIP++&#x27;).</td></tr><tr><td>7.</td><td>HashRequest(Denc)</td><td>Das zentrale ArchiSig-Modul ruft die Hash-Funktion an der TR-S.3-Schnittstelle des zentralen Krypto-Moduls auf und übergibt das verschlüsselte Dokument Denc.</td></tr><tr><td>8.</td><td>Return(H&#x27;(Denc))</td><td>Das zentrale Krypto-Modul liefert den Hashwert H&#x27; (Denc) über das verschlüsselte Element Denc zurück.</td></tr><tr><td>9.</td><td>HashRequest(VR(D))</td><td>Das zentrale ArchiSig-Modul ruft die Hash-Funktion an der TR-S.3-Schnittstelle des zentralen Krypto-Moduls auf und übergibt das Verifikationsprotokoll VR(D) über das Klardokument D.</td></tr><tr><td>10.</td><td>Return(H&#x27;(VR(D)))</td><td>Das zentrale Krypto-Modul liefert den Hashwert über das Verifikationsprotokoll VR(D) vom Klartextdokument D, H&#x27;(VR(D)), zurück.</td></tr><tr><td>11.</td><td>HashRequest(ReAOID)</td><td>Das zentrale ArchiSig-Modul ruft die Hash-Funktion an der TR-S.3-Schnittstelle des zentrale Krypto-Moduls auf und übergibt die ReAOID, vom zuvor abgelegten ReXAIP, das die Zugriffsberechtigung auf die verschlüsselten Inhalte hält.</td></tr><tr><td>12.</td><td>Return(H&#x27;(ReAOID))</td><td>Das zentrale Krypto-Modul liefert den Hashwert H&#x27;(ReAOID) über die ReAOID, vom zuvor abgelegten ReXAIP, welches die Zugriffsberechtigung auf die verschlüsselten Inhalte hält.</td></tr><tr><td>13.</td><td>HashRequest(DLRef)</td><td>Das zentrale ArchiSig-Modul ruft die Hash-Funktion an der TR-S.3-Schnittstelle des zentralen Krypto-Moduls auf und übergibt die Referenz, DLRef, auf das zuvor lokal abgelegte Klartextdokument D.</td></tr><tr><td>14.</td><td>HashRequest(DLRef)</td><td>Das zentrale Krypto-Modul ruft die Hash-Funktion an der TR-S.3&#x27;-Schnittstelle des lokalen Krypto-Moduls auf und übergibt die Referenz, DLRef, auf das zuvor lokal abgelegte Klartextdokument D.&#x27;</td></tr></table>

<!-- page: 46 -->

<table><tr><td>Nr.</td><td>Aufruf</td><td>Beschreibung</td></tr><tr><td>15.</td><td>ArchiveRetrievalRequest(DLRef)</td><td>Das lokale Krypto-Modul ruft die ArchiveRetrieval-Funktion an der TR-S.5&#x27;-Schnittstelle des lokalen ECM/Langzeitspeichers auf und übergibt die Referenz, DLRef, auf das zuvor lokal abgelegte Klartextdokument D.</td></tr><tr><td>16.</td><td>Return(D)</td><td>Der lokale ECM/Langzeitspeicher liefert das Klartextdokument D an das lokale Krypto-Modul zurück.</td></tr><tr><td>17.</td><td>HashRequest(D) → H&#x27;(D)</td><td>Das lokale Krypto-Modul ruft die eigene Hash-Funktion auf und berechnet den Hashwert H&#x27;(D) über das Klartextdokument D.</td></tr><tr><td>18.</td><td>Return(H&#x27;(D))</td><td>Das lokale Krypto-Modul liefert den Hashwert H&#x27;(D) an das zentrale Krypto-Modul der zentralen Middleware zurück.</td></tr><tr><td>19.</td><td>Return(H&#x27;(D))</td><td>Das zentrale Krypto-Modul liefert den Hashwert H&#x27;(D) an das zentrale ArchiSig-Modul zurück.</td></tr><tr><td>20.</td><td>HashRequest(Denc&#x27;)</td><td>Das zentrale ArchiSig-Modul ruft die Hash-Funktion an der TR-S.3-Schnittstelle des zentralen Krypto-Moduls auf und übergibt das verschlüsselte Dokument Denc&#x27;.</td></tr><tr><td>21.</td><td>Return(H&#x27;(Denc&#x27;))</td><td>Das zentrale Krypto-Modul liefert den Hashwert H&#x27;(Denc&#x27;) über das verschlüsselte Element Denc&#x27; zurück.</td></tr><tr><td>22.</td><td>HashRequest(VR(D&#x27;))</td><td>Das zentrale ArchiSig-Modul ruft die Hash-Funktion an der TR-S.3-Schnittstelle des Krypto-Moduls auf und übergibt das Verifikationsprotokoll VR(D&#x27;) über das Klardokument D&#x27;.</td></tr><tr><td>23.</td><td>Return(H&#x27;(VR(D&#x27;)))</td><td>Das zentrale Krypto-Modul liefert den Hashwert H&#x27;(R(D&#x27;)) über das Verifikationsprotokoll (VR(D&#x27;)) vom Klartextdokument D&#x27; zurück.</td></tr><tr><td>24.</td><td>HashRequest(ReAOID&#x27;)</td><td>Das zentrale ArchiSig-Modul ruft die Hash-Funktion an der TR-S.3-Schnittstelle des zentralen Krypto-Moduls auf und übergibt die ReAOID&#x27;, vom zuvor abgelegten ReXAIP&#x27;, das die Zugriffsberechtigung auf die verschlüsselten Inhalte hält.</td></tr><tr><td>25.</td><td>Return(H&#x27;(ReAOID&#x27;))</td><td>Das zentrale Krypto-Modul liefert den Hashwert H&#x27;(ReAOID&#x27;) über die ReAOID&#x27;, vom zuvor abgelegten ReXAIP&#x27;, welches die Zugriffsberechtigung auf die verschlüsselten Inhalte hält.</td></tr><tr><td>26.</td><td>HashRequest(DLRef&#x27;)</td><td>Das zentrale ArchiSig-Modul ruft die Hash-Funktion an der TR-S.3-Schnittstelle des zentralen Krypto-Moduls auf und übergibt die Referenz, DLRef&#x27;, auf das zuvor lokal abgelegte Klartextdokument D&#x27;.</td></tr><tr><td>27.</td><td>HashRequest(DLRef&#x27;)</td><td>Das zentrale Krypto-Modul ruft die Hash-Funktion an der TR-S.3&#x27;-Schnittstelle des lokalen Krypto-Moduls auf und übergibt die Referenz, DLRef&#x27;, auf das zuvor lokal abgelegte KlartextdokUMENT D&#x27;.</td></tr></table>

<!-- page: 47 -->

<table><tr><td>Nr.</td><td>Aufruf</td><td>Beschreibung</td></tr><tr><td>28.</td><td>ArchiveRetrievalRequest(DLRef&#x27;)</td><td>Das lokale Krypto-Modul ruft die ArchiveRetrieval-Funktion an der TR-S.5&#x27;-Schnittstelle des lokalen ECM/Langzeitspeichers auf und übergibt die Referenz, DLRef&#x27;, auf das zuvor lokal abgelegte Klartextdokument D&#x27;.</td></tr><tr><td>29.</td><td>Return(D&#x27;)</td><td>Der lokale ECM/Langzeitspeicher liefert das Klartextdokument D&#x27; an das lokale Krypto-Modul zurück.</td></tr><tr><td>30.</td><td>HashRequest(D&#x27;) → H&#x27;(D&#x27;)</td><td>Das lokale Krypto-Modul ruft die eigene Hash-Funktion auf und berechnet den Hashwert H&#x27;(D&#x27;) über das Klartextdokument D&#x27;.</td></tr><tr><td>31.</td><td>Return(H&#x27;(D&#x27;))</td><td>Das lokale Krypto-Modul liefert den Hashwert H&#x27;(D&#x27;) an das zentrale Krypto-Modul der zentralen Middleware zurück.</td></tr><tr><td>32.</td><td>Return(H&#x27;(D&#x27;))</td><td>Das zentrale Krypto-Modul liefert den Hashwert H&#x27;(D&#x27;) an das zentrale ArchiSig-Modul zurück.</td></tr></table>

Tabelle 7: Hashwertberechnung bei der Hashbaumerneuerung – Beschreibung zur Abbildung 13.

Nach dem erfolgreichen Abschluss des 32. Schritts erfolgt die Weiterverarbeitung der neuberechneten Hashwerte gem. den Vorgaben aus [TR-ESOR-M.3], Kap. 2.4.4, beginnend mit dem 3. Schritt aus dem dortigen Prozess.

## 3.4.8 Erneuerung des Schlüsselmaterials

Im Laufe der Zeit verlieren kryptographische Algorithmen ihre Sicherheitseignung und müssen erneuert werden. Die Überwachung und Erneuerung der kryptographischen Algorithmen für die Hashbaumbildung und Archivzeitstempel werden durch die TR-ESOR-Middleware übernommen – das ist eine Kernfunktion der Middleware. Die bei der Zugriffsteuerung (Verschlüsselung) verwendeten symmetrischen und asymmetrischen Schlüssel werden durch die Middleware nicht überwacht. Aus dem Grund muss die führende Applikation diese Aufgabe übernehmen, vgl. hierzu auch die Anforderungen A.5 und A.6.

Nachfolgende Kapitel gehen auf diese beiden Aspekte näher ein.

### 3.4.8.1 Erneuerung der symmetrischen Verschlüsselungsschlüssel

Gem. der Anforderung A.6 muss die eingesetzte symmetrische Kryptographie überwacht werden und, bevor die eingesetzten Algorithmen ihre Sicherheitseignung verlieren, entsprechend erneuert werden.

Die Erneuerung der symmetrischen Schlüssel besteht aus den folgenden groben Etappen:

- Die Klartextdokumente müssen mit neuen sicherheitsgeeigneten symmetrischen Schlüsseln verschlüsselt werden,

- Die betroffenen D-AIPs müssen in neue D-AIPs migriert und die ursprüngliche D-AIPs müssen im Nachgang vernichtet werden $ ^{16} $ , die neuen D-AIPs müssen zentral abgelegt werden,

- Die korrespondierenden Z-AIPs müssen neu erstellt und zentral abgelegt werden, die ursprünglichen Z-AIPs müssen vernichtet werden.

$ ^{16} $  Gem. [TR-ESOR] kann ein Dokument nur logisch in einer neuen Version ausgeblendet werden, bleibt jedoch nach wie vor in der vorherigen Version bestehen und kann somit abgerufen werden. Da die Kryptographie schwach geworden ist, kann ggf. diese gebrochen werden und der Zugriffsschutz umgegangen werden.

<!-- page: 48 -->

Eine Migration eines vorhandenen D-AIP in ein neues D-AIP* muss entsprechend vorbereitet werden. Da das verschlüsselte Dokument Denc wegen der Schwäche des verwendeten Verschlüsselungsalgorithmus nicht migriert werden darf, würde dieses Datenobjekt für die Validierung der aus dem zugehörigen D-AIP referenzierten gesamten Datenobjektgruppe fehlen. Aus diesem Grund müssen die einzelnen Inhalte aus dem ursprünglichen D-AIP in das neue D-AIP* abgelegt und der zugehörige Evidence Record darf nicht die gesamte Gruppe, also VersionManifest-Element im ursprünglichen D-AIP, ansprechen, sondern muss die migrierten Elemente einzeln referenzieren. Eine beispielhafte Migration eines D-AIP-001.xml in das D-AIP-001*.xml kann der Abbildung 14 entnommen werden.

![Figure](images/image_000014_e0d2fd41d47b0657.png)

Das D-AIP-001.xml (linke Seite in der Abbildung 14) beinhaltet fünf protectedObjectPointer-Elemente:

- D-DO-01 - referenziert ein dataObject-Element, das die Referenz DLRef auf das lokal gespeicherte Klartextdokument D beinhaltet,

- D-DO-02 - referenziert ein dataObject-Element, das die verschlüsselte Version Denc des Klartextdokuments D beinhaltet,

- D-MDO-01 - referenziert ein metaDataObject-Element, das die Referenz ReA OID auf das zugehörige Z-AIP enthält,

- D-CR-01 - referenziert ein credential-Element, das den Signaturprüfbericht VR(D) für Klartextdokument D enthält,

<!-- page: 49 -->

- V1$ ^{17} $ – referenziert das VersionManifest-Element in der Version V1 in diesem D-AIP.

Darüber hinaus enthält das D-AIP-001.xml ein unprotectedObjectPointer-Element:

- D-CR-02 - referenziert ein credential-Element, das den Evidence Record zur Version V1 dieses D-AIP enthält.

Nach der Migration enthält das D-AIP-001*.xml (rechte Seite in der Abbildung 14) bereits acht protectedObjectPointer-Elemente:

- D-DO-01* - [migriert] - referenziert ein dataObject-Element, das die Referenz DLRef auf das lokal gespeicherte Klartextdokument D beinhaltet,

- D-DO-02* - [neu] - referenziert ein dataObject-Element, das die verschlüsselte Version Denc* des Klartextdokuments D beinhaltet,

- D-MDO-01* - [neu] - referenziert ein metaDataObject-Element, das die Referenz ReAOID* auf das zugehörige Z-AIP enthält,

- D-MDO-02* - [migriert] - referenziert das VersionManifest-Element in der Version V1 aus dem ursprünglichen D-AIP-001.xml mit AOID d-aip-1,

- D-MDO-03* - [neu] - referenziert das AOID-Element des ursprünglichen D-AIP-001.xml,

- D-CR-01* - [migriert] - referenziert ein credential-Element, das den Signaturprüfbericht VR(D) für Klartextdokument D enthält,

- V1* - [neu] - referenziert das VersionManifest-Element in der Version V1* in diesem D-AIP,

- D-CR-02* - [migriert] - referenziert ein credential-Element, das den Evidence Record zur Version V1 des ursprünglichen D-AIP-001.xml enthält. Das relatedObjects-Attribut verweist auf die Elemente mit entsprechenden IDs D-DO-01*, M-DO-02*, D-CR-01*, was bedeutet, dass jedes der besagten Elemente durch den Evidence Record geschützt ist. Die Prüfung muss aber einzeln erfolgen, da aus der ursprünglichen Datenobjektgruppe in D-AIP-001.xml die beiden Elemente mit ID D-DO-02 und D-MDO-01 nicht mehr vorhanden sind.

Darüber hinaus enthält das D-AIP-001*.xml ein unprotectedObjectPointer-Element:

- D-CR-03* - referenziert ein credential-Element, das den Evidence Record zur Version V1* dieses D-AIP enthält.

In dem o. g. Migrationsbeispiel verfügt die ursprüngliche D-AIP-001.xml lediglich über eine Version V1. Im Falle, dass mehr als eine Version vorhanden ist, muss die Migration für jede Version entsprechend dem o. g. Muster erfolgen.

Die nachfolgende Abbildung 15 stellt einen beispielhaften Ablauf einer Erneuerung der symmetrischen Schlüssel dar.

$ ^{17} $  Die Versionswerte V1 und V001 sowie V2 und V002 sind als Synonyme zu verstehen.

<!-- page: 50 -->

![Figure](images/image_000015_07a6fb1922f981d7.png)

Die nachfolgende Tabelle 8 beschreibt die einzelnen Schritte, dargestellt in der Abbildung 15.

<table><tr><td>Nr.</td><td>Aufruf</td><td>Beschreibung</td></tr><tr><td>1.</td><td>SymKeyRenewal(AOIDs)</td><td>Das Überwachungssystem initiiert die Erneuerung der symmetrischen Schlüssel für alle betroffenen D-AIPs. Eine Liste der AOIDs AOIDs wird an die Applikation übergeben.</td></tr><tr><td>2.</td><td>SymKeyRenewal(AOIDs)</td><td>Die Applikation initiiert die Erneuerung der symmetrischen Schlüssel für alle betroffenen D-AIPs. Eine Liste der AOIDs AOIDs wird an den XML-Adapter übergeben.</td></tr></table>

<!-- page: 51 -->

<table><tr><td>Nr.</td><td>Aufruf</td><td>Beschreibung</td></tr><tr><td>3.</td><td>GetNextAOID(AOIDs) → AOID</td><td>Der XML-Adapter ermittelt eine AOID aus der übergebenen Liste der AOIDs.</td></tr><tr><td>4.</td><td>ArchiveRetrievalRequest(AOID, all)</td><td>Der XML-Adapter ruft die ArchiveRetrieval-Funktion an der TR-S.4-Schnittstelle des zentralen ArchiSafe-Moduls auf und übergibt die AOID. Um alle Versionen anzufordern, wird das VersionID-Element übergeben, mit dem Wert all.</td></tr><tr><td>5.</td><td>ArchiveRetrievalRequest(AOID, all)</td><td>Das zentrale ArchiSafe-Modul ruft die ArchiveRetrieval-Funktion an der TR-S.5-Schnittstelle des zentralen ECM/Langzeitspeichers auf und übergibt die AOID. Um alle Versionen anzufordern wird das VersionID-Element übergeben, mit dem Wert all.</td></tr><tr><td>6.</td><td>ObtainLXAIP(AOID, all) → LXAIP++&#x27;</td><td>Der zentrale ECM/Langzeitspeicher ermittelt im Speicher das zur AOID zugehörende D-AIP, nämlich LXAIP++&#x27;, inkl. alle Versionen.</td></tr><tr><td>7.</td><td>Return(LXAIP++)&#x27;</td><td>Der zentrale ECM/Langzeitspeicher liefert das LXAIP++&#x27; an das zentrale ArchiSafe-Modul zurück.</td></tr><tr><td>8.</td><td>Return(LXAIP++)&#x27;</td><td>Das zentrale ArchiSafe-Modul liefert das LXAIP++&#x27; an den XML-Adapter zurück.</td></tr><tr><td>9.</td><td>GetRecipientInfosRefs(LXAIP++) → ReAOID, ReAOID&#x27;</td><td>Der XML-Adapter ermittelt die Referenzen auf zugehörige Z-AIPs aus dem LXAIP++&#x27;. In diesem Fall werden einzelne Referenzen je Version ermittelt: ReAOID für Version V001 und ReAOID&#x27; für Version V002.</td></tr><tr><td>10.</td><td>ArchiveRetrievalRequest(ReAOID)</td><td>Der XML-Adapter ruft die ArchiveRetrieval-Funktion an der TR-S.4-Schnittstelle des zentralen ArchiSafe-Moduls auf und übergibt die ReAOID.</td></tr><tr><td>11.</td><td>ArchiveRetrievalRequest(ReAOID)</td><td>Das zentrale ArchiSafe-Modul ruft die ArchiveRetrieval-Funktion an der TR-S.5-Schnittstelle des zentralen ECM/Langzeitspeichers auf und übergibt die ReAOID.</td></tr><tr><td>12.</td><td>ObtainLXAIP(ReAOID) → ReXAIP+</td><td>Der zentrale ECM/Langzeitspeicher ermittelt im Speicher das zur ReAOID zugehörende D-AIP, nämlich ReXAIP+.</td></tr><tr><td>13.</td><td>Return(ReXAIP+)</td><td>Der zentrale ECM/Langzeitspeicher liefert das ReXAIP+ an das zentrale ArchiSafe-Modul zurück.</td></tr><tr><td>14.</td><td>Return(ReXAIP+)</td><td>Das zentrale ArchiSafe-Modul liefert das ReXAIP+ an den XML-Adapter zurück.</td></tr><tr><td>15.</td><td>ArchiveRetrievalRequest(ReAOID&#x27;)</td><td>Der XML-Adapter ruft die ArchiveRetrieval-Funktion an der TR-S.4-Schnittstelle des zentralen ArchiSafe-Moduls auf und übergibt die ReAOID&#x27;.</td></tr><tr><td>16.</td><td>ArchiveRetrievalRequest(ReAOID&#x27;)</td><td>Das zentrale ArchiSafe-Modul ruft die ArchiveRetrieval-Funktion an der TR-S.5-Schnittstelle des zentralen ECM/Langzeitspeichers auf und übergibt die ReAOID&#x27;.</td></tr></table>

<!-- page: 52 -->

<table><tr><td>Nr.</td><td>Aufruf</td><td>Beschreibung</td></tr><tr><td>17.</td><td>ObtainLXAIP(ReAOID&#x27;) → ReXAIP+&#x27;</td><td>Der zentrale ECM/Langzeitspeicher ermittelt im Speicher das zur ReAOID&#x27; zugehörende D-AIP, nämlich ReXAIP+&#x27;.</td></tr><tr><td>18.</td><td>Return(ReXAIP+)</td><td>Der zentrale ECM/Langzeitspeicher liefert das ReXAIP+&#x27; an das zentrale ArchiSafe-Modul zurück.</td></tr><tr><td>19.</td><td>Return(ReXAIP+)</td><td>Das zentrale ArchiSafe-Modul liefert das ReXAIP+&#x27; an den XML-Adapter zurück.</td></tr><tr><td>20.</td><td>GetRecipientInfos(ReXAIP+) → RecipientInfos</td><td>Der XML-Adapter ermittelt aus dem vorliegenden ReXAIP das korrespondierende RecipientInfos-Element: RecipientInfos.</td></tr><tr><td>21.</td><td>GetRecipientInfos(ReXAIP+) → RecipientInfos&#x27;</td><td>Der XML-Adapter ermittelt aus dem vorliegenden ReXAIP&#x27; das korrespondierende RecipientInfos-Element: RecipientInfos&#x27;.</td></tr><tr><td>22.</td><td>GetDocuments(LXAIP++) → (Denc, Denc&#x27;, DLRef, DLRef&#x27;, VR(D), VR(D&#x27;), ER, ER&#x27;)</td><td>Der XML-Adapter ermittelt aus dem vorliegenden LXAIP++ &#x27; die für die Migration relevanten Daten:</td></tr><tr><td>23.</td><td>DecryptRequest(Denc, RecipientInfos)</td><td>Der XML-Adapter ruft die Decrypt-Funktion an der TR-S.3&#x27;-Schnittstelle des lokalen Krypto-Moduls auf und übergibt das verschlüsselte Klartextdokument D sowie das korrespondierende RecipientInfos-Element: RecipientInfos.</td></tr><tr><td>24.</td><td>DecryptSymKey(RecipientInfos) → Kenc</td><td>Das lokale Krypto-Modul entschlüsselt den symmetrischen Schlüssel Kenc aus dem RecipientInfos-Element.</td></tr><tr><td>25.</td><td>DecryptRequest(Denc, Kenc) → D</td><td>Das lokale Krypto-Modul entschlüsselt das verschlüsselte Klartextdokument D.</td></tr><tr><td>26.</td><td>Return(D)</td><td>Das lokale Krypto-Modul liefert das entschlüsselte Klartextdokument D an den XML-Adapter zurück.</td></tr><tr><td>27.</td><td>DecryptRequest(Denc&#x27;, RecipientInfos&#x27;)</td><td>Der XML-Adapter ruft die Decrypt-Funktion an der TR-S.3&#x27;-Schnittstelle des lokalen Krypto-Moduls auf und übergibt das verschlüsselte Klartextdokument D&#x27;, sowie das korrespondierende RecipientInfos-Element: RecipientInfos&#x27;.</td></tr><tr><td>28.</td><td>DecryptSymKey(RecipientInfos&#x27;) → Kenc&#x27;</td><td>Das lokale Krypto-Modul entschlüsselt den symmetrischen Schlüssel Kenc&#x27; aus dem RecipientInfos-Element.</td></tr><tr><td>29.</td><td>DecryptRequest(Denc&#x27;, Kenc&#x27;) → D&#x27;</td><td>Das lokale Krypto-Modul entschlüsselt das verschlüsselte Klartextdokument D&#x27; (Update des Klartextdokuments D).</td></tr><tr><td>30.</td><td>Return(D&#x27;)</td><td>Das lokale Krypto-Modul liefert das entschlüsselte Klartextdokument D&#x27; an den XML-Adapter zurück.</td></tr></table>

<!-- page: 53 -->

<table><tr><td>Nr.</td><td>Aufruf</td><td>Beschreibung</td></tr><tr><td>31.</td><td>EncryptRequest(D, Kpub1, Kpub2)</td><td>Der XML-Adapter steuert das lokale Krypto-Modul an, um die hybride Verschlüsselung des Dokuments via die TR-S.3&#x27;-Schnittstelle zu initiieren. Es werden das Klartextdokument D und zwei öffentliche Schlüssel (Zertifikat) der berechtigten Nutzer Kpub1 und Kpub2 übergeben.</td></tr><tr><td>32.</td><td>GenSymKey() → Kenc*</td><td>Das lokale Krypto-Modul leitet einen symmetrischen Schlüssel für die Verschlüsselung ab. Ausgabe Kenc* - symmetrische Verschlüsselungsschlüssel.</td></tr><tr><td>33.</td><td>Encrypt(D, Kenc*) → Denc*</td><td>Das lokale Krypto-Modul verschlüsselt D mit dem generierten Schlüssel Kenc*. Das Ergebnis ist ein verschlüsseltes Dokument Denc*.</td></tr><tr><td>34.</td><td>EncryptSymKey(Kenc*, Kpub1) → RecipientInfo1*</td><td>Das lokale Krypto-Modul verschlüsselt den generierten symmetrischen Verschlüsselungsschlüssel Kenc* mit dem asymmetrischen öffentlichen Schlüssel des Nutzers Kpub1. Das Ergebnis ist eine Struktur RecipientInfo1*.</td></tr><tr><td>35.</td><td>EncryptSymKey(Kenc*, Kpub2) → RecipientInfo2*</td><td>Das lokale Krypto-Modul verschlüsselt den generierten symmetrischen Verschlüsselungsschlüssel Kenc* mit dem asymmetrischenden öffentlichen Schlüssel des Nutzers Kpub2. Das Ergebnis ist eine Struktur RecipientInfo2*.</td></tr><tr><td>36.</td><td>CreateRecipientInfos(RecipientInfo1*, RecipientInfo2*) → RecipientInfos*</td><td>Das lokale Krypto-Modul legt die beiden erzeugten RecipientInfo1* und RecipientInfo2* in eine gemeinsame Struktur RecipientInfos*, inkl. weiterer Daten, wie z. B. Schlüsselverschlüsselungsalgorithmus.</td></tr><tr><td>37.</td><td>Return(Denc*, RecipientInfos*)</td><td>Als Antwort auf den Schritt 31. liefert das lokale Krypto-Modul das verschlüsselte Dokument D als Denc* und die korrespondierende RecipientInfo-Struktur RecipientInfos* als Zugriffsberechtigung an die Applikation zurück.</td></tr><tr><td>38.</td><td>EncryptRequest(D&#x27;, Kpub1, Kpub2)</td><td>Der XML-Adapter steuert das lokale Krypto-Modul an, um die hybride Verschlüsselung des Dokuments via die TR-S.3‘-Schnittstelle zu initiieren. Es wird das Klartextdokument D&#x27; und zwei öffentliche Schlüssel (Zertifikat) der berechtigten Nutzer Kpub1 und Kpub2 übergeben.</td></tr><tr><td>39.</td><td>GenSymKey() → Kenc*</td><td>Das lokale Krypto-Modul leitet einen symmetrischen Schlüssel für die Verschlüsselung ab. Ausgabe Kenc* - symmetrische Verschlüsselungsschlüssel.</td></tr><tr><td>40.</td><td>Encrypt(D&#x27;, Kenc* ) → Denc*</td><td>Das lokale Krypto-Modul verschlüsselt D&#x27; mit dem generierten Schlüssel Kenc* . Das Ergebnis ist ein verschlüsseltes Dokument Denc* .</td></tr></table>

<!-- page: 54 -->

<table><tr><td>Nr.</td><td>Aufruf</td><td>Beschreibung</td></tr><tr><td>41.</td><td>EncryptSymKey(Kenc**, Kpub1) → RecipientInfo1*</td><td>Das lokale Krypto-Modul verschlüsselt den generierten symmetrischen Verschlüsselungsschlüssel Kenc** mit dem asymmetrischen öffentlichen Schlüssel des Nutzers Kpub1. Das Ergebnis ist eine Struktur RecipientInfo1**.</td></tr><tr><td>42.</td><td>EncryptSymKey(Kenc**, Kpub2) → RecipientInfo2*</td><td>Das lokale Krypto-Modul verschlüsselt den generierten symmetrischen Verschlüsselungsschlüssel Kenc** mit dem asymmetrischenden öffentlichen Schlüssel des Nutzers Kpub2. Das Ergebnis ist eine Struktur RecipientInfo2**.</td></tr><tr><td>43.</td><td>CreateRecipientInfos(RecipientInfo1*, RecipientInfo2*) → RecipientInfos*</td><td>Das lokale Krypto-Modul legt die beiden erzeugten RecipientInfo1** und RecipientInfo2** in eine gemeinsame Struktur RecipientInfos**, inkl. weiterer Daten, wie z. B. Schlüsselverschlüsselungsalgorithmus.</td></tr><tr><td>44.</td><td>Return(Denc**, RecipientInfos*)</td><td>Antwort auf den Schritt 38.: Das lokale Krypto-Modul liefert das verschlüsselte Dokument D` als Denc`* und die korrespondierende RecipientInfo-Struktur RecipientInfos** als Zugriffsberechtigung an die Applikation zurück.</td></tr><tr><td>45.</td><td>BaueRecipXAIP(RecipientInfos*) → ReXAIP*</td><td>Der XML-Adapter erzeugt ein Z-AIP (ReXAIP*) und legt darin die erhaltene RecipientInfo-Struktur RecipientInfos* ab.</td></tr><tr><td>46.</td><td>ArchiveSubmissionRequest(ReXAIP*)</td><td>Der XML-Adapter ruft die ArchiveSubmission-Funktion an der TR-S.4-Schnittstelle des zentralen ArchiSafe-Moduls auf und übergibt das im 45. Schritt erzeugte ReXAIP*</td></tr><tr><td>47.</td><td>Schritte 17. - 26., in Abbildung 8</td><td>Das ReXAIP* wird im zentralen ECM/Langzeitspeicher abgelegt und eine AOID, ReAOID* wird zurückgeliefert. Es werden dafür die Schritte 17. bis 26. in der Abbildung 8 durchlaufen, in den das Z-AIP ReXAIP* unter der Beweiswerterhaltung im zentralen ArchiSig-Modul gestellt wird.</td></tr><tr><td>48.</td><td>Return(ReAOID*)</td><td>Das zentrale ArchiSafe-Modul liefert die korrespondierende AOID, ReAOID* an den XML-Adapter zurück.</td></tr><tr><td>49.</td><td>BaueRecipXAIP(RecipientInfos* ) → ReXAIP*</td><td>Der XML-Adapter erzeugt ein Z-AIP (ReXAIP* ) und legt darin die erhaltene RecipientInfo-Struktur RecipientInfos* ab.</td></tr><tr><td>50.</td><td>ArchiveSubmissionRequest(ReXAIP*)</td><td>Der XML-Adapter ruft die ArchiveSubmission-Funktion an der TR-S.4-Schnittstelle des zentralen ArchiSafe-Moduls auf und übergibt das im 49. Schritt erzeugte ReXAIP*.</td></tr><tr><td>51.</td><td>Schritte 17. - 26, in Abbildung 8</td><td>Das ReXAIP* wird im zentralen ECM/Langzeitspeicher abgelegt und eine AOID, ReAOID* wird zurückgeliefert. Es werden dafür die Schritte 17. bis 26. in der Abbildung 8 durchlaufen.</td></tr></table>

<!-- page: 55 -->

<table><tr><td>Nr.</td><td>Aufruf</td><td>Beschreibung</td></tr><tr><td>52.</td><td>Return(ReAOID*)</td><td>Das zentrale ArchiSafe-Modul liefert die korrespondierende AOID, ReAOID* an den XML-Adapter zurück.</td></tr><tr><td>53.</td><td>BaueLXAIP(DLRef, Denc*, ReAOID*, VM, AOID, VR(D), ER) → LXAIP*</td><td>Der XML-Adapter baut ein LXAIP* zusammen, welches die Referenz auf das lokal gespeicherte Klartextdokument D (DLRef), das verschlüsselte Klartextdokument Denc*, die Referenz auf die zuvor abgelegte Z-AIP mit den Zugriffsberechtigungen (ReXAIP*), nämlich ReAOID*, VersionManifest-Element VM aus dem D-AIP LXAIP++, AOID des D-AIP LXAIP++, AOID, Signaturprüfbericht zum Klartextdokument D aus dem D-AIP LXAIP++ und Evidence Record ER zur Version V001 aus dem D-AIP LXAIP++ beinhaltet.</td></tr><tr><td>54.</td><td>ArchiveSubmissionRequest(LXAIP*)</td><td>Der XML-Adapter ruft die ArchiveSubmission-Funktion an der TR-S.4-Schnittstelle des zentralen ArchiSafe-Moduls auf und übergibt das im 53. Schritt erzeugte LXAIP*.</td></tr><tr><td>55.</td><td>Schritte 40. - 60, in Abbildung 8</td><td>Das LXAIP* wird im zentralen ECM/Langzeitspeicher abgelegt und eine AOID, AOID* wird zurückgeliefert. Es werden dafür die Schritte 40.\( ^{18} \) bis 60. in der Abbildung 8 durchlaufen.</td></tr><tr><td>56.</td><td>Return(AOID*)</td><td>Das zentrale ArchiSafe-Modul liefert die korrespondierende AOID, ReAOID** an den XML-Adapter zurück.</td></tr><tr><td>57.</td><td>ArchiveRetrivalRequest(AOID*)</td><td>Der XML-Adapter ruf die ArchiveRetrival-Funktion an der TR-S.4-Schnittstelle des zentralen ArchiSafe-Moduls auf und übergibt die AOID*.</td></tr><tr><td>58.</td><td>ArchiveRetrivalRequest(AOID*)</td><td>Das zentrale ArchiSafe-Modul ruft die ArchiveRetrival-Funktion an der TR-S.5-Schnittstelle des zentralen ECM/Langzeitspeichers auf und übergibt die AOID*.</td></tr><tr><td>59.</td><td>ObtainLXAIP(AOID*) → LXAIP++*</td><td>Der zentrale ECM/Langzeitspeicher ermittelt das zur AOID* zugehörige D-AIP LXAIP++* in der Version V001*.</td></tr><tr><td>60.</td><td>Return(LXAIP++)</td><td>Der zentrale ECM/Langzeitspeicher liefert das im 59. Schritt ermittelte LXAIP++* an das zentrale ArchiSafe-Modul zurück.</td></tr><tr><td>61.</td><td>Return(LXAIP++)</td><td>Das zentrale ArchiSafe-Modul liefert das LXAIP++* an den XML-Adapter zurück.</td></tr></table>

$ ^{18} $  Hinweis: Die Validierung der Signaturen in D ist nicht erforderlich, da diese Schritte bereits bei der ersten Ablage erfolgreich ausgeführt worden sind. Der zugehörige Prüfbericht liegt vor und ist bereits durch die technischen Beweisdaten geschützt.

<!-- page: 56 -->

<table><tr><td>Nr.</td><td>Aufruf</td><td>Beschreibung</td></tr><tr><td>62.</td><td>BaueDLXAIP(DLRef&#x27;, Denc&#x27;*, ReAOID&#x27;*, - VM&#x27;, AOID, VR(D&#x27;), ER&#x27;, LXAIP++*) → DLXAIP*</td><td>Der XML-Adapter erstellt, basierend auf LXAIP++*, ein DLXAIP* für die Version V002* und legt darin folgende Objekte ab:DLRef&#x27; - lokale Referenz auf Klartextdokument D&#x27;,Denc&#x27;* - verschlüsseltes Klartextdokument D&#x27;,ReAOID&#x27;* - Referenz auf die zugehörige Z-AIP,VMM&#x27; - VersionManifest-Element vom Version V002 des D-AIP LXAIP++&#x27;,AOID - die AOID, AOID, des D-XAIP LXAIP++&#x27;,VR(D&#x27;) - Signaturprüfbericht zum Klartextdokument D&#x27;,ER&#x27; - der Evidence Record zu Version V002 des D-AIP LXAIP++&#x27;.</td></tr><tr><td>63.</td><td>ArchiveUpdateRequest(DLXAIP*)</td><td>Der XML-Adapter ruft die ArchiveUpdate-Funktion an der TR-S.4-Schnittstelle des zentralen ArchiSafe-Moduls auf und übergibt das im 62. Schritt erstellte DLXAIP&#x27;*.</td></tr><tr><td>64.</td><td>Schritte 45. - 67., in Abbildung 10</td><td>Das durch AOID* referenzierte LXAIP++* wird um die mit DLXAIP&#x27;* übergebenen Daten erweitert, im zentralen ECM/Langzeitspeicher als LXAIP++&#x27;*, abgelegt und eine neue Version V002* wird zurückgeliefert. Es werden dafür die Schritte 45.\( ^{19} \) bis 67. in der Abbildung 10 durchlaufen.</td></tr><tr><td>65.</td><td>Return(V002*)</td><td>Das zentrale ArchiSafe-Modul liefert eine neue Version V002* an den XML-Adapter zurück.</td></tr><tr><td>66.</td><td>ArchiveDeleteRequest(AOID)</td><td>Der XML-Adapter ruft die ArchiveDelete-Funktion an der TR-S.4-Schnittstelle des zentralen ArchiSafe-Moduls auf und übergibt die AOID.Ab hier wird der Standardablauf angewandt, vgl. [TR-ESOR], Kap. 7.5.5, Schritt 2.</td></tr><tr><td>67.</td><td>Return(OK)</td><td>Das zentrale ArchiSafe-Modul bestätigt die erfolgreiche Löschung des D-AIPs mit der AOID AOID. Es wurden alle Versionen des D-AIPs vernichtet.</td></tr><tr><td>68.</td><td>ArchiveDeleteRequest(ReAOID)</td><td>Der XML-Adapter ruft die ArchiveDelete-Funktion an der TR-S.4-Schnittstelle des zentralen ArchiSafe-Moduls auf und übergibt die ReAOID.Ab hier wird der Standardablauf angewandt, vgl. [TR-ESOR], Kap. 7.5.5, Schritt 2.</td></tr><tr><td>69.</td><td>Return(OK)</td><td>Das zentrale ArchiSafe-Modul bestätigt die erfolgreiche Löschung des Z-AIP mit der AOID ReAOID.</td></tr></table>

$ ^{19} $  Hinweis: Die Validierung der Signaturen in D ist nicht erforderlich, da diese Schritte bereits bei der ersten Aktualisierung erfolgreich ausgeführt worden sind. Der zugehörige Prüfbericht liegt vor und ist bereits durch die technischen Beweisdaten geschützt.

<!-- page: 57 -->

<table><tr><td>Nr.</td><td>Aufruf</td><td>Beschreibung</td></tr><tr><td>70.</td><td>ArchiveDeleteRequest(ReAoid&#x27;)</td><td>Der XML-Adapter ruft die ArchiveDelete-Funktion an der TR-S.4-Schnittstelle des zentralen ArchiSafe-Moduls auf und übergibt die ReAoid&#x27;.Ab hier wird der Standardablauf angewandt, vgl. [TR-ESOR], Kap. 7.5.5, Schritt 2.</td></tr><tr><td>71.</td><td>Return(OK)</td><td>Das zentrale ArchiSafe-Modul bestätigt die erfolgreiche Löschung des Z-AIP mit der Aoid ReAoid&#x27;.</td></tr><tr><td>72.</td><td>Return(AOIDs*)</td><td>Der XML-Adapter erstellt eine Liste AOIDs* mit dem Bezug zur ursprünglichen auf die neuen AOIDs (z. B. Aoid → AOID*) und übergibt diese Liste an die Applikation zurück, um die ursprünglichen AOIDs zu ersetzen.</td></tr><tr><td>n73.</td><td>Return(AOIDs*)</td><td>Die Applikation liefert die im 72. Schritt erstellte Liste AOIDs* an das Überwachungssystem zurück.</td></tr></table>

Tabelle 8: Erneuerung der symmetrischen Schlüssel - Beschreibung zur Abbildung 15.

# 3.4.8.2 Erneuerung der asymmetrischen Zugriffsberechtigungsschlüssel

Sollten die Zugriffsregeln auf ein verschlüsseltes Klartextdokument verändert werden, so sind die korrespondierenden Z-AIPs einer D-AIP zu erneuern.

Es gelten folgende zusätzliche Anforderungen für diesen Prozess:

A.17 Im Zuge der Erneuerung müssen die asymmetrischen Schlüssel aller korrespondierenden Z-AIPs $ ^{20} $ entsprechend angepasst werden.

A.18 Die verwendeten symmetrischen Schlüssel müssen gleichwohl erneuert werden. Siehe hierzu auch Kap. 3.4.8.1.

Die nachfolgende Abbildung 16 illustriert einen beispielhaften Ablauf der Erneuerung der asymmetrischen Schlüssel für ein einzelnes D-AIP mit zwei zugehörigen Z-AIPs.

$ ^{20} $  Das referenzierte D-AIP beinhaltet die notwendigen Referenzen (ReAOID) auf die korrespondierenden Z-AIPs.

<!-- page: 58 -->

![Figure](images/image_000016_d964caeeb1894569.png)

Die nachfolgende Tabelle 9 beschreibt die einzelnen Schritte, dargestellt in der Abbildung 16.

<table><tr><td>Nr.</td><td>Aufruf</td><td>Beschreibung</td></tr><tr><td>1.</td><td>AsymKeyRenewal(AOIDs)</td><td>Das Überwachungssystem initiiert die Erneuerung der asymmetrischen Schlüssel für alle betroffenen D-AIPs. Eine Liste der AOIDs AOIDs wird an die Applikation übergeben.</td></tr><tr><td>2.</td><td>AsymKeyRenewal(AOIDs)</td><td>Die Applikation initiiert die Erneuerung der asymmetrischen Schlüssel für alle betroffenen D-AIPs. Eine Liste der AOIDs AOIDs wird an den XML-Adapter übergeben.</td></tr><tr><td>3.</td><td>GetNextAOID(AOIDs) → AOID</td><td>Der XML-Adapter ermittelt eine AOID aus der im 2. Schritt übergebenen Liste AOIDs.</td></tr><tr><td>4.</td><td>Schritte 4. - 22., in Abbildung 15</td><td>Es werden die Schritte 4. bis 22. in der Abbildung 15 ausgeführt. Die benötigten Daten werden aus den D-AIP (AOID) und zugehörigen Z-AIPs (ReAOID und ReAOID&#x27;) ermittelt:DLRef - Referenz auf das Klartextdokument D,Denc - verschlüsseltes Klartextdokument D,VR (D) - Signaturprüfbericht zum D,ER&#x27; - Evidence Record über die Version V002,RecipientInfos - Zugriffsberechtigung für Version V001,RecipientInfos&#x27; - Zugriffsberechtigung für die Version V002.</td></tr></table>

<!-- page: 59 -->

<table><tr><td>Nr.</td><td>Aufruf</td><td>Beschreibung</td></tr><tr><td>5.</td><td>EncryptRequest(RenAK, RecipientInfos, Kpub1*, Kpub2*)</td><td>Der XML-Adapter ruft die Encrypt-Funktion an der TR-S.3&#x27;-Schnittstelle des lokalen Krypto-Moduls auf und übergibt das zu erneuernde RecipientInfos-Element sowie die neuen asymmetrischen öffentlichen Schlüssel (Zertifikate) Kpub1* und Kpub2*. Das RenAK-Attribut signalisiert dem lokalen Krypto-Modul gegenüber, dass es sich um die Erneuerung der asymmetrischen Schlüssel handelt.</td></tr><tr><td>6.</td><td>DecryptSymKey(RecipientInfos, Kpriv1) → Kenc</td><td>Das lokale Krypto-Modul entschlüsselt ein RecipientInfo-Element aus dem RecipientInfos-Element mit dem vorhandenen privaten asymmetrischen Schlüssel Kpriv121 und ermittelt den symmetrischen Schlüssel Kenc.</td></tr><tr><td>7.</td><td>EncryptSymKey(Kenc, Kpub1*) → RecipientInfo1*</td><td>Das lokale Krypto-Modul verschlüsselt den im 6. Schritt ermittelten symmetrischen Schlüssel Kenc mit dem asymmetrischen öffentlichen Schlüssel des Nutzers Kpub1*. Das Ergebnis ist eine Struktur RecipientInfo1*.</td></tr><tr><td>8.</td><td>EncryptSymKey(Kenc, Kpub2*) → RecipientInfo2*</td><td>Das lokale Krypto-Modul verschlüsselt den im 6. Schritt ermittelten symmetrischen Schlüssel Kenc mit dem asymmetrieschen öffentlichen Schlüssel des Nutzers Kpub2*. Das Ergebnis ist eine Struktur RecipientInfo2*.</td></tr><tr><td>9.</td><td>CreateRecipientInfos(RecipientInfo1*, RecipientInfo2*) → RecipientInfos*</td><td>Das lokale Krypto-Modul legt die beiden erzeugten RecipientInfo1* und RecipientInfo2* in eine gemeinsame Struktur RecipientInfos*, inkl. weiterer Daten, wie z. B. Schlüsselverschlüsselungsalgorithmus etc..</td></tr><tr><td>10.</td><td>Return(RecipientInfos*)</td><td>Das lokale Krypto-Modul liefert die neu erzeugte Struktur RecipientInfos* an den XML-Adapter zurück.</td></tr><tr><td>11.</td><td>EncryptRequest(RenAK, RecipientInfos*, Kpub1*, Kpub2*)</td><td>Der XML-Adapter ruft die Encrypt-Funktion an der TR-S.3&#x27;-Schnittstelle des lokalen Krypto-Moduls auf und übergibt das zu erneuernde RecipientInfos*-Element sowie die neuen asymmetrischen öffentlichen Schlüssel (Zertifikate) Kpub1* und Kpub2*. Das RenAK-Attribut signalisiert dem lokalen Krypto-Modul gegenüber, dass es sich um die Erneuerung der asymmetrischen Schlüssel handelt.</td></tr><tr><td>12.</td><td>DecryptSymKey(RecipientInfos&#x27;, Kpriv1) → Kenc&#x27;</td><td>Das lokale Krypto-Modul entschlüsselt ein RecipientInfo*-Element aus dem RecipientInfos*-Element mit dem vorhandenen privaten asymmetrischen Schlüssel Kpriv1*2 und ermittelt den symmetrischen Schlüssel Kenc&#x27;.</td></tr></table>

$ ^{21} $  Da alle RecipientInfo-Elemente den gleichen symmetrischen Schlüssel Kenc beinhalten, reicht es aus, wenn nur ein solches Element entschlüsselt wird.

$ ^{22} $  Da alle RecipientInfo'-Elemente den gleichen symmetrischen Schlüssel Kenc' beinhalten, reicht es aus, wenn nur ein solches Element entschlüsselt wird.

<!-- page: 60 -->

<table><tr><td>Nr.</td><td>Aufruf</td><td>Beschreibung</td></tr><tr><td>13.</td><td>EncryptSymKey(Kenc&#x27;, Kpub1*) → RecipientInfo1*</td><td>Das lokale Krypto-Modul verschlüsselt den im 12. Schritt ermittelten symmetrischen Schlüssel Kenc&#x27; mit dem asymmetrischen öffentlichen Schlüssel des Nutzers Kpub1*. Das Ergebnis ist eine Struktur RecipientInfo1*.</td></tr><tr><td>14.</td><td>EncryptSymKey(Kenc&#x27;, Kpub2*) → RecipientInfo2*</td><td>Das lokale Krypto-Modul verschlüsselt den im 12. Schritt ermittelten symmetrischen Schlüssel Kenc&#x27;- mit dem asymmetrischen öffentlichen Schlüssel des Nutzers Kpub2*. Das Ergebnis ist eine Struktur RecipientInfo2*.</td></tr><tr><td>15.</td><td>CreateRecipientInfos(RecipientInfo1*, RecipientInfo2*) → RecipientInfos*</td><td>Das lokale Krypto-Modul legt die beiden erzeugten RecipientInfo1* und RecipientInfo2* in eine gemeinsame Struktur RecipientInfos*, inkl. weiterer Daten, wie z. B. Schlüsselverschlüsselungsalgorithmus etc..</td></tr><tr><td>16.</td><td>Return(RecipientInfos*)</td><td>Das lokale Krypto-Modul liefert die neu erzeugte Struktur RecipientInfos* an den XML-Adapter zurück.</td></tr><tr><td>17.</td><td>Schritte 45. - 71., in Abbildung 15</td><td>Es erfolgt die Migration der Daten in ein neues D-AIP und entsprechend neue Z-AIPs (im Sinne von Kap. 3.4.8.1).</td></tr><tr><td>18.</td><td>Return(AOIDs*)</td><td>Der XML-Adapter erstellt eine Liste AOIDs* mit dem Bezug zur ursprünglichen auf die neuen AOIDs (z. B. AOID → AOID*) und übergibt diese Liste an die Applikation zurück, um die ursprünglichen AOIDs zu ersetzen.</td></tr><tr><td>19.</td><td>Return(AOIDs*)</td><td>Die Applikation liefert die im 18. Schritt erstellte Liste AOIDs* an das Überwachungssystem zurück.</td></tr></table>

Tabelle 9: Erneuerung der asymmetrischen Schlüssel - Beschreibung zur Abbildung 15

# 3.4.9 Änderung der Zugriffsberechtigung inkl. Entfernung der alten Zugriffsberechtigung

Die Änderung der Zugriffsberechtigung muss in Abhängigkeit von deren Art unterschiedlich erfolgen:

- Erweiterung der vorhandenen Zugriffsberechtigung – siehe Kap. 3.4.9.1,

- Einschränkung der vorhandenen Zugriffsberechtigung – siehe Kap. 3.4.9.2.

## 3.4.9.1 Erweiterung der Zugriffsberechtigung

Da in diesem Falle ausschließlich neue Berechtigungen dazukommen, besteht nicht das in A.15 zitierte Risiko eines unbefugten Zugriffs. Dementsprechend ist es hinreichend, die zu betreffenden D-AIP korrespondierenden Z-AIPs mit Hilfe der ArchiveUpdate-Funktion zu erweitern. Die letzte Version der entsprechenden Z-AIPs steuert den aktuellen Zugriff auf die passenden Anteile des tangierten D-AIP.

Die nachfolgende Abbildung 17 stellt einen exemplarischen Ablauf einer Zugriffsberechtigungserweiterung dar.

<!-- page: 61 -->

![Figure](images/image_000017_b0df5335192c1f21.png)

Die nachfolgende Tabelle 10 beschreibt die einzelnen Schritte, dargestellt in der Abbildung 17.

<table><tr><td>Nr.</td><td>Aufruf</td><td>Beschreibung</td></tr><tr><td>1.</td><td>ExtendAccess(AOID, Kpub3)</td><td>Der Nutzer initiiert in der Applikation die Erweiterung der Zugriffsberechtigung für D-AIP mit der AOID AOID für den Inhaber des öffentlichen Schlüssels Kpub3.</td></tr><tr><td>2.</td><td>ExtendAccess (AOID, Kpub3)</td><td>Die Applikation initiiert im XML-Adapter die Erweiterung der Zugriffsberechtigung für D-AIP mit der AOID AOID für den Inhaber des öffentlichen SchlüsselsKpub3.</td></tr><tr><td>3.</td><td>Schritte 4. - 21., in Abbildung 15</td><td>Es werden die Schritte 4. bis 22. in der Abbildung 15 ausgeführt. Die benötigten Daten werden aus den D-AIP (AOID) und zugehörigen Z-AIPs (ReAOID und ReAOID&#x27;) ermittelt, insbesondere:ReXAIP - Z-AIP mit dem RecipientInfo-Element,ReXAIP&#x27; - Z-AIP mit dem RecipientInfo-Element,RecipientInfos - Zugriffsberechtigung für Version V001,RecipientInfos&#x27; - Zugriffsberechtigung für die Version V002.</td></tr><tr><td>4.</td><td>EncryptRequest(ExtAK, RecipientInfos, Kpub3)</td><td>Der XML-Adapter ruft die Encrypt-Funktion an der TR-S.3&#x27;-Schnittstelle des lokalen Krypto-Moduls auf und übergibt das zu erweiternden RecipientInfos-Element sowie die zusätzlichen asymmetrischen öffentlichen Schlüssel (Zertifikat) Kpub3. Das ExtAK-Attribut signalisiert dem lokalen Krypto-Modul gegenüber, dass es sich um die Erweiterung der Zugriffsberechtigung handelt.</td></tr></table>

<!-- page: 62 -->

<table><tr><td>Nr.</td><td>Aufruf</td><td></td><td>Beschreibung</td></tr><tr><td>5.</td><td>DecryptSymKey(RecipientInfos, Kpriv1) → Kenc</td><td></td><td>Das lokale Krypto-Modul entschlüsselt ein RecipientInfo-Element aus dem RecipientInfos-Element mit dem vorhandenen privaten asymmetrischen Schlüssel Kpriv1\( ^{21} \) und ermittelt den symmetrischen Schlüssel Kenc.</td></tr><tr><td>6.</td><td>EncryptSymKey(Kenc, Kpub3) → RecipientInfo3</td><td></td><td>Das lokale Krypto-Modul verschlüsselt den im 5. Schritt ermittelten symmetrischen Schlüssel Kenc mit dem asymmetrischen öffentlichen Schlüssel Kpub3. Das Ergebnis ist eine Struktur RecipientInfo3.</td></tr><tr><td>7.</td><td>ExtendRecipientInfos(RecipientInfos, RecipientInfo3) → RecipientInfos*</td><td></td><td>Das lokale Krypto-Modul legt die im 6. Schritt ermittelte Struktur RecipientInfo3 in dem RecipientInfos-Element zusätzlich ab. Es entsteht ein neues RecipientInfos*-Element, das die erweiterte Zugriffsberechtigung abbildet.</td></tr><tr><td>8.</td><td>Return(RecipientInfos*)</td><td></td><td>Das lokale Krypto-Modul liefert das neu erzeugte RecipientInfos*-Element an den XML-Adapter zurück.</td></tr><tr><td>9.</td><td>EncryptRequest(ExtAK, RecipientInfos&#x27;, Kpub3)</td><td></td><td>Der XML-Adapter ruft die Encrypt-Funktion an der TR-S.3&#x27;-Schnittstelle des lokalen Krypto-Moduls auf und übergibt das zu erweiternden RecipientInfos&#x27;-Element sowie die zusätzlichen asymmetrischen öffentlichen Schlüssel (Zertifikat) Kpub3. Das ExtAK-Attribut signalisiert dem lokalen Krypto-Modul gegenüber, dass es sich um die Erweiterung der Zugriffsberechtigung handelt.</td></tr><tr><td>10.</td><td>DecryptSymKey(RecipientInfos&#x27;, Kpriv1) → Kenc&#x27;</td><td></td><td>Das lokale Krypto-Modul entschlüsselt ein RecipientInfo-Element aus dem RecipientInfos&#x27;-Element mit dem vorhandenen privaten asymmetrischen Schlüssel Kpriv1&#x27;2 und ermittelt den symmetrischen Schlüssel Kenc&#x27;.</td></tr><tr><td>11.</td><td>EncryptSymKey(Kenc&#x27;, Kpub3) → RecipientInfo3&#x27;</td><td></td><td>Das lokale Krypto-Modul verschlüsselt den im 10. Schritt ermittelten symmetrischen Schlüssel Kenc&#x27; mit dem asymmetrischen öffentlichen Schlüssel Kpub3. Das Ergebnis ist eine Struktur RecipientInfo3&#x27;.</td></tr><tr><td>12.</td><td>ExtendRecipientInfos(RecipientInfos&#x27;, RecipientInfo3&#x27;) → RecipientInfos*</td><td></td><td>Das lokale Krypto-Modul legt die im 12. Schritt ermittelte Struktur RecipientInfo3&#x27; in dem RecipientInfos&#x27;-Element zusätzlich ab. Es entsteht ein neues RecipientInfos&#x27;*-Element, das die erweiterte Zugriffsberechtigung abbildet.</td></tr><tr><td>13.</td><td>Return(RecipientInfos*)</td><td></td><td>Das lokale Krypto-Modul liefert das neu erzeugte RecipientInfos&#x27;*-Element an den XML-Adapter zurück.</td></tr><tr><td>14.</td><td>BaueRecipXAIP(RecipientInfos*, ReXAIP+) → DReXAIP*</td><td></td><td>Der XML-Adapter erzeugt ein DReXAIP*, um die Version V002 im Z-AIP ReXAIP+ mit dem im 8. Schritt empfangenen RecipientInfo*-Element abzulegen und somit die gewünschte Zugriffsrechteerneuerung zu finalisieren.</td></tr></table>

<!-- page: 63 -->

<table><tr><td>Nr.</td><td>Aufruf</td><td></td><td>Beschreibung</td></tr><tr><td colspan="3">15. ArchiveUpdateRequest(DReXAIP*)</td><td>Der XML-Adapter ruft die ArchiveUpdate-Funktion an der TR-S.4-Schnittstelle des zentralen ArchiSafe-Moduls auf und übergibt das im 14. Schritt erzeugte DReXAIP*.Ab hier wird der Standardablauf angewandt, vgl. [TR-ESOR], Kap. 7.5.2, Schritt 5.</td></tr><tr><td colspan="3">16. Return(V002)</td><td>Das zentrale ArchiSafe-Modul bestätigt die erfolgreiche Aktualisierung des Z-AIP mit der AOID ReAOID. Das entstandene ReXAIP* beinhaltet zwei Versionen: V001 und V002.</td></tr><tr><td colspan="3">17. BaueRecipXAIP(RecipientInfos*, ReXAIP&#x27;+) → DReXAIP*</td><td>Der XML-Adapter erzeugt ein DReXAIP&#x27;*, um die Version V002 im Z-AIP ReXAIP&#x27;+ mit dem im 13. Schritt empfangenen RecipientInfo&#x27;*-Element abzulegen und somit die gewünschte Zugriffsrechteerneuerung zu finalisieren</td></tr><tr><td colspan="3">18. ArchiveUpdateRequest(DReXAIP&#x27;*)</td><td>Der XML-Adapter ruft die ArchiveUpdate-Funktion an der TR-S.4-Schnittstelle des zentralen ArchiSafe-Moduls auf und übergibt das im 14. Schritt erzeugte DReXAIP&#x27;*.Ab hier wird der Standardablauf angewandt, vgl. [TR-ESOR], Kap. 7.5.2, Schritt 5.</td></tr><tr><td colspan="3">19. Return(V002)</td><td>Das zentrale ArchiSafe-Modul bestätigt die erfolgreiche Aktualisierung des Z-AIP mit der AOID ReOID&#x27;. Das entstandene ReXAIP&#x27;* beinhaltet zwei Versionen: V001 und V002.</td></tr><tr><td colspan="3">20. Return(OK)</td><td>Alle relevanten Z-AIPs (ReXAIP und ReXAIP&#x27;) wurden erfolgreich aktualisiert. Es entstand eine neue Zugriffsberechtigung mit dem öffentlichen Schlüssel Kpub3. Der XML-Adapter bestätigt gegenüber der Applikation den erfolgreichen Abschluss der Operation.</td></tr><tr><td colspan="3">21. Return(OK)</td><td>Die Applikation bestätigt dem Nutzer die erfolgreiche Erweiterung der Zugriffsberechtigung.</td></tr></table>

Tabelle 10: Erweiterung der Zugriffsberechtigung - Beschreibung zur Abbildung 17.

## 3.4.9.2 Einschränkung der Zugriffsberechtigung

In diesem Fall kommt das in A.15 zitierte Risiko zur Geltung und es gelten daher die Anforderungen A.17 und A.18.

Die nachfolgende Abbildung 18 zeigt einen beispielhaften Ablauf einer Zugriffsberechtigungseinschränkung, in dem einem Nutzer (einer Rolle) mit dem öffentlichen Schlüssel Kpub2 der Zugriff auf das D-AIP LXAIP++' entzogen wird.

<!-- page: 64 -->

![Figure](images/image_000018_f9d1cffa9c717041.png)

Die nachfolgende Tabelle 11 beschreibt die einzelnen Schritte, dargestellt in der Abbildung 18.

<table><tr><td>Nr.</td><td>Aufruf</td><td>Beschreibung</td></tr><tr><td>1.</td><td>LimitAccess(AOID, Kpub1)</td><td>Der Nutzer initiiert in der Applikation die Einschränkung der Zugriffsberechtigung für D-AIP mit der AOID AOID für den Inhaber des öffentlichen Schlüssels Kpub2.</td></tr><tr><td>2.</td><td>LimitAccess (AOID, Kpub1)</td><td>Die Applikation initiiert im XML-Adapter die Einschränkung der Zugriffsberechtigung für D-AIP mit der AOID AOID für den Inhaber des öffentlichen Schlüsselse Kpub2.</td></tr><tr><td>3.</td><td>Schritte 4.-30, in Abbildung 15</td><td>Es werden die Schritte 4. bis 30. in der Abbildung 15 ausgeführt. Die benötigten Daten werden aus den D-AIP (AOID) und zugehörigen Z-AIPs (ReAOID und ReAOID&#x27;) ermittelt, insbesondere:D – Klartextdokument D,D – Klartextdokument D&#x27;,RecipientInfos – Zugriffsberechtigung für Version V001 von LXAIP++&#x27;,RecipientInfos&#x27; – Zugriffsberechtigung für die Version V002 von LXAIP++&#x27;.</td></tr><tr><td>4. EncryptRequest(D, Kpub1)</td><td></td><td>Der XML-Adapter ruft die Encrypt-Funktion an der TR-S.3&#x27;-Schnittstelle des lokalen Krypto-Moduls auf und übergibt das Klartextdokument D und den asymmetrischen öffentlichen Schlüssel (Zertifikat) Kpub1. Der asymmetrische Schlüssel Kpub2 fehlt.</td></tr><tr><td>5. GenSymKey() → Kenc*</td><td></td><td>Das lokale Krypto-Modul generiert einen neuen symmetrischen Schlüssel Kenc*.</td></tr></table>

<!-- page: 65 -->

<table><tr><td>Nr.</td><td>Aufruf</td><td>Beschreibung</td></tr><tr><td>6.</td><td>Encrypt(D, Kenc*) → Denc*</td><td>Das lokale Krypto-Modul verschlüsselt das Klartextdokument D mit dem im 5. Schritt neu generierten symmetrischen Schlüssel Kenc*. Es entsteht das verschlüsselte Klartextdokument Denc*.</td></tr><tr><td>7.</td><td>EncryptSymKey(Kenc*, Kpub1) → RecipientInfo1*</td><td>Das lokale Krypto-Modul verschlüsselt den generierten symmetrischen Verschlüsselungsschlüssel Kenc* mit dem asymmetrischen öffentlichen Schlüssel des Nutzers Kpub1. Das Ergebnis ist eine Struktur RecipientInfo1*.</td></tr><tr><td>8.</td><td>CreateRecipientInfos(RecipientInfo1*) → RecipientInfos*</td><td>Das lokale Krypto-Modul legt das im 7. Schritt erzeugte RecipientInfo1* in eine Struktur RecipientInfos*, inkl. weiterer Daten, wie z. B. Algorithmus für die Schlüsselverschlüsselung, ab.</td></tr><tr><td>9.</td><td>Return(Denc*, RecipientInfos*)</td><td>Antwort auf den 4. Schritt: Das lokale Krypto-Modul liefert das verschlüsselte Dokument D als Denc* und die korrespondierende RecipientInfo-Struktur RecipientInfos* als Zugriffsberechtigung an den XML-Adapter zurück.</td></tr><tr><td>10.</td><td>EncryptRequest(D&#x27;, Kpub1)</td><td>Der XML-Adapter ruft die Encrypt-Funktion an der TR-S.3&#x27;-Schnittstelle des lokalen Krypto-Moduls auf und übergibt das Klartextdokument D&#x27; und den asymmetrischen öffentlichen Schlüssel (Zertifikat) Kpub1. Der asymmetrische Schlüssel Kpub2 fehlt.</td></tr><tr><td>11.</td><td>GenSymKey() → Kenc*</td><td>Das lokale Krypto-Modul generiert einen neuen symmetrischen Schlüssel Kenc*.</td></tr><tr><td>12.</td><td>Encrypt(D&#x27;, Kenc* ) → Denc*</td><td>Das lokale Krypto-Modul verschlüsselt das Klartextdokument D&#x27; mit dem im 11. Schritt neu generierten symmetrischen Schlüssel Kenc*. Es entsteht das verschlüsselte Klartextdokument Denc*.</td></tr><tr><td>13.</td><td>EncryptSymKey(Kenc*, Kpub1) → RecipientInfo1*</td><td>Das lokale Krypto-Modul verschlüsselt den generierten symmetrischen Verschlüsselungsschlüssel Kenc* mit dem asymmetrischen öffentlichen Schlüssel des Nutzers Kpub1. Das Ergebnis ist eine Struktur RecipientInfo1*.</td></tr><tr><td>14.</td><td>CreateRecipientInfos(RecipientInfo1*) → RecipientInfos*</td><td>Das lokale Krypto-Modul legt das im 13. Schritt erzeugte RecipientInfo1* in eine Struktur RecipientInfos*, inkl. weiterer Daten, wie z. B. Algorithmus für die Schlüsselverschlüsselung, ab.</td></tr><tr><td>15.</td><td>Return(Denc*, RecipientInfos*)</td><td>Antwort auf den 10. Schritt: Das lokale Krypto-Modul liefert das verschlüsselte Dokument D\ als Denc* und die korrespondierende RecipientInfo-Struktur RecipientInfos* als Zugriffsberechtigung an den XML-Adapter zurück.</td></tr></table>

<!-- page: 66 -->

<table><tr><td>Nr.</td><td>Aufruf</td><td>Beschreibung</td></tr></table>

16. Schritte 45. - 71., in Abbildung 15

Es erfolgt die Migration der Daten in ein neues D-AIP und in die entsprechend neuen Z-AIPs (im Sinne von Kap. 3.4.8.1).

17. Return(OK)

Der XML-Adapter bestätigt die erfolgreiche Durchführung der Zugriffseinschränkungsoperation gegenüber der Applikation.

18. Return(OK)

Die Applikation bestätigt die erfolgreiche Durchführung der Zugriffseinschränkungsoperation gegenüber dem Nutzer.

Tabelle 11: Einschränkung der Zugriffsberechtigung – Beschreibung zur Abbildung 18.

## 3.5 Profilierung der verwendeten Schnittstellen [TR-ESOR-E]

Die in der Abbildung 3 für die TR-S.4 und in der Abbildung 4 für TR-S.512 in [TR-ESOR-E], Kap. 2 dargestellte Umsetzung der jeweiligen IT-Referenzarchitektur auf Basis des eCard-API-Frameworks ist nachfolgend um die Aspekte dieses Profils in der Abbildung 19 erweitert und in der Abbildung 20 dargestellt worden.

### Hinweis!

Um die Lesbarkeit zu verbessern, sind die in diesem Profil zusätzlich definierten Artefakte in der Farbe Lila und die angepassten Artefakte in der Farbe Grün abgebildet. Die konkrete Ausgestaltung ist den nachfolgenden Kapiteln zu entnehmen.

![Figure](images/image_000019_6259a62fcba867ff.png)

<!-- page: 67 -->

![Figure](images/image_000020_fb187b542b702f8a.png)

# Hinweis!

Die in diesem Dokument zusätzlich eingeführten XML-Datenstrukturen wurden im folgenden Namensraum definiert: xmlns:enc=http://www.bsi.bund.de/tr-esor/enc (vgl. hierzu Kap. 7).

## 3.5.1 Die Schnittstelle TR-S.3'

Die Schnittstelle TR-S.3' des lokalen Krypto-Moduls setzt auf die Definition der Schnittstelle TR-S.3 (vgl. Kap. 5.3, [TR-ESOR-E]) auf und wird um die folgenden Funktionen erweitert:

(1) Verschlüsselung von Daten: Encrypt-Funktion (vgl. Kap. 3.5.1.1),

(2) Entschlüsselung von verschlüsselten Daten: Decrypt-Funktion (vgl. Kap. 3.5.1.2).

Die beiden Funktionen orientieren sich an den entsprechenden Funktionen aus dem eCardAPI-Framework gem. [eCard-2], Kap. 3.3.

### 3.5.1.1 Encrypt-Funktion: Verschlüsselung von Daten

Zur Verschlüsselung der Daten ist in TR-S.3' (vgl. Abbildung 1 und Abbildung 2) die Anfrage EncryptRequest und die Antwort EncryptResponse aus [eCard-2], Kap. 3.3.1 vorgesehen.

<!-- page: 68 -->

# 3.5.1.1.1 EncryptRequest

<table><tr><td>Name</td><td>EncryptRequest</td></tr><tr><td>Beschreibung</td><td>Mit Hilfe der Encrypt-Funktion werden im Sinne dieser Profilierung folgende Anwendungsfälle ausgelöst:(1) Verschlüsselung\( ^{23} \) von Klartextdokumenten und entsprechende Vorbereitung der zugehörigen RecipientInfos-Elemente (vgl. Kap. 3.6.1 und Schritte 1 bis 8 in der Abbildung 8),(2) Neuverschlüsselung von RecipientInfo-Elementen bei der Erneuerung der asymmetrischen Zugriffsberechtigungsschlüssel (vgl. Kap. 3.4.8.2)(3) Erweiterung der korrespondierenden RecipientInfos-Elemente bei der Erweiterung der Zugriffsberechtigung (vgl. Kap. 3.4.9.1)</td></tr><tr><td>Details</td><td>Der Eingabeparameter EncryptRequest im Kontext der TR-S.3&#x27;-Schnittstelle weist folgenden Aufbau auf und kann wie folgt parametrisiert werden.</td></tr></table>

$ ^{23} $  Die zu verwendenden kryptographischen Algorithmen (inkl. Längeneingaben) können per Konfiguration festgelegt werden.

<!-- page: 69 -->

<table><tr><td>Name</td><td>Beschreibung der EncryptRequest-Parameter</td></tr><tr><td>dss:OptionalInputs</td><td>Das optionale Element dss:OptionalInputs muss vorhanden sein und beinhaltet folgende weitere Elemente:Das optionale TRESOREncMode-Element, das die Art der Verschlüsselungsoperation definiert (siehe Beschreibung weiter oben).TRESOREncModeEs können folgende Parameter definiert werden:http://www.bsi.bund.de/DE/tr-esor/enc-mode/encdoc - definiert das o.g. Szenario (1) und stellt die Standartbelegung dar,http://www.bsi.bund.de/DE/tr-esor/enc-mode/renasym - definiert das o.g. Szenario (2),http://www.bsi.bund.de/DE/tr-esor/enc-mode/extacces - definiert das o.g. Szenario (3).Wenn dieses Element fehlt, dann wird das Szenario (1) durchgeführt. Abhängig vom gewählten Szenario werden folgende weitere Elemente übergeben:Szenario (1):Das xaip:certificateValues-Pflichtelement, das die X.509-Zertifikate der Zugriffsberechtigten Rollen enthält:Es dürfen hier ausschließlich die Elemente EncapsulatedX509Certificate verwendet werden.Szenario (2):Das RecipientInfos-Pflichtelement, das die akt. Zugriffsberechtigung enthält,Das xaip:certificatesValues-Pflichtelement, das die neuen Zertifikate enthält.Die Anzahl der RecipientInfo-Elemente und der EncapsulatedX509Certificate-Elemente aus dem xaip:certificatesValues-Element muss gleich sein.Szenario (3):Das RecipientInfos-Pflichtelement, das die akt. Zugriffsberechtigung enthält,Das xaip:certificatesValues-Pflichtelement, das die zusätzlichen Zertifikate enthält.</td></tr></table>

<!-- page: 70 -->

<table><tr><td>Name</td><td>Beschreibung der EncryptRequest-Parameter</td></tr><tr><td>dss:InputDocuments</td><td>Esmuss ausschließlich im Szenario (1) ein DocumentsToBeEncrypted-Element mitmindestenseinem Klartextdokument (als TRESOREncDocument-Element abgelegt), dessen Zugriffsbestimmung gem. den Vorgaben aus dem xaip:certificateValues-Element geregelt werdenmüssen, enthalten werden. Das TRESOREncDocument-Element beinhaltet entweder die binären Daten innerhalb vom InlineDocument-Element oder eine Referenz auf zuvor hochgeladenen Daten innerhalb vom asi:DataObjectReference-Element (vgl. hierzu [TR-ESOR-F], Kap. 3.2.1).Das id-Attribut identifiziert eindeutig ein Klartextdokument und wird mit dem korrespondierenden verschlüsselten Dokument zurückgegeben.</td></tr></table>

# 3.5.1.1.2 EncryptResponse

<table><tr><td>Name</td><td>EncryptResponse</td></tr><tr><td>Beschreibung</td><td>Als Antwort auf einen EncryptRequest (vgl. Kap. 3.5.1.1.1) wird von der TR-S.3&#x27;-Schnittstelle des lokalen Krypto-Moduls zu jedem übergebenen Klartextdokument D eine verschlüsselte Version Denc zurückgeliefert. Darüber hinaus wird eine Instanz des RecipientInfos-Elements zurückgeleitet, mit deren Hilfe die Zugriffsberechtigung auf die verschlüsselten Dokumente geregelt wird.Wenn die Anfrage nicht erfolgreich ausgeführt werden kann, muss eine Fehlermeldung zurückgegeben werden.</td></tr><tr><td>Name</td><td>Der EncryptResponse-Ausgabeparameter weist folgenden Aufbau auf und wird wie folgt parametrisiert.</td></tr></table>

<table><tr><td>Name</td><td>Beschreibung der EncryptResponse- Ausgabeparameter</td></tr><tr><td>dss:Result</td><td>Enthält die Statusinformationen und ggf. die Fehler zu einer durchgeführten Aktion. Die Struktur dieses Elements und die möglichen Fehlercodes sind in Abs. 4.1.2 von [eCard-1] und in Abs. 3.2.1 von [eCard-2] beschrieben.</td></tr></table>

<!-- page: 71 -->

<table><tr><td>Name</td><td>Beschreibung der EncryptResponse- Ausgabeparameter</td></tr><tr><td>dss:OptionalOutputs</td><td>Das optionale dss:OptionalOutputs-Element muss im Erfolgsfall vorhanden sein und enthält, in Abhängigkeit von dem ausgeführten Szenario, folgende Elemente:• Szenario (1):○ Das RecipientInfos-Element muss vorhanden sein,○ Das EncryptedDocuments-Element, das die verschlüsselten Klartextdokumente enthält muss enthalten sein:Die verschlüsselten Daten werden innerhalb des TRESOREncDocument-Element binäre als InlineDocument-Element, oder als Referenz auf diese innerhalb vom asic:DataObjectReference-Element (vgl. [TRESOR_F], Kap. 3.2.1) abgelegt.Das optionale EncryptionAlgorithm-Attribut kann einen Hinweis auf die verwendete Verschlüsselungsart beinhalten. Der Wert des id-Attributs wird aus dem zugehörigen DocumentToBeEncrypted-Element kopiert.Szenario (2):○ Ein RecipientInfos-Element mit erneuerten Zugriffsberechtigungen muss zurückgegeben werden.Szenario (3):○ Ein RecipientInfos-Element mit den entsprechenden RecipientInfo-Elementen für die zusätzliche Zugriffsberechtigungen (Zertifikate) muss zurückgegeben werden.</td></tr><tr><td>dss:Result</td><td>Statusinformationen und Fehler beim Aufruf der Funktion Delete-Funktion (vgl. [eCard-1] Abs. 4.1 und Abs. 4.2).</td></tr></table>

<table><tr><td>Name</td><td>Fehlercode in Result für EncryptResponse</td></tr><tr><td>ResultMajor</td><td>/resultmajor#ok/resultmajor#error</td></tr><tr><td>ResultMinor</td><td>Siehe [eCard-2], Kap. 3.3.1.</td></tr></table>

<!-- page: 72 -->

# 3.5.1.2 Decrypt-Funktion: Entschlüsselung von verschlüsselten Daten

Zur Entschlüsselung der verschlüsselten Daten ist in TR-S.3' (vgl. Abbildung 1 und Abbildung 2) die Anfrage DecryptRequest und die Antwort DecryptResponse aus [eCard-2], Kap. 3.3.2 vorgesehen.

## 3.5.1.2.1 DecryptRequest

<table><tr><td>Name</td><td>DecryptRequest</td></tr><tr><td>Beschreibung</td><td>Mit Hilfe der Decrypt-Funktion wird im Sinne dieser Profilierung die Entschlüsselung von zuvor lokal verschlüsselten Klartextdokumenten initiiert.</td></tr><tr><td>Details</td><td>Der Eingabeparameter DecryptRequest im Kontext der TR-S.3&#x27;-Schnittstelle weist folgenden Aufbau auf und kann wie folgt parametrisiert werden.</td></tr></table>

<table><tr><td>Name</td><td>Beschreibung der DecryptRequest- Eingabeparameter</td></tr><tr><td>dss:OptionalInputs</td><td>Das optionale Element dss:OptionalInputs muss vorhanden sein und beinhaltet folgende weitere Elemente:Das RecipientInfos-Pflichtelement, das die akt. Zugriffsberechtigungen enthält.</td></tr><tr><td>dss:InputDocuments</td><td>Das optionale dss:InputDocuments-Element muss vorhanden sein und beinhaltet das EncryptedDocuments-Element, das die einzelnen verschlüsselten Klartextdokumente (jeweils als ein TRESOREncDocument-Element kodiert) beherbergt:Die verschlüsselten Daten werden innerhalb des TRESOREncDocument-Element binäre als InlineDocument-Element, oder als Referenz auf diese innerhalb vom asic:DataObjectReference-Element (vgl. [TRESOR_F], Kap. 3.2.1) abgelegt.Das optionale EncryptionAlgorithm-Attribut kann einen Hinweis auf die verwendete Verschlüsselungsart beinhalten.Das obligatorische id-Attribut referenziert eindeutig ein verschlüsseltes Klartextdokument.</td></tr></table>

<!-- page: 73 -->

# 3.5.1.2.2 DecryptResponse

<table><tr><td>Name</td><td>DecryptResponse</td></tr><tr><td>Beschreibung</td><td>Als Antwort auf einen DecryptRequest (vgl. Kap. 3.5.1.2.1) wird von der TR-S.3&#x27;-Schnittstelle des lokalen Krypto-Moduls zu jedem übergebenen verschlüsselten Klartextdokument Denc ein Klartextdokument D zurückgeliefert.Wenn die Anfrage nicht erfolgreich ausgeführt werden kann, muss eine Fehlermeldung zurückgegeben werden.</td></tr><tr><td>Details</td><td>Der DecryptResponse-Ausgabeparameter weist folgenden Aufbau auf und wird wie folgt parametrisiert.</td></tr></table>

<table><tr><td>Name</td><td>dss:Result</td></tr><tr><td>dss:Result</td><td>Enthält die Statusinformationen und die Fehler zu einer durchgeführten Aktion. Die Struktur dieses Elements und die möglichen Fehlercodes sind in Abs. 4.1.2 von [eCard-1] und in Abs. 3.2.1 von [eCard-2] beschrieben.</td></tr><tr><td>dss:OptionalOutputs</td><td>Das optionale dss:OptionalOutputs-Element muss im Erfolgsfall vorhanden sein und enthält das DecryptedDocuments-Element, das die entschlüsselten Klartextdokumente, die jeweils in Form eines TRESOREncDocument-Element abgelegt worden sind:Die Dokumente können entweder binär in einem InlineDocument-Element oder als eine Referenz in einem asic:DataObjectReference-Element (vgl. [TR-ESOR-F], Kap. 3.2.1) abgelegt werden.Der Wert des id-Attributs wird aus dem zugehörigen EncrypteDocument-Element des DecryptRequest-Elements kopiert.</td></tr><tr><td>Statusinformationen und Fehlercodes</td><td>Statusinformationen und Fehler beim Aufruf der Funktion Delete-Funktion (vgl. [eCard-1] Abs. 4.1 und Abs. 4.2).</td></tr></table>

<!-- page: 74 -->

<table><tr><td>Name</td><td>dss:Result</td></tr><tr><td>Name</td><td>Fehlercode</td></tr><tr><td>ResultMajor</td><td>/resultmajor#ok/resultmajor#error</td></tr><tr><td>ResultMinor</td><td>Siehe [eCard-2], Kap. 3.3.1.</td></tr></table>

# 3.5.2 Schnittstelle des lokalen Up-Download-Moduls

Gem. [TR-ESOR-E], Kap. 6 liegt die konkrete Ausgestaltung der Upload/Download-Schnittstelle in Verantwortung eines Herstellers und es werden lediglich die wichtigsten zu beachtenden Aspekte dargelegt.

Um den in Kap. 3.4.6 definierten Prozess umsetzen zu können, muss die lokale Upload/Download-Schnittstelle eine zusätzliche Delete-Funktion enthalten. Die wichtigsten Aspekte dieser Funktion sind dem Kap. 3.5.2.1 zu entnehmen.

## 3.5.2.1 Delete-Funktion

Mit Hilfe der Delete-Funktion der lokalen Upload/Download-Schnittstelle können die zuvor unter der Verwendung der Upload-Funktion hochgeladenen Dateien (vgl. hierzu [TR-ESOR-E], Kap. 6.1) gelöscht werden.

### 3.5.2.1.1 DeleteRequest

<table><tr><td>Name</td><td>DeleteRequest</td></tr><tr><td>Beschreibung</td><td>Mit Hilfe des DeleteRequest wird (werden) ein (oder mehrere) zuvor im lokalen ECM/Langzeitspeicher gespeichertes(e) und in einem LXAIP referenziertes/-en, lokales/-en Datenobjekt(e) gelöscht.</td></tr><tr><td>Details</td><td>Folgende Darstellung einer möglichen Delete-Anfrage in Form des DeleteRequest-Elements stellt eine Empfehlung für die Umsetzung dar.</td></tr></table>

<table><tr><td>Name</td><td>Beschreibung von DeleteRequest</td></tr><tr><td>dss:OptionalInputs</td><td>Das optionale Element dss:OptionalInputs ist nicht vorhanden.</td></tr><tr><td>asic:DataObjectReference</td><td>Enthält mindestens eine Instanz des asic:DataObjectReference-Elements gem. [TR-ESOR-F], Kap. 3.2.1, welches das zuvor übermittelte und im zugehörigen LXAIP referenzierte lokale Datenobjekt eindeutig beschreibt.</td></tr></table>

<!-- page: 75 -->

# 3.5.2.1.2 DeleteResponse

<table><tr><td>Name</td><td>DeleteResponse</td></tr><tr><td>Beschreibung</td><td>Als Antwort auf eine DeleteRequest (vgl. Kap. 3.5.2.1.1) wird von der lokalen Upload/Download-Schnittstelle zu jedem, mit einer Instanz des asic:DataObjectReference-Elements angefragten lokalen Datenobjekt, der Status der erfolgten Löschoperation zurückgeliefert.Wenn die Anfrage nicht erfolgreich ausgeführt werden kann, muss eine Fehlermeldung zurückgegeben werden.</td></tr><tr><td>Details</td><td>Folgende Darstellung einer möglichen DeleteResponse in Form des DeleteResponse-Elements stellt eine Empfehlung für die Umsetzung im Falle eines Fehlers dar.</td></tr></table>

<table><tr><td>Name</td><td>Spezifikation des DeleteResponse-Elements</td></tr><tr><td>dss:Result</td><td>Enthält die Statusinformationen und ggf. die Fehlermeldung zu einer durchgeführten Aktion. Die Struktur dieses Elements und die möglichen Fehlercodes sind in Abs. 4.1.2 von [eCard-1] und in Abs. 3.2.1 von [eCard-2] beschrieben.</td></tr><tr><td>dss:OptionalOutputs</td><td>Das optionale dss:OptionalOutputs-Element ist nicht vorhanden.</td></tr><tr><td>Statusinformationen und Fehler</td><td>Statusinformationen und Fehler beim Aufruf der Funktion Delete-Funktion (vgl. [eCard-1] Abs. 4.1 und Abs. 4.2).</td></tr></table>

<table><tr><td>Fehlercode-Name</td><td>Fehlercodes für DeleteResponse</td></tr><tr><td>ResultMajor</td><td>/resultmajor#ok/resultmajor#error</td></tr><tr><td>ResultMinor</td><td>/resultminor/arl/unknownDataObjectReference</td></tr></table>

<!-- page: 76 -->

# 3.5.3 Schnittstelle TR-S.5'

Die TR-S.5-Schnittstelle bietet gem. [TR-ESOR-E], Kap. 5.4 folgende Funktionen an:

- ArchiveRetrieval

- ArchiveDeletion

- ArchiveData.

Um die Löschung der lokal abgelegten Klartextdokumente an der TR-S.5'-Schnittstelle aus dem lokalen ECM/Langzeitspeicher zu ermöglichen, wird der in [TR-ESOR-E], Kap. 5.4.3 definierte ArchiveDeletionRequest-Eingabeparameter der ArchiveDeletion-Funktion entsprechend profiliert

## 3.5.3.1 Eingabeparameter: ArchiveDeletionRequest

<table><tr><td>Name</td><td colspan="2">ArchiveDeletionRequest</td></tr><tr><td rowspan="2">Beschreibung</td><td colspan="2">Mit Hilfe der ArchiveDeletionRequest-Anfrage wird ein (oder mehrere) zuvor im lokalen ECM/Langzeitspeicher und in einem LXAIP referenziertes/-en lokales/-en Datenobjekt(e) aus dem lokalen ECM/Langzeitspeicher gelöscht werden.</td></tr><tr><td colspan="2">Der Eingabeparameter ArchiveDeletionRequest weist folgende Aufbau auf und wird in dem hier beschriebenen Anwendungsfall wie folgt parametrisiert.</td></tr><tr><td rowspan="4"></td><td>Name</td><td>Beschreibung</td></tr><tr><td>dss:OptionalInputs</td><td>Das optionale Element dss:OptionalInputsmuss vorhanden sein und muss mindestens eine Instanz des asic:DataObjectReference-Elements gem. [TR-ESOR-F], Kap. 3.2.1 beinhalten, das das zuvor übermittelte und im zugehörigen LXAIP referenzierte lokale Datenobjekt eindeutig beschreibt, das gelöscht werden soll.</td></tr><tr><td>tr:AOID</td><td>Dieses verpflichtende Element muss vorhanden sein und muss leer sein.</td></tr></table>

# 3.6 Profilierung der notwendigen Datenformate [TR-ESOR-F]

In diesem Kapitel werden zusätzliche Datenformate definiert, die für die Umsetzung der im Kap. 3.4 beschriebenen fachlichen Prozesse benötigt werden. Es werden dabei die im Kap. 3.3 dargelegten Konzepte konkretisiert und die bestehende XAIP-Definition (XML-Schema) erweitert.

## Hinweis!

Die in diesem Dokument zusätzlich eingeführten XML-Datenstrukturen wurden im folgenden Namensraum definiert: xmlns:enc=http://www.bsi.bund.de/tr-esor/enc (vgl. hierzu Kap. 7).

<!-- page: 77 -->

# 3.6.1 Rollenreferenzen für Zugriffssteuerung

Eine Rollenreferenz beinhaltet eine eindeutige Referenz auf ein PKI-Zertifikat, das für die asynchrone Verschlüsselung des symmetrischen Schlüssels, mit dem das korrespondierende Dokument verschlüsselt worden ist, verwendet wurde (vgl. auch Kap. 3.3). In der Abbildung 21 wird die Definition der Rollenreferenz als xaip:RecipientInfo-Element dargestellt.

![Figure](images/image_000021_a525ecdfb61e4ec5.png)

Das xaip:RecipientInfos-Element enthält folgende Elemente:

<RecipientInfo> [required, unbounded]

Das <RecipientInfo>-Element beschreibt eine Referenz auf ein Zertifikat, mit dem der für die symmetrische Verschlüsselung des korrespondierenden Dokuments verwendeten symmetrische Schlüssel Kenc verschlüsselt worden ist.

Die Struktur eines xaip:RecipientInfo-Elements ist wie folgt definiert:

<X509IssuerName> [required]

Das <X509IssuerName>-Element beinhaltet den Namen der Herausgeber des zugehörigen Zertifikats, z. B.: „CN=PCA-1-Verwaltung-03, O=PKI-1-Verwaltung, C=DE“

<X509SerialNumber> [required]

Das <X509SerialNumber>-Element beinhaltet die Seriennummer des zugehörigen Zertifikats.

<SubjectKeyIdentifier> [optional]

Das <SubjectKeyIdentifier>-Element erlaubt die Identifizierung eines bestimmten Zertifikats (vgl. [RFC3280], Kap. 4.2.1.2).

<AuthorityKeyIdentifier> [optional]

Das <AuthorityKeyIdentifier>-Element beinhaltet eine Referenz zum Zertifikat, mit dessen zugehörigem privaten Schlüssel dieses Zertifikat signiert worden ist (vgl. [RFC3280], Kap. 4.2.1.1).

<!-- page: 78 -->

```xml
<dsig11:X509Digest> [optional]
Das <dsig11:X509Digest>-Element beinhaltet einen Hashwert des Zertifikats.
<EncryptedKey> [optional]
Das <EncryptedKey>-Element beinhaltet den verschlüsselten symmetrischen Schlüssel.
[@RecipientInfoID] [required]
Das <RecipientInfoID>-Attribut beinhaltet einen frei wählbaren Identifikator für diese Instanz des xaip:RecipientInfo-Elements.
[@KeyEncryptionAlgorithm] [optional]
Das <KeyEncryptionAlgorithm>-Attribut beinhaltet eine URI, die den für die Verschlüsselung des symmetrischen Schlüssels verwendete Algorithmus bestimmt, z. B.:
- http://www.w3.org/2001/04/xmlenc#rsa-oaep-mgflp or
- http://www.w3.org/2009/xmlenc11#rsa-oaep, etc.
```

Die Struktur eines AuthorityKeyIdentifier-Elements ist wie folgt definiert:

```xml
<keyIdentifier> [optional]
Das <keyIdentifier>-Element beinhaltet eine Referenz zum Zertifikat der herausgebenden CA (vgl. [RFC3280], Kap. 4.2.1.1).
<authorityCertIssuer> [optional]
Das <authorityCertIssuer>-Element beinhaltet den Namen des Herausgebers des referenzierten Herausgeberzertifikats
<authorityCertSerialNumber> [optional]
Das <authorityCertSerialNumber>-Element beinhaltet die Seriennummer des Herausgeberzertifikats.
```

Die Struktur eines dsig11:X509Digest-Element ist wie nachfolgend definiert:

[@Algorithm] [required]
Das <Algorithm>-Attribut beinhaltet eine URI, die den verwendeten Hashalgorithmus identifiziert, z. B.:
- http://www.w3.org/2001/04/xmlenc#sha512, or
- http://www.w3.org/2007/05/xmldsig-more#sha3-512, etc.

Die Struktur eines EncryptedKey-Elements ist wie folgt definiert:

[@Algorithm] [required]
Das <Algorithm>-Attribut beinhaltet eine URI, die den Algorithmus identifiziert, der für die symmetrische Verschlüsselung verwendet wird.

## 3.6.2 Referenz auf ein Z-AIP

Die Rollenreferenzen für eine Zugriffssteuerung (vgl. Kap. 3.6.1) werden in einem Z-AIP gehalten (vgl. Kap 3.6.3). Aus einem D-AIP (vgl. Kap. 3.6.4) heraus muss auf die korrespondierenden Z-AIPs verwiesen werden. Die Definition, wie ein solcher Verweis aufgebaut wird, ist der Abbildung 22 zu entnehmen.

![Figure](images/image_000022_2b56cffe2c78eb52.png)

Das xaip:AccessControlAIPReference-Element enthält folgende weitere Elemente:

<!-- page: 79 -->

<AOID> [required]

Das <AOID>-Element enthält die AOID von dem korrespondierenden Z-AIP, das das entsprechende xaip:RecipientInfos-Element beherbergt.

<Description> [optional]

Das <Description>-Element kann eine für Menschen lesbare Beschreibung beinhalten.

## 3.6.3 Aufbau eines Z-AIP

Der Aufbau eines Z-AIP wird in der Abbildung 23 beispielhaft dargestellt.

![Figure](images/image_000023_d474edb75072c40d.png)

![Figure](images/image_000024_71f9794e741ae910.png)

## Abbildung 23: Struktur eines Z-AIP – Beispiel (vereinfachte Darstellung)

Das Beispiel-Z-AIP beinhaltet ein dataObject-Element, in dem das RecipientInfos-Element binär gespeichert worden ist. Der in einem credential-Element abgelegte Evidence Record bezieht sich auf das versionManifest-Element in der Version V001 und schützt das RecipientInfos-Element.

Das RecipientInfos-Element beinhaltet zwei RecipientInfo-Elemente, die jeweils die zugriffsberechtigte Rolle durch die X509IssuerName-Element und x509SerialNumber-Element referenzieren. In beiden Fällen weist das KeyEncryptionAlgorithm-Attribut den gleichen Wert auf, nämlich http://www.w3.org/2001/04/xmlenc#rsa-1 5, was der für die Verschlüsselung des symmetrischen Schlüssels verwendete Algorithmus beschreibt. In den jeweiligen EncryptedKey-Elementen wurde der verschlüsselte symmetrische Schlüssel abgelegt.

<!-- page: 80 -->

# 3.6.4 Aufbau von D-AIP

Der Aufbau eines D-AIP wird in der Abbildung 24 dargestellt.

![Figure](images/image_000025_aa0217adf8581528.png)

Das oben dargestellte Beispiel eines D-AIP illustriert eine Ablage von zwei Klartextdokumenten D1 und D2 inkl. zusätzlicher Daten. Das D-AIP beinhaltet acht protectedObjectPointer-Elemente und ein unprotectedObjectPointer-Element.

Im metaDataSection-Element wurden zwei metaDataObject-Elemente abgelegt:

- D-MDO-01 – beinhaltet ein binaryMetaData-Element, in dem die Referenz auf das zugehörige Z-AIP (vgl. Kap. 3.6.3) mit der AOID ReAOID1 gespeichert ist. Das relatedObjects-Attribut referenziert das dataObject-Element mit dem dataObjectID D-DO-03,

- D-MDO-02 – beinhaltet ein binaryMetaData-Element, in dem die Referenz auf das zugehörige Z-AIP (vgl. Kap. 3.6.3) mit der AOID ReAOID2 gespeichert ist. Das relatedObjects-Attribut referenziert das dataObject-Element mit dem dataObjectID D-DO-04.

Das dataObjectsSection-Element beinhaltet vier dataObject-Elemente:

- D-DO-01 – beinhaltet ein dataObject-Element mit der Base64-kodierten, lokalen Referenz auf das Klartextdokument D1, eingebettet in ein binaryData-Element,

- D-DO-02 – beinhaltet ein dataObject-Element mit der Base64-kodierten, lokalen Referenz auf das Klartextdokument D2, eingebettet in ein binaryData-Element,

- D-DO-03 – beinhaltet ein dataObject-Element mit der Base64-kodierten Verschlüsselung Dencl des Klartextdokuments D1, eingebettet in ein binaryData-Element,

- D-DO-04 – beinhaltet ein dataObject-Element mit der Base64-kodierten Verschlüsselung Denc2 des Klartextdokuments D2, eingebettet in ein binaryData-Element.

Das credentialSection-Element beinhaltet drei credential-Elemente:

- D-CR-01 – beinhaltet ein VerificationReport-Element, das einen Prüfbericht zu(r) Signatur(en), die das Klartextdokument D1 beinhaltet, enthält,

- D-CR-02 – beinhaltet ein VerificationReport-Element, das einen Prüfbericht zu(r) Signatur(en), die das Klartextdokument D2 beinhaltet, enthält,

- D-ER-V1 – beinhaltet ein evidenceRecord-Element, das die Version V001 dieses LXAIP mit der AOID d-aip-001 schützt und in ein asn1EvidenceRecord-Element eingebettet ist.

<!-- page: 81 -->

# 3.6.5 Referenz auf das Klartextdokument (DLRef)

Der Aufbau der beim Hochladen der Klartextdokumente lokalen Referenzen ist in diesem Profil offengehalten und die konkrete Ausgestaltung dem Hersteller überlassen. Weiterhin wird an der Stelle auf [TR-ESOR-F], Kap. 3.2.6 verwiesen.

Darüber hinaus muss folgende Anforderung an die Referenz erfüllt werden:

A.19 Es muss sichergestellt werden, dass das zentrale Krypto-Modul anhand der Referenz den Referenztyp erkennen (z. B. durch die geeignete Belegung des MimeType-Attributs im asic:DataObjectReference-Element) sowie das zuständige lokale Krypto-Modul identifizieren kann.

<!-- page: 82 -->

4 Abkürzungsverzeichnis

<table><tr><td>Abkürzung</td><td>Auflösung</td></tr><tr><td>AIP</td><td>Archive Information Package</td></tr><tr><td>AOID</td><td>Archive Object Identifier</td></tr><tr><td>D</td><td>Klartextdokument</td></tr><tr><td>D-AIP</td><td>Dokument-AIP</td></tr><tr><td>Denc</td><td>Verschlüsseltes Klartextdokument</td></tr><tr><td>DLRef</td><td>Lokale Referenz auf das Klartextdokument</td></tr><tr><td>Kenc</td><td>Symmetrischer Schlüssel</td></tr><tr><td>Kpriv</td><td>Privater asymmetrischer Schlüssel</td></tr><tr><td>Kpub</td><td>Öffentlicher asymmetrischer Schlüssel</td></tr><tr><td>NfD</td><td>Nur für den Dienstgebrauch</td></tr><tr><td>ReAOID</td><td>Eine einem Z-AIP zugehörige AOID</td></tr><tr><td>ReXAIP</td><td>Ein die Zugriffsberechtigungen enthaltendes XAIP</td></tr><tr><td>VDA</td><td>Vertrauensdiensteanbieter</td></tr><tr><td>VS</td><td>Verschlusssache</td></tr><tr><td>XAIP</td><td>XML-base AIP</td></tr><tr><td>LXAIP</td><td>Logisches XAIP</td></tr><tr><td>Z-AIP</td><td>Zugriffsberechtigung-AIP</td></tr></table>

<!-- page: 83 -->

# 5 Anhang – Umgang mit VS-NfD eingestufter Information

## 5.1 Einführung

In diesem Anhang wird ein spezieller Anwendungsfall in der öffentlichen Verwaltung betrachtet. Eine Behörde betreibt eine Fachanwendung in der gem. VSA als VS-NfD eingestufte Informationen verarbeitet werden. Diese Informationen sollen in einem [TR-ESOR]-System beweiswerterhaltend bis zum Ablauf der Aufbewahrungsfrist gespeichert werden. Das [TR-ESOR]-System selbst ist nicht für die Verarbeitung von VS-NfD eingestuften Informationen freigegeben (keine VS-Software).

![Figure](images/image_000026_590f7bc31532fe24.png)

Gemäß [TR-ESOR-ENC] (vgl. Kap. 3) kann als ein erster Ansatz die Lösungsarchitektur in der Abbildung 26 herangezogen werden. Dies impliziert, dass es eine lokale TR-ESOR-Middleware (vgl. Kap. 3.2) im dem VS-NfD-Bereich der Behörde A gibt, die selbst auch für die Verarbeitung der VS-NfD-eingestuften Informationen zugelassen worden ist.

![Abbildung 25: Beispielhafter Anwendungsfall: Speicherung VS-NfD-Information in einem nicht VS-TR-ESOR.](images/image_000027_b6aad71e21aa0698.png)

*Abbildung 25: Beispielhafter Anwendungsfall: Speicherung VS-NfD-Information in einem nicht VS-TR-ESOR.*

Die auf diesem Ansatz basierenden Abläufe sind direkt dem Kap. 3.4 zu entnehmen und bedürfen keiner Anpassung. Der aufwendigste Teil der Umsetzung ist die Herbeiführung einer VS-NfD-Zulassung für die lokale TR-ESOR-Middleware. Sowohl das lokale Up-/Download-Modul als auch das lokale Krypto-Modul, aber auch der lokale ECM-/Langzeitspeicher, müssen für die Verarbeitung von VS-NfD-Informationen geprüft und freigegeben worden sein (VS-IT).

Um den Umsetzungsaufwand zu reduzieren, kann die Anzahl der Komponenten und somit die Komplexität der lokalen Middleware deutlich reduziert werden. Dieser „reduzierte“ Ansatz gem. [TR-ESOR-ENC] für eine

<!-- page: 84 -->

Lösungsarchitektur ist in der Abbildung 27 dargestellt. Dieser Ansatz kann zur Geltung kommen, falls die Haltung der Klartextdokumente innerhalb der lokalen Middleware nicht notwendig ist, da diese anderweitig (z. B. innerhalb der Fachanwendung) oder gar nicht mehr lokal gehalten werden.

![Figure](images/image_000028_2867603e52fa72ef.png)

In dem Falle entfallen sowohl das lokale Up-/Download-Modul als auch der lokale ECM-/Langzeitspeicher gänzlich. Das übriggebliebene lokale Krypto-Modul muss aber nach wie vor über eine VS-NfD-Zulassung verfügen, deren Herbeiführung mit einem erheblich reduzierten Aufwand gegenüber dem Standardansatz erfolgen kann.

# Hinweis!

Alternativ könnte die lokale TR-ESOR-Middleware, anstatt wie in der Abbildung 26 und in der Abbildung 27 dargestellt, direkt im Netzwerk der Behörde in einem durch die Behörde beauftragten Rechenzentrum platziert werden. Die zusätzlichen Grundvoraussetzungen dafür wären die VS-NfD-Zulassung des Rechenzentrums und ein entsprechend VS-NfD-zugelassenes Verbindungsnetzwerk zwischen der Behörde und dem Rechenzentrum.

## 5.2 Architektur (VS-NfD reduziert)

Der „reduzierte“ Ansatz führt zu kleinen Änderungen in der in der Abbildung 5 und in der Abbildung 6 dargestellten Gesamtarchitektur (entsprechend bezogen auf TR-S.4 und TR-S.512). Die „reduzierte“ IT-Referenzarchitektur mit TR-S.4 ist der Abbildung 28 zu entnehmen.

<!-- page: 85 -->

![Figure](images/image_000029_8ba13fed1da67b63.png)

![Abbildung 28: Schematische Darstellung der IT-Referenzarchitektur mit TR-S.4 gem. (TR-ESOR-ENC), reduziert. Die „reduzierte“ IT-Referenzarchitektur mit TR-S.512 ist der Abbildung 29 zu entnehmen.](images/image_000030_e2a94131dccedbd2.png)

*Abbildung 28: Schematische Darstellung der IT-Referenzarchitektur mit TR-S.4 gem. [TR-ESOR-ENC], reduziert. Die „reduzierte“ IT-Referenzarchitektur mit TR-S.512 ist der Abbildung 29 zu entnehmen.*

<!-- page: 86 -->

# 5.3 Prozesse (VS-NfD reduziert)

## 5.3.1 Ablage elektronischer Unterlagen (VS-NfD reduziert)

![Figure](images/image_000031_83556530c3e79328.png)

Die nachfolgende Tabelle 12 beschreibt die Änderungen in der Abbildung 30 in Bezug auf das ursprünglich in der Abbildung 8 definierte Verhalten bei der Ablage gem. [TR-ESOR-ENC].

<table><tr><td>Ursprungsschritte</td><td>Zielschritte</td><td>Änderungsbeschreibung</td></tr><tr><td>1 – 6</td><td>-</td><td>Die Schritte entfallen vollumfänglich, da es keinen lokalen Speicher gibt.</td></tr><tr><td>28</td><td>23</td><td>Die Referenz DLRef wird durch die Referenz PTP (Denc) (vgl. Kap. 5.5.2) ersetzt.</td></tr></table>

<!-- page: 87 -->

<table><tr><td>Ursprungsschritte</td><td>Zielschritte</td><td>Änderungsbeschreibung</td></tr><tr><td>30, 31</td><td>25, 26</td><td>Anstatt von DLRef wird Encr (Denc)\( ^{24} \) mit RecipientInfos übergeben.</td></tr><tr><td>50, 51</td><td>44, 45</td><td>Zusätzlich zur Encr (Denc)-Struktur, die das verschlüsselte Klartextdokument D beinhaltet, muss die zugehörige RecipientInfos-Struktur in der zentralen Middleware aus dem korrespondierenden ReXAIP ermittelt (vor Schritt 25 und 44) und an das lokale Krypto-Modul übergeben werden.Auf diese Weise kann das lokale Krypto-Modul den passenden asymmetrischen privaten Schlüssel (z. B. Kpriv1) ermitteln und den symmetrischen Verschlüsselungsschlüssel (Kenc) entschlüsseln, um damit den Klartextinhalt aus dem Denc zu gewinnen.</td></tr><tr><td>32, 33</td><td>27</td><td rowspan="2">Das Klartextdokument D wird nicht aus dem Speicher, sondern durch die Entschlüsselung von Denc gewonnen.</td></tr><tr><td>52, 53</td><td>46</td></tr></table>

Tabelle 12: Änderungen in der Abbildung 30 bezogen auf die Abbildung 8.

$ ^{24} $  Im LXAIP wird mit Hilfe vom PTP (Denc) (vgl. Kap. 5.5.2) eine Referenz auf das verschlüsselte Dokument definiert und damit der Hashwert über den dazugehörigen Klartextinhalt angefordert, wofür das Parameter Encr (Denc) (vgl. z. B. Kap. 5.4.1.1 oder Kap. 5.4.2.1) erzeugt wird.

<!-- page: 88 -->

## 5.3.2 Abfrage der bewahrten Daten (VS-NfD reduziert)

Der Ablauf gem. [TR-ESOR-ENC] aus dem Kap. 3.4.2 wird ohne Änderungen angewandt.

## 5.3.3 Ändern der bewahrten Daten (VS-NfD reduziert)

![Figure](images/image_000032_d6211be255520689.png)

Die nachfolgende Tabelle 13 beschreibt die Änderungen in der Abbildung 31 in Bezug auf das ursprünglich in der Abbildung 10 definierte Verhalten bei der Ablage gem. [TR-ESOR-ENC].

<table><tr><td>Ursprungsschritte</td><td>Zielschritte</td><td>Änderungsbeschreibung</td></tr><tr><td>23 - 27</td><td>-</td><td>Die Schritte entfallen vollumfänglich, da es keinen lokalen Speicher gibt.</td></tr></table>

<!-- page: 89 -->

<table><tr><td>Ursprungsschritte</td><td>Zielschritte</td><td>Änderungsbeschreibung</td></tr><tr><td>33</td><td>28</td><td>Die Referenz DLRef &#x27; wird durch die Referenz PTP (Denc&#x27;)24 ersetzt.</td></tr><tr><td>35, 36</td><td>30, 31</td><td rowspan="2">Anstatt von DLRef &#x27; wird Encr (Denc&#x27;) mit RecipientInfos &#x27; übergeben.</td></tr><tr><td>56, 57</td><td>50, 51</td></tr><tr><td>37, 38</td><td>32</td><td rowspan="2">Das Klartextdokument D&#x27; wird nicht aus dem Speicher, sondern durch die Entschlüsselung von Denc&#x27; gewonnen.</td></tr><tr><td>58, 59</td><td>52</td></tr></table>

Tabelle 13: Änderungen in der Abbildung 31 bezogen auf die Abbildung 10.

# 5.3.4 Rückgabe der technischen Beweisdaten (VS-NfD reduziert)

Der Ablauf gem. [TR-ESOR-ENC] aus dem Kap. 3.4.4 wird ohne Änderungen angewandt.

## 5.3.5 Prüfen der beweisrelevanten Daten und technischen Beweisdaten (VS-NfD reduziert)

![Figure](images/image_000033_8b2bcf050933b273.png)

Die nachfolgende Tabelle 14beschreibt die Änderungen in der Abbildung 32 in Bezug auf das ursprünglich in der Abbildung 11 definierte Verhalten bei der Verifikation gem. [TR-ESOR-ENC].

<!-- page: 90 -->

<table><tr><td>Ursprungsschritte</td><td>Zielschritte</td><td>Änderungsbeschreibung</td></tr><tr><td>36</td><td>36</td><td>Die Referenz DLRef wird durch die Referenz PTP (Denc)24 ersetzt.</td></tr><tr><td>40</td><td>40</td><td>Anstatt von DLRef wird Encr (Denc)24 mit RecipientInfos übergeben.</td></tr><tr><td>41, 42</td><td>41</td><td>Das Klartextdokument D wird nicht aus dem Speicher, sondern durch die Entschlüsselung von Denc gewonnen.</td></tr></table>

Tabelle 14: Änderungen in Abbildung 32 bezogen auf Abbildung 11.

# 5.3.6 Vernichten von Archivinformationspaketen, inkl. Daten (VS-NfD reduziert)

![Figure](images/image_000034_84860a216e0c1286.png)

Die nachfolgende Tabelle 15 beschreibt die Änderungen in der Abbildung 33 in Bezug auf das ursprünglich in der Abbildung 12 definierte Verhalten bei der Ablage gem. [TR-ESOR-ENC].

<table><tr><td>Ursprungsschritte</td><td>Zielschritte</td><td>Änderungsbeschreibung</td></tr><tr><td>19</td><td>-</td><td>Die Schritte entfallen vollumfänglich, da es keinen lokalen Speicher gibt.</td></tr><tr><td>26 – 37</td><td></td><td></td></tr></table>

Tabelle 15: Änderungen in der Abbildung 33 bezogen auf Abbildung 12

<!-- page: 91 -->

## 5.3.7 Erneuerung des Hashbaums (VS-NfD reduziert)

![Figure](images/image_000035_ef9e93f2e300ffd3.png)

Die nachfolgende Tabelle 16 beschreibt die Änderungen in der Abbildung 34 in Bezug auf das ursprünglich in der Abbildung 13 definierte Verhalten bei der Ablage gem. [TR-ESOR-ENC].

<table><tr><td>Ursprungsschritte</td><td>Zielschritte</td><td>Änderungsbeschreibung</td></tr><tr><td>13, 14</td><td>13, 14</td><td>Anstatt von DLRef wird Encr (Denc)\( ^{24} \) mit RecipientInfos übergeben.</td></tr><tr><td>26, 27</td><td>25, 26</td><td>Anstatt von DLRef &#x27; wird Encr (Denc &#x27;)\( ^{24} \) mit RecipientInfos &#x27; übergeben.</td></tr><tr><td>15, 16</td><td>15</td><td>Das Klartextdokument D wird nicht aus dem Speicher, sondern durch die Entschlüsselung von Denc gewonnen.</td></tr><tr><td>28, 29</td><td>27</td><td>Das Klartextdokument D&#x27; wird nicht aus dem Speicher, sondern durch die Entschlüsselung von Denc &#x27; gewonnen.</td></tr></table>

Tabelle 16: Änderungen in der Abbildung 34 bezogen auf die Abbildung 13.

<!-- page: 92 -->

## 5.3.8 Erneuerung des Schlüsselmaterials (VS-NfD reduziert)

## 5.3.8.1 Erneuerung der symmetrischen Verschlüsselungsschlüssel (VS-NfD reduziert)

![Figure](images/image_000036_180b8beef6321d48.png)

<!-- page: 93 -->

Die nachfolgende Tabelle 17 beschreibt die Änderungen in der Abbildung 35 in Bezug auf das ursprünglich in der Abbildung 15 definierte Verhalten bei der Ablage gem. [TR-ESOR-ENC].

<table><tr><td>Ursprungsschritte</td><td>Zielschritte</td><td>Änderungsbeschreibung</td></tr><tr><td>22</td><td>22</td><td>Anstatt von DLRef und DLRef` werden PTP (Denc)\( ^{24} \) und PTP (Denc`)\( ^{24} \) übergeben.</td></tr><tr><td>53</td><td>53</td><td>Anstatt von DLRef wird PTP (Denc)\( ^{24} \) übergeben.</td></tr><tr><td>62</td><td>62</td><td>Anstatt von DLRef` wird PTP (Denc`)\( ^{24} \) übergeben.</td></tr><tr><td>47, 51</td><td>47, 51</td><td>Von „Schritte 17-26 in Abb. 8“ in „Schritte 12-21 in Abb. 30“ geändert.</td></tr><tr><td>55</td><td>55</td><td>Von „Schritte 40-60 in Abb. 8“ in „Schritte 34-53 in Abb. 30“ geändert.</td></tr><tr><td>64</td><td>64</td><td>Von „Schritte 45-67 in Abb. 10“ in „Schritte 39-60 in Abb. 31“ geändert.</td></tr></table>

Tabelle 17: Änderungen in der Abbildung 35 bezogen auf die Abbildung 15.

## 5.3.8.2 Erneuerung der asymmetrischen Zugriffsberechtigungsschlüssel (VS-NfD reduziert)

![Figure](images/image_000037_341a70d5d2fcc0b8.png)

Die nachfolgende Tabelle 18 beschreibt die Änderungen in der Abbildung 36 in Bezug auf das ursprünglich in der Abbildung 16 definierte Verhalten bei der Ablage gem. [TR-ESOR-ENC].

<table><tr><td>Ursprungsschritte</td><td>Zielschritte</td><td>Änderungsbeschreibung</td></tr><tr><td>4</td><td>4</td><td>Von „Schritte 4-22 in Abb. 15“ in „Schritte 4-22 in Abb. 35“ geändert.</td></tr><tr><td>17</td><td>17</td><td>Von „Schritte 45-71 in Abb. 15“ in „Schritte 45-71 in Abb. 35“ geändert.</td></tr></table>

Tabelle 18: Änderungen in der Abbildung 36 bezogen auf die Abbildung 16.

<!-- page: 94 -->

5.3.9 Änderung der Zugriffsberechtigung inkl. Entfernung der alten Zugriffsberechtigung (VS-NfD reduziert)

5.3.9.1 Erweiterung der Zugriffsberechtigung (VS-NfD reduziert)

Der Ablauf gem. [TR-ESOR-ENC] aus dem Kap. 3.4.9.1 wird ohne Änderungen angewandt.

5.3.9.2 Einschränkung der Zugriffsberechtigung (VS-NfD reduziert)

![Figure](images/image_000038_512d8ebc14a59f69.png)

Die nachfolgende Tabelle 19 beschreibt die Änderungen in der Abbildung 37 in Bezug auf das ursprünglich in der Abbildung 18 definierte Verhalten bei der Ablage gem. [TR-ESOR-ENC].

<table><tr><td>Ursprungsschritte</td><td>Zielschritte</td><td>Änderungsbeschreibung</td></tr><tr><td>3</td><td>3</td><td>Von „Schritte 4-30 in Abb. 15“ in „Schritte 4-30 in Abb. 35“ geändert.</td></tr><tr><td>16</td><td>16</td><td>Von „Schritte 45-71 in Abb. 15“ in „Schritte 45-71 in Abb. 35“ geändert.</td></tr></table>

Tabelle 19: Änderung in der Abbildung 37 bezogen auf die Abbildung 17.

# 5.4 Schnittstellen (VS-NfD reduziert)

## 5.4.1 Die Schnittstelle TR-S.1' (VS-NfD reduziert)

### 5.4.1.1 Prüfung von elektronischen Signaturen, Siegel, Zeitstempel etc. (VS-NfD reduziert)

Um die Prüfung der elektronischen Signaturen, Siegel, Zeitstempel etc., die in verschlüsselten Teilen enthalten sind, zu realisieren, müssen die verschlüsselte Teile an das korrespondierende lokale Krypto-Modul übertragen und die Prüfung dort nach der zuvor stattgefundenen Entschlüsselung erfolgen. Das Ergebnis der Prüfung in der Form eines Verifikationsprotokolls (inkl. Prüfdaten) wird an das zentrale Krypto-Modul geliefert.

<!-- page: 95 -->

# 5.4.1.1.1 VerifyRequest (VS-NfD reduziert)

<table><tr><td>Name</td><td>VerifyRequest</td></tr><tr><td>Beschreibung</td><td>Mit Hilfe der VerifyRequest-Anfrage wird eine Prüfung der potentiell im Klartextdokument vorhandenen, elektronischen Signaturen, Siegel, Zeitstempeln etc. im korrespondierenden lokalen Krypto-Modul initiiert.</td></tr><tr><td>Details</td><td>Beschreibung</td></tr><tr><td>dss:InlineXML</td><td>Das zu prüfende verschlüsselte Dokument wird als enc:EncryptedDocument-Element im dss:InlineXML-Element des dss:Document-Elements des dss:InputDocuments-Element übergeben.</td></tr></table>

## 5.4.1.1.2 VerifyResponse (VS-NfD reduziert)

Keine Abweichungen gegenüber dem [TR-ESOR-E], Kap. 5.1.1, bezogen auf VerifyResponse-Antwort.

# 5.4.2 Die Schnittstelle TR-S.3' (VS-NfD reduziert)

## 5.4.2.1 Berechnung eines Hashwerts (VS-NfD reduziert)

Für die Berechnung eines Hashwerts über die Klartextinformation D eines verschlüsselten Dokuments Denc muss das verschlüsselte Dokument an das korrespondierende lokale Krypto-Modul übergeben werden, darin entschlüsselt werden, der Hashwert über die entschlüsselte Information berechnet werden und an das zentrale Krypto-Modul zurückgeliefert werden. Falls die Berechnung mehrere verschlüsselte Dokumente involviert, wäre eine Möglichkeit, diese auf einmal zu übertragen, aus Performancegründen von Vorteil. Aus dem Grund wird die im [TR-ESOR-E], Kap. 5.3.3 beschriebene Definition der TR-S.3 Schnittstelle für die TR-S.3' leicht erweitert.

<!-- page: 96 -->

# 5.4.2.1.1 HashRequest (VS-NfD reduziert)

<table><tr><td>Name</td><td>HashRequest</td></tr><tr><td>Beschreibung</td><td>Mit Hilfe der HashRequest-Anfrage werden für die Klartextdaten der übergebenen verschlüsselten Dokumente Hashwerte berechnet.</td></tr><tr><td>Message</td><td>Die verschlüsselten Dokumente werden als enc:EncryptedDocuments-Element übergeben.Der verschlüsselte Inhalt wird im enc:InlineDocument-Element eines enc:TRESOREncDocument-Elements gespeichert. Das id-Attribut erlaubt die Zuordnung von übergebenen Daten zu den zurückgelieferten Hashwerten.</td></tr></table>

# 5.4.2.1.2 HashResponse (VS-NfD reduziert)

<table><tr><td>Name</td><td>HashResponse</td></tr><tr><td>Beschreibung</td><td>Mit Hilfe der HashResponse-Antwort werden die für die Klartextdaten der übergebenen verschlüsselten Dokumente berechneten Hashwerte geliefert.</td></tr><tr><td>Message</td><td>Die berechneten Hashwerte werden als enc:HashValues-Element zurückgeliefert.Jeder Hashwert wird im enc:Hash-Element eines zugehörigen enc:HashValue-Elements gespeichert. Das id-Attribut erlaubt die Zuordnung eines Hashwerts zu dem übergebenen, verschlüsselten Dokument.</td></tr></table>

# 5.5 Datenformate (VS-NfD reduziert)

## 5.5.1 Aufbau von D-AIP (VS-NfD reduziert)

Nachfolgende Abbildung 38 stellt ein Beispiel eines D-AIP, das zwei enc:PlainTextProxy-Elemente (vgl. Kap. 5.5.2) für die beiden verschlüsselten Dokumente Denc1 und Denc2 beinhaltet

<!-- page: 97 -->

![Figure](images/image_000039_a6aa8ebf0e38a968.png)

# 5.5.2 Referenzen auf Klartextdokumente (VS-NfD reduziert)

Um die Klartextinhalte, z. B. D in einem LXAIP, referenzieren zu können, muss eine Referenz auf das auch im LXAIP vorhandene, verschlüsselte Dokument, z. B. Denc, aufgebaut werden. Diese Referenz wird mit Hilfe von enc:PlainTextProxy-Element (PTP) umgesetzt, vgl. nachfolgende Abbildung 39.

![Abbildung 38: Beispiel eines D-AIP mit zwei enc:PlainTextProxy-Elementen (VS-NfD reduziert).](images/image_000040_6108f76edbc826ee.png)

*Abbildung 38: Beispiel eines D-AIP mit zwei enc:PlainTextProxy-Elementen (VS-NfD reduziert).*

Das DencID-Attribut beinhaltet das dataObjectID für das korrespondierende verschlüsselte Dokument in diesem konkreten LXAIP.

<!-- page: 98 -->

## 6 Anhang – Beispielhafter Anwendungsfall BNotK [informativ]

## 6.1 Allgemeines

Das Urkundenarchiv der Notare dient der langfristigen Aufbewahrung notarieller Dokumente. Um den langfristigen Beweiswert signierter Dokumente zu sichern, kommt eine [TR-ESOR] konforme Lösung zum Einsatz. In Ergänzung zum Beweiswerterhalt bestehen weitere Anforderungen, die sich an die Vertraulichkeit der über einen langen Zeitraum aufzubewahrenden Dokumente richten. Ein zentrales Element ist in diesem Zusammenhang die Separation der Zugriffe zwischen den Amtstätigkeiten. Dies bedeutet, dass Dokumente nur für autorisierte Personen (Notare und deren Mitarbeiter) zugreifbar sein dürfen. Die Weiterentwicklung dieser Anforderungen führte zu dem folgenden Ansatz:

- Dokumente werden durchgängig verschlüsselt übertragen, d. h. während des Transports besteht keine Möglichkeit eines Klartextzugriffs auf die Dokumente,

- Dokumente werden ausschließlich verschlüsselt gespeichert, d. h. die aufbewahrten Dokumente sind kryptografisch gegen nicht-autorisierte Zugriffe geschützt,

- Der Zugriff auf die erforderlichen Entschlüsselungsschlüssel ist an die Rolle innerhalb der jeweiligen Amtstätigkeit gebunden. Die Schlüssel zur Dokumententschlüsselung sind nur für Personen verwendbar, die der betreffenden Amtstätigkeit zugeordnet sind. Als Sicherheitsanker dient eine Chipkarte, die zur Speicherung und Autorisierung der Schlüsselverwendung herangezogen wird.

Da in der technischen Richtlinie [TR-ESOR] die durchgängige Dokumentverschlüsselung im elektronischen Langzeitbewahrungssystem bis zu diesem Zeitpunkt kein Gegenstand der Betrachtungen waren, wurden erforderliche Erweiterungen definiert und umgesetzt.

## 6.2 Aufbau

Das System wurde hinsichtlich der [TR-ESOR] Referenzarchitektur um eine zusätzliche lokale Kryptografiekomponente am Arbeitsplatz erweitert. Dies bedeutet, dass das Kryptografiemodul in diesem Anwendungsfall als verteilte Anwendung verstanden wird. Im Ergebnis sind eine zentrale Middleware und eine lokale Komponente vorhanden. Das lokale Kryptografiemodul übernimmt damit die folgenden Aufgaben:

• Verifikation elektronischer Signaturen, Siegel und Zeitstempel,

- Berechnung kryptografischer Prüfsummen (Hashwerte),

- Bereitstellung hybrider Verfahren für die Ver- und Entschlüsselung von Dokumenten.

Die Client-Komponenten setzen sowohl Teile der Zugriffssteuerung auf die Klartextdokumente um und übernehmen zudem die Kommunikation mit den Archiv-Diensten, zu denen das zentrale [TR-ESOR] System mit den Schnittstellen und Protokollen, die von der zugehörigen technischen Richtlinie vorgegeben werden, gehört. Abbildung 40 zeigt den Aufbau des Systems in einer vereinfachten Darstellung.

<!-- page: 99 -->

![Figure](images/image_000041_01ff2de4328a4343.png)

Die Client-Komponenten sind modular aufgebaut. Die lokale Fachanwendung setzt die fachlichen Anwendungsfälle des Urkundenarchivs der Notare um und nutzt eine Archivierungskomponente, die sowohl die Kommunikation mit den Archiv-Diensten als auch die Verwendung des lokalen Crypto-Moduls ermöglicht. Das Crypto-Modul regelt dabei den Zugriff auf Chipkarten, welche die in den Szenarien genutzten asymmetrischen Schlüssel verwalten.

Teil der Archivdienste ist ein Archiv-Adapter, der neben der Ansteuerung des [TR-ESOR] Langzeitarchivs ebenfalls Teile der Zugriffssteuerung übernimmt. Der Archiv-Adapter verwendet die Schnittstellen und Protokolle der [TR-ESOR] und bietet in Richtung der von der Fachanwendung verwendeten lokalen Archivierungskomponente Funktionen zur Umsetzung der für das Urkundenarchiv der Notare erforderlichen Anwendungsfälle an.

## 6.3 Anwendungsfälle

Im Urkundenarchiv der Notare sind neben den bereits von der [TR-ESOR] adressierten Anwendungsfällen, wie die Beweiswerterhaltung kryptografisch signierter Dokumente, die folgenden zusätzlichen Szenarien von Bedeutung:

- Initiale Ablage elektronischer Dokumente in verschlüsselter Form (vgl. Kap. 6.3.1),

- Abruf verschlüsselter Dokumente und Entschlüsselung durch das Notariat oder die Notarkammer (vgl. Kap. 6.3.2),

- Umschlüsselung verschlüsselter Dokumente durch das Notariat oder die Notarkammer (vgl. Kap. 6.3.3).

### 6.3.1 Initiale Ablage

Die initiale Ablage ist die Speicherung des Dokuments im zentralen Archiv. Das Dokument wird in einem hybriden Verfahren sowohl für die Amtstätigkeit als auch für die Notarkammer, zu welcher die Amtstätigkeit zugeordnet ist, verschlüsselt. Im Zusammenhang mit der initialen Ablage werden eventuell vorhandene eingebettete und abgesetzte Signaturen, Siegel und Zeitstempel des noch nicht verschlüsselten Dokuments geprüft und das Prüfprotokoll ebenfalls an das System zur Langzeitaufbewahrung – in Abbildung 40 als Archiv-Dienste bezeichnet - übergeben. Ebenso wird der Hashwert über das unverschlüsselte Dokument

<!-- page: 100 -->

berechnet und dieser in den Hashbaum aufgenommen. Mögliche vorhandene abgesetzte Signaturen werden im Klartext im Archiv gespeichert und durch den Hashbaum geschützt.

## 6.3.2 Abruf verschlüsselter Dokumente

Der Abruf und die Entschlüsselung aufbewahrter Dokumente bedingt, dass die Amtstätigkeit über die zugehörigen kryptografischen Schlüssel verfügt. Die kryptografischen Schlüssel sind voneinander verschieden und werden zur Authentisierung der Amtstätigkeit gegenüber der zentralen Aufbewahrungskomponente als auch für die Entschlüsselung benötigt. Das Dokument wird verschlüsselt an den Arbeitsplatz des Notars übertragen und dort unter Verwendung einer Chipkarte, welche die zugehörigen privaten Schlüssel enthält, entschlüsselt. Ein Update verschlüsselter Dokumente ist nicht vorgesehen.

## 6.3.3 Umschlüsselung verschlüsselter Dokumente

In manchen Fällen kann es erforderlich sein, den Besitzer des Dokuments zu ändern. Dies ist beispielsweise dann der Fall, wenn ein Notar seine Amtstätigkeit aufgibt, einen Vorgang an einen anderen Notar abgibt oder beteiligte kryptografische Algorithmen ihre Sicherheitseignung verlieren. In diesem Fall liegt die Notwendigkeit der Umschlüsselung vor, da sich der auf das Dokument Zugriffsberechtigte ändert. In diesem Falle werden die Dokumente von der Amtstätigkeit abgerufen und für den Nachfolger neu verschlüsselt. Um während der Umschlüsselung nicht das gesamte Dokument zu übertragen, erfolgt in der Archivierung eine Trennung zwischen dem asymmetrisch verschlüsselten Sitzungsschlüssel und dem symmetrisch verschlüsselten Dokument. Im Falle der Umschlüsselung wird aus Effizienzgründen lediglich der asymmetrisch verschlüsselte Sitzungsschlüssel abgerufen und mit dem neuen öffentlichen Schlüssel verschlüsselt.

## 6.4 Datenfluss

Soll ein elektronisches Dokument – ggf. mit Signaturen – in das Archiv übergeben werden, wird die Client-Anwendung damit beauftragt:

- Etwaige vorhandene Signaturen zu prüfen und einen OASIS-konformen Prüfbericht zu erzeugen

- Einen Hashwert über das Dokument zu berechnen

- Den zugeordneten öffentlichen Schlüssel der Amtstätigkeit aus einem Verzeichnis abzurufen

• Das Dokument mit einem hybriden Verfahren zu verschlüsseln

- Das Dokument an das Archivsystem unter Verwendung der TR-S.4-Schnittstelle gemäß [TR-ESOR] zu übergeben

Das Archivsystem nimmt die Daten entgegen und speichert diese im Langzeitspeicher. Für die langfristige Prüfbarkeit der elektronischen Signaturen ist zu beachten, dass der Hashbaum über die Hashwerte der unverschlüsselten Dokumente berechnet wird. Die Prüfung der Evidence Records erfordert daher den Abruf und die Entschlüsselung der Dokumente durch die Client-Komponente. Ebenso besteht für die Hashbaumerneuerung aufgrund drohender verlorener Sicherheitseignungen die Notwendigkeit des Zugriffs auf die unverschlüsselten Dokumente.

Der Zugriff auf die archivierten Dokumente setzt voraus, dass der Notar im Besitz des privaten Schlüssels für die Dokumententschlüsselung ist. Die asymmetrischen Schlüssel sind auf einer Chipkarte gespeichert, die Entschlüsselung des hybriden Kryptogramms erfolgt mithilfe der Chipkarte. Der Zugriff auf archivierte Dokumente zieht den folgenden Ablauf in der Client-Komponente nach sich:

- Abruf des verschlüsselten Dokuments aus dem Archiv nach vorhergehender Zugriffsberechtigung im Archiv

• Ermittlung des verwendeten Verschlüsselungsschlüssels

<!-- page: 101 -->

- Entschlüsselung des symmetrischen Sitzungsschlüssels unter Verwendung des asymmetrischen Schlüssels auf der Chipkarte

In dieser Hinsicht gleicht der Ablauf einem klassischen System für den Umgang mit verschlüsselten Dokumenten.

<!-- page: 102 -->

7 Anhang - XML-Schema-Definition

```xml
<?xml version="1.0" encoding="UTF-8"?>
<xs:schema
    xmlns:enc="http://www.bsi.bund.de/tr-esor/enc"
    xmlns:xaip="http://www.bsi.bund.de/tr-esor/xaip"
    xmlns:tr="http://www.bsi.bund.de/tr-esor/api/1.3"
    xmlns:xs="http://www.w3.org/2001/XMLSchema"
    xmlns:dsig11="http://www.w3.org/2009/xmldsig11#"
    xmlns:asic="http://uri.etsi.org/02918/v1.2.1#"
    targetNamespace="http://www.bsi.bund.de/tr-esor/enc"
    elementFormDefault="qualified" attributeFormDefault="unqualified"
    version="1.3.0">
    <xs:import namespace="http://www.w3.org/2009/xmldsig11#"
    schemaLocation="./deps/xmldsig11-schema.xsd"/>
    <xs:import namespace="http://uri.etsi.org/02918/v1.2.1#"
    schemaLocation="./deps/en_31916201v010101.xsd"/>
    <xs:import namespace="http://www.bsi.bund.de/tr-esor/xaip"
    schemaLocation="./tr-esor-xaip-v1.3.xsd"/>
    <xs:import namespace="http://www.bsi.bund.de/tr-esor/api/1.3"
    schemaLocation="./tr-esor-interfaces-v1.3.xsd"/>
    <!-- Version 1.3.0 vom 21.02.2025 -->
    <!-- TR-ESOR-ENC common data types -->
    <xs:element name="X509ISSUERName" type="xs:string"/>
    <xs:element name="X509SERIALNumber" type="xs:string"/>
    <xs:element name="SubjectKeyIdentifier" type="xs:hexBinary"/>
    <xs:complexType name="AuthorityKeyIdentifierType">
    <xs:sequence>
    <xs:element name="keyIdentifier" type="xs:hexBinary" minOccurs="0"/>
    <xs:element name="authorityCertIssuer" type="xs:string" minOccurs="0"/>
    <xs:element name="authorityCertSerialNumber" type="xs:string" minOccurs="0"/>
    </xs:sequence>
    </xs:complexType>
    <xs:element name="AuthorityKeyIdentifier" type="enc:AuthorityKeyIdentifierType"/>
    <xs:complexType name="EncryptedKeyType">
    <xs:simpleContent>
    <xs:extension base="xs:base64Binary">
    <xs:attribute name="Algorithm" type="xs:anyURI" use="required"/>
    </xs:extension>
    </xs:simpleContent>
    </xs:complexType>
    <xs:element name="EncryptedKey" type="enc:EncryptedKeyType"/>
    <xs:complexType name="RecipientInfoType">
    <xs:sequence>
    <xs:element ref="enc:X509IssuerName"/>
    <xs:element ref="enc:X509SerialNumber"/>
    <xs:element ref="enc:SubjectKeyIdentifier" minOccurs="0"/>
    <xs:element ref="enc:AuthorityKeyIdentifier" minOccurs="0"/>
    <xs:element ref="dsig11:X509Digest" minOccurs="0"/>
    <xs:element ref="enc:EncryptedKey" minOccurs="0"/>
    </xs:sequence>
    <xs:attribute name="RecipientInfoID" type="xs:ID" use="required"/>
    <xs:attribute name="KeyEncryptionAlgorithm" type="xs:anyURI" use="optional"/>
</xs:complexType>
<xs:element name="RecipientInfo" type="enc:RecipientInfoType"/>
<xs:complexType name="RecipientInfosType">
    <xs:sequence>
    <xs:element ref="enc:RecipientInfo" maxOccurs="unbounded"/>
    </xs:sequence>
</xs:complexType>
<xs:element name="RecipientInfos" type="enc:RecipientInfosType"/>
<xs:complexType name="AccessControlAIPReferenceType">
    <xs:sequence>
```

<!-- page: 103 -->

```xml
<xs:element ref="xaip:AOID"/>
    <xs:element name="Description" type="xs:string" minOccurs="0"/>
</xs:sequence>
</xs:complexType>
<xs:element name="AccessControlAIPReference" type="enc:AccessControlAIPReferenceType"/>
<!-- ===================== -->
<!-- Delete -->
<!-- ===================== -->
<xs:element name="DeleteRequest">
    <xs:complexType>
    <xs:complexContent>
    <xs:extension base="tr:RequestType">
    <xs:sequence>
    <xs:element ref="asic:DataObjectReference" maxOccurs="unbounded"/>
    </xs:sequence>
    </xs:extension>
    </xs:complexContent>
</xs:complexType>
</xs:element>
<xs:element name="DeleteResponse">
    <xs:complexType>
    <xs:complexContent>
    <xs:extension base="tr:ResponseType"/>
    </xs:complexContent>
    </xs:complexType>
</xs:element>
<!-- ===================== -->
<!-- Encryption/Decryption -->
<!-- ===================== -->
<xs:element name="TRESOREncMode" type="enc:TRESOREncModeType" default="http://www.bsi.bund.de/DE/tr-esor/enc-mode/encdoc"/>
<xs:simpleType name="TRESOREncModeType">
    <xs:restriction base="xs:anyURI">
    <xs:enumeration value="http://www.bsi.bund.de/DE/tr-esor/enc-mode/encdoc"/>
    <xs:enumeration value="http://www.bsi.bund.de/DE/tr-esor/enc-mode/renasym"/>
    <xs:enumeration value="http://www.bsi.bund.de/DE/tr-esor/enc-mode/extacces"/>
    </xs:restriction>
</xs:simpleType>
<xs:element name="InlineDocument" type="xs:base64Binary"/>
<xs:complexType name="TRESOREncDocumentType">
    <xs:sequence>
    <xs:choice>
    <xs:element ref="enc:InlineDocument"/>
    <xs:element ref="asic:DataObjectReference"/>
    </xs:choice>
    </xs:sequence>
    <xs:attribute name="id" type="xs:ID" use="required"/>
</xs:complexType>
<xs:element name="TRESOREncDocument" type="enc:TRESOREncDocumentType"/>
<xs:complexType name="DocumentsToBeEncryptedType">
    <xs:sequence>
    <xs:element ref="enc:TRESOREncDocument" minOccurs="1" maxOccurs="unbounded"/>
    </xs:sequence>
</xs:complexType>
<xs:element name="DocumentsToBeEncrypted" type="enc:DocumentsToBeEncryptedType"/>
<xs:complexType name="EncryptedDocumentsType">
    <xs:sequence>
    <xs:element ref="enc:TRESOREncDocument" minOccurs="1" maxOccurs="un>bounded"/>
    </xs:sequence>
    <xs:attribute name="EncryptionAlgorithms" type="xs:anyURI"/>
</xs:complexType>
<xs:element name="EncryptedDocuments" type="enc:EncryptedDocumentsType"/>
<xs:complexType name="DecryptedDocumentsType">
    <xs:sequence>
```

<!-- page: 104 -->

```xml
<xs:element ref="enc:TRESOREncDocument" minOccurs="1" maxOccurs="unbounded"/>
</xs:sequence>
</xs:complexType>
<xs:element name="DecryptedDocuments" type="enc:DecryptedDocumentsType"/>
<!-- ===================-->
<!-- Hash -->
<!-- ===================-->
<xs:complexType name="HashValueType">
    <xs:sequence>
    <xs:element name="Hash" type="xs:hexBinary"/>
    </xs:sequence>
    <xs:attribute name="id" type="xs:ID" use="required"/>
</xs:complexType>
<xs:element name="HashValue" type="enc:HashValueType"/>
<xs:complexType name="HashValuesType">
    <xs:sequence>
    <xs:element ref="enc:HashValue" minOccurs="1" maxOccurs="unbounded"/>
    </xs:sequence>
</xs:complexType>
<xs:element name="HashValues" type="enc:HashValuesType"/>
<!-- ===================== -->
<!-- TR-ESOR-ENC_VS-NfD reduziert -->
<!-- ===================== -->
<xs:complexType name="PlainTextProxyType">
    <xs:attribute name="DencID" type="xs:IDREF" use="required"/>
</xs:complexType>
<xs:element name="PlainTextProxy" type="enc:PlainTextProxyType"/>
</xs:schema>
```
