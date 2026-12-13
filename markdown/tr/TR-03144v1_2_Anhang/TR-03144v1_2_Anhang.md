---
source: "tr/TR-03144v1_2_Anhang.pdf"
doc: "TR-03144v1_2_Anhang"
pages: 27
sha256: "157b27002a4bb4f1975917bd8579962c348580b2f49c3ae442368c42f7391a03"
converter: "baidu/Unlimited-OCR-2 (transformers 4.57.1, revision 5632329a32e1)"
figures: 0
converted: 2026-12-06
---

## Inhaltsverzeichnis

- [1.1 Gegenstand, Zielsetzung und Übersicht des Dokuments](#1-1-gegenstand-zielsetzung-und-bersicht-des-dokuments)
- [1.2 Einordnung des Dokuments](#1-2-einordnung-des-dokuments)
- [1.3 Terminologie](#1-3-terminologie)
- [1.4 Abkürzungen](#1-4-abk-rzungen)
- [5 Kryptographische Vorgaben](#5-kryptographische-vorgaben)
- [Hinweis:](#hinweis)

<!-- page: 0 -->

Technische Richtlinie BSI TR-03144 Anhang

eHealth –

# Sicherungsmechanismen im Umfeld der TR-Zertifizierung von G2-Karten-Produkten

Version 1.2 - 27.07.2017

<!-- page: 1 -->

Bundesamt für Sicherheit in der Informationstechnik

Postfach 20 03 63

53133 Bonn

E-Mail: bsi@bsi.bund.de

Internet: https://www.bsi.bund.de

© Bundesamt für Sicherheit in der Informationstechnik 2017

<!-- page: 2 -->

# Inhaltsverzeichnis

1 Einleitung......4

1.1 Gegenstand, Zielsetzung und Übersicht des Dokuments......4

1.2 Einordnung des Dokuments......4

1.3 Terminologie....5

1.4 Abkürzungen....5

1.5 Änderungshistorie....6

2 Rollenkonzept....8

3 Artefakte und ihre Sicherung....10

4 Übersicht über die Signaturschlüsselpaare....22

5 Kryptographische Vorgaben....24

6 Schlüsselverwaltung....25

Literaturverzeichnis....27

# Tabellenverzeichnis

Tabelle 1: Änderungshistorie....7

Tabelle 2: Aufgaben und Aufgabenbeschreibung......8

Tabelle 3: Zuordnung von Rollen und ihren Aufgaben....9

Tabelle 4: Artefakte und ihre Sicherheitsziele....12

Tabelle 5: Artefakte und ihre Sicherungsmechanismen....21

Tabelle 6: Übersicht der Signaturschlüsselpaare....23

<!-- page: 3 -->

# 1 Einleitung

## 1.1 Gegenstand, Zielsetzung und Übersicht des Dokuments

Im Rahmen der TR-Konformitätsprüfung von eHealth Karten-Produkten der Kartengeneration G2 nach der Technischen Richtlinie BSI TR-03144 ([TR-03144]) unter Verwendung des Konsistenz-Prüftools gemäß der Technischen Richtlinie BSI TR-03143 ([TR-03143]) werden aus Sicherheitsgründen heraus an verschiedenen Stellen Sicherungsmechanismen wie z.B. Signaturen verwendet. Das vorliegende Dokument betrachtet die hierzu erforderlichen Details, insbesondere hinsichtlich des Key Managements sowie hinsichtlich technischer und/oder organisatorischer Verfahren und Maßnahmen.

Berücksichtigt werden in den nachfolgenden Ausführungen nur die für die TR-Konformitätsprüfung eines Karten-Produktes nach der Technischen Richtlinie BSI TR-03144 ([TR-03144]) auf Seiten des Herstellers des Karten-Produktes, der TR-Prüfstelle für das betreffende Karten-Produkt, der CC-Prüfstelle für die dem Karten-Produkt unterliegende Karten-Plattform, der TR-Zertifizierungsstelle des BSI und der gematik für die Nutzung des Konsistenz-Prüftools der gematik grundsätzlich benötigten Artefakte. Nicht betrachtet werden die vom Hersteller des Karten-Produktes und der dem Karten-Produkt unterliegenden Karten-Plattform für die TR-Konformitätsprüfung des betreffenden Karten-Produktes beizustuernden Hersteller-abhängigen Artefakte (wie z.B. das Karten-Produkt selbst, zugehörige Benutzerdokumentation zur Karten-Plattform und zum Karten-Produkt usw.) mit Ausnahme des Challenge/Fingerprint-Referenzwert-Paars der Karten-Plattform. Für diese Beistellungen des Herstellers des Karten-Produktes und der dem Karten-Produkt unterliegenden Karten-Plattform kommen in der Regel Hersteller-spezifische Sicherungsmechanismen, insbesondere für den Auslieferungsweg zum tragen, die außerhalb des Scopes des vorliegenden Dokuments liegen.

Der vorliegende Anhang zur Technischen Richtlinie BSI TR-03144 ([TR-03144]) richtet sich an TR-Prüfstellen, die die TR-Konformitätsprüfung von Karten-Produkten der Kartengeneration G2 im Rahmen des G2-Zertifizierungskonzepts wie in der Technischen Richtlinie BSI TR-03106 ([TR-03106]) dargestellt auf Basis der Technischen Richtlinie BSI TR-03144 ([TR-03144]) durchführen. Weiterhin richtet sich der vorliegende Anhang zur Technischen Richtlinie BSI TR-03144 ([TR-03144]) an Hersteller von Karten-Produkten der Generation G2, die ihre Karten-Produkte einer TR-Zertifizierung nach der Technischen Richtlinie BSI TR-03144 ([TR-03144]) im Rahmen des G2-Zertifizierungskonzepts mit dem Ziel einer Zulassung ihrer Karten-Produkte durch die gematik für einen Einsatz in der Telematikinfrastruktur im deutschen Gesundheitswesen unterziehen.

Das vorliegende Dokument beschreibt in Kap. 2 das für die Ausgestaltung der oben genannten Sicherungsmechanismen vorgesehene Rollenkonzept. In Kap. 3 werden die Artefakte und ihre Sicherung genauer beleuchtet. Kap. 4 gibt eine Übersicht über die erforderlichen Signaturschlüsselpaare. In Kap. 5 werden kryptographische Vorgaben zusammengestellt und in Kap. 6 schließlich Informationen zur Schlüsselverwaltung bereitgestellt.

## 1.2 Einordnung des Dokuments

Das vorliegende Dokument bildet einen Anhang zur Technischen Richtlinie BSI TR-03144 ([TR-03144]), die die TR-Konformitätsprüfung und -Zertifizierung von eHealth Karten-Produkten der Kartengeneration G2 im Fokus hat.

Die Technische Richtlinie BSI TR-03144 ([TR-03144]) gliedert sich in das Zertifizierungskonzept für die eHealth-Karten der Kartengeneration G2 ein und ist als nachgelagerte Dokumentation zur

<!-- page: 4 -->

Technischen Richtlinie BSI TR-03106 „eHealth – Zertifizierungskonzept für Karten der Generation G2“ ([TR-03106]), die eine detaillierte Beschreibung dieses Zertifizierungskonzepts für die G2-Karten beinhaltet, zu betrachten.

Die Technische Richtlinie BSI TR-03144 ([TR-03144]) referenziert weiterhin auf die Technische Richtlinie BSI TR-03143 „eHealth – G2-COS Konsistenz-Prüftool“ ([TR-03143]), die das für das G2-Zertifizierungskonzept bzw. für die TR-Konformitätsprüfung von Karten-Produkten nach der Technischen Richtlinie BSI TR-03144 ([TR-03144]) erforderliche Konsistenz-Prüftool der gematik spezifiziert sowie die TR-Zertifizierung dieses Konsistenz-Prüftools selbst regelt. Die TR-Zertifizierung eines Karten-Produktes, die Gegenstand der Technischen Richtlinie BSI TR-03144 ([TR-03144]) ist, macht von dem nach der Technischen Richtlinie BSI TR-03143 ([TR-03143]) implementierten und zertifizierten Konsistenz-Prüftool der gematik wesentlich Gebrauch.

## 1.3 Terminologie

Dieser Anhang zur Technischen Richtlinie BSI TR-03144 ([TR-03144]) ist grundsätzlich als normativ anzusehen. Informative Teile werden explizit als solche gekennzeichnet (mit dem Vermerk „informativ“ oder „Hinweis“).

Ferner orientiert sich dieser Anhang zur Technischen Richtlinie BSI TR-03144 ([TR-03144]) an den dort vereinbarten Begrifflichkeiten und deren Beschreibungen.

## 1.4 Abkürzungen

In diesem Anhang zur Technischen Richtlinie BSI TR-03144 ([TR-03144]) sowie in den Dokumenten [TR-03106] und [TR-03143] werden folgende Abkürzungen verwendet:

<table><tr><td>A</td><td>Application</td></tr><tr><td>ADF</td><td>Application Dedicated File</td></tr><tr><td>APDU</td><td>Application Protocol Data Unit</td></tr><tr><td>ATR</td><td>Answer To Reset</td></tr><tr><td>BMG</td><td>Bundesministerium für Gesundheit</td></tr><tr><td>BSI</td><td>Bundesamt für Sicherheit in der Informationstechnik</td></tr><tr><td>CC</td><td>Common Criteria</td></tr><tr><td>CMS</td><td>Card Management System</td></tr><tr><td>COS</td><td>Card Operating System</td></tr><tr><td>DF</td><td>Dedicated File</td></tr><tr><td>EF</td><td>Elementary File</td></tr><tr><td>eGK</td><td>elektronische Gesundheitskarte</td></tr><tr><td>eIDAS</td><td>Verordnung (EU) Nr. 910/2014 über elektronische Identifizierung und Vertrauens-dienste</td></tr><tr><td>FW</td><td>Firmware</td></tr><tr><td>G1</td><td>eHealth Kartengeneration G1</td></tr><tr><td>G2</td><td>eHealth Kartengeneration G2</td></tr></table>

<!-- page: 5 -->

<table><tr><td>G2-COS</td><td>G2 Card Operating System</td></tr><tr><td>gSMC-K</td><td>gerätespezifische Security Module Card Typ K</td></tr><tr><td>gSMC-KT</td><td>gerätespezifische Security Module Card Typ KT</td></tr><tr><td>HBA</td><td>Heilberufsausweis</td></tr><tr><td>IC</td><td>Integrated Circuit</td></tr><tr><td>PDF</td><td>Portable Document Format</td></tr><tr><td>PGP</td><td>Pretty Good Privacy</td></tr><tr><td>PIN</td><td>Personal Identification Number</td></tr><tr><td>PKI</td><td>Public Key Infrastructure</td></tr><tr><td>PP</td><td>Protection Profile (Common Criteria)</td></tr><tr><td>PT</td><td>Prüftool</td></tr><tr><td>PTV</td><td>Produkttypversion</td></tr><tr><td>PUK</td><td>Personal Unblocking Key</td></tr><tr><td>QES</td><td>Qualified Electronic Signature</td></tr><tr><td>RSA</td><td>Rivest, Shamir, Adleman</td></tr><tr><td>SAK</td><td>Signaturanwendungskomponente</td></tr><tr><td>SFR</td><td>Security Functional Requirement (Common Criteria)</td></tr><tr><td>SGB</td><td>Sozialgesetzbuch</td></tr><tr><td>SHA</td><td>Secure Hash Algorithm</td></tr><tr><td>SMC-B</td><td>Security Module Card Typ B</td></tr><tr><td>SSCD</td><td>Secure Signature Creation Device</td></tr><tr><td>SSEE</td><td>Sichere Signaturerstellungseinheit</td></tr><tr><td>TI</td><td>Telematikinfrastruktur</td></tr><tr><td>TOE</td><td>Target Of Evaluation (Common Criteria)</td></tr><tr><td>TR</td><td>Technische Richtlinie</td></tr><tr><td>VSDD</td><td>Versichertenstammdatendienst</td></tr><tr><td>XML</td><td>Extensible Markup Language</td></tr><tr><td>ZDA</td><td>Zertifizierungsdiensteanbieter</td></tr></table>

# 1.5 Änderungshistorie

<table><tr><td>Version</td><td>Datum</td><td>Änderung</td></tr><tr><td>v0.1</td><td>05.06.2014</td><td>Erstausgabe</td></tr><tr><td>v1.0</td><td>29.07.2014</td><td>Veröffentlichung</td></tr><tr><td>v1.1</td><td>22.05.2015</td><td>Einzelne inhaltliche Ergänzungen und Klarstellungen in verschiedenen Kapiteln</td></tr></table>

<!-- page: 6 -->

<table><tr><td>Version</td><td>Datum</td><td>Änderung</td></tr><tr><td>v1.2</td><td>27.07.2017</td><td>Anpassung an das Update der BSI TR-03143 (Version 1.1, 2017), Bugfixing, Einfügung von Klarstellungen, Aktualisierung von Referenzen und bzgl. eIDAS</td></tr><tr><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td></tr></table>

Tabelle 1: Änderungshistorie

<!-- page: 7 -->

# 2 Rollenkonzept

Im Rahmen der TR-Konformitätsprüfung eines Karten-Produktes nach der Technischen Richtlinie BSI TR-03144 ([TR-03144]) unter Nutzung des Konsistenz-Prüftools werden grundsätzlich einige Artefakte benötigt, die aus Sicherheitsgründen heraus abzusichern sind. Siehe hierzu die genaueren Ausführungen in Kap. 3.

In der nachfolgenden Tabelle 2 werden die für diese Absicherung der Artefakte anfallenden Aufgaben zusammengestellt und genauer beschrieben.

Notation: Der konkrete Inhalt der Beschreibung „Sicherung der ...“ in der nachstehenden Tabelle 2 wird in den folgenden Kapiteln genauer bestimmt und ausgeführt.

<table><tr><td>Aufgabe</td><td>Aufgabenbeschreibung</td></tr><tr><td>R_Prüftool-Code</td><td>Sicherung der Implementierung des Konsistenz-Prüftools.</td></tr><tr><td>R_Prüftool-Schemata</td><td>Sicherung der zum Konsistenz-Prüftool zugehörigen XML-Schemata für Objektsystem-Spezifikationen, Fingerprint-Sollwerte, Übersetzungstabellen und Testberichte.</td></tr><tr><td>R_Prüftool-Dokumentation</td><td>Sicherung der zum Konsistenz-Prüftool zugehörigen Dokumentation (Benutzerdokumentation usw.).</td></tr><tr><td>R_Prüftool-Konf-Dateien</td><td>Sicherung der vom Konsistenz-Prüftool im Rahmen der Überprüfung eines Karten-Produktes benötigten Konfigurationsdateien.Hinweis: Diese gemäß den Vorgaben der Benutzerdokumentation zum Konsistenz-Prüftool codierten Konfigurationsdateien enthalten jeweils eine Signatur bzw. einen Signaturprüfschlüssel (siehe untenstehende Ausführungen in Kap. 3).</td></tr><tr><td>R_Objektsys-Spezifikation</td><td>Sicherung der XML-Datei der Objektsystem-Spezifikation (XML-Master / XML-Derivat).</td></tr><tr><td>R_Plattform-Fingerprint</td><td>Sicherung des Challenge/Fingerprint-Referenzwert-Paars einer Karten-Plattform.</td></tr><tr><td>R_Übersetzungstabelle</td><td>Sicherung der XML-Datei mit der Übersetzungstabelle zu einer Karten-Plattform.</td></tr><tr><td>R_Testbericht</td><td>Sicherung des vom Konsistenz-Prüftool für ein Karten-Produkt ausgegebenen Testberichts.</td></tr><tr><td>R_Schlüsselabelle</td><td>Verwaltung und Sicherung der Schlüsselstabelle mit den Signaturprüf-schlüsseln (siehe Kap. 6).</td></tr></table>

Tabelle 2: Aufgaben und Aufgabenbeschreibung

In der nachfolgenden Tabelle 3 erfolgt eine Zuordnung der in die TR-Konformitätsprüfung eines Karten-Produktes nach der Technischen Richtlinie BSI TR-03144 ([TR-03144]) involvierten Rollen und der in Tabelle 2 definierten Aufgaben.

<!-- page: 8 -->

<table><tr><td>Rolle</td><td>Aufgaben</td></tr><tr><td>TR-Prüfstelle für Karten-Produkt</td><td>R_Testberichtfalls eine Übersetzungstabelle von der TR-Prüfstelle generiert und signiert wird:R_Prüftool-Konf-DateienR_Übersetzungstabelle</td></tr><tr><td>CC-Prüfstelle für Karten-Plattform</td><td>R_Plattform-Fingerprintfalls eine Übersetzungstabelle von der CC-Prüfstelle generiert und signiert wird:R_Prüftool-Konf-DateienR_Übersetzungstabelle</td></tr><tr><td>gematik</td><td>R_Prüftool-CoderR_Prüftool-SchemataR_Prüftool-DokumentationR_Prüftool-Konf-DateienR_Objektsys-Spezifikation</td></tr><tr><td>TR-Zertifizierungsstelle (BSI)</td><td>R_Schlüsselabelle</td></tr></table>

Tabelle 3: Zuordnung von Rollen und ihren Aufgaben

<!-- page: 9 -->

# 3 Artefakte und ihre Sicherung

In der nachfolgenden Tabelle 4 werden die für die TR-Konformitätsprüfung eines Karten-Produktes nach der Technischen Richtlinie BSI TR-03144 ([TR-03144]) für die Nutzung des Konsistenz-Prüftools grundsätzlich benötigten Artefakte zusammengestellt. Für jedes Artefakt werden seine Sicherheitsziele definiert und Informationen zu seiner kryptographischen Sicherung angegeben.

In den nachfolgenden Ausführungen wird der Begriff „Konfigurationsdatei“ für Dateien verwendet, die zur Übergabe von Signaturen und Signaturprüfschlüsseln an das Konsistenz-Prüftool benutzt werden. Formatierungsvorgaben für solche Konfigurationsdateien sind Gegenstand der zum Konsistenz-Prüftool zugehörigen Benutzerdokumentation.

<table><tr><td>Artefakt</td><td>Sicherheitsziel(e)</td><td>Kryptographische Sicherung</td><td>Art der Signatur</td></tr><tr><td colspan="4">Konsistenz-Prüftool</td></tr><tr><td>Code / Dateien mit den Java-Bibliotheken des Konsistenz-Prüftools (inklusive Java-Laufzeitumgebung)</td><td>Integrität, Authentizität</td><td>Signatur</td><td>äußere technische Signatur</td></tr><tr><td>XML-Schema für Objektsystem-Spezifikationen (zugehörig zum Konsistenz-Prüftool)</td><td>Integrität, Authentizität</td><td>Signatur</td><td>äußere technische Signatur</td></tr><tr><td>XML-Schema für Fingerprint-Sollwerte (zugehörig zum Konsistenz-Prüftool)</td><td>Integrität, Authentizität</td><td>Signatur</td><td>äußere technische Signature</td></tr><tr><td>XML-Schema für Übersetzungstabellen (zugehörig zum Konsistenz-Prüftool)</td><td>Integrität, Authentizität</td><td>Signatur</td><td>äußere technische Signatur</td></tr><tr><td>XML-Schema für Testberichte (zugehörig zum Konsistenz-Prüftool)</td><td>Integrität, Authentizität</td><td>Signatur</td><td>äußere technischeSignature</td></tr><tr><td>Benutzerdokumentation zum Konsistenz-Prüftool</td><td>Integrität, Authentizität</td><td>Signatur (bei elektronischer Auslieferung)</td><td>äußere technische Signature</td></tr><tr><td>TR-Zertifikat und -Konformitätsreport zum Konsistenz-Prüftool</td><td>Integrität, Authentizität</td><td>---</td><td>---</td></tr><tr><td colspan="4">Inputquellen für das Konsistenz-Prüftool</td></tr><tr><td>Konfigurationsdatei mit der Signatur über das Konsistenz-Prüftool (Code / Dateien mit den Java-Bibliotheken inklusive Java-Laufzeitumgebung)</td><td>Integrität, Authentizität</td><td>---</td><td>---</td></tr><tr><td>Konfigurationsdatei mit der Signatur über das XML-Schema für Objektsystem-Spezifikationen</td><td>Integrität, Authentizität</td><td>---</td><td>---</td></tr></table>

<!-- page: 10 -->

<table><tr><td>Artefakt</td><td>Sicherheitsziel(e)</td><td>Kryptographische Sicherung</td><td>Art der Signatur</td></tr><tr><td>Konfigurationsdatei mit der Signatur über das XML-Schema für Fingerprint-Sollwerte</td><td>Integrität, Authentizität</td><td>---</td><td>---</td></tr><tr><td>Konfigurationsdatei mit der Signatur über das XML-Schema für Übersetzungstabellen</td><td>Integrität, Authentizität</td><td>---</td><td>---</td></tr><tr><td>Konfigurationsdatei mit der Signatur über das XML-Schema für Testberichte</td><td>Integrität, Authentizität</td><td>---</td><td>---</td></tr><tr><td>Konfigurationsdatei mit der Signatur über die XML-Datei der Objektsystem-Spezifikation xy (XML-Master / XML-Derivat) (xy = eGK/HBA/SMC-B/gSMC-K/gSMC-KT/...)</td><td>Integrität, Authentizität</td><td>---</td><td>---</td></tr><tr><td>Konfigurationsdatei mit der Signatur über das Challenge/Fingerprint-Refe-renzwert-Paar der Karten-Plattform</td><td>Integrität, Authentizität</td><td>---</td><td>---</td></tr><tr><td>Konfigurationsdatei mit der Signatur über die Übersetzungstabelle (XML-Datei) zur Karten-Plattform</td><td>Integrität, Authentizität</td><td>---</td><td>---</td></tr><tr><td>Konfigurationsdatei mit dem Signaturprüfschlüssel für die Prüfung der Signatur über die XML-Datei der Objektsystem-Spezifikation xy (XML-Master / XML-Derivat) (xy = eGK/HBA/SMC-B/gSMC-K/gSMC-KT/...)</td><td>Integrität, Authentizität</td><td>---</td><td>---</td></tr><tr><td>Konfigurationsdatei mit dem Signaturprüfschlüssel für dieprüfung der Signatur über das Challenge/Fingerprint-Referenzwert-Paar der Karten-Plattform</td><td>Integrität, Authentizität</td><td>---</td><td>---</td></tr><tr><td>Konfigurationsdatei mit dem Signaturprüfschlüssel für diePrüfung der Signatur über die Übersetzungstabelle (XML-Datei) zur Karten-Plattform</td><td>Integrität, Authentizität</td><td>---</td><td>---</td></tr><tr><td>XML-Datei der Objektsystem-Spezifikation xy (XML-Master / XML-Derivat)(xy = eGK/HBA/SMC-B/gSMC-K/gSMC-KT/...)</td><td>Integrität, Authentizität</td><td>Signatur</td><td>äußere technische Signatur</td></tr><tr><td>Challenge/Fingerprint-Referenzwert-</td><td>Integrität,</td><td>Signatur,</td><td>äußere technische</td></tr></table>

<!-- page: 11 -->

<table><tr><td>Artefakt</td><td>Sicherheitsziel(e)</td><td>Kryptographische Sicherung</td><td>Art der Signatur</td></tr><tr><td>Paar der Karten-Plattform</td><td>Authentizität, Vertraulichkeit</td><td>Verschlüsselung</td><td>Signatur</td></tr><tr><td>Übersetzungstabelle (XML-Datei) zur Karten-Plattform</td><td>Integrität, Authentizität</td><td>Signatur</td><td>äußere technische Signatur</td></tr><tr><td colspan="4">Output des Konsistenz-Prüftools</td></tr><tr><td>Testbericht</td><td>Integrität, Authentizität, ggf. Vertraulichkeit</td><td>---</td><td>---</td></tr></table>

Tabelle 4: Artefakte und ihre Sicherheitsziele

In der nachfolgenden Tabelle 5 werden die für die TR-Konformitätsprüfung eines Karten-Produktes nach der Technischen Richtlinie BSI TR-03144 ([TR-03144]) für die Nutzung des Konsistenz-Prüftools grundsätzlich benötigten Artefakte aus Tabelle 4 genauer betrachtet und für jedes Artefakt geeignete Sicherungsmechanismen technischer und/oder organisatorischer Art angegeben.

Notation: Für die Bezeichnung von Typen von Signaturschlüsseln und Signaturprüfschlüsseln siehe (Übersichts-) Tabelle 6 in Kap. 4.

<table><tr><td>Artefakt</td><td>Technische / Organisatorische Lösung</td><td>Typ des Signatur-schlüssels</td><td>Speicherort des Signaturprüfschlüssels(abgesehen von der Schlüsseltabelle der TR-Zertifizierungsstelle des BSI, siehe Kap. 6)</td></tr><tr><td colspan="4">Konsistenz-Prüftool</td></tr><tr><td>Code / Dateien mit den Java-Bibliotheken des Konsistenz-Prüftools (inklusive Java-Laufzeitumgebung)</td><td>Äußere technische Signatur über den Code des Konsistenz-Prüftools.Automatische Signaturprüfung im Konsistenz-Prüftool selbst im Rahmen seines Selbsttests.Für die automatische Signaturprüfung ist ein vorhergehender Import der zugehörigen Konfigurationsdatei mit der zu prüfenden Signatur über das Konsistenz-Prüftool in das Konsistenz-Prüftool erforderlich.Zusätzlich kann eine externe Signaturprüfung (ohne Nutzung des Konsistenz-Prüftools) durchgeführt werden.</td><td>S_Prüftool-Code</td><td>P_Prüftool-Code ist im Konsistenz-Prüftool selbst hinterlegt</td></tr></table>

<!-- page: 12 -->

<table><tr><td>Artefakt</td><td>Technische / Organisatorische Lösung</td><td>Typ des Signatur-schlüssels</td><td>Speicherort des Signaturprüfschlüssels(abgesehen von der Schlüsselabelle der TR-Zertifizierungsstelle des BSI, siehe Kap. 6)</td></tr><tr><td>XML-Schema für Objektsystem-Spezifikationen(zugehörig zum Konsistenz-Prüftool)</td><td>Äußere technische Signatur über das XML-Schema.Automatische Signaturprüfung im Konsistenz-Prüftool selbst.Für die automatische Signaturprüfung ist ein vorhergehender Import des XML-Schemas und der zugehörigen Konfigurationsdatei mit der zu prüfenden Signatur über das XML-Schema in das Konsistenz-Prüftool erforderlich.Zusätzlich kann eine externe Signaturprüfung (ohne Nutzung des Konsistenz-Prüftools) durchgeführt werden.</td><td>S_Prüftool-Schema</td><td>P_Prüftool-Schema ist im Konsistenz-Prüftool selbst hinterlegt</td></tr><tr><td>XML-Schema für Fingerprint-Sollwerte (zugehörig zum Konsistenz-Prüftool)</td><td>Äußere technische Signatur über das XML-Schema.Automatische Signaturprüfung im Konsistenz-Prüftool selbst.Für die automatische Signaturprüfung ist ein vorhergehender Import des XML-Schemas und der zugehörigen Konfigurationsdatei mit der zu prüfenden Signatur über das XML-Schema in das Konsistenz-Prüftool erforderlich.Zusätzlich kann eine externe Signaturprüfung (ohne Nutzung des Konsistenz-Prüftools) durchgeführt werden.</td><td>S_Prüftool-Schema</td><td>P_Prüftool-Schema ist im Konsistenz-Prüftool selbst hinterlegt</td></tr><tr><td>XML-Schema für Übersetzungstabellen (zugehörig zum Konsistenz-Prüftool)</td><td>Äußere technische Signatur über das XML-Schema.Automatische Signaturprüfung im Konsistenz-Prüftool selbst.Für die automatische Signaturprüfung ist ein vorhergehender Import des XML-Schemas und der zugehörigen Konfigurationsdatei mit der zu prüfenden Signatur über das XML-Schema in das Konsistenz-Prüftool erforderlich.</td><td>S_Prüftool-Schema</td><td>P_Prüftool-Schema ist im Konsistenz-Prüftool selbst hinterlegt</td></tr></table>

<!-- page: 13 -->

<table><tr><td>Artefakt</td><td>Technische / Organisatorische Lösung</td><td>Typ des Signatur-schlüssels</td><td>Speicherort des Signaturprüfschlüssels(abgesehen von der Schlüsseltabelle der TR-Zertifizierungsstelle des BSI, siehe Kap. 6)</td></tr><tr><td></td><td>Zusätzlich kann eine externe Signaturprüfung (ohne Nutzung des Konsistenz-Prüftools) durchgeführt werden.</td><td></td><td></td></tr><tr><td>XML-Schema für Testberichte(zugehörig zum Konsistenz-Prüftool)</td><td>Äußere technische Signatur über das XML-Schema.Automatische Signaturprüfung im Konsistenz-Prüftool selbst.Für die automatische Signaturprüfung ist ein vorhergehender Import des XML-Schemas und der zugehörigen Konfigurationsdatei mit der zu prüfenden Signatur über das XML-Schema in das Konsistenz-Prüftool erforderlich.Zusätzlich kann eine externe Signaturprüfung (ohne Nutzung des Konsistenz-Prüftools) durchgeführt werden.</td><td>S_Prüftool-Schema</td><td>P_Prüftool-Schema ist im Konsistenz-Prüftool selbst hinterlegt</td></tr><tr><td>Benutzerdokumentation zum Konsistenz-Prüftool</td><td>Integre/authentische Auslieferung der Dokumentation durch die gematik in Papierform oder in elektronischer Form.Äußere Signatur über die Dokumentation im Falle einer elektronischen Auslieferung.</td><td>(S_Prüftool-Dok)</td><td>---</td></tr><tr><td>TR-Zertifikat und -Konformitätsreport zum Konsistenz-Prüftool</td><td>Bezug von den Webseiten des BSI oder sonstige integre/authentische Auslieferung einer Kopie des Originals.</td><td>---</td><td>---</td></tr><tr><td colspan="4">Inputquellen für das Konsistenz-Prüftool</td></tr><tr><td>Konfigurationsdatei mit der Signatur über das Konsistenz-Prüftool (Code / Dateien mit den Java-Bibliotheken inklusive Java-Laufzeitumgebung)</td><td>Im Konsistenz-Prüftool erfolgt unter Verwendung des im Konsistenz-Prüftool hinterlegten Signaturprüfschlüssels P_Prüftool-Code eine Prüfung der in der Konfigurationsdatei enthaltenen Signatur über das Konsistenz-Prüftool.Für die Signaturprüfung ist ein vorhergehender Import der Konfigura-</td><td>---</td><td>---</td></tr></table>

<!-- page: 14 -->

<table><tr><td>Artefakt</td><td>Technische / Organisatorische Lösung</td><td>Typ des Signatur-schlüssels</td><td>Speicherort des Signaturprüfschlüssels(abgesehen von der Schlüsselabelle der TR-Zertifizierungsstelle des BSI, siehe Kap. 6)</td></tr><tr><td></td><td>tionsdatei in das Konsistenz-Prüftool erforderlich.Auf eine kryptographische Sicherung der Konfigurationsdatei selbst kann verzichtet werden.</td><td></td><td></td></tr><tr><td>Konfigurationsdatei mit der Signatur über das XML-Schema für Objektsystem-Spezifikationen</td><td>Im Konsistenz-Prüftool erfolgt unter Verwendung des im Konsistenz-Prüftool hinterlegten Signaturprüfschlüssels P_Prüftool-Schema eine Prüfung der in der Konfigurationsdatei enthaltenen Signatur über das XML-Schema.Für die Signaturprüfung ist ein vorhergehender Import der Konfigurationsdatei in das Konsistenz-Prüftool erforderlich.Auf eine kryptographische Sicherung der Konfigurationsdatei selbst kann verzichtet werden.</td><td>---</td><td>---</td></tr><tr><td>Konfigurationsdatei mit der Signatur über das XML-Schema für Fingerprint-Sollwerte</td><td>Im Konsistenz-Prüftool erfolgt unter Verwendung des im Konsistenz-Prüftool hinterlegten Signaturprüf-schlüssels P_Prüftool-Schema eine Prüfung der in der Konfigurations-datei enthaltenen Signatur über das XML-Schema.Für die Signaturprüfung ist ein vorhergehender Import der Konfigurationsdatei in das Konsistenz-Prüftool erforderlich.Auf eine kryptographische Sicherung der Konfigurationsdatei selbst kann verzichtet werden.</td><td>---</td><td>---</td></tr><tr><td>Konfigurationsdatei mit der Signatur über das XML-Schema für Übersetzungstabellen</td><td>Im Konsistenz-Prüftool erfolgt unter Verwendung des im Konsistenz-Prüftool hinterlegten Signaturprüf-schlüssels P_Prüftool-Schema eine Prüfung der in der Konfigurations-datei enthaltenen Signatur über das XML-Schema.Für die Signaturprüfung ist ein vor-hergehender Import der Konfigura-</td><td>---</td><td>---</td></tr></table>

<!-- page: 15 -->

<table><tr><td>Artefakt</td><td>Technische / Organisatorische Lösung</td><td>Typ des Signatur-schlüssels</td><td>Speicherort des Signaturprüfschlüssels(abgesehen von der Schlüsseltabelle der TR-Zertifizierungsstelle des BSI, siehe Kap. 6)</td></tr><tr><td></td><td>tionsdatei in das Konsistenz-Prüftool erforderlich.Auf eine kryptographische Sicherung der Konfigurationsdatei selbst kann verzichtet werden.</td><td></td><td></td></tr><tr><td>Konfigurationsdatei mit der Signatur über das XML-Schema für Testberichte</td><td>Im Konsistenz-Prüftool erfolgt unter Verwendung des im Konsistenz-Prüftool hinterlegten Signaturprüfschlüssels P_Prüftool-Schema eine Prüfung der in der Konfigurationsdatei enthaltenen Signatur über das XML-Schema.Für die Signaturprüfung ist ein vorhergehender Import der Konfigurationsdatei in das Konsistenz-Prüftool erforderlich.Auf eine kryptographische Sicherung der Konfigurationsdatei selbst kann verzichtet werden.</td><td>---</td><td>---</td></tr><tr><td>Konfigurationsdatei mit der Signatur über die XML-Datei der Objekt-system-Spezifikation xy (XML-Master / XML-Derivat)(xy = eGK/HBA/SMC-B/gSMC-K/gSMC-KT/...)</td><td>Im Konsistenz-Prüftool erfolgt unter Verwendung des in das Konsistenz-Prüftool importierten Signaturprüf-schlüssels P_Objektsys-Spez (Import mittels seiner zugehörigen Konfigurationsdatei, siehe unten) eine Prüfung der in der Konfigurations-datei enthaltenen Signatur über die XML-Datei der Objektsystem-Spezifikation xy.Für die Signaturprüfung ist ein vorhergehender Import der Konfigurationsdatei in das Konsistenz-Prüftool erforderlich.Auf eine kryptographische Sicherung der Konfigurationsdatei selbst kann verzichtet werden.</td><td>---</td><td>---</td></tr><tr><td>Konfigurationsdatei mit der Signatur über das Challenge/Fingerprint-Referenzwert-Paar der Karten-Plattform</td><td>Im Konsistenz-Prüftool erfolgt unter Verwendung des in das Konsistenz-Prüftool importierten Signaturprüf-schlüssels P_Plattform-FP (Import mittels seiner zugehörigen Konfigu-rationsdatei, siehe unten) eine Prü-</td><td>---</td><td>---</td></tr></table>

<!-- page: 16 -->

<table><tr><td>Artefakt</td><td>Technische / Organisatorische Lösung</td><td>Typ des Signatur-schlüssels</td><td>Speicherort des Signaturprüfschlüssels(abgesehen von der Schlüsselabelle der TR-Zertifizierungsstelle des BSI, siehe Kap. 6)</td></tr><tr><td></td><td>fung der in der Konfigurationsdatei enthaltenen Signatur über das Challenge/Fingerprint-Referenzwert-Paar.Für die Signaturprüfung ist ein vorhergehender Import der Konfigurationsdatei in das Konsistenz-Prüftool erforderlich.Auf eine kryptographische Sicherung der Konfigurationsdatei selbst kann verzichtet werden.</td><td></td><td></td></tr><tr><td>Konfigurationsdatei mit der Signatur über die Übersetzungstabelle (XML-Datei) zur Karten-Plattform</td><td>Im Konsistenz-Prüftool erfolgt unter Verwendung des in das Konsistenz-Prüftool importierten Signaturprüf-schlüssels P_Übersetzung (Import mittels seiner zugehörigen Konfigurationsdatei, siehe unten) eine Prüfung der in der Konfigurationsdatei enthaltenen Signatur über die XML-Datei mit der Übersetzungstabelle.Für die Signaturprüfung ist ein vorhergehender Import der Konfigurationsdatei in das Konsistenz-Prüftool erforderlich.Auf eine kryptographische Sicherung der Konfigurationsdatei selbst kann verzichtet werden.</td><td>---</td><td>---</td></tr><tr><td>Konfigurationsdatei mit dem Signaturprüf-schlüssel für die Prüfung der Signatur über die XML-Datei der Objektsystem-Spezifikation xy (XML-Master / XML-Derivat)(xy = eGK/HBA/SMC-B/gSMC-K/gSMC-KT/...)</td><td>Außerhalb des Konsistenz-Prüftools erfolgt eine Überprüfung der Integrität/Authentizität der Konfigurationsdatei bzw. des darin enthaltenen Signaturprüfschlüssels P_Objektsys-Spez gegen die mit S_Schlüsseltabelle signierte Schlüsselabelle von Signaturprüfschlüsseln (siehe Kap. 6).Auf eine kryptographische Sicherung der Konfigurationsdatei selbst kann verzichtet werden.Es erfolgt ein Import der Konfigurationsdatei in das Konsistenz-Prüftool, damit der enthaltene Signaturprüfschlüssel P_Objektsys-Spez im</td><td>---</td><td>---</td></tr></table>

<!-- page: 17 -->

<table><tr><td>Artefakt</td><td>Technische / Organisatorische Lösung</td><td>Typ des Signatur-schlüssels</td><td>Speicherort des Signaturprüfschlüssels(abgesehen von der Schlüsseltabelle der TR-Zertifizierungsstelle des BSI, siehe Kap. 6)</td></tr><tr><td></td><td>Konsistenz-Prüftool zur weiteren Verwendung zur Verfügung steht.</td><td></td><td></td></tr><tr><td>Konfigurationsdatei mit dem Signaturprüf-schlüssel für die Prü-fung der Signatur über das Challenge/Fingerprint-Referenz-wert-Paar der Karten-Plattform</td><td>Außerhalb des Konsistenz-Prüftools erfolgt eine Überprüfung der Integrität/Authentizität der Konfigurations-datei bzw. des darin enthaltenen Signaturprüfschlüssels P_Plattform-FP gegen die mit S Schlüsseltabelle signierte Schlüsseltabelle von Signaturprüfschlüsseln (siehe Kap. 6).Auf eine kryptographische Sicherung der Konfigurationsdatei selbst kann verzichtet werden.Es erfolgt ein Import der Konfigurationsdatei in das Konsistenz-Prüftool, damit der enthaltene Signaturprüfschlüssel P_Plattform-FP im Konsistenz-Prüftool zur weiteren Verwendung zur Verfügung steht.</td><td>---</td><td>---</td></tr><tr><td>Konfigurationsdatei mit dem Signaturprüfschlüssel für die Prüfung der Signatur über die Übersetzungstabelle (XML-Datei) zur Karten-Plattform</td><td>Außerhalb des Konsistenz-Prüftools erfolgt eine Überprüfung der Integrität/Authentizität der Konfigurationsdatei bzw. des darin enthaltenen Signaturprüfschlüssels P_Übersetzung gegen die mit S_Schlüsselabelle signierte Schlüsselabelle von Signaturprüfschlüsseln (siehe Kap. 6).Auf eine kryptographische Sicherung der Konfigurationsdatei selbst kann verzichtet werden.Es erfolgt ein Import der Konfigurationsdatei in das Konsistenz-Prüftool, damit der enthaltene Signaturprüfschlüssel P_Übersetzung im Konsistenz-Prüftool zur weiteren Verwendung zur Verfügung steht.</td><td>---</td><td>---</td></tr><tr><td>XML-Datei der Objekt-system-Spezifikation xy (XML-Master / XML-Derivat)(xy = eGK/HBA/SMC-B/gSMC-K/</td><td>Äußere Signatur der XML-Datei.Im Konsistenz-Prüftool erfolgt unter Verwendung des Signaturprüfschlüssels P_Objektsys-Spez eine Prüfung der Signatur über die XML-Datei der Objektsystem-Spezifikati-</td><td>S_Objektsys-Spez</td><td>Konfigurationsdatei mit dem Signaturprüfschlüssel P_Objektsys-Spez</td></tr></table>

<!-- page: 18 -->

<table><tr><td>Artefakt</td><td>Technische / Organisatorische Lösung</td><td>Typ des Signatur-schlüssels</td><td>Speicherort des Signaturprüfschlüssels(abgesehen von der Schlüsselabelle der TR-Zertifizierungsstelle des BSI, siehe Kap. 6)</td></tr><tr><td>gSMC-KT/...)</td><td>on xy.Für die Signaturprüfung ist ein vorhergehender Import der zugehörigen Konfigurationsdatei mit dem Signaturprüfschlüssel P_Objektsys-Spez in das Konsistenz-Prüftool erforderlich.</td><td></td><td></td></tr><tr><td>Challenge/Fingerprint-Referenzwert-Paar der Karten-Plattform</td><td>Die vertrauliche Übermittlung des signierten Challenge/Fingerprint-Referenzwert-Paars vom Hersteller der dem Karten-Produkt unterliegenden Karten-Plattform an die TR-Prüfstelle für das betreffende Karten-Produkt erfolgt verschlüsselt. Das erforderliche Schlüsselmaterial zur Verschlüsselung des Datenaustausches ist vorab gesichert zwischen dem Hersteller der Karten-Plattform und der TR-Prüfstelle für das Karten-Produkt auszutauschen.Für den Hersteller der Karten-Plattform und die TR-Prüfstelle für das Karten-Produkt wird von einer ausreichend gesicherten Umgebung ausgegangen, so dass ein dort im Klartext vorliegendes Challenge/Fingerprint-Referenzwert-Paar ausreichend gesichert behandelt wird.Hinweis: Das Konsistenz-Prüftool benötigt für die Weiterverwendung des Challenge/Fingerprint-Referenzwert-Paars dieses im Klartext, da das Konsistenz-Prüftool selbst keine Entschlüsselungsfunktion bereitstellt.Äußere Signatur des Challenge/Fingerprint-Referenzwert-Paars.Im Konsistenz-Prüftool erfolgt unter Verwendung des Signaturprüf-schlüssels P_Plattform-FP eine Prü-fung der Signatur über das Challen-ge/Fingerprint-Referenzwert-Paar.</td><td>S_Plattform-FP</td><td>Konfigurationsdatei mit dem Signatur-prüfschlüssel P_Platt-form-FP</td></tr></table>

<!-- page: 19 -->

<table><tr><td>Artefakt</td><td>Technische / Organisatorische Lösung</td><td>Typ des Signaturschlüssels</td><td>Speicherort des Signaturprüfschlüssels(abgesehen von der Schlüsselabelle der TR-Zertifizierungsstelle des BSI, siehe Kap. 6)</td></tr><tr><td></td><td>Für die Signaturprüfung ist ein vorhergehender Import der zugehörigen Konfigurationsdatei mit dem Signaturprüfschlüssel P_Plattform-FP in das Konsistenz-Prüftool erforderlich.</td><td></td><td></td></tr><tr><td>Übersetzungstabelle (XML-Datei) zur Karten-Plattform</td><td>Äußere Signatur der XML-Datei.Im Konsistenz-Prüftool erfolgt unter Verwendung des Signaturprüfschlüssels P_Übersetzung eine Prüfung der Signatur über die XML-Datei mit der Übersetzungstabelle.Für die Signaturprüfung ist ein vorhergehender Import der zugehörigen Konfigurationsdatei mit dem Signaturprüfschlüssel P_Übersetzung in das Konsistenz-Prüftool erforderlich.</td><td>S_Übersetzung</td><td>Konfigurationsdatei mit dem Signaturprüfschlüssel P_Übersetzung</td></tr><tr><td colspan="4">Output des Konsistenz-Prüftools</td></tr><tr><td>Testbericht</td><td>Es wird auf eine kryptographische Sicherung durch das Konsistenz-Prüftool selbst verzichtet.Es steht der TR-Prüfstelle für das betreffende Karten-Produkt aber frei, zusätzlich selbst eine kryptographische Sicherung an den Testbericht (z.B. in Form einer Signatur und/oder Verschlüsselung) anzubringen. In diesem Fall obliegt es der TR-Prüfstelle, zugehöriges Schlüsselmaterial (z.B. für die Prüfung der Signatur und/oder die Entschlüsselung) gesichert mit der den Testbericht nutzenden Stelle auszutauschen.Der vom Konsistenz-Prüftool ausgegebene Testbericht wird dem TR-Prüfbericht der TR-Prüfstelle für das betreffende Karten-Produkt beigefügt. Dieser TR-Prüfbericht wird insgesamt von der TR-Prüfstelle in Papierform unterschrieben und der TR-Zertifizierungsstelle des BSI</td><td>---</td><td>---</td></tr></table>

<!-- page: 20 -->

<table><tr><td>Artefakt</td><td>Technische / Organisatorische Lö-sung</td><td>Typ des Signatur-schlüssels</td><td>Speicherort des Si-gnaturprüfschlüssels(abgesehen von der Schlüsseltabelle der TR-Zertifi-zierungsstelle des BSI, sie-he Kap. 6)</td></tr><tr><td></td><td>übermittelt.</td><td></td><td></td></tr></table>

Tabelle 5: Artefakte und ihre Sicherungsmechanismen

# Hinweis:

Die Signaturen über die XML-Schemata für Objektsystem-Spezifikationen, Fingerprint-Sollwerte, Übersetzungstabellen und Testberichte sowie die Signaturen über die XML-Dateien der Objektsystem-Spezifikationen (XML-Master / XML-Derivat) und der Übersetzungstabellen sind nicht Bestandteil der zuvor genannten XML-Strukturen. Diese Signaturen werden jeweils als äußere Signaturen an die XML-Schemata bzw. XML-Dateien angebracht. Hintergrund hierfür ist, dass XML-Signaturen für XML-Schemata nach dem standardisierten XML-Signatur-Verfahren nicht möglich sind. Um eine einheitliche Implementierung der Signaturprüfung im Konsistenz-Prüftool zu erreichen, wird auch für XML-Dateien entsprechend mit einer äußeren Signatur gearbeitet. Weiterer Vorteil äußerer Signaturen im vorliegenden Fall ist die größere Flexibilität bzgl. der Auswahl kryptographischer Verfahren.

<!-- page: 21 -->

# 4 Übersicht über die Signaturschlüsselpaare

In der nachfolgenden Tabelle 6 wird eine Übersicht über die benötigten Typen von Signaturschlüsselpaaren (bzw. Signaturschlüsseln und zugehörigen Signaturprüfschlüsseln), deren Verwendungszweck und deren Inhaber bzw. Nutzer gegeben. Siehe hierzu auch Kap. 3.

Notation: In der letzten Tabellenspalte werden nur diejenigen Stellen benannt, die mindestens den betreffenden Signaturprüfschlüssel (direkt oder indirekt, z.B. bei der Nutzung des Konsistenz-Prüftools) verwenden.

<table><tr><td>Signaturschlüsselpaar(Signaturschlüssel / Signaturprüfschlüssel)</td><td>Verwendungszweck des Signaturschlüssels</td><td>Generierende Stelle / Inhaber des Signaturschlüsselpaars</td><td>Verwendende Stelle des Signaturprüfschlüssels</td></tr><tr><td>S_Prüftool-Code / P_Prüftool-Code</td><td>Signatur über die Implementierung des Konsistenz-Prüftools</td><td>gematik</td><td>TR-Zertifizierungsstelle (BSI)TR-Prüfstellen für Kar- ten-ProdukteHinweis:Der Signaturprüfschlüssel P_Prüftool-Code ist im Konsis- tenz-Prüftool enthalten.</td></tr><tr><td>S_Prüftool-Schema / P_Prüftool-Schema</td><td>Signatur über die zum Konsistenz-Prüftool zugehörigen XML-Schemata für Objektsystem-Spezifikationen, Fingerprint-Sollwerte, Übersetzungstabellen und Testberichte</td><td>gematik</td><td>TR-Zertifizierungsstelle (BSI)TR-Prüfstellen für Kar- ten-ProdukteHinweis:Der Signaturprüfschlüssel P_Prüftool-Schema ist im Konsistenz-Prüftool enthalten.</td></tr><tr><td>S_Prüftool-Dok / P_Prüftool-Dok</td><td>Signatur der Benutzerdokumentation zum Konsistenz-Prüftool (sofern elektronische Auslieferung vorgesehen)</td><td>gematik</td><td>TR-Zertifizierungsstelle (BSI)TR-Prüfstellen für Kar- ten-Produkte</td></tr><tr><td>S_Objektsys-Spez / P_Objektsys-Spez</td><td>Signatur über die XML-Da-tei der Objektsystem-Spezi-fikation (XML-Master / XML-Derivat)</td><td>gematik</td><td>TR-Zertifizierungsstelle (BSI)TR-Prüfstellen für Kar- ten-ProdukteHinweis:Der Signaturprüfschlüssel P_Objektsys-Spez ist in der zur Objektsystem-Spezifika- tion zugehörigen Konfigura- tionsdatei für das Konsistenz- Prüftool enthalten.</td></tr></table>

<!-- page: 22 -->

<table><tr><td>Signaturschlüsselpaar(Signaturschlüssel / Signaturprüfschlüssel)</td><td>Verwendungszweck des Signaturschlüssels</td><td>Generierende Stelle / Inhaber des Signaturschlüsselpaars</td><td>Verwendende Stelle des Signaturprüfschlüssels</td></tr><tr><td>S_Plattform-FP / P_Plattform-FP</td><td>Signatur über das Challenge/Fingerprint-Referenzwert-Paar einer Karten-Plattform</td><td>CC-Prüfstelle der betreffenden Karten-Plattform</td><td>TR-Zertifizierungsstelle (BSI)TR-Prüfstellen für Karten-Produkte, die auf der betreffenden Karten-Plattform aufsetzenHinweis:Der Signaturprüfschlüssel P_Plattform-FP ist in der zum Challenge/Fingerprint-Referenzwert-Paar zugehörigen Konfigurationsdatei für das Konsistenz-Prüftool enthalten.</td></tr><tr><td>S_Übersetzung / P_Übersetzung</td><td>Signatur über die Übersetzungstabelle (XML-Datei) zu einer Karten-Plattform</td><td>CC-Prüfstelle der (dem betreffenden Karten-Produkt unterliegenden) Karten-Plattform oder TR-Prüfstelle des betreffenden Karten-Produktes</td><td>TR-Zertifizierungsstelle (BSI)TR-Prüfstelle des betreffenden Karten-ProduktesHinweis:Der Signaturprüfschlüssel P_Übersetzung ist in der zur Übersetzungstabelle zugehörigen Konfigurationsdatei für das Konsistenz-Prüftool enthalten.</td></tr><tr><td>S_Schlüsselabelle / P_Schlüsselabelle</td><td>Signatur über die Schlüssel-tabelle mit den Signatur-prüfschlüsseln</td><td>TR-Zertifizierungsstelle (BSI)</td><td>gematikTR-Prüfstellen für Kar-ten-Produkte</td></tr></table>

Tabelle 6: Übersicht der Signaturschlüsselpaare

Es besteht die Möglichkeit, die Signaturschlüsselpaare

• (S_Prüftool-Code, P_Prüftool-Code),

• (S_Prüftool-Schema, P_Prüftool-Schema),

• (S_Prüftool-Dok, P_Prüftool-Dok) und

• (S_Objektsys-Spez, P_Objektsys-Spez)

zusammenzufassen, also durch ein einziges Schlüsselpaar zu repräsentieren.

Für die sichere (d.h. integre und authentische) Auslieferung der Signaturprüfschlüssel an die TR-Zertifizierungsstelle für die Schlüsselabelle (siehe Kap. 6) ist der jeweilige Inhaber des zugehörigen Signaturschlüsselpaars bzw. dessen zugeordnete Stelle verantwortlich.

<!-- page: 23 -->

## 5 Kryptographische Vorgaben

Für die in Kap. 3 genannten Signaturen soll RSA mit einer Schlüssellänge von mindestens 2048 Bit mit SHA-256 (mit einem ausreichend sicheren Signatur-/Paddingverfahren) verwendet werden.

Für die Erzeugung von Signaturen (siehe Kap. 3) soll (zunächst) eine PGP-Implementierung, die konform zur standardisierten Version OpenPGP gemäß [RFC 4880] ist, eingesetzt werden.

Die Generierung der Signaturschlüsselpaare soll ebenfalls durch eine solche PGP-Implementierung erfolgen. Die PGP-Signaturschlüsselpaare werden dabei in einem zu [RFC 4880] konformen PGP-Format angelegt; das Feld userID ist dabei mit dem Namen der Organisation, der der Inhaber des Signaturschlüsselpaars angehört, zu füllen. Für weitere Details hierzu sei auf die Benutzerdokumentation zum Konsistenz-Prüftool verwiesen.

Die für die Generierung eines Signaturschlüsselpaars eingesetzte PGP-Implementierung soll weiterhin für den Signaturprüfschlüssel die Erstellung und Ausgabe eines PGP-Fingerprints ermöglichen, der dann in der Schlüsseltabelle mit den Signaturprüfschlüsseln (siehe Kap. 6) hinterlegt wird.

## Hinweis:

Zukünftig ist vorgesehen, die PGP-Lösung durch eine andere, PKI-basierte Lösung, die sich an den Vorgaben der Technischen Richtlinie BSI TR-03116-1 ([TR-03116-1]) orientiert, zu ersetzen.

<!-- page: 24 -->

# 6 Schlüsselverwaltung

Zwecks Schlüsselverwaltung wird eine Schlüsselabelle mit den im Rahmen von TR-Konformitätsprüfungen von Karten-Produkten nach der Technischen Richtlinie BSI TR-03144 ([TR-03144]) verwendeten Signaturprüfschlüsseln (siehe auch Kap. 4) aufgesetzt und gepflegt.

Die Schlüsselabelle liefert eine Übersicht über die verwendeten Signaturprüfschlüssel und stellt für jeden eingetragenen Signaturprüfschlüssel folgende Informationen bereit:

- Name und Anschrift der Stelle, der der Inhaber des zugehörigen Signaturschlüsselpaars angehört.

Als Stelle kommt zur Auswahl:

CC-Prüfstelle für Karten-Plattform, gematik, TR-Prüfstelle für Karten-Produkt, TR-Zertifizierungsstelle (BSI).

- Name des Inhabers des zugehörigen Signaturschlüsselpaars.

• Schlüssel-ID des Signaturprüfschlüssels.

- Typ des Signaturprüfschlüssels.

Als Typ des Signaturprüfschlüssels kommt zur Auswahl:

P_Prüftool-Code, P_Prüftool-Schema, P_Prüftool-Dok, P_Objektsys-Spez, P_Plattform-FP, P_Übersetzung, P_Schlüsseltabelle.

- Laufzeit (insbesondere Ablaufdatum) des zugehörigen Signaturschlüsselpaars.

• PGP-Fingerprint des Signaturprüfschlüssels.

Es empfiehlt sich, für einen Signaturprüfschlüssel bzw. ein Signaturschlüsselpaar eine geeignete Vertreterregelung einzurichten bzw. pro Stelle mehrere Signaturschlüsselpaare bzw. Signaturprüfschlüssel vorzusehen.

Die Schlüsseltabelle enthält insbesondere den (bzw. die) Signaturprüfschlüssel der TR-Zertifizierungsstelle des BSI vom Typ P_Schlüsseltabelle.

Die Ausgestaltung und Verwaltung der Schlüsseltabelle erfolgt durch die TR-Zertifizierungsstelle des BSI. Die Schlüsselinhaber bzw. deren zugeordnete Stelle haben der TR-Zertifizierungsstelle des BSI für die Schlüsseltabelle ihre Signaturprüfschlüssel sowie die benötigten weiteren Informationen zu ihren Schlüsseln in integrer und authentischer Weise bereitzustellen. Die Vergabe der Schlüssel-ID für einen Signaturprüfschlüssel erfolgt durch die TR-Zertifizierungsstelle des BSI. Die Schlüsseltabelle unterliegt einer Versionierung und wird mit Versionsnummer und Datum versehen.

Die Schlüsseltabelle kann für Zwecke der TR-Konformitätsprüfung von Karten-Produkten nach der Technischen Richtlinie BSI TR-03144 ([TR-03144]) von der TR-Zertifizierungsstelle des BSI von den in eine solche Prüfung involvierten Stellen bezogen werden. Gleiches gilt für Zwecke weitergehender Prüf- oder Zulassungs-Prozesse/Verfahren von Karten-Plattformen und Karten-Produkten auf Seiten der gematik, die außerhalb der vorgenannten TR-Konformitätsprüfung von Karten-Produkten liegen.

Hinweis: Je nach Erfordernis kann die Schlüsselabelle auch an CC-Prüfstellen weitergegeben werden, die im Rahmen der CC-Zertifizierung von Karten-Produkten als Sichere Signaturerstellungs-einheit (SSEE) nach eIDAS vom Konsistenz-Prüftool Gebrauch machen wollen.

<!-- page: 25 -->

Für eine integre und authentische Auslieferung der Schlüsseltabelle wird diese von der TR-Zertifizierungsstelle des BSI unter Verwendung eines Signaturschlüssels vom Typ S_Schlüsseltabelle signiert und zusammen mit ihrer Signatur ausgeliefert. Der für die Prüfung der Signatur über die Schlüsseltabelle relevante Signaturprüfschlüssel vom Typ P_Schlüsseltabelle wird mit seiner Schlüssel-ID in der Schlüsseltabelle ausgewiesen. (Hinweis: Auf eine Signatur eines jeden einzelnen in der Schlüsseltabelle eingetragenen Signaturprüfschlüssels durch die TR-Zertifizierungsstelle des BSI kann (und soll aus Effizienzgründen) verzichtet werden, da eine Signatur über die Schlüsseltabelle, die insbesondere für jeden eingetragenen Signaturprüfschlüssel seinen PGP-Fingerprint beinhaltet, als ausreichend zu erachten ist.)

<!-- page: 26 -->

# Literaturverzeichnis

[TR-03106] BSI TR-03106 eHealth - Zertifizierungskonzept für Karten der Generation G2, aktuelle Fassung, BSI

[TR-03143] BSI TR-03143 eHealth - G2-COS Konsistenz-Prüftool, aktuelle Fassung, BSI

[TR-03144] BSI TR-03144 eHealth - Konformitätsnachweis für Karten-Produkte der Kartengeneration G2, aktuelle Fassung, BSI

[TR-03116-1] BSI TR-03116-1 Kryptographische Vorgaben für Projekte der Bundesregierung, Teil 1: Telematikinfrastruktur, aktuelle Fassung, BSI

[RFC 4880] RFC 4880, J. Callas, L. Donnerhacke, H. Finney, D. Shaw, R. Thayer, OpenPGP Message Format, 2007, IETF
