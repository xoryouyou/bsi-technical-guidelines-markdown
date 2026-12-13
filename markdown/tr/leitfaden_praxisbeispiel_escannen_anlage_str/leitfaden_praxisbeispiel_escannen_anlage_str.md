---
source: "tr/leitfaden_praxisbeispiel_escannen_anlage_str.pdf"
doc: "leitfaden_praxisbeispiel_escannen_anlage_str"
pages: 13
sha256: "884fdef3e0f1a61640054d4042d879022d4337c5cfddabfd2e9972c697596437"
converter: "baidu/Unlimited-OCR-2 (transformers 4.57.1, revision 5632329a32e1)"
figures: 4
converted: 2026-12-06
---

## Inhaltsverzeichnis

- [Leitfaden: E-Scannen für Bundesbehörden](#leitfaden-e-scannen-f-r-bundesbeh-rden)
- [1 Einleitung](#1-einleitung)
- [2 Strukturanalyse](#2-strukturanalyse)
- [2.1 IT-Systeme und Anwendungen](#2-1-it-systeme-und-anwendungen)
- [Tabellenverzeichnis](#tabellenverzeichnis)
- [Abbildungsverzeichnis](#abbildungsverzeichnis)
- [Literaturverzeichnis](#literaturverzeichnis)
- [Herausgeber](#herausgeber)
- [Ansprechpartner](#ansprechpartner)
- [Stand](#stand)
- [Bildnachweis](#bildnachweis)

<!-- page: 0 -->

![Figure](images/image_000000_b71356238b12137b.png)

## Leitfaden: E-Scannen für Bundesbehörden

Ersetzendes Scannen gemäß EGovG und
TR-RESISCAN

Anlage (STR): Muster Strukturanalyse

<!-- page: 1 -->

# Inhaltsverzeichnis

1 Einleitung 3

2 Strukturanalyse 3

2.1 IT-Systeme und Anwendungen 3

2.2 Netze und Kommunikationsbeziehungen 7

2.3 Datenobjekte 8

<!-- page: 2 -->

## 1 Einleitung

Hinweis: Die vorliegende Anlage 1 des Leitfadens „E-Scannen für Bundesbehörden“ kann als Dokumentenvorlage für die Erstellung einer Strukturanalyse gemäß der TR-RESISCAN genutzt werden.

Wie in Abschnitt 4 des Leitfadens „E-Scannen für Bundesbehörden“ näher erläutert, beginnt die Einführung des Ersetzenden Scannens mit der Strukturanalyse, in der die relevanten Bestandteile des existierenden oder geplanten Scansystems bzw. Scanprozesses identifiziert werden. Hierbei werden die folgenden Aspekte betrachtet:

- IT-Systeme und Anwendungen (siehe Abschnitt 2.1),

- Netze und Kommunikationsbeziehungen (siehe Abschnitt 2.2) und

• Datenobjekte (siehe Abschnitt 2.3).

Zielgruppe des Musters Strukturanalyse sind vorrangig

• IT-Sicherheitsbeauftragte und

- Mitarbeiterinnen und Mitarbeiter der IT-Abteilung.

Eine Unterstützung durch die für den Scanprozess fachliche verantwortliche Organisationseinheit ist empfehlenswert.

## 2 Strukturanalyse

## 2.1 IT-Systeme und Anwendungen

Im Zuge der Identifikation der relevanten IT-Systeme und Anwendungen des Scansystems wird ein bereinigter Netzplan (siehe Abbildung 1) erstellt, der auch Ausgangspunkt für die mögliche Auditierung und Zertifizierung des Scanprozesses ist. Das zu betrachtende Scansystem umfasst dabei die zum Scannen notwendigen Komponenten inklusive der Schnittstellen zu den angrenzenden Systemen (z.B. E-Akte-System, TR-ESOR-System).

Das Scansystem der Behörde ist im reduzierten Netzplan in Abbildung 1 im Überblick dargestellt. Der behördenspezifische Netzplan kann auf Basis des Powerpoint-Templates zur Muster-Strukturanalyse erstellt werden.

Hinweis: Dieser reduzierte Netzplan muss an das konkrete Scansystem der Behörde angepasst werden und bildet die Grundlage für die weiteren Betrachtungen.

<!-- page: 3 -->

![Figure](images/image_000001_9b66874f8f67d574.png)

Wie in Abbildung 1 ersichtlich, umfasst das exemplarische Scansystem eine Reihe von Systemen (Sx) (siehe
<MERGE>

Tabelle 1) und darauf laufenden Anwendungen (Ay) (siehe Tabelle 2).

Die hierbei identifizierten Systeme und Anwendungen bilden die Grundlage für die Bestimmung der notwendigen Sicherheitsmaßnahmen bei der Umsetzung der Anforderung A.T.1 (siehe auch Abschnitt 6.2 des Leitfadens), welche letztlich die Implementierung der relevanten Maßnahmen aus dem Grundschutz-Kompendium des BSI [BSI-GSK] fordert.

Hinweis: Die nachfolgende Tabelle muss an den konkreten Netzplan des Scansystems der Behörde angepasst werden.

<table><tr><td>ID</td><td>IT-System</td><td>Beschreibung</td><td>Ausprägung Anwenderbehörde</td></tr><tr><td>S1</td><td>Scanner</td><td>Scanner für die Erzeugung eines Scanproduktes aus dem scanrelevanten Papierdokument.Hinweis: Dieser Scanner kann lokal (z. B. über USB) oder über ein Netzwerk an die Scan-Workstation (S2) angeschlossen sein.</td><td></td></tr><tr><td>S2</td><td>Scan-Workstation</td><td>Bildet die Ablaufumgebung für die Scan-Software (A1), die für die stationäre Digitalisierung der Papierdokumente genutzt wird.Hinweis: In der Praxis kann die hier betrachtete „Scan-Workstation“ durch mehrere gleichartige Rechnersysteme realisiert sein, die im Rahmen der Strukturanalyse zusammen betrachtet werden können.</td><td></td></tr></table>

<!-- page: 4 -->

<table><tr><td>ID</td><td>IT-System</td><td>Beschreibung</td><td>Ausprägung Anwenderbehörde</td></tr><tr><td>S3</td><td>Qualitätssicherungs (QS)-Workstation</td><td>Bildet die Ablaufumgebung für die QS-Software (A2), die zur Qualitätssicherung der Scanprodukte und zur Erzeugung des Transfervermerks eingesetzt wird.Hinweis: Sofern die IT-Plattform der Scan-Workstation und der QS-Workstation identisch ist, können die beiden IT-Systeme zusammengefasst betrachtet werden.</td><td></td></tr><tr><td>S4</td><td>Scan-Server</td><td>Bildet die Ablaufumgebung für den Scan-Service (A3), der für die Integration der Scan- und QS-Software mit den angrenzenden Zielsystemen und der mobilen Scan-App sorgt.</td><td></td></tr><tr><td>S5</td><td>Firewall</td><td>Dient der Netzwerksegmentierung innerhalb der bestehenden IT-Infrastruktur und trennt das scanspezifische interne Netz von den anderen internen bzw. externen Netzen.</td><td></td></tr><tr><td>S6</td><td>Router</td><td>Sorgt für die IP-basierte Kommunikation mit den angrenzenden Systemen (E-Akte- und TR-ESOR-System) bzw. dem Intranet.</td><td></td></tr><tr><td>S7</td><td>Proxyserver</td><td>Server auf dem ein als Application Level Gateway fungierender Apache (A4) läuft, der die TLS-gesicherte Übertragung von extern erzeugten Scanprodukten an den auf dem Scan-Server (S4) laufenden Scan-Service (A3) ermöglicht.</td><td></td></tr><tr><td>S8</td><td>Smartphone</td><td>Stellt die Ablaufumgebung für die Scan-App (A5) bereit, die die mobile Erfassung von beleghaften Dokumenten und die gesicherte Übertragung der entsprechenden Scanprodukte an den auf dem Scan-Server (S4) laufenden Scan-Service (A3) ermöglicht.</td><td></td></tr><tr><td>S9</td><td>IS-Hardware\( ^{1} \)</td><td>Signatur-/Siegelkarte zur Integritätssicherung des Scanprodukts und Transfervermerks</td><td></td></tr></table>

Tabelle 1: IT-Systeme im Scansystem der [Organisation]

$ ^{1} $  Besteht nur wenn Signatur/Siegel auf Basis von Signatur- oder Siegelkarte erzeugt wird.

<!-- page: 5 -->

Für die IT-Systeme und Anwendungen sollen $ ^{2} $  Verantwortliche definiert werden.

Hinweis: Die nachfolgende Tabelle muss an den konkreten Netzplan des Scansystems der Behörde angepasst werden.

<table><tr><td>ID</td><td>Anwendung</td><td>Beschreibung</td><td>Ausprägung Anwenderbehörde</td></tr><tr><td>A1</td><td>Scan-Software</td><td>Client-Software, die auf der Scan-Workstation (S2) läuft und für die digitale Erfassung von Papierdokumenten genutzt wird.</td><td></td></tr><tr><td>A2</td><td>QS-Software</td><td>Client-Software, die auf der QS-Workstation (S3) läuft und für die Qualitätssicherung der Scanprodukte und zur Erzeugung des Transfervermerks genutzt wird.</td><td></td></tr><tr><td>A3</td><td>Scan-Service</td><td>Dienst, der auf dem Scan-Server (S4) läuft und für die Integration der Scan-Software (A1) und QS-Software (A2) mit den angrenzenden Systemen (E-Akte- und TR-ESOR-System) und der mobilen Scan-App (A5) und zur Integritätssicherung genutzt wird.</td><td></td></tr><tr><td>A4</td><td>Apache</td><td>Dienst, der auf dem Proxyserver (S7) als Application Level Gateway läuft und die TLS-gesicherte Übertragung von extern erzeugten Scanprodukten von der Scan-App (A5) an den Scan-Service (A3) ermöglicht.</td><td></td></tr><tr><td>A5</td><td>Scan-App</td><td>Anwendung auf dem Smartphone (S8), die die mobile Erfassung von beleghaften Dokumenten und die gesicherte Übertragung der entsprechenden Scanprodukte an den Scan-Service (A3) ermöglicht.</td><td></td></tr><tr><td>A6</td><td>IS-Software</td><td>Software zur Erzeugung (qualifizierter) elektronischer Signaturen/Siegel oder Zeitstempel ggf. in Kommunikation mit dem qualifizierten Vertrauendiensteanbieter zur Integritätssicherung des Scanprodukts sowie Transfervermerks.</td><td></td></tr><tr><td>A7</td><td>Indexsoftware</td><td>Softwarekomponente für die automatische (z. B. durch OCR) oder manuelle Bereitstellung von zum Scanprodukt (D2) gehörigen Index- und Metadaten (D3). Diese Index-Software kann wie hier dargestellt auf der Scan-</td><td></td></tr></table>

$ ^{2} $  Siehe [BSI-TR03138] (A.O.1 f)). Hinweis: Sofern beispielsweise eine bestimmte Organisationseinheit für alle IT-Systeme und Anwendungen verantwortlich ist, kann hier auf eine differenzierte Betrachtung in den Tabellen hier verzichtet werden.

<!-- page: 6 -->

<table><tr><td>ID</td><td>Anwendung</td><td>Beschreibung</td><td>Ausprägung Anwenderbehörde</td></tr><tr><td></td><td></td><td>Workstation, einem eigenständigen Indexier-Arbeitsplatz oder innerhalb einer entsprechenden Fachanwendung betrieben werden</td><td></td></tr></table>

Tabelle 2: Anwendungen im Scansystem von [Organisation]

# 2.2 Netze und Kommunikationsbeziehungen

Zusätzlich zur Identifikation der IT-Systeme und Anwendungen müssen $ ^{3} $ im Rahmen der Strukturanalyse auch die Netze und Kommunikationsbeziehungen (siehe Abbildung 2) identifiziert werden, damit später adäquate Sicherheitsmaßnahmen $ ^{4} $ ausgewählt und umgesetzt werden können. Die behördenspezifische Darstellung der Netze und Kommunikationsbeziehungen kann auf Basis des Powerpoint-Templates zur Muster-Strukturanalyse erstellt werden.

Hinweis: Die nachfolgende Abbildung muss an den konkreten Netzplan des Scansystems der Behörde angepasst werden.

![Figure](images/image_000002_0e021ea6277c99f1.png)

<table><tr><td>ID</td><td>Netze und Kommunikationsbeziehungen</td><td>Beschreibung</td><td>Ausprägung Anwenderbehörde</td></tr><tr><td>N1</td><td>Scan-Netz</td><td>Im Scan-Netz befinden sich der Scanner (S1), die Scan-Workstation (S2), die QS-Workstation (S3) und der Scan-Server (S4).</td><td></td></tr></table>

$ ^{3} $  Siehe [BSI-TR03138] (A.G.1, e))

$ ^{4} $  Siehe [BSI-TR03138] (A.T.1)

<!-- page: 7 -->

<table><tr><td>ID</td><td>Netze und Kommunikationsbeziehungen</td><td>Beschreibung</td><td>Ausprägung Anwenderbehörde</td></tr><tr><td>N2</td><td>DMZ</td><td>In der De-Militarisierten-Zone (DMZ), die von den beiden Firewalls (S5) umschlossen wird, befindet sich der Proxyserver (S7).</td><td></td></tr><tr><td>N3</td><td>Internet</td><td>Das Internet wird für die Übertragung der extern erzeugten Scanprodukte genutzt.</td><td></td></tr><tr><td>K1</td><td>Scan-Server-TR-ESOR-System</td><td>Über diese Kommunikationsbeziehung werden die am Scan-Server integritätsgesicherten Scanprodukte, Index- und Metadaten, Transfervermerke etc. an das TR-ESOR-System zur langfristigen Aufbewahrung übergeben.</td><td></td></tr><tr><td>K2</td><td>Smartphone-Scan-Server</td><td>Über diese Kommunikationsbeziehung werden die am Smartphone erzeugten Scanprodukte etc. an den Scan-Server geleitet.</td><td></td></tr></table>

Tabelle 3: Netze und Kommunikationsbeziehungen im Scansystem von [Organisation]

# 2.3 Datenobjekte

Wie in der TR-RESISCAN gefordert, müssen $ ^{5} $ im Rahmen der Strukturanalyse die relevanten Dokumente und Datenobjekte identifiziert werden. Außerdem sollen $ ^{6} $ Verantwortliche für die jeweiligen Datenobjekte festgelegt werden. Die nachfolgende Tabelle der Datenobjekte basiert auf [BSI-TR03138-A] (Tabelle 1):

<table><tr><td>ID</td><td>Datenobjekt</td><td>Beschreibung</td><td>Ausprägung Datenobjekt Anwenderbehörde</td><td>Verantwortlichkeit</td></tr><tr><td>DO</td><td>Schriftgut aus dem Posteingang</td><td>Schriftgut, das per Post o. ä. eingegangen ist.</td><td></td><td></td></tr><tr><td>D1</td><td>Scanrelevantes Original</td><td>Papierdokument, das durch geeignete Vorbereitungsschritte (z. B. durch Entfernung des Kuverts, Umkopieren, Entklammern etc.) aus dem eingegangenen Schriftgut (DO) gewonnen und dem Scanprozess zugeführt wird.Hinweis: Die in einem konkreten Scansystem verarbeiteten und</td><td></td><td></td></tr></table>

$ ^{5} $  Siehe [BSI-TR03138] (A.O.1 b))

$ ^{6} $  Siehe [BSI-TR03138] (A.O.1 f)).

<!-- page: 8 -->

<table><tr><td>ID</td><td>Datenobjekt</td><td>Beschreibung</td><td>Ausprägung Datenobjekt Anwenderbehörde</td><td>Verantwortlichkeit</td></tr><tr><td rowspan="2"></td><td></td><td>nicht-verarbeitbaren Dokumenttypen7 müssen im Rahmen der Verfahrensdokumentation explizit aufgelistet werden. Dies erfolgt sinnvoller Weise in der Verfahrensanweisung (siehe Anlage 3).</td><td></td><td></td></tr><tr><td colspan="2">Die genau verarbeiteten Dokumente sind in Abschnitt 2.3 der Verfahrensanweisung aufgeführt.</td><td></td><td></td></tr><tr><td>D2</td><td>Scanprodukt</td><td>Elektronisches Abbild des Papierdokumentes (D1). Dieses wird durch den Scanner erzeugt und ggf. von der Scansoftware nachbearbeitet.</td><td></td><td></td></tr><tr><td>D3</td><td>Index- und Metadaten</td><td>Daten, die das Auffinden und die Nutzung des später abgelegten Scanproduktes ermöglichen bzw. erleichtern. Durch die hier manuell oder automatisch durch eine Formularerkennungs-Software vorgeschlagenen und im Rahmen der Qualitätssicherung überprüften bzw. ergänzten Index- und Metadaten wird die eindeutige Zuordnung der Dokumente zu einem Geschäftsvorfall sichergestellt, wodurch ein wesentliches Element der Ordnungsmäßigkeit gegeben ist.</td><td></td><td></td></tr><tr><td>D4</td><td>Transfervermerk</td><td>Mit dem Transfervermerk8 wird dokumentiert, wann und durch wen die Übertragung des Papierdokumentes in ein elektronisches Dokument stattgefunden hat.Hinweis: Im vorliegenden Beispiel des exemplarischen Scansystems (siehe Abbildung 1) wird der Transfervermerk vom Scan-Service (A3) erstellt.</td><td></td><td></td></tr><tr><td>D5</td><td>Sicherungsdaten</td><td>Sicherungsdaten sind Datenobjekte, die dem Schutz</td><td></td><td></td></tr></table>

$ ^{7} $  Siehe [BSI-TR03138] (A.G.1 a)).

$ ^{8} $  Siehe auch [BSI-TR03138] (A.NB.4).

<!-- page: 9 -->

<table><tr><td>ID</td><td>Datenobjekt</td><td>Beschreibung</td><td>Ausprägung Datenobjekt Anwenderbehörde</td><td>Verantwortlichkeit</td></tr><tr><td></td><td></td><td>der Integrität und ggf. Authentizität anderer Datenobjekte dienen.Hinweis: Im vorliegenden Beispiel des exemplarischen Scansystems (siehe Abbildung 1) werden zur Sicherung der Integrität der Scanprodukte fortgeschrittene elektronische Siegel9 eingesetzt.</td><td></td><td></td></tr><tr><td>D6</td><td>Protokolldaten</td><td>Die Protokolldaten dokumentieren zusätzliche sicherheitsrelevante Abläufe und Ereignisse. Sie unterstützen somit die Nachvollziehbarkeit der Abläufe und den Nachweis der Ordnungsmäßigkeit des Scanprozesses.</td><td></td><td></td></tr></table>

Tabelle 4: Relevante Datenobjekte und Dokumenttypen im Scansystem von [Organisation]

<!-- page: 10 -->

# Verzeichnisse

## Tabellenverzeichnis

Tabelle 1: IT-Systeme im Scansystem der [Organisation] 5

Tabelle 2: Anwendungen im Scansystem von [Organisation] 7

Tabelle 3: Netze und Kommunikationsbeziehungen im Scansystem von [Organisation]...... 8

Tabelle 4: Relevante Datenobjekte und Dokumenttypen im Scansystem von [Organisation]10

## Abbildungsverzeichnis

Abbildung 1: Netzplan des Scansystems der [Organisation]...... 4

Abbildung 2: Netze und Kommunikationsbeziehungen im Scansystem von [Organisation] ... 7

## Literaturverzeichnis

[BSI-GSK] Bundesamt für Sicherheit in der Informationstechnik (BSI): IT-Grundschutz-Kompendium, https://www.bsi.bund.de/DE/Themen/ITGrundschutz/ITGrundschutzKompendium/itgrundschutzKompendium_node.html

[BSI-TR03138] Bundesamt für Sicherheit in der Informationstechnik (BSI): Ersetzendes Scannen (RESISCAN), BSI TR-03138 https://www.bsi.bund.de/DE/Publikationen/TechnischeRichtlinien/tr03138/index_htm.html

[BSI-TR03138-A] Bundesamt für Sicherheit in der Informationstechnik (BSI): Ersetzendes Scannen – Anwendungshinweis A: Ergebnis der Risikoanalyse, BSI TR-03138-A, Version 1.2, 2018

<!-- page: 11 -->

# Impressum

## Herausgeber

Der Beauftragte der Bundesregierung für Informationstechnik, 10557 Berlin

## Ansprechpartner

Programm Dienstekonsolidierung

Postanschrift: Alt-Moabit 140, 10557 Berlin

Hausanschrift: Englische Str. 30, 10587 Berlin

Referatspostfach: DGII1@bmi.bund.de

Internet: www.cio.bund.de

## Stand

27.04.2020

## Bildnachweis

James Brey/GettyImages

Die Publikation wird kostenlos abgegeben und ist nicht zum Verkauf bestimmt.

Sie darf weder von Parteien noch von Wahlwerbern oder Wahlhelfern während eines Wahlkampfes zum Zwecke der Wahlwerbung verwendet werden.

Dies gilt für Bundestags-, Landtags- und Kommunalwahlen sowie für Wahlen zum Europäischen Parlament.

Nachdruck, auch auszugsweise, ist genehmigungspflichtig.

<!-- page: 12 -->

![Figure](images/image_000003_086da33fd6217d96.png)
