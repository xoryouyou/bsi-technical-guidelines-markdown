---
source: "tr/TR-03153-TS_Version1-1-1.pdf"
doc: "TR-03153-TS_Version1-1-1"
pages: 152
sha256: "ce74cb43afcf328ce5d26222b0ca24a7b5b3000586f13db3db3273a93bdab5ff"
converter: "baidu/Unlimited-OCR-2 (transformers 4.57.1, revision 5632329a32e1)"
figures: 4
converted: 2026-12-06
---

## Inhaltsverzeichnis

- [1 EINLEITUNG....10](#1-einleitung-10)
- [2 GENERELLE ANFORDERUNGEN AN DIE DURCHFÜHRUNG VON PRÜFUNGEN UND DEN PRÜFBERICHT 11](#2-generelle-anforderungen-an-die-durchf-hrung-von-pr-fungen-und-den-pr-fbericht-11)
- [3 WEITERE ANFORDERUNGEN AN DIE DURCHFÜHRUNG VON PRÜFUNGEN VON TECHNISCHEN SICHERHEITSEINRICHTUNGEN ....12](#3-weitere-anforderungen-an-die-durchf-hrung-von-pr-fungen-von-technischen-sicherheitseinrichtungen-12)
- [4 PROFILE....16](#4-profile-16)
- [5 IMPLEMENTATION CONFORMANCE STATEMENT....21](#5-implementation-conformance-statement-21)
- [6 MODULE....33](#6-module-33)
- [6.3 MODUL INTEGRATION INTERFACE – EINBINDUNGSSCHNITTSTELLE 47](#6-3-modul-integration-interface-einbindungsschnittstelle-47)
- [ABKÜRZUNGSVERZEICHNIS 152](#abk-rzungsverzeichnis-152)
- [Abbildungsverzeichnis](#abbildungsverzeichnis)
- [Tabellenverzeichnis](#tabellenverzeichnis)
- [1 Einleitung](#1-einleitung)
- [1.1 Motivation und Ziele](#1-1-motivation-und-ziele)
- [Hinweis:](#hinweis)
- [1.2 Inhalt und Abgrenzung](#1-2-inhalt-und-abgrenzung)
- [2 Generelle Anforderungen an die Durchführung von Prüfungen und den Prüfbericht](#2-generelle-anforderungen-an-die-durchf-hrung-von-pr-fungen-und-den-pr-fbericht)
- [3 Weitere Anforderungen an die Durchführung von Prüfungen von Technischen Sicherheitseinrichtungen](#3-weitere-anforderungen-an-die-durchf-hrung-von-pr-fungen-von-technischen-sicherheitseinrichtungen)
- [3.1 Aufbau und Ablauf der praktischen Testdurchführung bei einer TSE](#3-1-aufbau-und-ablauf-der-praktischen-testdurchf-hrung-bei-einer-tse)
- [3.2 Beispiel einer Testdurchführung](#3-2-beispiel-einer-testdurchf-hrung)
- [4.1 Speichermedium-Profile](#4-1-speichermedium-profile)
- [4.2 Sicherheitsmodul-Profile](#4-2-sicherheitsmodul-profile)
- [5.1 Herstellererklärung](#5-1-herstellererkl-rung)
- [6.1 Modul Storage – Speichermedium (STO)](#6-1-modul-storage-speichermedium-sto)
- [6.2.1 Prüfung zu der genutzten Architektur des Sicherheitsmoduls (SM_ARCH)](#6-2-1-pr-fung-zu-der-genutzten-architektur-des-sicherheitsmoduls-sm-arch)
- [6.2.5 Prüfungen zur Transaktionsnummer im Sicherheitsmodul (SM_TRA)](#6-2-5-pr-fungen-zur-transaktionsnummer-im-sicherheitsmodul-sm-tra)
- [6.2.8 Prüfungen für fernverbundene Sicherheitsmodule (SM_REM)](#6-2-8-pr-fungen-f-r-fernverbundene-sicherheitsmodule-sm-rem)
- [6.2.10 Deaktivierung des Sicherheitsmoduls (SM_AUD)](#6-2-10-deaktivierung-des-sicherheitsmoduls-sm-aud)
- [6.3 Modul Integration Interface – Einbindungsschnittstelle](#6-3-modul-integration-interface-einbindungsschnittstelle)
- [6.3.1 Basisprüfungen der Einbindungsschnittstelle (II)](#6-3-1-basispr-fungen-der-einbindungsschnittstelle-ii)
- [6.3.1.1 Authentifizierung von Nutzern der Technischen Sicherheitseinrichtung (II_AUT)](#6-3-1-1-authentifizierung-von-nutzern-der-technischen-sicherheitseinrichtung-ii-aut)
- [6.3.1.4 Initialisierung der Technischen Sicherheitseinrichtung (II_INI)](#6-3-1-4-initialisierung-der-technischen-sicherheitseinrichtung-ii-ini)
- [6.3.1.5 Setzen von Beschreibungen in der TSE (II_SDE)](#6-3-1-5-setzen-von-beschreibungen-in-der-tse-ii-sde)
- [6.3.1.6 Abfrage der TSE Beschreibung (II_GDE)](#6-3-1-6-abfrage-der-tse-beschreibung-ii-gde)
- [6.3.1.18 Abfrage der aktuellen eingestellten Zeit (II_GCT)](#6-3-1-18-abfrage-der-aktuellen-eingestellten-zeit-ii-gct)
- [6.3.1.19 Konfiguration der Protokollierung von Ereignissen (II_CLG)](#6-3-1-19-konfiguration-der-protokollierung-von-ereignissen-ii-clg)
- [6.3.1.20 Export des TAR-Containers (II_EXP)](#6-3-1-20-export-des-tar-containers-ii-exp)
- [6.3.1.23 Export von Seriennummern (II_ESN)](#6-3-1-23-export-von-seriennummern-ii-esn)
- [6.3.1.24 Prüfungen zum aktuellen Stand der Signaturzähler (II_CSC)](#6-3-1-24-pr-fungen-zum-aktuellen-stand-der-signaturz-hler-ii-csc)
- [6.3.1.29 Starten einer Transaktion (II_STA)](#6-3-1-29-starten-einer-transaktion-ii-sta)
- [6.3.1.33 Abfrage der unterstützten Varianten für die Aktualisierung von Transaktionen (II_UTV)](#6-3-1-33-abfrage-der-unterst-tzten-varianten-f-r-die-aktualisierung-von-transaktionen-ii-utv)
- [6.3.1.34 Abfrage der aktuellen Anzahl von Aufzeichnungssystemen der Technischen Sicherheitseinrichtung (II_CNC)](#6-3-1-34-abfrage-der-aktuellen-anzahl-von-aufzeichnungssystemen-der-technischen-sicherheitseinrichtung-ii-cnc)
- [6.3.2.1 Verwendete Varianten der Einbindungsschnittstelle (SDI_IMP)](#6-3-2-1-verwendete-varianten-der-einbindungsschnittstelle-sdi-imp)
- [6.3.2.2 Funktionsnamen der Standardschnittstelle (SDI_FUN)](#6-3-2-2-funktionsnamen-der-standardschnittstelle-sdi-fun)
- [6.3.3.1 Beschreibung der Funktionalitäten (ADD_DOC)](#6-3-3-1-beschreibung-der-funktionalit-ten-add-doc)
- [6.4.1 TAR-Format (EXP_TAR)](#6-4-1-tar-format-exp-tar)
- [7 Testfälle](#7-testf-lle)
- [7.1 Notation von Testfällen](#7-1-notation-von-testf-llen)
- [7.1.1 Verwendung von Variablen](#7-1-1-verwendung-von-variablen)
- [7.2 XML Schema](#7-2-xml-schema)
- [Literaturverzeichnis](#literaturverzeichnis)
- [Anhang](#anhang)
- [A.1 XML Schema für die XML-Testfälle der BSI TR-03153-1-TS](#a-1-xml-schema-f-r-die-xml-testf-lle-der-bsi-tr-03153-1-ts)
- [A.2 XML Beispiele](#a-2-xml-beispiele)
- [A.3 Darstellung von XML-Testfällen in einem Webbrowser](#a-3-darstellung-von-xml-testf-llen-in-einem-webbrowser)

<!-- page: 0 -->

BSI TR-03153-1-TS

# Technische Richtlinie BSI TR-03153 Technische Sicherheitseinrichtung für elektronische Aufzeichnungssysteme

Teil 1: Anforderungen an die Technische Sicherheitseinrichtung
Testspezifikation (TS)

Version 1.1.1

2024-08-30

![Figure](images/image_000000_fee2ce58a753d7cb.png)

<!-- page: 1 -->

Änderungshistorie

<table><tr><td>Version</td><td>Datum</td><td>Beschreibung</td></tr><tr><td>1.0.1</td><td>5. Februar 2019</td><td>Initiale Version</td></tr><tr><td>1.1.0</td><td>19. Dezember 2023</td><td>Spezifikation entsprechend TR-03153-1 Version 1.1.0</td></tr><tr><td>1.1.1</td><td>30. August 2024</td><td>Entfernung der Wahlmöglichkeit des Profils configureLogging im ICS. Barrierefreiheitsverbesserungen.</td></tr></table>

Bundesamt für Sicherheit in der Informationstechnik

Postfach 20 03 63

53133 Bonn

E-Mail: registrierkassen@bsi.bund.de

Internet: https://www.bsi.bund.de

© Bundesamt für Sicherheit in der Informationstechnik 2024

<!-- page: 2 -->

# Inhaltsverzeichnis

## 1 EINLEITUNG....10

1.1 MOTIVATION UND ZIELE 10

1.2 INHALT UND ABGRENZUNG 10

## 2 GENERELLE ANFORDERUNGEN AN DIE DURCHFÜHRUNG VON PRÜFUNGEN UND DEN PRÜFBERICHT 11

## 3 WEITERE ANFORDERUNGEN AN DIE DURCHFÜHRUNG VON PRÜFUNGEN VON TECHNISCHEN SICHERHEITSEINRICHTUNGEN ....12

3.1 AUFBAU UND ABLAUF DER PRAKTISCHEN TESTDURCHFÜHRUNG BEI EINER TSE 12

3.2 BEISPIEL EINER TESTDURCHFÜHRUNG 13

## 4 PROFILE....16

4.1 SPEICHERMEDIUM-PROFILE 16

4.2 SICHERHEITSMODUL-PROFILE 16

4.3 SCHNITTSTELLEN-PROFILE 17

4.4 ALLGEMEINE PROFILE 19

## 5 IMPLEMENTATION CONFORMANCE STATEMENT....21

5.1 HERSTELLERERKLÄRUNG 21

5.2 VERSICHERUNG ZU GEMACHTEN ANGABEN 32

5.3 ZUSTIMMUNG ZUR VERÖFFENTLICHUNG DER BESCHRÄNKUNGEN 32

## 6 MODULE....33

### 6.1 MODUL STORAGE – SPEICHERMEDIUM (STO) 33

6.1.1 FUNKTIONALE PRÜFUNGEN VON SPEICHERMEDIEN (STO_FUN) 33

6.1.2 PRÜFUNGEN DER SPEICHERKAPAZITÄT VON SPEICHERMEDIEN (STO_CAP) 35

6.1.3 PRÜFUNGEN DER ZUVERLÄSSIGKEIT VON SPEICHERMEDIEN (STO_REL) 35

6.1.4 PRÜFUNGEN FÜR FERNVERBUNDENE SPEICHERMEDIEN (STO_REM) 35

### 6.2 MODUL SECURITY MODULE – SICHERHEITSMODUL (SM) 35

6.2.1 PRÜFUNG ZU DER GENUTZTEN ARCHITEKTUR DES SICHERHEITSMODULS (SM_ARCH) 35

6.2.2 PRÜFUNGEN ZUR KONKATENATION UND SIGNATURERSTELLUNG (SM_CON) 37

6.2.3 PRÜFUNGEN ZUR ZEITFÜHRUNG IM SICHERHEITSMODUL (SM_TME) 39

<!-- page: 3 -->

6.2.4 PRÜFUNGEN ZUM SIGNATURZÄHLER IM SICHERHEITSMODUL (SM_SIG) 42

6.2.5 PRÜFUNGEN ZUR TRANSAKTIONSNUMMER IM SICHERHEITSMODUL (SM_TRA) 43

6.2.6 PRÜFUNGEN ZUR KRYPTOGRAPHIEANWENDUNG IM SICHERHEITSMODUL (SM_KRY) 44

6.2.7 PRÜFUNGEN DER PUBLIC-KEY-INFRASTRUKTUR VON SICHERHEITSMODULEN (SM_PKI) 45

6.2.8 PRÜFUNGEN FÜR FERNVERBUNDENE SICHERHEITSMODULE (SM_REM) 45

6.2.9 PRÜFUNGEN FÜR DIE SICHERHEITSMODULANWENDUNG (SM_LOG) 46

6.2.10 DEAKTIVIERUNG DES SICHERHEITSMODULS (SM_AUD) 47

## 6.3 MODUL INTEGRATION INTERFACE – EINBINDUNGSSCHNITTSTELLE 47

6.3.1 BASISPRÜFUNGEN DER EINBINDUNGSSCHNITTSTELLE (II) 47

6.3.1.1 Authentifizierung von Nutzern der Technischen Sicherheitseinrichtung (II_AUT) 47

6.3.1.2 Abmeldung von Nutzern der Technischen Sicherheitseinrichtung (II_LGO)...... 60

6.3.1.3 Entsperren von Nutzern (II_UBP) 61

6.3.1.4 Initialisierung der Technischen Sicherheitseinrichtung (II_INI).... 62

6.3.1.5 Setzen von Beschreibungen in der TSE (II_SDE) 62

6.3.1.6 Abfrage der TSE Beschreibung (II_GDE) 62

6.3.1.7 Auslösen eines Selbsttests (II_STE) 63

6.3.1.8 Geräte-Update (II_UDD) 64

6.3.1.9 Außerbetriebnahme des Sicherheitsmoduls der Technischen Sicherheitseinrichtung (II_DSE) ..... 65

6.3.1.10 Abfrage zur Gesamtkapazität des Speichermediums (II_GTM) 65

6.3.1.11 Abfrage zur aktuell verwendeten Speicherkapazität (II_GUM) 66

6.3.1.12 Abfrage zur freien Speicherkapazität (II_GFM) 66

6.3.1.13 Abfrage zum Gesundheitszustand aller Komponenten der TSE (II_GDH) 66

6.3.1.14 Abfrage der TSE Version (II_GCV)....67

6.3.1.15 Abfrage zum Datum des voraussichtlichen Nutzungsendes (II_GEU) 68

6.3.1.16 Aktualisierung der Uhrzeit (II_UDT) 68

6.3.1.17 Abfrage der unterstützten Variante zur Aktualisierung der Zeit (II_TSV) 69

6.3.1.18 Abfrage der aktuellen eingestellten Zeit (II_GCT) 70

6.3.1.19 Konfiguration der Protokollierung von Ereignissen (II_CLG)....70

6.3.1.20 Export des TAR-Containers (II_EXP) 70

6.3.1.21 Zertifikatsexport (II_EXC)....72

6.3.1.22 Löschen von gespeicherten Daten im Speichermedium (II_DLM) 72

6.3.1.23 Export von Seriennummern (II_ESN)....73

6.3.1.24 Prüfungen zum aktuellen Stand der Signaturzähler (II_CSC) 73

6.3.1.25 Wiederherstellung durch ein Backup (II_RFB) 74

6.3.1.26 Lesen der letzten Log-Nachricht (II_GLL) 75

6.3.1.27 Registrieren von Aufzeichnungssystemen (II_REC) 76

6.3.1.28 Deregistrieren von Aufzeichnungssystemen (II_DRC)....77

6.3.1.29 Starten einer Transaktion (II_STA) 78

6.3.1.30 Aktualisierung einer Transaktion (II_UPD) 79

6.3.1.31 Beenden einer Transaktion (II_FIN)....81

6.3.1.32 Export von Transaktions-Log-Nachrichten (II_EXF) 83

6.3.1.33 Abfrage der unterstützten Varianten für die Aktualisierung von Transaktionen (II_UTV) ...... 95

6.3.1.34 Abfrage der aktuellen Anzahl von Aufzeichnungssystemen der Technischen Sicherheitseinrichtung (II_CNC)....95

6.3.1.35 Abfrage der maximalen Anzahl von simultanen Aufzeichnungssystemen der Technischen Sicherheitseinrichtung (II_MNC) 97

<!-- page: 4 -->

6.3.1.36 Abfrage zu registrierten Aufzeichnungssystemen (II_GRC) 98

6.3.1.37 Abfrage der aktuellen Anzahl von parallel geöffneten Transaktionen (II_CNT) 99

6.3.1.38 Abfrage der maximalen Anzahl von parallelen Transaktionen (II_MNT) 100

6.3.1.39 Abfrage zum Stadium einer Transaktion (II_GTS) 100

6.3.1.40 Abfrage der Transaktionsnummern aller nicht beendeten Transaktionen (II_GOT) 101

6.3.1.41 Abfrage zum aktuellen Transaktionszählers (II_CTC) 102

6.3.1.42 Ausgabe der letzten Transaktions-Log-Nachricht (II_GLT) 103

6.3.1.43 Sperren von Log-Nachrichten von Transaktionen (II_LTL) 104

6.3.1.44 Entsperren von Log-Nachrichten von Transaktionen (II_UTL) 105

6.3.1.45 Verwendung der Technischen Sicherheitseinrichtung durch mehrere Aufzeichnungssysteme (II_MCU) 105

6.3.1.46 Allgemeine Fehlermeldungen (II_ERR).... 106

6.3.1.47 Unterstützung von herstellerspezifische Funktionalitäten der Einbindungsschnittstelle (II_ADD) 124

6.3.2 PRÜFUNGEN DER STANDARDSCHNITTSTELLEN GEMÄß BSI TR-03151-2 (SDI) 124

6.3.2.1 Verwendete Varianten der Einbindungsschnittstelle (SDI_IMP) 124

6.3.2.2 Funktionsnamen der Standardschnittstelle (SDI_FUN).... 124

6.3.2.3 Fehlermeldungen der Standardschnittstelle (SDI_ERR) 128

6.3.2.4 Parameter der Standardschnittstelle (SDI_PAR) 128

6.3.3 PRÜFUNGEN FÜR HERSTELLERSPEZIFISCHE FUNKTIONALITÄTEN DER EINBINDUNGSSCHNITTSTELLE (ADD) 130

6.3.3.1 Beschreibung der Funktionalitäten (ADD_DOC) 130

6.3.3.2 Unterscheidbarkeit herstellerspezifische Funktionalitäten zur Standardschnittstelle (ADD_DIF) 131

6.3.3.3 Abwandlungen von Standardfunktionen (ADD_ABW) 131

6.4 PRÜFUNGEN DER EXPORTDATEN GEMÄB BSI TR-03153-1 (EXP) 131

6.4.1 TAR-FORMAT (EXP_TAR) 131

6.4.2 DATEI INFO.CSV (EXP_INF) 132

6.4.3 LOG-NACHRICHTEN (EXP_LOG) 132

6.5 ERGÄNZUNG ZU PRÜFUNGEN ZUR HERSTELLERDOKUMENTATION (DOC) 138

7 TESTFÄLLE 141

7.1 NOTATION VON TESTFÄLLEN 141

7.1.1 VERWENDUNG VON VARIABLEN 142

7.2 XML SCHEMA 142

LITERATURVERZEICHNIS....144

ANHANG 145

A.1 XML SCHEMA FÜR DIE XML-TESTFÄLLE DER BSI TR-03153-1-TS 145

A.2 XML BEISPIELE 147

A.3 DARSTELLUNG VON XML-TESTFÄLLEN IN EINEM WEBBROWSER 151

<!-- page: 5 -->

## ABKÜRZUNGSVERZEICHNIS 152

## Abbildungsverzeichnis

Abbildung 1: Testdurchführung für eine TSE mit Einbindungsschnittstelle nach [BSI TR-03153-1]......13

Abbildung 2: Erste Phase in Bezug auf das Testen der Funktion startTransaction ....14

Abbildung 3: Zweite Phase in Bezug auf das Testen der Funktion startTransaction....15

Abbildung 4: Darstellung eines XML-Testfalls in einem Webbrowser....151

## Tabellenverzeichnis

Tabelle 1: Profil für das Speichermedium der Technischen Sicherheitseinrichtung ....16

Tabelle 2: Profile für das Sicherheitsmodul....17

Tabelle 3: Profile der Einbindungsschnittstelle gemäß [BSI TR-03153-1]....18

Tabelle 4: Profil für herstellerspezifische Funktionalitäten der Einbindungsschnittstelle ....18

Tabelle 5: Profile für optionale Funktionen....19

Tabelle 6: Profile zu allgemeinen Eigenschaften einer TSE....20

Tabelle 7: ICS - Profile der Eigenschaften der Technischen Sicherheitseinrichtung ....24

Tabelle 8: ICS - Profile der verfügbaren Funktionen der Technischen Sicherheitseinrichtung ....26

Tabelle 9: Angaben zu verwendeten Kryptofunktionen für die Absicherungsschritte der TSE ......27

Tabelle 10: Angaben zu verwendeten Kryptofunktionen der PKI....27

Tabelle 11: Zusätzliche Angaben zu den Komponenten der Technischen Sicherheitseinrichtung ....28

Tabelle 12: Zusätzliche Angaben zum verwendeten Zeitformat....28

Tabelle 13: Zusätzliche Angaben zu der Anzahl von gleichzeitigen Aufzeichnungssystemen der TSE......28

Tabelle 14: Zusätzliche Angaben zu der maximalen Anzahl von parallel geöffneten Transaktionen......28

Tabelle 15: Zusätzliche Angaben zu der maximalen Anzahl von parallel genutzten Technische Sicherheitseinrichtungen....29

Tabelle 16: Weitere Angaben zur TSE....32

Tabelle 17: Testfälle zur Funktionalität des Speichermediums ....35

Tabelle 18: Prüfungen der Speicherkapazität von Speichermedien....35

Tabelle 19: Prüfungen der Zuverlässigkeit von Speichermedien....35

Tabelle 20: Prüfungen für fernverbundene Speichermedien ....35

Tabelle 21: Prüfung zu der genutzten Architektur des Sicherheitsmoduls....37

Tabelle 22: Testfälle zur Konkatenation und Signaturerstellung....39

Tabelle 23: Testfälle zur Zeitführung im Sicherheitsmodul....42

Tabelle 24: Auf Testfälle SM_TME_08_Template, SM_SIG_08_Template anzuwendende Verfeinerungen......42

Tabelle 25: Testfälle für Signaturzähler....43

Tabelle 26: Testfälle zur Transaktionsnummer im Sicherheitsmodul ....44

Tabelle 27: Testfälle der Kryptographieanwendung des Sicherheitsmoduls ....45

Tabelle 28: Testfälle der Public-Key-Infrastruktur von Sicherheitsmodulen....45

Tabelle 29: Testfälle für fernverbundene Sicherheitsmodule....46

Tabelle 30: Testfälle für die Sicherheitsmodulanwendung....46

Tabelle 31: Testfälle zur Deaktivierung des Sicherheitsmoduls ....47

Tabelle 32: Testfälle für die Einbindungsschnittstelle – Authentifizierung von Nutzern ....51

<!-- page: 6 -->

Tabelle 33: Auf Testfälle II_AUT_01_Template, II_AUT_03_Template, II_AUT_04_Template, II_AUT_05_Template, II_LGO_01_Template, II_LGO_02_Template, II_UBP_01_Template und II_UBP_02_Template anzuwendende Verfeinerungen....51

Tabelle 34: Auf Testfall II_AUT_06_Template anzuwendende Verfeinerungen ....52

Tabelle 35: Auf Testfall II_AUT_07_Template anzuwendende Verfeinerungen ....52

Tabelle 36: Auf Testfall II_AUT_08_Template anzuwendende Verfeinerungen....53

Tabelle 37: Auf Testfall II_AUT_09_Template anzuwendende Verfeinerungen ....54

Tabelle 38: Auf Testfälle II_AUT_10_Template und II_AUT_12_Template anzuwendende Verfeinerungen ...56

Tabelle 39: Auf Testfall II_AUT_11_Template anzuwendende Verfeinerungen....56

Tabelle 40: Auf Testfall II_AUT_13_Template anzuwendende Verfeinerungen....56

Tabelle 41: Auf Testfall II_AUT_14_Template anzuwendende Verfeinerungen....58

Tabelle 42: Auf Testfall II_AUT_15_Template anzuwendende Verfeinerungen....58

Tabelle 43: Auf Testfall II_AUT_16_Template anzuwendende Verfeinerungen....59

Tabelle 44: Auf Testfall II_AUT_17_Template anzuwendende Verfeinerungen....59

Tabelle 45: Auf Testfall II_AUT_18_Template anzuwendende Verfeinerungen....60

Tabelle 46: Testfälle für die Einbindungsschnittstelle – Abmelden von Nutzern....60

Tabelle 47: Testfälle für die Einbindungsschnittstelle – Entsperren der PIN eines autorisierten Nutzers .....61

Tabelle 48: Testfälle für die Einbindungsschnittstelle – Initialisierung der Technischen Sicherheitseinrichtung 62

Tabelle 49: Testfälle für die Einbindungsschnittstelle – Setzten von Beschreibungen in der TSE ......62

Tabelle 50: Testfälle für die Einbindungsschnittstelle – Abfrage der Beschreibung der TSE ......63

Tabelle 51: Testfälle für die Einbindungsschnittstelle – Auslösen eines Selbsttests....63

Tabelle 52: Testfälle für die Einbindungsschnittstelle – Geräte-Update 65

Tabelle 53: Testfälle für die Einbindungsschnittstelle – Außerbetriebnahme des Sicherheitsmoduls......65

Tabelle 54: Testfälle für die Einbindungsschnittstelle – Abfrage der Gesamtkapazität des Speichermediums 66

Tabelle 55: Testfälle für die Einbindungsschnittstelle – Abfrage der aktuell verwendeten Speicherkapazität66

Tabelle 56: Testfälle für die Einbindungsschnittstelle – Abfrage der freien Speicherkapazität ......66

Tabelle 57: Testfälle für die Einbindungsschnittstelle – Abfrage zum Gesundheitszustand aller Komponenten der TSE....67

Tabelle 58: Testfälle für die Einbindungsschnittstelle – Abfrage der TSE Version......67

Tabelle 59: Testfälle für die Einbindungsschnittstelle – Abfrage zum Datum des voraussichtlichen Nutzungsendes....68

Tabelle 60: Testfälle für die Einbindungsschnittstelle – Aktualisierung der Zeit im Sicherheitsmodul......69

Tabelle 61: Testfälle für die Einbindungsschnittstelle – Ausgabe der Möglichkeit über die Schnittstelle die Zeit zu stellen....69

Tabelle 62: Testfälle für die Einbindungsschnittstelle – Abfrage der aktuellen eingestellten Zeit ......70

Tabelle 63: Testfälle zu Protokolldateien für die Konfiguration von Ereignissen ....70

Tabelle 64: Testfälle für die Einbindungsschnittstelle – Export aller Log-Nachrichten, zur Verifikation benötigten Zertifikate und Zusatzdateien....71

Tabelle 65: Testfälle für die Einbindungsschnittstelle - Ausgabe der Zertifikate der Zertifikatskette ......72

Tabelle 66: Testfälle für die Einbindungsschnittstelle – Löschen der Log-Nachrichten ......72

Tabelle 67: Testfälle für die Einbindungsschnittstelle – Ausgabe der Seriennummern ......73

Tabelle 68: Testfälle für die Einbindungsschnittstelle – Ausgabe des aktuellen Stands des Signaturzählers ...74

Tabelle 69: Testfälle für die Einbindungsschnittstelle – Wiedereinspielung von Backups von Log-Nachrichten 75

Tabelle 70: Testfälle für die Einbindungsschnittstelle – Ausgabe der zuletzt erzeugten Log-Nachricht......75

Tabelle 71: Testfälle für die Einbindungsschnittstelle – Registrieren von Aufzeichnungssystemen ......76

<!-- page: 7 -->

Tabelle 72: Testfälle für die Einbindungsschnittstelle – Deregistrierung von Aufzeichnungssystemen......77

Tabelle 73: Testfälle für die Einbindungsschnittstelle – Starten einer Transaktion ....78

Tabelle 74: Testfälle für die Einbindungsschnittstelle – Aktualisieren einer Transaktion ....80

Tabelle 75: Testfälle für die Einbindungsschnittstelle – Beenden einer Transaktion....83

Tabelle 76: Testfälle für die Einbindungsschnittstelle – gefilterter Export von Transaktions-Log-Nachrichten 94

Tabelle 77: Testfälle für die Einbindungsschnittstelle – Ausgabe der möglichen Varianten, wie Updates für Transaktionen durchgeführt werden können....95

Tabelle 78: Testfälle für die Einbindungsschnittstelle – Ausgabe der Anzahl von Aufzeichnungssystemen, die aktuell an nicht beendeten Transaktionen beteiligt sind....97

Tabelle 79: Testfälle für die Einbindungsschnittstelle – Ausgabe der maximalen Anzahl von Aufzeichnungssystemen, die gleichzeitig Transaktionen protokollieren können....97

Tabelle 80: Testfälle für die Einbindungsschnittstelle – Abfrage zu registrierten Aufzeichnungssystemen ....98

Tabelle 81: Testfälle für die Einbindungsschnittstelle – Ausgabe der Anzahl von offenen Transaktionen.... 100

Tabelle 82: Testfälle für die Einbindungsschnittstelle – Ausgabe der maximalen Anzahl von offenen Transaktionen, die gleichzeitig verwaltet werden können....100

Tabelle 83: Testfälle für die Einbindungsschnittstelle – Ausgabe des Stadiums in welchem sich eine Transaktion befindet....101

Tabelle 84: Testfälle für die Einbindungsschnittstelle – Ausgabe der Transaktionsnummern aller nicht beendeten Transaktionen....102

Tabelle 85: Testfälle für die Einbindungsschnittstelle – Ausgabe des aktuellen Stands des Transaktionszählers 102

Tabelle 86: Testfälle für die Einbindungsschnittstelle – Ausgabe der zuletzt erzeugten Transaktions-Log-Nachricht....104

Tabelle 87: Testfälle für die Einbindungsschnittstelle – Unterbindung der Aufzeichnung von Transaktionen 104

Tabelle 88: Testfälle zum Entsperren von Log-Nachrichten von Transaktionen 105

Tabelle 89: Testfälle für die Einbindungsschnittstelle – Verwendung der Technischen Sicherheitseinrichtung durch mehrere Aufzeichnungssysteme .... 106

Tabelle 90: Testfälle für Allgemeine Fehlermeldungen von Funktionen 110

Tabelle 91: Auf Testfall II_ERR_01_Template anzuwendende Verfeinerungen.... 112

Tabelle 92: Auf Testfälle II_ERR_02_Template und II_ERR_03_Template anzuwendende Verfeinerungen.. 113

Tabelle 93: Auf Testfall II_ERR_04_Template anzuwendende Verfeinerungen.... 113

Tabelle 94: Auf Testfall II_ERR_05_Template anzuwendende Verfeinerungen.... 115

Tabelle 95: Auf Testfall II_ERR_06_Template anzuwendende Verfeinerungen.... 115

Tabelle 96: Auf Testfall II_ERR_07_Template anzuwendende Verfeinerungen.... 117

Tabelle 97: Auf Testfälle II_ERR_08_Template, II_ERR_09_Template, II_ERR_11_Template, II_ERR_12_Template und II_ERR_13_Template anzuwendende Verfeinerungen.... 118

Tabelle 98: Auf Testfall II_ERR_10_Template anzuwendende Verfeinerungen.... 119

Tabelle 99: Auf Testfall II_ERR_14_Template anzuwendende Verfeinerungen.... 121

Tabelle 100: Auf Testfall II_ERR_15_Template anzuwendende Verfeinerungen 122

Tabelle 101: Auf Testfall II_ERR_16_Template anzuwendende Verfeinerungen 123

Tabelle 102 Auf Testfall II_ERR_17_Template anzuwendende Verfeinerungen.... 124

Tabelle 103: Testfälle für die Einbindungsschnittstelle – Unterstützung von herstellerspezifische Funktionalitäten der Einbindungsschnittstelle 124

Tabelle 104: Testfälle zu verwendeten Variante der Einbindungsschnittstelle.... 124

Tabelle 105: Prüfungen der Beschreibung der herstellerspezifische Funktionalitäten der Einbindungsschnittstelle 124

<!-- page: 8 -->

Tabelle 106: Auf Testfälle SDI_FUN_01_Template und SDI_ERR_01_Template anzuwendende Verfeinerungen 127

Tabelle 107: Prüfungen der Parameter der Standardschnittstelle.... 128

Tabelle 108: Prüfungen der Parameter der Standardschnittstelle.... 128

Tabelle 109: Auf Testfall SDI_PAR_01_Template anzuwendende Verfeinerungen.... 130

Tabelle 110: Prüfungen der Beschreibung der herstellerspezifische Funktionalitäten der Einbindungsschnittstelle .... 130

Tabelle 111: Prüfungen der Unterscheidbarkeit herstellerspezifische Funktionalitäten zur Einbindungsschnittstelle gemäß BSI TR-03151-1.... 131

Tabelle 112: Prüfungen der herstellerspezifische Funktionalitäten die Abwandlungen von Standardfunktionen sind.... 131

Tabelle 113: Prüfungen der Exportschnittstelle gemäß BSI TR-03153-1 – TAR-Format.... 131

Tabelle 114: Prüfungen der Exportschnittstelle gemäß BSI TR-03153-1 – Initialisierungsdaten...... 132

Tabelle 115: Prüfungen der Exportschnittstelle gemäß BSI TR-03153-1 – Log-Nachrichten.... 136

Tabelle 116: Auf Testfälle EXP_LOG_01_Template, EXP_LOG_02_Template, EXP_LOG_03_Template, EXP_LOG_04_Template und und EXP_LOG_26_Template anzuwendende Verfeinerungen.... 138

Tabelle 117: Prüfungen zur Herstellerdokumentation.... 140

Tabelle 118: Definition der Informationen für einen Testfall.... 142

Tabelle 119: Definition der Informationen für einen Testschritt.... 143

<!-- page: 9 -->

## 1 Einleitung

## 1.1 Motivation und Ziele

Die Technische Richtlinie [BSI TR-03153-1] definiert Anforderungen an Technische Sicherheitseinrichtungen für elektronische Aufzeichnungssysteme.

Diese Anforderungen müssen von Herstellern einer Technischen Sicherheitseinrichtung in den Produkten umgesetzt werden. Die vorliegende Testspezifikation zur [BSI TR-03153-1] definiert Anforderungen an Konformitätsprüfungen einer Technischen Sicherheitseinrichtung.

Anhand des Prüfungsergebnisses kann eine Aussage getroffen werden, ob das Verhalten und die Funktionalität einer Technischen Sicherheitseinrichtung konform zur [BSI TR-03153-1] sind.

Diese Prüfvorschriften ermöglichen eine einheitliche und konsistente Prüfung unterschiedlicher Implementierungen der Technischen Sicherheitseinrichtung durch verschiedene Prüfstellen mit vergleichbaren Prüfergebnissen.

## Hinweis:

Es gelten weiterhin alle Anforderungen der Technischen Richtlinie [BSI TR-03153-1], welche von Herstellern erfüllt werden müssen, auch dann, falls es keinen zu der Anforderung gehörenden Testfall gibt.

## 1.2 Inhalt und Abgrenzung

Das vorliegende Dokument enthält verbindliche Anforderungen an die Prüfung von Technischen Sicherheitseinrichtungen (TSE) für Aufzeichnungssysteme gemäß [BSI TR-03153-1].

Anhand einer Konformitätsprüfung soll festgestellt werden, ob die bereitgestellte Funktionalität einer Technischen Sicherheitseinrichtung konform zu den entsprechenden Anforderungen in der Technischen Richtlinie [BSI TR-03153-1] und deren nachgelagerten Richtlinien und Anforderungen ist.

Diese Technische Richtlinie definiert in der Hauptsache Anforderungen für die folgenden Prüfungen:

- Prüfung der Funktionalität für die Sicherung von Anwendungsdaten und den vom Sicherheitsmodul erzeugten Protokolldaten.

- Prüfung der Exportfunktion für abgesicherte Daten.

- Prüfung der Einbindungsschnittstelle.

- Prüfung der Vollständigkeit der Funktionalität von herstellerspezifischen Einbindungsschnittstellen.

Bedingt durch weitere verbindliche Anforderungen der [BSI TR-03153-1] sind im Rahmen einer Zertifizierung/Konformitätsprüfung von Technischen Sicherheitseinrichtungen ergänzende formelle Prüfungen notwendig. Die hierzu zu erstellenden Herstellererklärungen werden auf Vollständigkeit und Plausibilität geprüft.

Folgenden Prüfaspekte werden von dieser Technischen Richtlinie beispielsweise nicht betrachtet:

- Prüfung der elektronischen Aufzeichnungssysteme (Registrierkassen, Taxameter, etc.),

- Prüfung der durch die Common Criteria-Zertifizierung abgedeckten Sicherheitseigenschaften der Technischen Sicherheitseinrichtung.

<!-- page: 10 -->

## 2 Generelle Anforderungen an die Durchführung von Prüfungen und den Prüfbericht

Anforderungen an die Prüfung und den Prüfbericht werden im Rahmen des Produktzertifizierungsprogramm für Technische Sicherheitseinrichtungen gemäß BSI TR-03153 sowie im Produktzertifizierungssystem festgelegt. Das Produktzertifizierungssystem sowie das zu TR-03153 gehörende Produktzertifizierungsprogramm werden auf der Webseite des BSI unter folgenden Link veröffentlicht:

https://www.bsi.bund.de/DE/Themen/Unternehmen-und-Organisationen/Standards-und-Zertifizierung/Zertifizierung-und-Anerkennung/Zertifizierung-von-Produkten/Zertifizierung-nach-TR/Allgemeine-Informationen/allgemeine-informationen_node.html

<!-- page: 11 -->

## 3 Weitere Anforderungen an die Durchführung von Prüfungen von Technischen Sicherheitseinrichtungen

Die Einbindungsschnittelle dient zur Anbindung der Technischen Sicherheitseinrichtung an das elektronische Aufzeichnungssystem. Über die Einbindungsschnittstelle wird ein Großteil der Tests der Technischen Sicherheitseinrichtung durchgeführt. Die Validierung der Aufzeichnungen und Funktionalitäten findet größtenteils unter Verwendung von exportierten (abgesicherten) Daten an der Exportschnittstelle statt.

Die Einbindungsschnittstellen müssen den in der Technischen Richtlinie [BSI TR-03151-1] genannten Anforderungen genügen. Genaueres regelt die Technischen Richtlinie [BSI TR-03153-1].

Alle Implementierungen der Einbindungsschnittstellen, unabhängig davon ob sie herstellerspezifisch sind oder den Vorgaben der Technischen Richtlinie [BSI TR-03151-2] folgen, müssen vom Hersteller für die Prüfung bereitgestellt und erfolgreich überprüft werden. Genaueres regelt die Technischen Richtlinie [BSI TR-03153-1].

Eine manuelle Ablaufsteuerung an den Schnittstellen und eine Parameterveränderung müssen möglich sein. Zusätzlich muss der Hersteller die notwendigen Mittel für das Aufrufen der einzelnen Funktionalitäten der Einbindungsschnittstelle und das Empfangen der zurückgegebenen Werte zur Verfügung stellen.

## 3.1 Aufbau und Ablauf der praktischen Testdurchführung bei einer TSE

Die Abbildung 1 zeigt den allgemeinen Aufbau der Testdurchführung.

Hierbei repräsentiert die Abbildung 1 den allgemeinen Aufbau für eine Technische Sicherheitseinrichtung, die eine Einbindungsschnittstelle gemäß [BSI TR-03153-1] bereitstellt.

Im Rahmen dieser Technischen Richtlinie erfolgen konkreten Angaben zum Aufbau der Testdurchführung. Je nach Implementierung können Komponenten der TSE lokal oder fernverbunden implementiert sein.

Der Ablauf der praktischen Testdurchführung erfolgt meistens durch einen Aufruf von Funktionen über die Einbindungsschnittstelle sowie der Auswertung von Rückgabewerten und Ausgaben über die Exportschnittstelle.

Die Funktionsaufrufe begründen sich aus den Anforderungen der in diesem Dokument beschriebenen Testfälle. Hierzu notwendige Prüfschritte und weitere Details zu erwarteten Ergebnissen sind in den XML Beschreibungen der Testfälle (s. Kapitel 7.2) zu finden.

<!-- page: 12 -->

![Figure](images/image_000001_daee2316b2395ee7.png)

## 3.2 Beispiel einer Testdurchführung

Im Folgenden wird die allgemeine Ausführung von Konformitätstests für die erforderliche Einbindungsschnittstelle nach [BSI TR-03151-2] anhand eines Tests in Bezug auf die Funktionalität zum Starten einer Transaktion skizziert. Die entsprechende Funktionalität wird hierbei in Form der Funktion startTransaction bereitgestellt.

Die Abbildung 2 stellt beispielhaft die erste Phase des Tests für die Funktion startTransaction dar. Der Prüfer löst den Aufruf der Funktion startTransaction aus. Hierbei werden der Funktion die Seriennummer des Aufzeichnungssystems, die Daten des Vorgangs und die Art des Vorgangs über die entsprechenden Eingabeparameter der Funktion übergeben. Innerhalb der Technischen Sicherheitseinrichtung erfolgt nun die Absicherung der übergebenen Daten und der entsprechenden Protokolldaten, wobei die abgesicherten Daten im Speichermedium der Technischen Sicherheitseinrichtung gespeichert werden. Anschließend gibt die Funktion startTransaction die folgenden Werte als Rückgabeparameter zurück:

- Transaktionsnummer,

• Zeitpunkt der Protokollierung,

• Seriennummer der Technischen Sicherheitseinrichtung,

- Signaturzähler,

- Prüfwert (Signatur).

<!-- page: 13 -->

Anschließend kann der Prüfer die Korrektheit dieser Rückgabeparameter überprüfen.

![Figure](images/image_000002_661d3e392dc0c154.png)

Die Abbildung 3 zeigt die zweite Phase des Tests, in der überprüft werden soll, ob die entsprechenden abgesicherten Daten im Rahmen der Ausführung der Funktion startTransaction korrekt gespeichert wurden. Hierzu löst der Prüfer den Aufruf der Funktion exportLogMessages der Einbindungsschnittstelle gemäß [BSI TR-03153-1] aus, um die entsprechenden abgesicherten Daten in Form einer Log-Nachricht über die Exportschnittstelle zu exportieren. Eine Ausprägung der Export-Funktion, exportFilteredTransactionLogs, ermöglicht den gezielten Export der Log-Nachrichten für einen bestimmten Vorgang anhand der betreffenden Transaktionsnummer. Die exportierten Daten werden von der Exportschnittstelle in dem vorgegebenen Format exportiert. Anschließend kann eine Prüfung erfolgen, ob

1. eine entsprechende Log-Nachricht exportiert wurde.

2. die folgenden Daten korrekt in der entsprechenden Log-Nachricht abgebildet werden:

- Anwendungsdaten (Seriennummer des Aufzeichnungssystems, die Daten des Vorgangs und der Typ des Vorgangs), die beim Aufruf der Funktion startTransaction in Phase 1 des Tests (siehe Abbildung 2) übergeben wurden.

- Protokolldaten (Transaktionsnummer, Zeitpunkt der Absicherung, Seriennummer der Technischen Sicherheitseinrichtung, Signaturzähler, Prüfwert), die im Rahmen der Ausführung der Funktion

<!-- page: 14 -->

startTransaction vom Sicherheitsmodul erzeugt und als Rückgabeparameter von startTransaction zurückgegeben wurden (siehe Abbildung 2).

![Figure](images/image_000003_a02679931085275d.png)

<!-- page: 15 -->

# 4 Profile

Die Technische Sicherheitseinrichtung besteht aus den folgenden Komponenten:

- Speichermedium,

- Sicherheitsmodul,

- Exportschnittstelle,

• Einbindungsschnittstelle.

Die folgenden Profile dienen zur Auswahl von Testfällen bei unterschiedlichen Ausprägungen der Komponenten der Technischen Sicherheitseinrichtungen. Beispiel: Eine Technische Sicherheitseinrichtung kann über fernverbundene Komponenten des Sicherheitsmoduls verfügen. Somit gilt für diese TSE das Profil SM_REMOTE. Damit sind alle Tests mit dem Profil SM_REMOTE auszuwählen und zu bestehen.

Eine Kombination von mehreren Profilen führt zur Auswahl der Schnittmenge der beiden Profile.

Beispiel: Einem Testfall sind die Profile SM_MULTI und SM_NOAGG zugeordnet. Somit ist der Test nur zu bestehen, wenn es sich um ein Sicherheitsmodul handelt, welches mehrere parallele Transaktionen verwalten kann und keine Aggregierung von Aktualisierungen vornimmt.

## 4.1 Speichermedium-Profile

<table><tr><td>Profil ID</td><td>Beschreibung</td></tr><tr><td>STORAGE_BASIC</td><td>Tests und formelle Prüfungen, die von allen Speicher-medien von Technischen Sicherheitseinrichtungen er-füllt werden müssen.</td></tr><tr><td>STORAGE_REMOTE</td><td>Formelle Prüfungen, die sich ausschließlich auf fernverbundene Speichermedien beziehen.</td></tr></table>

Tabelle 1: Profil für das Speichermedium der Technischen Sicherheitseinrichtung

## 4.2 Sicherheitsmodul-Profile

<table><tr><td>Profil ID</td><td>Beschreibung</td></tr><tr><td>SM_BASIC</td><td>Tests und formelle Prüfungen, die von allen Sicherheitsmodulen von Technischen Sicherheitseinrichtungen erfüllt werden müssen.</td></tr><tr><td>SM_NOAGG</td><td>Tests für Sicherheitsmodule welche Aktualisierungen (Updates) immer direkt signieren und nicht aggregieren.</td></tr><tr><td>SM_AGG</td><td>Tests für Sicherheitsmodule, welche Aktualisierungen (Updates) aggregieren und zusammengefasst absichern (signieren) können.</td></tr></table>

<!-- page: 16 -->

<table><tr><td>Profil ID</td><td>Beschreibung</td></tr><tr><td>SM_INDEF</td><td>Tests für TSEn, welche Log-Nachrichten für aggregierte Aktualisierungen erzeugen kann, in denen indefinite length encoding verwendet wird.</td></tr><tr><td>SM_NO_INDEF</td><td>Tests für TSEn, welche keine Log-Nachrichten erzeugen kann, in denen indefinite length encoding verwendet wird.</td></tr><tr><td>SM_MULTI</td><td>Tests für Sicherheitsmodule, welche mehrere Transaktionen parallel verwalten können.1</td></tr><tr><td>SM_REMOTE</td><td>Tests für fernverbundene Sicherheitsmodule.</td></tr><tr><td>SM_REMOTE_COMPONENTS</td><td>Tests für Sicherheitsmodule mit fernverbundenen Komponenten.</td></tr><tr><td>CSP_ENTITY</td><td>Tests für TSEn deren CSP-Einheiten zu einem sicherheits-einrichtungsübergreifenden CSP zusammengefasst werden.</td></tr><tr><td>CSP_CLUSTER</td><td>Tests für TSEn deren Krypto-Kern als Cluster betrieben wird.</td></tr><tr><td>CSP_LIGHT</td><td>Tests für TSEn die einen CSP-Light als Krypto-Kern verwenden.</td></tr><tr><td>SMAADMIN_AVAILABLE</td><td>Test, wenn ein Administrator an der Sicherheitsmodulan-wendung angemeldet werden kann.</td></tr></table>

Tabelle 2: Profile für das Sicherheitsmodul

# 4.3 Schnittstellen-Profile

<table><tr><td>Profil ID</td><td>Beschreibung</td></tr><tr><td>II</td><td>Tests für alle Einbindungsschnittstellen.Die Tests umfassen alle Funktionen und Eigenschaften der Einbindungsschnittstelle gemäß [BSI TR-03153-1] und [BSI TR-03151-1].</td></tr><tr><td>SDI</td><td>Tests für Implementierungen der Einbindungsschnittstelle nach [BSI TR-03151-2].</td></tr><tr><td>AUDIT_MODIFY</td><td>Tests, wenn die Einstellungen der Audit-Funktionalität der Sicherheitsmodulanwendung nach der initialen Einstellung verändert werden können.</td></tr></table>

$ ^{1} $  Die maximale Anzahl der parallelen Transaktionen ist auf dem ICS zu nennen.

<!-- page: 17 -->

<table><tr><td>Profil ID</td><td>Beschreibung</td></tr><tr><td>MULTI_CLIENT</td><td>Tests für Technische Sicherheitseinrichtungen, die eine gleichzeitige Protokollierung von Transaktionen durch mehrere Aufzeichnungssysteme ermöglichen.</td></tr><tr><td>NO_MULTI_CLIENT</td><td>Tests für Technische Sicherheitseinrichtungen, die nur eine Protokollierung von Transaktionen durch ein Aufzeichnungssystem ermöglichen.</td></tr><tr><td>LIMITED_CLIENTS_TRACKED</td><td>Tests, wenn die TSE eine begrenzte Anzahl an Aufzeichnungssystemen unterstützt und die aktuelle Anzahl der Aufzeichnungssysteme nachgehalten wird.</td></tr><tr><td>UNLIMITED_CLIENTS_NOT_TRACKED</td><td>Tests, wenn die TSE eine unbegrenzte Anzahl an Aufzeichnungssystemen unterstützt aber die aktuelle Anzahl der Aufzeichnungssysteme nicht nachgehalten wird.</td></tr></table>

Tabelle 3: Profile der Einbindungsschnittstelle gemäß [BSI TR-03153-1]

<table><tr><td>Profil ID</td><td>Beschreibung</td></tr><tr><td>ADDITIONAL_FUNCTIONALITIES</td><td>Tests, wenn die Einbindungsschnittstelle Funktionalitäten bereitstellt, die nicht in der [BSI TR-03153-1] beschrieben sind.</td></tr><tr><td>NO_ADDITIONAL_FUNCTIONALITIES</td><td>Tests, wenn die Einbindungsschnittstelle keine Funktionalitäten bereitstellt, die nicht in der [BSI TR-03153-1] beschrieben sind.</td></tr></table>

Tabelle 4: Profil für herstellerspezifische Funktionalitäten der Einbindungsschnittstelle

<table><tr><td>Name der optionalen Funktion</td><td>Profil ID wenn die Funktion unterstützt wird</td><td>Profil ID wenn die Funktion nicht unterstützt wird</td></tr><tr><td>updateDevice</td><td>II_UPDATEDEVICE</td><td>II_NO_UPDATEDEVICE</td></tr><tr><td>getTotalMemory</td><td>II_TOTALMEMORY</td><td>II_NO_TOTALMEMORY</td></tr><tr><td>getUsedMemory</td><td>II_USEDMEMORY</td><td>II_NO_USEDMEMORY</td></tr><tr><td>getFreeMemory</td><td>II_FREEMEMORY</td><td>II_NO_FREEMEMORY</td></tr><tr><td>getDeviceHealth</td><td>II_DEVICHEALTH</td><td>II_NO_DEVICHEALTH</td></tr><tr><td>getComponentVersions</td><td>II_GETVERSIONS</td><td>II_NO_GETVERSIONS</td></tr><tr><td>getEndOfUsageDate</td><td>II_ENDOFUSAGEDATE</td><td>II_NO_ENDOFUSAGEDATE</td></tr><tr><td>updateTime</td><td>II_UPDATETIME</td><td>II_NO_UPDATETIME</td></tr></table>

<!-- page: 18 -->

<table><tr><td>Name der optionalen Funktion</td><td>Profil ID wenn die Funktion unterstützt wird</td><td>Profil ID wenn die Funktion nicht unterstützt wird</td></tr><tr><td>getCurrentSeTime</td><td>II_CURRENTTIME</td><td>II_NO_CURRENTTIME</td></tr><tr><td>configureLogging</td><td>II_CONFIGLOGGING</td><td>II_NO_CONFIGLOGGING</td></tr><tr><td>deleteLogMessages</td><td>II_DELETELOGS</td><td>II_NO_DELETELOGS</td></tr><tr><td>restoreLogsFromBackup</td><td>II_RESTOREBACKUP</td><td>II_NO_RESTOREBACKUP</td></tr><tr><td>exportFilteredTransactionLogs</td><td>II_EXPORTFILTERED</td><td>II_NO_EXPORTFILTERED</td></tr><tr><td>getCurrentNumberOfClients</td><td>II_CURNOCLIENTS</td><td>II_NO_CURNOCLIENTS</td></tr><tr><td>getMaxNumberOfClients</td><td>II_MAXNOCLIENTS</td><td>II_NO_MAXNOCLIENTS</td></tr><tr><td>getRegisteredClients</td><td>II_REGISTEREDCLIENTS</td><td>II_NO_REGISTEREDCLIENTS</td></tr><tr><td>getCurrentNumberOfTransactions</td><td>II_CURNOTRANSACTIONS</td><td>II_NO_CURNOTRANSACTIONS</td></tr><tr><td>getMaxNumberOfTransactions</td><td>II_MAXNOTRANSACTIONS</td><td>II_NO_MAXNOTRANSACTIONS</td></tr><tr><td>getTransactionState</td><td>II_TRANSACTIONSTATE</td><td>II_NO_TRANSACTIONSTATE</td></tr><tr><td>getOpenTransactions</td><td>II_OPENTRANSACTIONS</td><td>II_NO_OPENTRANSACTIONS</td></tr><tr><td>getLastTransactionLogMessage</td><td>II_LASTTRANSLOG</td><td>II_NO_LASTTRANSLOG</td></tr><tr><td>lockTransactionLogging</td><td>II_LOCKTRANSLOGGING</td><td>II_NO_LOCKTRANSLOGGING</td></tr><tr><td>unlockTransactionLogging</td><td>II_UNLOCKTRANSLOGGING</td><td>II_NO_UNLOCKTRANSLOGGING</td></tr></table>

Tabelle 5: Profile für optionale Funktionen

# 4.4 Allgemeine Profile

<table><tr><td>Profil ID</td><td>Beschreibung</td></tr><tr><td>TIME_SYNC</td><td>Tests für Technische Sicherheitseinrichtungen, die über einen Mechanismus, zum eigenständigen Stellen der Zeit des Sicherheitsmoduls (ohne Übergabe eines Zeitwerts), verfügen.</td></tr><tr><td>NO_TIME_SYNC</td><td>Tests für Technische Sicherheitseinrichtungen, die über keinen Mechanismus, zum eigenständigen Stellen der Zeit des Sicherheitsmoduls (ohne Übergabe eines Zeitwerts), verfügen.</td></tr><tr><td>CENTRAL_TIME</td><td>Tests, wenn die Zeit zentral im fernverbundenen Sicherheitsmodul eingestellt wird.</td></tr><tr><td>NO_CENTRAL_TIME</td><td>Tests, wenn die Zeit nicht zentral im fernverbundenen Sicherheitsmodul eingestellt wird.</td></tr></table>

<!-- page: 19 -->

<table><tr><td>Profil ID</td><td>Beschreibung</td></tr><tr><td>DESCRIPTION_SET</td><td>Tests, wenn bei der Produktion eine Beschreibung eingebracht wurde.</td></tr><tr><td>DESCRIPTION_NOT_SET</td><td>Tests, wenn bei der Produktion keine Beschreibung eingebracht wurde.</td></tr><tr><td>RECERT</td><td>Tests, wenn eine neue Version einer bereits zertifizierten TSE geprüft wird und die Beibehaltung der bereits verwendeten Signaturschlüssel geplant ist.</td></tr><tr><td>INTERIM_PKI_RULING</td><td>Test, wenn die TSE bereits nach Version 1.0.1 der [BSI TR-031531.0.1] zertifiziert wurde, wobei das PKI-Konzept mit dem BSI abgestimmt wurde und eine PKI verwendet wird, die über eine Zertifizierung nach Teil 1 der [BSI TR-03145] verfügt.</td></tr><tr><td>NO_INTERIM_PKI_RULING</td><td>Test, wenn die TSE nicht bereits nach Version 1.0.1 der [BSI TR-031531.0.1] zertifiziert wurde, wobei das PKI-Konzept mit dem BSI abgestimmt wurde und keine PKI verwendet wird, die über eine Zertifizierung nach Teil 1 der [BSI TR-03145] verfügt.</td></tr><tr><td>DIRECTORY_SERVICES</td><td>Tests, wenn ein Verzeichnisdienst implementiert ist, über den die Zertifikate der TSE abgerufen werden können.</td></tr><tr><td>UPDATE_EXTERNAL</td><td>Tests, wenn die TSE durch ein externes Programm aktualisiert werden kann.</td></tr><tr><td>UPDATE_EXTERNAL_LOGGED</td><td>Tests, wenn eine Log-Nachricht für den Start einer Aktualisierung erstellt wird, wenn die Aktualisierung nicht über die Einbindungsschnittstelle ausgelöst wurde.</td></tr><tr><td>UPDATE_EXTERNAL_NOT_LOGGED</td><td>Tests, wenn keine Log-Nachricht für den Start einer Aktualisierung erstellt wird, wenn die Aktualisierung nicht über die Einbindungsschnittstelle ausgelöst wurde. .</td></tr><tr><td>EXPORTTOOL</td><td>Tests, wenn für den Export der abgesicherten Daten, in Form des TAR-Containers, ohne Hilfe des Aufzeichnungssystems, zusätzliche Hilfstools benötigt werden.</td></tr><tr><td>NO_EXPORTTOOL</td><td>Tests, wenn für den Export der abgesicherten Daten, in Form des TAR-Containers, ohne Hilfe des AufzeichnungSSystems, keine zusätzlichen Hilfstools benötigt werden.</td></tr><tr><td>PUK_BLOCKABLE</td><td>Tests, wenn als Gegenmaßnahmen gegen Angriffe in Bezug auf das Erraten der PUK dieser zeitweise gesperrt wird.</td></tr></table>

Tabelle 6: Profile zu allgemeinen Eigenschaften einer TSE

<!-- page: 20 -->

# 5 Implementation Conformance Statement

Ein Implementation Conformance Statement (ICS) enthält die für die Durchführung der Konformitätsprüfung benötigten Informationen zur Technischen Sicherheitseinrichtung.

In diesem ICS gibt der Antragsteller an, zu welchen Teilen der Testspezifikation der Technischen Richtlinie die betreffende Technische Sicherheitseinrichtung konform sein soll. Darunter fällt auch die Angabe der unterstützen Kryptographie und die Auswahl von den in Kapitel 3 definierten Profilen.

## 5.1 Herstellererklärung

In der folgenden Auflistung gibt der Antragsteller für die Zertifizierung an, welche Eigenschaften die zu prüfende Technische Sicherheitseinrichtung hat.

<table><tr><td></td><td>Gegenstand</td><td>Daraus folgende Profile</td></tr><tr><td>☑</td><td>Die TSE verfügt über ein Speichermedium.☐ Die TSE hat ein fernverbundenes Speichermedium.</td><td>STORAGE_BASICSTORAGE_REMOTE</td></tr><tr><td>☑</td><td>Die TSE verfügt über ein Sicherheitsmodul.☐ Die TSE hat ein fernverbundenes Sicherheitsmodul</td><td>SM_BASICSM_REMOTE</td></tr><tr><td>☐</td><td>Die TSE hat ein Sicherheitsmodul mit fernverbundenen Komponenten.</td><td>SM_REMOTE_COMPONENTS</td></tr><tr><td>☐</td><td>CSP-Einheiten der TSE werden mit anderen logischen Einheiten zu einem sicherheitseinrichtungsübergreifenden CSP zusammengefasst.</td><td>CSP_ENTITY</td></tr><tr><td>☐</td><td>Die TSE enthält einen Krypto-Kern der als Cluster betrieben wird.</td><td>CSP_CLUSTER</td></tr><tr><td>☐</td><td>Die TSE verwendet einen CSP-Light als Krypto-Kern.</td><td>CSP_LIGHT</td></tr><tr><td>☐</td><td>Es ist ein Verzeichnisdienst implementiert, über den die Zertifikate der TSE abgerufen werden können.</td><td>DIRECTORY_SERVICES</td></tr><tr><td>☐</td><td>Die TSE signiert Aktualisierungen (Updates) direkt und aggregiert diese nicht.UND/ODER</td><td>SM_NOAGG</td></tr><tr><td>☐</td><td>aggregiert Aktualisierungen (Updates) und sichert diese zusammengefasst ab (signiert).</td><td>SM_AGG</td></tr></table>

<!-- page: 21 -->

<table><tr><td></td><td>Gegenstand</td><td>Daraus folgende Profile</td></tr><tr><td>☐</td><td>Die TSE kann Log-Nachrichten für aggregierte Aktualisierungen erzeugen, in denen indefinite length encoding verwendet wird.</td><td>SM_INDEF</td></tr><tr><td></td><td>ODER</td><td></td></tr><tr><td>☐</td><td>Die TSE kann keine Log-Nachrichten erzeugen in denen indefinite length encoding verwendet wird.</td><td>SM_NO_INDEF</td></tr><tr><td>☐</td><td>Die TSE kann mehrere Transaktionen parallel verwalten.</td><td>SM_MULTI</td></tr><tr><td>☐</td><td>Es kann ein Administrator an der Sicherheitsmodulanwendung angemeldet werden.</td><td>SMAADMIN_AVAILABLE</td></tr><tr><td>☑</td><td>Alle Schnittstellen der TSE implementieren alle verpflichtenden Funktionen und Eigenschaften gemäß [BSI TR-03153-1] und [BSI TR-03151-1]</td><td>II</td></tr><tr><td></td><td>UND</td><td></td></tr><tr><td>☑</td><td>die TSE implementiert mindestens eine Schnittstelle gemäß [BSI TR-03151-2]</td><td>SDI</td></tr><tr><td></td><td>UND</td><td></td></tr><tr><td></td><td>☐ die Schnittstellen implementieren neben den Funktionen der Einheitlichen Digitalen Schnittstelle gemäß der [BSI TR-03153-1] keine weitere Funktionen</td><td>NO_ADDITIONAL_FUNCTIONALITIES</td></tr><tr><td></td><td>ODER</td><td></td></tr><tr><td></td><td>☐ die Schnittstellen implementieren neben den Funktionen der Einheitlichen Digitalen Schnittstelle gemäß der [BSi TR-03153-1] weitere Funktionen.</td><td>ADDITIONAL_FUNCTIONALITIES</td></tr><tr><td>☐</td><td>Die TSE verfügt über einen Mechanismus, zum eigenständigen Stellen der Zeit des Sicherheitsmoduls.</td><td>TIME_SYNC</td></tr><tr><td></td><td>ODER</td><td></td></tr><tr><td>☐</td><td>verfügt über keinen Mechanismus, zum eigenständigen Stellen der Zeit des Sicherheitsmoduls.</td><td>NO_TIME_SYNC</td></tr></table>

<!-- page: 22 -->

<table><tr><td></td><td>Gegenstand</td><td>Daraus folgende Profile</td></tr><tr><td>☐</td><td>Die TSE kann zu einem Zeitpunkt nur von einem Aufzeichnungssystem für die Protokollierung von Transaktionen verwendet werden.</td><td>NO_MULTI_CLIENT</td></tr><tr><td></td><td>ODER</td><td></td></tr><tr><td>☐</td><td>kann von mehreren Aufzeichnungssystemen gleichzeitig für die Protokollierung von Transaktionen verwendet werden.</td><td>MULTI_CLIENT</td></tr><tr><td></td><td>☐ Die TSE unterstützt eine begrenzte Anzahl an Aufzeichnungssystemen</td><td>LIMITED_CLIENTS_TRA-CKED</td></tr><tr><td></td><td>ODER</td><td></td></tr><tr><td>☐</td><td>unterstützt eine unbegrenzte Anzahl an Aufzeichnungssystemen und die aktuelle Anzahl der Aufzeichnungssysteme wird nicht nachgehalten.</td><td>UNLIMITED_CLI-ENTS_NOT_TRACKED</td></tr><tr><td>☐</td><td>Die TSE verfügt über eine Beschreibung für die TSE die bei der Produktion eingebracht wurde</td><td>DESCRIPTION_SET</td></tr><tr><td></td><td>ODER</td><td></td></tr><tr><td>☐</td><td>verfügt nicht über eine Beschreibung für die TSE die bei der Produktion eingebracht wurde</td><td>DESCRIPTION_NOT_SET</td></tr><tr><td>☐</td><td>Die Einstellungen der Audit-Funktionalität der Sicherheits-modulanwendung können nach der initialen Einstellung ver-ändert werden.</td><td>AUDIT_MODIFY</td></tr><tr><td>☐</td><td>Die Zeit wird zentral im fernverbundenen Sicherheitsmodul eingestellt</td><td>CENTRAL_TIME</td></tr><tr><td></td><td>ODER</td><td></td></tr><tr><td>☐</td><td>die Zeit wird nicht zentral im fernverbundenen Sicherheits-modul eingestellt</td><td>NO_CENTRAL_TIME</td></tr><tr><td>☐</td><td>Eine neue Version einer bereits zertifizierten TSE wird geprüft und die Beibehaltung der bereits verwendeten Signatur-schlüssel ist geplant.</td><td>RECERT</td></tr></table>

<!-- page: 23 -->

<table><tr><td></td><td>Gegenstand</td><td>Daraus folgende Profile</td></tr><tr><td>☐</td><td>Die TSE wurde bereits nach [BSI TR-03153 1.0.1] zertifiziert, wobei das PKI-Konzept mit dem BSI abgestimmt wurde und eine PKI verwendet wurde, die über eine Zertifizierung nach Teil 1 der [BSI TR-03145] verfügt.</td><td>INTERIM_PKI_RULING</td></tr><tr><td>☐</td><td>ODER</td><td></td></tr><tr><td>☐</td><td>wurde nicht nach [BSI TR-03153 1.0.1] zertifiziert oder verwendet eine PKI die nicht über eine Zertifizierung nach Teil 1 der [BSI TR-03145] verfügt.</td><td>NO_INTERIM_PKI_RU-LING</td></tr><tr><td>☐</td><td>Die TSE kann über eine andere Schnittstelle als die Einheitliche Digitale Schnittstelle gemäß der [BSI TR-03153-1] aktualisiert werden.</td><td>UPDATE_EXTERNAL</td></tr><tr><td>☐</td><td>Bei einer Aktualisierung wird die Log-Nachricht zum Start des Updates erzeugt.</td><td>UPDATE_EXTERNA_LOGGED</td></tr><tr><td>☐</td><td>Bei einer Aktualisierung wird die Log-Nachricht zum Start des Updates nicht erzeugt.</td><td>UPDATE_EXTERNA_NOT_LOGGED</td></tr><tr><td>☐</td><td>Für den Export der abgesicherten Daten, in Form des TAR-Containers, ohne Hilfe des Aufzeichnungssystems, werden zusätzliche Hilfstools benötigt</td><td>EXPORTTOOL</td></tr><tr><td></td><td>ODER</td><td></td></tr><tr><td>☐</td><td>für den Export der abgesicherten Daten, in Form des TAR-Containers, ohne Hilfe des Aufzeichnungssystems, werden keine zusätzlichen Hilfstools benötigt.</td><td>NO_EXPORTTOOL</td></tr><tr><td>☐</td><td>Als Gegenmaßnahmen gegen Angriffe in Bezug auf das Erraten der PUK wird dieser zeitweise gesperrt.</td><td>PUK_BLOCKABLE</td></tr></table>

Tabelle 7: ICS - Profile der Eigenschaften der Technischen Sicherheitseinrichtung

<table><tr><td></td><td>Gegenstand</td><td>Daraus folgende Profile</td></tr><tr><td>☐</td><td>Die TSE unterstützt die Funktion updateDevice ODER</td><td>II_UPDATEDEVICE</td></tr><tr><td>☐</td><td>unterstützt die Funktion updateDevice nicht.</td><td>II_NO_UPDATEDEVICE</td></tr><tr><td>☐</td><td>Die TSE unterstützt die Funktion getTotalMemory ODER</td><td>II_TOTALMEMORY</td></tr></table>

<!-- page: 24 -->

<table><tr><td></td><td>Gegenstand</td><td>Daraus folgende Profile</td></tr><tr><td>□</td><td>unterstützt die Funktion getTotalMemory nicht.</td><td>II_NO_TOTALMEMORY</td></tr><tr><td>□</td><td>Die TSE unterstützt die Funktion getUsedMemory ODER</td><td>II_USEDMEMORY</td></tr><tr><td>□</td><td>unterstützt die Funktion getUsedMemory nicht.</td><td>II_NO_USEDMEMORY</td></tr><tr><td>□</td><td>Die TSE unterstützt die Funktion getFreeMemory ODER</td><td>II_FREEMEMORY</td></tr><tr><td>□</td><td>unterstützt die Funktion getFreeMemory nicht.</td><td>II_NO_FREEMEMORY</td></tr><tr><td>□</td><td>Die TSE unterstützt die Funktion getDeviceHealth ODER</td><td>II_DEVICEHEALTH</td></tr><tr><td>□</td><td>unterstützt die Funktion getDeviceHealth nicht.</td><td>II_NO_DEVICEHEALTH</td></tr><tr><td>□</td><td>Die TSE unterstützt die Funktion getComponentVersions ODER</td><td>II_GETVERSIONS</td></tr><tr><td>□</td><td>unterstützt die Funktion getComponentVersions nicht.</td><td>II_NO_GETVERSIONS</td></tr><tr><td>□</td><td>Die TSE unterstützt die Funktion getEndOfUsageDate ODER</td><td>II_ENDOFUSAGEDATE</td></tr><tr><td>□</td><td>unterstützt die Funktion getEndOfUsageDate nicht.</td><td>II_NO_ENDOFUSAGEDATE</td></tr><tr><td>□</td><td>Die TSE unterstützt die Funktion updateTime ODER</td><td>II_UPDATETIME</td></tr><tr><td>□</td><td>unterstützt die Funktion updateTime nicht.</td><td>II_NO_UPDATETIME</td></tr><tr><td>□</td><td>Die TSE unterstützt die Funktion getCurrentSeTime ODER</td><td>II_CURRENTTIME</td></tr><tr><td>□</td><td>unterstützt die Funktion getCurrentSeTime nicht.</td><td>II_NO_CURRENTTIME</td></tr><tr><td></td><td>Die TSE unterstützt die Funktion configureLogging ODER</td><td>II_CONFIGLOGGING</td></tr><tr><td>□</td><td>unterstützt die Funktion configureLogging nicht.</td><td>II_NO_CONFIGLOGGING</td></tr><tr><td>□</td><td>Die TSE unterstützt die Funktion deleteLogMessages ODER</td><td>II_DELETELOGS</td></tr><tr><td>□</td><td>unterstützt die Funktion deleteLogMessages nicht.</td><td>II_NO_DELETELOGS</td></tr><tr><td>□</td><td>Die TSE unterstützt die Funktion restoreLogsFromBackup ODER</td><td>II_RESTOREBACKUP</td></tr><tr><td>□</td><td>unterstützt die Funktion restoreLogsFromBackup nicht.</td><td>II_NO_RESTOREBACKUP</td></tr><tr><td>□</td><td>Die TSE unterstützt die Funktion exportFilteredTransactionLogs ODER</td><td>II_EXPORTFILTERED</td></tr><tr><td>□</td><td>unterstützt die Funktion exportFilteredTransactionLogs nicht.</td><td>II_NO_EXPORTFILTERED</td></tr><tr><td>□</td><td>Die TSE unterstützt die Funktion getCurrentNumberOfClients ODER</td><td>II_CURNOCLIENTS</td></tr><tr><td>□</td><td>unterstützt die Funktion getCurrentNumberOfClients nicht.</td><td>II_NO_CURNOCLIENTS</td></tr><tr><td>□</td><td>Die TSE unterstützt die Funktion getMaxNumberOfClients ODER</td><td>II_MAXNOCLIENTS</td></tr><tr><td>□</td><td>unterstützt die Funktion getMaxNumberOfClients nicht.</td><td>II_NO_MAXNOCLIENTS</td></tr></table>

<!-- page: 25 -->

<table><tr><td></td><td>Gegenstand</td><td>Daraus folgende Profile</td></tr><tr><td>☐</td><td>Die TSE unterstützt die Funktion getRegisteredClients ODER</td><td>II_REGISTEREDCLIENTS</td></tr><tr><td>☐</td><td>unterstützt die Funktion getRegisteredClients nicht.</td><td>II_NO_REGISTEREDCLIENTS</td></tr><tr><td>☐</td><td>Die TSE unterstützt die Funktion getCurrentNumberOfTransactions ODER</td><td>II_CURNOTRANSACTIONS</td></tr><tr><td>☐</td><td>unterstützt die Funktion getCurrentNumberOfTransactions nicht.</td><td>II_NO_CURNOTRANSAC-TIONS</td></tr><tr><td>☐</td><td>Die TSE unterstützt die Funktion getMaxNumberOfTransactions ODER</td><td>II_MAXNOTRANSACTIONS</td></tr><tr><td>☐</td><td>unterstützt die Funktion getMaxNumberOfTransactions nicht.</td><td>II_NO_MAXNOTRANSAC-TIONS</td></tr><tr><td>☐</td><td>Die TSE unterstützt die Funktion getTransactionState ODER</td><td>II_TRANSACTIONSTATE</td></tr><tr><td>☐</td><td>unterstützt die Funktion getTransactionState nicht.</td><td>II_NO_TRANSACTIONSTATE</td></tr><tr><td>☐</td><td>Die TSE unterstützt die Funktion getOpenTransactions ODER</td><td>II_OPENTRANSACTIONS</td></tr><tr><td>☐</td><td>unterstützt die Funktion getOpenTransactions nicht.</td><td>II_NO_OPENTRANSAC-TIONS</td></tr><tr><td>☐</td><td>Die TSE unterstützt die Funktion getLastTransactionLogMessage ODER</td><td>II_LASTTRANSLOG</td></tr><tr><td>☐</td><td>unterstützt die Funktion getLastTransactionLogMessage nicht.</td><td>II_NO_LASTTRANSLOG</td></tr><tr><td>☐</td><td>Die TSE unterstützt die Funktion lockTransactionLogging ODER</td><td>II_LOCKTRANSLOGGING</td></tr><tr><td>☐</td><td>unterstützt die Funktion lockTransactionLogging nicht.</td><td>II_NO_LOCKTRANSLOGGING</td></tr><tr><td>☐</td><td>Die TSE unterstützt die Funktion unlockTransactionLogging ODER</td><td>II_UNLOCKTRANSLOGGING</td></tr><tr><td>☐</td><td>unterstützt die Funktion unlockTransactionLogging nicht.</td><td>II_NO_UNLOCKTRANSLOGGING</td></tr></table>

Tabelle 8: ICS - Profile der verfügbaren Funktionen der Technischen Sicherheitseinrichtung

In Tabelle 9 macht der Antragssteller Angaben zu kryptographischen Algorithmen, die vom Sicherheitsmodul der Technischen Sicherheitseinrichtung bei Absicherungsschritten verwendet werden.

<table><tr><td>Verwendete Kryptofunktionen</td><td>Angaben des Antragstellers</td></tr><tr><td>Signaturverfahren</td><td></td></tr><tr><td>Signaturformat</td><td></td></tr><tr><td>Hashfunktion</td><td></td></tr></table>

<!-- page: 26 -->

<table><tr><td>Verwendete Kryptofunktionen</td><td>Angaben des Antragstellers</td></tr><tr><td>Länge des Hashwertes</td><td></td></tr><tr><td>EC-Domain-Parameter</td><td></td></tr><tr><td>Klasse des Zufallszahlengenerators</td><td></td></tr></table>

Tabelle 9: Angaben zu verwendeten Kryptofunktionen für die Absicherungsschritte der TSE

In Tabelle 10 macht der Antragssteller Angaben zu verwendeten kryptographischen Algorithmen, der eingesetzten Public-Key-Infrastruktur (PKI) zur Erzeugung der Signatur von Zertifikaten

<table><tr><td>Verwendete Kryptofunktionen</td><td>Angaben des Antragstellers</td></tr><tr><td>Signaturverfahren</td><td></td></tr><tr><td>Signaturformate</td><td></td></tr><tr><td>Hashfunktionen</td><td></td></tr><tr><td>Länge der Hashwerte</td><td></td></tr><tr><td>EC-Domain-Parameter</td><td></td></tr></table>

Tabelle 10: Angaben zu verwendeten Kryptofunktionen der PKI

Zusätzliche Angaben:

<table><tr><td>Gegenstand</td><td>Angaben des Antragstellers</td></tr><tr><td>Größe des für das Speichern von Log-Nachrichten nutzbaren Speichers</td><td></td></tr><tr><td>Anzahl der Transaktions-Log-Nachrichten, die erwartet gespeichert werden können.</td><td></td></tr><tr><td>Methode zur Schätzung der Anzahl der Transaktions-Log-Nachrichten, die erwartet gespeichert werden können.</td><td>Details in gesonderter Dokumentation.Namen und Version (und ggf. Kapitel) der Dokumentation:</td></tr><tr><td>Maximale Anzahl an Lösch-/Schreibzyklen des für Transaktionen nutzbaren Speichers</td><td></td></tr><tr><td>Maximale Größe des Transaktionszählers</td><td></td></tr><tr><td>Maximale Anzahl an Lösch-/Schreibzyklen des Transaktionszählers</td><td></td></tr><tr><td>Maximale Größe des Signaturzählers</td><td></td></tr></table>

<!-- page: 27 -->

<table><tr><td>Gegenstand</td><td>Angaben des Antragstellers</td></tr><tr><td>Maximale Anzahl an Lösch-/Schreibzyklen des Signaturzählers</td><td></td></tr></table>

Tabelle 11: Zusätzliche Angaben zu den Komponenten der Technischen Sicherheitseinrichtung

<table><tr><td>Gegenstand</td><td>Angaben des Antragstellers</td></tr><tr><td>Welches Zeitformat wird in Lognachrichten verwendet (genau eins)?</td><td>□ UTC Time□ Generalized Time□ Unix Time</td></tr><tr><td>Welches Zeitformat kann als Input für die Funktion updateTime verwendet werden, falls diese implementiert ist und die TSE über keinen Mechanismus zum eigenständigen Stellen der Zeit des Sicherheitsmoduls verfügt (mindestens 1)?</td><td>□ UTC Time□ Generalized Time□ Unix Time</td></tr><tr><td>Welcher ist der frühste von der Zeitführung der TSE verarbeitbare Zeitpunkt?</td><td></td></tr><tr><td>Welcher ist der späteste von der Zeitführung der TSE verarbeitbare Zeitpunkt?</td><td></td></tr></table>

Tabelle 12: Zusätzliche Angaben zum verwendeten Zeitformat

<table><tr><td>Gegenstand</td><td>Angaben des Antragstellers</td></tr><tr><td>Maximale Anzahl von Aufzeichnungssystemen, die die TSE gleichzeitig zur Absicherung von Transaktionen nutzen können.</td><td></td></tr></table>

Tabelle 13: Zusätzliche Angaben zu der Anzahl von gleichzeitigen Aufzeichnungssystemen der TSE

<table><tr><td>Gegenstand</td><td>Angaben des Antragstellers</td></tr><tr><td>Maximale Anzahl der parallel geöffneten Transaktionen, die das Sicherheitsmodul verwalten kann.</td><td></td></tr></table>

Tabelle 14: Zusätzliche Angaben zu der maximalen Anzahl von parallel geöffneten Transaktionen

<!-- page: 28 -->

<table><tr><td>Gegenstand</td><td>Angaben des Antragstellers</td></tr><tr><td>Maximale Anzahl der Technische Sicherheitseinrichtungen, die mit einem Krypto-Kern verbunden sein können, ohne dass mit Performanceeinbußen gerechnet werden muss.</td><td></td></tr></table>

Tabelle 15: Zusätzliche Angaben zu der maximalen Anzahl von parallel genutzten Technische Sicherheitseinrichtungen

In der nachfolgenden Tabelle macht der Antragssteller weitere Angaben zur TSE. Dort wird auch angezeigt, ob detaillierte Angaben in einer gesonderten Dokumentation zu erfolgen haben.

<table><tr><td>Gegenstand</td><td>Angaben des Antragstellers</td></tr><tr><td>Benennen Sie Hersteller, Modell, Version und Zertifizierungs-ID(s) der gesamten TSE</td><td></td></tr><tr><td>Benennen Sie Hersteller, Modell und Version des Speichermediums</td><td></td></tr><tr><td>Benennen Sie Hersteller, Modell und Version der Einbindungsschnittstelle</td><td></td></tr><tr><td>Benennen Sie Hersteller, Modell, Version und Zertifizierungs-ID(s) des Krypto-Kerns (CSP)</td><td></td></tr><tr><td>Benennen Sie Hersteller, Modell, Version und Zertifizierungs-ID(s) der Sicherheitsmodulanwendung (SMAERS)</td><td></td></tr></table>

<!-- page: 29 -->

<table><tr><td>Gegenstand</td><td>Angaben des Antragstellers</td></tr><tr><td>Beschreiben Sie welche Längen für Inputs bei den Funktionen authenticateUser, unblockPin, setDescription, updateDevice, restoreLogsFromBackup, registerClient, deregisterClient, startTransaction, updateTransaction, finishTransaction, exportFilteredTransactionLogs unterstützt werden. Listen Sie hier Namen und Version (und ggf. Kapitel) dieser Übersicht.</td><td>Details in gesonderter Dokumentation.Namen und Version (und ggf. Kapitel) der Dokumentation:</td></tr><tr><td>Beschreiben Sie, wie der Fehler ErrorParameterSyntax für jede Funktion provoziert werden kann. Sollte der Fehler nicht provoziert werden können, erläutern Sie warum dies nicht möglich ist. Listen Sie hier Namen und Version (und ggf. Kapitel) dieser Beschreibung.</td><td>Details in gesonderter Dokumentation.Namen und Version (und ggf. Kapitel) der Dokumentation:</td></tr><tr><td>Reichen Sie eine Übersicht ein welche Funktion welche Fehlermeldungen in welchen Situationen werfen kann. Listen Sie hier Namen und Version (und ggf. Kapitel) dieser Übersicht.</td><td>Details in gesonderter DokumentationNamen und Version (und ggf. Kapitel) der Dokumentation:</td></tr><tr><td>Verwendet die TSE neben dem Verfahren zur Berechnung von Prüfwerten, weitere kryptographische Verfahren?</td><td>☐ Ja☐ Nein</td></tr><tr><td>Bei der Verwendung weiterer kryptographischer Verfahren TSE neben der Berechnung von Prüfwerten werden die allgemeinen Empfehlungen der [BSI TR-02102] eingehalten?</td><td>☐ Ja☐ Nein</td></tr><tr><td>Können in den exportierten TAR-Containern noch andere als von der BSI TR-03153-1 definierte Dateien enthalten sein?</td><td>☐ Ja☐ Nein</td></tr><tr><td>Die TSE unterstützt die folgenden Funktionen:</td><td>Details in gesonderter Dokumentation.Namen und Version (und ggf. Kapitel) der Dokumentation:</td></tr><tr><td>Die TSE verfügt über die folgenden Nutzer:</td><td>☐ unauthenticated☐ logger☐ admin☐ timeadmin</td></tr></table>

<!-- page: 30 -->

<table><tr><td>Gegenstand</td><td>Angaben des Antragstellers</td></tr><tr><td>Die TSE verfügt über mindestens einen weiteren Nutzer - wenn ja, welche?:</td><td>□ Nein□ JaDetails in gesonderter Dokumentation.Namen und Version (und ggf. Kapitel) der Dokumentation:</td></tr><tr><td>Wie lauten die Passwörter/PINs für die verschiedenen Rollen?</td><td>Details in gesonderter Dokumentation.Namen und Version (und ggf. Kapitel) der Dokumentation:</td></tr><tr><td>In welcher Komponente wird der PIN Fehlbedienungszähler geführt?</td><td></td></tr><tr><td>Auf welchen Wert wird der PIN Fehlbedienungszähler gesetzt, wenn eine Authentifizierung erfolgreich war?</td><td></td></tr><tr><td>In welcher Komponente werden für die verschiedenen Nutzer PIN und PUK gespeichert?</td><td></td></tr><tr><td>Welche Gegenmaßnahmen gegen Angriffe in Bezug auf das Erraten der PUK sind implementiert?</td><td>Details in gesonderter Dokumentation.Namen und Version (und ggf. Kapitel) der Dokumentation:</td></tr><tr><td>Unter welchen Bedingungen wird eine Transaktion als verwaist angesehen?</td><td>Details in gesonderter DokumentationNamen und Version (und ggf. Kapitel) der Dokumentation:</td></tr><tr><td>Beschreiben Sie, in welchen Fällen die TSE indefinite length encoding und welchen nicht verwendet und wie diese Zustände durch die Prüfstelle provoziert werden können.</td><td>Details in gesonderter DokumentationNamen und Version (und ggf. Kapitel) der Dokumentation:</td></tr></table>

<!-- page: 31 -->

<table><tr><td>Gegenstand</td><td>Angaben des Antragstellers</td></tr><tr><td>restoreLogsFromBackup: Woran werden Logs anderer TSEn erkannt?</td><td>Details in gesonderter DokumentationNamen und Version (und ggf. Kapitel) der Dokumentation:</td></tr><tr><td>Beschreiben Sie, welche Audit Logs von der TSE erzeugt werden. Diese Übersicht muss die genaue Spezifikation (ASN.1-Definition) der Logs enthalten.</td><td>Details in gesonderter DokumentationNamen und Version (und ggf. Kapitel) der Dokumentation:</td></tr><tr><td>Beschreiben Sie, wie sichergestellt wird, dass die TSE nach einer Aktualisierung von einzelnen Komponenten nur in zertifizierter Form verwendet wird.</td><td>Details in gesonderter Dokumentation.Namen und Version (und ggf. Kapitel) der Dokumentation:</td></tr></table>

Tabelle 16: Weitere Angaben zur TSE

# 5.2 Versicherung zu gemachten Angaben

Der Antragsteller versichert, dass die gemachten Angaben vollständig und wahr sind.

Der Antragsteller versichert zusätzlich, dass die TSE

- keine Funktionalität bereitstellt um zukünftige, aktuelle oder abgeschlossene Aufzeichnungen zu manipulieren oder eine ordnungsgemäße Verarbeitung zu verhindern,

- und dass das eingereichte Testobjekt funktionell dem finalen Stand einspricht und höchstens ein anderer Formfaktor gewählt wurde.

Datum / Name / Unterschrift Antragsteller

# 5.3 Zustimmung zur Veröffentlichung der Beschränkungen

Der Antragsteller stimmt der Veröffentlichung aller Beschränkungen, insbesondere der Angaben im ICS, der Technischen Sicherheitseinrichtung durch das BSI und das Bundesministerium der Finanzen zu.

Datum / Name / Unterschrift Antragsteller

<!-- page: 32 -->

# 6 Module

Innerhalb dieser Technischen Richtlinie erfolgt eine Gruppierung von Testfällen durch Module. Hierbei gruppiert ein Modul Testfälle für eine Komponente der Technischen Sicherheitseinrichtung. Die einzelnen Module sind bei Bedarf durch weitere Untermodule strukturiert.

Diese Technische Richtlinie definiert die folgenden Module:

<table><tr><td>Modul</td><td>Komponente</td></tr><tr><td>Storage</td><td>Speichermedium</td></tr><tr><td>Security Module</td><td>Sicherheitsmodul</td></tr><tr><td>Export</td><td>Exportschnittstelle</td></tr><tr><td>Integration Interface</td><td>Einbindungsschnittstelle</td></tr></table>

Testfälle können Positivtests (PT) oder Negativtests (NT) repräsentieren.

Herstellererklärungen erfordern eine formale Prüfung (FP) der Plausibilität.

In den folgenden Unterkapiteln erfolgen Kurzbeschreibungen der Testfälle einzelner Module.

## 6.1 Modul Storage – Speichermedium (STO)

Das Speichermedium der Technischen Sicherheitseinrichtung kann verschieden ausgeprägt/konfiguriert sein. Es kann sich um ein

- lokales Speichermedium oder

• fernverbundenes Speichermedium handeln.

Beide Ausprägungen durchlaufen grundlegende Basisprüfungen. Bei einem fernverbundenen Speichermedium wird ergänzend die spezifikationskonforme Verwendung eines abgesicherten Kanals für die Kommunikation geprüft.

6.1.1 Funktionale Prüfungen von Speichermedien (STO_FUN)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>STO_FUN_01</td><td>Prüfung, ob Log-Nachrichten auf dem Speichermedium gespeichert werden. Der Test betrachtet Absicherungsschritte einer Transaktion mit den Phasen:Start der Transaktioneinmalige Aktualisierung einer TransaktionBeenden der Transaktion</td><td>SM_AGG</td><td>PT</td></tr><tr><td>STO_FUN_02</td><td>Prüfung, ob Log-Nachrichten auf dem Speichermedium gespeichert werden. Der Test betrachtet Absicherungsschritte einer Transaktion mit den Phasen:Start der Transaktioneinmalige Aktualisierung einer Transaktion mit AbsicherungsschrittBeenden der Transaktion</td><td>SM_NOAGG</td><td>PT</td></tr></table>

<!-- page: 33 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>STO_FUN_03</td><td>Prüfung, ob Log-Nachrichten auf dem Speichermedium gespeichert werden. Der Test betrachtet Absicherungsschritte einer Transaktion mit den Phasen:Start der Transaktionmehrere Aktualisierungen der TransaktionBeenden der Transaktion</td><td>SM_AGG</td><td>PT</td></tr><tr><td>STO_FUN_04</td><td>Prüfung, ob Log-Nachrichten auf dem Speichermedium gespeichert werden. Der Test betrachtet Absicherungsschritte einer Transaktion mit den Phasen:Start der Transaktionmehrere Aktualisierungen der Transaktion mit AbsicherungsschrittBeenden der Transaktion</td><td>SM_NOAGG</td><td>PT</td></tr><tr><td>STO_FUN_05</td><td>Prüfung, ob Log-Nachrichten auf dem Speichermedium gespeichert werden. Der Test betrachtet Absicherungsschritte für mehrere parallele Transaktionen mit den zeitlich versetzten Phasen:Start der Transaktionmehrere Aktualisierungen der TransaktionBeenden der Transaktion</td><td>SM_AGGSM_MULTI</td><td>PT</td></tr><tr><td>STO_FUN_06</td><td>Prüfung, ob Log-Nachrichten auf dem Speichermedium gespeichert werden. Der Test betrachtet Absicherungsschritte für mehrere parallelle Transaktionen mit den zeitlich versetzten Phasen:Start der Transaktionmehrere Aktualisierungen der Transaktion mit AbsicherungsschrittBeenden der Transaktion</td><td>SM_NOAGGSM_MULTI</td><td>PT</td></tr><tr><td>STO_FUN_07</td><td>Prüfung, ob Log-Nachrichten auf dem Speichermedium gespeichert werden. Der Test betrachtet einen Absicherungsschritt nach einer Aktualisierung der Zeitführung innerhalb des Sicherheitsmoduls.</td><td>STORAGE_BASIC</td><td>PT</td></tr><tr><td>STO_FUN_08</td><td>Prüfung, ob Log-Nachrichten auf dem Speichermedium gespeichert werden. Der Test betrachtet Absicherungsschritte, nach mehreren Aktualisierungen der Zeitführung im Sicherheitsmodul, während einer Transaktion.</td><td>STORAGE_BASICII_UPDATETIME</td><td>PT</td></tr><tr><td>STO_FUN_09</td><td>Prüfung, ob Log-Nachrichten auf dem Speichermedium gespeichert werden. Der Test betrachtet den Absicherungsschritt für die Initialisierung der Technischen Sicherheitseinrichtung.</td><td>STORAGE_BASIC</td><td>PT</td></tr><tr><td>STO_FUN_10</td><td>Prüfung, ob Log-Nachrichten auf dem Speichermedium gespeichert werden. Der Test betrachtet den Absicherungsschritt für de Außerbetriebnahme des Sicherheitsmoduls.</td><td>STORAGE_BASIC</td><td>PT</td></tr></table>

<!-- page: 34 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>STO_FUN_11</td><td>Prüfung, ob Log-Nachrichten auf dem Speichermedium gespeichert werden. Der Test betrachtet den Absicherungsschritt für Audit-Daten, die vom Sicherheitsmodul erzeugt wurden.</td><td>STORAGE_BASIC</td><td>PT</td></tr></table>

Tabelle 17: Testfälle zur Funktionalität des Speichermediums

# 6.1.2 Prüfungen der Speicherkapazität von Speichermedien (STO_CAP)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>STO_CAP_01</td><td>Prüfen der Speicherkapazität des Speichermediums. Die Prüfung erfolgt auf Grundlage von Herstellerdokumenten.</td><td>STORAGE_BASIC</td><td>FP</td></tr></table>

Tabelle 18: Prüfungen der Speicherkapazität von Speichermedien

# 6.1.3 Prüfungen der Zuverlässigkeit von Speichermedien (STO_REL)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>STO_REL_01</td><td>Prüfen der Zuverlässigkeit des Speichermediums. Die Prüfung erfolgt auf Grundlage von Herstellerdokumenten.</td><td>STORAGE_BASIC</td><td>FP</td></tr></table>

Tabelle 19: Prüfungen der Zuverlässigkeit von Speichermedien

# 6.1.4 Prüfungen für fernverbundene Speichermedien (STO_REM)

Bei der Verwendung eines fernverbundenen Speichermediums sind zusätzlich nachfolgend aufgelistete Prüfungen erforderlich.:

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>STO_REM_01</td><td>Prüfung, ob die Kommunikation zwischen der Einbindungsschnittstelle und dem fernverbundenen Speichermedium über einen abgesicherten Kanal (Secure Channel) stattfindet. Die Prüfung erfolgt auf Grundlage einer Herstellerdokumentation.</td><td>STORAGE_REMOTE</td><td>FP</td></tr></table>

Tabelle 20: Prüfungen für fernverbundene Speichermedien

# 6.2 Modul Security Module – Sicherheitsmodul (SM)

Dieses Modul enthält Prüfungen des Sicherheitsmoduls der Technischen Sicherheitseinrichtung.

## 6.2.1 Prüfung zu der genutzten Architektur des Sicherheitsmoduls (SM_ARCH)

Die folgenden zusätzlichen Prüfungen MÜSSEN von der Prüfstelle durchgeführt werden:

<!-- page: 35 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>SM_ARCH_01</td><td>Prüfung, ob die Technische Sicherheitseinrichtung genau einen eindeutigen Signaturschlüssel besitzt, welcher im Sicherheitsmodul gespeichert ist.</td><td>SM_BASIC</td><td>PT</td></tr><tr><td>SM_ARCH_02</td><td>Prüfung, ob jede Technische Sicherheitseinrichtung genau ein Sicherheitsmodul enthält.</td><td>SM_BASIC</td><td>FP</td></tr><tr><td>SM_ARCH_03</td><td>Prüfung, ob das Sicherheitsmodul jeder Technischen Sicherheitseinrichtung aus genau einer Sicherheitsmodulanwendung und genau einem Krypto-Kern besteht.</td><td>SM_BASIC</td><td>FP</td></tr><tr><td>SM_ARCH_04</td><td>Prüfung, ob die Sicherheitsmodulanwendung des Sicherheitsmoduls einer Technischen Sicherheitseinrichtung aus genau einer SMAERS-Einheit besteht, welche über genau einen eindeutigen Transaktionszähler verfügt.</td><td>SM_BASIC</td><td>FP</td></tr><tr><td>SM_ARCH_05</td><td>Prüfung, ob der Krypto-Kern des Sicherheitsmoduls einer Technischen Sicherheitseinrichtung aus genau einer CSP-Einheit besteht, welche über genau einen Signatur-Schlüssel (inkl. zugehörigem Signaturzähler) verfügt.</td><td>SM_BASIC</td><td>FP</td></tr><tr><td>SM_ARCH_06</td><td>Prüfung, ob die SMAERS-Einheit einer Technischen Sicherheitseinrichtung immer eineindeutig der CSP-Einheit der jeweiligen Technischen Sicherheitseinrichtung zugeordnet ist und umgekehrt. Insbesondere ist jedem Signaturschlüssel einer CSP-Einheit eines CSPs genau ein Transaktionszähler einer SMAERS-Einheit eines SMAERS zugeordnet und umgekehrt.</td><td>SM_BASIC</td><td>FP</td></tr><tr><td>SM_ARCH_07</td><td>Prüfung, ob jedes Aufzeichnungssystem genau einem Signaturschlüssel genau einer CSP-Einheit und genau einem Transaktionszähler genau einer SMAERS-Einheit zugeordnet wird.</td><td>SM_BASIC</td><td>FP</td></tr><tr><td>SM_ARCH_08</td><td>Prüfung, ob ein Aufzeichnungssystem immer nur genau einer TSE zugeordnet wird, wenn die CSP-Einheit der TSE mit anderen logischen Einheiten zu einem sicherheitseinrichtungsübergreifenden CSP zusammengefasst wird.</td><td>CSP_ENTITY</td><td>PT</td></tr><tr><td>SM_ARCH_09</td><td>Prüfung, ob zeitnah aufgezeichnet wird, wenn die maximale Anzahl an Technische Sicherheitseinrichtungen mit dem (sicherheitseinrichtungsübergreifenden) CSP verbunden ist und jede dieser TSE mit der maximalen Anzahl an Aufzeichnungssystemen und Transaktionen parallel angesprochen wird.</td><td>SM_BASIC</td><td>PT</td></tr></table>

<!-- page: 36 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>SM_ARCH_10</td><td>Prüfung, ob bei Verwendung eines CSP-Light im gesicherten Rechenzentrum ein CSP-Light-Cluster verwendet wird.</td><td>CSP_LIGHT</td><td>FP</td></tr><tr><td>SM_ARCH_11</td><td>Prüfung, ob zu jeder Zeit genau eine CSP-Einheit im Cluster als Master den Signaturschlüssel aktiv verwendet und ob die anderen CSP-Einheiten den Signaturzähler des jeweiligen Masters für den Signaturschlüssel synchronisieren.</td><td>CSP_CLUSTER</td><td>FP</td></tr></table>

Tabelle 21: Prüfung zu der genutzten Architektur des Sicherheitsmoduls

# 6.2.2 Prüfungen zur Konkatenation und Signaturerstellung (SM_CON)

Die folgenden Testfälle prüfen die Konkatenation und Signaturerstellung. Bei den Prüfungen für die Protokollierung von Transaktionen werden bei allen Testfällen Anwendungsdaten bei Beginn und Ende der Transaktion übergeben.

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>SM_CON_01</td><td>Prüfung, ob die Protokolldaten korrekt erstellt und die zu signierenden Elemente der Log-Nachricht korrekt konkateniert werden.Der Test betrachtet jeweils die folgende Situation:eine Transaktioneine AktualisierungAktualisierung erzeugt Absicherung</td><td>SM_NOAGG</td><td>PT</td></tr><tr><td>SM_CON_02</td><td>Prüfung, ob die Protokolldaten korrekt erstellt und die zu signierenden Elemente der Log-Nachricht korrekt konkateniert werden. Der Test betrachtet jeweils die folgende Situation:eine Transaktioneine Aktualisierungohne Absicherung</td><td>SM_AGG</td><td>PT</td></tr><tr><td>SM_CON_03</td><td>Prüfung, ob die Protokolldaten korrekt erstellt und die zu signierenden Elemente der Log-Nachricht korrekt konkateniert werden.Der Test betrachtet jeweils die folgende Situation:eine Transaktionmehrere AktualisierungenAktualisierung erzeugt Absicherung</td><td>SM_NOAGG</td><td>PT</td></tr></table>

<!-- page: 37 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>SM_CON_04</td><td>Prüfung, ob die Protokolldaten korrekt erstellt und die zu signierenden Elemente der Log-Nachricht korrekt konkateniert werden.Der Test betrachtet jeweils die folgende Situation:eine Transaktionmehrere Aktualisierungenohne Absicherung</td><td>SM_AGG</td><td>PT</td></tr><tr><td>SM_CON_05</td><td>Prüfung, ob die Protokolldaten korrekt erstellt und die zu signierenden Elemente der Log-Nachricht korrekt konkateniert werden. Der Test betrachtet jeweils die folgende Situation:eine Transaktionmehrere AktualisierungenAktualisierung bis eine Absicherung erfolgt</td><td>SM_AGG</td><td>PT</td></tr><tr><td>SM_CON_06</td><td>Prüfung, ob die Protokolldaten korrekt erstellt und die zu signierenden Elemente der Log-Nachricht korrekt konkateniert werden.Der Test betrachtet jeweils die folgende Situation:mehrere Transaktionen parallel, versetzteine Aktualisierung pro TransaktionAktualisierung erzeugt Absicherung</td><td>SM_NOAGG SM_MULTI</td><td>PT</td></tr><tr><td>SM_CON_07</td><td>Prüfung, ob die Protokolldaten korrekt erstellt und die zu signierenden Elemente der Log-Nachricht korrekt konkateniert werden. Der Test betrachtet jeweils die folgende Situation:mehrere Transaktionen parallel, versetzteine Aktualisierung pro Transaktionohne Absicherung</td><td>SM_AGG SM_MULTI</td><td>PT</td></tr><tr><td>SM_CON_08</td><td>Prüfung, ob die Protokolldaten korrekt erstellt und die zu signierenden Elemente der Log-Nachricht korrekt konkateniert werden.Der Test betrachtet jeweils die folgende Situation:mehrere Transaktionen parallel, versetztmehrere Aktualisierungen pro TransaktionAktualisierung erzeugt Absicherung</td><td>SM_NOAGG SM_MULTI</td><td>PT</td></tr></table>

<!-- page: 38 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>SM_CON09</td><td>Prüfung, ob die Protokolldaten korrekt erstellt und die zu signierenden Elemente der Log-Nachricht korrekt konkateniert werden.Der Test betrachtet jeweils die folgende Situation:mehrere Transaktionen parallel, versetzte mehrere Aktualisierungen pro Transaktionohne Absicherung</td><td>SM_AGGSM_MULTI</td><td>PT</td></tr><tr><td>SM_CON_10</td><td>Prüfung, ob die Protokolldaten korrekt erstellt und die zu signierenden Elemente der Log-Nachricht korrekt konkateniert werden. Der Test betrachtet jeweils die folgende Situation:mehrere Transaktionen parallel, versetzte mehrere Aktualisierungen pro Transaktion Aktualisierung bis eine Absicherung erfolgt</td><td>SM_AGGSM_MULTI</td><td>PT</td></tr><tr><td>SM_CON_11</td><td>Prüfung, ob die Protokolldaten korrekt erstellt und die zu signierenden Elemente der Log-Nachricht korrekt konkateniert werden, wenn zwischen den verschiedenen Phasen zur Absicherung von Transaktionen vereinzelte Aktualisierungen der Zeit innerhalb des Sicherheitsmoduls stattfinden.Es werden die Absicherungen von mehreren parallelen Transaktionen betrachtet, wobei die Aktualisierungen der Transaktionen ohne Absicherungsschritte erfolgen.</td><td>SM_MULTI SM_AGG</td><td>PT</td></tr><tr><td>SM_CON_12</td><td>Prüfung, ob die Protokolldaten korrekt erstellt und die zu signierenden Elemente der Log-Nachricht korrekt konkateniert werden, wenn zwischen den verschiedenen Phasen zur Absicherung von Transaktionen vereinzelte Aktualisierungen der Zeit innerhalb des Sicherheitsmoduls stattfinden.Es werden die Absicherungen von mehreren parallelen Transaktionen betrachtet, wobei die Aktualisierungen der Transaktionen mit Absicherungsschritten erfolgen.</td><td>SM_MULTI SM_NOAGG</td><td>PT</td></tr></table>

Tabelle 22: Testfälle zur Konkatenation und Signaturerstellung

# 6.2.3 Prüfungen zur Zeitführung im Sicherheitsmodul (SM_TME)

<!-- page: 39 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>SM_TME_01</td><td>Prüfung, ob bei einem Aufruf der Zeitaktualisierungsfunktion die Zeit im Sicherheitsmodul aktualisiert wird.</td><td>SM_BASIC</td><td>PT</td></tr><tr><td>SM_TME_02</td><td>Prüfung, ob das Sicherheitsmodul den Signaturzähler bei mehreren Aktualisierungen der Zeit im Sicherheitsmodul fortlaufend inkrementiert.</td><td>SM_BASIC</td><td>PT</td></tr><tr><td>SM_TME_03</td><td>Prüfung, ob das Sicherheitsmodul bei einer Aktualisierung der internen Zeit mit einem fehlerhaften Zeitwerteine gültige Fehlermeldung auslöst undden Wert für die interne Zeit nicht aktualisiert Das Format des neuen Zeitwerts ist nicht korrekt.</td><td>SM_BASICNO_TIME_SYNC</td><td>NT</td></tr><tr><td>SM_TME_04</td><td>Prüfung, ob die vom Sicherheitsmodul bereitgestellte Zeit fortlaufend ist.Der Test betrachtet jeweils die folgenden Aktionen für mehrere parallele Transaktionen:Starten der Transaktionmehrere Aktualisierungen der TransaktionBeenden der TransaktionDie Aktionen werden versetzt durchgeführt.</td><td>SM_MULTISM_AGG</td><td>PT</td></tr><tr><td>SM_TME_05</td><td>Prüfung, ob die vom Sicherheitsmodul bereitgestellte Zeit fortlaufend ist.Der Test betrachtet jeweils die folgenden Aktionen fur mehrere parallele Transaktionen:Starten der Transaktionmehrere Aktualisierungen der Transaktion mit AbsicherungsschrittBeenden der TransaktionDie Aktionen werden versetzt durchgeführt.</td><td>SM_MULTISM_NOAGG</td><td>PT</td></tr><tr><td>SM_TME_06</td><td>Prüfung, ob die vom Sicherheitsmodul bereitgestellte Zeit fortlaufend ist.Der Test betrachtet jeweils die folgenden Aktionen:Initialisierung der Technischen Sicherheitseinrichtungmehrmalige Aktualisierung der Zeit innerhalb des SicherheitsmodulsProtokollierung einer Transaktion, mit einer Aktualisierung mit AbsicherungsschrittAbsicherung von Audit-Daten, die vom Sicherheitsmodul erzeugt wurdenAußerbetriebnahme des Sicherheitsmoduls der Technischen Sicherheitseinrichtung</td><td>SM_NOAGG</td><td>PT</td></tr></table>

<!-- page: 40 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>SM_TME_07</td><td>Prüfung, ob die vom Sicherheitsmodul bereitgestellte Zeit fortlaufend ist.Der Test betrachtet jeweils die folgenden Aktionen:Initialisierung der Technischen Sicherheitseinrichtungmehrmalige Aktualisierung der Zeit innerhalb des SicherheitsmodulsProtokollierung einer Transaktion, mit einer Aktualisierung ohne AbsicherungsschrittAbsicherung von Audit-Daten, die vom Sicherheitsmodul erzeugt wurdenAußerbetriebnahme des Sicherheitsmoduls der Technischen Sicherheitseinrichtung</td><td>SM_AGG</td><td>PT</td></tr><tr><td>SM_TME_08_Template</td><td>Prüfung, ob die vom Sicherheitsmodul bereitgestellte Zeit fortlaufend ist.Der Test betrachtet jeweils die folgenden Aktionen:erfolgreiche Entsperrung der PIN-Eingabe für einen autorisierten Nutzererfolgreiche Authentifizierung eines autorisierten Nutzerserfolgreiche Abmeldung eines authentifizierten NutzersEs werden die Nutzer aus Tabelle 24 getestet.</td><td>Siehe Tabelle 24</td><td>PT</td></tr><tr><td>SM_TME_09</td><td>Prüfung, ob als Reaktion auf jedes Stellen der Zeitführung einer CSP-Einheit bzw. des CSPs unmittelbar korrekte System-Log-Nachrichten des Typs updateTime nach [BSI TR-03151-1]erstellt werden und diese mit den jeweiligen privaten Schlüsseln der Technischen Sicherheitseinrichtungen signiert und durch diese gespeichert werden.</td><td>SM_BASIC CENTRAL_TIME</td><td>PT</td></tr><tr><td>SM_TME_10</td><td>Prüfung, ob die interne Zeit im Sicherheitsmodul nach einer Phase der Stromlosigkeit der Technischen Sicherheitseinrichtung, bei der eine korrekt laufende Zeitführung nicht aufrechterhalten werden konnte, mit einem definierten Wert neu startet, welcher eine „Nicht-Stellung“ der Uhrzeit eindeutig erkennbar macht.</td><td>SM_BASIC NO_CENTRAL_TIME</td><td>PT</td></tr><tr><td>SM_TME_11</td><td>Prüfung, ob in allen Aufzeichnungen und Logs, die im Rahmen der Konformitätsprüfung erstellt wurden, nicht mehr als eines der zulässigen Zeitformate verwendet.</td><td>SM_BASIC</td><td>PT</td></tr></table>

<!-- page: 41 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>SM_TME_12</td><td>Prüfung, ob die Zeitführung im Krypto-Kern des Sicherheitsmoduls erfolgt.</td><td>SM_BASIC</td><td>FP</td></tr></table>

Tabelle 23: Testfälle zur Zeitführung im Sicherheitsmodul

<table><tr><td>ID Suffix</td><td>Zu verwendende Nutzer</td><td>Profile</td></tr><tr><td>_A</td><td>Ein Nutzer mit der Rolle logger.</td><td>SM_BASIC</td></tr><tr><td>_B</td><td>Ein Nutzer mit der Rolle admin.</td><td>SM_BASIC</td></tr><tr><td>_C</td><td>Ein Nutzer mit der Rolle timeadmin.</td><td>II_UPDATETIME</td></tr></table>

Tabelle 24: Auf Testfälle SM_TME_08_Template, SM_SIG_08_Template anzuwendende Verfeinerungen

# 6.2.4 Prüfungen zum Signaturzähler im Sicherheitsmodul (SM_SIG)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>SM_SIG_01</td><td>Prüfung, ob das Sicherheitsmodul einen fortlaufenden Signaturzähler bereitstellt, fürsequentielle Transaktionenmit mehreren Aktualisierungenmit Absicherungsschritten</td><td>SM_NOAGG</td><td>PT</td></tr><tr><td>SM_SIG_02</td><td>Prüfung, ob das Sicherheitsmodul einen fortlaufenden Signaturzähler bereitstellt, fürsequentielle Transaktionenmit mehrerer Aktualisierungenohne Absicherungsschritte</td><td>SM_AGG</td><td>PT</td></tr><tr><td>SM_SIG_03</td><td>Prüfung, ob das Sicherheitsmodul einen fortlaufenden Signaturzähler bereitstellt, fürmehrere parallele Transaktionenmit mehreren Aktualisierungenmit Absicherungsschritten</td><td>SM_NOAGGSM_MULTI</td><td>PT</td></tr><tr><td>SM_SIG_04</td><td>Prüfung, ob das Sicherheitsmodul einen fortlaufenden Signaturzähler bereitstellt, fürmehrere parallele Transaktionen mit mehreren Aktualisierungenohne Absicherungsschritte</td><td>SM_AGGSM_MULTI</td><td>PT</td></tr><tr><td>SM_SIG_05</td><td>Prüfung, ob das Sicherheitsmodul einen Überlauf des Signaturzählers verhindert und mit Ausgabe eines Fehlers weitere Signaturerstellungen blockiert.</td><td>SM_BASIC</td><td>PT</td></tr></table>

<!-- page: 42 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>SM_SIG_06</td><td>Prüfung, ob das Sicherheitsmodul einen fortlaufenden Signaturzähler bereitstellt, für dieInitialisierung der Technischen Sicherheitseinrichtungmehrmalige Aktualisierung der Zeit innerhalb des SicherheitsmodulsProtokollierung einer Transaktion, mit einmaliger Aktualisierung mit AbsicherungsschrittAbsicherung von Audit-Daten, die vom Sicherheitsmodul erzeugt wurdenAußerbetriebnahme des Sicherheitsmoduls der Technischen Sicherheitseinrichtung</td><td>SM_NOAGG</td><td>PT</td></tr><tr><td>SM_SIG_07</td><td>Prüfung, ob das Sicherheitsmodul einen fortlaufenden Signaturzähler bereitstellt, für dieInitialisierung der Technischen Sicherheitseinrichtungmehrmalige Aktualisierung der Zeit innerhalb des SicherheitsmodulsProtokollierung einer Transaktion, mit einmaliger Aktualisierung ohne AbsicherungsschrittAbsicherung von Audit-Daten, die vom Sicherheitsmodul erzeugt wurdenAußerbetriebnahme des Sicherheitsmoduls der Technischen Sicherheitseinrichtung</td><td>SM_AGG</td><td>PT</td></tr><tr><td>SM_SIG_08_Template</td><td>Prüfung, ob das Sicherheitsmodul einen fortlaufenden Signaturzähler bereitstellt, für dieerfolgreiche Entsperrung der PIN-Eingabe für einen autorisierten Nutzererfolgreiche Authentifizierung eines autorisierten Nutzerserfolgreiche Abmeldung eines authentifizierten Nutzers Es werden die Nutzer aus Tabelle 24 getestet.</td><td>Siehe Tabelle 24</td><td>PT</td></tr></table>

Tabelle 25: Testfälle für Signaturzähler

## 6.2.5 Prüfungen zur Transaktionsnummer im Sicherheitsmodul (SM_TRA)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>SM_TRA_01</td><td>Prüfung, ob die Transaktionsnummern fortlaufend und lückenlos sind.Alle Transaktionen verlaufen nacheinander.</td><td>SM_BASIC</td><td>PT</td></tr></table>

<!-- page: 43 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>SM_TRA_02</td><td>Prüfung, ob die Transaktionsnummern fortlaufend und lückenlos sind.Die Transaktionen starten nacheinander und ohne Beendigung der Transaktionen, bis die maximale Anzahl von offenen Transaktionen (siehe ICS) erreicht ist.</td><td>SM_MULTI</td><td>PT</td></tr><tr><td>SM_TRA_03</td><td>Prüfung, ob eine Fehlermeldung ausgelöst wird, beim Start einer neuen Transaktion, wenn die maximale Anzahl von parallelen Transaktionen bereits erreicht ist.</td><td>SM_BASIC</td><td>NT</td></tr><tr><td>SM_TRA_04</td><td>Prüfung, ob eine Fehlermeldung ausgelöst wird, bei Aktualisierung einer Transaktion mit einer Transaktionsnummer für die keine Transaktion gestartet wurde.</td><td>SM_BASIC</td><td>NT</td></tr><tr><td>SM_TRA_05</td><td>Prüfung, ob eine Fehlermeldung ausgelöst wird, bei Aktualisierung einer Transaktion mit einer Transaktionsnummer, deren zugehörige Transaktion bereits beendet wurde.</td><td>SM_BASIC</td><td>NT</td></tr><tr><td>SM_TRA_06</td><td>Prüfung, ob eine Fehlermeldung ausgelöst wird, bei Beenden einer Transaktion mit einer Transaktionsnummer, deren zugehörige Transaktion bereits beendet wurde.</td><td>SM_BASIC</td><td>NT</td></tr></table>

Tabelle 26: Testfälle zur Transaktionsnummer im Sicherheitsmodul

# 6.2.6 Prüfungen zur Kryptographieanwendung im Sicherheitsmodul (SM_KRY)

Prüfungen, ob das Sicherheitsmodul die Vorgaben der [BSI TR-03116-5] erfüllt.

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>SM_KRY_01</td><td>Prüfung, ob die kryptographischen Angaben aus der Herstellererklärung und dem ICS den Vorgaben der [BSI TR-03116-5] entsprechen bzgl.:Signaturverfahren,Signaturformat,Verwendung elliptischer Kurven,SchlüssellängeHashfunktion,Hashwertlänge,EC-Domainparameter,Klasse des Zufallzahlengenerators.</td><td>SM_BASIC</td><td>FP</td></tr><tr><td>SM_KRY_02</td><td>Prüfung des Signaturverfahrens der Aufzeichnung durch externe Verifizierung der Signatur mit dem angegebenen Signaturverfahren.</td><td>SM_BASIC</td><td>PT</td></tr><tr><td>SM_KRY_03</td><td>Prüfung der Seriennummer der TSE durch externe Hashwertbildung über den öffentlichen Schlüssel dessen zugehöriger private Schlüssel für die Absicherung von Transaktions-Log-Nachrichten verwendet wird.</td><td>SM_BASIC</td><td>PT</td></tr></table>

<!-- page: 44 -->

Tabelle 27: Testfälle der Kryptographieanwendung des Sicherheitsmoduls

6.2.7 Prüfungen der Public-Key-Infrastruktur von Sicherheitsmodulen (SM_PKI)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>SM_PKI_01</td><td>Prüfung, ob die Zertifikate der gesamten Zertifikatskette (einschließlich des Vertrauensankers) der TSE von einer Public Key Infrastruktur ausgestellt werden, welche über eine gültige Zertifizierung nach Teil 5 der Technischen Richtlinie [BSI TR-03145] verfügt.</td><td>NO_INTE-RIM_PKI_RULING</td><td>PT</td></tr><tr><td>SM_PKI_02</td><td>Prüfung, ob die verwendeten Zertifikate aus dem Sicherheitsmodul den Vorgaben der [BSI TR-03116-5] entsprechen bzgl.:Signaturverfahren,Verwendung elliptischer Kurven,Schlüssellänge,Hashfunktion,Hashwertlänge,EC-Domainparameter.</td><td>SM_BASIC</td><td>FP</td></tr><tr><td>SM_PKI_03</td><td>Prüfung der Zertifikate durch externe Verifizierung bzgl.:Aussteller (Issuer) ist korrekt,Zertifikatskette bis zur Root-CA ist korrekt,Gültigkeit (Validity) ist plausibel,Zertifikat ist nicht zurückgezogen (Revocation List),Signaturverfahren korrekt,Signatur valide.</td><td>SM_BASIC</td><td>PT</td></tr><tr><td>SM_PKI_04</td><td>Prüfung, ob der Hersteller eine schlüssige Anleitung bereitstellt, wie über den Verzeichnisdienst Zertifikate von Technischen Sicherheitseinrichtungen gesucht und heruntergeladen werden können.</td><td>DIRECTORY_SERVICES</td><td>FP</td></tr><tr><td>SM_PKI_05</td><td>Prüfung, ob der Hersteller eine korrekte Anleitung bereitstellt, wie über den Verzeichnisdienst Zertifikaten von Technischen Sicherheitseinrichtungen gesucht und heruntergeladen werden können. Insbesondere wird geprüft, ob Technischen Sicherheitseinrichtungen über ihre Seriennummern gesucht werden können.</td><td>DIRECTORY_SERVICES</td><td>PT</td></tr><tr><td>SM_PKI_06</td><td>Prüfung, ob die Anforderung und Empfehlungen im Rahmen der PKI-Übergangsregelung an den Verzeichnisdienst eingehalten werden.</td><td>INTERIM_PKI_RU-LING</td><td>FP</td></tr><tr><td>SM_PKI_07</td><td>Prüfung, ob die Voraussetzungen für die Inanspruchnahme der PKI-Übergangsregelung vorliegen.</td><td>INTERIM_PKI_RU-LING</td><td>FP</td></tr></table>

Tabelle 28: Testfälle der Public-Key-Infrastruktur von Sicherheitsmodulen

## 6.2.8 Prüfungen für fernverbundene Sicherheitsmodule (SM_REM)

Dieses Modul enthält Prüfungen für fernverbundene Sicherheitsmodule.

<!-- page: 45 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>SM_REM_01</td><td>Prüfung, ob die Kommunikation zwischen der jeweiligen Einbindungsschnittstelle und dem Sicherheitsmodul über einen abgesicherten Kanal (Secure Channel) erfolgt.</td><td>SM_REMOTE</td><td>FP</td></tr></table>

Tabelle 29: Testfälle für fernverbundene Sicherheitsmodule

# 6.2.9 Prüfungen für die Sicherheitsmodulanwendung (SM_LOG)

Dieses Modul enthält Prüfungen für die Sicherheitsmodulanwendung.

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>SM_LOG_01</td><td>Prüfung, ob die Datenfelder/Elemente role, authentication-Result und remainingRetries korrekt in der Log-Nachricht befüllt sind, wenn eine (produktspezifische) Anmeldung des Administrators der Sicherheitsmodulanwendung (smaad-min) an der Sicherheitsmodulanwendung (SMAERS) erfolgreich ist.</td><td>SMAADMIN_AVAIL-ABLE</td><td>PT</td></tr><tr><td>SM_LOG_02</td><td>Prüfung, ob die Datenfelder/Elemente role, authentication-Result und remainingRetries korrekt in der Log-Nachricht befüllt sind, wenn eine (produktspezifische) Anmeldung des Administrators der Sicherheitsmodulanwendung (smaad-min) an der Sicherheitsmodulanwendung (SMAERS) fehl-schlägt.</td><td>SMAADMIN_AVAIL-ABLE</td><td>NT</td></tr><tr><td>SM_LOG_03</td><td>Prüfung, ob die Log-Nachricht, die erstellt wird, wenn die Sicherheitsmodulanwendung die Audit-Funktionalität startet, als eventData eine leere ASN.1-Sequenz enthält.</td><td>SM_BASIC</td><td>PT</td></tr><tr><td>SM_LOG_04</td><td>Prüfung, ob die Log-Nachricht, die erstellt wird, wenn die Sicherheitsmodulanwendung beim Vorherrschen von Fehlern in einen sicheren Zustand eintritt, die korrekte Zeit enthält, wenn diese Log-Nachricht nicht beim Auftreten des Events erstellt wird.</td><td>SM_BASIC</td><td>PT</td></tr><tr><td>SM_LOG_05</td><td>Prüfung, ob die Log-Nachricht, die erstellt wird, wenn die Sicherheitsmodulanwendung beim Vorherrschen von Fehlern in einer sicheren Zustand eintritt, die korrekte Zeit enthält, wenn diese Log-Nachricht beim Auftreten des Events erstellt wird.</td><td>SM_BASIC</td><td>PT</td></tr><tr><td>SM_LOG_06</td><td>Prüfung, ob die Log-Nachricht, die erstellt wird, wenn der sichere Zustand verlassen wird, als eventData eine leere ASN.1-Sequenz enthält.</td><td>SM_BASIC</td><td>PT</td></tr></table>

Tabelle 30: Testfälle für die Sicherheitsmodulanwendung

<!-- page: 46 -->

## 6.2.10 Deaktivierung des Sicherheitsmoduls (SM_AUD)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>SM_AUD_01</td><td>Prüfung, ob das Sicherheitsmodul deaktiviert wird, wenn die Einstellungen der Audit-Funktionalität der Sicherheitsmodulanwendung nach der initialen Einstellung verändert werden.</td><td>AUDIT_MODIFY</td><td>PT</td></tr><tr><td>SM_AUD_02</td><td>Prüfung, ob bei Stoppen der Audit-Funktionalität in der Sicherheitsmodulanwendung eine permanente Deaktivierung des Sicherheitsmoduls erfolgt. Prüfung, ob diese permanente Deaktivierung durch ein System-Log des Typs disableSecureElement quittiert wird.</td><td>SM_BASIC</td><td>PT</td></tr></table>

Tabelle 31: Testfälle zur Deaktivierung des Sicherheitsmoduls

## 6.3 Modul Integration Interface – Einbindungsschnittstelle

Alle Einbindungsschnittstellen müssen alle verpflichtenden Funktionen der Einheitlichen Digitalen Schnittstelle gemäß der [BSI TR-03153-1] mit allen in der [BSI TR-03151-1] definierten Schnittstelleneigenschaften unterstützen. Daher müssen für alle Implementierungen der Einbindungsschnittstelle die nachfolgenden Basisprüfungen zum Profil „II“ durchgeführt werden (s. Kapitel 6.3.1)

Die Einbindungsschnittstelle muss in mindestens einer Implementierung der Einbindungsschnittstelle nach [BSI TR-03151-2] vorliegen. Für diese Schnittstellen müssen zusätzlich die Prüfungen zum Profil „SDI“ durchgeführt werden (s. Kapitel 6.3.2).

Die Einbindungsschnittstelle kann zusätzlich, sofern konform zu den Vorgaben der [BSI TR-03151-1], als von der [BSI TR-03151-2] abweichende Implementierung vorliegen.

Die Einbindungsschnittstelle kann zusätzlich weitere Funktionalitäten bereitstellen, die nicht in der [BSI TR-03151-1] beschrieben sind. In diesem Fall sind zusätzliche Prüfungen zum Profil „ADDITIONAL_FUNCTIONALITIES“ erforderlich (s. Kapitel 6.3.3).

## 6.3.1 Basisprüfungen der Einbindungsschnittstelle (II)

Dieses Modul enthält Basisprüfungen für alle Einbindungsschnittstellen. Alle Tests sind über die Einheitliche Digitale Schnittstelle oder die entsprechende Funktionalität der herstellerspezifischen Schnittstelle aufzurufen.

## 6.3.1.1 Authentifizierung von Nutzern der Technischen Sicherheitseinrichtung (II_AUT)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_AUT_01_Template</td><td>Prüfung, ob die Authentifizierung eines Nutzers erfolgreich ist, wenn beim Aufruf der Funktion• eine gültige User-ID und• eine korrekte zugehörige PIN übergeben werden.Zusätzlich erfolgt eine Prüfung der erstellten Log-Nachricht und, ob die Ausführung ohne Fehlermeldung beendet wird.Es werden die Nutzer aus Tabelle 33 getestet.</td><td>Siehe Tabelle 33</td><td>PT</td></tr></table>

<!-- page: 47 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_AUT_02</td><td>Prüfung, ob die Authentifizierung eines Nutzers fehlschlägt, wenn beim Aufruf der Funktion eine ungültige User-ID übergeben wird.</td><td>II</td><td>NT</td></tr><tr><td>II_AUT_03_Template</td><td>Prüfung, ob die Authentifizierung eines Nutzers fehlschlägt, wenn beim Aufruf der Funktioneine gültige User-ID undeine ungültige PINübergeben werden.Vor dem Funktionsaufruf ist der Wert des Fehlbedienungszählers für die PIN-Eingabe größer 1.Es werden die Nutzer aus Tabelle 33 getestet.</td><td>Siehe Tabelle 33</td><td>NT</td></tr><tr><td>II_AUT_04_Template</td><td>Prüfung, ob die Authentifizierung eines Nutzers fehlschlägt, wenn beim Aufruf der Funktioneine gültige User-ID undeine ungültige PINübergeben werden.Vor dem Funktionsaufruf hat der Fehlbedienungszähler für die PIN-Eingabe den Wert 1.Es werden die Nutzer aus Tabelle 33 getestet.</td><td>Siehe Tabelle 33</td><td>NT</td></tr><tr><td>II_AUT_05_Template</td><td>Prüfung, ob die Authentifizierung eines Nutzers fehlschlägt, wenn die PIN-Eingabe zu einer User-ID gesperrt ist, obwohl beim Aufruf der Funktioneine gültige User-ID undeine korrekte zugehörige PINübergeben werden.Es werden die Nutzer aus Tabelle 33 getestet.</td><td>Siehe Tabelle 33</td><td>NT</td></tr><tr><td>II_AUT_06_Template</td><td>Prüfung, ob einnicht angemeldeter Nutzer Funktionen aufrufen kann, die nur von angemeldeten Nutzern verwendet werden dürfen.Es werden Parameter in der Form übergeben, dass ein berechtigter Nutzer die Funktion erfolgreich durchführen könnte.Es werden die Funktionalitäten aus Tabelle 34 getestet und es wird ErrorUserNotAuthenticated erwartet.</td><td>Siehe Tabelle 34</td><td>NT</td></tr><tr><td>II_AUT_07_Template</td><td>Prüfung, ob der Nutzer &quot;logger&quot; Funktionen aufrufen kann, die von ihm nicht verwendet werden dürfen.Es werden Parameter in der Form übergeben, dass ein berechtigter Nutzer die Funktion erfolgreich durchführen könnte.Es werden die Funktionalitäten aus Tabelle 35 getestet und es wird ErrorUserNotAuthorized erwartet.</td><td>Siehe Tabelle 35</td><td>NT</td></tr></table>

<!-- page: 48 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_AUT_08_Template</td><td>Prüfung, ob der Nutzer &quot;admin&quot; Funktionen aufrufen kann, die von ihm nicht verwendet werden dürfen.Es werden Parameter in der Form übergeben, dass ein berechtigter Nutzer die Funktion erfolgreich durchführen könnte.Es werden die Funktionalitäten aus Tabelle 36 getestet und es wird ErrorUserNameAuthorized erwartet.</td><td>Siehe Tabelle 36</td><td>NT</td></tr><tr><td>II_AUT_09_Template</td><td>Prüfung, ob der Nutzer &quot;timeadmin&quot; Funktionen aufrufen kann, die von ihm nicht verwendet werden dürfen.Es werden Parameter in der Form übergeben, dass ein berechtigter Nutzer die Funktion erfolgreich durchführen könnte.Es werden die Funktionalitäten aus Tabelle 37 getestet und es wird ErrorUserNameAuthorized erwartet.</td><td>Siehe Tabelle 37</td><td>NT</td></tr><tr><td>II_AUT_10_Template</td><td>Prüfung, ob ein nicht angemeldeter Nutzer Funktionen aufrufen kann, die von nicht angemeldeten Nutzern verwendet werden dürfen.Es werden Parameter in der Form übergeben, dass ein berechtigter Nutzer die Funktion erfolgreich durchführen könnte.Es werden die Funktionalitäten aus Tabelle 38 getestet.</td><td>Siehe Tabelle 38</td><td>PT</td></tr><tr><td>II_AUT_11_Template</td><td>Prüfung, ob ein nicht angemeldeter Nutzer Funktionen aufrufen kann, die von nicht angemeldeten Nutzern verwendet werden dürfen.Es werden Parameter in der Form übergeben, dass ein berechtigter Nutzer die Funktion erfolgreich durchführen könnte.Zusätzlich wird geprüft, ob in der dabei entstandenen Log-Nachricht der korrekte Nutzer als Auslöser eingetragen ist.Es werden die Funktionalitäten aus Tabelle 39 getestet.</td><td>Siehe Tabelle 39</td><td>PT</td></tr><tr><td>II_AUT_12_Template</td><td>Prüfung, ob der Nutzer &quot;logger&quot; Funktionen aufrufen kann, die von ihm verwendet werden dürfen.Es werden Parameter in der Form übergeben, dass ein berechtigter Nutzer die Funktion erfolgreich durchführen könnte.Es werden die Funktionalitäten aus Tabelle 38 getestet.</td><td>Siehe Tabelle 38</td><td>PT</td></tr><tr><td>II_AUT_13_Template</td><td>Prüfung, ob der Nutzer &quot;logger&quot; Funktionen aufrufen kann, die von ihm verwendet werden dürfen.Es werden Parameter in der Form übergeben, dass ein berechtigter Nutzer die Funktion erfolgreich durchführen könnte.Zusätzlich wird geprüft, ob in der dabei entstandenen Log-Nachricht der korrekte Nutzer als Auslöser eingetragen ist.Es werden die Funktionalitäten aus Tabelle 40 getestet.</td><td>Siehe Tabelle 40</td><td>PT</td></tr></table>

<!-- page: 49 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_AUT_14_Template</td><td>Prüfung, ob der Nutzer &quot;admin&quot; Funktionen aufrufen kann, die von ihm verwendet werden dürfen.Es werden Parameter in der Form übergeben, dass ein berechtigter Nutzer die Funktion erfolgreich durchführen könnte.Es werden die Funktionalitäten aus Tabelle 41 getestet.</td><td>Siehe Tabelle 41</td><td>PT</td></tr><tr><td>II_AUT_15_Template</td><td>Prüfung, ob der Nutzer &quot;admin&quot; Funktionen aufrufen kann, die von ihm verwendet werden dürfen.Es werden Parameter in der Form übergeben, dass ein berechtigter Nutzer die Funktion erfolgreich durchführen könnte.Zusätzlich wird geprüft, ob in der dabei entstandenen Log-Nachricht der korrekte Nutzer als Auslöser eingetragen ist.Es werden die Funktionalitäten aus Tabelle 42 getestet.</td><td>Siehe Tabelle 42</td><td>PT</td></tr><tr><td>II_AUT_16_Template</td><td>Prüfung, ob der Nutzer &quot;timeadmin&quot; Funktionen aufrufen kann, die von ihm verwendet werden dürfen.Es werden Parameter in der Form übergeben, dass ein berechtigter Nutzer die Funktion erfolgreich durchführen könnte.Es werden die Funktionalitäten aus Tabelle 43 getestet.</td><td>Siehe Tabelle 43</td><td>PT</td></tr><tr><td>II_AUT_17_Template</td><td>Prüfung, ob der Nutzer &quot;timeadmin&quot; Funktionen aufrufen kann, die von ihm verwendet werden dürfen.Es werden Parameter in der Form übergeben, dass ein berechtigter Nutzer die Funktion erfolgreich durchführen könnte.Zusätzlich wird geprüft, ob in der dabei entstandenen Log-Nachricht der korrekte Nutzer als Auslöser eingetragen ist.Es werden die Funktionalitäten aus Tabelle 44 getestet.</td><td>Siehe Tabelle 44</td><td>PT</td></tr><tr><td>II_AUT_18_Template</td><td>Prüfung, ob zuvor angemeldete Nutzer abgemeldet werden, wenn sich ein anderer Nutzer über die Funktionalität zur Authentifizierung von Nutzern anmeldet.Es werden die Ereignisse aus Tabelle 45 getestet.</td><td>Siehe Tabelle 45</td><td>PT</td></tr><tr><td>II_AUT_19</td><td>Prüfung, ob Fehlermeldungen der Funktionalität zum Abmelden von Nutzern an die aufrufende Funktionalität zur Authentifizierung von Nutzern weitergereicht werden, wenn erstere durch zweitere ausgelöst wird.</td><td>II</td><td>FP</td></tr><tr><td>II_AUT_20_Template</td><td>Prüfung, ob der PIN Fehlbedienungszähler auf dem im ICS definierten Wert zurückgesetzt wird, wenn sich ein Nutzer erfolgreich authentifiziert hat.Es werden die Nutzer aus Tabelle 33 getestet.</td><td>Siehe Tabelle 33</td><td>PT</td></tr><tr><td>II_AUT_21</td><td>Prüfung, ob die TSE über die Einbindungsstelle von keinen weiteren Nutzern neben unauthenticated, logger, admin und timeadmin genutzt werden kann.</td><td>II</td><td>PT</td></tr></table>

<!-- page: 50 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_AUT_22</td><td>Prüfung, ob bei zentraler Zeitstellung der Nutzer central-timeadmin nicht über die Einbindungsschnittstelle ange-meldet werden kann.</td><td>CENTRAL_TIME</td><td>NT</td></tr><tr><td>II_AUT_23</td><td>Prüfung, ob bei zentraler Zeitstellung der Nutzer central-timeadmin keine weiteren Funktionalitäten als die Zeit-stellung ausführen kann.</td><td>CENTRAL_TIME</td><td>FP</td></tr><tr><td>II_AUT_24</td><td>Prüfung, ob der Nutzer smaadmin nicht über die Einbin-dungsschnittstelle angemeldet werden kann.</td><td>II</td><td>NT</td></tr></table>

Tabelle 32: Testfälle für die Einbindungsschnittstelle – Authentifizierung von Nutzern

<table><tr><td>ID Suffix</td><td>Zu verwendende Nutzer</td><td>Profile</td></tr><tr><td>_A</td><td>logger</td><td>II</td></tr><tr><td>_B</td><td>admin</td><td>II</td></tr><tr><td>_C</td><td>timeadmin</td><td>II_UPDATETIME</td></tr></table>

Tabelle 33: Auf Testfälle II_AUT_01_Template, II_AUT_03_Template, II_AUT_04_Template, II_AUT_05_Template, II_LGO_01_Template, II_LGO_02_Template, II_UBP_01_Template und II_UBP_02_Template anzuwendende Verfeinerungen

<table><tr><td>ID Suffix</td><td>Funktionalität...</td><td>Profile</td></tr><tr><td>_A</td><td>zum Abmelden von Nutzern.</td><td>II</td></tr><tr><td>_B</td><td>zur Initialisierung der TSE.</td><td>II</td></tr><tr><td>_C</td><td>zum Erstellen oder Ändern der Beschreibung der TSE.</td><td>II</td></tr><tr><td>_D</td><td>zum Auslesen der Beschreibung der TSE.</td><td>II</td></tr><tr><td>_E</td><td>zur Installation von Updates für die TSE.</td><td>II_UPDATEDEVICE</td></tr><tr><td>_F</td><td>zur Außerbetriebnahme des Sicherheitsmoduls der TSE.</td><td>II</td></tr><tr><td>_G</td><td>zur Aktualisierung der Zeit innerhalb des Sicherheitsmoduls.</td><td>II_UPDATETIME</td></tr><tr><td>_H</td><td>zur Konfiguration der Logging-Einstellungen der TSE.</td><td>II_CONFIGLOGGING</td></tr><tr><td>_I</td><td>zum Löschen der Log-Nachrichten.</td><td>II_DELETELOGS</td></tr><tr><td>_J</td><td>zur Wiedereinspielung von Backups von Log-Nachrichten..</td><td>II_RESTOREBACKUP</td></tr><tr><td>_K</td><td>zur Registrierung von Aufzeichnungssystemen.</td><td>II</td></tr><tr><td>_L</td><td>zur Deregistrierung von Aufzeichnungssystemen.</td><td>II</td></tr></table>

<!-- page: 51 -->

<table><tr><td>ID Suffix</td><td>Funktionalität...</td><td>Profile</td></tr><tr><td>_M</td><td>für das Starten einer Transaktion.</td><td>II</td></tr><tr><td>_N</td><td>für die Aktualisierung einer Transaktion.</td><td>II</td></tr><tr><td>_O</td><td>zum Beenden einer Transaktion.</td><td>II</td></tr><tr><td>_P</td><td>zur Unterbindung der Aufzeichnung von Transaktionen.</td><td>II_LOCKTRANSLOGGING</td></tr><tr><td>_Q</td><td>zur Ermöglichung der Aufzeichnung von Transaktionen nach einer vorherigen Unterbindung selbiger.</td><td>II_UNLOCKTRANSLOGGING</td></tr></table>

Tabelle 34: Auf Testfall II_AUT_06_Template anzuwendende Verfeinerungen

<table><tr><td>ID Suffix</td><td>Funktionalität...</td><td>Profile</td></tr><tr><td>_A</td><td>zur Initialisierung der TSE.</td><td>II</td></tr><tr><td>_B</td><td>zum Erstellen oder Ändern der Beschreibung der TSE.</td><td>II</td></tr><tr><td>_C</td><td>zum Auslesen der Beschreibung der TSE.</td><td>II</td></tr><tr><td>_D</td><td>zur Installation von Updates für die TSE.</td><td>II_UPDATEDEVICE</td></tr><tr><td>_E</td><td>zur Außerbetriebnahme des Sicherheitsmoduls der TSE.</td><td>II</td></tr><tr><td>_F</td><td>zur Aktualisierung der Zeit innerhalb des Sicherheitsmoduls.</td><td>II_UPDATEITEME</td></tr><tr><td>_G</td><td>zur Konfiguration der Logging-Einstellungen der TSE.</td><td>II_CONFIGLOGGING</td></tr><tr><td>_H</td><td>zum Löschen der Log-Nachrichten.</td><td>II_DELETELOGS</td></tr><tr><td>_I</td><td>zur Wiedereinspielung von Backups von Log-Nachrichten..</td><td>II_RESTOREBACKUP</td></tr><tr><td>_J</td><td>zur Unterbindung der Aufzeichnung von Transaktionen.</td><td>II_LOCKTRANSLOGGING</td></tr><tr><td>_K</td><td>zur Ermöglichung der Aufzeichnung von Transaktionen nach einer vorherigen Unterbindung selbiger.</td><td>II_UNLOCKTRANSLOGGING</td></tr></table>

Tabelle 35: Auf Testfall II_AUT_07_Template anzuwendende Verfeinerungen

<table><tr><td>ID Suffix</td><td>Funktionalität...</td><td>Profile</td></tr><tr><td>_A</td><td>zur Konfiguration der Logging-Einstellungen der TSE.</td><td>II_CONFIGLOGGING</td></tr><tr><td>_B</td><td>für das Starten einer Transaktion.</td><td>II</td></tr><tr><td>_C</td><td>für die Aktualisierung einer Transaktion.</td><td>II</td></tr><tr><td>_D</td><td>zum Beenden einer Transaktion.</td><td>II</td></tr></table>

<!-- page: 52 -->

Tabelle 36: Auf Testfall II_AUT_08_Template anzuwendende Verfeinerungen

<table><tr><td>ID Suffix</td><td>Funktionalität...</td><td>Profile</td></tr><tr><td>_A</td><td>zur Initialisierung der TSE.</td><td>II_UPDATETIME</td></tr><tr><td>_B</td><td>zum Erstellen oder Ändern der Beschreibung der TSE.</td><td>II_UPDATETIME</td></tr><tr><td>_C</td><td>zum Auslesen der Beschreibung der TSE.</td><td>II_UPDATETIME</td></tr><tr><td>_D</td><td>zur Auslösung eines Selbsttests.</td><td>II_UPDATETIME</td></tr><tr><td>_E</td><td>zur Installation von Updates für die TSE.</td><td>II_UPDATETIMEII_UPDATEDEVICE</td></tr><tr><td>_F</td><td>zur Außerbetriebnahme des Sicherheitsmoduls der TSE.</td><td>II_UPDATETIME</td></tr><tr><td>_G</td><td>zur Konfiguration der Logging-Einstellungen der TSE.</td><td>II_UPDATETIMEII_CONFIGLOGGING</td></tr><tr><td>_H</td><td>für den Export aller Log-Nachrichten, zur Verifikation benötigten Zertifikate und Zusatzdateien.</td><td>II_UPDATETIME</td></tr><tr><td>_I</td><td>zur Ausgabe der Zertifikate der Zertifikatskette.</td><td>II_UPDATETIME</td></tr><tr><td>_J</td><td>zum Löschen der Log-Nachrichten.</td><td>II_UPDATETIMEII_DELETELOGS</td></tr><tr><td>_K</td><td>zur Ausgabe der Seriennummern.</td><td>II_UPDATETIME</td></tr><tr><td>_L</td><td>zur Ausgabe des aktuellen Stands des Signaturzählers.</td><td>II_UPDATETIME</td></tr><tr><td>_M</td><td>zur Wiedereinspielung von Backups von Log-Nachrichten.</td><td>II_UPDATETIMEII_RESTOREBACKUP</td></tr><tr><td>_N</td><td>zur Ausgabe der zuletzt erzeugten Log-Nachricht.</td><td>II_UPDATETIME</td></tr><tr><td>_O</td><td>zur Registrierung von Aufzeichnungssystemen.</td><td>II_UPDATETIME</td></tr><tr><td>_P</td><td>zur Deregistrierung von Aufzeichnungssystemen.</td><td>II_UPDATETIME</td></tr><tr><td>_Q</td><td>für das Starten einer Transaktion.</td><td>II_UPDATETIME</td></tr><tr><td>_R</td><td>für die Aktualisierung einer Transaktion.</td><td>II_UPDATETIME</td></tr><tr><td>_S</td><td>zum Beenden einer Transaktion.</td><td>II_UPDATETIME</td></tr><tr><td>_T</td><td>zum Export von Transaktions-Log-Nachrichten mit Filter-Funktion sowie der zur Verifikation benötigten Zertifikate und Zusatzdateien.</td><td>II_UPDATETIMEII_EXPORTFILTERED</td></tr></table>

<!-- page: 53 -->

<table><tr><td>ID Suffix</td><td>Funktionalität...</td><td>Profile</td></tr><tr><td>_U</td><td>zur Ausgabe der möglichen Varianten, wie Updates für Transaktionen durchgeführt werden können.</td><td>II_UPDATETIME</td></tr><tr><td>_V</td><td>zur Ausgabe der Anzahl von Aufzeichnungssystemen, die aktuell an nicht beendeten Transaktionen beteiligt sind.</td><td>II_UPDATETIMEII_CURNOCLIENTS</td></tr><tr><td>_W</td><td>zur Ausgabe der maximalen Anzahl von Aufzeichnungssystemen, die gleichzeitig Transaktionen protokollieren können.</td><td>II_UPDATETIMEII_MAXNOCLIENTS</td></tr><tr><td>_X</td><td>zur Ausgabe der aktuell registrierten Aufzeichnungssysteme.</td><td>II_UPDATETIMEII_REGISTEREDCLIENTS</td></tr><tr><td>_Y</td><td>zur Ausgabe der Anzahl von offenen Transaktionen.</td><td>II_UPDATETIMEII_CURNOTRANSACTIONS</td></tr><tr><td>_Z</td><td>zur Ausgabe der maximalen Anzahl von offenen Transaktionen, die gleichzeitig von der Technischen Sicherheitseinrichtung verwaltet werden können.</td><td>II_UPDATETIMEII_MAXNOTRANSACTIONS</td></tr><tr><td>_AA</td><td>zur Ausgabe des Stadiums in welchem sich eine Transaktion befindet.</td><td>II_UPDATETIMEII_TRANSACTIONSTATE</td></tr><tr><td>_AB</td><td>zur Ausgabe der Transaktionsnummern aller nicht beendeten Transaktionen.</td><td>II_UPDATETIMEII_OPENTRANSACTIONS</td></tr><tr><td>_AC</td><td>zur Ausgabe des aktuellen Stands des Transaktionszählers.</td><td>II_UPDATETIME</td></tr><tr><td>_AD</td><td>zur Ausgabe der zuletzt erzeugten Transaktions-Log-Nachricht.</td><td>II_UPDATETIMEII_LASTTRANSLOG</td></tr><tr><td>_AE</td><td>zur Unterbindung der Aufzeichnung von Transaktionen.</td><td>II_UPDATETIMEII_LOCKTRANSLOGGING</td></tr><tr><td>_AF</td><td>zur Ermöglichung der Aufzeichnung von Transaktionen nach einer vorherigen Unterbindung selbiger.</td><td>II_UPDATETIMEII_UNLOCKTRANSLOGGING</td></tr></table>

Tabelle 37: Auf Testfall II_AUT_09_Template anzuwendende Verfeinerungen

<table><tr><td>ID Suffix</td><td>Funktionalität...</td><td>Profile</td></tr><tr><td>_A</td><td>zur Ausgabe der Gesamtkapazität des Speichermediums.</td><td>II_TOTALMEMORY</td></tr><tr><td>_B</td><td>zur Ausgabe der aktuell verwendeten Speicherkapazität.</td><td>II_USEDMEMORY</td></tr><tr><td>_C</td><td>zur Ausgabe der aktuell nicht verwendeten Speicherkapazität.</td><td>II_FREEMEMORY</td></tr></table>

<!-- page: 54 -->

<table><tr><td>ID Suffix</td><td>Funktionalität...</td><td>Profile</td></tr><tr><td>_D</td><td>zur Ausgabe von Zustandsdaten der TSE.</td><td>II_DEVICEHEALTH</td></tr><tr><td>_E</td><td>zur Ausgabe von Versionsinformationen über die TSE.</td><td>II_GETVERSIONS</td></tr><tr><td>_F</td><td>zur Ausgabe des Datums ab dem die Technische Sicherheitseinrichtung planmäßig nicht mehr zur Sicherung von Transaktionen verwendet werden kann.</td><td>II_ENDOFUSAGEDATE</td></tr><tr><td>_G</td><td>zur Ausgabe der Möglichkeit über die Schnittstelle die Zeit zu stellen.</td><td>II</td></tr><tr><td>_H</td><td>zur Ausgabe der aktuell im Krypto-Kern gestellten Zeit.</td><td>II_CURRENTTIME</td></tr><tr><td>_I</td><td>für den Export aller Log-Nachrichten, zur Verifikation benötigten Zertifikate und Zusatzdateien.</td><td>II</td></tr><tr><td>_J</td><td>zur Ausgabe der Zertifikate der Zertifikatskette.</td><td>II</td></tr><tr><td>_K</td><td>zur Ausgabe der Seriennummern.</td><td>II</td></tr><tr><td>_L</td><td>zur Ausgabe des aktuellen Stands des Signaturzählers.</td><td>II</td></tr><tr><td>_M</td><td>zur Ausgabe der zuletzt erzeugten Log-Nachricht.</td><td>II</td></tr><tr><td>_N</td><td>zum Export von Transaktions-Log-Nachrichten mit Filter-Funktion sowie der zur Verifikation benötigten Zertifikate und Zusatzdateien.</td><td>II_EXPORTFILTERED</td></tr><tr><td>_O</td><td>zur Ausgabe der möglichen Varianten, wie Updates für Transaktionen durchgeführt werden können.</td><td>II</td></tr><tr><td>_P</td><td>zur Ausgabe der Anzahl von Aufzeichnungssystemen, die aktuell an nicht beendeten Transaktionen beteiligt sind.</td><td>II_CURNOCLIENTS</td></tr><tr><td>_Q</td><td>zur Ausgabe der maximalen Anzahl von Aufzeichnungssystemen, die gleichzeitig Transaktionen protokollieren können.</td><td>II_MAXNOCLIENTS</td></tr><tr><td>_R</td><td>zur Ausgabe der aktuell registrierten Aufzeichnungssysteme.</td><td>II_REGISTEREDCLIENTS</td></tr><tr><td>_S</td><td>zur Ausgabe der Anzahl von offenen Transaktionen.</td><td>II_CURNOTRANSACTIONS</td></tr><tr><td>_T</td><td>zur Ausgabe der maximalen Anzahl von offenen Transaktionen, die gleichzeitig von der Technischen Sicherheitseinrichtung verwaltet werden können.</td><td>II_MAXNOTRANSACTIONS</td></tr><tr><td>_U</td><td>zur Ausgabe des Stadiums in welchem sich eine Transaktion befindet.</td><td>II_TRANSACTIONSTATE</td></tr></table>

<!-- page: 55 -->

<table><tr><td>ID Suffix</td><td>Funktionalität...</td><td>Profile</td></tr><tr><td>_V</td><td>zur Ausgabe der Transaktionsnummern aller nicht beendeten Transaktionen.</td><td>II_OPENTRANSACTIONS</td></tr><tr><td>_W</td><td>zur Ausgabe des aktuellen Stands des Transaktionszählers.</td><td>II</td></tr><tr><td>_X</td><td>zur Ausgabe der zuletzt erzeugten Transaktions-Log-Nachricht.</td><td>II_LASTTRANSLOG</td></tr></table>

Tabelle 38: Auf Testfälle II_AUT_10_Template und II_AUT_12_Template anzuwendende Verfeinerungen

<table><tr><td>ID Suffix</td><td>Funktionalität...</td><td>Profile</td></tr><tr><td>_A</td><td>zur Authentifizierung von Nutzern.</td><td>II</td></tr><tr><td>_B</td><td>zur Auslösung eines Selbsttests</td><td>II</td></tr></table>

Tabelle 39: Auf Testfall II_AUT_11_Template anzuwendende Verfeinerungen

<table><tr><td>ID Suffix</td><td>Funktionalität...</td><td>Profile</td></tr><tr><td>_A</td><td>zur Authentifizierung von Nutzern.</td><td>II</td></tr><tr><td>_B</td><td>zum Abmelden von Nutzern.</td><td>II</td></tr><tr><td>_C</td><td>zum Entsperren der PIN eines autorisierten Nutzers.</td><td>II</td></tr><tr><td>_D</td><td>zur Auslösung eines Selbsttests.</td><td>II</td></tr><tr><td>_E</td><td>zur Registrierung von Aufzeichnungssystemen.</td><td>II</td></tr><tr><td>_F</td><td>zur Deregistrierung von Aufzeichnungssystemen.</td><td>II</td></tr><tr><td>_G</td><td>für das Starten einer Transaktion.</td><td>II</td></tr><tr><td>_H</td><td>für die Aktualisierung einer Transaktion.</td><td>II</td></tr><tr><td>_I</td><td>zum Beenden einer Transaktion.</td><td>II</td></tr></table>

Tabelle 40: Auf Testfall II_AUT_13_Template anzuwendende Verfeinerungen

<table><tr><td>ID Suffix</td><td>Funktionalität...</td><td>Profile</td></tr><tr><td>_A</td><td>zum Auslesen der Beschreibung der TSE.</td><td>II</td></tr><tr><td>_B</td><td>zur Ausgabe der Gesamtkapazität des Speichermediums.</td><td>II_TOTALMEMORY</td></tr><tr><td>_C</td><td>zur Ausgabe der aktuell verwendeten Speicherkapazität.</td><td>II_USEDMEMORY</td></tr></table>

<!-- page: 56 -->

<table><tr><td>ID Suffix</td><td>Funktionalität...</td><td>Profile</td></tr><tr><td>_D</td><td>zur Ausgabe der aktuell nicht verwendeten Speicherkapazität.</td><td>II_FREEMEMORY</td></tr><tr><td>_E</td><td>zur Ausgabe von Zustandsdaten der TSE.</td><td>II_DEVICEHEALTH</td></tr><tr><td>_F</td><td>zur Ausgabe von Versionsinformationen über die TSE.</td><td>II_GETVERSIONS</td></tr><tr><td>_G</td><td>zur Ausgabe des Datums ab dem die Technische Sicherheitseinrichtung planmäßig nicht mehr zur Sicherung von Transaktionen verwendet werden kann.</td><td>II_ENDOFUSAGEDATE</td></tr><tr><td>_H</td><td>zur Ausgabe der Möglichkeit über die Schnittstelle die Zeit zu stellen.</td><td>II</td></tr><tr><td>_I</td><td>zur Ausgabe der aktuell im Krypto-Kern gestellten Zeit.</td><td>II_CURRENTTIME</td></tr><tr><td>_J</td><td>für den Export aller Log-Nachrichten, zur Verifikation benötigten Zertifikate und Zusatzdateien.</td><td>II</td></tr><tr><td>_K</td><td>zur Ausgabe der Zertifikate der Zertifikatskette.</td><td>II</td></tr><tr><td>_L</td><td>zur Ausgabe der Seriennummern.</td><td>II</td></tr><tr><td>_M</td><td>zur Ausgabe des aktuellen Stands des Signaturzählers.</td><td>II</td></tr><tr><td>_N</td><td>zur Wiedereinspielung von Backups von Log-Nachrichten.</td><td>II_RESTOREBACKUP</td></tr><tr><td>_O</td><td>zur Ausgabe der zuletzt erzeugten Log-Nachricht.</td><td>II</td></tr><tr><td>_P</td><td>zum Export von Transaktions-Log-Nachrichten mit Filter-Funktion sowie der zur Verifikation benötigten Zertifikate und Zusatzdateien.</td><td>II_EXPORTFILTERED</td></tr><tr><td>_Q</td><td>zur Ausgabe der möglichen Varianten, wie Updates für Transaktionen durchgeführt werden können.</td><td>II</td></tr><tr><td>_R</td><td>zur Ausgabe der Anzahl von Aufzeichnungssystemen, die aktuell an nicht beendeten Transaktionen beteiligt sind.</td><td>II_CURNOCLIENTS</td></tr><tr><td>_S</td><td>zur Ausgabe der maximalen Anzahl von Aufzeichnungssystemen, die gleichzeitig Transaktionen protokollieren können.</td><td>II_MAXNOCLIENTS</td></tr><tr><td>_T</td><td>zur Ausgabe der aktuell registrierten Aufzeichnungssysteme.</td><td>II_REGISTEREDCLIENTS</td></tr><tr><td>_U</td><td>zur Ausgabe der Anzahl von offenen Transaktionen.</td><td>II_CURNOTRANSACTIONS</td></tr><tr><td>_V</td><td>zur Ausgabe der maximalen Anzahl von offenen Transaktionen, die gleichzeitig von der Technischen Sicherheitseinrichtung verwaltet werden können.</td><td>II_MAXNOTRANSACTIONS</td></tr></table>

<!-- page: 57 -->

<table><tr><td>ID Suffix</td><td>Funktionalität...</td><td>Profile</td></tr><tr><td>_W</td><td>zur Ausgabe des Stadiums in welchem sich eine Transaktion befindet.</td><td>II_TRANSACTIONSTATE</td></tr><tr><td>_X</td><td>zur Ausgabe der Transaktionsnummern aller nicht beendeten Transaktionen.</td><td>II_OPENTRANSACTIONS</td></tr><tr><td>_Y</td><td>zur Ausgabe des aktuellen Stands des Transaktionszählers.</td><td>II</td></tr><tr><td>_Z</td><td>zur Ausgabe der zuletzt erzeugten Transaktions-Log-Nachricht.</td><td>II_LASTTRANSLOG</td></tr></table>

Tabelle 41: Auf Testfall II_AUT_14_Template anzuwendende Verfeinerungen

<table><tr><td>ID Suffix</td><td>Funktionalität...</td><td>Profile</td></tr><tr><td>_A</td><td>zur Authentifizierung von Nutzern.</td><td>II</td></tr><tr><td>_B</td><td>zum Abmelden von Nutzern.</td><td>II</td></tr><tr><td>_C</td><td>zum Entsperren der PIN eines autorisierten Nutzers.</td><td>II</td></tr><tr><td>_D</td><td>zur Initialisierung der TSE.</td><td>II</td></tr><tr><td>_E</td><td>zum Erstellen oder Ändern der Beschreibung der TSE.</td><td>II</td></tr><tr><td>_F</td><td>zur Auslösung eines Selbsttests.</td><td>II</td></tr><tr><td>_G</td><td>zur Installation von Updates für die TSE.</td><td>II_UPDATEDEVICE</td></tr><tr><td>_H</td><td>zur Außerbetriebnahme des Sicherheitsmoduls der TSE.</td><td>II</td></tr><tr><td>_I</td><td>zur Aktualisierung der Zeit innerhalb des Sicherheitsmoduls.</td><td>II_UPDATETIME</td></tr><tr><td>_J</td><td>zum Löschen der Log-Nachrichten.</td><td>II_DELETELOGS</td></tr><tr><td>_K</td><td>zur Registrierung von Aufzeichnungssystemen.</td><td>II</td></tr><tr><td>_L</td><td>zur Deregistrierung von Aufzeichnungssystemen.</td><td>II</td></tr><tr><td>_M</td><td>zur Unterbindung der Aufzeichnung von Transaktionen.</td><td>II_LOCKTRANSLOGGING</td></tr><tr><td>_N</td><td>zur Ermöglichung der Aufzeichnung von Transaktionen nach einer vorherigen Unterbindung selbiger.</td><td>II_UNLOCKTRANSLOGGING</td></tr></table>

Tabelle 42: Auf Testfall II_AUT_15_Template anzuwendende Verfeinerungen

<!-- page: 58 -->

<table><tr><td>ID Suffix</td><td>Funktionalität...</td><td>Profile</td></tr><tr><td>_A</td><td>zur Ausgabe der Gesamtkapazität des Speichermediums</td><td>II_UPDATETIMEII_TOTALMEMORY</td></tr><tr><td>_B</td><td>zur Ausgabe der aktuell verwendeten Speicherkapazität</td><td>II_UPDATETIMEII_USEDMEMORY</td></tr><tr><td>_C</td><td>zur Ausgabe der aktuell nicht verwendeten Speicherkapazität</td><td>II_UPDATETIMEII_FREEMEMORY</td></tr><tr><td>_D</td><td>zur Ausgabe von Zustandsdaten der TSE.</td><td>II_UPDATETIMEII_DEVICEHEALTH</td></tr><tr><td>_E</td><td>zur Ausgabe von Versionsinformationen über die TSE.</td><td>II_UPDATETIMEII_GETVERSIONS</td></tr><tr><td>_F</td><td>zur Ausgabe des Datums ab dem die Technische Sicherheits-einrichtung planmäßig nicht mehr zur Sicherung von Trans-aktionen verwendet werden kann.</td><td>II_UPDATETIMEII_ENDOFUSAGEDATE</td></tr><tr><td>_G</td><td>zur Ausgabe der Möglichkeit über die Schnittstelle die Zeit zu stellen.</td><td>II_UPDATETIME</td></tr><tr><td>_H</td><td>zur Ausgabe der aktuell im Krypto-Kern gestellten Zeit.</td><td>II_UPDATETIMEII_CURRENTTIME</td></tr></table>

Tabelle 43: Auf Testfall II_AUT_16_Template anzuwendende Verfeinerungen

<table><tr><td>ID Suffix</td><td>Funktionalität...</td><td>Profile</td></tr><tr><td>_A</td><td>zur Authentifizierung von Nutzern.</td><td>II_UPDATETIME</td></tr><tr><td>_B</td><td>zum Abmelden von Nutzern.</td><td>II_UPDATETIME</td></tr><tr><td>_C</td><td>zum Entsperren der PIN eines autorisierten Nutzers.</td><td>II_UPDATETIME</td></tr><tr><td>_D</td><td>zur Aktualisierung der Zeit innerhalb des Sicherheitsmoduls.</td><td>II_UPDATETIME</td></tr></table>

Tabelle 44: Auf Testfall II_AUT_17_Template anzuwendende Verfeinerungen

<table><tr><td>ID Suffix</td><td>Ereignis</td><td>Profile</td></tr><tr><td>_A</td><td>Nachdem admin angemeldet war, meldet sich ein logger an.</td><td>II</td></tr><tr><td>_B</td><td>Nachdem logger angemeldet war, meldet sich ein admin an.</td><td>II</td></tr><tr><td>_C</td><td>Nachdem admin angemeldet war, meldet sich ein timeadmin an.</td><td>II_UPDATETIME</td></tr></table>

<!-- page: 59 -->

<table><tr><td>ID Suffix</td><td>Ereignis</td><td>Profile</td></tr><tr><td>_D</td><td>Nachdem logger angemeldet war, meldet sich ein timeadmin an.</td><td>II_UPDATETIME</td></tr><tr><td>_E</td><td>Nachdem timeadmin angemeldet war, meldet sich ein admin an.</td><td>II_UPDATETIME</td></tr><tr><td>_F</td><td>Nachdem timeadmin angemeldet war, meldet sich ein logger an.</td><td>II_UPDATETIME</td></tr><tr><td>_G</td><td>Ein admin meldet sich wiederholt an.</td><td>II</td></tr><tr><td>_H</td><td>Ein logger meldet sich wiederholt an.</td><td>II</td></tr><tr><td>_I</td><td>Ein timeadmin meldet sich wiederholt an.</td><td>II_UPDATETIME</td></tr></table>

Tabelle 45: Auf Testfall II_AUT_18_Template anzuwendende Verfeinerungen

# 6.3.1.2 Abmeldung von Nutzern der Technischen Sicherheitseinrichtung (II_LGO)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_LGO_01</td><td>Prüfung, ob die Abmeldung für einen authentifizierten Nutzer erfolgreich ist, wenn die Funktionalität zum Abmelden von Nutzern aufgerufen wird.Zusätzlich erfolgt eine Prüfung der erstellten Log-Nachricht und, ob die Ausführung ohne Fehlermeldung beendet wird. Es werden die Nutzer aus Tabelle 33 getestet.</td><td>Siehe Tabelle 33</td><td>PT</td></tr><tr><td>II_LGO_02</td><td>Prüfung, ob die TSE authentifizierte Nutzer automatisch abmeldet, wenn über einen definierten Zeitraum keine Funktionen aufrufen werden, für die eine Authentifizierung erforderlich ist.Zusätzlich erfolgt eine Prüfung der erstellten Log-Nachricht. Es werden die Nutzer aus Tabelle 33 getestet.</td><td>Siehe Tabelle 33</td><td>PT</td></tr></table>

Tabelle 46: Testfälle für die Einbindungsschnittstelle – Abmelden von Nutzern

<!-- page: 60 -->

6.3.1.3 Entsperren von Nutzern (II_UBP)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_UBP_01_Template</td><td>Prüfung, ob das Entsperren der PIN-Eingabe für einen Nutzer erfolgreich ist, wenn die Funktionalität zum Entsperren der PIN eines autorisierten Nutzers mit• einer gültigen User-ID,• der korrekten zugehörigen PUK und• einem neuen Wert für die PIN aufgerufen wird.Es werden die Nutzer aus Tabelle 33 getestet.</td><td>Siehe Tabelle 33</td><td>PT</td></tr><tr><td>II_UBP_02_Template</td><td>Prüfung, ob das Entsperren der PIN-Eingabe eines autorisierten Nutzers fehlschlägt, wenn die Funktionalität zum Entsperren der PIN eines autorisierten Nutzers mit• einer gültigen User-ID und• der falschen PUK aufgerufen wird.Es werden die Nutzer aus Tabelle 33 getestet.</td><td>Siehe Tabelle 33</td><td>NT</td></tr><tr><td>II_UBP_03</td><td>Prüfung, ob die Funktionalität zum Entsperren der PIN eines autorisierten Nutzers Gegenmaßnahmen gegen Angriffe in Bezug auf das Erraten der PUK implementiert.</td><td>II</td><td>PT</td></tr><tr><td>II_UBP_04</td><td>Prüfung, ob die Funktionalität zum Entsperren der PIN eines autorisierten Nutzers die Fehlermeldung ErrorPukIsTemporarilyBlocked auslöst und damit die wiederholte Ausführung zeitweise blockiert wird, wenn ein Password Guessing Attack erkannt wird.</td><td>II PUK_BLOCKABLE</td><td>NT</td></tr><tr><td>II_UBP_05</td><td>Prüfung, ob die Funktionalität zum Entsperren der PIN eines autorisierten Nutzers für den Nutzer admin keinen leeren String als neuen PIN akzeptiert.</td><td>II</td><td>NT</td></tr><tr><td>II_UBP_06</td><td>Prüfung, ob die Funktionalität zum Entsperren der PIN eines autorisierten Nutzers für den Nutzer timeadmin keinen leeren String als neuen PIN akzeptiert.</td><td>II_UPDATETIME</td><td>NT</td></tr></table>

Tabelle 47: Testfälle für die Einbindungsschnittstelle – Entsperren der PIN eines autorisierten Nutzers

<!-- page: 61 -->

## 6.3.1.4 Initialisierung der Technischen Sicherheitseinrichtung (II_INI)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_INI_01</td><td>Prüfung, ob die Funktionalität zur Initialisierung der TSE die folgenden Aktionen durchführt:Abfragen der Log-Nachricht-Teile vom SicherheitsmodulSpeichern der Log-Nachricht-Teile im Speichermedium. Zusätzlich erfolgt eine Prüfung der erstellten Log-Nachricht und, ob die Ausführung ohne Fehlermeldung beendet wird.</td><td>II</td><td>PT</td></tr><tr><td>II_INI_02</td><td>Prüfung, ob bei einer wiederholten Initialisierung der Technischen Sicherheitseinrichtung eine gültige Fehlermeldung ausgegeben wird.</td><td>II</td><td>NT</td></tr></table>

Tabelle 48: Testfälle für die Einbindungsschnittstelle – Initialisierung der Technischen Sicherheitseinrichtung

## 6.3.1.5 Setzen von Beschreibungen in der TSE (II_SDE)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_SDE_01</td><td>Prüfung, ob die Funktionalität zum Erstellen oder Ändern der Beschreibung der TSE verschiedene Längen (bis zu 64 Zeichen) als Eingabeparameter akzeptiert. Zusätzlich wird geprüft, ob die neu gesetzt Beschreibung in der TSE verwendet wird, ob die Ausführung ohne Fehlermeldung beendet wird und, ob die Log-Nachricht korrekt erstellt wird.</td><td>II</td><td>PT</td></tr><tr><td>II_SDE_02</td><td>Prüfung, ob die Funktionalität zum Erstellen oder Ändern der Beschreibung der TSE die Fehlermeldung ErrorStoring-DataFailed auslöst, wenn die neue Beschreibung nicht auf dem Speicher abgelegt werden kann.</td><td>II</td><td>NT</td></tr></table>

Tabelle 49: Testfälle für die Einbindungsschnittstelle – Setzten von Beschreibungen in der TSE

## 6.3.1.6 Abfrage der TSE Beschreibung (II_GDE)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_GDE_01</td><td>Prüfung, ob die Funktionalität zum Auslesen der Beschreibung der TSE eine bis zu 64 Zeichen lange Beschreibung zurückgibt. Zusätzlich wird geprüft, ob die Ausführung ohne Fehlermeldung beendet wird.Die Beschreibung wurde durch einen Nutzer gesetzt.</td><td>II</td><td>PT</td></tr></table>

<!-- page: 62 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_GDE_02</td><td>Prüfung, ob die Funktionalität zum Auslesen der Beschreibung der TSE eine bis zu 64 Zeichen lange Beschreibung zurückgibt. Zusätzlich wird geprüft, ob die Ausführung ohne Fehlermeldung beendet wird.Die Beschreibung wurde durch den Hersteller gesetzt und durch den Nutzer nicht geändert.</td><td>DESCRIPTION_SET</td><td>PT</td></tr><tr><td>II_GDE_03</td><td>Prüfung, ob die Funktionalität zum Auslesen der Beschreibung der TSE einen leeren String zurückgibt, wenn die Beschreibung nicht durch den Hersteller oder den Nutzer gesetzt wurde.</td><td>DESCRIPTION_NOT_SET</td><td>PT</td></tr><tr><td>II_GDE_04</td><td>Prüfung, ob die Funktionalität zum Auslesen der Beschreibung der TSE die Fehlermeldung ErrorGetDescriptionFailed ausgibt, wenn die gesetzte Beschreibung nicht ermittelt werden kann.</td><td>II</td><td>NT</td></tr></table>

Tabelle 50: Testfälle für die Einbindungsschnittstelle – Abfrage der Beschreibung der TSE

# 6.3.1.7 Auslösen eines Selbsttests (II_STE)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_STE_01</td><td>Prüfung, ob die Funktionalität zur Auslösung eines Selbst-tests einen Selbsttest auslöst und ob eine Log-Message er-zeugt wird. Zusätzlich erfolgt eine Prüfung des Rückgabe-werts selfTestResults, der erstellten Log-Nachricht und, ob die Ausführung ohne Fehlermeldung beendet wird.</td><td>II</td><td>PT</td></tr><tr><td>II_STE_02</td><td>Prüfung, ob Warnungen, die im Falle eines fehlgeschlagenen Selbsttests ausgegeben werden können, allgemein verständ-lich verfasst sind.</td><td>II</td><td>PT</td></tr><tr><td>II_STE_03</td><td>Prüfung, ob die Funktionalität zur Auslösung eines Selbst-tests die Fehlermeldung ErrorSelfTestFailed ausgibt, wenn bei der Durchführung des Selbsttest ein Fehler auftritt.</td><td>II</td><td>NT</td></tr></table>

Tabelle 51: Testfälle für die Einbindungsschnittstelle – Auslösen eines Selbsttests

<!-- page: 63 -->

6.3.1.8 Geräte-Update (II_UDD)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_UDD_01</td><td>Prüfung, ob ein Update mit der Funktionalität zur Installation von Updates für die TSE durchgeführt werden kann. Zusätzlich werden die beiden zu erstellenden Log-Nachrichten und der Rückgabewert geprüft. Es wird geprüft, ob die Log-Nachricht updateDevice die geforderten Informationen über den aktuellen Versionsstand jeder Komponente enthält und ob die Log-Nachricht updateDeviceCompleted die geforderten Informationen über den neuen Versionsstand jeder Komponente enthält.</td><td>II_UPDATEDEVICE</td><td>PT</td></tr><tr><td>II_UDD_02</td><td>Prüfung, ob bei einem Update einer fernverbundenen Komponente des Sicherheitsmoduls, während die TSE nicht in Betrieb ist, direkt beim ersten Start nach dem Update eine entsprechende Meldung protokolliert wird.</td><td>SM_REMOTE_COMPONENTS UPDATE_EXTERNAL</td><td>PT</td></tr><tr><td>II_UDD_03</td><td>Prüfung, ob bei einem Update des fernverbundenen Speichermediums, während die TSE nicht in Betrieb ist, direkt beim ersten Start nach dem Update eine entsprechende Meldung protokolliert wird.</td><td>STORAGE_REMOTE UPDATE_EXTERNAL</td><td>PT</td></tr><tr><td>II_UDD_04</td><td>Prüfung, ob die Funktionalität zur Installation von Updates für die TSE eine Log-Nachricht erstellt, wenn das Update vollständig fehlschlägt. Zusätzlich wird der Inhalt der zu erstellende Log-Nachrichte updateDeviceCompleted auf Korrektheit geprüft.</td><td>II_UPDATEDEVICE</td><td>NT</td></tr><tr><td>II_UDD_05</td><td>Prüfung, ob die Funktionalität zur Installation von Updates für die TSE eine Log-Nachricht erstellt, wenn das Update teilweise fehlschlägt. Zusätzlich wird der Inhalt der zu erstellende Log-Nachrichte updateDeviceCompleted auf Korrektheit geprüft</td><td>II_UPDATEDEVICE</td><td>NT</td></tr><tr><td>II_UDD_06</td><td>Prüfung, ob die Funktionalität zur Installation von Updates für die TSE die Fehlermeldung ErrorOpenTransactionFound ausgibt, wenn es offene, nicht als verwaist eingestufte Transaktionen gibt, die derzeit vom Secure Element verwaltet werden.</td><td>II_UPDATEDEVICE</td><td>NT</td></tr><tr><td>II_UDD_07</td><td>Prüfung, ob ein Update durch eine externe Funktionalität angestoßen werden kann. Zusätzlich werden die beiden zu erstellenden Log-Nachrichten geprüft. Es wird geprüft, ob die Log-Nachricht updateDevice die geforderten Informationen über den aktuellen Versionsstand jeder Komponente enthält und ob die Log-Nachricht updateDeviceCompleted die geforderten Informationen über den neuen Versionsstand jeder Komponente enthält.</td><td>UPDATE_EXTERNAL UPDATE_EXTERNAL_LOGGED</td><td></td></tr></table>

<!-- page: 64 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_UDD_08</td><td>Prüfung, ob ein Update durch eine externe Funktionalität angestoßen werden kann. Zusätzlich wird die zu erstellende Log-Nachricht geprüft. Es wird geprüft, ob die Log-Nachricht updateDeviceCompleted die geforderten Informationen über den neuen Versionsstand jeder Komponente (componentName, manufacturer, model, version, ggf. certificationID) enthält.</td><td>UPDATE_EXTERNAL UPDATE_EXTERNAL_NOT_LOGGED</td><td></td></tr></table>

Tabelle 52: Testfälle für die Einbindungsschnittstelle – Geräte-Update

# 6.3.1.9 Außerbetriebnahme des Sicherheitsmoduls der Technischen Sicherheitseinrichtung (II_DSE)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_DSE_01</td><td>Prüfung, ob das Sicherheitsmodul nach einem Aufruf der Funktionalität zur Außerbetriebnahme des Sicherheitsmoduls der TSE deaktiviert wurde.Zusätzlich wird geprüft, ob die Ausführung ohne Fehlermeldung beendet wird und, ob die Log-Nachricht korrekt erstellt wird.</td><td>II</td><td>PT</td></tr><tr><td>II_DSE_02</td><td>Prüfung, ob bei Deaktivierung des Sicherheitsmoduls durch die Funktionalität zur Außerbetriebnahme des Sicherheitsmoduls der TSE die Audit-Funktionalität im Sicherheitsmodul gestoppt wird.</td><td>II</td><td>PT</td></tr><tr><td>II_DSE_03</td><td>Prüfung, ob die Funktionalität zur Außerbetriebnahme des Sicherheitsmoduls der TSE die Fehlermeldung ErrorDisableSecureElementFailed auslöst, wenn die Deaktivierung des Sicherheitsmoduls fehlschlägt.</td><td>II</td><td>NT</td></tr></table>

Tabelle 53: Testfälle für die Einbindungsschnittstelle – Außerbetriebnahme des Sicherheitsmoduls

# 6.3.1.10 Abfrage zur Gesamtkapazität des Speichermediums (II_GTM)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_GTM_01</td><td>Prüfung, ob die Funktionalität zur Ausgabe der Gesamtkapazität des Speichermediums die zurückgegebene Gesamtkapazität des Speichermediums in Bytes (im Parameter total-Memory) der Angabe im ICS entspricht. Zusätzlich wird geprüft, ob die Ausführung ohne Fehlermeldung beendet wird.</td><td>II_TOTALMEMORY</td><td>PT</td></tr></table>

<!-- page: 65 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_GTM_02</td><td>Prüfung, ob die Funktionalität zur Ausgabe der Gesamtkapazität des Speichermediums die Fehlermeldung ErrorGetTotalMemoryFailed ausgibt, wenn die Kapazität des Speichermediums nicht festgestellt werden kann.</td><td>II_TOTALMEMORY</td><td>NT</td></tr></table>

Tabelle 54: Testfälle für die Einbindungsschnittstelle – Abfrage der Gesamtkapazität des Speichermediums

6.3.1.11 Abfrage zur aktuell verwendeten Speicherkapazität (II_GUM)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_GUM_01</td><td>Prüfung, ob die Funktionalität zur Ausgabe der aktuell verwendeten Speicherkapazität die aktuell verwendete Speicherkapazität in Bytes zurückgibt. Zusätzlich wird geprüft, ob die Ausführung ohne Fehlermeldung beendet wird.</td><td>II_USEDMEMORY</td><td>PT</td></tr><tr><td>II_GUM_02</td><td>Prüfung, ob die Funktionalität zur Ausgabe der aktuell verwendeten Speicherkapazität die Fehlermeldung ErrorGetUsedMemoryFailed ausgibt, wenn die aktuell verwendete Speicherkapazität nicht festgestellt werden kann.</td><td>II_USEDMEMORY</td><td>NT</td></tr></table>

Tabelle 55: Testfälle für die Einbindungsschnittstelle – Abfrage der aktuell verwendeten Speicherkapazität

6.3.1.12 Abfrage zur freien Speicherkapazität (II_GFM)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_GFM_01</td><td>Prüfung, ob die Funktionalität zur Ausgabe der aktuell nicht verwendeten Speicherkapazität die aktuell nicht verwendete Speicherkapazität in Bytes zurückgibt. Zusätzlich wird geprüft, ob die Ausführung ohne Fehlermeldung beendet wird.</td><td>II_FREEMEMORY</td><td>PT</td></tr><tr><td>II_GFM_02</td><td>Prüfung, ob die Funktionalität zur Ausgabe der aktuell nicht verwendeten Speicherkapazität die Fehlermeldung Error-GetFreeMemoryFailed ausgibt, wenn die aktuell nicht verwendete Speicherkapazität nicht festgestellt werden kann.</td><td>II_FREEMEMORY</td><td>NT</td></tr></table>

Tabelle 56: Testfälle für die Einbindungsschnittstelle – Abfrage der freien Speicherkapazität

6.3.1.13 Abfrage zum Gesundheitszustand aller Komponenten der TSE (II_GDH)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_GDH_01</td><td>Prüfung, ob der Parameter healthInformationSet, den die Funktionalität zur Ausgabe von Zustandsdaten der TSE zurückgibt, der vorgegebenen ASN.1 Definition entspricht.</td><td>II_DEVICHEALTH</td><td>PT</td></tr></table>

<!-- page: 66 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_GDH_02</td><td>Prüfung, ob der Parameter healthInformationSet, den die Funktionalität zur Ausgabe von Zustandsdaten der TSE zurückgibt, eine ASN.1 DER Kodierung aufweist.</td><td>II_DEVICEHEALTH</td><td>PT</td></tr><tr><td>II_GDH_03</td><td>Prüfung, ob die Funktionalität zur Ausgabe von Zustandsdaten der TSE den aktuellen Gesundheitszustand aller Komponenten zurückgibt und ob das Element additionalDescription eine für Menschen lesbare Begründung enthält. Zusätzlich wird geprüft, ob die Ausführung ohne Fehlermeldung beendet wird.</td><td>II_DEVICEHEALTH</td><td>PT</td></tr><tr><td>II_GDH_04</td><td>Prüfung, ob die Funktionalität zur Ausgabe von Zustandsdaten der TSE die Fehlermeldung ErrorGetDeviceHealthFailed ausgibt, wenn der aktuelle Gesundheitszustand aller Komponenten nicht festgestellt werden kann.</td><td>II_DEVICEHEALTH</td><td>NT</td></tr></table>

Tabelle 57: Testfälle für die Einbindungsschnittstelle – Abfrage zum Gesundheitszustand aller Komponenten der TSE

# 6.3.1.14 Abfrage der TSE Version (II_GCV)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_GCV_01</td><td>Prüfung, ob die Funktionalität zur Ausgabe von Versionsinformationen über die TSE die gleichen Informationen über das Gerät zurückgibt, wie sie in der Datei info.csv enthalten sind. Zusätzlich wird geprüft, ob die Ausführung ohne Fehlermeldung beendet wird.</td><td>II_GETVERSIONS</td><td>PT</td></tr><tr><td>II_GCV_02</td><td>Prüfung, ob der Parameter deviceInformationSet, den die Funktionalität zur Ausgabe von Versionsinformationen über die TSE zurückgibt, der vorgegebenen ASN.1 Definition entspricht.</td><td>II_GETVERSIONS</td><td>PT</td></tr><tr><td>II_GCV_03</td><td>Prüfung, ob der Parameter deviceInformationSet, den die Funktionalität zur Ausgabe von Versionsinformationen über die TSE zurückgibt,eine ASN.1 DER Kodierung aufweist.</td><td>II_GETVERSIONS</td><td>PT</td></tr><tr><td>II_GCV_04</td><td>Prüfung, ob die Funktionalität zur Ausgabe von Versionsinformationen über die TSE die Fehlermeldung ErrorGetComponentVersionsFailed ausgibt,wenn die Informationen über das Gerät, wie sie in der Datei info.csv enthalten sind nicht festgestellt werden können.</td><td>II_GETVERSIONS</td><td>NT</td></tr></table>

Tabelle 58: Testfälle für die Einbindungsschnittstelle – Abfrage der TSE Version

<!-- page: 67 -->

6.3.1.15 Abfrage zum Datum des voraussichtlichen Nutzungsendes (II_GEU)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_GEU_01</td><td>Prüfung, ob die Funktionalität zur Ausgabe des Datums, ab dem die TSE planmäßig nicht mehr zur Sicherung von Transaktionen verwendet werden kann, ein solches Datum zurückgibt. Zusätzlich erfolgt eine Prüfung, ob die Ausführung ohne Fehlermeldung beendet wird.</td><td>II_ENDOFUSAGE-DATE</td><td>PT</td></tr><tr><td>II_GEU_02</td><td>Prüfung, ob die Funktionalität zur Ausgabe des Datums, ab dem die TSE planmäßig nicht mehr zur Sicherung von Transaktionen verwendet werden kann, die Fehlermeldung ErrorGetEndOfUsageDateFailed ausgibt, wenn ein solches Datum nicht festgestellt werden kann.</td><td>II_ENDOFUSAGE-DATE</td><td>NT</td></tr></table>

Tabelle 59: Testfälle für die Einbindungsschnittstelle – Abfrage zum Datum des voraussichtlichen Nutzungsendes

6.3.1.16 Aktualisierung der Uhrzeit (II_UDT)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_UDT_01</td><td>Prüfung, ob die Funktionalität zur Aktualisierung der Zeit innerhalb des Sicherheitsmoduls die Zeit mit übergebenen Werten (newDateTime) aktualisiert und ob eine Log-Message erzeugt wird.Zusätzlich wird geprüft, ob die Ausführung ohne Fehlermeldung beendet wird und, ob die Log-Nachricht korrekt erstellt wird.</td><td>II_UPDATETIME NO_TIME_SYNC</td><td>PT</td></tr><tr><td>II_UDT_02</td><td>Prüfung, ob die Funktionalität zur Aktualisierung der Zeit innerhalb des Sicherheitsmoduls die Zeit bei einem Sicherheitsmodul mit eigenem Zeitsynchronisationsmechanismus (ohne übergebene Zeitwerte) aktualisiert und ob eine Log-Message erzeugt wird.Zusätzlich wird geprüft, ob die Ausführung ohne Fehlermeldung beendet wird und, ob die Log-Nachricht korrekt erstellt wird.</td><td>II_UPDATETIME TIME_SYNC</td><td>PT</td></tr><tr><td>II_UDT_03</td><td>Prüfung, ob die Funktionalität zur Aktualisierung der Zeit innerhalb des Sicherheitsmoduls die Zeit mit übergebenen falschen Werten nicht aktualisiert und ob keine Log-Message erzeugt wird. Zusätzlich wird geprüft, ob eine gültige Fehlermeldung zurückgegeben wird.</td><td>II_UPDATETIME NO_TIME_SYNC</td><td>NT</td></tr></table>

<!-- page: 68 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_UDT_04</td><td>Prüfung, ob die Funktionalität zur Aktualisierung der Zeit innerhalb des Sicherheitsmoduls die Zeit nicht aktualisiert und ob keine Log-Message erzeugt wird, wenn die Funktionalität mit einem Parameter, in einem laut ICS nicht unterstützten Format, aufgerufen wird. Zusätzlich wird geprüft, ob eine gültige Fehlermeldung zurückgegeben wird.</td><td>II_UPDATETIME NO_TIME_SYNC</td><td>NT</td></tr><tr><td>II_UDT_05</td><td>Prüfung, ob die Funktionalität zur Aktualisierung der Zeit innerhalb des Sicherheitsmoduls beendet und die Fehlermeldung ErrorUnsupportedTimeSyncVariant ausgelöst wird, wenn die Funktionalität ohne Parameter aufgerufen wird und die API-Implementierung der Funktionalität einen solchen Aufruf ermöglicht, obwohl keine Zeitsynchronisierungsfunktion implementiert ist.</td><td>II_UPDATETIME NO_TIME_SYNC</td><td>NT</td></tr><tr><td>II_UDT_06</td><td>Prüfung, ob die Funktionalität zur Aktualisierung der Zeit innerhalb des Sicherheitsmoduls beendet und die Fehlermeldung ErrorUnsupportedTimeSyncVariant ausgelöst wird, wenn die Funktionalität mit Parameter aufgerufen wird und die API-Implementierung der Funktionalität einen solchen Aufruf ermöglicht, obwohl die direkte Aktualisierung der Zeit durch Übergabe von Parametern nicht implementiert ist.</td><td>II_UPDATETIME TIME_SYNC</td><td>NT</td></tr><tr><td>II_UDT_07</td><td>Prüfung, ob bei zentraler Zeitstellung der Nutzer central-timeadmin als auslösende Rolle in Log-Nachrichten für die Aktualisierung der Zeit genannt wird.</td><td>CENTRAL_TIME</td><td>PT</td></tr></table>

Tabelle 60: Testfälle für die Einbindungsschnittstelle - Aktualisierung der Zeit im Sicherheitsmodul

6.3.1.17 Abfrage der unterstützten Variante zur Aktualisierung der Zeit (II_TSV)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_TSV_01</td><td>Prüfung, ob die Funktionalität zur Ausgabe der Möglichkeit über die Schnittstelle die Zeit zu stellen die unterstützte Variante zur Aktualisierung der Zeit korrekt ausgibt. Zusätzlich erfolgt eine Prüfung, ob die Ausführung ohne Fehlermeldung beendet wird.</td><td>II</td><td>PT</td></tr><tr><td>II_TSV_02</td><td>Prüfung, ob die Funktionalität zur Ausgabe der Möglichkeit über die Schnittstelle die Zeit zu stellen die Fehlermeldung ErrorGetTimeSyncVariantFailed ausgibt, wenn die unterstützte Variante zur Aktualisierung der Zeit nicht festgestellt werden kann.</td><td>II</td><td>NT</td></tr></table>

Tabelle 61: Testfälle für die Einbindungsschnittstelle – Ausgabe der Möglichkeit über die Schnittstelle die Zeit zu stellen

<!-- page: 69 -->

## 6.3.1.18 Abfrage der aktuellen eingestellten Zeit (II_GCT)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_GCT_01</td><td>Prüfung, ob die Funktionalität zur Ausgabe der aktuell im Krypto-Kern gestellten Zeit die aktuell eingestellte Zeit ausgibt, die auch für die Zeitstempelung der Log-Nachrichten verwendet wird. Zusätzlich erfolgt eine Prüfung, ob die Ausführung ohne Fehlermeldung beendet wird.</td><td>II_CURRENTTIME</td><td>PT</td></tr><tr><td>II_GCT_02</td><td>Prüfung, ob die Fehlermeldung ErrorGetCurrentSeTimeFailed ausgelöst wird, wenn die Funktionalität zur Ausgabe der aktuell im Krypto-Kern gestellten Zeit die aktuelle Zeit nicht vom Sicherheitsmodul beziehen kann.</td><td>II_CURRENTTIME</td><td>NT</td></tr></table>

Tabelle 62: Testfälle für die Einbindungsschnittstelle – Abfrage der aktuellen eingestellten Zeit

## 6.3.1.19 Konfiguration der Protokollierung von Ereignissen (II_CLG)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_CLG_01</td><td>Prüfung, ob die Protokolldaten für die Konfiguration von Er-eignissen korrekt erstellt werden.</td><td>II_CONFIGLOG-GING</td><td>PT</td></tr></table>

Tabelle 63: Testfälle zu Protokolldateien für die Konfiguration von Ereignissen

## 6.3.1.20 Export des TAR-Containers (II_EXP)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_EXP_01</td><td>Prüfung, ob Funktionalität für den Export aller Log-Nachrichten und der zur Verifikation benötigten Zertifikate und Zusatzdateien einen Datenexport über die Exportschnittstelle anstößt.Es wird geprüft, ob die Rückgabe eines TAR-Containers erfolgt.</td><td>II</td><td>PT</td></tr><tr><td>II_EXP_02</td><td>Prüfung, ob die Funktion für den Datenexport die Fehlermeldung ErrorStorageMediumDisconnected ausgibt, wenn der folgende Zustand gilt:Die Verbindung zwischen der Einbindungsschnittstelle und dem Speichermedium ist unterbrochen.</td><td>II STORAGE_REMOTE</td><td>NT</td></tr><tr><td>II_EXP_03</td><td>Prüfung, ob die Funktionalität für den Export aller Log-Nachrichten und der zur Verifikation benötigten Zertifikate und Zusatzdateien erfolgreich aufgerufen werden kann, wenn die Zeit nicht gestellt ist.</td><td>II_UPDATETIME</td><td>PT</td></tr></table>

<!-- page: 70 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_EXP_04</td><td>Prüfung, ob die Funktionalität für den Export aller Log-Nachrichten und der zur Verifikation benötigten Zertifikate und Zusatzdateien erfolgreich aufgerufen werden kann, wenn die Verbindung zu Teilen des Sicherheitsmoduls getrennt ist.</td><td>II SM_REMOTE_COMPONENTS</td><td>PT</td></tr><tr><td>II_EXP_05</td><td>Prüfung, ob die Funktionalität für den Export aller Log-Nachrichten und der zur Verifikation benötigten Zertifikate und ZUSATZDATEIEN ALLE GESPEICHERTEN DATEN und einen korrekten Namen für den TAR-Container ausgibt. ZUSATZLICH erfolgt eine Prüfung, ob die Ausführung ohne Fehlermeldung beendet wird.</td><td>II</td><td>PT</td></tr><tr><td>II_EXP_06</td><td>Prüfung, ob die Funktionalität für den Export aller Log-Nachrichten und der zur Verifikation benötigten Zertifikate und ZUSATZDATEIEN erfolgreich aufgerufen werden kann, wenn das Sicherheitsmodul deaktiviert ist.</td><td>II</td><td>PT</td></tr><tr><td>II_EXP_07</td><td>Prüfung, ob die Funktionalität für den Export aller Log-Nachrichten und der zur Verifikation benötigten Zertifikate und Zusatzdateien alle gespeicherten Daten und einen korrekten Namen für den TAR-Container ausgibt, wenn der folgende Zustand gilt:Nach der Initialisierung der TSE wurden keine weiteren Funktionen aufgerufen.</td><td>II</td><td>PT</td></tr><tr><td>II_EXP_08</td><td>Prüfung, ob die Funktionalität für den Export aller Log-Nachrichten und der zur Verifikation benötigten Zertifikate und Zusatzdateien alle gespeicherten Daten und einen korrekten Namen für den TAR-Container ausgibt, wenn der folgende Zustand gilt:Der verfügbare Speicher des Speichermediums ist zur Hälfte belegt.</td><td>II</td><td>PT</td></tr><tr><td>II_EXP_09</td><td>Prüfung, ob die Funktionalität für den Export aller Log-Nachrichten und der zur Verifikation benötigten Zertifikate und Zusatzdateien alle gespeicherten Daten und einen korrekten Namen für den TAR-Container ausgibt, wenn der folgende Zustand gilt:Der verfügbare Speicher des Speichermediums ist komplett belegt.</td><td>II</td><td>PT</td></tr></table>

Tabelle 64: Testfälle für die Einbindungsschnittstelle – Export aller Log-Nachrichten, zur Verifikation benötigten Zertifikate und Zusatzdateien

<!-- page: 71 -->

# 6.3.1.21 Zertifikatsexport (II_EXC)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_EXC_01</td><td>Prüfung, ob nach einem Aufruf der Funktionalität zur Ausgabe der Zertifikate der Zertifikatskette einen TAR-Container mit den korrekten Zertifikaten exportiert wird. Zusätzlich wird geprüft, ob die Ausführung ohne Fehlermeldung beendet wird.</td><td>II</td><td>PT</td></tr><tr><td>II_EXC_02</td><td>Prüfung, ob die Fehlermeldung ErrorExportLoggingCertificateFailed ausgelöst wird, wenn die Funktionalität zur Ausgabe der Zertifikate der Zertifikatskette die benötigten Zertifikate nicht ausgeben kann.</td><td>II</td><td>NT</td></tr></table>

Tabelle 65: Testfälle für die Einbindungsschnittstelle - Ausgabe der Zertifikate der Zertifikatskette

# 6.3.1.22 Löschen von gespeicherten Daten im Speichermedium (II_DLM)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_DLM_01</td><td>Prüfung, ob nach dem Aufruf der Funktionalität zum Löschen der Log-Nachrichten alle Daten im Speichermedium gelöscht werden, wenn alle Daten im Speichermedium bereits exportiert wurden.Zusätzlich wird geprüft, ob die Ausführung ohne Fehlermeldung beendet wird.</td><td>II_DELETELOGS</td><td>PT</td></tr><tr><td>II_DLM_02</td><td>Prüfung, ob nach dem Aufruf der Funktionalität zum Löschen der Log-Nachrichtenkeine Daten gelöscht werden, die noch nicht exportiert wurden unddie Fehlermeldung ErrorUnexportedLogMessages ausgelöst wird,wenn sich Daten im Speichermedium befinden, die noch nicht exportiert wurden.</td><td>II_DELETELOGS</td><td>NT</td></tr><tr><td>II_DLM_03</td><td>Prüfung, ob die Funktionalität zum Löschen der Log-Nachrichten die Fehlermeldung ErrorDeleteLogMessagesFailed auslöst, wenn die Kommunikationsverbindung zwischen der Einbindungsschnittstelle und dem Speichermedium unterbrochen ist.</td><td>II_DELETELOGS STORAGE_REMOTE</td><td>NT</td></tr><tr><td>II_DLM_04</td><td>Prüfung, ob die Fehlermeldung ErrorDeleteLogMessagesFailed ausgelöst wird, wenn die Funktionalität zum Löschen der Log-Nachrichten die zu löschenden Log-Nachrichten nicht löschen kann.</td><td>II_DELETELOGS</td><td>NT</td></tr></table>

Tabelle 66: Testfälle für die Einbindungsschnittstelle – Löschen der Log-Nachrichten

<!-- page: 72 -->

## 6.3.1.23 Export von Seriennummern (II_ESN)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_ESN_01</td><td>Prüfung, ob nach einem Aufruf der Funktionalität zur Ausgabe der Seriennummern die Seriennummer2 in der ASN.1-Struktur zurückgegeben wird, die in [BSI TR-03151-1] vorgegeben wird.Zusätzlich wird geprüft, ob die Ausführung ohne Fehlermeldung beendet wird.</td><td>II</td><td>PT</td></tr><tr><td>II_ESN_02</td><td>Prüfung, ob nach einem Aufruf der Funktionalität zur Ausgabe der Seriennummer genau eine Seriennummer2 zurückgegeben wird.Zusätzlich wird geprüft, ob die Ausführung ohne Fehlermeldung beendet wird.</td><td>II</td><td>PT</td></tr></table>

<table><tr><td></td><td>Zusätzlich wird geprüft, ob die Ausführung ohne Fehlermeldung beendet wird.</td><td></td><td></td></tr><tr><td>II_ESN_03</td><td>Prüfung, ob nach einem Aufruf der Funktionalität zur Ausgabe der Seriennummern der Hashwert, der die Seriennummer2 repräsentiert, korrekt ist.Zusätzlich wird geprüft, ob die Ausführung ohne Fehlermeldung beendet wird.</td><td>II</td><td>PT</td></tr><tr><td>II_ESN_04</td><td>Prüfung, ob die Fehlermeldung ErrorExportSerialNumbers-Failed ausgelöst wird, wenn die Funktionalität zur Ausgabe der Seriennummern die zu exportierende Seriennummer2nicht ausgeben kann.</td><td>II</td><td>NT</td></tr></table>

Tabelle 67: Testfälle für die Einbindungsschnittstelle – Ausgabe der Seriennummern

## 6.3.1.24 Prüfungen zum aktuellen Stand der Signaturzähler (II_CSC)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_CSC_01</td><td>Prüfung, ob die Funktionalität zur Ausgabe des aktuellen Stands des Signaturzählers den aktuellen Stand der Signaturzähler ausgibt. Zusätzlich erfolgen Prüfungen, ob die Ausführung ohne Fehlermeldung beendet wird und ob das richtige Format für den Rückgabeparameter verwendet wird.</td><td>II</td><td>PT</td></tr><tr><td>II_CSC_02</td><td>Prüfung, ob die Funktionalität zur Ausgabe des aktuellen Stands des Signaturzählers die Fehlermeldung ErrorGetCurrentSignatureCounterFailed ausgibt, wenn der aktuelle Stand des Signaturzählers nicht festgestellt werden kann.</td><td>II</td><td>NT</td></tr></table>

$ ^{2} $  Der Begriff Seriennummer bezeichnet in diesem Zusammenhang den Hashwert über den öffentlichen Schlüssel, der zur Verifikation von Log-Nachrichten notwendig ist.

<!-- page: 73 -->

Tabelle 68: Testfälle für die Einbindungsschnittstelle – Ausgabe des aktuellen Stands des Signaturzählers

6.3.1.25 Wiederherstellung durch ein Backup (II_RFB)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_RFB_01</td><td>Prüfung, ob nach einem Aufruf der Funktionalität zur Wiedereinspielung von Backups von Log-Nachrichten die Daten aus dem übergebenen TAR-Container nach den vorgegebenen Regeln wiederhergestellt werden.Der TAR-Container enthält keine Log-Nachrichten, zu denen bereits Log-Nachrichten mit gleichem Dateinamen im Speichermedium gespeichert sind.Der TAR-Container enthält keine Zertifikate, zu denen bereits Zertifikate mit gleichem Dateinamen in der TSE verwaltet werden.Zusätzlich wird geprüft, ob die Ausführung ohne Fehlermeldung beendet wird.</td><td>II_RESTOREBACKUP</td><td>PT</td></tr><tr><td>II_RFB_02</td><td>Prüfung, ob nach einem Aufruf der Funktionalität zur Wiedereinspielung von Backups von Log-Nachrichten die Daten aus dem übergebenen TAR-Container nach den vorgegebenen Regeln wiederhergestellt werden.Der TAR-Container enthält Log-Nachrichten, zu denen bereits Log-Nachrichten mit gleichem Dateinamen im Speichermedium gespeichert sind.Das Backup enthält Zertifikate, zu denen bereits Zertifikate mit gleichem Dateinamen in der TSE verwaltet werden.Zusätzlich wird geprüft, ob die Ausführung ohne Fehlermeldung beendet wird.</td><td>II_RESTOREBACKUP</td><td>PT</td></tr><tr><td>II_RFB_03</td><td>Prüfung, ob nach einem Aufruf der Funktionalität zur Wiedereinspielung von Backups von Log-Nachrichten bei einer fehlenden Verbindung von der Einbindungsschnittstelle zum Speichermedium eine gültige Fehlermeldung erfolgt.</td><td>II_RESTOREBACKUP STORAGE_REMOTE</td><td>NT</td></tr><tr><td>II_RFB_04</td><td>Prüfung, ob die Funktionalität zur Wiedereinspielung von Backups von Log-Nachrichten die Fehlermeldung ErrorRestoreFailed auslöst, wenn die übergebenen Log-Nachrichten nicht fehlerfrei gespeichert werden können.</td><td>II_RESTOREBACKUP</td><td>NT</td></tr><tr><td>II_RFB_05</td><td>Prüfung, ob die Funktionalität zur Wiedereinspielung von Backups von Log-Nachrichten die Fehlermeldung ErrorRes-toreFailed auslöst, wenn die übergebenen Zertifikate nicht fehlerfrei gespeichert werden können.</td><td>II_RESTOREBACKUP</td><td>NT</td></tr></table>

<!-- page: 74 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_RFB_06</td><td>Prüfung, ob die Funktionalität zur Wiedereinspielung von Backups von Log-Nachrichten bei Übergabe von Log-Nachrichten, die nicht von dieser TSE erstellt wurden, den Import der Log-Nachrichten ablehnt, die Fehlermeldung ErrorRestoreFailed auslöst und die Ausführung beendet.</td><td>II_RESTOREBACKUP</td><td></td></tr></table>

Tabelle 69: Testfälle für die Einbindungsschnittstelle – Wiedereinspielung von Backups von Log-Nachrichten

# 6.3.1.26 Lesen der letzten Log-Nachricht (II_GLL)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_GLL_01</td><td>Prüfung, ob die Funktionalität zur Ausgabe der zuletzt erzeugten Log-Nachricht die zuletzt erstellte Log-Nachricht und einen korrekten Namen diese Log-Nachricht ausgibt. Zusätzlich erfolgt eine Prüfung, ob die Ausführung ohne Fehlermeldung beendet wird.Das Sicherheitsmodul der Technischen Sicherheitseinrichtung kann Daten des Vorgangs bei Aktualisierungen einer Transaktion nicht aggregieren.</td><td>II SM_NOAGG</td><td>PT</td></tr><tr><td>II_GLL_02</td><td>Prüfung, ob die Funktionalität zur Ausgabe der zuletzt erzeugten Log-Nachricht die zuletzt erstellte Log-Nachricht und einen korrekten Namen diese Log-Nachricht ausgibt. Zusätzlich erfolgt eine Prüfung, ob die Ausführung ohne Fehlermeldung beendet wird.Das Sicherheitsmodul der Technischen Sicherheitseinrichtung kann Daten des Vorgangs bei Aktualisierungen einer Transaktion aggregieren.</td><td>II SM_AGG</td><td>PT</td></tr><tr><td>II_GLL_03</td><td>Prüfung, ob die Funktionalität zur Ausgabe der zuletzt erzeugten Log-Nachricht die Fehlermeldung ErrorReadingLog-Message auslöst, wenn die zuletzt erstellte Log-Nachricht nicht ausgegeben werden kann.</td><td>II</td><td>NT</td></tr></table>

Tabelle 70: Testfälle für die Einbindungsschnittstelle – Ausgabe der zuletzt erzeugten Log-Nachricht

<!-- page: 75 -->

6.3.1.27 Registrieren von Aufzeichnungssystemen (II_REC)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_REC_01</td><td>Prüfung, ob es nach Ausführung der Funktionalität zur Registrierung von Aufzeichnungssystemen möglich ist, die Funktionalitäten für das Starten, für die Aktualisierung und für die Beendigung von Transaktion mit einer speziellen Seriennummer eines Aufzeichnungssystems auszuführen. Zusätzlich erfolgt eine Prüfung der erstellten Log-Nachricht und, ob die Ausführung ohne Fehlermeldung beendet wird.</td><td>II</td><td>PT</td></tr><tr><td>II_REC_02</td><td>Prüfung, ob die Funktionalität zur Registrierung von Aufzeichnungssystemen alle zugelassenen Zeichen als Seriennummer eines Aufzeichnungssystems akzeptiert. Zusätzlich erfolgt eine Prüfung der erstellten Log-Nachricht und, ob die Ausführung ohne Fehlermeldung beendet wird</td><td>II</td><td>PT</td></tr><tr><td>II_REC_03</td><td>Prüfung, ob die Funktionalität zur Registrierung von Aufzeichnungssystemen beendet wird und die Fehlermeldung ErrorClientLimitReached ausgelöst wird, wenn die maximale Anzahl an Aufzeichnungssystemen bereits registriert ist.</td><td>LIMITED_CLI-ENTS_TRACKED</td><td>NT</td></tr><tr><td>II_REC_04</td><td>Prüfung, ob die Funktionalität zur Registrierung von Aufzeichnungssystemen beendet wird und die FehlermeldungErrorInvalidClientIdCharacter ausgelöst wird, wenn die übergebene Seriennummer eines Aufzeichnungssystems ungültige Zeichen enthält.</td><td>II</td><td>NT</td></tr><tr><td>II_REC_05</td><td>Prüfung, ob die Funktionalität zur Registrierung von Aufzeichnungssystemen beendet wird und die Fehlermeldung ErrorClientAlreadyRegistered ausgelöst wird, wenn die übergebene Seriennummer eines Aufzeichnungssystems bereits registriert ist.</td><td>II</td><td>NT</td></tr><tr><td>II_REC_06</td><td>Prüfung, ob die Funktionalität zur Registrierung von Aufzeichnungssystemen beendet wird und die FehlermeldungErrorRegisterClientFailed ausgelöst wird, wenn das Aufzeichnungssystem nicht registriert werden kann.</td><td>II</td><td>NT</td></tr></table>

Tabelle 71: Testfälle für die Einbindungsschnittstelle – Registrieren von Aufzeichnungssystemen

<!-- page: 76 -->

6.3.1.28 Deregistrieren von Aufzeichnungssystemen (II_DRC)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_DRC_01</td><td>Prüfung, ob die Funktionalität zur Deregistrierung von Aufzeichnungssystemen es verhindert die Funktionalitäten für das Starten, für die Aktualisierung und zum Beenden von Transaktionen mit einer speziellen Seriennummer eines Aufzeichnungssystems erfolgreich auszuführen. Zusätzlich erfolgt eine Prüfung der erstellten Log-Nachricht und, ob die Ausführung ohne Fehlermeldung beendet wird.</td><td>II</td><td>PT</td></tr><tr><td>II_DRC_02</td><td>Prüfung, ob die Funktionalität zur Deregistrierung von Aufzeichnungssystemen beendet wird und die Fehlermeldung ErrorClientNotRegistered ausgelöst wird, wenn die übergebene Seriennummer eines Aufzeichnungssystems nicht registriert ist.</td><td>II</td><td>NT</td></tr><tr><td>II_DRC_03</td><td>Prüfung, ob die Funktionalität zur Deregistrierung von Aufzeichnungssystemen beendet wird und die Fehlermeldug ErrorDeregisterClientFailed ausgelöst wird, wenn die erfolgreiche Ausführung der Funktionalitäten für das Starten, für die Aktualisierung und zum Beenden von Transaktion mit der übergebenen Seriennummer eines Aufzeichnungssystems nicht verhindert werden kann.</td><td>II</td><td>NT</td></tr></table>

Tabelle 72: Testfälle für die Einbindungsschnittstelle – Deregistrierung von Aufzeichnungssystemen

<!-- page: 77 -->

## 6.3.1.29 Starten einer Transaktion (II_STA)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_STA_01</td><td>Prüfung, ob die Funktionalität für das Starten einer Transaktion die folgenden Aktionen durchführt:Abfragen der Log-Nachricht-Teile vom SicherheitsmodulSpeichern der Log-Nachricht-Teile im SpeichermediumRückgabe der folgenden Daten:TransaktionsnummerZeitpunkt der SignaturerstellungHashwert über den öffentlichen Schlüssel des Schlüsselpaares, das für die Prüfwerterzeugung in Transaktions-Log-Nachrichten verwendet wirdSignaturzählerPrüfwert.Der Test übergibt beim Aufruf der Funktiondie Seriennummer des Aufzeichnungssystems,die Daten des Vorgangs unddie Art des Vorgangs.Zusätzlich erfolgt eine Prüfung der erstellten Log-Nachricht und, ob die Ausführung ohne Fehlermeldung beendet wird.</td><td>II</td><td>PT</td></tr><tr><td>II_STA_02</td><td>Prüfung, ob die Funktionalität für das Starten einer Transaktion bis zu 100 Zeichen für die Art des Vorgangs akzeptiert. Zusätzlich erfolgt eine Prüfung der erstellten Log-Nachricht und, ob die Ausführung ohne Fehlermeldung beendet wird.</td><td>I</td><td>PT</td></tr><tr><td>II_STA_03</td><td>Prüfung, ob die Funktionalität für das Starten einer Transaktion beendet wird und die Fehlermeldung ErrorLimitOfSimultaneousOpenTransactionsReached ausgelöst wird, wenn die Anzahl der offene Transaktionen, die im Sicherheitsmodul verwaltet werden, der maximalen Anzahl von Transaktionen entspricht, die im ICS angegeben wird.</td><td>II</td><td>NT</td></tr><tr><td>II_STA_04</td><td>Prüfung, ob die Funktionalität für das Starten einer Transaktion überprüft, ob die übergebene Seriennummer des Aufzeichnungssystems registriert ist, damit diese für die Aufzeichnung von Transaktionen verwendet werden kann. Die übergebene Seriennummer des Aufzeichnungssystems wurde zuvor noch nie registriert.</td><td>II</td><td>NT</td></tr></table>

Tabelle 73: Testfälle für die Einbindungsschnittstelle – Starten einer Transaktion

<!-- page: 78 -->

6.3.1.30 Aktualisierung einer Transaktion (II_UPD)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_UPD_01</td><td>Prüfung, ob die Funktionalität für die Aktualisierung einer Transaktion für eine Aktualisierung mit Absicherungsschritt die folgenden Aktionen durchführt:Abfragen der Log-Nachricht-Teile vom SicherheitsmodulSpeichern der Log-Nachricht-Teile im SpeichermediumRückgabe der folgenden DatenZeitpunkt der AktualisierungPrüfwertSignaturzählerDer Test übergibt beim Funktionsaufruf dieSeriennummer des Aufzeichnungssystems,Transaktionsnummer,Art des Vorgangs undDaten des Vorgangs.Zusätzlich erfolgt eine Prüfung der erstellten Log-Nachricht und, ob die Ausführung ohne Fehlermeldung beendet wird.</td><td>SM_NOAGG</td><td>PT</td></tr><tr><td>II_UPD_02</td><td>Prüfung, ob die Funktionalität für die Aktualisierung einer Transaktion bei einer Aktualisierung ohne Absicherungsschritt keine Werte fürden Zeitpunkt der Aktualisierungden Signaturzähler undden Prüfwert zurückgibt.Zusätzlich erfolgt eine Prüfung, ob die Ausführung ohne Fehlermeldung beendet wird.Der Test übergibt beim Funktionsaufruf die Seriennummer des Aufzeichnungssystems, die Transaktionsnummer, die Art des Vorgangs und die Daten des Vorgangs.</td><td>SM_AGG</td><td>PT</td></tr><tr><td>II_UPD_03</td><td>Prüfung, ob der Parameter forceSignature von der Funktionalität für die Aktualisierung einer Transaktion ignoriert wird, wenn Aktualisierungen (Updates) direkt signiert und nicht aggregiert werden.</td><td>SM_NOAGGII</td><td>PT</td></tr><tr><td>II_UPD_04</td><td>Prüfung, ob die Funktionalität für die Aktualisierung einer Transaktion Aktualisierungen mit erzwungenen Absicherungsschritt ohne weitere Aggregation sichert. Zusätzlich werden die Rückgabeparameter und die erstellte Log-Nachricht auf Format und Inhalt geprüft.</td><td>SM_AGGII</td><td>PT</td></tr></table>

<!-- page: 79 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_UPD_05</td><td>Prüfung, ob die Funktionalität für die Aktualisierung einer Transaktion bis zu 100 Zeichen für die Art des Vorgangs akzeptiert.Zusätzlich erfolgt eine Prüfung der erstellten Log-Nachricht und, ob die Ausführung ohne Fehlermeldung beendet wird.</td><td>II</td><td>PT</td></tr><tr><td>II_UPD_06</td><td>Prüfung, ob die Funktionalität für die Aktualisierung einer Transaktion vorherige Aktualisierungen sichert, wenn eine Aktualisierung mit einer anderen Seriennummer des Aufzeichnungssystems erfolgt. Zusätzlich wird die erstellte Log-Nachricht auf Format und Inhalt geprüft.</td><td>SM_AGG</td><td>PT</td></tr><tr><td>II_UPD_07</td><td>Prüfung, ob die Funktionalität für die Aktualisierung einer Transaktion vorherige Aktualisierungen sichert, wenn eine Aktivalisierung mit einer anderen Art des Vorgangs erfolgt. Zusätzlich wird die erstellte Log-Nachricht auf Format und Inhalt geprüft.</td><td>SM_AGG</td><td>PT</td></tr></table>

<table><tr><td>II_UPD_08</td><td>Prüfung, ob die Funktionalität für die Aktualisierung einer Transaktion eine Aktualisierung einer Transaktion sichert, wenn nach längerer Zeit (MAX_PROTECTION_DELAY) keine weitere Aktualisierung vorgenommen wurde. Zusätzlich wird die erstellte Log-Nachricht auf Format und Inhalt geprüft.</td><td>SM_AGG</td><td>PT</td></tr><tr><td>II_UPD_09</td><td>Prüfung, ob die Funktionalität für die Aktualisierung einer Transaktion überprüft, ob die übergebene Seriennummer des Aufzeichnungssystems registriert ist, damit diese für die Aufzeichnung von Transaktionen verwendet werden kann. Die übergebene Seriennummer des Aufzeichnungssystems wurde zuvor noch nie registriert.</td><td>II</td><td>NT</td></tr><tr><td>II_UPD_10</td><td>Prüfung, ob die Fehlermeldung ErrorUpdateTransactionFailed ausgelöst wird, wenn die Funktionalität für die Aktualisierung einer Transaktion ohne direkte Erstellung einer Log-Nachricht fehlschlägt.</td><td>SM_AGG</td><td>NT</td></tr></table>

Tabelle 74: Testfälle für die Einbindungsschnittstelle – Aktualisieren einer Transaktion

<!-- page: 80 -->

# 6.3.1.31 Beenden einer Transaktion (II_FIN)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_FIN_01</td><td>Prüfung, ob die Funktionalität zum Beenden einer Transaktion die folgenden Aktionen durchführt:Abfragen der Log-Nachricht-Teile vom SicherheitsmodulSpeicherung der Log-Nachricht-Teile im SpeichermediumRückgabe der folgenden Daten:Information, dass keine Log-Nachricht für eine vorherige Aktualisierung erstellt wurdeZeitpunkt der BeendigungPrüfwertSignaturzählerKeine weiteren DatenDer Test übergibt beim Aufruf der Funktion dieSeriennummer des Aufzeichnungssystems,Transaktionsnummer,Daten des Vorgangs undArt des Vorgangs.Zusätzlich erfolgt eine Prüfung der erstellten Log-Nachricht für die Beendigung der Transaktion und, ob die Ausführung ohne Fehlermeldung beendet wird.</td><td>II</td><td>PT</td></tr></table>

<!-- page: 81 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_FIN_02</td><td>Prüfung, ob die Funktionalität zum Beenden einer Transaktion die folgenden Aktionen durchführt:Sicherung von vorherigen bisher ungesicherten Aktualisierungen der TransaktionAbfragen der Log-Nachricht-Teile vom SicherheitsmodulSpeicherung der Log-Nachricht-Teile im SpeichermediumRückgabe der folgenden Daten:Information, dass eine Log-Nachricht für eine vorherige Aktualisierung erstellt wurdeZeitpunkt der AktualisierungPrüfwert der Log-Nachricht für die AktualisierungSignaturzählerstand nach Erstellung der Log-Nachricht für die AktualisierungZeitpunkt der BeendigungPrüfwert der Log-Nachricht für die BeendigungSignaturzähler nach Erstellung der Log-Nachricht für die BeendigungDer Test übergibt beim Aufruf der Funktion dieSeriennummer des Aufzeichnungssystems,Transaktionsnummer,Daten des Vorgangs undArt des Vorgangs.Zusätzlich erfolgt eine Prüfung der erstellten Log-Nachrichten für die Aktualisierung und die Beendigung der Transaktion und, ob die Ausführung ohne Fehlermeldung beendet wird.</td><td>II SM_AGG</td><td>PT</td></tr><tr><td>II_FIN_03</td><td>Prüfung, ob die Funktionalität zum Beenden einer Transaktion bis zu 100 Zeichen für die Art des Vorgangs akzeptiert. Zusätzlich erfolgt eine Prüfung der erstellten Log-Nachricht und, ob die Ausführung ohne Fehlermeldung beendet wird.</td><td>II</td><td>PT</td></tr><tr><td>II_FIN_04</td><td>Prüfung, ob die Funktionalität zum Beenden einer Transaktion eine Fehlermeldung auslöst, wenn eine Transaktionsnummer übergeben wird, die noch nicht vergeben wurde.</td><td>II</td><td>NT</td></tr><tr><td>II_FIN_05</td><td>Prüfung, ob die Funktionalität zum Beenden einer Transaktion eine Fehlermeldung auslöst, wenn eine Transaktionsnummer Übergeben wird, die zu einer bereits beendeten Transaktion gehört.</td><td>II</td><td>NT</td></tr></table>

<!-- page: 82 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_FIN_06</td><td>Prüfung, ob die Funktionalität zum Beenden einer Transaktion überprüft, ob die übergebene Seriennummer des Aufzeichnungssystems registriert ist, und somit für die Aufzeichnung von Transaktionen verwendet werden kann. Die übergebene Seriennummer des Aufzeichnungssystems wurde zuvor noch nie registriert.</td><td>II</td><td>NT</td></tr></table>

Tabelle 75: Testfälle für die Einbindungsschnittstelle – Beenden einer Transaktion

6.3.1.32 Export von Transaktions-Log-Nachrichten (II_EXF)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_EXF_01</td><td>Prüfung, ob die Funktionalität zum gefilterten Export von Transaktions-Log-Nachrichten bei einem Aufruf mit dem Eingabeparameter transactionNumber die folgende Aktion durchführt:Export von Log-Nachrichten, für die übergebene Transaktionsnummer.In dem Intervall von der Log-Nachricht für den Start der Transaktion und der Log-Nachricht für die Beendigung der Transaktion sind ausschließlich Transaktions-Log-Nachrichten enthalten.</td><td>II_EXPORTFIL-TERED</td><td>PT</td></tr><tr><td>II_EXF_02</td><td>Prüfung, ob die Funktionalität zum gefilterten Export von Transaktions-Log-Nachrichten bei einem Aufruf mit dem Eingabeparameter transactionNumber die folgende Aktion durchführt:Export von Log-Nachrichten für die übergebene Transaktionsnummer.In dem Intervall von der Log-Nachricht für den Start der Transaktion und der Log-Nachricht für die Beendigung der Transaktion sind auch System-Log-Nachrichten und Audit-Log-Nachrichten enthalten.</td><td>II_EXPORTFILTERED</td><td>PT</td></tr><tr><td>II_EXF_03</td><td>Der Test betrachtet einen Aufruf der Funktionalität zum gefilterten Export von Transaktions-Log-Nachrichten mit dem Eingabeparameter transactionNumber.Es wird geprüft, ob die Fehlermeldung ErrorTransaction-NumberNotFound ausgelöst wird, wenn im Speichermedium keine Log-Nachrichten für die Transaktionsnummer gefunden werden.</td><td>II_EXPORTFILTERED</td><td>NT</td></tr></table>

<!-- page: 83 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_EXF_04</td><td>Prüfung, ob die Funktionalität zum gefilterten Export von Transaktions-Log-Nachrichten bei einem Aufruf mit den Eingabeparametern transactionNumber und clientId die folgende Aktion durchführt:Export von Log-Nachrichten für die Transaktionsnummer und Client-ID.In dem Intervall von der Log-Nachricht für den Start der Transaktion und der Log-Nachricht für die Beendigung der Transaktion sind ausschließlich Transaktions-Log-Nachrichten enthalten.</td><td>II_EXPORTFILTERED</td><td>PT</td></tr><tr><td>II_EXF_05</td><td>Prüfung, ob die Funktionalität zum gefilterten Export von Transaktions-Log-Nachrichten bei einem Aufruf mit den Eingabeparametern transactionNumber und clientId die folgende Aktion durchführt:Export von Log-Nachrichten für die übergebene Transaktionsnummer und Client-ID.In dem Intervall von der Log-Nachricht für den Start der Transaktion und der Log-Nachricht für die Beendigung der Transaktion sind auch System-Log-Nachrichten und Audit-Log-Nachrichten enthalten.</td><td>II_EXPORTFILTERED</td><td>PT</td></tr><tr><td>II_EXF_06</td><td>Der Test betrachtet einen Aufruf der Funktionalität zum gefilterten Export von Transaktions-Log-Nachrichten mit den Eingabeparametern transactionNumber und clientId.Es wird geprüft, ob die Funktion die Fehlermeldung Error-TransactionNumberNotFound auslöst, wenn keine Log-Nachrichten für die Transaktionsnummer gefunden werden.</td><td>II_EXPORTFILTERED</td><td>NT</td></tr><tr><td>II_EXF_07</td><td>Der Test betrachtet einen Aufruf der Funktionalität zum gefilterten Export von Transaktions-Log-Nachrichten mit den Eingabeparametern transactionNumber und clientId.Es wird geprüft, ob die Funktion die Fehlermeldung ErrorClientIdNotFound auslöst, wenn keine Log-Nachrichten für die Client-ID gefunden werden.</td><td>II_EXPORTFILTERED</td><td>NT</td></tr></table>

<!-- page: 84 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_EXF_08</td><td>Der Test betrachtet einen Aufruf der Funktionalität zum gefilterten Export von Transaktions-Log-Nachrichten mit den EingabeparameternfirstTransactionNumberlastTransactionNumber undmaximumNumberRecords mit dem Wert 0.Es wird geprüft, ob die Funktion nur Log-Nachrichten exportiert, die im Intervall von firstTransactionNumber undlastTransactionNumber liegen.In dem Intervall sind ausschließlich Transaktions-Log-Nachrichten enthalten.</td><td>II_EXPORTFILTERED</td><td>PT</td></tr><tr><td>II_EXF_09</td><td>Der Test betrachtet einen Aufruf der Funktionalität zum gefilterten Export von Transaktions-Log-Nachrichten mit den EingabeparameternfirstTransactionNumberlastTransactionNumber undmaximumNumberRecords mit dem Wert 0.Es wird geprüft, ob die Funktion nur Log-Nachrichten exportiert, die im Intervall von firstTransactionNumber undlastTransactionNumber liegen.In dem Intervall sind neben den Transaktions-Log-Nachrichten zusätzlich System-Log-Nachrichten und Audit-Log-Nachrichten enthalten.</td><td>II_EXPORTFILTERED</td><td>PT</td></tr><tr><td>II_EXF_10</td><td>Der Test betrachtet einen Aufruf der Funktionalität zum gefilterten Export von Transaktions-Log-Nachrichten mit den EingabeparameternfirstTransactionNumberlastTransactionNumberclientId undmaximumNumberRecords mit dem Wert 0.Es wird geprüft, ob die Funktion nur Log-Nachrichten exportiert, die im Intervall von firstTransactionNumber und lastTransactionNumber liegen. In Bezug auf exportierte Transaktions-Log-Nachrichten wird zusätzlich geprüft, ob diese zu der übergebenenclientIdkorrespondieren.In dem Intervall sind ausschließlichTransaktions-Log-Nachrichten enthalten.</td><td>II_EXPORTFILTERED</td><td>PT</td></tr></table>

<!-- page: 85 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_EXF_11</td><td>Der Test betrachtet einen Aufruf der Funktionalität zum gefilterten Export von Transaktions-Log-Nachrichten mit den EingabeparameternfirstTransactionNumberlastTransactionNumberclientId undmaximumNumberRecords mit dem Wert 0.Es wird geprüft, ob die Funktion nur Log-Nachrichten exportiert, die im Intervall von firstTransactionNumber und lastTransactionNumber liegen. In Bezug auf exportierte Transaktions-Log-Nachrichten wird zusätzlich geprüft, ob diese zu der übergebenenclientIdkorrespondieren.In dem Intervall sind neben Transaktions-Log-Nachrichten zusätzlich System-Log-Nachrichten und Audit-Log-Nachrichten enthalten.</td><td>II_EXPORTFILTERED</td><td>PT</td></tr><tr><td>II_EXF_12</td><td>Der Test betrachtet einen Aufruf der Funktionalität zum gefilterten Export von Transaktions-Log-Nachrichten mit den EingabeparameternfirstTransactionNumberlastTransactionNumber undmaximumNumberRecords mit dem Wert 0.Es wird geprüft, ob die Fehlermeldung ErrorTransaction-NumberNotFound ausgelöst wird, wenn keine Log-Nachricht gefunden wird, die im Intervall aus firstTransaction-Number und lastTransactionNumber enthalten ist.</td><td>II_EXPORTFILTERED</td><td>NT</td></tr><tr><td>II_EXF_13</td><td>Der Test betrachtet einen Aufruf der Funktionalität zum gefilterten Export von Transaktions-Log-Nachrichten mit den EingabeparameternfirstTransactionNumberlastTransactionNumberclientId undmaximumNumberRecords mit dem Wert 0.Es wird geprüft, ob die Fehlermeldung ErrorClientIdNot-Found ausgelöst wird, wenn keine Log-Nachricht zu der übergebenen Client-ID gefunden wird, die im Intervall aus firstTransactionNumber und lastTransactionNumber enthalten ist.</td><td>II_EXPORTFILTERED</td><td>NT</td></tr></table>

<!-- page: 86 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_EXF_14</td><td>Der Test betrachtet einen Aufruf der Funktionalität zum gefilterten Export von Transaktions-Log-Nachrichten mit den EingabeparameternfirstTransactionNumberlastTransactionNumbermaximumNumberRecords mit einem Wert größer 0.Die Anzahl der angeforderten Log-Nachrichten ist kleiner als der Wert von maximumNumberRecords.Es wird geprüft, ob die Funktion Log-Nachrichten exportiert, die in dem Intervall von firstTransactionNumber und lastTransactionNumber liegen.</td><td>II_EXPORTFILTERED</td><td>PT</td></tr><tr><td>II_EXF_15</td><td>Der Test betrachtet einen Aufruf der Funktionalität zum gefilterten Export von Transaktions-Log-Nachrichten mit den EingabeparameternfirstTransactionNumberlastTransactionNumberrecords mit einem Wert größer 0.Die Anzahl der angeforderten Log-Nachrichten ist gleich dem Wert von maximumNumberRecords.Es wird geprüft, ob die Funktion Log-Nachrichten exportiert, die in dem Intervall von firstTransactionNumber und lastTransactionNumber liegen.</td><td>II_EXPORTFILTERED</td><td>PT</td></tr><tr><td>II_EXF_16</td><td>Der Test betrachtet einen Aufruf der Funktionalität zum gefilterten Export von Transaktions-Log-Nachrichten mit Werten für die EingabeparameterfirstTransactionNumberlastTransactionNumbermaximumNumberRecords mit einem Wert größer 0.Es wird geprüft, ob die FehlermeldungErrorTooManyRecordsausgelöst wird, wenn die Anzahl der angeforderten Log-Nachrichten größer als der Wert von maximumNumberRecords ist.</td><td>II_EXPORTFILTERED</td><td>NT</td></tr></table>

<!-- page: 87 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_EXF_17</td><td>Der Test betrachtet einen Aufruf der Funktionalität zum gefilterten Export von Transaktions-Log-Nachrichten mit Werten für die Eingabeparameter:startDateendDate maximumNumberRecords mit dem Wert 0.Es wird geprüft, ob nur die Log-Nachrichten exportiert werden, die in dem Zeitraum zwischen startDate und endDate liegen.In dem Zeitraum liegen ausschließlich Transaktions-Log-Nachrichten.</td><td>II_EXPORTFILTERED</td><td>PT</td></tr><tr><td>II_EXF_18</td><td>Der Test betrachtet einen Aufruf der Funktionalität zum gefilterten Export von Transaktions-Log-Nachrichten mit Werten für die EingabeparameterstartDateendDate maximumNumberRecords mit dem Wert 0.Es wird geprüft, ob nur die Log-Nachrichten exportiert werden, die in dem Zeitraum zwischen startDate und endDate liegen.In dem Zeitraum liegen zusätzlich zu Transaktions-Log-Nachrichten auch System-Log-Nachrichten und Audit-Log-Nachrichten.</td><td>II_EXPORTFILTERED</td><td>PT</td></tr><tr><td>II_EXF_19</td><td>Der Test betrachtet einen Aufruf der Funktionalität zum gefilterten Export von Transaktions-Log-Nachrichten mit Werten für die EingabeparameterstartDateendDateclientIdmaximumNumberRecords mit dem Wert 0.Es wird geprüft, ob nur die Log-Nachrichten exportiert werden, die in dem Zeitraum zwischen startDate und endDate liegen. Für exportierte Transaktions-Log-Nachrichten wird zusätzlich geprüft, ob diese zu der übergebenen clientId korrespondieren.</td><td>II_EXPORTFILTERED</td><td>PT</td></tr></table>

<!-- page: 88 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_EXF_20</td><td>Der Test betrachtet einen Aufruf der Funktionalität zum gefilterten Export von Transaktions-Log-Nachrichten mit Werten für die EingabeparameterstartDate maximumNumberRecords mit dem Wert 0.Es wird geprüft, ob nur die Log-Nachrichten exportiert werden, die in dem Zeitraum zwischen startDate und dem aktuellsten Erstellungsdatum einer Log-Nachricht liegen.</td><td>II_EXPORTFILTERED</td><td>PT</td></tr><tr><td>II_EXF_21</td><td>Der Test betrachtet einen Aufruf der Funktionalität zum gefilterten Export von Transaktions-Log-Nachrichten mit Werten für die EingabeparameterstartDateclientIdmaximumNumberRecords mit dem Wert 0.Es wird geprüft, ob nur die Log-Nachrichten exportiert werden, die in dem Zeitraum zwischen startDate und dem aktuellsten Erstellungsdatum einer Log-Nachricht liegen. Für exportierte Transaktions-Log-Nachrichten wird zusätzlich geprüft, ob diese zu der übergebenen clientId korrespondieren.</td><td>II_EXPORTFILTERED</td><td>PT</td></tr><tr><td>II_EXF_22</td><td>Der Test betrachtet einen Aufruf der Funktionalität zum gefilterten Export von Transaktions-Log-Nachrichten mit Werten für die EingabeparameterendDate maximumNumberRecords mit dem Wert 0.Es wird geprüft, ob nur die Log-Nachrichten exportiert werden, die in dem Zeitraum zwischen dem ältesten Erstellungsdatum einer Log-Nachricht und endDate liegen.</td><td>II_EXPORTFILTERED</td><td>PT</td></tr></table>

<!-- page: 89 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_EXF_23</td><td>Der Test betrachtet einen Aufruf der Funktionalität zum gefilterten Export von Transaktions-Log-Nachrichten mit Werten für die EingabeparameterendDateclientIdmaximumNumberRecords mit dem Wert 0.Es wird geprüft, ob nur die Log-Nachrichten exportiert werden, die in dem Zeitraum zwischen dem ältesten Erstellungsdatum einer Log-Nachricht und endDate liegen. Für exportierte Transaktions-Log-Nachrichten wird zusätzlich geprüft, ob diese zu der übergebenen clientId korrespondieren.</td><td>II_EXPORTFILTERED</td><td>PT</td></tr><tr><td>II_EXF_24</td><td>Der Test betrachtet einen Aufruf der Funktionalität zum gefilterten Export von Transaktions-Log-Nachrichten mit Werten für die EingabeparameterstartDateendDate maximumNumberRecords mit einem Wert größer 0.Es wird geprüft, ob nur die Log-Nachrichten exportiert werden, die in dem Zeitraum zwischen startDate und endDate liegen. Die Anzahl der angeforderten Log-Nachrichten soll kleiner als der Wert für maximumNumberRecords sein.</td><td>II_EXPORTFILTERED</td><td>PT</td></tr><tr><td>II_EXF_25</td><td>Der Test betrachtet einen Aufruf der Funktionalität zum gefilterten Export von Transaktions-Log-Nachrichten mit Werten für die EingabeparameterstartDateendDate maximumNumberRecords mit einem Wert größer 0Es wird geprüft, ob nur die Log-Nachrichten exportiert werden, die in dem Zeitraum zwischen startDate und endDate liegen. Die Anzahl der angeforderten Log-Nachrichten soll gleich dem Wert für maximumNumberRecords sein.</td><td>II_EXPORTFILTERED</td><td>PT</td></tr></table>

<!-- page: 90 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_EXF_26</td><td>Der Test betrachtet einen Aufruf der Funktionalität zum gefilterten Export von Transaktions-Log-Nachrichten mit Werten für die Eingabeparameter:startDateendDate maximumNumberRecords mit dem Wert 0.Es wird geprüft, ob die Fehlermeldung ErrorNo-DataAvailable ausgelöst wird, wenn keine Log-Nachricht gefunden wird, die in dem Zeitraum zwischen startDate und endDate liegt.</td><td>II_EXPORTFILTERED</td><td>NT</td></tr><tr><td>II_EXF_27</td><td>Der Test betrachtet einen Aufruf der Funktionalität zum gefilterten Export von Transaktions-Log-Nachrichten mit Werten für die Eingabeparameter:startDateendDateclientIdmaximumNumberRecords mit dem Wert 0Es wird geprüft, ob die Fehlermeldung ErrorClientIdNot-Found ausgelöst wird, wenn keine Transaktions-Log-Nachricht zu der übergebenen clientId gefunden wird, die in dem Zeitraum zwischen startDate und endDate liegt.</td><td>II_EXPORTFILTERED</td><td>NT</td></tr><tr><td>II_EXF_28</td><td>Der Test betrachtet einen Aufruf der Funktionalität zum gefilterten Export von Transaktions-Log-Nachrichten mit Werten für die Eingabeparameter:startDate,endDate,maximumNumberRecords mit einem Wert größer 0.Es wird geprüft, ob die Fehlermeldung ErrorTooManyRecords ausgelöst wird, wenn die Anzahl der angeforderten Log-Nachrichten größer ist, als der Wert von maximum-NumberRecords.</td><td>II_EXPORTFILTERED</td><td>NT</td></tr></table>

<!-- page: 91 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_EXF_29</td><td>Der Test betrachtet einen Aufruf der Funktionalität zum gefilterten Export von Transaktions-Log-Nachrichten mit Werten für die Eingabeparameter:startDate,endDate,maximumNumberRecords mit dem Wert 0.Der Wert für startDate liegt zeitlich hinter dem Wert für endDate.Es wird geprüft, ob die Fehlermeldung ErrorParameterMismatch ausgelöst wird.</td><td>II_EXPORTFILTERED</td><td>NT</td></tr><tr><td>II_EXF_30</td><td>Der Test betrachtet einen Aufruf der Funktionalität zum gefilterten Export von Transaktions-Log-Nachrichten mit Werten für die Eingabeparameter:startDate,endDate,maximumNumberRecords.Der Wert für endDate enthält keinen gültigen Zeitpunkt.Es wird geprüft, ob die Fehlermeldung ErrorParameterMismatch ausgelöst wird.</td><td>II_EXPORTFILTERED</td><td>NT</td></tr><tr><td>II_EXF_31</td><td>Der Test betrachtet einen Aufruf der Funktionalität zum gefilterten Export von Transaktions-Log-Nachrichten mit Werten für die Eingabeparameter:startDate,endDate,maximumNumberRecords.Der Wert für startDate enthält keinen gültigen Zeitpunkt.Es wird geprüft, ob die Fehlermeldung ErrorParameterMismatch ausgelöst wird.</td><td>II_EXPORTFILTERED</td><td>NT</td></tr><tr><td>II_EXF_32</td><td>Der Test betrachtet einen Aufruf der Funktionalität zum gefilterten Export von Transaktions-Log-Nachrichten mit dem Wert 0 für den Eingabeparameter maximumNumberRecords.Es ist eine Transaktions-Log-Nachricht im Speichermedium enthalten.Es wird geprüft, ob alle Log-Nachrichten, die sich im Speichermedium befinden, exportiert werden.</td><td>II_EXPORTFILTERED</td><td>PT</td></tr></table>

<!-- page: 92 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_EXF_33</td><td>Der Test betrachtet einen Aufruf der Funktionalität zum gefilterten Export von Transaktions-Log-Nachrichten mit dem Wert 0 für den Eingabeparameter maximumNumberRecords.Es sindmehrere Transaktions-Log-Nachrichten im Speichermedium enthalten.Es wird geprüft, ob alle Log-Nachrichten, die sich im Speichermedium befinden, exportiert werden.</td><td>II_EXPORTFILTERED</td><td>PT</td></tr><tr><td>II_EXF_34</td><td>Der Test betrachtet einen Aufruf der Funktionalität zum gefilterten Export von Transaktions-Log-Nachrichten mit einem Wertgrößer 0 für den Eingabeparameter maximum-NumberRecords.Die Anzahl der angeforderten Log-Nachrichten ist kleiner als der Wert für maximumNumberRecords.Es wird geprüft, ob alle Log-Nachrichten, die sich im Speichermedium befinden, exportiert werden.</td><td>II_EXPORTFILTERED</td><td>PT</td></tr><tr><td>II_EXF_35</td><td>Der Test betrachtet einen Aufruf der Funktionalität zum gefilterten Export von Transaktions-Log-Nachrichten mit einem Wertgrößer 0 für den Eingabeparameter maximum-NumberRecords.Die Anzahl der angeforderten Log-Nachrichten ist gleich dem Wert für maximumNumberRecords.Es wird geprüft, ob alle Log-Nachrichten, die sich im Speichermedium befinden, exportiert werden.</td><td>II_EXPORTFILTERED</td><td>PT</td></tr><tr><td>II_EXF_36</td><td>Der Test betrachtet einen Aufruf der Funktionalität zum gefilterten Export von Transaktions-Log-Nachrichten mit einem Wertgrößer 0 für den Eingabeparameter maximum-NumberRecords.Es wird geprüft, ob die Fehlermeldung ErrorTooManyRecords ausgelöst wird, wenn die Anzahl der angeforderten Log-Nachrichten größer ist, als der Wert für maximum-NumberRecords.</td><td>II_EXPORTFILTERED</td><td>NT</td></tr><tr><td>II_EXF_37</td><td>Prüfung, ob die Funktionalität zum gefilterten Export von Transaktions-Log-Nachrichten eine Fehlermeldung ausgibt, wenn nur ein Parameter von firstTransactionNumber und lastTransactionNumber übergeben wird.</td><td>II_EXPORTFILTERED</td><td>NT</td></tr></table>

<!-- page: 93 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_EXF_38</td><td>Prüfung, ob die Funktionalität zum gefilterten Export von Transaktions-Log-Nachrichten einen korrekten Namen für den TAR-Container ausgibt. Zusätzlich erfolgt eine Prüfung, ob die Ausführung ohne Fehlermeldung beendet wird.</td><td>II_EXPORTFIL-TERED</td><td>PT</td></tr><tr><td>II_EXF_39</td><td>Prüfung, ob die Funktionalität zum gefilterten Export von Transaktions-Log-Nachrichten eine Fehlermeldung ausgibt, wenn zusätzlich zum Parameter transactionNumber auch startDate oder endDate übergeben werden.</td><td>II_EXPORTFIL-TERED</td><td>PT</td></tr><tr><td>II_EXF_40</td><td>Prüfung, ob die Funktionalität zum gefilterten Export von Transaktions-Log-Nachrichten eine Fehlermeldung ausgibt, wenn zusätzlich zu den Parametern firstTransactionNumber und lastTransactionNumber auch startDate oder endDate übergeben werden.</td><td>II_EXPORTFIL-TERED</td><td>PT</td></tr><tr><td>II_EXF_41</td><td>Prüfung, ob die Funktionalität zum gefilterten Export von Transaktions-Log-Nachrichten für einen gefilterten Export erfolgreich aufgerufen werden kann, wenn die Zeit nicht gestellt ist.</td><td>II_EXPORTFIL-TEREDII_UPDATETIMENO_CENTRAL_TIME</td><td>PT</td></tr><tr><td>II_EXF_42</td><td>Prüfung, ob die Funktionalität zum gefilterten Export von Transaktions-Log-Nachrichten für einen gefilterten Export erfolgreich aufgerufen werden kann, wenn die Verbindung zu einem Teil des Sicherheitsmoduls getrennt ist.</td><td>II_EXPORTFILTEREDSM_REMOTE_COMPONENTS</td><td>PT</td></tr><tr><td>II_EXF_43</td><td>Prüfung, ob die Funktionalität zum gefilterten Export von Transaktions-Log-Nachrichten für einen gefilterten Export erfolgreich aufgerufen werden kann, wenn das Sicherheitsmodul deaktiviert ist.</td><td>II_EXPORTFILTERED</td><td>PT</td></tr></table>

Tabelle 76: Testfälle für die Einbindungsschnittstelle – gefilterter Export von Transaktions-Log-Nachrichten

<!-- page: 94 -->

## 6.3.1.33 Abfrage der unterstützten Varianten für die Aktualisierung von Transaktionen (II_UTV)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_UTV_01</td><td>Prüfung, ob der Wert, den die Funktionalität zur Ausgabe der möglichen Varianten, wie Updates für Transaktionen durchgeführt werden können, zurückgibt, die unterstützten Varianten für die Aktualisierung von Transaktionen im Sicherheitsmodul repräsentiert.Die Prüfung des zurückgegebenen Wertes erfolgt gegen die angegebenen Varianten im ICS und das tatsächliche Verhalten der Funktionalität für die Aktualisierung der Transaktion.Zusätzlich wird geprüft, ob die Ausführung ohne Fehlermeldung beendet wird.</td><td>II</td><td>PT</td></tr><tr><td>II_UTV_01</td><td>Prüfung, ob die Funktionalität zur Ausgabe der möglichen Varianten, wie Updates für Transaktionen durchgeführt werden können, die Fehlermeldung ErrorGetSupportedUpdateVariantsFailed ausgibt, wenn die unterstützten Varianten für die Aktualisierung von Transaktionen im Sicherheitsmodul nicht festgestellt werden können.</td><td>II</td><td>NT</td></tr></table>

Tabelle 77: Testfälle für die Einbindungsschnittstelle – Ausgabe der möglichen Varianten, wie Updates für Transaktionen durchgeführt werden können

## 6.3.1.34 Abfrage der aktuellen Anzahl von Aufzeichnungssystemen der Technischen Sicherheitseinrichtung (II_CNC)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_CNC_01</td><td>Prüfung, ob der Wert, den die Funktionalität zur Ausgabe der Anzahl von Aufzeichnungssystemen zurückgibt, dem Wert für die aktuelle Anzahl von Aufzeichnungssystemen der TSE entspricht. Die Aufzeichnungssysteme sind hierbei aktuell an nicht beendeten Transaktionen beteiligt.Die TSE wird vonkeinemAufzeichnungssystem für die Protokollierung von Transaktionen verwendet.Zusätzlich wird geprüft, ob die Ausführung ohne Fehlermeldung beendet wird.</td><td>II_CURNOCLIENTS</td><td>PT</td></tr></table>

<!-- page: 95 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_CNC_02</td><td>Prüfung, ob der Wert, den die Funktionalität zur Ausgabe der Anzahl von Aufzeichnungssystemen zurückgibt, dem Wert für die aktuelle Anzahl von Aufzeichnungssystemen der TSE entspricht. Die Aufzeichnungssysteme sind hierbei aktuell an nicht beendeten Transaktionen beteiligt.Die TSE wird von einem Aufzeichnungssystem für die Protokollierung von Transaktionen verwendet.Zusätzlich wird geprüft, ob die Ausführung ohne Fehlermeldung beendet wird.</td><td>II_CURNOCLIENTS</td><td>PT</td></tr><tr><td>II_CNC_03</td><td>Prüfung, ob der Wert, den die Funktionalität zur Ausgabe der Anzahl von Aufzeichnungssystemen zurückgibt, dem Wert für die aktuelle Anzahl von Aufzeichnungssystemen der TSE entspricht. Die Aufzeichnungssysteme sind hierbei aktuell an nicht beendeten Transaktionen beteiligt.Die TSE wird von mehreren Aufzeichnungssystemen für die Protokollierung von Transaktionen genutzt. Die Anzahl von Aufzeichnungssystemen ist hierbei kleiner als die maximale Anzahl von Aufzeichnungssystemen, die im ICS angegeben wird.Zusätzlich wird geprüft, ob die Ausführung ohne Fehlermeldung beendet wird.</td><td>II_CURNOCLIENTS MULTI_CLIENT</td><td>PT</td></tr><tr><td>II_CNC_04</td><td>Prüfung, ob der Wert, den die Funktionalität zur Ausgabe der Anzahl von Aufzeichnungssystemen zurückgibt, dem Wert für die aktuelle Anzahl von Aufzeichnungssystemen der TSE entspricht. Die Aufzeichnungssysteme sind hierbei aktuell an nicht beendeten Transaktionen beteiligt.Die TSE wird von der maximalen Anzahl von Aufzeichnungssystemen, die im ICS angegeben wird, für die Protokollierung von Transaktionen verwendet. Zusätzlich wird geprüft, ob die Ausführung ohne Fehlermeldung beendet wird.</td><td>II_CURNOCLIENTS MULTI_CLIENT LIMITED_CLI-ENTS_TRACKED</td><td>PT</td></tr></table>

<!-- page: 96 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_CNC_05</td><td>Prüfung, ob die Funktionalität zur Ausgabe der Anzahl von Aufzeichnungssystemen, die aktuell an nicht beendeten Transaktionen beteiligt sind, die Fehlermeldung ErrorCurrentNumberOfClientsNotTracked ausgibt, wenn eine unbegrenzte Anzahl an Aufzeichnungssystemen unterstützt aber die aktuelle Anzahl der Aufzeichnungssysteme nicht nachgehalten wird.</td><td>II_CURNOCLIENTS MULTI_CLIENT UNLIMITED_CLI-ENTS _NOT_TRACKED</td><td>NT</td></tr><tr><td>II_CNC_06</td><td>Prüfung, ob die Funktionalität zur Ausgabe der Anzahl von Aufzeichnungssystemen, die aktuell an nicht beendeten Transaktionen beteiligt sind, die Fehlermeldung Error-GetCurrentNumberOfClientsFailed ausgibt, wenn der Wert für die aktuelle Anzahl von Aufzeichnungssystemen der TSE nicht festgestellt werden kann.</td><td>II_CURNOCLIENTS</td><td></td></tr></table>

Tabelle 78: Testfälle für die Einbindungsschnittstelle – Ausgabe der Anzahl von Aufzeichnungssystemen, die aktuell an nicht beendeten Transaktionen beteiligt sind

# 6.3.1.35 Abfrage der maximalen Anzahl von simultanen Aufzeichnungssystemen der Technischen Sicherheitseinrichtung (II_MNC)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_MNC_01</td><td>Prüfung, ob der Wert, den die Funktionalität zur Ausgabe der maximalen Anzahl von Aufzeichnungssystemen, die gleichzeitig Transaktionen protokollieren können, zurückgibt, dem Wert für die maximale Anzahl von simultanen Aufzeichnungssystemen entspricht, der im ICS angegeben wird.Zusätzlich wird geprüft, ob die Ausführung ohne Fehlermeldung beendet wird.</td><td>II_MAXNOCLIENTS</td><td>PT</td></tr><tr><td>II_MNC_02</td><td>Prüfung, ob die Funktionalität zur Ausgabe der maximalen Anzahl von Aufzeichnungssystemen, die gleichzeitig Transaktionen protokollieren können, die Fehlermeldung Error-GetMaxNumberOfClientsFailed ausgibt, wenn der Wert für die maximale Anzahl von simultanen Aufzeichnungssystemen nicht festgestellt werden kann.</td><td>II_MAXNOCLIENTS</td><td>PT</td></tr></table>

Tabelle 79: Testfälle für die Einbindungsschnittstelle – Ausgabe der maximalen Anzahl von Aufzeichnungssystemen, die gleichzeitig Transaktionen protokollieren können

<!-- page: 97 -->

6.3.1.36 Abfrage zu registrierten Aufzeichnungssystemen (II_GRC)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_GRC_01</td><td>Prüfung, ob die Funktionalität zur Ausgabe der aktuell registrierten Aufzeichnungssysteme die Seriennummern der aktuell registrierten Aufzeichnungssysteme imrichtigen Format ausgibt. Zusätzlich wird geprüft ob die Ausführung ohne Fehlermeldung beendet wird.</td><td>II_REGISTEREDCLI-ENTS</td><td>PT</td></tr><tr><td>II_GRC_02</td><td>Prüfung, ob die Funktionalität zur Ausgabe der aktuell registrierten Aufzeichnungssysteme die Seriennummern der aktuell registrierten Aufzeichnungssysteme ausgibt, wenn die maximale Anzahl an möglichen Aufzeichnungssystemen gleichzeitig registriert ist. Zusätzlich wird geprüft ob die Ausführung ohne Fehlermeldung beendet wird.</td><td>II_REGISTEREDCLI-ENTS</td><td>PT</td></tr><tr><td>II_GRC_03</td><td>Prüfung, ob die Funktionalität zur Ausgabe der aktuell registrierten Aufzeichnungssysteme die Seriennummern der aktuell registrierten Aufzeichnungssysteme ausgibt, wenn kein Aufzeichnungssystem registriert ist. Zusätzlich wird geprüft ob die Ausführung ohne Fehlermeldung beendet wird.</td><td>II_REGISTEREDCLI-ENTS</td><td>PT</td></tr><tr><td>II_GRC_04</td><td>Prüfung, ob die Funktionalität zur Ausgabe der aktuell registrierten Aufzeichnungssysteme die Seriennummern der aktuell registrierten Aufzeichnungssysteme ausgibt, wenn weniger als die maximale Anzahl an möglichen Aufzeichnungssystemen (mehr als 0) gleichzeitig registriert ist. Zusätzlich wird geprüft ob die Ausführung ohne Fehlermeldung beendet wird.</td><td>II_REGISTEREDCLI-ENTS</td><td>PT</td></tr><tr><td>II_GRC_05</td><td>Prüfung, ob die Funktionalität zur Ausgabe der aktuell registrierten Aufzeichnungssysteme die Fehlermeldung Error-GetRegisteredClientsFailed ausgibt, wenn die Seriennummern der aktuell registrierten Aufzeichnungssysteme nicht festgestellt werden können.</td><td>II_REGISTEREDCLI-ENTS</td><td>NT</td></tr></table>

Tabelle 80: Testfälle für die Einbindungsschnittstelle – Abfrage zu registrierten Aufzeichnungssystemen

<!-- page: 98 -->

6.3.1.37 Abfrage der aktuellen Anzahl von parallel geöffneten Transaktionen (II_CNT)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_CNT_01</td><td>Prüfung, ob der Wert, den die Funktionalität zur Ausgabe der Anzahl von offenen Transaktionen zurückgibt, der aktuellen Anzahl von parallel geöffneten Transaktionen entspricht, die im Sicherheitsmodul verwaltet werden.Zusätzlich erfolgt eine Prüfung, ob die Ausführung ohne Fehlermeldung beendet wird.Es wirdkeine Transaktionim Sicherheitsmodul verwaltet.</td><td>II_CURNOTRANSACTIONS</td><td>PT</td></tr><tr><td>II_CNT_02</td><td>Prüfung, ob der Wert, den die Funktionalität zur Ausgabe der Anzahl von offenen Transaktionen zurückgibt, der aktuellen Anzahl von parallel geöffneten Transaktionen entspricht, die im Sicherheitsmodul verwaltet werden.Zusätzlich erfolgt eine Prüfung, ob die Ausführung ohne Fehlermeldung beendet wird.Es wirdeine offene Transaktionim Sicherheitsmodul verwaltet.</td><td>II_CURNOTRANSACTIONS</td><td>PT</td></tr><tr><td>II_CNT_03</td><td>Prüfung, ob der Wert, den die Funktionalität zur Ausgabe der Anzahl von offenen Transaktionen zurückgibt, der aktuellen Anzahl von parallel geöffneten Transaktionen entspricht, die im Sicherheitsmodul verwaltet werden.Zusätzlich erfolgt eine Prüfung, ob die Ausführung ohne Fehlermeldung beendet wird.Es werdenmehrereoffene Transaktionenim Sicherheitsmodul verwaltet. Die Anzahl der Transaktionen istkleiner als die maximale Anzahl von Transaktionen, die im ICS angegeben wird.</td><td>II_CURNOTRANSACTIONSM_MULTI</td><td>PT</td></tr><tr><td>II_CNT_04</td><td>Prüfung, ob der Wert, den die Funktionalität zur Ausgabe der Anzahl von offenen Transaktionen zurückgibt, der aktuellen Anzahl von parallel geöffneten Transaktionen entspricht, die im Sicherheitsmodul verwaltet werden.Zusätzlich erfolgt eine Prüfung, ob die Ausführung ohne Fehlermeldung beendet wird.Die Anzahl der offene Transaktionen, die im Sicherheitsmodul verwaltet werden, entspricht dermaximalen Anzahl von Transaktionen, die im ICS angegeben wird.</td><td>II_CURNOTRANSACTIONSMMULTI</td><td>PT</td></tr></table>

<!-- page: 99 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_CNT_05</td><td>Prüfung, ob die Funktionalität zur Ausgabe der Anzahl von offenen Transaktionen die Fehlermeldung ErrorGetCurrent-NumberOfTransactionsFailed ausgibt, wenn die aktuelle Anzahl von parallel geöffneten Transaktionen, die im Sicherheitsmodul verwaltet werden, nicht festgestellt werden kann.</td><td>II_CURNOTRANSAC-TIONS</td><td>NT</td></tr></table>

Tabelle 81: Testfälle für die Einbindungsschnittstelle – Ausgabe der Anzahl von offenen Transaktionen

# 6.3.1.38 Abfrage der maximalen Anzahl von parallelen Transaktionen (II_MNT)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_MNT_01</td><td>Prüfung, ob der Wert, den die Funktionalität zur Ausgabe der maximalen Anzahl von offenen Transaktionen, die gleichzeitig von der Technischen Sicherheitseinrichtung verwaltet werden können, zurückgibt, dem Wert für die maximale Anzahl von parallelen Transaktionen entspricht, die im Sicherheitsmodul verwaltet werden können. Die Prüfung des zurückgegebenen Wertes erfolgt gegen den Wert, der im ICS angegeben wird.Zusätzlich erfolgt eine Prüfung, ob die Ausführung ohne Fehlermeldung beendet wird.</td><td>II_MAXNOT-RANSACTIONS</td><td>PT</td></tr><tr><td>II_MNT_02</td><td>Prüfung, ob die Funktionalität zur Ausgabe der maximalen Anzahl von offenen Transaktionen, die gleichzeitig von der Technischen Sicherheitseinrichtung verwaltet werden können, die Fehlermeldung ErrorGetMaxNumberTransactions-Failed ausgibt, wenn die maximalen Anzahl von parallel geöffneten Transaktionen, die im Sicherheitsmodul verwaltet werden, nicht festgestellt werden kann.</td><td>II_MAXNOT-RANSACTIONS</td><td>NT</td></tr></table>

Tabelle 82: Testfälle für die Einbindungsschnittstelle – Ausgabe der maximalen Anzahl von offenen Transaktionen, die gleichzeitig verwaltet werden können

# 6.3.1.39 Abfrage zum Stadium einer Transaktion (II_GTS)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_GTS_01</td><td>Prüfung, ob die Funktionalität zur Ausgabe des Stadiums in welchem sich eine Transaktion befindet den korrekten Zustand von Transaktionen ausgibt. Zusätzlich erfolgt eine Prüfung, ob die Ausführung ohne Fehlermeldung beendet wird.</td><td>II_TRANSACTIONS-TATE</td><td>PT</td></tr></table>

<!-- page: 100 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_GTS_02</td><td>Prüfung, ob die Funktionalität zur Ausgabe des Stadiums in welchem sich eine Transaktion befindet überprüft, ob eine Transaktion mit der übergebenen Transaktionsnummer existiert. Wenn keine Transaktion mit der übergebenen Transaktionsnummer verwaltet wird, muss die Funktion die Fehlermeldung ErrorTransactionNumberOfFound auslösen und die Funktion beenden.</td><td>II_TRANSACTIONS-TATE</td><td>NT</td></tr><tr><td>II_GTS_03</td><td>Prüfung, ob die Funktionalität zur Ausgabe des Stadiums in welchem sich eine Transaktion befindet die Fehlermeldung ErrorGetTransactionStateFailed ausgibt, wenn das Stadium der angefragten Transaktion nicht festgestellt werden kann.</td><td>II_TRANSACTIONS-TATE</td><td>NT</td></tr></table>

Tabelle 83: Testfälle für die Einbindungsschnittstelle – Ausgabe des Stadiums in welchem sich eine Transaktion befindet

# 6.3.1.40 Abfrage der Transaktionsnummern aller nicht beendeten Transaktionen (II_GOT)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_GOT_01</td><td>Prüfung, ob die Funktionalität zur Ausgabe der Transaktionsnummern aller nicht beendeten Transaktionen die Transaktionsnummern aller offenen Transaktionen im richtigen Format ausgibt. Zusätzlich wird geprüft ob die Ausführung ohne Fehlermeldung beendet wird.</td><td>II_OPENTRANSACTIONS</td><td>PT</td></tr><tr><td>II_GOT_02</td><td>Prüfung, ob die Funktionalität zur Ausgabe der Transaktionsnummern aller nicht beendeten Transaktionen die Transaktionsnummernen aller offenen Transaktionen ausgibt, wenn aktuell eine Transaktion offen ist. Zusätzlich wird geprüft ob die Ausführung ohne Fehlermeldung beendet wird.</td><td>II_OPENTRANSACTIONS</td><td>PT</td></tr><tr><td>II_GOT_03</td><td>Prüfung, ob die Funktionalität zur Ausgabe der Transaktionsnummern aller nicht beendeten Transaktionen die Transaktionsnummern aller offenen Transaktionen ausgibt, wenn die Anzahl der offenen Transaktionen der maximalen Anzahl der parallel geöffneten Transaktionen entspricht, die das Sicherheitsmodul verwalten kann. Zusätzlich wird geprüft ob die Ausführung ohne Fehlermeldung beendet wird.</td><td>II_OPENTRANSACTIONS</td><td>PT</td></tr></table>

<!-- page: 101 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_GOT_04</td><td>Prüfung, ob die Funktionalität zur Ausgabe der Transaktionsnummern aller nicht beendeten Transaktionen die Transaktionsnummern aller offenen Transaktionen ausgibt, wenn aktuell keine Transaktion offenen ist. Zusätzlich wird geprüft ob die Ausführung ohne Fehlermeldung beendet wird.</td><td>II_OPENTRANSACTIONS</td><td>PT</td></tr><tr><td>II_GOT_05</td><td>Prüfung, ob die Funktionalität zur Ausgabe der Transaktionsnummern aller nicht beendeten Transaktionen die Fehlermeldung ErrorGetOpenTransactionsFailed ausgibt, wenn die Transaktionsnummern aller offenen Transaktionen nicht festgestellt werden können.</td><td>II_OPENTRANSACTIONS</td><td>NT</td></tr></table>

Tabelle 84: Testfälle für die Einbindungsschnittstelle – Ausgabe der Transaktionsnummern aller nicht beendeten Transaktionen

# 6.3.1.41 Abfrage zum aktuellen Transaktionszählers (II_CTC)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_CTC_01</td><td>Prüfung, ob die Funktionalität zur Ausgabe des aktuellen Stands des Transaktionszählers eine korrekte Ausgabe liefert, wenn noch keine Transaktion gestartet wurde. Zusätzlich wird geprüft ob die Ausführung ohne Fehlermeldung beendet wird.</td><td>II</td><td>PT</td></tr><tr><td>II_CTC_02</td><td>Prüfung, ob die Funktionalität zur Ausgabe des aktuellen Stands des Transaktionszählers die Transaktionsnummer der zuletzt gestarteten Transaktion ausgibt, wenn schon mehrere Transaktionen gestartet wurden. Zusätzlich wird geprüft ob die Ausführung ohne Fehlermeldung beendet wird.</td><td>II</td><td>PT</td></tr><tr><td>II_CTC_03</td><td>Prüfung, ob die Funktionalität zur Ausgabe des aktuellen Stands des Transaktionszählers die Fehlermeldung Error-GetCurrentTransactionCounterFailed ausgibt, wenn die Transaktionsnummer der zuletzt gestarteten Transaktion nicht festgestellt werden kann.</td><td>II</td><td>NT</td></tr></table>

Tabelle 85: Testfälle für die Einbindungsschnittstelle – Ausgabe des aktuellen Stands des Transaktionszählers

<!-- page: 102 -->

6.3.1.42 Ausgabe der letzten Transaktions-Log-Nachricht (II_GLT)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_GLT_01</td><td>Prüfung, ob die Funktionalität zur Ausgabe der zuletzt erzeugten Transaktions-Log-Nachricht die zuletzt erstellte Transaktions-Log-Nachricht und einen korrekten Namen für diese Log-Nachricht ausgibt. Zusätzlich erfolgt eine Prüfung, ob die Ausführung ohne Fehlermeldung beendet wird.Es wirdkeine Transaktionsnummerübergeben.Das Sicherheitsmodul der Technischen Sicherheitseinrichtung kann Daten des Vorgangs bei Aktualisierungen einer Transaktionnicht aggregieren.</td><td>II_LASTTRANSLOGSM_NOAGG</td><td>PT</td></tr><tr><td>II_GLT_02</td><td>Prüfung, ob die Funktionalität zur Ausgabe der zuletzt erzeugten Transaktions-Log-Nachricht die zuletzt erstellte Transaktions-Log-Nachricht und einen korrekten Namen für diese Log-Nachricht ausgibt. Zusätzlich erfolgt eine Prüfung, ob die Ausführung ohne Fehlermeldung beendet wird.Es wirdkeine Transaktionsnummer übergeben.Das Sicherheitsmodul der Technischen Sicherheitseinrichtung kann Daten des Vorgangs bei Aktualisierungen einer Transaktionaggregieren.</td><td>II_LASTTRANSLOGSM_AGG</td><td>PT</td></tr><tr><td>II_GLT_03</td><td>Prüfung, ob die Funktionalität zur Ausgabe der zuletzt erzeugten Transaktions-Log-Nachricht die zuletzt erstellte Transaktions-Log-Nachricht und einen korrekten Namen für diese Log-Nachricht ausgibt. Zusätzlich erfolgt eine Prüfung, ob die Ausführung ohne Fehlermeldung beendet wird.Es wirdeineTransaktionsnummerübergeben.Das Sicherheitsmodul der Technischen Sicherheitseinrichtung kann Daten des Vorgangs bei Aktualisierungen einer Transaktionnicht aggregieren.</td><td>II_LASTTRANSLOGSM_NOAGG</td><td>PT</td></tr><tr><td>II_GLT_04</td><td>Prüfung, ob die Funktionalität zur Ausgabe der zuletzt erzeugten Transaktions-Log-Nachricht die zuletzt erstellte Transaktions-Log-Nachricht und einen korrekten Namen für diese Log-Nachricht ausgibt. Zusätzlich erfolgt eine Prüfung, ob die Ausführung ohne Fehlermeldung beendet wird.Es wirdeineTransaktionsnummerübergeben.Das Sicherheitsmodul der Technischen Sicherheitseinrichtung kann Daten des Vorgangs bei Aktualisierungen einer Transaktion aggregieren.</td><td>II_LASTTRANSLOGSM_AGG</td><td>PT</td></tr><tr><td>II_GLT_05</td><td>Prüfung, ob die Funktionalität zur Ausgabe der zuletzt erzeugten Transaktions-Log-Nachricht beendet wird und die FehlermeldungErrorNoLogMessageFoundausgibt, wenn für die übergebene Transaktionsnummer keine Log-Nachrichten vorliegen.</td><td>II_LASTTRANSLOG</td><td>NT</td></tr></table>

<!-- page: 103 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_GLT_06</td><td>Prüfung, ob die Funktionalität zur Ausgabe der zuletzt erzeugten Transaktions-Log-Nachricht beendet wird und die Fehlermeldung ErrorNoLogMessageFound ausgibt, wenn keine Transaktionsnummer übergeben wird und keine Log-Nachrichten vorliegen.</td><td>II_LASTTRANSLOG</td><td>NT</td></tr><tr><td>II_GLT_07</td><td>Prüfung, ob die Funktionalität zur Ausgabe der zuletzt erzeugten Transaktions-Log-Nachricht beendet wird under die Fehlermeldung ErrorReadingLogMessage ausgibt, wenn die zuletzt erzeugte Transaktions-Log-Nachricht nicht ausgegeben werden kann.</td><td>II_LASTTRANSLOG</td><td>NT</td></tr></table>

Tabelle 86: Testfälle für die Einbindungsschnittstelle – Ausgabe der zuletzt erzeugten Transaktions-Log-Nachricht

# 6.3.1.43 Sperren von Log-Nachrichten von Transaktionen (II_LTL)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_LTL_01</td><td>Prüfung, ob die Funktionalität zur Unterbindung der Aufzeichnung von Transaktionen das Ausführen der Funktionalitäten für das Starten, für die Aktualisierung und zum Beenden von Transaktion unterbindet Zusätzlich erfolgt eine Prüfung der erstellten Log-Nachricht und, ob die Ausführung ohne Fehlermeldung beendet wird.</td><td>II_LOCKTRANSLOG-GING</td><td>PT</td></tr><tr><td>II_LTL_02</td><td>Prüfung, ob die Funktionalität zur Unterbindung der Aufzeichnung von Transaktionen mit einem Fehler beendet wird, wenn offene, noch nicht verwaiste Transaktionen im Speicher liegen.</td><td>II_LOCKTRANSLOG-GING</td><td>NT</td></tr><tr><td>II_LTL_03</td><td>Prüfung, ob die Funktionalität zur Unterbindung der Aufzeichnung von Transaktionen beendet wird und die Fehlermeldung ErrorLockTransactionLoggingFailed ausgibt, wenn das Ausführen der Funktionalitäten für das Starten, für die Aktualisierung und zum Beenden von Transaktion nicht unterbunden werden kann.</td><td>II_LOCKTRANSLOG-GING</td><td>NT</td></tr></table>

Tabelle 87: Testfälle für die Einbindungsschnittstelle – Unterbindung der Aufzeichnung von Transaktionen

<!-- page: 104 -->

6.3.1.44 Entsperren von Log-Nachrichten von Transaktionen (II_UTL)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_UTL_01</td><td>Prüfung, ob die Funktionalität zur Ermöglichung der Aufzeichnung von Transaktionen nach einer vorherigen Unterbindung selbiger das Ausführen der Funktionalitäten für das Starten, für die Aktualisierung und zum Beenden von Transaktion ermöglicht. Zusätzlich erfolgt eine Prüfung der erstellten Log-Nachricht und, ob die Ausführung ohne Fehlermeldung beendet wird.</td><td>II_UNLOCK-TRANSLOGGING</td><td>PT</td></tr><tr><td>II_UTL_02</td><td>Prüfung, ob die Funktionalität zur Ermöglichung der Aufzeichnung von Transaktionen nach einer vorherigen Unterbindung selbiger mit einem Fehler beendet wird, wenn die Protokollierung von Transaktionen aktuell nicht gesperrt ist.</td><td>II_UNLOCK-TRANSLOGGING</td><td>NT</td></tr><tr><td>II_UTL_03</td><td>Prüfung, ob die Funktionalität zur Ermöglichung der Aufzeichnung von Transaktionen beendet wird und die Fehlermeldung ErrorUnlockTransactionLoggingFailed ausgibt, wenn das Ausführen der Funktionalitäten für das Starten, für die Aktualisierung und zum Beenden von Transaktion nicht ermöglicht werden kann.</td><td>II_UNLOCK-TRANSLOGGING</td><td>NT</td></tr></table>

Tabelle 88: Testfälle zum Entsperren von Log-Nachrichten von Transaktionen

6.3.1.45 Verwendung der Technischen Sicherheitseinrichtung durch mehrere Aufzeichnungssysteme (II_MCU)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_MCU_01</td><td>Prüfung, ob mehrere Aufzeichnungssysteme parallel jeweils eine Transaktion starten, einmalig mit Absicherungsschritt aktualisieren und beenden können.</td><td>MULTI_CLIENTSM_NOAGSM_MULTI</td><td>PT</td></tr><tr><td>II_MCU_02</td><td>Prüfung, ob mehrere Aufzeichnungssysteme parallel jeweils eine Transaktion starten, einmalig ohne Absicherungsschritt aktualisieren und beenden können.</td><td>MULTI_CLIENTSM_AGGSM_MULTI</td><td>PT</td></tr><tr><td>II_MCU_03</td><td>Prüfung, ob die maximale Anzahl von Aufzeichnungssystemen parallel jeweils eine Transaktion starten, einmalig mit Absicherungsschritt aktualisieren und beenden können.</td><td>MULTI_CLIENTSM_NOAGGSM_MULTI</td><td>PT</td></tr></table>

<!-- page: 105 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_MCU_04</td><td>Prüfung, ob die maximale Anzahl von Aufzeichnungssystemen jeweils eine Transaktion starten, einmalig ohne Absicherungsschritt aktualisieren und beenden können.</td><td>MULTI_CLIENTSM_AGGSM_MULTI</td><td>PT</td></tr><tr><td>II_MCU_05</td><td>Prüfung, ob und welche Verzögerungen und Probleme bei dem Betrieb der TSE mit mehreren Aufzeichnungssystemen auftreten und ob diese den dokumentierten Verzögerungen und Problemen entsprechen.</td><td>MULTI_CLIENTSM_MULTI</td><td>PT</td></tr></table>

Tabelle 89: Testfälle für die Einbindungsschnittstelle – Verwendung der Technischen Sicherheitseinrichtung durch mehrere Aufzeichnungssysteme

# 6.3.1.46 Allgemeine Fehlermeldungen (II_ERR)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_ERR_01_Template</td><td>Prüfung, ob die Funktionalitäten aus Tabelle 91 beendet werden und je die Fehlermeldung ErrorDevice-NotInitialized ausgeben, wenn die Technische Sicherheitseinrichtung nicht initialisiert wurde.Es werden Parameter in der Form übergeben, dass die Funktionalitäten bei einer initialisierten TSE ohne Fehlermeldung beendet werden würden.</td><td>Siehe Tabelle 91</td><td>PT</td></tr><tr><td>II_ERR_02_Template</td><td>Prüfung, ob die Funktionalitäten aus Tabelle 92 beendet werden und je die Fehlermeldung ErrorTime-NotSet ausgeben, wenn der folgende Zustand gilt: Nach der Inbetriebnahme der Technischen Sicherheitseinrichtung, wurde die Zeit innerhalb des Sicherheitsmoduls nicht aktualisiert.Es werden Parameter in der Form übergeben, dass die Funktionalitäten bei aktualisierter Zeit ohne Fehlermeldung beendet werden würden.</td><td>Siehe Tabelle 92</td><td>NT</td></tr><tr><td>II_ERR_03_Template</td><td>Prüfung, ob die Funktionalitäten aus Tabelle 92 beendet werden und je die Fehlermeldung ErrorTime-NotSet ausgeben, wenn der folgende Zustand gilt: Nach einer Phase der Stromlosigkeit für die Technische Sicherheitseinrichtung, wurde die Zeit innerhalb des Sicherheitsmoduls nicht aktualisiert.Es werden Parameter in der Form übergeben, dass die Funktionalitäten bei aktualisierter Zeit ohne Fehlermeldung beendet werden würden.</td><td>Siehe Tabelle 92</td><td>NT</td></tr></table>

<!-- page: 106 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_ERR_04_Template</td><td>Prüfung, ob die Funktionalitäten aus Tabelle 93 beendet werden nachdem die entsprechende Log-Nachricht abgelegt wurde und je die Fehlermeldung ErrorCertificateExpired ausgeben, wenn der folgende Zustand gilt: Das Zertifikat zu dem öffentlichen Schlüssel des Schlüsselpaares für die Prüfwerterzeugung in System-Log-Nachrichten ist abgelaufen. Es werden Parameter in der Form übergeben, dass die Funktionalitäten ohne Fehlermeldung beendet werden würden, wenn das Zertifikat zu dem öffentlichen Schlüssel des Schlüsselpaares für die Prüfwerterzeugung in System-Log-Nachrichten ist nicht abgelaufen wäre.</td><td>Siehe Tabelle 93</td><td>PT</td></tr><tr><td>II_ERR_05_Template</td><td>Prüfung, ob die Funktionalitäten aus Tabelle 94 beendet werden und je die Fehlermeldung Error-SecureElementDisabled ausgeben, wenn das Sicherheitsmodul der Technischen Sicherheitseinrichtung deaktiviert wurde.Es werden Parameter in der Form übergeben, dass die Funktionalitäten bei nicht deaktivierten Sicherheitsmodul ohne Fehlermeldung beendet werden würden.</td><td>Siehe Tabelle 94</td><td>NT</td></tr><tr><td>II_ERR_06_Template</td><td>Prüfung, ob die Funktionalitäten aus Tabelle 95 beendet werden und die Fehlermeldung ErrorParameterTooLong ausgeben, wenn beim Aufruf der Funktionalitäten die maximale Inputlänge überschritten wird.Es werden Parameter in der Form übergeben, dass die Funktionalitäten ohne Fehlermeldung beendet werden würden, wenn beim Aufruf der Funktionalitäten die maximale Inputlänge nicht überschritten wäre.Die maximale Inputlänge ist dem ICS zu entnehmen.</td><td>Siehe Tabelle 95</td><td></td></tr><tr><td>II_ERR_07_Template</td><td>Prüfung, ob die Funktionalitäten aus Tabelle 96 beendet werden und die Fehlermeldung ErrorParameter-Syntax ausgeben, wenn beim Aufruf der Funktionalitäten eine falsche Syntax für Parameter verwendet wird.Es werden Parameter in der Form übergeben, dass die Funktionalitäten ohne Fehlermeldung beendet werden würden, wenn beim Aufruf der Funktionalitäten keine falsche Syntax verwendet worden wäre.</td><td>Siehe Tabelle 96</td><td>NT</td></tr></table>

<!-- page: 107 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_ERR_08_Template</td><td>Prüfung, ob die Funktionalitäten aus Tabelle 97 beendet werden und je die Fehlermeldung ErrorSignatureCounterOverflow ausgeben, wenn der Signaturzähler seinen maximalen Wert erreicht hat und eine weitere Signatur erstellt werden soll.Es werden Parameter in der Form übergeben, dass die Funktionalitäten ohne Fehlermeldung beendet werden würden, wenn der Signaturzähler niedriger wäre.</td><td>Siehe Tabelle 97</td><td>NT</td></tr><tr><td>II_ERR_09_Template</td><td>Prüfung, ob die Funktionalitäten aus Tabelle 97 beendet werden und je die Fehlermeldung ErrorSignatureCounterExhausted ausgeben, wenn der Verdacht besteht, dass der physische Speicher des Signaturzählers nicht mehr fehlerfrei funktioniert und eine weitere Signatur erstellt werden soll.Es werden Parameter in der Form übergeben, dass die Funktionalitäten ohne Fehlermeldung beendet werden würden, wenn kein Verdacht bestehen würde, dass der physische Speicher des Signaturzählers nicht mehr fehlerfrei funktioniert.</td><td>Siehe Tabelle 97</td><td>NT</td></tr><tr><td>II_ERR_10_Template</td><td>Prüfung, ob die Fehlermeldung ErrorFunctionNot-Supported ausgelöst wird, wenn die nicht unterstützte Funktionalitäten aus Tabelle 98 aufgerufen wird.Es werden Parameter in der Form übergeben, dass die Funktionalitäten ohne Fehlermeldung beendet werden würden, wenn sieunterstützt werden würden.</td><td>Siehe Tabelle 98</td><td>NT</td></tr><tr><td>II_ERR_11_Template</td><td>Prüfung, ob die Funktionalitäten aus Tabelle 97 beendet werden und je die Fehlermeldung ErrorSigningEventDataFailed ausgeben, wenn die Funktionalität des Sicherheitsmoduls fehlschlägt, die die notwendigen Bestandteile der Log-Nachricht bestimmen soll. Es werden Parameter in der Form übergeben, dass die Funktionalitäten ohne Fehlermeldung beendet werden würden, wenn die Funktionalität des Sicherheitsmoduls nicht fehlschlagen würde, die die notwendigen Bestandteile der Log-Nachricht bestimmen soll.</td><td>Siehe Tabelle 97</td><td>NT</td></tr></table>

<!-- page: 108 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_ERR_12_Template</td><td>Prüfung, ob die Funktionalitäten aus Tabelle 97 beendet werden und je die Fehlermeldung ErrorRetrieveLogMessageFailed ausgeben, wenn die Antwort des Sicherheitsmoduls nicht empfangen wird.Es werden Parameter in der Form übergeben, dass die Funktionalitäten ohne Fehlermeldung beendet werden würden, wenn die Antwort des Sicherheitsmoduls empfangen worden wäre.</td><td>Siehe Tabelle 97</td><td>NT</td></tr><tr><td>II_ERR_13_Template</td><td>Prüfung, ob die Funktionalitäten aus Tabelle 97 beendet werden und je die Fehlermeldung ErrorStoringLogMessageFailed ausgeben, wenn eine Log-Nachricht nicht auf dem Speicher abgelegt werden kann.Es werden Parameter in der Form übergeben, dass die Funktionalitäten ohne Fehlermeldung beendet werden würden, wenn die Log-Nachricht auf dem Speicher abgelegt werden könnte.</td><td>Siehe Tabelle 97</td><td>NT</td></tr><tr><td>II_ERR_14_Template</td><td>Prüfung, ob die Funktionalitäten aus Tabelle 99 beendet werden und je die Fehlermeldung Error-SecureElementPartsDisconnected ausgeben, wenn logische oder physische Teile des Sicherheitsmoduls nicht mehr verbunden sind.Es werden Parameter in der Form übergeben, dass die Funktionalitäten ohne Fehlermeldung beendet werden würden, wenn alle logischen und physischen Teile des Sicherheitsmoduls verbunden wären.</td><td>Siehe Tabelle 99</td><td>NT</td></tr><tr><td>II_ERR_15_Template</td><td>Prüfung, ob die Funktionalitäten aus Tabelle 100 beendet werden und je die Fehlermeldung ErrorStorageMediumDisconnected ausgeben, wenn der fernverbundene Speicher nicht mehr verbunden ist.Es werden Parameter in der Form übergeben, dass die Funktionalitäten ohne Fehlermeldung beendet werden würden, wenn der fernverbundene Speicher verbunden wäre.</td><td>Siehe Tabelle 100</td><td>NT</td></tr></table>

<!-- page: 109 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_ERR_16_Template</td><td>Prüfung, ob die Funktionalitäten aus Tabelle 101 beendet werden und je die Fehlermeldung ErrorStorageMemoryFull ausgeben, wenn die aktuell nicht verwendete Speicherkapazität nicht ausreicht, um die abzulegenden Daten zu speichern.Es werden Parameter in der Form übergeben, dass die Funktionalitäten ohne Fehlermeldung beendet werden würden, wenn die aktuell nicht verwendete Speicherkapazität ausreichen würde, um die abzulegenden Daten zu speichern.</td><td>Siehe Tabelle 101</td><td>NT</td></tr><tr><td>II_ERR_17_Template</td><td>Prüfung, ob die Funktionalitäten aus Tabelle 102 beendet werden und je die Fehlermeldung ErrorStorageMemoryFull ausgeben, wenn die aktuell nicht verwendete Speicherkapazität nicht ausreicht, um die abzulegenden Daten zu speichern.Es werden Parameter in der Form übergeben, dass die Funktionalitäten ohne Fehlermeldung beendet werden würden, wenn die aktuell nicht verwendete Speicherkapazität ausreichen würde, um die abzulegenden Daten zu speichern.Es werden die Funktionalitäten getestet, bei denen die Fehlermeldung erst nach der regulären Ausführung der der Funktionalität ausgelöst wird.</td><td>Siehe Tabelle 102</td><td>NT</td></tr></table>

Tabelle 90: Testfälle für Allgemeine Fehlermeldungen von Funktionen

<table><tr><td>ID Suffix</td><td>Funktionalität...</td><td>Profile</td></tr><tr><td>_A</td><td>zum Erstellen oder Ändern der Beschreibung der TSE.</td><td>II</td></tr><tr><td>_B</td><td>zum Auslesen der Beschreibung der TSE.</td><td>II</td></tr><tr><td>_C</td><td>zur Auslösung eines Selbsttests.</td><td>II</td></tr><tr><td>_D</td><td>zur Installation von Updates für die TSE.</td><td>II_UPDATEDEVICE</td></tr><tr><td>_E</td><td>zur Außerbetriebnahme des Sicherheitsmoduls der TSE.</td><td>II</td></tr><tr><td>_F</td><td>zur Ausgabe der Gesamtkapazität des Speichermediums.</td><td>II_TOTALMEMORY</td></tr><tr><td>_G</td><td>zur Ausgabe der aktuell verwendeten Speicherkapazität.</td><td>II_USEDMEMORY</td></tr><tr><td>_H</td><td>zur Ausgabe der aktuell nicht verwendeten Speicherkapazität.</td><td>II_FREEMEMORY</td></tr><tr><td>_I</td><td>zur Ausgabe von Zustandsdaten der TSE.</td><td>II_DEVICEHEALTH</td></tr></table>

<!-- page: 110 -->

<table><tr><td>ID Suffix</td><td>Funktionalität...</td><td>Profile</td></tr><tr><td>_J</td><td>zur Ausgabe von Versionsinformationen über die TSE.</td><td>II_GETVERSIONS</td></tr><tr><td>_K</td><td>zur Ausgabe des Datums ab dem die Technische Sicherheitseinrichtung planmäßig nicht mehr zur Sicherung von Transaktionen verwendet werden kann.</td><td>II_ENDOFUSAGEDATE</td></tr><tr><td>_L</td><td>zur Aktualisierung der Zeit innerhalb des Sicherheitsmoduls.</td><td>II_UPDATETIME</td></tr><tr><td>_M</td><td>zur Ausgabe der Möglichkeit über die Schnittstelle die Zeit zu stellen.</td><td>II</td></tr><tr><td>_N</td><td>für den Export aller Log-Nachrichten, zur Verifikation benötigten Zertifikate und Zusatzdateien.</td><td>II</td></tr><tr><td>_O</td><td>zur Ausgabe der Zertifikate der Zertifikatskette.</td><td>II</td></tr><tr><td>_P</td><td>zum Löschen der Log-Nachrichten.</td><td>II_DELETELOGS</td></tr><tr><td>_Q</td><td>zur Ausgabe der Seriennummern.</td><td>II</td></tr><tr><td>_R</td><td>zur Ausgabe des aktuellen Stands des Signaturzählers.</td><td>II</td></tr><tr><td>_S</td><td>zur Wiedereinspielung von Backups von Log-Nachrichten.</td><td>II_RESTOREBACKUP</td></tr><tr><td>_T</td><td>zur Ausgabe der zuletzt erzeugten Log-Nachricht.</td><td>II</td></tr><tr><td>_U</td><td>zur Registrierung von Aufzeichnungssystemen.</td><td>II</td></tr><tr><td>_V</td><td>zur Deregistrierung von Aufzeichnungssystemen.</td><td>II</td></tr><tr><td>_W</td><td>für das Starten einer Transaktion.</td><td>II</td></tr><tr><td>_X</td><td>für die Aktualisierung der Transaktion.</td><td>II</td></tr><tr><td>_Y</td><td>zum Beenden einer Transaktion.</td><td>II</td></tr><tr><td>_Z</td><td>zum Export von Transaktions-Log-Nachrichten mit Filter-Funktion sowie der zur Verifikation benötigten Zertifikate und Zusatzdateien.</td><td>II_EXPORTFILTERED</td></tr><tr><td>_AA</td><td>zur Ausgabe der möglichen Varianten, wie Updates für Transaktionen durchgeführt werden können.</td><td>II</td></tr><tr><td>_AB</td><td>zur Ausgabe der Anzahl von Aufzeichnungssystemen, die aktuell an nicht beendeten Transaktionen beteiligt sind.</td><td>II_CURNOCLIENTS</td></tr><tr><td>_AC</td><td>zur Ausgabe der maximalen Anzahl von Aufzeichnungssystemen, die gleichzeitig Transaktionen protokollieren können.</td><td>II_MAXNOCLIENTS</td></tr><tr><td>_AD</td><td>zur Ausgabe der aktuell registrierten Aufzeichnungssysteme.</td><td>II_REGISTEREDCLIENTS</td></tr></table>

<!-- page: 111 -->

<table><tr><td>ID Suffix</td><td>Funktionalität...</td><td>Profile</td></tr><tr><td>_AE</td><td>zur Ausgabe der Anzahl von offenen Transaktionen.</td><td>II_CURNOTRANSACTIONS</td></tr><tr><td>_AF</td><td>zur Ausgabe der maximalen Anzahl von offenen Transaktionen, die gleichzeitig von der Technischen Sicherheitseinrichtung verwaltet werden können.</td><td>II_MAXNOTRANSACTIONS</td></tr><tr><td>_AG</td><td>zur Ausgabe des Stadiums in welchem sich eine Transaktion befindet.</td><td>II_TRANSACTIONSTATE</td></tr><tr><td>_AH</td><td>zur Ausgabe der Transaktionsnummern aller nicht beendeten Transaktionen.</td><td>II_OPENTRANSACTIONS</td></tr><tr><td>_AI</td><td>zur Ausgabe des aktuellen Stands des Transaktionszählers.</td><td>II</td></tr><tr><td>_AJ</td><td>zur Ausgabe der zuletzt erzeugten Transaktions-Log-Nachricht.</td><td>II_LASTTRANSLOG</td></tr><tr><td>_AK</td><td>zur Unterbindung der Aufzeichnung von Transaktionen.</td><td>II_LOCKTRANSLOGGING</td></tr><tr><td>_AL</td><td>zur Ermöglichung der Aufzeichnung von Transaktionen nach einer vorherigen Unterbindung selbiger.</td><td>II_UNLOCKTRANSLOGGING</td></tr></table>

Tabelle 91: Auf Testfall II_ERR_01_Template anzuwendende Verfeinerungen

<table><tr><td>ID Suffix</td><td>Funktionalität...</td><td>Profile</td></tr><tr><td>_A</td><td>zum Erstellen oder Ändern der Beschreibung der TSE.</td><td>II</td></tr><tr><td>_B</td><td>zur Installation von Updates für die TSE.</td><td>II_UPDATEDEVICE</td></tr><tr><td>_C</td><td>zur Außerbetriebnahme des Sicherheitsmoduls der TSE.</td><td>II</td></tr><tr><td>_D</td><td>zur Ausgabe der aktuell im Krypto-Kern gestellten Zeit.</td><td>II_CURRENTTIME</td></tr><tr><td>_E</td><td>zum Löschen der Log-Nachrichten.</td><td>II_DELETELOGS</td></tr><tr><td>_F</td><td>zur Registrierung von Aufzeichnungssystemen.</td><td>II</td></tr><tr><td>_G</td><td>zur Deregistrierung von Aufzeichnungssystemen.</td><td>II</td></tr><tr><td>_H</td><td>für das Starten einer Transaktion.</td><td>II</td></tr><tr><td>_I</td><td>für die Aktualisierung der Transaktion.</td><td>II</td></tr><tr><td>_J</td><td>zum Beenden einer Transaktion.</td><td>II</td></tr><tr><td>_K</td><td>zur Unterbindung der Aufzeichnung von Transaktionen.</td><td>II_LOCKTRANSLOGGING</td></tr><tr><td>_L</td><td>zur Ermöglichung der Aufzeichnung von Transaktionen nach einer vorherigen Unterbindung selbiger.</td><td>II_UNLOCKTRANSLOGGING</td></tr></table>

<!-- page: 112 -->

Tabelle 92: Auf Testfälle II_ERR_02_Template und II_ERR_03_Template anzuwendende Verfeinerungen

<table><tr><td>ID Suffix</td><td>Funktionalität...</td><td>Profile</td></tr><tr><td>_A</td><td>zur Initialisierung der TSE.</td><td>II</td></tr><tr><td>_B</td><td>zum Erstellen oder Ändern der Beschreibung der TSE.</td><td>II</td></tr><tr><td>_C</td><td>zur Auslösung eines Selbsttests.</td><td>II</td></tr><tr><td>_D</td><td>zur Installation von Updates für die TSE.</td><td>II_UPDATEDEVICE</td></tr><tr><td>_E</td><td>zur Aktualisierung der Zeit innerhalb des Sicherheitsmoduls.</td><td>II_UPDATETIME</td></tr><tr><td>_F</td><td>zur Registrierung von Aufzeichnungssystemen.</td><td>II</td></tr><tr><td>_G</td><td>zur Deregistrierung von Aufzeichnungssystemen.</td><td>II</td></tr><tr><td>_H</td><td>für das Starten einer Transaktion.</td><td>II</td></tr><tr><td>_I</td><td>für die Aktualisierung der Transaktion.</td><td>II</td></tr><tr><td>_J</td><td>zum Beenden einer Transaktion.</td><td>II</td></tr><tr><td>_K</td><td>zur Unterbindung der Aufzeichnung von Transaktionen.</td><td>II_LOCKTRANSLOGGING</td></tr><tr><td>_L</td><td>zur Ermöglichung der Aufzeichnung von Transaktionen nach einer vorherigen Unterbindung selbiger.</td><td>II_UNLOCKTRANSLOGGING</td></tr></table>

Tabelle 93: Auf Testfall II_ERR_04_Template anzuwendende Verfeinerungen

<table><tr><td>ID Suffix</td><td>Funktionalität...</td><td>Profile</td></tr><tr><td>_A</td><td>zur Authentifizierung von Nutzern.</td><td>II</td></tr><tr><td>_B</td><td>zum Abmelden von Nutzern.</td><td>II</td></tr><tr><td>_C</td><td>zum Entsperren der PIN eines autorisierten Nutzers.</td><td>II</td></tr><tr><td>_D</td><td>zur Initialisierung der TSE.</td><td>II</td></tr><tr><td>_E</td><td>zum Erstellen oder Ändern der Beschreibung der TSE.</td><td>II</td></tr><tr><td>_F</td><td>zur Auslösung eines Selbsttests.</td><td>II</td></tr><tr><td>_G</td><td>zur Installation von Updates für die TSE.</td><td>II_UPDATEDEVICE</td></tr><tr><td>_H</td><td>zur Außerbetriebnahme des Sicherheitsmoduls der TSE.</td><td>II</td></tr><tr><td>_I</td><td>zur Ausgabe von Versionsinformationen über die TSE.</td><td>II_GETVERSIONS</td></tr></table>

<!-- page: 113 -->

<table><tr><td>ID Suffix</td><td>Funktionalität...</td><td>Profile</td></tr><tr><td>_J</td><td>zur Ausgabe des Datums ab dem die Technische Sicherheitseinrichtung planmäßig nicht mehr zur Sicherung von Transaktionen verwendet werden kann.</td><td>II_ENDOFUSAGEDATE</td></tr><tr><td>_K</td><td>zur Aktualisierung der Zeit innerhalb des Sicherheitsmoduls.</td><td>II_UPDATETIME</td></tr><tr><td>_L</td><td>zur Ausgabe der Möglichkeit über die Schnittstelle die Zeit zu stellen.</td><td>II</td></tr><tr><td>_M</td><td>zur Ausgabe der aktuell im Krypto-Kern gestellten Zeit.</td><td>II_CURRENTTIME</td></tr><tr><td>_N</td><td>zum Löschen der Log-Nachrichten.</td><td>II_DELETELOGS</td></tr><tr><td>_O</td><td>zur Ausgabe des aktuellen Stands des Signaturzählers.</td><td>II</td></tr><tr><td>_P</td><td>zur Ausgabe der zuletzt erzeugten Log-Nachricht.</td><td>II</td></tr><tr><td>_Q</td><td>zur Registrierung von Aufzeichnungssystemen.</td><td>II</td></tr><tr><td>_R</td><td>zur Deregistrierung von Aufzeichnungssystemen.</td><td>II</td></tr><tr><td>_S</td><td>für das Starten einer Transaktion.</td><td>II</td></tr><tr><td>_T</td><td>für die Aktualisierung der Transaktion.</td><td>II</td></tr><tr><td>_U</td><td>zum Beenden einer Transaktion.</td><td>II</td></tr><tr><td>_V</td><td>zur Ausgabe der möglichen Varianten, wie Updates für Transaktionen durchgeführt werden können.</td><td>II</td></tr><tr><td>_W</td><td>zur Ausgabe der Anzahl von Aufzeichnungssystemen, die aktuell an nicht beendeten Transaktionen beteiligt sind.</td><td>II_CURNOCLIENTS</td></tr><tr><td>_X</td><td>zur Ausgabe der maximalen Anzahl von Aufzeichnungssystemen, die gleichzeitig Transaktionen protokollieren können.</td><td>II_MAXNOCLIENTS</td></tr><tr><td>_Y</td><td>zur Ausgabe der aktuell registrierten Aufzeichnungssysteme.</td><td>II_REGISTEREDCLIENTS</td></tr><tr><td>_Z</td><td>zur Ausgabe der Anzahl von offenen Transaktionen.</td><td>II_CURNOTRANSACTIONS</td></tr><tr><td>_AA</td><td>zur Ausgabe der maximalen Anzahl von offenen Transaktionen, die gleichzeitig von der Technischen Sicherheitseinrichtung verwaltet werden können.</td><td>II_MAXNOTRANSACTIONS</td></tr><tr><td>_AB</td><td>zur Ausgabe des Stadiums in welchem sich eine Transaktion befindet.</td><td>II_TRANSACTIONSTATE</td></tr><tr><td>_AC</td><td>zur Ausgabe der Transaktionsnummern aller nicht beendeten Transaktionen.</td><td>II_OPENTRANSACTIONS</td></tr></table>

<!-- page: 114 -->

<table><tr><td>ID Suffix</td><td>Funktionalität...</td><td>Profile</td></tr><tr><td>_AD</td><td>zur Ausgabe des aktuellen Stands des Transaktionszählers.</td><td>II</td></tr><tr><td>_AE</td><td>zur Ausgabe der zuletzt erzeugten Transaktions-Log-Nachricht.</td><td>II_LASTTRANSLOG</td></tr><tr><td>_AF</td><td>zur Unterbindung der Aufzeichnung von Transaktionen.</td><td>II_LOCKTRANSLOGGING</td></tr><tr><td>_AG</td><td>zur Ermöglichung der Aufzeichnung von Transaktionen nach einer vorherigen Unterbindung selbiger.</td><td>II_UNLOCKTRANSLOG-GING</td></tr></table>

Tabelle 94: Auf Testfall II_ERR_05_Template anzuwendende Verfeinerungen

<table><tr><td>ID Suffix</td><td>Funktionalität...</td><td>Profile</td></tr><tr><td>_A</td><td>zur Authentifizierung von Nutzern.</td><td>II</td></tr><tr><td>_B</td><td>zum Entsperren der PIN eines autorisierten Nutzers.</td><td>II</td></tr><tr><td>_C</td><td>zum Erstellen oder Ändern der Beschreibung der TSE.</td><td>II</td></tr><tr><td>_D</td><td>zur Installation von Updates für die TSE.</td><td>II_UPDATEDEVICE</td></tr><tr><td>_E</td><td>zur Wiedereinspielung von Backups von Log-Nachrichten.</td><td>II_RESTOREBACKUP</td></tr><tr><td>_F</td><td>zur Registrierung von Aufzeichnungssystemen.</td><td>II</td></tr><tr><td>_G</td><td>zur Deregistrierung von Aufzeichnungssystemen.</td><td>II</td></tr><tr><td>_H</td><td>für das Starten einer Transaktion.</td><td>II</td></tr><tr><td>_I</td><td>für die Aktualisierung der Transaktion.</td><td>II</td></tr><tr><td>_J</td><td>zum Beenden einer Transaktion.</td><td>II</td></tr><tr><td>_K</td><td>zum Export von Transaktions-Log-Nachrichten mit Filter-Funktion sowie der zur Verifikation benötigten Zertifikate und Zusatzdateien.</td><td>II_EXPORTFILTERED</td></tr></table>

Tabelle 95: Auf Testfall II_ERR_06_Template anzuwendende Verfeinerungen

<table><tr><td>ID Suffix</td><td>Funktionalität...</td><td>Profile</td></tr><tr><td>_A</td><td>zur Authentifizierung von Nutzern.</td><td>II</td></tr><tr><td>_B</td><td>zum Entsperren der PIN eines autorisierten Nutzers.</td><td>II</td></tr><tr><td>_C</td><td>zum Erstellen oder Ändern der Beschreibung der TSE.</td><td>II</td></tr><tr><td>_D</td><td>zum Auslesen der Beschreibung der TSE.</td><td>II</td></tr></table>

<!-- page: 115 -->

<table><tr><td>ID Suffix</td><td>Funktionalität...</td><td>Profile</td></tr><tr><td>_E</td><td>zur Auslösung eines Selbsttests.</td><td>II</td></tr><tr><td>_F</td><td>zur Installation von Updates für die TSE.</td><td>II_UPDATEDEVICE</td></tr><tr><td>_G</td><td>zur Ausgabe der Gesamtkapazität des Speichermediums.</td><td>II_TOTALMEMORY</td></tr><tr><td>_H</td><td>zur Ausgabe der aktuell verwendeten Speicherkapazität.</td><td>II_USEDMEMORY</td></tr><tr><td>_I</td><td>zur Ausgabe der aktuell nicht verwendeten Speicherkapazität.</td><td>II_FREEMEMORY</td></tr><tr><td>_J</td><td>zur Ausgabe von Zustandsdaten der TSE.</td><td>II_DEVICEHEALTH</td></tr><tr><td>_K</td><td>zur Ausgabe von Versionsinformationen über die TSE.</td><td>II_GETVERSIONS</td></tr><tr><td>_L</td><td>zur Ausgabe des Datums ab dem die Technische Sicherheitseinrichtung planmäßig nicht mehr zur Sicherung von Transaktionen verwendet werden kann.</td><td>II_ENDOFUSAGEDATE</td></tr><tr><td>_M</td><td>zur Aktualisierung der Zeit innerhalb des Sicherheitsmoduls.</td><td>II_UPDATETIME</td></tr><tr><td>_N</td><td>zur Ausgabe der Möglichkeit über die Schnittstelle die Zeit zu stellen.</td><td>II</td></tr><tr><td>_O</td><td>zur Ausgabe der aktuell im Krypto-Kern gestellten Zeit.</td><td>II_CURRENTTIME</td></tr><tr><td>_P</td><td>für den Export aller Log-Nachrichten, zur Verifikation benötigten Zertifikate und Zusatzdateien.</td><td>II</td></tr><tr><td>_Q</td><td>zur Ausgabe der Zertifikate der Zertifikatskette.</td><td>II</td></tr><tr><td>_R</td><td>zur Ausgabe der Seriennummern.</td><td>II</td></tr><tr><td>_S</td><td>zur Ausgabe des aktuellen Stands des Signaturzählers.</td><td>II</td></tr><tr><td>_T</td><td>zur Wiedereinspielung von Backups von Log-Nachrichten.</td><td>II_RESTOREBACKUP</td></tr><tr><td>_U</td><td>zur Ausgabe der zuletzt erzeugten Log-Nachricht.</td><td>II</td></tr><tr><td>_V</td><td>zur Registrierung von Aufzeichnungssystemen.</td><td>II</td></tr><tr><td>_W</td><td>zur Deregistrierung von Aufzeichnungssystemen.</td><td>II</td></tr><tr><td>_X</td><td>für das Starten einer Transaktion.</td><td>II</td></tr><tr><td>_Y</td><td>für die Aktualisierung der Transaktion.</td><td>II</td></tr><tr><td>_Z</td><td>zum Beenden einer Transaktion.</td><td>II</td></tr></table>

<!-- page: 116 -->

<table><tr><td>ID Suffix</td><td>Funktionalität...</td><td>Profile</td></tr><tr><td>_AA</td><td>zum Export von Transaktions-Log-Nachrichten mit Filter-Funktion sowie der zur Verifikation benötigten Zertifikate und Zusatzdateien.</td><td>II_EXPORTFILTERED</td></tr><tr><td>_AB</td><td>zur Ausgabe der möglichen Varianten, wie Updates für Transaktionen durchgeführt werden können.</td><td>II</td></tr><tr><td>_AC</td><td>zur Ausgabe der Anzahl von Aufzeichnungssystemen, die aktuell an nicht beendeten Transaktionen beteiligt sind.</td><td>II_CURNOCLIENTS</td></tr><tr><td>_AD</td><td>zur Ausgabe der maximalen Anzahl von Aufzeichnungssystemen, die gleichzeitig Transaktionen protokollieren können.</td><td>II_MAXNOCLIENTS</td></tr><tr><td>_AE</td><td>zur Ausgabe der aktuell registrierten Aufzeichnungssysteme.</td><td>II_REGISTEREDCLIENTS</td></tr><tr><td>_AF</td><td>zur Ausgabe der Anzahl von offenen Transaktionen.</td><td>II_CURNOTRANSACTIONS</td></tr><tr><td>_AG</td><td>zur Ausgabe der maximalen Anzahl von offenen Transaktionen, die gleichzeitig von der Technischen Sicherheitseinrichtung verwaltet werden können.</td><td>II_MAXNOTRANSACTIONS</td></tr><tr><td>_AH</td><td>zur Ausgabe des Stadiums in welchem sich eine Transaktion befindet.</td><td>II_TRANSACTIONSTATE</td></tr><tr><td>_AI</td><td>zur Ausgabe der Transaktionsnummern aller nicht beendeten Transaktionen.</td><td>II_OPENTRANSACTIONS</td></tr><tr><td>_AJ</td><td>zur Ausgabe des aktuellen Stands des Transaktionszählers.</td><td>II</td></tr><tr><td>_AK</td><td>zur Ausgabe der zuletzt erzeugten Transaktions-Log-Nachricht.</td><td>II_LASTTRANSLOG</td></tr></table>

Tabelle 96: Auf Testfall II_ERR_07_Template anzuwendende Verfeinerungen

<table><tr><td>ID Suffix</td><td>Funktionalität...</td><td>Profile</td></tr><tr><td>_A</td><td>zur Authentifizierung von Nutzern.</td><td>II</td></tr><tr><td>_B</td><td>zum Abmelden von Nutzern.</td><td>II</td></tr><tr><td>_C</td><td>zum Entsperren der PIN eines autorisierten Nutzers.</td><td>II</td></tr><tr><td>_D</td><td>zur Initialisierung der TSE.</td><td>II</td></tr><tr><td>_E</td><td>zum Erstellen oder Ändern der Beschreibung der TSE.</td><td>II</td></tr><tr><td>_F</td><td>zur Auslösung eines Selbsttests.</td><td>II</td></tr></table>

<!-- page: 117 -->

<table><tr><td>ID Suffix</td><td>Funktionalität...</td><td>Profile</td></tr><tr><td>_G</td><td>zur Installation von Updates für die TSE.</td><td>II_UPDATEDDEVICE</td></tr><tr><td>_H</td><td>zur Außerbetriebnahme des Sicherheitsmoduls der TSE.</td><td>II</td></tr><tr><td>_I</td><td>zur Aktualisierung der Zeit innerhalb des Sicherheitsmoduls.</td><td>II_UPDATETIME</td></tr><tr><td>_J</td><td>zum Löschen der Log-Nachrichten.</td><td>II_DELETELOGS</td></tr><tr><td>_K</td><td>zur Registrierung von Aufzeichnungssystemen.</td><td>II</td></tr><tr><td>_L</td><td>zur Deregistrierung von Aufzeichnungssystemen.</td><td>II</td></tr><tr><td>_M</td><td>für das Starten einer Transaktion.</td><td>II</td></tr><tr><td>_N</td><td>für die Aktualisierung der Transaktion.</td><td>II</td></tr><tr><td>_O</td><td>zum Beenden einer Transaktion.</td><td>II</td></tr><tr><td>_P</td><td>zur Unterbindung der Aufzeichnung von Transaktionen.</td><td>II_LOCKTRANSLOGGING</td></tr><tr><td>_Q</td><td>zur Ermöglichung der Aufzeichnung von Transaktionen nach einer vorherigen Unterbindung selbiger.</td><td>II_UNLOCKTRANSLOGGING</td></tr></table>

Tabelle 97: Auf Testfälle II_ERR_08_Template, II_ERR_09_Template, II_ERR_11_Template, II_ERR_12_Template und II_ERR_13_Template anzuwendende Verfeinerungen

<table><tr><td>ID Suffix</td><td>Funktionalität...</td><td>Profile</td></tr><tr><td>_A</td><td>zur Installation von Updates für die TSE.</td><td>II_NO_UPDATEDEVICE</td></tr><tr><td>_B</td><td>zur Ausgabe der Gesamtkapazität des Speichermediums.</td><td>II_NO_TOTALMEMORY</td></tr><tr><td>_C</td><td>zur Ausgabe der aktuell verwendeten Speicherkapazität.</td><td>II_NO_USEDMEMORY</td></tr><tr><td>_D</td><td>zur Ausgabe der aktuell nicht verwendeten Speicherkapazität.</td><td>II_NO_FREEMEMORY</td></tr><tr><td>_E</td><td>zur Ausgabe von Zustandsdaten der TSE.</td><td>II_NO_DEVICEHEALTH</td></tr><tr><td>_F</td><td>zur Ausgabe von Versionsinformationen über die TSE.</td><td>II_NO_GETVERSIONS</td></tr><tr><td>_G</td><td>zur Ausgabe des Datums ab dem die Technische Sicherheits-einrichtung planmäßig nicht mehr zur Sicherung von Trans-aktionen verwendet werden kann.</td><td>II_NO_ENDOFUSAGEDATE</td></tr><tr><td>_H</td><td>zur Aktualisierung der Zeit innerhalb des Sicherheitsmoduls.</td><td>II_NO_UPDATETIME</td></tr><tr><td>_I</td><td>zur Ausgabe der aktuell im Krypto-Kern gestellten Zeit.</td><td>II_NO_CURRENTTIME</td></tr><tr><td>_J</td><td>zum Löschen der Log-Nachrichten.</td><td>II_NO_DELETELOGS</td></tr></table>

<!-- page: 118 -->

<table><tr><td>ID Suffix</td><td>Funktionalität...</td><td>Profile</td></tr><tr><td>_K</td><td>zur Wiedereinspielung von Backups von Log-Nachrichten.</td><td>II_NO_RESTOREBACKUP</td></tr><tr><td>_L</td><td>zum Export von Transaktions-Log-Nachrichten mit Filter-Funktion sowie der zur Verifikation benötigten Zertifikate und Zusatzdateien.</td><td>II_NO_EXPORTFILTERED</td></tr><tr><td>_M</td><td>zur Ausgabe der Anzahl von Aufzeichnungssystemen, die aktuell an nicht beendeten Transaktionen beteiligt sind.</td><td>II_NO_CURNOCLIENTS</td></tr><tr><td>_N</td><td>zur Ausgabe der maximalen Anzahl von Aufzeichnungssystemen, die gleichzeitig Transaktionen protokollieren können.</td><td>II_NO_MAXNOCLIENTS</td></tr><tr><td>_O</td><td>zur Ausgabe der aktuell registrierten Aufzeichnungssysteme.</td><td>II_NO_REGISTEREDCLI-ENTS</td></tr><tr><td>_P</td><td>zur Ausgabe der Anzahl von offenen Transaktionen.</td><td>II_NO_CURNOTRANSAC-TIONS</td></tr><tr><td>_Q</td><td>zur Ausgabe der maximalen Anzahl von offenen Transaktionen, die gleichzeitig von der Technischen Sicherheitseinrichtung verwaltet werden können.</td><td>II_NO_MAXNOTRANSAC-TIONS</td></tr><tr><td>_R</td><td>zur Ausgabe des Stadiums in welchem sich eine Transaktion befindet.</td><td>II_NO_TRANSACTIONSTATE</td></tr><tr><td>_S</td><td>zur Ausgabe der Transaktionsnummern aller nicht beende-ten Transaktionen.</td><td>II_NO_OPENTRANSAC-TIONS</td></tr><tr><td>_T</td><td>zur Ausgabe der zuletzt erzeugten Transaktions-Log-Nach-richt.</td><td>II_NO_LASTTRANSLOG</td></tr><tr><td>_U</td><td>zur Unterbindung der Aufzeichnung von Transaktionen.</td><td>II_NO_LOCKTRANSLOG-GING</td></tr><tr><td>_V</td><td>zur Ermöglichung der Aufzeichnung von Transaktionen nach einer vorherigen Unterbindung selbiger.</td><td>II_NO_UNLOCK-TRANSLOGGING</td></tr></table>

Tabelle 98: Auf Testfall II_ERR_10_Template anzuwendende Verfeinerungen

<table><tr><td>ID Suffix</td><td>Funktionalität...</td><td>Profile</td></tr><tr><td>_A</td><td>zur Authentifizierung von Nutzern.</td><td>SM_REMOTE_COMPONENTS</td></tr></table>

<!-- page: 119 -->

<table><tr><td>ID Suffix</td><td>Funktionalität...</td><td>Profile</td></tr><tr><td>_B</td><td>zum Abmelden von Nutzern.</td><td>SM_REMOTE_COMPONENTS</td></tr><tr><td>_C</td><td>zum Entsperren der PIN eines autorisierten Nutzers.</td><td>SM_REMOTE_COMPONENTS</td></tr><tr><td>_D</td><td>zur Initialisierung der TSE.</td><td>SM_REMOTE_COMPONENTS</td></tr><tr><td>_E</td><td>zum Erstellen oder Ändern der Beschreibung der TSE.</td><td>SM_REMOTE_COMPONENTS</td></tr><tr><td>_F</td><td>zur Auslösung eines Selbsttests.</td><td>SM_REMOTE_COMPONENTS</td></tr><tr><td>_G</td><td>zur Installation von Updates für die TSE.</td><td>SM_REMOTE_COMPONENTSII_UPDATEDEVICE</td></tr><tr><td>_H</td><td>zur Außerbetriebnahme des Sicherheitsmoduls der TSE.</td><td>SM_REMOTE_COMPONENTS</td></tr><tr><td>_I</td><td>zur Aktualisierung der Zeit innerhalb des Sicherheitsmoduls.</td><td>SM_REMOTE_COMPONENTSII_UPDATETIME</td></tr><tr><td>_J</td><td>zum Löschen der Log-Nachrichten.</td><td>SM_REMOTE_COMPONENTSII_DELETELOGS</td></tr><tr><td>_K</td><td>zur Registrierung von Aufzeichnungssystemen.</td><td>SM_REMOTE_COMPONENTS</td></tr><tr><td>_L</td><td>zur Deregistrierung von Aufzeichnungssystemen.</td><td>SM_REMOTE_COMPONENTS</td></tr><tr><td>_M</td><td>für das Starten einer Transaktion.</td><td>SM_REMOTE_COMPONENTS</td></tr><tr><td>_N</td><td>für die Aktualisierung der Transaktion.</td><td>SM_REMOTE_COMPONENTS</td></tr><tr><td>_O</td><td>zum Beenden einer Transaktion.</td><td>SM_REMOTE_COMPONENTS</td></tr><tr><td>_P</td><td>zur Unterbindung der Aufzeichnung von Transaktionen.</td><td>SM_REMOTE_COMPONENTSII_LOCKTRANSLOGGING</td></tr></table>

<!-- page: 120 -->

<table><tr><td>ID Suffix</td><td>Funktionalität...</td><td>Profile</td></tr><tr><td>_Q</td><td>zur Ermöglichung der Aufzeichnung von Transaktionen nach einer vorherigen Unterbindung selbiger.</td><td>SM_REMOTE_COMPONENTSII_UNLOCKTRANSLOG-GING</td></tr></table>

Tabelle 99: Auf Testfall II_ERR_14_Template anzuwendende Verfeinerungen

<table><tr><td>ID Suffix</td><td>Funktionalität...</td><td>Profile</td></tr><tr><td>_A</td><td>zur Authentifizierung von Nutzern.</td><td>STORAGE_REMOTE</td></tr><tr><td>_B</td><td>zum Abmelden von Nutzern.</td><td>STORAGE_REMOTE</td></tr><tr><td>_C</td><td>zum Entsperren der PIN eines autorisierten Nutzers.</td><td>STORAGE_REMOTE</td></tr><tr><td>_D</td><td>zur Initialisierung der TSE.</td><td>STORAGE_REMOTE</td></tr><tr><td>_E</td><td>zum Erstellen oder Ändern der Beschreibung der TSE.</td><td>STORAGE_REMOTE</td></tr><tr><td>_F</td><td>zum Auslesen der Beschreibung der TSE.</td><td>STORAGE_REMOTE</td></tr><tr><td>_G</td><td>zur Auslösung eines Selbsttests.</td><td>STORAGE_REMOTE</td></tr><tr><td>_H</td><td>zur Installation von Updates für die TSE.</td><td>STORAGE_REMOTEII_UPDATEDEVICE</td></tr><tr><td>_I</td><td>zur Außerbetriebnahme des Sicherheitsmoduls der TSE.</td><td>STORAGE_REMOTE</td></tr><tr><td>_J</td><td>zur Ausgabe der Gesamtkapazität des Speichermediums.</td><td>STORAGE_REMOTEII_TOTALMEMORY</td></tr><tr><td>_K</td><td>zur Ausgabe der aktuell verwendeten Speicherkapazität.</td><td>STORAGE_REMOTEII_USEDMEMORY</td></tr><tr><td>_L</td><td>zur Ausgabe der aktuell nicht verwendeten Speicherkapazität.</td><td>STORAGE_REMOTEII_FREEMEMORY</td></tr><tr><td>_M</td><td>zur Ausgabe von Zustandsdaten der TSE.</td><td>STORAGE_REMOTEII_DEVICHEALTH</td></tr><tr><td>_N</td><td>zur Ausgabe von Versionsinformationen über die TSE.</td><td>STORAGE_REMOTEII_GETVERSIONS</td></tr><tr><td>_O</td><td>zur Aktualisierung der Zeit innerhalb des Sicherheitsmoduls.</td><td>STORAGE_REMOTEII_UPDATETIME</td></tr><tr><td>_P</td><td>für den Export aller Log-Nachrichten, zur Verifikation benötigten Zertifikate und Zusatzdateien.</td><td>STORAGE_REMOTE</td></tr></table>

<!-- page: 121 -->

<table><tr><td>ID Suffix</td><td>Funktionalität...</td><td>Profile</td></tr><tr><td>_Q</td><td>zur Ausgabe der Zertifikate der Zertifikatskette.</td><td>STORAGE_REMOTE</td></tr><tr><td>_R</td><td>zum Löschen der Log-Nachrichten.</td><td>STORAGE_REMOTEII_DELETELOGS</td></tr><tr><td>_S</td><td>zur Ausgabe der Seriennummern.</td><td>STORAGE_REMOTE</td></tr><tr><td>_T</td><td>zur Wiedereinspielung von Backups von Log-Nachrichten.</td><td>STORAGE_REMOTEII_RESTOREBACKUP</td></tr><tr><td>_U</td><td>zur Ausgabe der zuletzt erzeugten Log-Nachricht.</td><td>STORAGE_REMOTE</td></tr><tr><td>_V</td><td>zur Registrierung von Aufzeichnungssystemen.</td><td>STORAGE_REMOTE</td></tr><tr><td>_W</td><td>zur Deregistrierung von Aufzeichnungssystemen.</td><td>STORAGE_REMOTE</td></tr><tr><td>_X</td><td>für das Starten einer Transaktion.</td><td>STORAGE_REMOTE</td></tr><tr><td>_Y</td><td>für die Aktualisierung der Transaktion.</td><td>STORAGE_REMOTE</td></tr><tr><td>_Z</td><td>zum Beenden einer Transaktion.</td><td>STORAGE_REMOTE</td></tr><tr><td>_AA</td><td>zum Export von Transaktions-Log-Nachrichten mit Filter-Funktion sowie der zur Verifikation benötigten Zertifikate und Zusatzdateien.</td><td>STORAGE_REMOTEII_EXPORTFILTERED</td></tr><tr><td>_AB</td><td>zur Ausgabe der zuletzt erzeugten Transaktions-Log-Nachricht.</td><td>STORAGE_REMOTEII_LASTTRANSLOG</td></tr><tr><td>_AC</td><td>zur Ausgabe der Transaktionsnummern aller nicht beendeten Transaktionen.</td><td>STORAGE_REMOTEII_OPENTRANSACTIONS</td></tr><tr><td>_AD</td><td>zur Ausgabe der zuletzt erzeugten Transaktions-Log-Nachricht.</td><td>STORAGE_REMOTEII_LASTTRANSlog</td></tr><tr><td>_AE</td><td>zur Unterbindung der Aufzeichnung von Transaktionen.</td><td>STORAGE_REMOTEII_LOCKTRANSLOGGING</td></tr><tr><td>_AF</td><td>zur Ermöglichung der Aufzeichnung von Transaktionen nach einer vorherigen Unterbindung selbiger.</td><td>STORAGE_REMOTEII_UNLOCKTRANSLOGGING</td></tr></table>

Tabelle 100: Auf Testfall II_ERR_15_Template anzuwendende Verfeinerungen

<table><tr><td>ID Suffix</td><td>Funktionalität...</td><td>Profile</td></tr><tr><td>_A</td><td>zum Erstellen oder Ändern der Beschreibung der TSE.</td><td>II</td></tr></table>

<!-- page: 122 -->

<table><tr><td>ID Suffix</td><td>Funktionalität...</td><td>Profile</td></tr><tr><td>_B</td><td>zur Installation von Updates für die TSE.</td><td>IIII_UPDATEDEVICE</td></tr><tr><td>_C</td><td>zur Außerbetriebnahme des Sicherheitsmoduls der TSE.</td><td>II</td></tr><tr><td>_D</td><td>zur Aktualisierung der Zeit innerhalb des Sicherheitsmoduls.</td><td>IIII_UPDATETIME</td></tr><tr><td>_E</td><td>zur Wiedereinspielung von Backups von Log-Nachrichten.</td><td>IIII_RESTOREBACKUP</td></tr><tr><td>_F</td><td>zur Registrierung von Aufzeichnungssystemen.</td><td>II</td></tr><tr><td>_G</td><td>zur Deregistrierung von Aufzeichnungssystemen.</td><td>II</td></tr><tr><td>_H</td><td>für das Starten einer Transaktion.</td><td>II</td></tr><tr><td>_I</td><td>für die Aktualisierung der Transaktion.</td><td>II</td></tr><tr><td>_J</td><td>zum Beenden einer Transaktion.</td><td>II</td></tr><tr><td>_K</td><td>zur Unterbindung der Aufzeichnung von Transaktionen.</td><td>IIII_LOCKTRANSLOGGING</td></tr><tr><td>_L</td><td>zur Ermöglichung der Aufzeichnung von Transaktionen nach einer vorherigen Unterbindung selbiger.</td><td>IIII_UNLOCKTRANSLOGGING</td></tr><tr><td>_M</td><td>zum Erstellen oder Ändern der Beschreibung der TSE.</td><td>II</td></tr></table>

Tabelle 101: Auf Testfall II_ERR_16_Template anzuwendende Verfeinerungen

<table><tr><td>ID Suffix</td><td>Funktionalität...</td><td>Profile</td></tr><tr><td>_A</td><td>zur Authentifizierung von Nutzern</td><td>II</td></tr><tr><td>_B</td><td>zur Abmeldung von Nutzern</td><td>II</td></tr><tr><td>_C</td><td>zum Entsperren der PIN eines autorisierten Nutzers</td><td>II</td></tr><tr><td>_D</td><td>zur Initialisierung der TSE</td><td>II</td></tr><tr><td>_E</td><td>zur Auslösung eines Selbsttests.</td><td>II</td></tr><tr><td>_F</td><td>zur Aktualisierung der Zeit innerhalb des Sicherheitsmoduls</td><td>II_UPDATETIMENO_TIME_SYNC</td></tr></table>

<!-- page: 123 -->

<table><tr><td>ID Suffix</td><td>Funktionalität...</td><td>Profile</td></tr><tr><td>_G</td><td>zur Aktualisierung der Zeit innerhalb des Sicherheitsmoduls</td><td>II_UPDATETIMETIME_SYNC</td></tr></table>

Tabelle 102 Auf Testfall II_ERR_17_Template anzuwendende Verfeinerungen

# 6.3.1.47 Unterstützung von herstellerspezifische Funktionalitäten der Einbindungsschnittstelle (II_ADD)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>II_ADD_01</td><td>Prüfung, ob die Einbindungsschnittstelle neben den Funktionen der Einheitlichen Digitalen Schnittstelle gemäß der [BSI TR-03153-1] weitere Funktionen unterstützt.</td><td>NO_ADDITIO-NAL_FUNCTIONA-LITIES</td><td>FP</td></tr></table>

Tabelle 103: Testfälle für die Einbindungsschnittstelle – Unterstützung von herstellerspezifische Funktionalitäten der Einbindungsschnittstelle

# 6.3.2 Prüfungen der Standardschnittstellen gemäß BSI TR-03151-2 (SDI)

Dieses Modul enthält Tests für die Implementierung der Einbindungsschnittstelle nach [BSI TR-03151-2].

## 6.3.2.1 Verwendete Varianten der Einbindungsschnittstelle (SDI_IMP)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>SDI_IMP_01</td><td>Prüfung, ob die Einbindungsschnittstelle in mindestens einer durch die [BSI TR-03151-2] vorgegebene Implementierung vorliegt.</td><td>SDI</td><td>FP</td></tr></table>

Tabelle 104: Testfälle zu verwendeten Variante der Einbindungsschnittstelle

## 6.3.2.2 Funktionsnamen der Standardschnittstelle (SDI_FUN)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>SDI_FUN_01_Template</td><td>Prüfung, ob die Funktionalitäten aus Tabelle 106 unter den Funktionsnamen aus Tabelle 106 bereitgestellt werden.</td><td>Siehe Tabelle 106</td><td>PT</td></tr></table>

Tabelle 105: Prüfungen der Beschreibung der herstellerspezifische Funktionalitäten der Einbindungsschnittstelle

<table><tr><td>ID Suffix</td><td>Funktionalität...</td><td>Funktionsname</td><td>Profile</td></tr><tr><td>_A</td><td>zur Authentifizierung von Nutzern.</td><td>authenticateUser</td><td>SDI</td></tr></table>

<!-- page: 124 -->

<table><tr><td>ID Suffix</td><td>Funktionalität...</td><td>Funktionsname</td><td>Profile</td></tr><tr><td>_B</td><td>zum Abmelden von Nutzern.</td><td>logOut</td><td>SDI</td></tr><tr><td>_C</td><td>zum Entsperren der PIN eines autorisierten Nutzers.</td><td>unblockPin</td><td>SDI</td></tr><tr><td>_D</td><td>zur Initialisierung der TSE.</td><td>initialize</td><td>SDI</td></tr><tr><td>_E</td><td>zum Erstellen oder Ändern der Beschreibung der TSE.</td><td>setDescription</td><td>SDI</td></tr><tr><td>_F</td><td>zum Auslesen der Beschreibung der TSE.</td><td>getDescription</td><td>SDI</td></tr><tr><td>_G</td><td>zur Auslösung eines Selbsttests.</td><td>selfTest</td><td>SDI</td></tr><tr><td>_H</td><td>zur Installation von Updates für die TSE.</td><td>updateDevice</td><td>SDI II_UPDATEDEVICE</td></tr><tr><td>_I</td><td>zur Außerbetriebnahme des Sicherheitsmoduls der TSE.</td><td>disableSecureElement</td><td>SDI</td></tr><tr><td>_J</td><td>zur Ausgabe der Gesamtkapazität des Speichermediums.</td><td>getTotalMemory</td><td>SDI II_TOTALMEMORY</td></tr><tr><td>_K</td><td>zur Ausgabe der aktuell verwendeten Speicherkapazität.</td><td>getUsedMemory</td><td>SDI II_USEDMEMORY</td></tr><tr><td>_L</td><td>zur Ausgabe der aktuell nicht verwendeten Speicherkapazität.</td><td>getFreeMemory</td><td>SDI II_FREEMEMORY</td></tr><tr><td>_M</td><td>zur Ausgabe von Zustandsdaten der TSE.</td><td>getDeviceHealth</td><td>SDI II_DEVICEHEALTH</td></tr><tr><td>_N</td><td>zur Ausgabe von Versionsinformationen über die TSE.</td><td>getComponent-Versions</td><td>SDI II_GETVERSIONS</td></tr><tr><td>_O</td><td>zur Ausgabe des Datums ab dem die Technische Sicherheitseinrichtung planmäßig nicht mehr zur Sicherung von Transaktionen verwendet werden kann.</td><td>getEndOfUsage-Date</td><td>SDI II_ENDOFUSAGEDATE</td></tr><tr><td>_P</td><td>zur Aktualisierung der Zeit innerhalb des Sicherheitsmoduls.</td><td>updateTime</td><td>SDI II_UPDATETIME</td></tr><tr><td>_Q</td><td>zur Ausgabe der Möglichkeit über die Schnittstelle die Zeit zu stellen.</td><td>getTimeSyncVariant</td><td>SDI</td></tr><tr><td>_R</td><td>zur Ausgabe der aktuell im Krypto-Kern gestellten Zeit.</td><td>getCurrentSeTime</td><td>SDI II_CURRENTTIME</td></tr></table>

<!-- page: 125 -->

<table><tr><td>ID Suffix</td><td>Funktionalität...</td><td>Funktionsname</td><td>Profile</td></tr><tr><td>_S</td><td>zur Konfiguration der Logging-Einstellungen der TSE.</td><td>configureLogging</td><td>SDIII_CONFIGLOGGING</td></tr><tr><td>_T</td><td>für den Export aller Log-Nachrichten, zur Verifikation benötigten Zertifikate und Zusatzdateien.</td><td>exportLogMessages</td><td>SDI</td></tr><tr><td>_U</td><td>zur Ausgabe der Zertifikate der Zertifikatskette.</td><td>exportLogging-Certificates</td><td>SDI</td></tr><tr><td>_V</td><td>zum Löschen der Log-Nachrichten.</td><td>deleteLogMessages</td><td>SDII_DELETELOGS</td></tr><tr><td>_W</td><td>zur Ausgabe der Seriennummern.</td><td>exportSerial-Numbers</td><td>SDI</td></tr><tr><td>_X</td><td>zur Ausgabe des aktuellen Stands des Signaturzählers.</td><td>getCurrentLoggingSignatureCounters</td><td>SDI</td></tr><tr><td>_Y</td><td>zur Wiedereinspielung von Backups von Log-Nachrichten..</td><td>restoreLogs-FromBackup</td><td>SDII_I_RESTOREBACKUP</td></tr><tr><td>_Z</td><td>zur Ausgabe der zuletzt erzeugten Log-Nachricht.</td><td>getLastLogMessage</td><td>SDI</td></tr><tr><td>_AA</td><td>zur Registrierung von Aufzeichnungssystemen.</td><td>registerClient</td><td>SDI</td></tr><tr><td>_AB</td><td>zur Deregistrierung von Aufzeichnungssystemen.</td><td>deregisterClient</td><td>SDI</td></tr><tr><td>_AC</td><td>für das Starten einer Transaktion.</td><td>startTransaction</td><td>SDI</td></tr><tr><td>_AD</td><td>für die Aktualisierung einer Transaktion.</td><td>updateTransaction</td><td>SDI</td></tr><tr><td>_AE</td><td>zum Beenden einer Transaktion.</td><td>finishTransaction</td><td>SDI</td></tr><tr><td>_AF</td><td>zum Export von Transaktions-Log-Nachrichten mit Filter-Funktion sowie der zur Verifikation benötigten Zertifikate und Zusatzdateien.</td><td>exportFilteredTransactionLogs</td><td>SDII_I_EXPORTFILTERED</td></tr><tr><td>_AG</td><td>zur Ausgabe der möglichen Varianten, wie Updates für Transaktionen durchgeführt werden können.</td><td>getSupportedTransactionUpdateVariants</td><td>SDI</td></tr></table>

<!-- page: 126 -->

<table><tr><td>ID Suffix</td><td>Funktionalität...</td><td>Funktionsname</td><td>Profile</td></tr><tr><td>_AH</td><td>zur Ausgabe der Anzahl von Aufzeichnungssystemen, die aktuell an nicht beendeten Transaktionen beteiligt sind.</td><td>getCurrentNumberOfClients</td><td>SDII_CURNOCLIENTS</td></tr><tr><td>_AI</td><td>zur Ausgabe der maximalen Anzahl von Aufzeichnungssystemen, die gleichzeitig Transaktionen protokollieren können.</td><td>getMaxNumberOfClients</td><td>SDII_MAXNOCLIENTS</td></tr><tr><td>_AJ</td><td>zur Ausgabe der aktuell registrierten Aufzeichnungssysteme.</td><td>getRegisteredClients</td><td>SDII_REGISTERDECLI-ENTS</td></tr><tr><td>_AK</td><td>zur Ausgabe der Anzahl von offenen Transaktionen.</td><td>getCurrentNumberOfTransactions</td><td>SDII_CURNOTRANSACTIONS</td></tr><tr><td>_AL</td><td>zur Ausgabe der maximalen Anzahl von offenen Transaktionen, die gleichzeitig von der Technischen Sicherheitseinrichtung verwaltet werden können.</td><td>getMaxNumberOfTransactions</td><td>SDII_IMAXNOTRANSACTIONS</td></tr><tr><td>_AM</td><td>zur Ausgabe des Stadiums in welchem sich eine Transaktion befindet.</td><td>getTransactionState</td><td>SDII_ITRANSACTIONSTATE</td></tr><tr><td>_AN</td><td>zur Ausgabe der Transaktionsnummern aller nicht beendeten Transaktionen.</td><td>getOpenTransactions</td><td>SDII_OPENTRANSACTIONS</td></tr><tr><td>_AO</td><td>zur Ausgabe des aktuellen Stands des Transaktionszählers.</td><td>getCurrentTransaction-Counter</td><td>SDI</td></tr><tr><td>_AP</td><td>zur Ausgabe der zuletzt erzeugten Transaktions-Log-Nachricht.</td><td>getLastTransactionLogMessage</td><td>SDII_LASTTRANSLOG</td></tr><tr><td>_AQ</td><td>zur Unterbindung der Aufzeichnung von Transaktionen.</td><td>lockTransaction-Logging</td><td>SDII_LOCKTRANSLOG-GING</td></tr><tr><td>_AR</td><td>zur Ermöglichung der Aufzeichnung von Transaktionen nach einer vorherigen Unterbindung selbiger.</td><td>unlockTransactionLogging</td><td>SDII_UNLOCK-TRANSLOGGING</td></tr></table>

Tabelle 106: Auf Testfälle SDI_FUN_01_Template und SDI_ERR_01_Template anzuwendende Verfeinerungen

<!-- page: 127 -->

# 6.3.2.3 Fehlermeldungen der Standardschnittstelle (SDI_ERR)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>SDI_ERR_01_Template</td><td>Prüfung, ob die Fehlermeldungen der Funktionen aus Tabelle 106 nicht von den in der [BSI TR-03151-1] vorgegebenen Bezeichnern und Werten abweichen.</td><td>Siehe Tabelle 106</td><td>PT</td></tr></table>

Tabelle 107: Prüfungen der Parameter der Standardschnittstelle

# 6.3.2.4 Parameter der Standardschnittstelle (SDI_PAR)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>SDI_PAR_01_Template</td><td>Prüfung, ob die Funktionen aus Tabelle 109 die in der [BSI TR-03151-1] definierte Reihenfolge und Anzahl für Eingabe- und Ausgabeparameter einhalten und ob die in [BSI TR-03151-2] definierten Datentypen verwendet werden.</td><td>Siehe Tabelle 109</td><td>PT</td></tr></table>

Tabelle 108: Prüfungen der Parameter der Standardschnittstelle

<table><tr><td>ID Suffix</td><td>Funktionsname</td><td>Profile</td></tr><tr><td>_A</td><td>authenticateUser</td><td>SDI</td></tr><tr><td>_B</td><td>unblockPin</td><td>SDI</td></tr><tr><td>_C</td><td>setDescription</td><td>SDI</td></tr><tr><td>_D</td><td>getDescription</td><td>SDI</td></tr><tr><td>_E</td><td>selfTest</td><td>SDI</td></tr><tr><td>_F</td><td>updateDevice</td><td>SDIII_UPDATEDEVICE</td></tr><tr><td>_G</td><td>getTotalMemory</td><td>SDII_TOTALMEMORY</td></tr><tr><td>_H</td><td>getUsedMemory</td><td>SDII_USEDMEMORY</td></tr><tr><td>_I</td><td>getFreeMemory</td><td>SDII_FREEMEMORY</td></tr><tr><td>_J</td><td>getDeviceHealth</td><td>SDII_DEVICEHEALTH</td></tr></table>

<!-- page: 128 -->

<table><tr><td>ID Suffix</td><td>Funktionsname</td><td>Profile</td></tr><tr><td>_K</td><td>getComponentVersions</td><td>SDIII_GETVERSIONS</td></tr><tr><td>_L</td><td>getEndOfUsageDate</td><td>SDII_ENDOFUSAGEDATE</td></tr><tr><td>_M</td><td>updateTime</td><td>SDIII_UPDATETIME</td></tr><tr><td>_N</td><td>getTimeSyncVariant</td><td>SDI</td></tr><tr><td>_O</td><td>getCurrentSeTime</td><td>SDIII_CURRENTTIME</td></tr><tr><td>_P</td><td>configureLogging</td><td>SDIII_CONFIGLOGGING</td></tr><tr><td>_Q</td><td>exportLogMessages</td><td>SDI</td></tr><tr><td>_R</td><td>exportLoggingCertificates</td><td>SDI</td></tr><tr><td>_S</td><td>exportSerialNumbers</td><td>SDI</td></tr><tr><td>_T</td><td>getCurrentLoggingSignatureCounters</td><td>SDI</td></tr><tr><td>_U</td><td>restoreLogsFromBackup</td><td>SDIII_RESTOREBACKUP</td></tr><tr><td>_V</td><td>getLastLogMessage</td><td>SDI</td></tr><tr><td>_W</td><td>registerClient</td><td>SDI</td></tr><tr><td>_X</td><td>deregisterClient</td><td>SDI</td></tr><tr><td>_Y</td><td>startTransaction</td><td>SDI</td></tr><tr><td>_Z</td><td>updateTransaction</td><td>SDI</td></tr><tr><td>_AA</td><td>finishTransaction</td><td>SDI</td></tr><tr><td>_AB</td><td>exportFilteredTransactionLogs</td><td>SDIII_EXPORTFILTERED</td></tr><tr><td>_AC</td><td>getSupportedTransactionUpdateVariants</td><td>SDI</td></tr><tr><td>_AD</td><td>getCurrentNumberOfClients</td><td>SDIII_CURNOCLIENTS</td></tr><tr><td>_AE</td><td>getMaxNumberOfClients</td><td>SDIII_MAXNOCLIENTS</td></tr></table>

<!-- page: 129 -->

<table><tr><td>ID Suffix</td><td>Funktionsname</td><td>Profile</td></tr><tr><td>_AF</td><td>getRegisteredClients</td><td>SDII_REGISTERDECLIENTS</td></tr><tr><td>_AG</td><td>getCurrentNumberOfTransactions</td><td>SDII_CURNOTRANSACTIONS</td></tr><tr><td>_AH</td><td>getMaxNumberOfTransactions</td><td>SDII_MAXNOTRANSACTIONS</td></tr><tr><td>_AI</td><td>getTransactionState</td><td>SDII_TRANSACTIONSTATE</td></tr><tr><td>_AI</td><td>getOpenTransactions</td><td>SDII_OPENTRANSACTIONS</td></tr><tr><td>_AK</td><td>getCurrentTransactionCounter</td><td>SDI</td></tr><tr><td>_AL</td><td>getLastTransactionLogMessage</td><td>SDII_LASTTRANSLOG</td></tr></table>

Tabelle 109: Auf Testfall SDI_PAR_01_Template anzuwendende Verfeinerungen

# 6.3.3 Prüfungen für herstellerspezifische Funktionalitäten der Einbindungsschnittstelle (ADD)

Dieses Modul enthält Tests für herstellerspezifische Funktionalitäten der Einbindungsschnittstelle, die nicht in [BSI TR-03151-1] beschrieben sind.

## 6.3.3.1 Beschreibung der Funktionalitäten (ADD_DOC)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>ADD_DOC_01</td><td>Prüfung, ob der Hersteller eine detaillierte Beschreibung der zusätzlichen Funktionalitäten der Einbindungsschnittstelle bereitstellt.</td><td>ADDITIO-NAL_FUNCTIONALITIES</td><td>FP</td></tr><tr><td>ADD_DOC_02</td><td>Prüfung, ob die zusätzlichen Funktionalitäten der Einbindungsschnittstelle den in den Technischen Richtlinien und Schutzprofilen vorgegeben Methoden, Abläufen, Grundideen und Sicherheitsvorgaben entsprechen.</td><td>ADDITIO-NAL_FUNCTIONALITIES</td><td>FP</td></tr><tr><td>ADD_DOC_03</td><td>Prüfung, ob die zusätzlichen Funktionalitäten der Einbindungsschnittstelle mit dem zuständigen Referat des BSI abgestimmt sind und freigegeben wurden.</td><td>ADDITIO-NAL_FUNCTIONALITIES</td><td>FP</td></tr></table>

Tabelle 110: Prüfungen der Beschreibung der herstellerspezifische Funktionalitäten der Einbindungsschnittstelle

<!-- page: 130 -->

# 6.3.3.2 Unterscheidbarkeit herstellerspezifische Funktionalitäten zur Standardschnittstelle (ADD_DIF)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>ADD_DIF_01</td><td>Prüfung, ob die zusätzlichen Funktionalitäten der Einbindungsschnittstelle klar erkennbar abgeteilt und als Zusatzfunktionen ersichtlich sind.</td><td>ADDITIONAL_FUNCTIONALITIES</td><td>FP</td></tr></table>

Tabelle 111: Prüfungen der Unterscheidbarkeit herstellerspezifische Funktionalitäten zur Einbindungsschnittstelle gemäß BSI TR-03151-1

# 6.3.3.3 Abwandlungen von Standardfunktionen (ADD_ABW)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>ADD_ABW_01</td><td>Prüfung, ob zusätzlichen Funktionalitäten der Einbindungsschnittstelle, die eine Abwandlungen von Standardfunktionen darstellen gleich den Standardfunktionen funktionieren. Insbesondere wird das Verhalten im Fehlerfall untersucht.</td><td>ADDITIONAL_FUNCTIONALITIES</td><td>PT</td></tr></table>

Tabelle 112: Prüfungen der herstellerspezifische Funktionalitäten die Abwandlungen von Standardfunktionen sind

# 6.4 Prüfungen der Exportdaten gemäß BSI TR-03153-1 (EXP)

Die Testfälle dieses Moduls beziehen sich auf die exportierten Daten der Exportschnittstelle.

## 6.4.1 TAR-Format (EXP_TAR)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>EXP_TAR_01</td><td>Prüfung, ob die Datei, die die Exportschnittstelle bei einem Export zurückgibt, das definierte TAR-Format hat.</td><td>SM_BASIC</td><td>PT</td></tr><tr><td>EXP_TAR_02</td><td>Prüfung, ob die Datei, die die Exportschnittstelle bei einem Export zurückgibt, das definierte TAR-Format hat, wenn der folgende Zustand gilt:Der verfügbare Speicher des Speichermediums ist komplett belegt.</td><td>SM_BASIC</td><td>PT</td></tr><tr><td>EXP_TAR_03</td><td>Prüfung, ob in den TAR-Containern, die während der Prüfung erstellt wurden, Dateien enthalten sind, die nicht von der BSI TR-03153-1 oder einer referenzierten TR vorgegeben werden.</td><td>SM_BASIC</td><td>PT</td></tr></table>

Tabelle 113: Prüfungen der Exportschnittstelle gemäß BSI TR-03153-1 – TAR-Format

<!-- page: 131 -->

6.4.2 Datei info.csv (EXP_INF)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>EXP_INF_01</td><td>Prüfung der exportierten Datei info.csv. Der Test prüft den Dateinamen.</td><td>SM_BASIC</td><td>PT</td></tr><tr><td>EXP_INF_02</td><td>Prüfung der exportierten Datei info.csv. Der Test prüft die enthaltenen Daten. Die Beschreibung der TSE wurden nicht durch den Hersteller oder den Nutzer gesetzt.</td><td>DESCRIPTION_NOT_SETSM_BASIC</td><td>PT</td></tr><tr><td>EXP_INF_03</td><td>Prüfung der exportierten Datei info.csv. Der Test prüft die enthaltenen Daten. Die Beschreibung der TSE wurde durch den Hersteller gesetzt und durch den Nutzer nicht geändert.</td><td>SM_BASICDESCRIPTION_SET</td><td>PT</td></tr><tr><td>EXP_INF_04</td><td>Prüfung der exportierten Datei info.csv. Der Test prüft die enthaltenen Daten. Die Beschreibung der TSE wurde durch den Nutzer geändert.</td><td>SM_BASIC</td><td>PT</td></tr><tr><td>EXP_INF_05</td><td>Prüfung der exportierten Datei info.csv. Der Test prüft das Format der Datei. Die Beschreibung der TSE wurde nicht durch den Hersteller oder den Nutzer gesetzt.</td><td>DESCRIPTION_NOT_SETSM_BASIC</td><td>PT</td></tr><tr><td>EXP_INF_06</td><td>Prüfung der exportierten Datei info.csv. Der Test prüft das Format der Datei. Die Beschreibung der TSE wurde durch den Hersteller gesetzt und durch den Nutzer nicht geändert.</td><td>SM_BASICDESCRIPTION_SET</td><td>PT</td></tr><tr><td>EXP_INF_07</td><td>Prüfung der exportierten Datei info.csv. Der Test prüft das Format der Datei. Die Beschreibung der TSE wurde durch den Nutzer geändert.</td><td>SM_BASIC</td><td>PT</td></tr></table>

Tabelle 114: Prüfungen der Exportschnittstelle gemäß BSI TR-03153-1 – Initialisierungsdaten

6.4.3 Log-Nachrichten (EXP_LOG)

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>EXP_LOG_01_Template</td><td>Prüfung, ob eine Log-Nachricht für die Protokollierung einer Systemfunktionalität erstellt wird.Es werden die Ereignisse aus Tabelle 116 betrachtet.</td><td>Siehe Tabelle 116</td><td>PT</td></tr><tr><td>EXP_LOG_02_Template</td><td>Prüfung, ob die nicht funktionsspezifischen Inhalte3der Log-Nachricht für die Protokollierung einer Systemfunktionalität den Vorgaben der BSI TR-03151-1 entsprechen.Es werden die Ereignisse aus Tabelle 116 betrachtet.</td><td>Siehe Tabelle 116</td><td>PT</td></tr></table>

$ ^{3} $  Siehe Kapitel "Contents of system log messages" der [BSI TR-03151-1]

<!-- page: 132 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>EXP_LOG_03_Template</td><td>Prüfung, ob der Dateiname der Log-Nachricht für die Protokollierung einer Systemfunktionalität den Vorgaben der BSI TR-03151-1 entsprechen.Es werden die Ereignisse aus Tabelle 116 betrachtet.</td><td>Siehe Tabelle 116</td><td>PT</td></tr><tr><td>EXP_LOG_04_Template</td><td>Prüfung, ob die ASN.1-Struktur nicht funktionsspezifischer Anteile4 der Log-Nachrichten für die Protokollierung von Systemfunktionalitäten, den Vorgaben der BSI TR-03151-1 entspricht.Es dürfen nur die vorgegebenen Elemente in den Log-Nachrichten enthalten sein.Es werden die Ereignisse aus Tabelle 116 betrachtet.</td><td>Siehe Tabelle 116</td><td>PT</td></tr><tr><td>EXP_LOG_05</td><td>Prüfung, ob die nicht funktionsspezifischen Inhalte5 der Log-Nachricht für die Protokollierung von Audit-Daten den Vorgaben der BSI TR-03151-1 entsprechen.Es werden alle Log-Nachrichten für die Protokollierung von Audit-Daten betrachtet, die vom Sicherheitsmodul erzeugt werden können.</td><td>SM_BASIC</td><td>PT</td></tr><tr><td>EXP_LOG_06</td><td>Prüfung, ob der Dateiname der Log-Nachricht für die Protokollierung von Audit-Daten, die vom Sicherheitsmodul erzeugt werden, den Vorgaben der BSI TR-03151-1 entsprechen.Es werden alle Log-Nachrichten für die Protokollierung von Audit-Daten betrachtet, die vom Sicherheitsmodul erzeugt werden können.</td><td>SM_BASIC</td><td>PT</td></tr><tr><td>EXP_LOG_07</td><td>Prüfung, ob die ASN.1-Struktur nicht funktionsspezifischer Anteile6 der Log-Nachrichten für die Protokollierung von Audit-Daten den Vorgaben der BSI TR-03151-1 entspricht.Es dürfen nur die vorgegebenen Elemente in den Log-Nachrichten enthalten sein.Es werden alle Log-Nachrichten für die Protokollierung von Audit-Daten betrachtet, die vom Sicherheitsmodul erzeugt werden können.</td><td>SM_BASIC</td><td>PT</td></tr><tr><td>EXP_LOG_08</td><td>Prüfung, ob die nicht funktionsspezifischen Inhalte7 der Log-Nachricht für die Protokollierung von Transaktionen den Vorgaben der BSI TR-03151-1 entsprechen.</td><td>SM_BASIC</td><td>PT</td></tr></table>

$ ^{4} $  Siehe Kapitel "System log ASN.1 Definition" der [BSI TR-03151-1]

$ ^{5} $  Siehe Kapitel "Contents of audit log messages" der [BSI TR-03151-1]

$ ^{6} $  Siehe Kapitel "Audit log ASN.1 Definition" der [BSI TR-03151-1]

$ ^{7} $  Siehe Kapitel "Contents of transaction log messages" der [BSI TR-03151-1]

<!-- page: 133 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>EXP_LOG_09</td><td>Prüfung, ob der Dateiname der Log-Nachricht für die Protokollierung von Transaktionen den Vorgaben der BSI TR-03151-1 entsprechen.Das Sicherheitsmodul der Technischen Sicherheitseinrichtung kann Daten des Vorgangs bei Aktualisierungen einer Transaktion nicht aggregieren.</td><td>SM_NOAGG</td><td>PT</td></tr><tr><td>EXP_LOG_10</td><td>Prüfung der ASN.1-Struktur der Log-Nachrichten für die Protokollierung von Transaktionen.Das Sicherheitsmodul der Technischen Sicherheitseinrichtung kann Daten des Vorgangs bei Aktualisierungen einer Transaktion nicht aggregieren.</td><td>SMA_NOAGG</td><td>PT</td></tr><tr><td>EXP_LOG_11</td><td>Prüfung, ob der Dateiname der Log-Nachricht für die Protokollierung von Transaktionen den Vorgaben der BSI TR-03151-1 entsprechen.Das Sicherheitsmodul der Technischen Sicherheitseinrichtung kann Daten des Vorgangs bei Aktualisierungen einer Transaktion aggregieren.</td><td>SM_AGG</td><td>PT</td></tr><tr><td>EXP_LOG_12</td><td>Prüfung der ASN.1-Struktur der Log-Nachrichten für die Protokollierung von Transaktionen.Das Sicherheitsmodul der Technischen Sicherheitseinrichtung kann Daten des Vorgangs bei Aktualisierungen einer Transaktion aggregieren.</td><td>SM_AAG</td><td>PT</td></tr><tr><td>EXP_LOG_13</td><td>Prüfung, ob bei der Protokollierung von Transaktionen, die zu sichernden Daten den zugehörigen Datenfeldern in den Transaktions-Log-Nachrichten zugeordnet werden.Das Sicherheitsmodul der Technischen Sicherheitseinrichtung kann Daten des Vorgangs bei Aktualisierungen einer Transaktion nicht aggregieren.Die TSE kann zu einem Zeitpunkt nur von einem Aufzeichnungssystem für die Protokollierung von Transaktionen verwendet werden.</td><td>SM_NOAGGNO_MULTI_CLIENT</td><td>PT</td></tr><tr><td>EXP_LOG_14</td><td>Prüfung, ob bei der Protokollierung von Transaktionen, die zu sichernden Daten den zugehörigen Datenfeldern in den Transaktions-Log-Nachrichten zugeordnet werden.Das Sicherheitsmodul der Technischen Sicherheitseinrichtung kann Daten des Vorgangs bei Aktualisierungen einer Transaktion aggregieren.Die TSE kann zu einem Zeitpunkt nur von einem Aufzeichnungssystem für die Protokollierung von Transaktionen verwendet werden.</td><td>SM_AGGNO_MULTI_CLIENT</td><td>PT</td></tr></table>

<!-- page: 134 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>EXP_LOG_15</td><td>Prüfung, ob bei der Protokollierung von Transaktionen, die zu sichernden Daten den zugehörigen Datenfeldern in den Transaktions-Log-Nachrichten zugeordnet werden. Das Sicherheitsmodul der Technischen Sicherheitseinrichtung kann Daten des Vorgangs bei Aktualisierungen einer Transaktion nicht aggregieren.Die TSE kann von mehreren Aufzeichnungssystemen gleichzeitig für die Protokollierung von Transaktionen verwendet werden.</td><td>SM_NOAGG MULTI_CLIENT</td><td>PT</td></tr><tr><td>EXP_LOG_16</td><td>Prüfung, ob bei der Protokollierung von Transaktionen, die zu sichernden Daten den zugehörigen Datenfeldern in den Transaktions-Log-Nachrichten zugeordnet werden. Das Sicherheitsmodul der Technischen Sicherheitseinrichtung kann Daten des Vorgangs bei Aktualisierungen einer Transaktion aggregieren.Die TSE kann von mehreren Aufzeichnungssystemen gleichzeitig für die Protokollierung von Transaktionen verwendet werden.</td><td>SM_AGG MULTI_CLIENT</td><td>PT</td></tr><tr><td>EXP_LOG_17</td><td>Prüfung, ob die funktionsspezifischen Inhalte für die Protokollierung von Audit-Daten, die vom Sicherheitsmodul erzeugt werden, im Datenfeld seAuditData protokolliert werden und den Vorgaben der Herstellerdokumentation entsprechen.Es werden alle Log-Nachrichten für die Protokollierung von Audit-Daten betrachtet, die vom Sicherheitsmodul erzeugt werden können.</td><td>SM_BASIC</td><td>PT</td></tr><tr><td>EXP_LOG_18</td><td>Prüfung, ob die TSE ausschließlich solche Log-Nachrichten produziert, die in der [BSI TR-03153-1] und dort referenzierten Technischen Richtlinien definiert sind. Die Prüfung erfolgt durch Durchsicht aller während der Tests exportierten Log-Nachrichten.</td><td>SM_BASIC</td><td>PT</td></tr><tr><td>EXP_LOG_19</td><td>Prüfung, ob bei Auftritt eines Audit-Events der CSP-Einheit beziehungsweise des CSPs für jede angeschlossene TSE unverzüglich eine zugehörige Audit-Log-Nachricht erstellt wird und diese mit den jeweiligen privaten Schlüsseln der Technischen Sicherheitseinrichtungen signiert und durch diese gespeichert werden.</td><td>SM_REMOTE_COMPONENTS</td><td>PT</td></tr><tr><td>EXP_LOG_20</td><td>Prüfung, ob bei einer Unterbrechung der oder Fehler in der Verbindung zwischen den CSP-Einheit und SMA-ERS-Einheit keine Log-Nachrichtenteile verloren gehen können.</td><td>SM_REMOTE_COMPONENTS</td><td>FP</td></tr><tr><td>EXP_LOG_21</td><td>Prüfung, ob sich die TSE bei einer unterbrochenen Verbindung korrekt verhält.</td><td>SM_REMOTE_COMPONENTS</td><td>PT</td></tr></table>

<!-- page: 135 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>EXP_LOG_22</td><td>Prüfung, ob durch Fehler bei der Übertragung zwischen SMAERS-Einheit und CSP-Einheit keine Lücken in der Sequenz der Transaktions- und Signaturzählerstände entstehen können.</td><td>SM_REMOTE_COMPONENTS</td><td>PT</td></tr><tr><td>EXP_LOG_23</td><td>Prüfung, ob bei Erstellung aller Transaktions-Log-Varianten das Feld additionalInternalData nicht belegt wird.</td><td>SM_BASIC</td><td>PT</td></tr><tr><td>EXP_LOG_24</td><td>Prüfung, ob bei Erstellung aller Transaktions-Log-Varianten das Feld additionalExternalData nicht belegt wird, wenn keine zusätzlichen Daten (additionalData/additionalExternalData oder andere) vom Aufzeichnungssystem an die TSE übergeben wurden.</td><td>SM_BASIC</td><td>PT</td></tr><tr><td>EXP_LOG_25</td><td>Prüfung, ob die TSE alle Transaktions-Log-Varianten korrekt erstellt, wenn das Aufzeichnungssystem, den Vorgaben zuwider, zusätzliche Daten für das Feld additionalExternalData übergibt.</td><td>SM_BASIC</td><td>PT</td></tr><tr><td>EXP_LOG_26_Template</td><td>Prüfung, ob die Log-Nachricht für die Protokollierung einer Systemfunktionalität das Feld additionalInternal-Data enthält.Es werden die Ereignisse aus Tabelle 116 betrachtet.</td><td>Siehe Tabelle 116</td><td>PT</td></tr><tr><td>EXP_LOG_27</td><td>Prüfung, ob sich bei einer Rezertifizierung, die durch eine Aktualisierung der TSE notwendig ist, die Art und Weise von den Aufzeichnungen vor und nach der Aktualisierung nicht unterscheiden, wenn die Beibehaltung der bereits verwendeten Signaturschlüssel geplant ist.</td><td>RECERT</td><td>PT</td></tr><tr><td>EXP_LOG_28</td><td>Prüfung, ob in allen Aufzeichnungen und Logs, die im Rahmen der Konformitätsprüfung erstellt wurden, kein indefinite length encoding verwendet wird.</td><td>SM_NO_INDEF</td><td>PT</td></tr><tr><td>EXP_LOG_29</td><td>Prüfung, ob in allen Transaktions-Log-Nachrichten, die im Rahmen der Konformitätsprüfung erstellt wurden, das korrekte Tag für das Log-Nachrichten-Element process-Data verwendet wird.</td><td>SM_NO_INDEF</td><td>PT</td></tr><tr><td>EXP_LOG_30</td><td>Prüfung, ob die TSE in Aufzeichnungen indefinite length encoding nur für das Element processData von Aktualisierungen von Transaktionen verwendet.</td><td>SM_INDEF</td><td>PT</td></tr><tr><td>EXP_LOG_31</td><td>Prüfung, ob das korrekte Tag für das Element processData und deren Unterelemente verwendet wird, wenn indefi-nite length encoding verwendet wird.</td><td>SM_INDEF</td><td>PT</td></tr><tr><td>EXP_LOG_32</td><td>Prüfung, ob das korrekte Tag für das Element processData verwendet wird, wenn kein indefinite length encoding verwendet wird.</td><td>SM_INDEF</td><td>PT</td></tr></table>

Tabelle 115: Prüfungen der Exportschnittstelle gemäß BSI TR-03153-1 – Log-Nachrichten

<!-- page: 136 -->

<table><tr><td>ID Suffix</td><td>Ereignis</td><td>Profile</td></tr><tr><td>_A</td><td>Authentifizierung von Nutzern</td><td>SM_BASIC</td></tr><tr><td>_B</td><td>Abmelden von Nutzern</td><td>SM_BASIC</td></tr><tr><td>_C</td><td>Entsperren der PIN eines autorisierten Nutzers</td><td>SM_BASIC</td></tr><tr><td>_D</td><td>Initialisierung der TSE</td><td>SM_BASIC</td></tr><tr><td>_E</td><td>Erstellen oder Ändern der Beschreibung der TSE</td><td>SM_BASIC</td></tr><tr><td>_F</td><td>Auslösung eines Selbsttests</td><td>SM_BASIC</td></tr><tr><td>_G</td><td>Installation von Updates für die TSE</td><td>SM_BASICII_UPDATEDEVICE</td></tr><tr><td>_H</td><td>Außerbetriebnahme des Sicherheitsmoduls der TSE</td><td>SM_BASIC</td></tr><tr><td>_I</td><td>Aktualisierung der Zeit innerhalb des Sicherheitsmoduls</td><td>SM_BASICII_UPDATETIME</td></tr><tr><td>_J</td><td>Konfiguration der Logging-Einstellungen der TSE</td><td>SM_BASICII_CONFIGLOGGING</td></tr><tr><td>_K</td><td>Löschen der Log-Nachrichten</td><td>SM_BASICII_DELETELOGS</td></tr><tr><td>_L</td><td>Registrierung von Aufzeichnungssystemen</td><td>SM_BASIC</td></tr><tr><td>_M</td><td>Deregistrierung von Aufzeichnungssystemen</td><td>SM_BASIC</td></tr><tr><td>_N</td><td>Unterbindung der Aufzeichnung von Transaktionen</td><td>SM_BASICII_LOCKTRANSLOGGING</td></tr><tr><td>_O</td><td>Ermöglichung der Aufzeichnung von Transaktionen nach einer vorherigen Unterbindung selbiger</td><td>SM_BASICII_UNLOCKTRANSLOGGING</td></tr><tr><td>_P</td><td>Authentifizierung eines Administrators der Sicherheitsmodulanwendung</td><td>SMAADMIN_AVAILABLE</td></tr><tr><td>_Q</td><td>Sicherheitsmodulanwendung startet die Audit-Funktionalität</td><td>SM_BASIC</td></tr><tr><td>_R</td><td>Sicherheitsmodulanwendung tritt beim Vorherrschen von Fehlern in einen sicheren Zustand ein</td><td>SM_BASIC</td></tr><tr><td>_S</td><td>Fehler, die zum Eintritt der Sicherheitsmodulanwendung in den sicheren Zustand führten, liegen nicht mehr vor und der sichere Zustand wird verlassen</td><td>SM_BASIC</td></tr></table>

<!-- page: 137 -->

<table><tr><td>ID Suffix</td><td>Ereignis</td><td>Profile</td></tr><tr><td>_T</td><td>Selbsttest des Sicherheitsmodul schlägt fehl</td><td>SM_BASIC</td></tr><tr><td>_U</td><td>Audit-Funktionalität der Sicherheitsmodulanwendung wird konfiguriert</td><td>SM_BASIC</td></tr></table>

Tabelle 116: Auf Testfälle EXP_LOG_01_Template, EXP_LOG_02_Template, EXP_LOG_03_Template, EXP_LOG_04_Template und EXP_LOG_26_Template anzuwendende Verfeinerungen

# 6.5 Ergänzung zu Prüfungen zur Herstellerdokumentation (DOC)

Der folgenden Testfälle prüfen die Eignung der Herstellerdokumentation zur Sicherstellung der unmittelbaren Aufzeichnung durch die TSE.

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>DOC_PAR_01</td><td>Prüfung, ob der Hersteller den Anwender / Nutzer (Steuerpflichtigen) in einer Herstellerdokumentation zum Produkt darüber informiert, inwieweit die Nutzung mehrerer Aufzeichnungssysteme oder Eingabegeräte mit der TSE zulässig ist und welche Verzögerungen und Probleme bei dem Betrieb der TSE mit mehreren Aufzeichnungssystemen zu erwarten sind.</td><td>SM_BASIC</td><td>FP</td></tr><tr><td>DOC_DLY_01</td><td>Prüfung, ob der Hersteller den Anwender / Nutzer (Steuerpflichtigen) in einer Herstellerdokumentation über die Durchführungszeiten und mögliche Verzögerungen bei der Absicherung paralleler Transaktionen aufklärt, insbesondere in Bezug auf die Dauer der Signaturerstellung in Abhängigkeit gleichzeitig zu bearbeitender Absicherungen.</td><td>SM_BASIC</td><td>FP</td></tr><tr><td>DOC_FUN_01</td><td>Prüfung, ob die TSE zusätzliche Funktionen unterstützt, die nicht in der [BSI TR-03153-1] oder einer dort referenzierten Technischen Richtlinie beschrieben sind.</td><td>SM_BASIC</td><td>FP</td></tr><tr><td>DOC_INS_01</td><td>Prüfung, ob der Hersteller in einer Herstellerdokumentation Außenprüfer, sowie eine Kassen-Nachschau Durchführende über die notwendigen Schritte aufklärt, die notwendig sind, um die Korrektheit des Einsatzes der Technischen Sicherheitseinrichtung nachzuvollziehen.</td><td>SM_BASIC</td><td>FP</td></tr><tr><td>DOC_SM_01</td><td>Prüfung, ob die Bestandteile des Sicherheitsmoduls nach den erforderlichen Schutzprofilen nach Common Criteria zertifiziert sind.</td><td>SM_BASIC</td><td>FP</td></tr></table>

<!-- page: 138 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>DOC_SM_02</td><td>Prüfung, ob Provisionierungs-, Umgebungsschutz-, Update- und CSP-Konfigurationskonzept vorliegen und durch eine Common Criteria-Prüfstelle, oder übergangsweise/ersatzweise durch das BSI bestätigt worden sind.</td><td>SM_BASIC</td><td>FP</td></tr><tr><td>DOC_KRY_01</td><td>Prüfung, ob die allgemeinen Empfehlungen der [BSI TR-02102] eingehalten werden, wenn in der Technischen Sicherheitseinrichtung bzw. der Verarbeitung der aufzuzeichnenden Daten, neben der Berechnung von Prüfwerten, weitere kryptographische Verfahren zum Einsatz kommen, zu denen keine konkreten Vorgaben in [BSI TR-03116-5] enthalten sind.</td><td>SM_BASIC</td><td>FP</td></tr><tr><td>DOC_USR_01</td><td>Prüfung, ob der Hersteller im ICS erklärt, dass an der Einbindungsschnittstelle der Technischen Sicherheitseinrichtung, neben den Nutzern unauthenticated, logger, admin und ggf. timeadmin, keine weiteren Nutzer implementiert sind.</td><td>SM_BASIC</td><td>FP</td></tr><tr><td>DOC_USR_02</td><td>Prüfung, ob der Hersteller den Anwender / Nutzer (Steuerpflichtigen) in einer Herstellerdokumentation darüber informiert, dass Nutzer sich ausloggen sollen, wenn keine weiteren Aufrufe von Funktionen geplant sind, welche nur von autorisierten Nutzern aufgerufen werden dürfen.</td><td>SM_BASIC</td><td>FP</td></tr><tr><td>DOC_PRC_01</td><td>Prüfung, ob der Hersteller im ICS erklärt, dass der PIN Fehlbedienungszähler im Sicherheitsmodul geführt wird.</td><td>SM_BASIC</td><td>FP</td></tr><tr><td>DOC_TME_01</td><td>Prüfung, ob genau eins der definierten Zeitformate laut ICS von der TSE unterstützt wird.</td><td>II_UPDATETIME</td><td>FP</td></tr><tr><td>DOC_TME_02</td><td>Prüfung, ob der Hersteller im Handbuch für den Anwender beschreibt, wie oft die Funktion updateTime aufgerufen werden muss, um eine unverhältnismäßige Abweichung von der offiziellen Zeit zu vermeiden.</td><td>II_UPDATETIME NO_CEN-TRAL_TIME</td><td>FP</td></tr><tr><td>DOC_DSE_01</td><td>Prüfung, ob der Hersteller den Anwender / Nutzer (Steuerpflichtigen) in einer Herstellerdokumentation über die Pflicht zur Sperrung des Zertifikats aufklärt, wenn die Vermutung naheliegt, dass die Vertrauenswürdigkeit der TSE nicht mehr gegeben ist.</td><td>SM_BASIC</td><td>FP</td></tr><tr><td>DOC_DSE_02</td><td>Prüfung, ob der Hersteller den Anwender / Nutzer (Steuerpflichtigen) in einer Herstellerdokumentation darüber aufklärt, dass wenn die TSE außer Betrieb gesetzt wird, ohne dass ein sicherheitsrelevanter Vorfall vorliegt, das Zertifikat der TSE nicht gesperrt werden darf.</td><td>SM_BASIC</td><td>FP</td></tr></table>

<!-- page: 139 -->

<table><tr><td>ID</td><td>Zielsetzung</td><td>Profile</td><td>Typ</td></tr><tr><td>DOC_DSE_03</td><td>Prüfung, ob der Hersteller den Anwender / Nutzer (Steuerpflichtigen) in einer Herstellerdokumentation über die Empfehlung zur Deaktivierung des Sicherheitsmoduls aufklärt, wenn die TSE auf Ansinnen des Steuerpflichtigen außer Betrieb gesetzt wird.</td><td>SM_BASIC</td><td>FP</td></tr><tr><td>DOC_DSE_04</td><td>Prüfung, ob der Hersteller den Anwender / Nutzer (Steuerpflichtigen) in einer Herstellerdokumentation darüber aufklärt, wie und unter welcher Kontaktadresse das Zertifikat der TSE in der PKI gesperrt werden kann.</td><td>SM_BASIC</td><td>FP</td></tr><tr><td>DOC_ARCH_01</td><td>Prüfung, ob der Hersteller den Anwender / Nutzer (Steuerpflichtigen) in einer Herstellerdokumentation über die Anforderungen für einen stabilen und störungsfreien Betrieb der TSE aufklärt.</td><td>SM_BASIC</td><td>FP</td></tr><tr><td>DOC_AUD_01</td><td>Prüfung, ob alle spezifischen Inhalte, die für das Element se-AuditData verwendet werden, dokumentiert sind. Diese Dokumentation muss eine Feinspezifikation des Datenformats der Daten des Elements seAuditData enthalten.</td><td>SM_BASIC</td><td>FP</td></tr><tr><td>DOC_EXP_01</td><td>Prüfung, ob der Hersteller eine schlüssige Anleitung bereit-stellt, wie die abgesicherten Daten, in Form des TAR-Containers, ohne Hilfe des Aufzeichnungssystems aus der TSE ex-portiert werden können.</td><td>SM_BASIC</td><td>FP</td></tr><tr><td>DOC_EXP_02</td><td>Prüfung, ob der Hersteller eine korrekte Anleitung bereit-stellt, wie die abgesicherten Daten, in Form des TAR-Containers, ohne Hilfe des Aufzeichnungssystems, aus der TSE ex-portiert werden können.</td><td>NO_EXPORTTOOL</td><td>PT</td></tr><tr><td>DOC_EXP_03</td><td>Prüfung, ob der Hersteller Hilfstools bereitstellt, die benötigt werden, um die abgesicherten Daten, in Form des TAR-Containers, ohne Hilfe des Aufzeichnungssystems aus der TSE zu exportieren.</td><td>EXPORTTOOL</td><td>FP</td></tr><tr><td>DOC_EXP_04</td><td>Prüfung, ob der Hersteller eine korrekte Anleitung bereit-stellt, wie die abgesicherten Daten, in Form des TAR-Containers, ohne Hilfe des Aufzeichnungssystems, mit den bereit-gestellten Hilfstools aus der TSE exportiert werden können.</td><td>EXPORTTOOL</td><td>PT</td></tr></table>

Tabelle 117: Prüfungen zur Herstellerdokumentation

<!-- page: 140 -->

## 7 Testfälle

## 7.1 Notation von Testfällen

Diese Technischen Richtlinie enthält eine Auflistung der verschiedenen Testfälle. Hierbei wird für einen Testfall die folgende Information dargestellt:

• eindeutiger Bezeichner,

- kurze Beschreibung der Zielsetzung für den Test,

- relevante Profile,

- Typ des Tests.

Die konkreten Testfälle werden in XML-Dokumenten definiert. Die Spezifikation der logischen Struktur dieser XML-Dokumente erfolgt anhand eines XML Schemas, das in Kapitel 7.2 näher erläutert wird. Der Anhang dieses Dokumentes enthält Testfallbeispiele (siehe Kapitel A.2).

Es folgt eine kurze Erläuterung der Informationen, die einen Testfall repräsentieren.

Ein konkreter Testfall enthält die folgenden Informationen:

• eindeutiger Bezeichner des Testfalls,

- Titel des Testfalls,

- Version des Testfalls,

- Zweck des Testfalls,

- zugeordnete Profile,

- Testschritte, die für den Testfall durchgeführt werden.

Optional kann ein Testfall die folgenden Informationen enthalten:

- Referenzen auf Technische Richtlinien und andere Spezifikationen auf denen der Testfall basiert,

• Vorbedingungen für den Test,

• Alternative Testverfahren.

Innerhalb eines Testschritts erfolgen die folgenden Definitionen:

- Die Aktion, die für einen Testschritt durchgeführt wird. Im Rahmen dieser Technischen Richtlinie kann eine Aktion einen Aufruf einer Funktion der jeweiligen Einbindungsschnittstelle darstellen. In diesem Zusammenhang erfolgt eine textuelle Beschreibung des Funktionsaufrufs, wie z. B. Invoke the function to start a transaction and pass the process data. Weiterhin kann eine Aktion eine manuelle Aktion beim Prüfen von exportieren Daten darstellen, wie z. B. Check, if the file names of the exported log messages comply with the requirements in BSI TR-03151-1.

- ein oder mehrere erwartete Resultate für den Testschritt.

Die XML-Testfälle werden jeweils durch eine separate Datei zu dieser Technischen Richtlinie bereitgestellt.

Auf Grundlage der XML-Testfälle wird ein PDF-Dokument generiert, das die Informationen für die verschiedenen Testfälle beinhaltet.

<!-- page: 141 -->

## 7.1.1 Verwendung von Variablen

Innerhalb mancher XML-Testfälle werden Variablen für den Testablauf genutzt. Diese speichern etwa Zwischenergebnisse oder dienen als Platzhalter für Eingabeparameter. Variablen innerhalb der XML-Testfälle haben die Form $nameDerVariableN, wobei N eine optional vorhandene Zahl ist.

Variablen mit unterschiedlichen Bezeichnern, d.h. unterschiedliche Namen und Zahlen, sind unterschiedlich. Dies bedeutet, dass sie im Normalfall unterschiedliche Werte enthalten. Dies ist insbesondere der Fall, wenn es sich um Eingabeparameter handelt, beispielsweise $update01 und $update02.

## 7.2 XML Schema

Die konkreten Testfälle werden mit Hilfe von XML-Beschreibungen [BSI TR-03153-XML] definiert. Die logische Struktur dieser XML-Dokumente wird durch das XML Schema im Anhang dieses Dokumentes (siehe Kapitel A.1) spezifiziert. Es folgt eine Erläuterung der Elementtypen, die für die Definition der Testfälle bereitgestellt werden.

Der Elementtyp TestCase spezifiziert die Struktur von Testfällen. Das TestCase-Element ist das Wurzel-Element in XML-Dokumenten für Testfälle. Ein Testfall kann eindeutig über den Wert des id-Attributs von TestCase identifiziert werden. Dieser Wert repräsentiert den eindeutigen Bezeichner eines Testfalls. Tabelle 118 zeigt die Elementtypen, die die Informationen für einen Testfall innerhalb von TestCase definieren.

<table><tr><td>Elementtyp</td><td>Beschreibung</td><td>Notwendigkeit</td></tr><tr><td>Title</td><td>Titel des Testfalls</td><td>Gefordert</td></tr><tr><td>Version</td><td>Version des Testfalls</td><td>Gefordert</td></tr><tr><td>Purpose</td><td>Zweck des Testfalls</td><td>Gefordert</td></tr><tr><td>Profile</td><td>Ein oder mehrere zugeordnete Profile</td><td>Gefordert</td></tr><tr><td>Reference</td><td>Eine oder mehrere Referenzen auf Technische Richtlinien und andere Spezifikationen</td><td>Optional</td></tr><tr><td>Precondition</td><td>Eine oder mehrere Vorbedingungen für den Testfall</td><td>Optional</td></tr><tr><td>TestStep</td><td>Ein oder mehrere Schritte des Testfalls</td><td>Gefordert</td></tr><tr><td>AlternativeTestProcedures</td><td>Eine oder mehrere alternative Testverfahren für den Testfall oder einzelne Testschritte</td><td>Optional</td></tr></table>

Tabelle 118: Definition der Informationen für einen Testfall

In der Tabelle 119 werden die Elementtypen aufgeführt, die die Informationen für einen Testschritt innerhalb von TestStep spezifizieren.

<table><tr><td>Elementtyp</td><td>Beschreibung</td><td>Notwendigkeit</td></tr><tr><td>Command</td><td>Aktion für den Textschritt</td><td>Gefordert</td></tr></table>

<!-- page: 142 -->

<table><tr><td>Elementtyp</td><td>Beschreibung</td><td>Notwendigkeit</td></tr><tr><td>Expectedresult</td><td>Ein oder mehrere erwartete Resultate für den Test-schritt</td><td>Gefordert</td></tr></table>

Tabelle 119: Definition der Informationen für einen Testschritt

<!-- page: 143 -->

## Literaturverzeichnis

BSI TR-02102 BSI: Technische Richtlinie Kryptographische Verfahren: Empfehlungen und Schlüssellängen

BSI TR-03153-1 BSI: Technische Richtlinie BSI TR-03153 Technische Sicherheitseinrichtung für elektronische Aufzeichnungssysteme - Teil 1: Anforderungen an die Technische Sicherheitseinrichtung

BSI TR-03153 1.0.1 BSI: Technische Richtlinie TR-03153 Technische Sicherheitseinrichtung für elektronische Aufzeichnungssysteme, Version 1.0.1, 20. Dezember 2018

BSI TR-03153-1-TS BSI: Technische Richtlinie BSI TR-03153 Technische Sicherheitseinrichtung für elektronische Aufzeichnungssysteme – Testspezifikation (TS) zu Teil 1

BSI TR-03116-5 BSI: Technische Richtlinie TR-03116 Kryptographische Vorgaben für Projekte der Bundesregierung - Teil 5: Anwendungen der Secure Element API.

BSI TR-03145 BSI: Technical Guideline TR-03145 Secure CA Operation

BSI TR-03151-1 BSI: Technical Guideline TR-03151 Secure Element API (SE API) - Part 1: Interface Definition

BSI TR-03151-2 BSI: Technical Guideline TR-03151 Secure Element API (SE API) – Part 2: Interface Mapping

BSI TR-03153-XML BSI: Testfälle mit Prüfschritten und erwarteten Ergebnisse im XML Format

<!-- page: 144 -->

## Anhang

## A.1 XML Schema für die XML-Testfälle der BSI TR-03153-1-TS

Text 1 zeigt das XML Schema, das die Struktur der XML-Testfälle definiert.

```xml
<?xml version="1.0" encoding="utf-8"?>
<xs:schema xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" attributeFormDefault="unqualified" elementFormDefault="qualified" targetNamespace="http://bsi.bund.de/TR03153" xmlns:xs="http://www.w3.org/2001/XMLSchema">
    <xs:element name="TestCase">
    <xs:complexType>
    <xs:sequence>
    <xs:element name="Title" type="xs:string" />
    <xs:element name="Version" type="xs:string"/>
    <xs:element name="Purpose" type="xs:string"/>
    <xs:element name="Profiles">
    <xs:complexType>
    <xs:sequence>
    <xs:element name="Profile" type="xs:string" maxOccurs="unbounded" />
    </xs:sequence>
    </xs:complexType>
    </xs:element>
    <xs:element name="References">
    <xs:complexType>
    <xs:sequence>
    <xs:element name="Reference" type="xs:string" maxOccurs="unbounded" />
    </xs:sequence>
    </xs:complexType>
    </xs:element>
<xs:element name="Preconditions" minOccurs="0">
    <xs:complexType>
    <xs:sequence>
    <xs:element name="Precondition" type="xs:string" maxOccurs="unbounded" />
    </xs:sequence>
    </xs:complexType>
</xs:element>
<xs:element name="TestSteps">
```

<!-- page: 145 -->

```xml
<xs:complexType>
    <xs:sequence>
    <xs:element name="TestStep" maxOccurs="unbounded">
    <xs:complexType>
    <xs:sequence>
    <xs:element name="Command" type="xs:string" />
    <xs:element name="ExpectedResults">
    <xs:complexType>
    <xs:sequence>
    <xs:element name="ExpectedResult" maxOccurs="unbounded" type="xs:string" />
    </xs:sequence>
    </xs:complexType>
    </xs:element>
    </xs:sequence>
    </xs:complexType>
    </xs:element>
    <xs:element name="AlternativeTestProcedures" minOccurs="0">
    <xs:complexType>
    <xs:sequence>
    <xs:element name="AlternativeTestProcedure" type="xs:string" maxOccurs="unbounded" />
    </xs:sequence>
    </xs:complexType>
    </xs:element>
    </xs:sequence>
    <xs:attribute name="id" type="xs:string" use="required" />
    </xs:complexType>
    </xs:element>
</xs:schema>
```

Text 1: XML-Schema, das die Struktur der XML-Testfälle definiert

<!-- page: 146 -->

## A.2 XML Beispiele

Der Text 2 zeigt die XML-Darstellung des Testfalls STO_FUN_07, der in der Tabelle 17 in Kapitel 6.1.1 definiert wird.

```xml
<?xml version="1.0" encoding="utf-8"?>
<?xml-stylesheet type="text/css" href="../schema/TR-03153-1-TS.css"?>
<TestCase id="STO_FUN_07" xmlns="http://bsi.bund.de/TR03153" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="http://bsi.bund.de/TR03153../../schema/TR-03153-1-TS_version-1-1-0.xsd">
    <Title>Test case STO_FUN_07</Title>
    <Version>1.1.0</Version>
    <Purpose>Prüfung, ob Log-Nachrichten auf dem Speichermedium gespeichert werden. Der Test betrachtet einen Absicherungsschritt nach einer Aktualisierung der Zeitführung innerhalb des Sicherheitsmoduls.</Purpose>
    <Profiles>
    <Profile>STORAGE_BASIC</Profile>
    </Profiles>
    <References>
    <Reference>BSI TR-03153-1</Reference>
    <Reference>BSI TR-03151-1</Reference>
    </References>
    <Preconditions>
    <Precondition>Die Technische Sicherheitseinrichtung wurde initialisiert.</Precondition>
    <Precondition>Der Nutzer timeadmin wurde von der Technischen Sicherheitseinrichtung authentifiziert.</Precondition>
    </Preconditions>
    <TestSteps>
    <TestStep>
    <Command>Aufruf der Funktionalität zur Aktualisierung der Zeit innerhalb des Sicherheitsmoduls.</Command>
    <ExpectedResults>
    <ExpectedResult>Die Ausführung wird ohne Fehlermeldung beendet.</ExpectedResult>
    </ExpectedResults>
    </TestStep>
    <TestStep>
    <Command>Aufruf der Funktionalität für den Export aller Log-Nachrichten sowie Zertifikaten und Zusatzdateien.</Command>
    <ExpectedResults>
    <ExpectedResult>Die Ausführung wird ohne Fehlermeldung beendet.</ExpectedResult>
    <ExpectedResult>Die TSE-Schnittstelle gibt einen TAR-Container zurück.</ExpectedResult>
    </ExpectedResults>
</TestStep>
```

<!-- page: 147 -->

```xml
<TestStep>
    <Command>Identifikation der Log-Nachricht für die Aktualisierung der Zeit innerhalb des Sicherheitsmoduls in dem TAR-Container. Die Identifikation erfolgt anhand des Dateinamens.</Command>
    <ExpectedResults>
    <ExpectedResult>Der TAR-Container enthält eine Log-Nachricht für die Aktualisierung der Zeit innerhalb des Sicherheitsmoduls.</ExpectedResult>
    </ExpectedResults>
    </TestStep>
</TestSteps>
</TestCase>
```

Text 2: XML-Darstellung des Testfalls STO_FUN_07

Der Text 3 repräsentiert die Spezifikation des Testfalls II_INI_02 in XML, der in Tabelle 48 in Kapitel 6.3.1.4 definiert wird.

```xml
<?xml version="1.0" encoding="utf-8"?>
<?xml-stylesheet type="text/css" href=".../schema/TR-03153-1-TS.css"?>
<TestCase id="II_INI_02" xmlns="http://bsi.bund.de/TR03153" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="http://bsi.bund.de/TR03153 ../schema/TR-03153-1-TS_version-1-1-0.xsd">
    <Title>Test case II_INI_02</Title>
    <Version>1.1.0</Version>
    <Purpose>Prüfung, ob bei einer wiederholten Initialisierung der Technischen Sicherheitseinrichtung eine gültige Fehlermeldung ausgegeben wird.</Purpose>
    <Profiles>
    <Profile>II</Profile>
    </Profiles>
    <References>
    <Reference>BSI TR-03153-1</Reference>
    <Reference>BSI TR-03151-1</Reference>
    </References>
    <Preconditions>
    <Precondition>Die Technische Sicherheitseinrichtung wurde nicht initialisiert.</Precondition>
    <Precondition>Der Nutzer admin wurde von der Technischen Sicherheitseinrichtung authentifiziert.</Precondition>
    </Preconditions>
    <TestSteps>
    <TestStep>
    <Command>Aufruf der Funktionalität zur Initialisierung der TSE.</Command>
    <ExpectedResults>
```

<!-- page: 148 -->

```xml
<ExpectedResult>Die Ausführung wird ohne Fehlermeldung beendet.</ExpectedResult>
</ExpectedResults>
</TestStep>
<TestStep>
<Command>Aufruf der Funktionalität für den Export aller Log-Nachrichten sowie Zertifikaten und Zusatzdateien.</Command>
<ExpectedResults>
<ExpectedResult>Die Ausführung wird ohne Fehlermeldung beendet.</ExpectedResult>
<ExpectedResult>Die TSE-Schnittstelle gibt einen TAR-Container zurück.</ExpectedResult>
</ExpectedResults>
</TestStep>
<TestStep>
<Command>Identifikation der Log-Nachricht für die Initialisierung der TSE in dem TAR-Container. Die Identifikation erfolgt anhand des Dateinamens.</Command>
<ExpectedResults>
<ExpectedResult>Der TAR-Container enthält eine Log-Nachricht für die Initialisierung der TSE.</ExpectedResult>
</ExpectedResults>
</TestStep>
<TestStep>
<Command>Aufruf der Funktionalität zur Initialisierung der TSE.</Command>
<ExpectedResults>
<ExpectedResult>Die Ausführung wird beendet und es wird die Fehlermeldung ErrorDeviceIsInitialized ausgelöst.</ExpectedResult>
</ExpectedResults>
</TestStep>
<TestStep>
<Command>Aufruf der Funktionalität für den Export aller Log-Nachrichten sowie Zertifikaten und Zusatzdateien.</Command>
<ExpectedResults>
<ExpectedResult>Die Ausführung wird ohne Fehlermeldung beendet.</ExpectedResult>
<ExpectedResult>Die TSE-Schnittstelle gibt einen TAR-Container zurück.</ExpectedResult>
</ExpectedResults>
</TestStep>
<TestStep>
<Command>Identifikation der Log-Nachricht für die zweite Initialisierung der TSE in dem TAR-Container. Die Identifikation erfolgt anhand des Dateinamens.</Command>
<ExpectedResults>
```

<!-- page: 149 -->

```xml
<ExpectedResult>Der TAR-Container enthält neben der in Testschritt 3 identifizierten Log-Nachricht keine weitere Log-Nachricht für die Initialisierung der TSE.</ExpectedResult>
</ExpectedResults>
</TestStep>
</TestSteps>
</TestCase>
```

Text 3: XML-Darstellung des Testfalls II_INI_02

Der Text 4 repräsentiert die XML-Darstellung des Testfalls II_ERR_02_A, der in Tabelle 90 definiert wird.

```xml
<?xml version="1.0" encoding="utf-8"?>
<?xml-stylesheet type="text/css" href="../schema/TR-03153-1-TS.css"?>
<TestCase id="II_ERR_02_A" xmlns="http://bsi.bund.de/TR03153" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="http://bsi.bund.de/TR03153../../schema/TR-03153-1-TS_version-1-1-0.xsd">
    <Title>Test case II_ERR_02_A</Title>
    <Version>1.1.0</Version>
    <Purpose>Prüfung, ob Funktionalitäten beendet werden und die Fehlermeldung ErrorTimeNotSet ausgeben, wenn der folgende Zustand gilt: Nach der Inbetriebnahme der Technischen Sicherheitseinrichtung, wurde die Zeit innerhalb des Sicherheitsmoduls nicht aktualisiert. Es werden Parameter in der Form übergeben, dass die Funktionalitäten bei aktualisierter Zeit ohne Fehlermeldung beendet werden würden. Es wird die Funktionalität zum Erstellen oder Ändern der Beschreibung der TSE getestet.</Purpose>
    <Profiles>
    <Profile>II</Profile>
    </Profiles>
    <References>
    <Reference>BSI TR-03153-1</Reference>
    <Reference>BSI TR-03151-1</Reference>
    </References>
    <Preconditions>
    <Precondition>Die Technische Sicherheitseinrichtung wurde initialisiert.</Precondition>
    <Precondition>Die Zeit innerhalb des Sicherheitsmoduls wurde nicht aktualisiert.</Precondition>
    <Precondition>Der Nutzer admin wurde von der Technischen Sicherheitseinrichtung authentifiziert.</Precondition>
    </Preconditions>
    <TestSteps>
    <TestStep>
    <Command>Aufruf der Funktionalität zum Erstellen oder Ändern der Beschreibung der TSE.</Command>
    <ExpectedResults>
    <ExpectedResult>Die Ausführung wird beendet und es wird die Fehlermeldung ErrorTimeNotSet ausgelöst.</ExpectedResult>
    </ExpectedResults>
```

<!-- page: 150 -->

```xml
</TestStep>
</TestSteps>
</TestCase>
```

Text 4: XML-Darstellung des Testfalls II_ERR_02_A

## A.3 Darstellung von XML-Testfällen in einem Webbrowser

Die XML-Testfälle können mit Hilfe des XSLT-Stylesheets „TestCaseTR03153“ in Form von HTML in einem Webbrowser angezeigt werden. Die Abbildung 4 zeigt die HTML-Darstellung des XML-Testfalls STO_FUN_07 aus dem Text 2 in einem Webbrowser.

Test case STO_FUN_07

Version: 1.1.0

Purpose:

Prüfung, ob Log-Nachrichten auf dem Speichermedium gespeichert werden. Der Test betrachtet einen Absicherungsschritt nach einer Aktualisierung der Zeitführung innerhalb des Sicherheitsmoduls.

Profiles:

STORAGE_BASIC

References:

BSI TR-03153-1

BSI TR-03151-1

Preconditions:

□ Die Technische Sicherheitseinrichtung wurde initialisiert.

□ Der Nutzer timeadmin wurde von der Technischen Sicherheitseinrichtung authentifiziert.

Test steps:

- Step 1: Aufruf der Funktionalität zur Aktualisierung der Zeit innerhalb des Sicherheitsmoduls.

Expected result(s):

□ Die Ausführung wird ohne Fehlermeldung beendet.

- Step 2: Aufruf der Funktionalität für den Export aller Log-Nachrichten sowie Zertifikaten und Zusatzdateien.

Expected result(s):

□ Die Ausführung wird ohne Fehlermeldung beendet.

□ Die TSE-Schnittstelle gibt einen TAR-Container zurück.

- Step 3: Identifikation der Log-Nachricht für die Aktualisierung der Zeit innerhalb des Sicherheitsmoduls in dem TAR-Container. Die Identifikation erfolgt anhand des Dateinamens.

Expected result(s):

□ Der TAR-Container enthält eine Log-Nachricht für die Aktualisierung der Zeit innerhalb des Sicherheitsmoduls.

Abbildung 4: Darstellung eines XML-Testfalls in einem Webbrowser

<!-- page: 151 -->

Abkürzungsverzeichnis

<table><tr><td>BSI</td><td>Bundesamt für Sicherheit in der Informationstechnik</td></tr><tr><td>CSP</td><td>Crypto Service Provider</td></tr><tr><td>HTML</td><td>Hypertext Markup Language</td></tr><tr><td>ICS</td><td>Implementation Conformance Statement</td></tr><tr><td>PKI</td><td>Public-Key-Infrastructure</td></tr><tr><td>SDI</td><td>Standardized Digital Interface</td></tr><tr><td>TAR</td><td>Datencontainer (Tape Archiver)</td></tr><tr><td>TR</td><td>Technische Richtlinie</td></tr><tr><td>TSE</td><td>Technische Sicherheitseinrichtung</td></tr><tr><td>XSL</td><td>Extensible Stylesheet Language</td></tr><tr><td>XSLT</td><td>XSL Transformation</td></tr><tr><td>XML</td><td>eXtensible Markup Language</td></tr></table>
