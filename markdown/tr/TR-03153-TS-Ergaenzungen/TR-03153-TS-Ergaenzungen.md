---
source: "tr/TR-03153-TS-Ergaenzungen.pdf"
doc: "TR-03153-TS-Ergaenzungen"
pages: 9
sha256: "870f0bc83c9848c7416c4bec19fc5d390af1514adf30fb66bae2de234fbfa8c1"
converter: "baidu/Unlimited-OCR-2 (transformers 4.57.1, revision 5632329a32e1)"
figures: 1
converted: 2026-12-06
---

## Inhaltsverzeichnis

- [1.1 Schlüsselworte](#1-1-schl-sselworte)
- [2.1 Architektur des Sicherheitsmoduls](#2-1-architektur-des-sicherheitsmoduls)
- [2.1.2 Prüfung zu der genutzten Architektur des Sicherheitsmoduls](#2-1-2-pr-fung-zu-der-genutzten-architektur-des-sicherheitsmoduls)
- [2.2 Ergänzende Testfälle zu Log-Nachrichten](#2-2-erg-nzende-testf-lle-zu-log-nachrichten)
- [2.2.2 Prüfung der ergänzenden Log-Nachrichten](#2-2-2-pr-fung-der-erg-nzenden-log-nachrichten)

<!-- page: 0 -->

# Klarstellungen und Anwendungshinweise zu BSI TR-03153-TS und BSI-CC-PP-0105-V2-2020

17. November 2020

![Figure](images/image_000000_6749ca855671d980.png)

<!-- page: 1 -->

# 1 Einleitung

Dieses Dokument ergänzt [TR-03153-TS] sowie die [Erg. TR-03153-TS] um Prüfanweisungen basierend auf den Klarstellungen und Anwendungshinweisen zu BSI TR-03153 und BSI-CC-PP-0105-V2-2020 [KuA TR-03153 CC-PP-0105]. Das Grundlagendokument für die Konformitätsprüfung ist weiterhin die Testspezifikation [TR-03153-TS], ergänzt um die Hinweise aus [Erg. TR-03153-TS] und das vorliegende Dokument.

## 1.1 Schlüsselworte

Anforderungen als Ausdruck normativer Festlegungen werden durch die in Großbuchstaben geschriebenen deutschen Schlüsselworte MUSS / MÜSSEN, DARF NICHT / DÜRFEN NICHT, VERPFLICHTEND, SOLLTE / SOLLTEN, EMPFOHLEN, SOLLTE NICHT / SOLLTEN NICHT, KANN / KÖNNEN / DARF / DÜRFEN, und OPTIONAL gekennzeichnet. Die verwendeten Schlüsselworte sind auf Basis der folgenden Übersetzungstabelle gemäß [RFC-2119] zu interpretieren:

<table><tr><td>Deutsch</td><td>Englisch</td></tr><tr><td>MUSS / MÜSSEN</td><td>MUST</td></tr><tr><td>DARF NICHT / DÜRFEN NICHT</td><td>MUST NOT</td></tr><tr><td>VERPFLICHTEND</td><td>REQUIRED</td></tr><tr><td>SOLLTE / SOLLTEN</td><td>SHOULD</td></tr><tr><td>SOLLTE NICHT / SOLLTEN NICHT</td><td>SHOULD NOT</td></tr><tr><td>EMPFOHLEN</td><td>RECOMMENDED</td></tr></table>

# 2 Ergänzende Prüfungen

In diesem Abschnitt werden ergänzende Prüfungen spezifiziert. Diese sollen den korrekten Betrieb der TSE sowie eine einheitliche Struktur der durch die TSE erzeugten Log-Nachrichten gewährleisten.

Alle Prüfungen MÜSSEN im Rahmen einer Konformitätsprüfung nach [TR-03153-TS] durchgeführt werden, es sei denn, im Folgenden werden anderweitige Angaben gemacht.

## 2.1 Architektur des Sicherheitsmoduls

Diese Gruppe enthält ergänzende Prüfungen, welche die Architektur des Sicherheitsmoduls bewerten. Hierbei MUSS die Prüfstelle testen, ob die vorliegende TSE den Klarstellungen und Anwendungshinweisen aus [KuA TR-03153 CC-PP-0105] genügt.

### 2.1.1 Ergänzende Angaben zum ICS

Der Hersteller MUSS ergänzend zum Implementation Conformance Statement (ICS) eine Dokumentation bereitstellen, in der die logische Architektur des Sicherheitsmoduls in Bezug auf die Anforderungen aus [KuA TR-03153 CC-PP-0105] beschrieben wird.

Hieraus MUSS insbesondere Folgendes hervorgehen:

- Werden mehrere SMAERS-Einheiten auf einer SMAERS zusammengefasst?

• Umfasst die Architektur mehrere SMAERS?

- Werden mehrere CSP-Einheiten auf einem CSP betrieben? Liegt ein Cluster-Betrieb vor?

<!-- page: 2 -->

• Umfasst die Architektur mehrere CSP?

- Wie sind SMAERS(-Einheiten) und CSP(-Einheiten) miteinander verbunden? Gibt es Fernverbindungen?

• Wie sprechen die Aufzeichnungssysteme die TSE an?

Kann die TSE in verschiedenen Konfigurationen betrieben werden, so MUSS die Dokumentation für jede mögliche Konfiguration mit dem Prüfbericht vorgelegt werden.

## 2.1.2 Prüfung zu der genutzten Architektur des Sicherheitsmoduls

Die folgenden zusätzlichen Prüfungen MÜSSEN von der Prüfstelle durchgeführt werden:

<table><tr><td>Testfall-ID</td><td>Beschreibung</td></tr><tr><td>SM_ARCH_01</td><td>Prüfung, ob die Technische Sicherheitseinrichtung genau einen eindeutigen Signaturschlüssel besitzt, welcher im Sicherheitsmodul gespeichert ist.</td></tr><tr><td>SM_ARCH_02</td><td>Prüfung, ob jede Technische Sicherheitseinrichtung genau ein Sicherheitsmodul enthält.</td></tr><tr><td>SM_ARCH_03</td><td>Prüfung, ob das Sicherheitsmodul jeder Technischen Sicherheitseinrichtung aus einer Sicherheitsmodulanwendung und einem Krypto-Kern besteht.</td></tr><tr><td>SM_ARCH_04</td><td>Prüfung, ob die Sicherheitsmodulanwendung des Sicherheitsmoduls einer Technischen Sicherheitseinrichtung aus genau einer SMAERS-Einheit besteht, welche über genau einen eindeutigen Transaktionszähler verfügt.</td></tr><tr><td>SM_ARCH_05</td><td>Prüfung, ob der Krypto-Kern des Sicherheitsmoduls einer Technischen Sicherheitseinrichtung aus genau einer CSP-Einheit besteht, welche über genau einen Signatur-Schlüssel (inkl. zugehörigem Signaturzähler) verfügt.</td></tr><tr><td>SM_ARCH_06</td><td>Prüfung, ob die SMAERS-Einheit einer Technischen Sicherheitseinrichtung immer eineindeutig der CSP-Einheit der jeweiligen Technischen Sicherheitseinrichtung zugeordnet ist und umgekehrt. Insbesondere ist jedem Signaturschlüssel einer CSP-Einheit eines CSPs genau ein Transaktionszähler einer SMAERS-Einheit eines SMAERS zugeordnet und umgekehrt.</td></tr><tr><td>SM_ARCH_07</td><td>Prüfung, ob jedes Aufzeichnungssystem genau einem Signaturschlüssel genau einer CSP-Einheit und genau einem Transaktionszähler genau einer SMAERS-Einheit zugeordnet wird.</td></tr><tr><td>SM_ARCH_08</td><td>Prüfung, ob ein Aufzeichnungssystem bei Betrieb von mehreren TSEn auf SMAERS und CSP immer nur genau einer TSE zugeordnet wird.</td></tr><tr><td>SM_ARCH_09</td><td>Prüfung, ob zeitnah aufgezeichnet werden kann, wenn die TSE mit der im ICS angegebenen Anzahl von maximalen Clients und Transaktionen parallel angesprochen wird. Hierbei muss jeder Client mindestens alle MAX_UPDATE_DELAY-Sekunden die Transaktion aktualisieren.</td></tr></table>

## 2.2 Ergänzende Testfälle zu Log-Nachrichten

Im Rahmen von [KuA TR-03153 CC-PP-0105] wurden zusätzliche Log-Nachrichten des Typs System-Log definiert. Diese MÜSSEN auch im Rahmen der Konformitätsprüfung geprüft werden.

### 2.2.1 Ergänzende ICS-Angaben

Der Hersteller MUSS alle Log-Nachrichten, die über die in der [TR-03151] definierten Log-Nachrichten hinausgehen, auflisten und die Auflistung der Prüfstelle zur Verfügung stellen. Die Auflistung umfasst das genaue Format und ist Teil der Herstellerdokumentation. Bei der Angabe des Formates muss sich an die

<!-- page: 3 -->

Struktur der Log-Beschreibung aus [TR-03151] gehalten werden. Die Prüfstelle MUSS diese Auflistung auf Konformität zu [KuA TR-03153 CC-PP-0105] prüfen und MUSS der Zertifizierungsstelle im Prüfbericht darüber berichten.

## 2.2.2 Prüfung der ergänzenden Log-Nachrichten

Die folgenden zusätzlichen Prüfungen MÜSSEN von der Prüfstelle durchgeführt werden:

<table><tr><td>Testfall-ID</td><td>Beschreibung</td></tr><tr><td>EXP_LOG_18</td><td>Formale und praktische Prüfung, ob die TSE ausschließlich solche Log-Nachrichten produziert, die in der [TR-03151] und den [KuA TR-03153 CC-PP-0105] definiert sind. Die Prüfung erfolgt sowohl anhand der Herstellerangaben als auch durch Durchsicht aller während der Durchführung der Gesamtheit der Tests auftretenden Log-Nachrichten1.</td></tr><tr><td>EXP_LOG_19</td><td>Prüfung, ob die TSE alle2 von [TR-03151] und [KuA TR-03153 CC-PP-0105] als verpflichtend eingestuften Log-Nachrichten erstellt.</td></tr></table>

Die folgenden ergänzenden Prüfungen MÜSSEN von der Prüfstelle durchgeführt werden. Der jeweilige Template-Testfall ist für alle $ ^{3} $ in der darauf folgenden Tabelle aufgelisteten Events / Befehlsaufrufe durchzuführen. Nur bei Lognachrichten, welche laut [KuA TR-03153 CC-PP-0105] bzw. [TR-03151], durch optionale Funktionalitäten erzeugt werden, sind auch die passenden Template-Testfälle OPTIONAL. Ein Beispiel hierfür ist deleteStoredData.

<table><tr><td>Testfall-ID</td><td>Beschreibung</td></tr><tr><td>EXP_LOG_20_Template</td><td>Prüfung, ob eine Log-Nachricht für das abzusichernde Ereignis (Event) bzw. den Befehlssaufruf erstellt wurde.</td></tr></table>

Auf Testfall EXP_LOG_20_Template anzuwendende Verfeinerungen:

<table><tr><td>Testfall-ID</td><td>Event / aufgerufener Befehl</td></tr><tr><td>EXP_LOG_20_A</td><td>initialize</td></tr><tr><td>EXP_LOG_20_B</td><td>updateTime</td></tr><tr><td>EXP_LOG_20_C</td><td>disableSecureElement</td></tr><tr><td>EXP_LOG_20_D</td><td>authenticateUser</td></tr><tr><td>EXP_LOG_20_E</td><td>logOut</td></tr><tr><td>EXP_LOG_20_F</td><td>unblockUser</td></tr><tr><td>EXP_LOG_20_G</td><td>authenticateSmaersAdmin</td></tr></table>

$ ^{1} $  Stellt die Prüfstelle während der Durchführung der Testfälle fest, dass andere, nicht in den genannten Dokumenten definierte, Log-Nachrichten erstellt werden, so MUSS dies im Prüfbericht festgehalten werden.

$ ^{2} $  Gemäß Kapitel 3 [KuA TR-03153 CC-PP-0105] sind nach älteren Versionen der Schutzprofile zertifizierte Sicherheitsmodule von der Verpflichtung, bestimmte System-Logs zu erzeugen, ausgenommen. Genaueres ist den Anwendungshinweisen selbst zu entnehmen.

$ ^{3} $  Gemäß Kapitel 3 [KuA TR-03153 CC-PP-0105] sind nach älteren Versionen der Schutzprofile zertifizierte Sicherheitsmodule von der Verpflichtung, bestimmte System-Logs zu erzeugen, ausgenommen. Genaueres ist den Anwendungshinweisen selbst zu entnehmen.

<!-- page: 4 -->

<table><tr><td>Testfall-ID</td><td>Event / aufgerufener Befehl</td></tr><tr><td>EXP_LOG_20_H</td><td>updateDevice</td></tr><tr><td>EXP_LOG_20_I</td><td>updateDeviceCompleted</td></tr><tr><td>EXP_LOG_20_J</td><td>startAudit</td></tr><tr><td>EXP_LOG_20_K</td><td>configureLogging</td></tr><tr><td>EXP_LOG_20_L</td><td>enterSecureState</td></tr><tr><td>EXP_LOG_20_M</td><td>exitSecureState</td></tr><tr><td>EXP_LOG_20_N</td><td>selfTest</td></tr><tr><td>EXP_LOG_20_O</td><td>deleteStoredData</td></tr><tr><td>EXP_LOG_20_P</td><td>lockTransactionLogging</td></tr><tr><td>EXP_LOG_20_Q</td><td>unlockTransactionLogging</td></tr><tr><td>EXP_LOG_20_R</td><td>registerClient</td></tr><tr><td>EXP_LOG_20_S</td><td>deregisterClient</td></tr></table>

<table><tr><td>Testfall-ID</td><td>Beschreibung</td></tr><tr><td>EXP_LOG_21_Template</td><td>Prüfung, ob die Struktur der Log-Nachricht den Vorgaben in den Klarstellungen und Anwendungshinweisen sowie der TR-03151 entspricht.Es dürfen nur die vorgegebenen Elemente in den Log-Nachrichten enthalten sein.</td></tr></table>

Auf Testfall EXP_LOG_21_Template anzuwendende Verfeinerungen:

<table><tr><td>Testfall-ID</td><td>Event / aufgerufener Befehl</td></tr><tr><td>EXP_LOG_21_A</td><td>initialize</td></tr><tr><td>EXP_LOG_21_B</td><td>updateTime</td></tr><tr><td>EXP_LOG_21_C</td><td>disableSecureElement</td></tr><tr><td>EXP_LOG_21_D</td><td>authenticateUser</td></tr><tr><td>EXP_LOG_21_E</td><td>logOut</td></tr><tr><td>EXP_LOG_21_F</td><td>unblockUser</td></tr><tr><td>EXP_LOG_21_G</td><td>authenticateSmaersAdmin</td></tr><tr><td>EXP_LOG_21_H</td><td>updateDevice</td></tr><tr><td>EXP_LOG_21_I</td><td>updateDeviceCompleted</td></tr><tr><td>EXP_LOG_21_J</td><td>startAudit</td></tr><tr><td>EXP_LOG_21_K</td><td>configureLogging</td></tr><tr><td>EXP_LOG_21_L</td><td>enterSecureState</td></tr><tr><td>EXP_LOG_21_M</td><td>exitSecureState</td></tr><tr><td>EXP_LOG_21_N</td><td>selfTest</td></tr><tr><td>EXP_LOG_21_O</td><td>deleteStoredData</td></tr><tr><td>EXP_LOG_21_P</td><td>lockTransactionLogging</td></tr></table>

<!-- page: 5 -->

<table><tr><td>Testfall-ID</td><td>Event / aufgerufener Befehl</td></tr><tr><td>EXP_LOG_21_Q</td><td>unlockTransactionLogging</td></tr><tr><td>EXP_LOG_21_R</td><td>registerClient</td></tr><tr><td>EXP_LOG_21_S</td><td>deregisterClient</td></tr></table>

<table><tr><td>Testfall-ID</td><td>Beschreibung</td></tr><tr><td>EXP_LOG_22_Template</td><td>Prüfung, ob die Inhalte der Log-Nachricht den Vorgaben in den Klarstellungen und Anwendungshinweisen sowie der TR-03151 entsprechen.</td></tr></table>

Auf Testfall EXP_LOG_22_Template anzuwendende Verfeinerungen:

<table><tr><td>Testfall-ID</td><td>Event / aufgerufener Befehl</td></tr><tr><td>EXP_LOG_22_A</td><td>initialize</td></tr><tr><td>EXP_LOG_22_B</td><td>updateTime</td></tr><tr><td>EXP_LOG_22_C</td><td>disableSecureElement</td></tr><tr><td>EXP_LOG_22_D</td><td>authenticateUser</td></tr><tr><td>EXP_LOG_22_E</td><td>logOut</td></tr><tr><td>EXP_LOG_22_F</td><td>unblockUser</td></tr><tr><td>EXP_LOG_22_G</td><td>authenticateSmaersAdmin</td></tr><tr><td>EXP_LOG_22_H</td><td>updateDevice</td></tr><tr><td>EXP_LOG_22_I</td><td>updateDeviceCompleted</td></tr><tr><td>EXP_LOG_22_J</td><td>startAudit</td></tr><tr><td>EXP_LOG_22_K</td><td>configureLogging</td></tr><tr><td>EXP_LOG_22_L</td><td>enterSecureState</td></tr><tr><td>EXP_LOG_22_M</td><td>exitSecureState</td></tr><tr><td>EXP_LOG_22_N</td><td>selfTest</td></tr><tr><td>EXP_LOG_22_O</td><td>deleteStoredData</td></tr><tr><td>EXP_LOG_22_P</td><td>lockTransactionLogging</td></tr><tr><td>EXP_LOG_22_Q</td><td>unlockTransactionLogging</td></tr><tr><td>EXP_LOG_22_R</td><td>registerClient</td></tr><tr><td>EXP_LOG_22_S</td><td>deregisterClient</td></tr></table>

# 2.2.3 Ergänzung zu Prüfungen für Sicherheitsmodule in einer Client-Server-Architektur

Falls der Hersteller erklärt, dass die CSP-Einheit der Technischen Sicherheitseinrichtung einen von mehreren TSEn gleichzeitig nutzbaren CSP, bzw. einen CSP im Cluster-Betrieb, nutzt, so MUSS geprüft werden, ob bei Auftritt eines Audit-Events der CSP-Einheit beziehungsweise des CSPs für jede angeschlossene TSE eine zugehörige Audit-Log-Nachricht erstellt wird:

<!-- page: 6 -->

<table><tr><td>Testfall-ID</td><td>Beschreibung</td></tr><tr><td>EXP_LOG_23</td><td>Prüfung, ob bei Auftritt eines Audit-Events der CSP-Einheit beziehungsweise des CSPs für jede4 angeschlossene TSE unverzüglich eine zugehörige Audit-Log-Nachricht erstellt wird und diese mit den jeweiligen privaten Schlüsseln der Technischen Sicherheitseinrichtungen signiert und durch diese gespeichert werden.</td></tr></table>

Die folgenden Prüffälle MÜSSEN durchgeführt werden, wenn SMAERS und CSP in einer Client-Server-Architektur angeordnet sind:

<table><tr><td>Testfall-ID</td><td>Beschreibung</td></tr><tr><td>EXP_LOG_24</td><td>Prüfung, ob bei einer Unterbrechung der oder Fehler in der Verbindung zwischen den CSP-Einheit und SMAERS-Einheit keine Log-Nachrichtenteile verloren gehen können.</td></tr><tr><td>EXP_LOG_25</td><td>Prüfung, ob durch Fehler bei der Übertragung keine Lücken in der Sequenz der Transaktions- und Signaturzählerstände entstehen können.</td></tr></table>

# 2.2.4 Prüfung von additionalExternalData und additionalInternalData

Die folgenden Testfälle prüfen das korrekte Verhalten des Sicherheitsmoduls bezüglich der in Transaction- und (teilweise) System-Logs enthaltenen Felder additionalExternalData und additionalInternalData. Sie MÜSSEN durchgeführt werden:

<table><tr><td>Testfall-ID</td><td>Beschreibung</td></tr><tr><td>EXP_LOG_26</td><td>Prüfung, ob bei Erstellung aller Transaction-Log-Varianten das Feld additionalInternalData nicht belegt wird.</td></tr><tr><td>EXP_LOG_27</td><td>Prüfung, ob bei Erstellung aller Transaction-Log-Varianten das Feld additionalExternalData nicht belegt wird, wenn keine zusätzlichen Daten (additionalData / additionalExternalData oder andere) vom Aufzeichnungssystem an die TSE übergeben wurden.</td></tr><tr><td>EXP_LOG_28</td><td>Prüfung, ob die TSE alle Transaction-Log-Varianten korrekt erstellt, wenn das Aufzeichnungssystem, den Vorgaben zuwider, zusätzliche Daten für das Feld additionalExternalData übergibt.</td></tr><tr><td>EXP_LOG_29</td><td>Prüfung, ob bei Erstellung aller System-Logs das Feld additionalInternalData nicht belegt wird.</td></tr></table>

# 2.2.5 Ergänzung zu Prüfungen zur Zeitführung im Sicherheitsmodul

Falls der Hersteller in der Erläuterung seiner Architektur erklärt, dass seine TSE einen zentral betriebenen CSP nutzt, MUSS, gemäß den Klarstellungen und Anwendungshinweisen [KuA TR-03153 CC-PP-0105] und der [TR-03153-TS] sichergestellt werden, dass beim Stellen der Zeit ein System-Log des Typs updateTime erstellt wird:

$ ^{4} $  Vereinfachung der Tests: Die Tests KÖNNEN mit einer exemplarischen Anzahl von TSEn durchgeführt werden, welche vermuten lässt, dass sich die Verteilung der Nachrichten für die Gesamtanzahl der unterstützten TSEn analog verhält.

<!-- page: 7 -->

<table><tr><td>Testfall-ID</td><td>Beschreibung</td></tr><tr><td>SM_TME_12</td><td>Prüfung, ob als Reaktion auf jedes Stellen der Zeitführung einer CSP-Einheit bzw. des CSPs unmittelbar korrekte System-Log-Nachrichten des Typs updateTime nach TR-03151 erstellt werden und diese mit den jeweiligen privaten Schlüsseln der Technischen Sicherheitseinrichtungen signiert und durch diese gespeichert werden.</td></tr><tr><td>SM_TME_13</td><td>Prüfung, ob beim Aufruf der Funktion updateTime über die SE-API die Exception „ErrorFunctionNotSupported“ zurückgegeben wird, wenn eine Zeitstellung über die SE-API nicht von der TSE unterstützt wird.</td></tr></table>

# 2.2.6 Ergänzung zu Prüfungen zur Außerbetriebnahme des Sicherheitsmoduls der Technischen Sicherheitseinrichtung

Der folgenden Testfälle prüfen, ob eine Deaktivierung der TSE im Sinne der [TR-03153] und [TR-03151] erfolgt. Die Testfälle MÜSSEN durchgeführt werden.

<table><tr><td>Testfall-ID</td><td>Beschreibung</td></tr><tr><td>II_DSE_08</td><td>Prüfung, ob bei Stoppen der Audit-Funktionalität in der Sicherheitsmodulanwendung eine permanente Deaktivierung des Sicherheitsmoduls erfolgt. Prüfung, ob diese permanente Deaktivierung durch ein System-Log des Typs disableSecureElement quittiert wird.</td></tr><tr><td>II_DSE_09</td><td>Prüfung, ob bei Deaktivierung des Sicherheitsmoduls durch die Funktionalität von disableSecureElement die Audit-Funktionalität im Sicherheitsmodul gestoppt wird.</td></tr></table>

# 2.2.7 Ergänzung zu Prüfungen zur Herstellerdokumentation

Der folgenden Testfälle prüfen die Geeignetheit der Herstellerdokumentation zur Sicherstellung der unmittelbaren Aufzeichnung durch die TSE. Die Testfälle MÜSSEN durchgeführt werden:

<table><tr><td>Testfall-ID</td><td>Beschreibung</td></tr><tr><td>DOC_PAR_01</td><td>Prüfung, ob der Hersteller den Anwender / Nutzer (Steuerpflichtigen) in einer Herstellerdokumentation zum Produkt darüber informiert, inwieweit die Nutzung mehrerer Aufzeichnungssysteme oder Eingabegeräte mit der TSE zulässig ist und welche Verzögerungen und Probleme bei den Betrieb der TSE mit mehreren Aufzeichnungssystemen zu erwarten sind.</td></tr><tr><td>DOC_DLY_01</td><td>Prüfung, ob der Hersteller den Anwender / Nutzer (Steuerpflichtigen) in einer Herstellerdokumentation über die Durchführungszeiten und mögliche Verzögerungen bei der Absicherung paralleler Transaktionen aufklärt, insbesondere in Bezug auf die Dauer der Signaturerstellung in Abhängigkeit gleichzeitig zu bearbeitender Absicherungen.</td></tr></table>

<!-- page: 8 -->

3 Literaturverzeichnis

<table><tr><td>Verweis</td><td>Quelle</td></tr><tr><td>[Erg. TR-03153-TS]</td><td>BSI: Ergänzung der Technischen Richtlinie TR-03153: Testspezifikation (TS), 02.12.2019</td></tr><tr><td>[KuA TR-03153 CC-PP-0105]</td><td>BSI: Klarstellungen und Anwendungshinweise zu BSI TR-03153 und BSI-CC-PP-0105-V2-2020</td></tr><tr><td>[RFC-2119]</td><td>Bradner, S: Key words for use in RFCs to indicate requirement levels</td></tr><tr><td>[TR-03151]</td><td>BSI: Technical Guideline BSI TR-03151 Secure Element API (SE API), Version 1.0.1, 20.12.2018</td></tr><tr><td>[TR-03153]</td><td>BSI: Technische Richtlinie BSI TR-03153 Technische Sicherheitseinrichtung für elektronische Aufzeichnungssysteme, Version 1.0.1, 20.12.2018</td></tr><tr><td>[TR-03153-TS]</td><td>BSI: TR-03153 Technische Sicherheitseinrichtung für elektronische Aufzeichnungssysteme Testspezifikation (TS), Version 1.0.1, 05.02.2019</td></tr></table>
