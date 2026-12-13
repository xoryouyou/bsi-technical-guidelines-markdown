---
source: "tr/BSI_TR_03125_Anlage_E_V1_3.pdf"
doc: "BSI_TR_03125_Anlage_E_V1_3"
pages: 77
sha256: "dd45a03dcc3a0e92e0671187bc7a37a22ecfd49203f8a6a73b5c4ffa14c91596"
converter: "baidu/Unlimited-OCR-2 (transformers 4.57.1, revision 5632329a32e1)"
figures: 5
converted: 2026-12-06
---

## Inhaltsverzeichnis

- [Inhalt](#inhalt)
- [1. Einführung](#1-einf-hrung)
- [HINWEIS 1](#hinweis-1)
- [HINWEIS 2](#hinweis-2)
- [HINWEIS 3](#hinweis-3)
- [HINWEIS 4](#hinweis-4)
- [auch](#auch)
- [3.1 Funktion: ArchiveSubmission](#3-1-funktion-archivesubmission)
- [3.4.1 Eingabeparameter: ArchiveEvidenceRequest](#3-4-1-eingabeparameter-archiveevidencerequest)
- [3.6.1 Eingabeparameter: ArchiveDataRequest](#3-6-1-eingabeparameter-archivedatarequest)
- [3.7 Funktion: Verify](#3-7-funktion-verify)
- [3.7.1 Eingabeparameter: VerifyRequest](#3-7-1-eingabeparameter-verifyrequest)
- [3.8.1 Eingabeparameter: RetrieveInfoRequest](#3-8-1-eingabeparameter-retrieveinforequest)
- [3.9.1 Eingabeparameter: ArchiveTraceRequest](#3-9-1-eingabeparameter-archivetracerequest)
- [4.1 Vergleich der TR-S.512- mit der TR-S.4-Schnittstelle](#4-1-vergleich-der-tr-s-512-mit-der-tr-s-4-schnittstelle)
- [5.1 TR-S.1 (ArchiSafe-Modul – Krypto-Modul)](#5-1-tr-s-1-archisafe-modul-krypto-modul)
- [5.1.2 Anforderung einer digitalen Signatur](#5-1-2-anforderung-einer-digitalen-signatur)
- [5.2.1 Speichern eines Archivdatenobjektes](#5-2-1-speichern-eines-archivdatenobjektes)
- [5.3.1 Anfordern eines (qualifizierten) Zeitstempels](#5-3-1-anfordern-eines-qualifizierten-zeitstempels)
- [5.3.2.1 VerifyRequest](#5-3-2-1-verifyrequest)
- [5.4 TR-S.5 (ArchiSafe-Modul / Krypto-Modul - ECM-Langzeitspeichersystem)](#5-4-tr-s-5-archisafe-modul-krypto-modul-ecm-langzeitspeichersystem)
- [5.5.1 Beweiswerterhaltende Archivierung elektronischer Daten](#5-5-1-beweiswerterhaltende-archivierung-elektronischer-daten)
- [5.5.2 Ergänzen einer neuen Version eines Archivdatenobjektes](#5-5-2-erg-nzen-einer-neuen-version-eines-archivdatenobjektes)
- [5.5.3 Rückgabe technischer Beweisdaten](#5-5-3-r-ckgabe-technischer-beweisdaten)
- [6. Upload/Download-Schnittstelle](#6-upload-download-schnittstelle)
- [6.1 Upload-Funktion](#6-1-upload-funktion)
- [6.1.1 Upload-Anfrage](#6-1-1-upload-anfrage)
- [6.2.1 Download-Anfrage](#6-2-1-download-anfrage)
- [8.1 Spezifikation der Aufruf- und Rückgabeparameter als XML-Schema](#8-1-spezifikation-der-aufruf-und-r-ckgabeparameter-als-xml-schema)
- [8.2 WSDL-Spezifikation der Schnittstelle TR-S.4](#8-2-wsdl-spezifikation-der-schnittstelle-tr-s-4)

<!-- page: 0 -->

# BSI Technische Richtlinie 03125 Beweiswerterhaltung kryptographisch signierter Dokumente

Anlage TR-ESOR-E: Konkretisierung der Schnittstellen auf Basis des eCard-API-Frameworks und ETSI TS 119 512

Bezeichnung Konkretisierung der Schnittstellen auf Basis des eCard-API-Frameworks sowie ETSI TS 119 512

Kürzel BSI TR-ESOR-E (update 1: Freigabe von ASiC-AIP auf Basis von ETSI EN 319 162-1)

Version einem 1.3 (auf Basis der eIDAS-Verordnung und der ETSI Preservation Standards mit neuen Zertifizierungsschema)

Datum 27.08.2026

![Figure](images/image_000000_6c6216834432c381.png)

<!-- page: 1 -->

Änderungshistorie

<table><tr><td>Version</td><td>Datum</td><td>Name</td><td>Beschreibung</td></tr><tr><td>1.3</td><td>31.03.2022</td><td>BSI</td><td>TR-ESOR-E</td></tr><tr><td>1.3 update 1</td><td>27.08.2026</td><td>BSI</td><td>ASiC-AIP</td></tr></table>

Tabelle 1: Änderungshistorie

Bundesamt für Sicherheit in der Informationstechnik

Postfach 20 03 63

53133 Bonn

Tel.: +49 22899 9582-0

E-Mail: tresor@bsi.bund.de

Internet: https://www.bsi.bund.de

© Bundesamt für Sicherheit in der Informationstechnik 2026

<!-- page: 2 -->

## Inhalt

1. Einführung....7

2. Überblick....10

3. Funktionen der ArchiSafe-Schnittstelle (TR-S.4)....15

3.1 Funktion: ArchiveSubmission....15

3.1.1 Eingabeparameter: ArchiveSubmissionRequest....15

3.1.2 Ausgabeparameter: ArchiveSubmissionResponse....19

3.2 Funktion: ArchiveUpdate....20

3.2.1 Eingabeparameter: ArchiveUpdateRequest....21

3.2.2 Ausgabeparameter: ArchiveUpdateResponse....22

3.3 Funktion: ArchiveRetrieval....23

3.3.1 Eingabeparameter: ArchiveRetrievalRequest....24

3.3.2 Ausgabeparameter: ArchiveRetrievalResponse....26

3.4 Funktion: ArchiveEvidence....29

3.4.1 Eingabeparameter: ArchiveEvidenceRequest....29

3.4.2 Ausgabeparameter: ArchiveEvidenceResponse....31

3.5 Funktion: ArchiveDeletion....33

3.5.1 Eingabeparameter: ArchiveDeletionRequest....34

3.5.2 Ausgabeparameter: ArchiveDeletionResponse....35

3.6 Funktion: ArchiveData....36

3.6.1 Eingabeparameter: ArchiveDataRequest....36

3.6.2 Ausgabeparameter: ArchiveDataResponse....38

3.7 Funktion: Verify....39

3.7.1 Eingabeparameter: VerifyRequest....40

3.7.2 Ausgabeparameter: VerifyResponse....43

3.8 Funktion: RetrieveInfo....44

3.8.1 Eingabeparameter: RetrieveInfoRequest....44

3.8.2 Ausgabeparameter: RetrieveInfoResponse....45

3.9 Funktion: ArchiveTrace....46

3.9.1 Eingabeparameter: ArchiveTraceRequest....46

3.9.2 Ausgabeparameter: ArchiveTraceResponse....47

4. Funktionen der Preservation-API gemäß ETSI TS 119 512 in der Profilierung [TR-ESOR-TRANS]......49

4.1 Vergleich der TR-S.512- mit der TR-S.4-Schnittstelle....49

5. Funktionen der internen Schnittstellen....51

5.1 TR-S.1 (ArchiSafe-Modul – Krypto-Modul)....51

5.1.1 Prüfung von digitalen Signaturen, beweisrelevanten Daten, Beweisdaten und Archivdatenobjekten....51

5.1.2 Anforderung einer digitalen Signatur....51

<!-- page: 3 -->

5.2 TR-S.2 (ArchiSig-Modul – ECM-/Langzeitspeichersystem)....53

5.2.1 Speichern eines Archivdatenobjektes....53

5.2.2 Ergänzen einer neuen Version eines Archivdatenobjektes....54

5.2.3 Auslesen von Archivdatenobjekten....54

5.3 TR-S.3 (ArchiSig-Modul – Krypto-Modul)....54

5.3.1 Anfordern eines (qualifizierten) Zeitstempels....54

5.3.2 Prüfen eines (qualifizierten) Zeitstempels....56

5.3.3 Berechnung eines Hashwertes....58

5.4 TR-S.5 (ArchiSafe-Modul / Krypto-Modul – ECM-Langzeitspeichersystem)......60

5.4.1 Abfrage beweiswerterhaltend archivierter Daten....61

5.4.2 Abfrage diskreter Datenobjekte....61

5.4.3 Löschen von Archivdatenobjekten....61

5.5 TR-ESOR-S.6 (ArchiSafe-Modul – ArchiSig-Modul)......61

5.5.1 Beweiswerterhaltende Archivierung elektronischer Daten....61

5.5.2 Ergänzen einer neuen Version eines Archivdatenobjektes....61

5.5.3 Rückgabe technischer Beweisdaten....61

6. Upload/Download-Schnittstelle....62

6.1 Upload-Funktion....62

6.1.1 Upload-Anfrage....62

6.1.2 Upload-Antwort....63

6.2 Download-Funktion....64

6.2.1 Download-Anfrage....64

6.2.2 Download-Antwort....65

7. Fehlercodes....66

8. Spezifikation einer Webservice-basierten Schnittstelle....69

8.1 Spezifikation der Aufruf- und Rückgabeparameter als XML-Schema....69

8.2 WSDL-Spezifikation der Schnittstelle TR-S.4....74

# Abbildungen

Abbildung 1: Schematische Darstellung der IT-Referenzarchitektur mit TR-S.4....8

Abbildung 2: Schematische Darstellung der IT-Referenzarchitektur mit TR-S.512....8

Abbildung 3: Umsetzung der IT-Referenzarchitektur auf Basis des eCard-API-Frameworks......11

Abbildung 4: Umsetzung der IT-Referenzarchitektur auf Basis [ETSI TS 119 512]......11

# Tabellen

Tabelle 1: Änderungshistorie....2

Tabelle 2: Bewahrungstechniken....13

Tabelle 3: Aufbau des ArchiveSubmissionRequest-Elements....16

<!-- page: 4 -->

Tabelle 4: Beschreibung der einzelnen Elemente des ArchiveSubmissionRequest-Elements......18

Tabelle 5: Aufbau des ArchiveSubmissionResponse-Elements....19

Tabelle 6: Beschreibung der einzelnen Elemente des ArchiveSubmissionResponse-Elements......19

Tabelle 7: Auflistung der möglichen Statuswerte für ArchiveSubmissionResponse-Element......20

Tabelle 8: Aufbau des ArchiveUpdateRequest-Elements....21

Tabelle 9: Beschreibung der einzelnen Elemente des ArchiveUpdateRequest-Elements......22

Tabelle 10: Aufbau des ArchiveUpdateResponse-Elements....22

Tabelle 11: Beschreibung der einzelnen Elemente des ArchiveUpdateResponse -Elements......22

Tabelle 12: Auflistung der möglichen Statuswerte für ArchiveUpdateResponse-Element......23

Tabelle 13: Aufbau des ArchiveRetrievalRequest -Elements....24

Tabelle 14: Beschreibung der einzelnen Elemente des ArchiveRetrievalRequest -Elements......26

Tabelle 15: Aufbau des ArchiveRetrievalResponse-Elements....26

Tabelle 16: Beschreibung der einzelnen Elemente des ArchiveRetrievalResponse-Elements......28

Tabelle 17: Auflistung der möglichen Statuswerte für ArchiveRetrievalResponse-Element......28

Tabelle 18: Aufbau des ArchiveEvidenceRequest - Elements....29

Tabelle 19: Beschreibung der einzelnen Elemente des ArchiveEvidenceRequest - Elements......30

Tabelle 20: Aufbau des ArchiveRetrievalResponse -Elements....31

Tabelle 21: Beschreibung der einzelnen Elemente von ArchiveEvidenceResponse......33

Tabelle 22: Auflistung der möglichen Statuswerte für ArchiveEvidenceResponse -Element......33

Tabelle 23: Aufbau des ArchiveDeletionRequest -Elements....34

Tabelle 24: Beschreibung der einzelnen Elemente des ArchiveDeletionRequest - Elements......34

Tabelle 25: Aufbau des ArchiveDeletionResponse -Elements......35

Tabelle 26: Beschreibung der einzelnen Elemente des ArchiveDeletionResponse - Elements......35

Tabelle 27: Auflistung der möglichen Statuswerte für ArchiveDeletionResponse -Element......35

Tabelle 28: Aufbau des ArchiveDataRequest -Elements......36

Tabelle 29: Beschreibung der einzelnen Elemente des ArchiveDataRequest -Elements......37

Tabelle 30: Aufbau des ArchiveDataResponse -Elements......38

Tabelle 31: Beschreibung der einzelnen Elemente des ArchiveDataResponse -Elements......39

Tabelle 32: Auflistung der möglichen Statuswerte für ArchiveDataResponse-Element......39

Tabelle 33: Aufbau des VerifyRequest -Elements......40

Tabelle 34: Beschreibung der einzelnen Elemente des VerifyRequest -Elements......43

Tabelle 35:: Aufbau des VerifyResponse-Elements......43

Tabelle 36: Beschreibung der einzelnen Elemente des VerifyRequest -Elements......44

Tabelle 37: Aufbau des RetrieveInfoRequest -Elements......44

Tabelle 38: Beschreibung der einzelnen Elemente des RetrieveInfoRequest -Elements......45

Tabelle 39: Aufbau des RetrieveInfoResponse -Elements......45

Tabelle 40: Beschreibung der einzelnen Elemente des RetrieveInfoResponse-Elements......46

Tabelle 41: Auflistung der möglichen Statuswerte für RetrieveInfoResponse -Element......46

Tabelle 42: Aufbau des ArchiveTraceRequest-Elements......47

Tabelle 43: Beschreibung der einzelnen Elemente des ArchiveTraceRequest - Elements......47

Tabelle 44: Aufbau des ArchiveTraceResponse -Elements......47

Tabelle 45: Beschreibung der einzelnen Elemente des ArchiveTraceResponse -Elements......48

Tabelle 46: Auflistung der möglichen Statuswerte für ArchiveTraceResponse -Element......48

<!-- page: 5 -->

Tabelle 47: Vergleich ETSI TS 119 512 (prof. [TR-ESOR-TRANS]) Preservation-API mit TR-ESOR-S.4-Schnittstelle....50

Tabelle 48: Aufbau des SignRequest -Elements....52

Tabelle 49: Beschreibung der einzelnen Elemente des SignRequest -Elements....52

Tabelle 50: Aufbau des SignResponse -Elements....52

Tabelle 51: Auflistung der möglichen Statuswerte für SignResponse -Element....53

Tabelle 52: Aufbau des SignRequest -Elements....54

Tabelle 53: Beschreibung der einzelnen Elemente des SignRequest -Elements....55

Tabelle 54: Aufbau des SignResponse -Elements mit Zeitstempel....55

Tabelle 55: Beschreibung der einzelnen Elemente des SignResponse -Elements mit Zeitstempel......55

Tabelle 56: Aufbau des VerifyRequest -Elements mit Zeitstempel....56

Tabelle 57: Beschreibung der einzelnen Elemente des VerifyRequest -Elements mit Zeitstempel......57

Tabelle 58: Aufbau des VerifyResponse -Elements....58

Tabelle 59: Beschreibung der einzelnen Elemente des VerifyResponse -Elements....58

Tabelle 60: Aufbau des HashRequest -Elements....59

Tabelle 61: Beschreibung der einzelnen Elemente des HashRequest -Elements....60

Tabelle 62: Aufbau des HashResponse-Elements....60

Tabelle 63: Beschreibung der einzelnen Elemente des HashResponse -Elements....60

Tabelle 64: Beschreibung der einzelnen Elemente des UploadRequest -Elements....62

Tabelle 65: Aufbau des UploadResponse-Elements....63

Tabelle 66: Beschreibung der einzelnen Elemente des UploadResponse -Elements....63

Tabelle 67: Auflistung der möglichen Statuswerte für das UploadResponse-Element....64

Tabelle 68: Aufbau des DownLoadRequest -Elements....64

Tabelle 69: Beschreibung der einzelnen Elemente des DownLoadRequest -Elements....64

Tabelle 70: Aufbau des DownLoadResponse -Elements....65

Tabelle 71: Beschreibung der einzelnen Elemente des DownLoadResponse -Elements....65

Tabelle 72: Auflistung der möglichen Statuswerte für das DownLoadResponse -Element......65

Tabelle 73: Zusätzliche Fehlercodes....68

<!-- page: 6 -->

## 1. Einführung

Ziel der Technischen Richtlinie „Beweiswerterhaltung kryptographisch signierter Dokumente“ ist die Spezifikation sicherheitstechnischer Anforderungen für den langfristigen Beweiswerterhalt von kryptographisch signierten elektronischen Dokumenten und Daten nebst zugehörigen elektronischen Verwaltungsdaten (Metadaten).

Eine für diese Zwecke definierte Middleware (TR-ESOR-Middleware) im Sinn dieser Richtlinie umfasst alle diejenigen Module (M) und Schnittstellen (S), die zur Sicherung und zum Erhalt der Authentizität und zum Nachweis der Integrität der aufbewahrten Dokumente und Daten eingesetzt werden.

Die im Hauptdokument dieser Technischen Richtlinie vorgestellte Referenzarchitektur besteht aus den nachfolgend beschriebenen Schnittstellen, Funktionen und logischen Einheiten:

- der TR-S.4 oder TS119512-Eingangs-Schnittstelle TR-S.512 in der Profilierung [TR-ESOR-TRANS] der TR-ESOR-Middleware, die dazu dient, die TR-ESOR-Middleware in die bestehende IT- und Infrastrukturlandschaft einzubetten;

- dem „ArchiSafe-Modul“ (vgl. [TR-ESOR-M.1]), welches den Informationsfluss in der Middleware regelt, die Sicherheitsanforderungen an die Schnittstellen zu den IT-Anwendungen umsetzt und für eine Entkopplung von Anwendungssystemen und ECM-/Langzeitspeicher sorgt;

- dem „Krypto-Modul“ (vgl. [TR-ESOR-M.2]) nebst den zugehörigen Schnittstellen TR-S.1 und TR-S.3, das alle erforderlichen Funktionen zur Berechnung von Hashwerten, Prüfung elektronischer Signaturen bzw. Siegel bzw. Zeitstempel, zur Nachprüfung elektronischer Zertifikate und zum Einholen qualifizierter Zeitstempel sowie (optional) elektronischer Signaturen bzw. Siegel für die Middleware zur Verfügung stellt. Darüber hinaus kann es Funktionen zur Ver- und Entschlüsselung von Daten und Dokumenten zur Verfügung stellen;

- dem „ArchiSig-Modul“ (vgl. [TR-ESOR-M.3]) mit der Schnittstelle TR-S.6, das die erforderlichen Funktionen für die Beweiswerterhaltung der digital signierten Unterlagen bereitstellt;

- einem ECM-/Langzeitspeicher mit den Schnittstellen TR-S.2 und TR-S.5, der die physische Archivierung/Aufbewahrung und auch das Speichern der beweiswerterhaltenden Zusatzdaten übernimmt.

Dieser ECM-/Langzeitspeicher ist nicht mehr direkt Teil der Technischen Richtlinie, gleichwohl werden über die beiden Schnittstellen, die noch Teil der TR-ESOR-Middleware sind, Anforderungen daran gestellt.

Ebenso wenig ist die Applikationsschicht, die auch einen XML-Adapter enthalten kann, direkter Teil der Technischen Richtlinie, auch wenn dieser XML-Adapter als Teil einer Middleware implementiert werden kann.

Die empfohlene IT-Referenzarchitektur ist in Abbildung 1 und Abbildung 2 dargestellt und besteht im Wesentlichen aus den in [TR-ESOR], Kap. 7 grob beschriebenen logischen Komponenten und Schnittstellen. Die Grafik zeigt zudem die externen Komponenten und Systeme an, die das Bild vervollständigen. Grundsätzlich wird als obere Schnittstelle der TR-ESOR-Middleware entweder die TR-S.4-Schnittstelle gemäß [TR-ESOR-E], die in Abbildung 1 dargestellt ist, oder die TR-S.512-Schnittstelle gemäß [ETSI TS 119 512] in der Profilierung [TR-ESOR-TRANS], die in Abbildung 2 gezeigt wird, unterstützt.

Im ResultMessage-Element sollen nähere Informationen darüber zurückgeliefert werden, welche angeforderte Funktionalität nicht unterstützt wird.

Eine in [ISO 24727-3] näher beschriebene Differential Identity ermöglicht die Ausführung von kryptographischen Operationen. Der DIDName ist der logische Name, der für den Zugriff auf dieses kryptographische Objekt genutzt wird.

Siehe https://www.w3.org/TR/soap12-mtom/.

<!-- page: 7 -->

![Figure](images/image_000001_b9c1da25fe6f1439.png)

![Abbildung 1: Schematische Darstellung der IT-Referenzarchitektur mit TR-S.4.](images/image_000002_1c5f16194260c7fc.png)

*Abbildung 1: Schematische Darstellung der IT-Referenzarchitektur mit TR-S.4.*

<!-- page: 8 -->

Die in Abbildung 1 bzw. Abbildung 2 dargestellte IT-Referenzarchitektur orientiert sich an der ArchiSafe Referenzarchitektur und soll die logische (funktionale) Interoperabilität künftiger Produkte mit den Zielen und Anforderungen der Technischen Richtlinie ermöglichen und unterstützen.

Sofern der optionale XML-Adapter und/oder der optionale TR-ESOR-512-Transformator $ ^{2} $ vorhanden sind, können beide in folgenden Ausprägungen vorliegen:

- Jeweils eigenständige Komponente mit Schnittstellen zur Applikation sowie zum ArchiSafe-Modul

- Jeweils eigenständige Komponente, jedoch Teil der Applikation mit Schnittstelle zum ArchiSafe-Modul

- XML-Adapter und TR-ESOR-512-Transformerat als eine gemeinsame Komponente, die beide Teile enthält mit Schnittstellen zur Applikation sowie zum ArchiSafe-Modul

- XML-Adapter und TR-ESOR-512-Transformerat als eine gemeinsame Komponente, die beide Teile enthält und Teil der Applikation ist, mit Schnittstelle zum ArchiSafe-Modul.

Der “ETSI TS119512 TR-ESOR Transformerat” ermöglicht Bewahrungsdiensten gemäß [eIDAS-VO], empfangene ETSI TS119512 (V1.1.2) Nachrichten $ ^{3} $ in TR-S4 Nachrichten zu transformieren. Diese Nachrichten können dann an ein angeschlossenen TR-ESOR-System $ ^{4} $ geschickt werden, ohne irgendwelche Änderungen dieses TR-ESOR-Systems.

Der Einsatz des TR-ESOR-512-Transformators wird EMPFOHLEN, sofern das TR-ESOR-Produkt mit einer TR-S.4-Schnittstelle in Europa zum Einsatz kommt und Interoperabilität mit europäischen (qualifizierten) Bewahrungsdiensten und Bewahrungsprodukten hergestellt werden soll.

Diese Technische Richtlinie ist modular aufgebaut und spezifiziert in einzelnen Anlagen zum Hauptdokument die funktionalen und sicherheitstechnischen Anforderungen an die erforderlichen IT-Komponenten und Schnittstellen der TR-ESOR-Middleware. Die Spezifikationen sind strikt plattform-, produkt-, und herstellerunabhängig.

Das vorliegende Dokument trägt die Bezeichnung „Anlage TR-ESOR-E“ und konkretisiert die TR-ESOR-spezifischen Schnittstellen TR-S.4 auf Basis des in der [TR-03112] spezifizierten eCard-API-Frameworks sowie die TR-S.512-Schnittstelle auf Basis von [ETSI TS 119 512] in der Profilierung [TESOR-TRANS].

$ ^{2} $  Siehe ETSI TS 119512 TR-ESOR Transformator unter einer Open Source Lizenz.

$ ^{3} $  In der Profilierung von [TR-ESOR-TRANS]

$ ^{4} $  Siehe https://www.bsi.bund.de/EN/tr-esor oder https://www.bsi.bund.de/DE/tr-esor.

<!-- page: 9 -->

# 2. Überblick

(A2.0-1) Als ArchiSafe-Schnittstelle muss entweder die nachfolgend spezifizierte TR-S.4-Schnittstelle implementiert sein oder die TR-S.512-Schnittstelle gemäß [ETSI TS 119 512] in der Profilierung [TR-ESOR-TRANS].

(A2.0-2) Falls die TR-S.4-Schnittstelle unterstützt wird, dann müssen die im Folgenden näher aufgeführten Funktionen mit den hier beschriebenen Parameterkonstellationen unterstützt werden:

• ArchiveSubmission (siehe Abs. 3.1)

• ArchiveUpdate (siehe Abs. 3.2)

• ArchiveRetrieval (siehe Abs. 3.3)

• ArchiveEvidence (siehe Abs. 0)

• ArchiveDeletion (siehe Abs. 0)

• Verify (siehe Abs. 0)

• RetrieveInfo (siehe Abs. 0).

Falls die TR-S.4-Schnittstelle unterstützt wird, dann sollen in der Schnittstelle TR-S.4 die folgenden im vorliegenden Dokument näher aufgeführten Funktionen mit den hier beschriebenen Parameterkonstellationen unterstützt werden:

• ArchiveData (siehe Abs. 0)

• ArchiveTrace (siehe Abs. 3.9)

(A2.0-3) Falls die TR-S.512-Schnittstelle unterstützt wird, dann müssen die im Folgenden näher aufgeführten Funktionen mit den in [ETSI TS 119 512] in der Profilierung [TR-ESOR-TRANS] beschriebenen Parameterkonstellationen unterstützt werden:

• PreservePO (siehe [TR-ESOR-TRANS], Abs. 3.2)

- UpdatePOC (siehe [TR-ESOR-TRANS], Abs. 3.3)

• RetrievePO (siehe [TR-ESOR-TRANS], Abs. 3.4)

- DeletePO (siehe [TR-ESOR-TRANS], Abs. 3.5)

- ValidateEvidence (siehe [TR-ESOR-TRANS], Abs. 3.6)

- RetrieveInfo (siehe [TR-ESOR-TRANS], Abs. 3.1).

Falls die TR-S.512-Schnittstelle unterstützt wird, dann sollen in der Schnittstelle TR-S.512 die folgenden im vorliegenden Dokument näher aufgeführten Funktionen mit den dort beschriebenen Parameterkonstellationen unterstützt werden:

• Search (siehe [TR-ESOR-TRANS], Abs. 3.7)

• RetrieveTrace (siehe [ETSI TS 119 512] Abs. 5.3.7).

<!-- page: 10 -->

![Figure](images/image_000003_a71c5bc16c8f063b.png)

![Abbildung 3: Umsetzung der IT-Referenzarchitektur auf Basis des eCard-API-Frameworks.](images/image_000004_34f4d505c6e0c95d.png)

*Abbildung 3: Umsetzung der IT-Referenzarchitektur auf Basis des eCard-API-Frameworks.*

Wie in Abbildung 1 und Abbildung 3 angedeutet, werden bei der vollständigen Umsetzung der IT-Referenzarchitektur auf Basis des eCard-API-Frameworks

1. die Schnittstellen des Krypto-Moduls gemäß des eCard-API-Frameworks (Technische Richtlinie des [TR-03112]) realisiert und auch die Schnittstellen des ArchiSafe-, ArchiSig-Modul und

<!-- page: 11 -->

ECM-/Langzeitspeichers nutzen die gleichen grundlegenden Schnittstellentypen (dss:RequestBaseType und dss:ResponseBaseType) aus [OASIS-DSS], die auch bei den Signatur- und Verschlüsselungsfunktionen aus [eCard-2] genutzt werden.

Die URI-Fehlercodes in den Rückgaben der nicht bereits in der Technischen Richtlinie des [TR-03112] definierten Funktionen haben das Präfix http://www.bsi.bund.de/tr-esor/api/1.3, welches um entsprechende Bezeichner ergänzt wird. Dieser Namensraum ist in den visualisierten XML-Strukturen am Kürzel „tr“ erkennbar.

Im Fall der Abbildung 2 und Abbildung 4 wird die obere Schnittstelle gemäß [ETSI TS 119 512], Kap. 5 auf Basis von [OASIS DSS-X], Core 2.0 realisiert.

Falls die in diesem Dokument beschriebenen Schnittstellen und Funktionen asynchron genutzt werden sollen, kann dies unter Verwendung der hierfür vorgesehenen Mechanismen aus [OASIS-Async] realisiert werden.

In den folgenden Abschnitten findet sich eine XML-basierte Spezifikation der Funktionen zur Beweiswerterhaltung kryptographisch signierter Dokumente. Hierbei werden die Funktionen der ArchiSafe-Schnittstelle (TR-S.4) in Abschnitt 3 und der TR-S.512-Schnittstelle in Abschnitt 0 spezifiziert. In Abschnitt 5 findet sich eine Beschreibung der internen Schnittstellen der TR-ESOR-Middleware, die auf die vorherige Spezifikation der Funktionen in Abschnitt 3 Bezug nimmt. In Abschnitt 6 sind die verwendeten Fehlercodes zusammengefasst und näher erläutert und in Abschnitt 7 finden sich schließlich die normativen XML-Schema- und WSDL-Spezifikationen für die in Abschnitt 3 spezifizierte ArchiSafe-Schnittstelle (TR-S.4).

## HINWEIS 1

In der vorliegenden TR-ESOR-Version1.3 werden die drei Begriffe „(beweiswerterhaltende) Langzeitspeicherung“, „(beweiswerterhaltende) Bewahrung“ und „(beweiswerterhaltende) Archivierung“ synonym verwendet. Ebenso werden die drei Begriffe „Archivinformationspaket (AIP)“, „Archivinformationscontainer“ und „Archivdatenobjekt“ sowie die Begriffe „aufbewahren“ und „archivieren“ synonym verwendet.

## HINWEIS 2

TR-ESOR spezifiziert ein Bewahrungsprodukt (engl. Preservation Product) gemäß [ETSI SR 019 510], [ETSI TS 119511] und [ETSI TS 119512] und [eIDAS-VO].

Die TR 03125 TR-ESOR ist in [ETSI SR 019510] in dem Kapitel 4.7.3 und 5.2 und B3.2 beschrieben. Die in TR-ESOR erforderlichen grundlegenden Bewahrungstechniken, z. B. das Bewahrungsprotokoll, das Beweisdaten-Format Evidence Record, die Archivdatenobjekt-Format (L)XAIP und ASiC-AIP sind in der ETSI-Publikation [ETSI TS 119512] als normative Elemente enthalten.

## HINWEIS 3

Die obere TR-ESOR-Eingangsschnittstelle TR-S.4 oder die TS119512-Eingangsschnittstelle TR-S.512 gemäß der „Preservation-API“ in [ETSI TS 119 512] in der Profilierung von [TR-ESOR-TRANS], die logisch äquivalent zur Eingangsschnittstelle S.4 gemäß [TR-ESOR-E] ist wie in der Tabelle 2 in [TR-ESOR-E], Kapitel 4.1 dargestellt, muss benutzt werden. Eine andere Eingangs-Schnittstelle anstelle von TR-S.4 bzw. TR-S.512 ist nicht erlaubt (vgl. A7.1-1 in [TR-ESOR]).

## HINWEIS 4

In der vorliegenden TR-ESOR-Version 1.3 umfasst der Begriff „Archivinformationscontainer“ (AIP) in allen TR-ESOR-Anhängen:

a) das Archivdatenobjekt „XAIP“ gem. [TR-ESOR-F], Kap. 3.1 als auch

b) das logische XAIP „LXAI“ gem. [TR-ESOR V1.3], Kap. 3.2 und

c) das „ASiC-AIP“ gem. [TR-ESOR-F], Kap. 3.3 auf Basis von [ETSI EN 319162-1].

In TR-ESOR Version V1.3 wird zwischen XAIP, LXAIp und ASiC-AIP differenziert.

Mit (L)XAIP wird XAIP oder LXAIP bezeichnet.

<!-- page: 12 -->

# HINWEIS 5

In dieser TR-ESOR Version 1.3 ist “BIN” beschränkt auf die folgenden Bewahrungsobjekt-Formate (engl. preservation object formats):

- CAdES gemäß [ETSI TS 119 512], Annex A.1.1 (http://uri.etsi.org/ades/CAdES). Sofern kein MIME Type gesetzt ist, wird als Default application/cms verwendet;

- XAdES gemäß [ETSI TS 119 512], Annex A.1.2 (http://uri.etsi.org/ades/XAdES). Sofern kein MIME Type gesetzt ist, wird als Default application/xml verwendet;

- PAdES gemäß [ETSI TS 119 512], Annex A.1.3 (http://uri.etsi.org/ades/PAdES). Sofern kein MIME Type gesetzt ist, wird als Default application/pdf verwendet;

- ASiC-E gemäß [ETSI TS 119 512], Annex A.1.4 (http://uri.etsi.org/ades/ASiC/type/ASiC-E). Sofern kein MIME Type gesetzt ist, wird als Default application/vnd.etsi.asic-e+zip verwendet;

- ASiC-S gemäß [ETSI EN 319 162] (http://uri.etsi.org/ades/ASiC/type/ASiC-S). Sofern kein MIME Type gesetzt ist, wird als Default application/vnd.etsi.asic-s+zip verwendet.

- DigestList gemäß [ETSI TS 119 512], Annex A.1.6 (http://uri.etsi.org/19512/format/DigestList). Sofern kein MIME Type gesetzt ist, wird als Default application/xml verwendet;

- ASiC-ERS (in TR-ESOR v1.3 mit ASiC-AIP bezeichnet) gemäß [TR-ESOR-F], Kapitel 3.3 und gemäß [ETSI TS 119 512], Annex A.3.1 (http://uri.etsi.org/ades/ASiC/type/ASiC-ERS).

Im Falle Upload/Download-Funktion ist zusätzlich nachfolgendes Format erlaubt:

- Binärdaten (BIN) als “Octet Stream”, die ausschließlich in den ECM-/Langzeitspeicher mit “Upload-Request” gespeichert werden, – aber nur sofern:

a) verbunden mit einem korrespondierenden LXAIP und dort referenziert gem. [TR-ESOR-F], Kap. 3.2, b) ggf. mit “Download-Request“ ausgelesen werden, – verbunden mit einem korrespondierenden LXAIP, das mit der „ArchiveRetrieval“-Funktion ausgelesen wurde, – oder eingebettet in einem XAIP und ausgelesen mit der „ArchivRetrieval“-Funktion.

c) Der Upload von XAIP oder LXAIP oder ASiC-AIP ist nicht zugelassen.

# HINWEIS 6

TR-ESOR spezifiziert ein Bewahrungsprodukt (engl. Preservation Product) gemäß [ETSI SR 019 510], [ETSI TS 119 511] und [ETSI TS 119 512] und [eIDAS-VO].

Die TR 03125 TR-ESOR ist in [ETSI SR 019 510] in dem Kapitel 4.7.3 und 5.2 und B3.2 beschrieben. Die in TR-ESOR erforderlichen grundlegenden Bewahrungstechniken, z.B. das Bewahrungsprotokoll, das Beweisdaten-Format Evidence Record, die Archivdatenobjekt-Format (L)XAIP und ASiC-AIP sind in der ETSI-Publikation [ETSI TS 119 512] als normative Elemente enthalten, (siehe Tabelle darunter):

Tabelle 2: Bewahrungstechniken

<table><tr><td>Bewahrungstechnik</td><td>ETSI TS 119 512</td><td>Verbindlichkeitsgrad N=normativ O=optional C=conditional</td><td>TR-ESOR Dokument</td><td>Verbindlichkeitsgrad N=normativ O=optional C=conditional</td></tr><tr><td>Bewahrungsprotokoll („Preservation Protocol“): TR-S.512</td><td>Kapite 1 5.3</td><td>N</td><td>[TR-ESOR-E], Kap. 4</td><td>C Auswahl: TR-S.512</td></tr><tr><td>Beweisdaten-Format („Preservation Evidence Format“): Evidence Record</td><td>A.2.2 bzw. A2.3</td><td>N</td><td>[TR-ESOR-F], Kap. 5.5, [TR-ESOR-ERS]</td><td>N</td></tr><tr><td>Archivdatenobjekt-Format „...Data Object Format” XAIP</td><td>A.1.5 und A.3.2</td><td>N</td><td>[TR-ESOR-F], Kap. 3.1 und 3.2</td><td>N</td></tr></table>

<!-- page: 13 -->

<table><tr><td>Bewahrungstechnik</td><td>ETSI TS 119 512</td><td>Verbindlichkeitsgrad N=normativ O=optional C=conditional</td><td>TR-ESOR Dokument</td><td>Verbindlichkeitsgrad d N=normativ O=optional C=conditional</td></tr><tr><td>Archivdatenobjekt-Format „...Data Object Format” LXAIP</td><td>A.1.5 und A.3.2</td><td>N</td><td>[TR-ESOR-F], Kap. 3.1 und 3.2</td><td>C</td></tr><tr><td>Archivdatenobjekt-Format „...Data Object Format” ASiC-E/ASiC-ERS</td><td>A.1.4 und A.3.1</td><td>N</td><td>[TR-ESOR-F], Kap. 3.3</td><td>C</td></tr><tr><td>Versionierung von Archivinformationspaketen (“Preservation Object Container”)</td><td>E</td><td>C</td><td>[TR-ESOR-E], Kap. 3.2 [TR-ESOR-F], Kap. 3.1.6 und 3.2.2</td><td>N</td></tr></table>

# HINWEIS 7.

Im folgenden Text umfasst der Begriff „Digitale Signatur“:

- „fortgeschrittene elektronische Signaturen“ gemäß [eIDAS-VO], Artikel 3 Nr. 11,

- „qualifizierte elektronische Signaturen“ gemäß [eIDAS-VO], Artikel 3 Nr. 12,

- „fortgeschrittenen elektronische Siegel“ gemäß [eIDAS-VO], Artikel 3 Nr. 26 und

- „qualifizierte elektronische Siegel“ gemäß [eIDAS-VO], Artikel 3 Nr. 27.

Insofern umfasst der Begriff „digital signierte Dokumente“ sowohl solche, die fortgeschrittene elektronische Signaturen oder Siegel bzw. qualifizierte elektronische Signaturen oder Siegel tragen.

Mit dem Begriff der „kryptographisch signierten Dokumente“ sind in dieser TR neben:

- den gemäß [eIDAS-VO], Artikel 3 Nr. 12 qualifiziert signierten,

- den gemäß [eIDAS-VO], Artikel 3 Nr. 27 qualifiziert gesiegelten oder

- den gemäß [eIDAS-VO], Artikel 3 Nr. 34 qualifiziert zeitgestempelten Dokumenten (im Sinne der eIDAS-Verordnung)

## auch

- Dokumente mit einer fortgeschrittenen Signatur gemäß [eIDAS-VO], Artikel 3 Nr. 11 oder

- mit einem fortgeschrittenen Siegel gemäß [eIDAS-VO], Artikel 3 Nr. 26 oder

- mit einem elektronischen Zeitstempel gemäß [eIDAS-VO], Artikel 3 Nr. 33 erfasst,

wie sie oft in der internen Kommunikation von Behörden entstehen.

Nicht gemeint sind hier Dokumente mit einfachen Signaturen oder Siegeln basierend auf anderen (z. B. nicht-kryptographischen) Verfahren.

<!-- page: 14 -->

# 3. Funktionen der ArchiSafe-Schnittstelle (TR-S.4)

In diesem Abschnitt findet sich eine XML-basierte Spezifikation der Funktionen und deren Eingabe- und Ausgabeparameter der TR-ESOR-Middleware an der ArchiSafe-Schnittstelle TR-S.4:

- Funktion ArchiveSubmission mit den Parametern ArchiveSubmissionRequest und ArchiveSubmissionResponse (siehe Abs. 3.1)

- Funktion ArchiveUpdate mit den Parametern ArchiveUpdateRequest und ArchiveUpdateResponse (siehe Abs. 3.2)

- Funktion ArchiveRetrieval mit den Parametern ArchiveRetrievalRequest und ArchiveRetrievalResponse (siehe Abs. 3.3)

- Funktion ArchiveEvidence mit den Parametern ArchiveEvidenceRequest und ArchiveEvidenceResponse (siehe Abs. 0)

- Funktion ArchiveDelete mit den Parametern ArchiveDeletionRequest und ArchiveDeletionResponse (siehe Abs. 0)

- Funktion ArchiveData mit den Parametern ArchiveDataRequest und ArchiveDataResponse (siehe Abs. 0)

- Funktion Verify mit den Parametern VerifyRequest und VerifyResponse (siehe Abs. 0)

- Funktion RetrieveInfo mit den Parametern RetrieveInfoRequest und RetrieveInfoResponse (siehe Abs. 0)

- Funktion ArchiveTrace mit den Parametern ArchiveTraceRequest und ArchiveTraceResponse (siehe Abs. 3.9)

Die graphische Darstellung der Schnittstellen in diesem Kapitel wurde - analog zur Spezifikation des eCard-API-Frameworks (siehe z. B. [eCard-2]) - mit einem XML-Viewer erstellt und dient lediglich der Veranschaulichung der XML-Strukturen. Die normative Spezifikation der Schnittstellen ist durch das XML-Schema bzw. die darauf aufbauende WSDL-Spezifikation (siehe Abs. 8) gegeben.

## 3.1 Funktion: ArchiveSubmission

Mit dem Funktionsparameter ArchiveSubmissionRequest wird dem aufgerufenen Modul ein Archivdatenobjekt zur Ablage übergeben und das aufrufende Modul erhält im Erfolgsfall in dem Ausgabeparameter ArchiveSubmissionResponse eine AOID zurück, mit der später wieder auf das archivierte Objekt oder die zugehörigen technischen Beweisdaten zugegriffen werden kann. Hierbei kann im xaip:XAIP-Element entweder ein physisches XAIP (siehe Abs. 3.1 in [TR-ESOR-F]) oder ein logisches XAIP (LXAIP) (siehe Abs. 3.2 in [TR-ESOR-F]) übergeben werden. Alternativ können im ArchiveData-Element binäre Nutzdaten übergeben werden. Hierbei wird der Typ des übergebenen Datenobjektes durch das Type-Attribut näher bestimmt. Dabei kann insbesondere ein base64Binary-codierter $ ^{5} $ ASiC-AIP-Container gemäß Abs. 3.3 in [TR-ESOR-F] mit einem Type=http://uri.etsi.org/ades/ASiC/type/ASiC-ERS Attribut übergeben werden.

Wie in Abbildung 3 oder Abbildung 4 ersichtlich, wird diese Funktion neben der hier betrachteten Schnittstelle TR-S.4 auch in den Schnittstellen TR-S.2 (vgl. Abs. 0) und TR-S.6 (vgl. Abs. 5.5) genutzt.

### 3.1.1 Eingabeparameter: ArchiveSubmissionRequest

<table><tr><td>Name</td><td>Beschreibung ArchiveSubmissionRequest</td></tr><tr><td>Aufbau</td><td>Durch den Aufruf der Funktion ArchiveSubmission mit dem Eingabeparameter ArchiveSubmissionRequest wird dem aufgerufenen Modul ein oder mehrere ArchiveData-Element(e) oder ein Archivinformationspaket (XAIP, LXAIP, ASiC-AIP) übergeben.Hierbei kann für eine effiziente Übertragung von großen Binärdaten der</td></tr></table>

$ ^{5} $ Siehe https://www.w3.org/TR/xmlschema-2/#base64Binary.

<!-- page: 15 -->

<table><tr><td>Name</td><td>Beschreibung ArchiveSubmissionRequest</td></tr><tr><td></td><td>optimierte Nachrichtenübertragungsmechanismus „SOAP Message Transmission Optimization Mechanism (MTOM)“ genutzt werden.</td></tr><tr><td>Details</td><td>Der Eingabeparameter ArchiveSubmissionRequest weist folgenden Aufbau auf und kann wie folgt parametrisiert werden.</td></tr></table>

Tabelle 3: Aufbau des ArchiveSubmissionRequest-Elements

<!-- page: 16 -->

<table><tr><td>Elementname</td><td>Beschreibung bzgl. ArchiveSubmissionRequest</td></tr><tr><td>dss:OptionalInputs</td><td>Ist für optionale Eingabeelemente vorgesehen.(A3.1.1-1) : Gemäß der vorliegenden Spezifikationsollenfolgende Elemente unterstützt werden:xaip:AOID,vr:ReturnVerificationReport,ImportEvidence.Dabei gilt:xaip:AOIDAoudirch die Übergabe eines xaip:AOID-Elementeskanndie AOID von der aufrufenden Anwendung vergeben werden. Im Regelfall fehlt dieses Element und die AOID wird vom aufgerufenen Modul bereitgestellt.vr:ReturnVerificationReportDurch die Übergabe eines ReturnVerificationReport-Elementes gemäß [OASIS VR] bzw. [eCard-2]kannein ausführlicher Prüfbericht in Form eines VerificationReport-Elementes für die im XAIP-Element oder im unten genannten ImportEvidence-Element enthaltenen Signatur- bzw. Siegel- bzw. Zeitstempelobjekte oder Beweisdaten angefordert werden. Bei einem übergebenen xaip:XAIP-Element wird im Details-Element des IndividualReport-Elementes des zurückgelieferten Prüfberichts (vgl. Abs. 3.3 in [OASIS VR]) ein XAIPReport-Element gemäß [TR-ESOR-VR] zurückgeliefert.Sofern kein xaip:XAIP sondern ein ArchiveData-Element und im ImportEvidence-Element (siehe unten) ein Evidence Record übergeben wird, wird für jeden übergebenen Evidence Record ein EvidenceRecordReport gem. [TR-ESOR-VR] zurückgeliefert.</td></tr></table>

<!-- page: 17 -->

<table><tr><td></td><td>tr:ImportEvidence</td></tr><tr><td></td><td>Mit der Übergabe des dargestellten ImportEvidence-Elementes kann der Import von einem oder mehreren zu einer bestimmten XAIP- bzw. LXAIP-Version bzw. zu den übergebenen Binärdaten gehörenden Evidence Records gemäß [RFC4998] oder [RFC6283]7 oder [TR-ESOR-ERS] angestoßen werden. Die Struktur des xaip:evidenceRecord-Elementes ist in [TR-ESOR-F] erläutert. Um Evidence Records für mehrere Versionen eines XAIPs oder LXAIPs importieren zu können, kann dieses Element mehrmals auftreten. Das xaip:evidenceRecord-Element muss hier die Attribute AOID und VersionID enthalten.Sofern die zu importierenden Evidence Records bereits im XAIP bzw. LXAIP enthalten sind, wird statt des Evidence Records hier die entsprechende CredentialID übergeben.(A3.1.1-2): Im Zuge des Imports von Evidence Records müssen diese von der TR-ESOR-Middleware vollständig geprüft werden. Dies umfasst die im entsprechenden ERS-Standard vorgesehenen Prüfungungsschritte8, wobei die jeweiligen Zertifikate der Zeitstempel vollständig bis hin zu einer vertrauenswürdigen Wurzel oder Vertrauensanker gemäß der vom [TR-ESOR-PEPT] abgeleiteten und veröffentlichten Preservation Policy (PEP) des TR-ESOR-Produktes bzw. Bewahrungsdienstes geprüft werden müssen.</td></tr><tr><td>xaip:XAIP</td><td>Enthält ein XML-basiertes Archivdatenobjekt gemäß [TR-ESOR-F], das durch den Aufruf der beweiswerterhaltenden Archivierung zugeführt werden soll.Hierbei kann es sich entweder ein XAIP (siehe Abs. 3.1 in [TR-ESOR-F]) oder ein LXAIP (siehe Abs. 3.2 in [TR-ESOR-F]) handeln.</td></tr><tr><td>tr:ArchiveData</td><td>Enthält ein in einem beliebigen anderen Format vorliegendes Archivdatenobjekt. Der hierfür genutzte ArchiveDataType ist als anyType mit einem optionalen Type-Attribut definiert.Durch das Type-Attribut http://uri.etsi.org/ades/ASiC/type/ASiC-ERS wird klargestellt, dass es sich um einen base64Binary-codierten9ASiC-AIP-Container gemäß Abs. 3.3 in [TR-ESOR-F] handelt.Darüber hinaus zugelassene binäre Datentypen mit dem zugehörigen Wert für das Type-Attribut sind dem HINWEIS 5 zu entnehmen.Weitere Übergabetypen können im Rahmen einer Profilierung der vorliegenden Spezifikation spezifiziert werden.</td></tr></table>

Tabelle 4: Beschreibung der einzelnen Elemente des ArchiveSubmissionRequest-Elements

7[RFC4998] muss, [RFC6283] und [TR-ESOR-ERS] können unterstützt werden.
8Siehe Abschnitt 3.3 in [RFC4998] und Abschnitt 2.3 in [RFC6283] sowie [TR-ESOR-ERS].
9Siehe https://www.w3.org/TR/xmlschema-2/#base64Binary.

<!-- page: 18 -->

# 3.1.2 Ausgabeparameter: ArchiveSubmissionResponse

<table><tr><td>Name</td><td>Beschreibung</td></tr><tr><td>Aufbau</td><td>Als Antwort auf einen ArchiveSubmissionRequest wird ein entsprechendes ArchiveSubmissionResponse-Element zurückgeliefert, das im Erfolgsfall einen eindeutigen Identifikator des Archivdatenobjektes, die AOID, enthält.</td></tr><tr><td>Details</td><td>Der Ausgabeparameter ArchiveSubmissionResponse ist die Antwort zum Eingabeparameter ArchiveSubmissionRequest und weist folgenden Aufbau auf.</td></tr></table>

Tabelle 5: Aufbau des ArchiveSubmissionResponse-Elements

<table><tr><td>Elementname</td><td>Beschreibung</td></tr><tr><td>dss:Result</td><td>Enthält die Statusinformationen und die Fehler zu einer durchgeführten Aktion. Die Struktur dieses Elements ist in [eCard-1] und unten näher beschrieben.</td></tr><tr><td>dss:OptionalOutputs</td><td>Ist für optionale Ausgabeelemente vorgesehen.(A3.1.2-1) Gemäß der vorliegenden Spezifikation kann das folgende Element auftreten:VerificationReport gemäß [OASIS VR] bzw. [eCard-2] und [TR-ESOR-VR], der zurückgeliefert werden muss, sofern er explizit angefordert wurde oder bei der Prüfung der übergebenen Daten ein Fehler oder eine Warnung aufgetreten ist und deshalb als ResultMajor ein Fehlercode .../resultmajor#error oder .../resultmajor#warning zurückgeliefert wird.</td></tr><tr><td>AOID</td><td>Muss, sofern die AOID\( ^{10} \) vom aufgerufenen Modul erzeugt oder ergänzt wurde, vorhanden sein und für zukünftige Zugriffe auf das Archivdatenobjekt genutzt werden.</td></tr></table>

Tabelle 6: Beschreibung der einzelnen Elemente des ArchiveSubmissionResponse-Elements

$ ^{10} $ Die AOID (Archive Object Identifier) im vorliegenden Dokument entspricht dem POID (Preservation Object Identifier) aus [ETSI TS 119 512].

<!-- page: 19 -->

Statusinformationen und Fehler bei ArchiveSubmissionResponse befinden sich in ([eCard-1] Abschnitt 4.1 und 4.2).

<table><tr><td>Name</td><td>Fehlercode</td></tr><tr><td>ResultMajor</td><td>/resultmajor#ok/resultmajor#error/resultmajor#warning</td></tr><tr><td>ResultMinor</td><td>/resultminor/al/common#noPermission/resultminor/al/common#internalError/resultminor/al/common#parameterError/resultminor/arllowSpaceWarning/resultminor/arll/noSpaceError/resultminor/arlexistingAOID/resultminor/arllnotSupported/resultminor/arllunknownArchiveDataType/resultminor/arllXAIP_NOK\( ^{11} \)/resultminor/arllXAIP_NOK_EXPIED/resultminor/arllXAIP_NOK_SUBMTIME/resultminor/arllXAIP_NOK_SIG/resultminor/arllXAIP_NOK_ER/resultminor/arllASIC_AIP_NOK/resultminor/arllASIC_AIP_NOK_EXPIED/resultminor/arllASIC_AIP_NOK_SUBMTIME/resultminor/arllASIC_AIP_NOK_SIG/resultminor/arllASIC_AIP_NOK_ER/resultminor/sal#invalidSignature</td></tr></table>

Tabelle 7: Auflistung der möglichen Statuswerte für ArchiveSubmissionResponse-Element

# 3.2 Funktion: ArchiveUpdate

Mit dem Funktionseingabeparameter ArchiveUpdateRequest wird eine neue Version für ein bereits abgelegtes Archivdatenobjekt erzeugt. Hierbei werden die bereits abgelegten Daten nicht verändert, sondern es wird lediglich zusätzlich eine neue Version hinzugefügt.

Wie in Abbildung 3 und Abbildung 4 ersichtlich, wird diese Funktion neben der hier betrachteten Schnittstelle TR-S.4 auch in TR-S.2 (vgl. Abs. 0) und TR-S.6 (vgl. Abs. 5.5) genutzt.

$ ^{11} $  Ein LXAIP stellt hier eine spezielle Form vom einem XAIP.

<!-- page: 20 -->

# 3.2.1 Eingabeparameter: ArchiveUpdateRequest

<table><tr><td>Name</td><td>ArchiveUpdateRequest</td></tr><tr><td>Beschreibung</td><td>Durch den Aufruf der Funktion ArchiveUpdate wird eine neue Version für ein bereits abgelegtes Archivdatenobjekt erzeugt (vgl. [TR-ESOR-M.1]). Die Beschreibung der neuen Version wird dabei mit Hilfe des Eingabeparameters ArchiveUpdateRequest vorgegeben.</td></tr><tr><td>Details</td><td>Der Eingabeparameter ArchiveUpdateRequest weist folgenden Aufbau auf und kann wie folgt parametrisiert werden.</td></tr></table>

Tabelle 8: Aufbau des ArchiveUpdateRequest-Elements

<table><tr><td>Elementname</td><td>Beschreibung bzgl. ArchiveUpdateRequest</td></tr><tr><td>dss:OptionalInputs</td><td>Ist für optionale Eingabeelemente vorgesehen.(A3.2.1-1) : Gemäß der vorliegenden Spezifikation sollen hier die unter Fehler! Verweisquelle konnte nicht gefunden werden.spezifizierten optionalen Eingabeelemente AOID,ReturnVerificationReport und ImportEvidence unterstützt werden.</td></tr><tr><td>xaip:DXAIP</td><td>Enthält ein ergänzendes XML-basiertes Archivdatenobjekt Delta-XAIP gemäß [TR-ESOR-F], Abs. 3.1.6, bzw. Delta-LXAIP gemäß [TR-ESOR-F], Abs. 3.2.2, das ein neues xaip:versionManifest, die Vorgängerversion, Verweise auf unverändert aus dieser übernommene Objekte und die zu ergänzenden Elemente enthält, die in einer neuen Version eines bereits abgelegten Archivdatenobjektes ergänzt werden sollen.</td></tr><tr><td>tr:DeltaArchiveData</td><td>Enthält ein ergänzendes ASiC-E-basiertes Archivdatenobjekt, Delta-ASiC-AIP (DASiC-AIP) gem. [TR-ESOR-F], Abs. 3.3.6. Das DASiC-AIP beinhaltet das Element xaip:versionManifest der neuen Version, den Verweis auf die Vorgängerversion, die Verweise auf die aus der Vorgängerversionen übernommenen Objekte, sowie die zu ergänzenden Objekte, die in die neuer Version des Objektes abgelegt werden.Das Element tr:DeltaArchiveData ist vom Typ tr:ArchiveDataType und wurde im Abs. 3.1.1 eingeführt.Durch das Type-Attribut mit dem Wert: http://uri.etsi.org/ades/ASiC/type/DASiC-ERS wird klargestellt, dass es sich um einen base64Binary-codierten DASiC-AIP-Container gemäß Abs. 3.3.6 in [TR-ESOR-F] handelt.Dem Attribut archiveDataID muss ein Dummy-Wert zugeschrieben werden, der im weiteren Verarbeitungsprozess ignoriert werden kann.</td></tr></table>

<!-- page: 21 -->

Tabelle 9: Beschreibung der einzelnen Elemente des ArchiveUpdateRequest-Elements

3.2.2 Ausgabeparameter: ArchiveUpdateResponse

<table><tr><td>Name</td><td>ArchiveUpdateResponse</td></tr><tr><td>Beschreibung</td><td>Als Antwort auf einen ArchiveUpdateRequest wird ein entsprechendes ArchiveUpdateResponse-Element zurückgeliefert, das im Erfolgsfall einen im Kontext einer AOID eindeutigen Identifikator der neuen Version des Archivdatenobjektes, die VersionID, enthält.</td></tr><tr><td>Details</td><td>Der Ausgabeparameter ArchiveUpdateResponse weist folgenden Aufbau auf und kann wie folgt parametrisiert werden.</td></tr></table>

Tabelle 10: Aufbau des ArchiveUpdateResponse -Elements

<table><tr><td>Elementname</td><td>Beschreibung bzgl. ArchiveUpdateResponse</td></tr><tr><td>dss:Result</td><td>Enthält die Statusinformationen und die Fehler zu einer durchgeführten Aktion. Die Struktur dieses Elements ist in [eCard-1] und unten näher beschrieben.</td></tr><tr><td>dss:OptionalOutputs</td><td>Ist für optionale Ausgabeelemente vorgesehen.(A3.2.2-1) : Gemäß der vorliegenden Spezifikation kann das folgende Element auftreten:VerificationReport gemäß [OASIS VR] bzw. [eCard-2] und [TR-ESOR-VR], der zurückgeliefert werden muss, sofern er explizit angefordert wurde oder bei der Prüfung der übergebenen Daten ein Fehler oder eine Warnung aufgetreten ist und deshalb als ResultMajor ein Fehlercode .../resultmajor#error oder .../resultmajor#warning zurückgeliefert wird.</td></tr><tr><td>VersionID</td><td>Ist im Erfolgsfall vorhanden und enthält den bezüglich des über die AOID identifizierten Archivatdenobjektes eindeutigen Versions-Identifikator. Die VersionID soll in der Form v1, v2, ... vx gebildet werden.</td></tr></table>

Tabelle 11: Beschreibung der einzelnen Elemente des ArchiveUpdateResponse - Elements

<!-- page: 22 -->

Statusinformationen und Fehler bei ArchiveUpdateResponse sind [eCard-1] Abs. 4.1 und Abs. 4.2) zu entnehmen.

<table><tr><td>Elementname</td><td>Fehlercode</td></tr><tr><td>ResultMajor</td><td>/resultmajor#ok/resultmajor#error/resultmajor#warning</td></tr><tr><td>ResultMinor</td><td>/resultminor/al/common#noPermission/resultminor/al/common#internalError/resultminor/al/common#parameterError/resultminor/arllowSpaceWarning/resultminor/arllnoSpaceError/resultminor/arllexistingPackageInfoWarning/resultminor/arllnotSupported/resultminor/arllDXAIP_NOK/resultminor/arllDXAIP_NOK_AOID/resultminor/arllDXAIP_NOK_EXPIRED/resultminor/arllDXAIP_NOK_SUBM TIME/resultminor/arllDXAIP_NOK_SIG/resultminor/arllDXAIP_NOK_ER/resultminor/arllDXAIP_NOK_ID/resultminor/arllDXAIP_NOK_Version/resultminor/arll/DASIC_AIP_NOK/resultminor/arll/DASIC_AIP_NOK_AOID/resultminor/arll/DASIC_AIP_NOK_EXPIRED/resultminor/arll/DASIC_AIP_NOK_SUBM TIME/resultminor/arll/DASIC_AIP_NOK_SIG/resultminor/arll/DASIC_AIP_NOK_ER/resultminor/arll/DASIC_AIP_NOK_ID/resultminor/arll/DASIC_AIP_NOK_Version/resultminor/sal#invalidSignature</td></tr></table>

Tabelle 12: Auflistung der möglichen Statuswerte für ArchiveUpdateResponse-Element

# 3.3 Funktion: ArchiveRetrieval

Mit dem Funktionseingabeparameter ArchiveRetrievalRequest wird das zu einer übergebenen AOID und VersionID gehörende physische XAIP gemäß [TR-ESOR-F], Abs. 3.1, das logische XAIP gemäß [TR-ESOR-F], Abs. 3.2, oder das ASiC-AIP gemäß [TR-ESOR-F], Abs. 3.3 über die TR-ESOR-Middleware aus dem ECM-/Langzeitspeichersystem ausgelesen.

Wie in Abbildung 3 und Abbildung 4 ersichtlich, wird diese Funktion neben der hier betrachteten Schnittstelle TR-S.4 in ähnlicher Weise auch in den Schnittstellen TR-S.2 (vgl. Abs. 0) und TR-S.5 (vgl. Abs. 0) genutzt.

<!-- page: 23 -->

# 3.3.1 Eingabeparameter: ArchiveRetrievalRequest

<table><tr><td>Name</td><td>ArchiveRetrievalRequest</td></tr><tr><td>Beschreibung</td><td>Durch den Aufruf der Funktion ArchiveRetrieval wird ein im Langzeitspeicher abgelegtes Archivdatenobjekt ausgelesen und zurückgeliefert.Hierbei kann für eine effiziente Übertragung von großen Binärdaten der optimierte Nachrichtenübertragungsmechanismus „SOAP Message Transmission Optimization Mechanism (MTOM)“\( ^{12} \) genutzt werden.</td></tr><tr><td>Details</td><td>Der Eingabeparameter ArchiveRetrievalRequest weist folgenden Aufbau auf und kann wie folgt parametrisiert werden.</td></tr></table>

Tabelle 13: Aufbau des ArchiveRetrievalRequest - Elements

$ ^{12} $ Siehe https://www.w3.org/TR/soap12-mtom/.

<!-- page: 24 -->

<table><tr><td>Elementname</td><td>Beschreibung ArchiveRetrievalRequest</td></tr><tr><td>dss:OptionalInputs</td><td>Ist für optionale Eingabeelemente vorgesehen.(A3.3.1-1): Gemäß der vorliegenden Spezifikationsollen die folgenden optionalen Eingabeelemente unterstützt werden:• pres:POFormat• tr:IncludeERS.pres:POFormat\( ^{13} \) – gibt das AIP-Format an, wobei folgende Formate definiert sind:POFormathttp://www.bsi.bund.de/tr-esor/xaip/1.3 – für ein XAIP gem. Abs. 3.1 in [TR-ESOR-F],http://www.bsi.bund.de/tr-esor/lxaip/1.3 – für ein „logisches XAIP“ gem. Abs. 3.2 in [TR-ESOR-F],http://uri.etsi.org/ades/ASiC/type/ASiC-ERS – für einen base64Binary-codierten ASiC-AIP-Container gem. Abs. 3.3 in [TR-ESOR-F]. In diesem Falle muss auch das Parameter tr:IncludeERS entsprechend gesetzt werden\( ^{14} \).Sollte das Element POFformat ausgelassen werden, so isthttp://www.bsi.bund.de/tr-esor/xaip/1.3standardmäßig gesetzt.tr:IncludeERS – gibt an, dass das zurückgelieferte XAIP oder das logische XAIP (LXAIP) oder das ASiC-AIP den bzw. die entsprechenden Evidence Record(s) im angegebenen Format (vgl. ERSFormat, Seite Fehler! Textmarke nicht definiert.) enthaltensoll.</td></tr><tr><td>ERSFormatDieser bzw. diese Evidence Record(s) wird bzw. werden bei XAIP bzw. LXAIP im dafür vorgesehenen xaip:credential/xaip:EvidenceRecord Element oder im Fall ASiC-AIP im ASiC-AIP-Container gem. Abs. 3.3 in [TR-ESOR-F] zurückgeliefert.(A3.3.1-2) : Das VersionID-Attribut des xaip:EvidenceRecord Elementes muss auf die entsprechende Version verweisen.</td></tr></table>

$ ^{13} $ Das POFformat-Element ist in [ETSI TS 119 512] folgendermaßen definiert: <element name="POFormat" type="anyURI"/>

$ ^{14} $  Siehe hierzu [TR-ESOR-F], Abs. 3.3.3, Hinweise 9 und 10.

<!-- page: 25 -->

<table><tr><td>Elementname</td><td>Beschreibung ArchiveRetrieva lRequest</td></tr><tr><td></td><td>Sofern das versionManifest nicht kryptographisch geschützt ist, muss mit einem unprotectedObjectPointer-Element im entsprechenden versionManifest auf die credentialID des xaip:credential-Elementes verwiesen werden.Umgekehrt muss auf die vom Evidence Record geschützten Datenobjekte im relatedObjects-Attribut des xaip:credential-Elementes verwiesen werden.</td></tr><tr><td>AOID</td><td>Enthält den eindeutigen Identifikator des angeforderten Archivdatenobjektes.</td></tr><tr><td>VersionID</td><td>Kann eine Folge von Versions-Identifikatoren enthalten, durch die angegeben wird, welche Versionen des Archivdatenobjektes XAIP bzw. LXAIP genau zurückgeliefert werden sollen.Sofern das VersionID-Element nicht angegeben ist, werden die zur letzten Version gehörigen Datenobjekte und Verwaltungsinformationen eines XAIPs bzw. LXAIPs zurückgeliefert.Durch die Angabe von all werden alle existierenden Versionen eines Archivdatenobjektes zurückgeliefert.</td></tr></table>

Tabelle 14: Beschreibung der einzelnen Elemente des ArchiveRetrievalRequest-Elements

# 3.3.2 Ausgabeparameter: ArchiveRetrievalResponse

<table><tr><td>Name</td><td>ArchiveRetrievalResponse</td></tr><tr><td>Beschreibung</td><td>Als Antwort auf einen ArchiveRetrievalRequest wird ein entsprechendes ArchiveRetrievalResponse-Element zurückgeliefert, welches im Erfolgsfall das angeforderte Archivdatenobjekt (L)XAIP im xaip:XAIP-Format gem. [TR-ESOR-F] oder in dem P0-element gem. [ETSI TS 119 512] (als ein base64Binary-codierter ASiC-E-Container gem. Abs. 3.3 in [TR-ESOR-F]) enthält.</td></tr><tr><td>Details</td><td>Der Ausgabeparameter ArchiveRetrievalResponse weist folgenden Aufbau auf und kann wie folgt parametrisiert werden.</td></tr></table>

Tabelle 15: Aufbau des ArchiveRetrievalResponse-Elements

<!-- page: 26 -->

<table><tr><td>Elementname</td><td>Beschreibung bzgl. ArchiveRetrievalResponse</td></tr><tr><td>dss:Result</td><td>Enthält die Statusinformationen und die Fehler zu einer durchgeführten Aktion. Die Struktur dieses Elements ist in [eCard-1] und weiter unten näher beschrieben.Sofern nur ein Teil der angeforderten Versionen des Archivdatenobjektes zurückgeliefert werden konnte, wird dies durch den Fehlercode .../resultminor/arl/requestOnlyPartlySuccessfulWarning angezeigt.ResultMajordss:ResultMinordss:ResultMessage</td></tr><tr><td>dss:OptionalOutputs</td><td>Ist für optionale Ausgabeelemente vorgesehen, die im Rahmen einer Profilierung der vorliegenden Spezifikation definiert werden sollen.Insbesondere kann hier ein pres:P0-Element gemäß [ETSI TS 119 512] enthalten sein, das ein base64Binary-codiertes ASiC-AIP gemäß Abs. 3.3 in [TR-ESOR-F] enthält, sofern dieses angefordert wird.</td></tr><tr><td>xaip:XAI</td><td>Sofern kein Fehler aufgetreten ist, wird das angeforderte XML-basierte Archivdatenobjekt (XAIP oder LXAIP) gemäß [TR-ESOR-F] zurückgeliefert.</td></tr></table>

Tabelle 16: Beschreibung der einzelnen Elemente des ArchiveRetrievalResponse-Elements

<!-- page: 27 -->

<table><tr><td>Elementname</td><td>Beschreibung bzgl. ArchiveRetrievalResponse</td></tr><tr><td>tr:ArchiveData</td><td>Sofern keine Fehler aufgetreten sind und ein ASiC-AIP, gem. [TRESOR-F], Abs.,3.3.6, angefordert wurde, beinhaltet das Element tr:ArchiveData das angeforderte, base64Binary-codierte Archivatdenobjekt in ASiC-AIP-Format.Das Element tr:ArchiveData ist vom Typ tr:ArchiveDataType und wurde bereits im Abs. 3.1.1 eingeführt.Das Attribut Type muss dabei stets auf den Wert http://uri.etsi.org/ades/ASiC/type/ASiC-ERS gesetzt werden.Dem Attribut archiveDataID muss ein Dummy-Wert zugewiesen werden, der ohne Interpretation bleibt.Hinweis!Sollte ein ASiC-AIP-basiertes Archivdatenobjekt nach einem erfolgreichen Aufruf der Funktion ArchiveSubmission oder ArchiveUpdate und bevor der zugehörige Evidence Record erzeugt worden ist erfolgen, so ist dieser Aufruf mit folgenden Eingaben abzuweisen1:ResultMajor:/resultmajor#errorResultMinor:/resultminor/ar1/evidenceRecordNotExistingResultMessage:„Der zugehörige ER wurde noch nicht erstellt. Bitte versuchen Sie später erneut“</td></tr></table>

Tabelle 16: Beschreibung der einzelnen Elemente des ArchiveRetrievalResponse-Elements

Statusinformationen und Fehler bei ArchiveRetrievalResponse (vgl. [eCard-1]).

<table><tr><td>Elementname</td><td>Fehlercode</td></tr><tr><td>ResultMajor</td><td>/resultmajor#ok/resultmajor#error/resultmajor#warning</td></tr><tr><td>ResultMinor</td><td>/resultminor/al/common#noPermission/resultminor/al/common#internalError/resultminor/al/common#parameterError/resultminor/arl/unknownAOID/resultminor/arl/notSupported/resultminor/arl/requestOnlyPartlySuccessfulWarning/resultminor/arl/unknownVersionID/resultminor/arl/unknownPOFormat/resultminor/arl/evidenceRecordNotExisting</td></tr></table>

Tabelle 17: Auflistung der möglichen Statuswerte für ArchiveRetrievalResponse-Element

$ ^{1} $  Siehe hierzu [TR-ESOR-F], Abs. 3.3.4, Hinweise 9 und 10.

<!-- page: 28 -->

# 3.4 Funktion: ArchiveEvidence

Mit dem Funktionseingabeparameter ArchiveEvidenceRequest werden die zugehörigen technischen Beweisdaten (Evidence Records gemäß [RFC4998] oder [RFC6283] $ ^{15} $ oder mit der Profilierung aus [TR-ESOR-ERS]) für ein beweiswerterhaltend aufbewahrtes und über ein AOID-Element adressiertes Archivdatenobjekt zurückgeliefert.

Wie in Abbildung 3 und Abbildung 4 ersichtlich, wird diese Funktion neben der hier betrachteten Schnittstelle TR-S.4 auch in TR-S.6 (vgl. Abs. 5.5) genutzt.

## 3.4.1 Eingabeparameter: ArchiveEvidenceRequest

<table><tr><td>Name</td><td>ArchiveEvidenceRequest</td></tr><tr><td>Beschreibung</td><td>Durch den Aufruf der Funktion ArchiveEvidence können für ein beweiswerterhaltend abgelegtes Archivdatenobjekt technische Beweisdaten in Form von Evidence Records gemäß [RFC4998] oder [RFC6283]\( ^{16} \) oder in der Profilierung gem. [TR-ESOR-ERS] angefordert werden.</td></tr><tr><td>Details</td><td>Der Eingabeparameter ArchiveEvidenceRequest weist folgenden Aufbau auf und kann wie folgt parametrisiert werden.</td></tr></table>

Tabelle 18: Aufbau des ArchiveEvidenceRequest - Elements

$ ^{15} $  Siehe hierzu [TR-ESOR-F], Abs. 3.3.4, Hinweise 9 und 10.

$ ^{16} $  Hier handelt sich um einen Vorschlag, der die Semantik der Fehlermeldung verdeutlichen soll und durch den Hersteller angepasst werden darf.

<!-- page: 29 -->

<table><tr><td>Elementname</td><td>Beschreibung bzgl. ArchiveEvidenceRequest</td></tr><tr><td>dss:OptionalInputs</td><td>Ist für optionale Eingabeelemente vorgesehen.(A3.4.1-1): Gemäß der vorliegenden Spezifikation soll das folgende Element unterstützt werden:Mit dem Element tr:ERSFormat vom Typ anyURI kann dasERSFormatgewünschte Format der zurückgelieferten Evidence Records angegeben werden, wobei folgende URIs vorgesehen sind:urn:ietf:rfc:4998 für ASN.1-basierte Evidence Records gem. [RFC4998] oderurn:ietf:rfc:6283 für XML-basierte Evidence Records gem. [RFC6283] oderhttp://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_ERS_V1_2.html#Basis-ERS-Profilgem. [TR-ESOR-ERS] oderhttp://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03_125/BSI_TR_03125_Anlage_ERS_V1_2.html#Basis-ERS-Profilgem. [TR-ESOR-ERS].Fehlt das ERSFormat-Element, so werden ASN.1-basierte Evidence Records gemäß [RFC4998] in der Profilierung Basis-ERS-Profile gem. [TR-ESOR-ERS] zurückgeliefert.</td></tr><tr><td>AOID</td><td>Ist der eindeutige Identifikator des angeforderten Archivdatenobjektes.</td></tr><tr><td>VersionID</td><td>Kann mehrfach auftreten und angeben, für welche Versionen eines über die AOID identifizierten Archivdatenobjektes XAIP bzw. LXAIP Evidence Records zurückgeliefert werden sollen.Sofern das VersionID-Element nicht angegeben ist, wird der Beweisdatensatz für die aktuelle Version des XAIP bzw. des LXAIP zurückgeliefert.Durch die Angabe von all werden Evidence Records für alle existierenden Versionen eines Archivdatenobjektes zurückgeliefert.</td></tr></table>

Tabelle 19: Beschreibung der einzelnen Elemente des ArchiveEvidenceRequest - Elements

<!-- page: 30 -->

# 3.4.2 Ausgabeparameter: ArchiveEvidenceResponse

<table><tr><td>Name</td><td>ArchiveEvidenceResponse</td></tr><tr><td>Beschreibung</td><td>Als Antwort auf einen ArchiveEvidenceRequest wird ein entsprechendes ArchiveEvidenceResponse-Element zurückgeliefert, das die angeforderten Beweisdaten enthält.</td></tr><tr><td>Details</td><td>Der Ausgabeparameter ArchiveRetrievalResponse weist folgenden Aufbau auf und kann wie folgt parametrisiert werden.</td></tr></table>

Tabelle 20: Aufbau des ArchiveRetrievalResponse -Elements

<!-- page: 31 -->

<table><tr><td>Elementname</td><td>Beschreibung bzgl. ArchiveEvidenceResponse</td></tr><tr><td>dss:Result</td><td>Enthält die Statusinformationen und die Fehler zu einer durchgeführten Aktion. Die Struktur dieses Elements ist in Abs. 4.1.2 von [eCard-1] und unten näher beschrieben.Sofern nicht für alle mittels der übergebenen AOID adressierten Archivdatenobjekte entsprechende Beweisdaten (Evidence Records) zurückgeliefert werden konnten, wird dies durch die .../resultminor/arl/requestOnlyPartly SuccessfulWarning angezeigt.</td></tr><tr><td>dss:OptionalOutputs</td><td>Ist für optionale Ausgabeelemente vorgesehen und kann beispielsweise entsprechende Steuerelemente (responseControls) enthalten, die im Rahmen einer Profilierung der vorliegenden Spezifikation definiert werden sollen.</td></tr><tr><td>xaip:evidenceRecord</td><td>Sofern vom ArchiSig-Modul entsprechende Evidence Records gemäß [RFC4998] bzw. [RFC6283] oder [TR-ESOR-ERS] konstruiert werden können, werden diese zurückgeliefert. Die detaillierte Struktur dieses Elementes ist nachfolgend erläutert.Das xaip:evidenceRecord-Element gemäß [TR-ESOR-F] ist vom Typ xaip:EvidenceRecordType, der entsprechend den Evidence Record beinhaltet und zusätzlich die Attribute AOID und VersionID, enthält, die in [TR-ESOR-F] näher erläutert sind.(A3.4.2-1) : Bei der hier beschriebenen Verwendung von xaip:evidenceRecord müssen die Attribute AOID und VersionID gesetzt sein.</td></tr></table>

<!-- page: 32 -->

<table><tr><td>Elementname</td><td>Beschreibung bzgl. ArchiveEvidenceResponse</td></tr><tr><td>xmlEvidenceRecord</td><td>Enthält einen XML-basierten Evidence Record gemäß [RFC6283].</td></tr><tr><td>asn1EvidenceRecord</td><td>Enthält einen ASN.1-basierten Evidence Record gemäß [RFC4998].</td></tr></table>

Tabelle 21: Beschreibung der einzelnen Elemente von ArchiveEvidenceResponse

Statusinformationen und Fehler bei ArchiveEvidenceResponse befinden sich in [eCard-1].

<table><tr><td>Elementname</td><td>Fehlercode bzgl. ArchiveEvidenceResponse</td></tr><tr><td>ResultMajor</td><td>/resultmajor#ok/resultmajor#error/resultmajor#warning</td></tr><tr><td>ResultMinor</td><td>/resultminor/al/common#noPermission/resultminor/al/common#internalError/resultminor/al/common#parameterError/resultminor/arl/notSupported17/resultminor/arl/unknownAOID/resultminor/arl/unknownVersionID/resultminor/arl/requestOnlyPartlySuccessfulWarning</td></tr></table>

Tabelle 22: Auflistung der möglichen Statuswerte für ArchiveEvidenceResponse -Element

# 3.5 Funktion: ArchiveDeletion

Mit dem Funktionseingabeparameter ArchiveDeletionRequest wird ein Archivdatenobjekt (inklusive aller zugehörigen Versionen und im Fall eines LXAIPs auch inklusive aller dort referenzierten Nutzdaten) über die TR-ESOR-Middleware aus dem ECM-/Langzeitspeichersystem gelöscht.

Wie in Abbildung 3 und Abbildung 4 ersichtlich, wird diese Funktion neben der hier betrachteten Schnittstelle TR-S.4 auch in der Schnittstelle TR-S.5 (vgl. Abs. 0) genutzt.

$ ^{17} $  Im ResultMessage-Element soll die problematische VersionID zurückgeliefert werden.

<!-- page: 33 -->

# 3.5.1 Eingabeparameter: ArchiveDeletionRequest

<table><tr><td>Name</td><td>ArchiveDeletionRequest</td></tr><tr><td>Beschreibung</td><td>Durch den Aufruf der Funktion ArchiveDeletion kann ein im Langzeitspeicher abgelegtes Archivdatenobjekt (z.B. XAIP oder LXAIP oder ASiC-AIP oder die in [TR-ESOR-F], HINWEIS 5 aufgezählten Binärdaten), inklusive aller dazugehörigen Versionen und referenzierten Nutzdaten, gelöscht werden.</td></tr><tr><td>Details</td><td>Der Eingabeparameter ArchiveDeletionRequest weist folgenden Aufbau auf und kann wie folgt parametrisiert werden.</td></tr></table>

Tabelle 23: Aufbau des ArchiveDeletionRequest -Elements

<table><tr><td>Elementname</td><td>Beschreibung bzgl. des ArchiveDeletionRequest</td></tr><tr><td>dss:OptionalInputs</td><td>Ist für optionale Eingabeelemente vorgesehen. Insbesondere bei einer vorzeitigen Löschung muss das folgende Element ReasonOfDeletion genutzt und unterstützt werden:(A3.5.1-1): Das ReasonOfDeletion-Element muss vorhanden sein, sofern die Aufbewahrungsdauer der letzten Version noch nicht abgelaufen ist, und enthält neben dem Namen der aufrufenden Instanz auch eine Begründung für die Löschung.(A3.5.1-2): Die gesamte Aktion einschließlich der Begründung muss protokolliert werden und der übergebene RequestorName soll mit den verwendeten Authentisierungsinformationen abgeglichen werden.ReasonOfDeletion → ←→ ←→ ←→ ←→ ←→ ←→ ←→ ←→ ←→ ←→ ←→ ←→ ←→ ←→ ←→ ←→ ←→ ←→ →</td></tr><tr><td>AOID</td><td>Das AOID-Element gibt an, welches Archivdatenobjekt gelöscht werden soll.</td></tr></table>

Tabelle 24: Beschreibung der einzelnen Elemente des ArchiveDeletionRequest - Elements

<!-- page: 34 -->

# 3.5.2 Ausgabeparameter: ArchiveDeletionResponse

<table><tr><td>Name</td><td>ArchiveDeletionResponse</td></tr><tr><td>Beschreibung</td><td>Als Antwort auf einen ArchiveDeletionRequest wird ein entsprechendes ArchiveDeletionResponse-Element zurückgeliefert, das Informationen über den Erfolg oder Misserfolg der Anfrage enthält.</td></tr><tr><td>Details</td><td>Der Ausgabeparameter ArchiveDeletionResponse weist folgenden Aufbau auf und kann wie folgt parametrisiert werden.</td></tr></table>

Tabelle 25: Aufbau des ArchiveDeletionResponse -Elements

<table><tr><td>Elementname</td><td>Beschreibung bzgl. ArchiveDeletionResponse</td></tr><tr><td>dss:Result</td><td>Enthält die Statusinformationen und die Fehler zu einer durchgeführten Aktion. Die Struktur dieses Elements ist in [eCard-1] und unten näher beschrieben.</td></tr><tr><td>dss:OptionalOutputs</td><td>Ist für optionale Ausgabeelemente vorgesehen und kann beispielsweise entsprechende Steuerelemente (responseControls) enthalten, die im Rahmen einer Profilierung der vorliegenden Spezifikation definiert werden sollen.</td></tr></table>

Tabelle 26: Beschreibung der einzelnen Elemente des ArchiveDeletionResponse - Elements

Statusinformationen und Fehler bei ArchiveDeletionResponse siehe [eCard-1].

<table><tr><td>Elementname</td><td>Fehlercode bzgl. ArchiveDeletionResponse</td></tr><tr><td>ResultMajor</td><td>/resultmajor#ok/resultmajor#error</td></tr><tr><td>ResultMinor</td><td>/resultminor/al/common#noPermission/resultminor/al/common#internalError/resultminor/al/common#parameterError/resultminor/arl/unknownA0ID/resultminor/arl/notSupported/resultminor/arl/missingReasonOfDeletion</td></tr></table>

Tabelle 27: Auflistung der möglichen Statuswerte für ArchiveDeletionResponse -Element

<!-- page: 35 -->

# 3.6 Funktion: ArchiveData

Mit dem Funktionseingabeparameter ArchiveDataRequest können diskrete Datenelemente aus einem bereits abgelegten Archivdatenobjekt (xaip:XAIP) ausgelesen werden.

Die detaillierte Ausgestaltung dieser Funktion wird dem Hersteller überlassen. Der Hersteller ist zur Dokumentation der an der Schnittstelle unterstützten Funktionalität verpflichtet. Im Zuge der Zertifizierung wird geprüft, dass die in der Dokumentation beschriebene Funktionalität umgesetzt ist.

Wie in Abbildung 3 und Abbildung 4 ersichtlich, wird diese Funktion neben der hier betrachteten Schnittstelle TR-S.4 auch in TR-S.5 (vgl. Abs. 0) genutzt.

## 3.6.1 Eingabeparameter: ArchiveDataRequest

<table><tr><td>Name</td><td>ArchiveDataRequest</td></tr><tr><td>Beschreibung</td><td>Mit dem Aufruf der Funktion ArchiveData können diskrete Datenelemente aus einem im zuvor abgelegten Archivinformationspaket (vgl. Abs. 3.1) ausgelesen werden. Die Archivdaten-Container müssen dabei als XAIP oder LXAIP gem. dieser Spezifikation vorliegen.</td></tr><tr><td>Details</td><td>Der Eingabeparameter ArchiveDataRequest weist folgenden Aufbau auf und kann wie folgt parametrisiert werden.</td></tr></table>

Tabelle 28: Aufbau des ArchiveDataRequest -Elements

<table><tr><td>Elementname</td><td>Beschreibung bzgl. ArchivDataRequest</td></tr><tr><td>dss:OptionalInputs</td><td>Ist für optionale Eingabeelemente vorgesehen und kann beispielsweise Steuerelemente (requestControls) enthalten, die im Rahmen einer Profilierung der vorliegenden Spezifikation definiert werden sollen.Die vorliegende Spezifikation definiert keine solchen optionalen Eingabeelemente.</td></tr></table>

<!-- page: 36 -->

<table><tr><td>Elementname</td><td>Beschreibung bzgl. ArchivDataRequest</td></tr><tr><td>A0ID</td><td>Dieses Element enthält den Identifikator eines bestimmten Archivatdenobjektes.</td></tr><tr><td>tr:DataLocation</td><td>Das tr:DataLocation-Element kann mehrmals auftreten und bestimmt die „Lokation“ der auszulesenden diskreten Datenelemente bezüglich eines zumindest logisch im xaip:XAI P-Format gemäß [TR-ESOR-F]\( ^{18} \) vorliegenden Archivdatenobjektes.Die detaillierte Ausgestaltung der hier unterstützen Funktionalität bleibt dem Hersteller überlassen.(A3.6.1-1):Sofern der ArchiveDataRequest unterstützt wird, muss dieser die Details der an der Schnittstelle angebotenen Funktionalität dokumentieren.</td></tr><tr><td></td><td>Das DataLocation-Element spezifiziert, welche Teile eines Archivobjektes zurückgeliefert werden sollen und ist folgendermaßen definiert:Im Type-Attribut wird angegeben, welche Transformation für den Zugriff auf die gewünschten Daten angewandt werden soll, wobei die folgenden URIs vorgesehen sind:http://www.w3.org/TR/2007/REC-xpath20-20070123/ für XPath.Der zugehörige XPATH-Ausdruck ist in das XPathFilter-Element abzulegen und als Wert des DataLocation-Element zu übergeben.</td></tr></table>

Tabelle 29: Beschreibung der einzelnen Elemente des ArchiveDataRequest -Elements

$ ^{18} $ [RFC4998] muss, [RFC6283] kann unterstützt werden.

<!-- page: 37 -->

# 3.6.2 Ausgabeparameter: ArchiveDataResponse

<table><tr><td>Name</td><td>ArchiveDataResponse</td></tr><tr><td>Beschreibung</td><td>Als Antwort auf einen ArchiveDataRequest wird ein entsprechendes ArchiveDataResponse-Element zurückgeliefert, das die gewünschten Informationen enthält.</td></tr><tr><td>Details</td><td>Der Ausgabeparameter ArchiveDataResponse weist folgenden Aufbau auf und kann wie folgt parametrisiert werden.</td></tr></table>

Tabelle 30: Aufbau des ArchiveDataResponse -Elements

<table><tr><td>Elemenname</td><td>Beschreibung bzgl. ArchiveDataResponse</td></tr><tr><td>dss:Result</td><td>Enthält die Statusinformationen und die Fehler zu einer durchgeführten Aktion. Die Struktur dieses Elements ist in [eCard-1] und unten näher beschrieben. Sofern nur ein Teil der angefragten diskreten Datenobjekte zurückgeliefert werden konnte, wird dies durch den Fehlercode .../resultminor/ar1/requestOnlyPartlySuccessfulWarning_angezeigt.</td></tr><tr><td>dss:OptionalOutputs</td><td>Ist für optionale Ausgabeelemente vorgesehen und kann beispielsweise entsprechende Steuerelemente (responseControls) enthalten, die im Rahmen einer Profilierung der vorliegenden Spezifikation definiert werden sollen.</td></tr><tr><td>XAIPData</td><td>Enthält im Erfolgsfall die gewünschten Daten und die „Lokation“, aus der diese aus der im ECM-/Langzeitspeichersystem zumindest logisch existierenden XAIP- bzw. LXAIP-Struktur ausgelesen wurden. Die detaillierte Struktur dieses Elementes ist nachfolgend dargestellt und erläutert.</td></tr><tr><td></td><td>Das XAIPData-Element enthält im Erfolgsfall die gewünschtenDaten.</td></tr></table>

<!-- page: 38 -->

<table><tr><td>Elemenname</td><td>Beschreibung bzgl. ArchiveDataResponse</td></tr><tr><td>dss:Result</td><td>Gibt an, ob die Anfrage erfolgreich durchgeführt werden konnte oder nicht.Als ResultMajor sind die beiden folgenden Werte möglich:.../resultmajor#ok.../resultmajor#errorAls ResultMinor sind die folgenden Werte möglich:.../resultminor/arl/unknownLocation.../resultminor/al/common#parameterError.../resultminor/al/common#internalError</td></tr><tr><td>tr:DataLocation</td><td>Das DataLocation-Element spezifiziert, welche Teile eines Archivobjektes zurückgeliefert werden. Die detaillierte Ausgestaltung dieses Parameters ist der Seite 33 zu entnehmen.</td></tr><tr><td>Value</td><td>Enthält im Erfolgsfall die gewünschten Daten.</td></tr></table>

Tabelle 31: Beschreibung der einzelnen Elemente des ArchiveDataResponse-Elements

Zu Statusinformationen und Fehler bei ArchiveDataResponse siehe [eCard-1].

<table><tr><td>Name</td><td>Fehlercode</td></tr><tr><td>ResultMajor</td><td>/resultmajor#ok/resultmajor#error/resultmajor#warning</td></tr><tr><td>ResultMinor</td><td>/resultminor/al/common#noPermission/resultminor/al/common#internalError/resultminor/al/common#parameterError/resultminor/arl/unknownAOID/resultminor/ar/notSupported/resultminor/arl/requestOnlyPartlySuccessfulWarning</td></tr></table>

Tabelle 32: Auflistung der möglichen Statuswerte für ArchiveDataResponse-Element

## 3.7 Funktion: Verify

Mit dem Funktionseingabeparameter VerifyRequest werden XML-basierte Archivinformationspakete (XAIP), logische XAIP (XLAIP) oder ASiC-AIP-basierte Datencontainer oder binäre Daten gemäß HINWEIS 5 oder optional XML-basiertes Delta- Archivinformationspakete (Delta-(L)XAIP) und Beweisdaten (Evidence Records) sowie den darin enthaltenen oder zusätzlich übergebenen beweisrelevanten Daten (Signaturen, Siegel, Zeitstempel, Zertifikate, Sperrlisten, OCSP-Responses etc.) geprüft.

<!-- page: 39 -->

Wie in Abbildung 3 und Abbildung 4 ersichtlich, wird diese Funktion neben der hier betrachteten Schnittstelle TR-S.4 auch in TR-S.1 (vgl. Abs. 5.1) genutzt.

## 3.7.1 Eingabeparameter: VerifyRequest

<table><tr><td>Name</td><td>VerifyRequest</td></tr><tr><td>Beschreibung</td><td>Mit der Funktion VerifyRequest (vgl. Abs. 3.2.2 von [eCard-2]) werden XML-basierte Archivinformationspakete (XAIP), logische XAIP oder ASiC-AIP-basierte Datencontainer oder optional XML-basiertes Archivinformationspakete Delta-(L)XAIP), mit den darin enthaltenen beweisrelevanten Daten (Signaturen, Siegel, Zeitstempel, Zertifikate, Sperrlisten, OCSP-Responses etc.), und ebenfalls darin enthalten oder zusätzlich übergebenen Beweisdaten (Evidence Records), oder zusätzlich übergebenen beweisrelevanten Daten (Signaturen, Siegel, Zeitstempel, Zertifikate, Sperrlisten, OCSP-Responses etc.) geprüft.</td></tr><tr><td>Details</td><td>Der Eingabeparameter VerifyRequest weist folgenden Aufbau auf und kann wie folgt parametrisiert werden.</td></tr></table>

Tabelle 33: Aufbau des VerifyRequest -Elements

<!-- page: 40 -->

<table><tr><td>Elementname</td><td>Beschreibung bzgl. VerifyRequest</td></tr><tr><td>dss:OptionalInputs</td><td>Das OptionalInputs-Element kann zusätzliche Eingabeelemente enthalten.(A3.7.1-1) : Hierbei werden insbesondere die in [eCard-2] definierten Elemente und Aufrufoptionen unterstützt.Dies umfasst insbesondere die folgenden Elemente:VerifyUnderSignaturePolicy soll unterstützt werden,ReturnVerificationReport muss unterstützt werden.Es gilt im Einzelnen:VerifyUnderSignaturePolicySofern in einem dss:Document/InlineXML-Kindelement von dss:InputDocuments ein XAIP-Element in Form eines gewöhnlichen XAIP oder eines logischen XAIP gemäß [TR-ESOR-F] enthalten ist, kann mit dem Element VerifyUnderSignaturePolicy und der im DefaultPolicy/SignaturePolicyIdentifier-Element angegebenen Signature-Policy:http://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-xaip oderhttp://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-xaip/shelloderhttp://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-xaip/chaindie Prüfung und Ergänzung aller im übergebenen XAIP-bzw. LXAIP-Container bzw. ASiC-AIP enthaltenen digitalen Signaturen angefordert werden.(A3.7.1-2):Hierbei müssen alle digitalen Signaturinformationen (Signaturen, Siegel, Zeitstempel, Zertifikate, Sperrlisten, OCSP-Responses etc.) bis hin zu einer vertrauenswürdigen Wurzel oder Vertrauensanker gemäß der vom [TR-ESOR-PEPT] abgeleiteten und veröffentlichten Preservation Policy (PEP) des TR-ESOR-Produktes bzw. Bewahrungsdienstes geprüft werden.Die hierbei ermittelten Prüfinformationen (Zertifikate, Sperrlisten, OCSP-Responses) müssen nach Möglichkeit als unsignierte Attribute bzw. Properties in den entsprechenden digitalen Signaturen bzw. in den Kind-Elementen certificateValues bzw. revocationValues des credential-Elementes abgelegt werden.Wenn sowohl die Signature-Policy:http://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-xaip oderhttp://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-xaip/shell oderhttp://www.bsi.bund.de/DE/tr-esor/</td></tr></table>

<!-- page: 41 -->

<table><tr><td>Elementname</td><td>Beschreibung bzgl. VerifyRequest</td></tr><tr><td>dss:OptionalInputs</td><td>sigpolicy/verify-xaip/chainals auch das Element ReturnVerificationReport übergeben werden, dann muss der dann erzeugte Prüfbericht in das Kind-Element vr:VerificationReport des credential-Elements abgelegt werden.(A3.7.1-3) : Sofern in der credentialsSection des übergebenen XAIP-, LXAIP- oder Delta-(L)XAIP oder ASiC-AIP-Containers ein oder mehrere xaip:EvidenceRecord-Elemente gemäß [TR-ESOR-F] enthalten sind, müssen diese entsprechend geprüft werden.Die hierbei ermittelten Prüfinformationen (Zertifikate, Sperrlisten, OCSP-Responses) müssen nach Möglichkeit als unsignierte Attribute bzw. Properties in den entsprechenden digitalen Signaturen bzw. in den Kind-Elementen certificateValues bzw. revocationValues des credential-Elementes mit Bezug auf den entsprechenden Evidence Record abgelegt werden.ReturnVerificationReportDurch die Übergabe eines ReturnVerificationReport-Elementes gemäß [OASIS VR] bzw. [eCard-2] und [TR-ESOR-VR] kann ein ausführlicher Prüfbericht in Form eines VerificationReport-Elementes für die übergebenen Objekte (Signaturen, Siegel, Zeitstempel, Zertifikate, Sperrinformationen, Evidence Records, XAIP, LXAIP, ASiC-AIP mit den vorgenannten Daten) angefordert werden. Wenn nur das Element ReturnVerificationReport übergeben wird ohne Angabe der Signature-Policy, dann ist im Rahmen des VerifyResponse-Elements nur das erzeugte VerificationReport- Element zurück zu geben.</td></tr><tr><td>dss:InputDocuments</td><td>Das dss:InputDocuments-Element enthält die zur Prüfung benötigten Dokumente, sofern diese nicht bereits im unten erläuterten SignatureObject-Element enthalten sind.Außerdem kann in einem dss:Document/InlineXML-Kindelement ein XAIP-Element mit einem XAIP gemäß [TR-ESOR-F] (Abs. 3.1) oder einem LXAIP-Element gemäß [TR-ESOR-F] (Abs. 3.2) bzw. in einem dss:Document/dss:Base64Data-Kindelement ein ASiC-AIP gemäß [TR-ESOR-F] (Abs. 3.3) übergeben werden, so dass alle darin enthaltenen digitalen Signaturen in Verbindung mit der oben angegebenen Signature-Policy geprüft und ergänzt werden oder die Prüfung der darin enthaltenen Evidence Records angestoßen wird.</td></tr><tr><td>dss:SignatureObject</td><td>(A3.7.1-4) : Als Kindelement von dss:SignatureObject/Other kann auch ein xaip:EvidenceRecord-Element übergeben werden, um</td></tr></table>

<!-- page: 42 -->

<table><tr><td>Elementname</td><td>Beschreibung bzgl. VerifyRequest</td></tr><tr><td></td><td>die entsprechende Prüfung des Evidence Record anzustoßen. In diesem Fallmüssen die Attribute AOID und VersionID vorhanden sein und das zugehörige XAIP-bzw. LXAIP-muss als Kindelement von dss:InputDocuments/ dss:Document/dss:InlineXML und im Falle von ASiC-AIP-Elementmuss als Kindelement von dss:InputDocuments/dss:Document/dss:Base64Data übergeben werden.Sofern das dss:SignatureObject-Element fehlt,muss genau ein dss:InputDocuments-Element vorhanden sein, das die zu prüfenden digitalen Signaturobjekte enthält.</td></tr></table>

Tabelle 34: Beschreibung der einzelnen Elemente des VerifyRequest -Elements

# 3.7.2 Ausgabeparameter: VerifyResponse

<table><tr><td>Name</td><td colspan="2">VerifyResponse</td></tr><tr><td>Beschreibung</td><td colspan="2">Als Antwort auf einen VerifyRequest wird ein entsprechendes VerifyResponse-Element gemäß Abs. 3.2.2 von [eCard-2] zurückgeliefert.</td></tr><tr><td rowspan="2">Details</td><td colspan="2">Der Ausgabeparameter ArchiveDataResponse weist folgenden Aufbau auf und kann wie folgt parametrisiert werden.</td></tr><tr><td>Name</td><td>Beschreibung</td></tr></table>

Tabelle 35:: Aufbau des VerifyResponse-Elements

<table><tr><td>Elementname</td><td>Beschreibung bzgl. VerifyResponse</td></tr><tr><td>dss:Result</td><td>Enthält die Statusinformationen und die Fehler zu einer durchgeführten Aktion. Die Struktur dieses Elements und die möglichen Fehlercodes sind in Abs. 4.1.2 von [eCard-1] und Abs. 3.2.2 von [eCard-2] beschrieben.</td></tr></table>

<!-- page: 43 -->

<table><tr><td>Elementname</td><td>Beschreibung bzgl. VerifyResponse</td></tr><tr><td>dss:OptionalOutputs</td><td>Sofern ein VerificationReport angefordert wurde oder ein Fehler aufgetreten ist, enthält dieses Element den Prüfbericht in Form eines VerificationReport-Elementes oder das um diese Prüfinformationen ergänzte Archivdatenobjekt in Form eines xaip:XAIP-Elements.Die grundsätzliche Struktur des Prüfberichtes ist in [OASIS-VR] näher beschrieben. In [TR-ESOR-VR] finden sich entsprechende Korrekturen für den EvidenceRecordReport sowie die Beschreibung des XAIPReport.Details zur Ablage dieser Prüfinformationen im XAIP- bzw. LXAIP-Container finden sich in [TR-ESOR-F].</td></tr></table>

Tabelle 36: Beschreibung der einzelnen Elemente des VerifyRequest -Elements

# 3.8 Funktion: RetrieveInfo

Mit dem Aufruf der Funktion RetrieveInfo ist es möglich, die in Form eines Profils verfasste Beschreibung der Fähigkeiten des Bewahrungsproduktes bzw. -dienstes zu erfragen. Da es im Laufe der Zeit dazu kommen kann, dass ein Bewahrungsdienst bzw. -produkt mehrere solcher Profile unterstützt, ist es mit Hilfe entsprechenden Parametrisierung der Funktionseingabe (RetrieveInfoRequest) möglich, nach gewünschten Profilen zu filtern. Die durch das Bewahrungsprodukt bzw. den Bewahrungsdienst ermittelten Ergebnisse werden mit Hilfe des Ausgabeparameters RetrieveInfoResponse zurückgeliefert.

Wie in Abbildung 3 und Abbildung 4 ersichtlich, wird diese Funktion ausschließlich an der hier betrachteten Schnittstelle TR-S.4 angeboten.

## 3.8.1 Eingabeparameter: RetrieveInfoRequest

<table><tr><td>Name</td><td>RetrieveInfoRequest</td></tr><tr><td>Beschreibung</td><td>Mit dem Eingabeparameter RetrieveInfoRequest wird beim Aufruf der Funktion RetrieveInfo vorgegeben, nach welchen Profilen eines Bewahrungsprodukts bzw. -dienstes gesucht wird.</td></tr><tr><td>Details</td><td>Der Eingabeparameter RetrieveInfoRequest weist folgenden Aufbau auf und kann wie folgt parametrisiert werden.</td></tr></table>

Tabelle 37: Aufbau des RetrieveInfoRequest -Elements

<table><tr><td>Elementname</td><td>Beschreibung bzgl. RetrieveInfoRequest</td></tr><tr><td>dss:OptionalInputs</td><td>Es werden standardmäßig keine optionalen Eingabeelemente</td></tr></table>

<!-- page: 44 -->

<table><tr><td>Elementname</td><td>Beschreibung bzgl. RetrieveInfoRequest</td></tr><tr><td></td><td>unterstützt.</td></tr><tr><td>tr:ProfileIdentifier</td><td>Mit Hilfe dieses Parameterskannein durch die Eingabe einer URI (gem. [RFC3986]) spezifizierte Profile gezielt angefragt werden.Gegenwärtig werden durch diese TR-ESOR-Spezifikation V1.3 folgende URIs unterstützt:http://www.bsi.bund.de/tr-esor/V1.3.0/profile/S.4/V1.0oderhttp://www.bsi.bund.de/tr-esor/V1.3.0/profile/preservation-api/v1.1.2-Verweis auf die aktuelle TR-ESOR-S.512-Schnittstelle</td></tr><tr><td>tr:Status</td><td>Mit Hilfe dieses Parameterskannzwischen:aktiven (Wert: active),nicht aktiven (Wert: inactive) oderbeiden (Wert: all)Profilen bei der Suche unterschieden werden (vgl. Kap. 5.4.8 [ETSI TS 119 512]).Sollte dieser Parameter ungesetzt bleiben, so gilt die Standardbelegung: active.</td></tr></table>

Tabelle 38: Beschreibung der einzelnen Elemente des RetrieveInfoRequest -Elements

# 3.8.2 Ausgabeparameter: RetrieveInfoResponse

<table><tr><td>Name</td><td>RetrieveInfoResponse</td></tr><tr><td>Beschreibung</td><td>Als Antwort auf RetrieveInfoRequest wird ein RetrieveInfoResponse-Element zurückgeliefert, das die ermittelten Profile des Bewahrungsproduktes bzw. -dienstes beinhaltet.</td></tr><tr><td>Details</td><td>Der Ausgabeparameter RetrieveInfoResponse weist folgenden Aufbau auf und kann wie folgt parametrisiert werden.</td></tr></table>

Tabelle 39: Aufbau des RetrieveInfoResponse -Elements

<table><tr><td>Elementname</td><td>Beschreibung bzgl. RetrieveInfoResponse</td></tr><tr><td>dss:Result</td><td>Das Element enthält die Statusinformationen und die Fehler zu einer</td></tr></table>

<!-- page: 45 -->

<table><tr><td>Elementname</td><td>Beschreibung bzgl. RetrieveInfoResponse</td></tr><tr><td></td><td>durchgeführten Aktion. Die Struktur dieses Elements ist in [eCard-1] und unten näher beschrieben.</td></tr><tr><td>dss:OptionalOutputs</td><td>Es werden standardmäßig keine optionalen Ausgabeelemente unterstützt.</td></tr><tr><td>pres:Profile</td><td>Eine Liste der ermittelten Profile, die entsprechend der Parametrisierung der Eingabe ermittelt wurden. Die Liste kann auch u.U. leer sein.Die Inhalte der Profile entsprechend der Spezifikation des Elements pres:Profile in [ETSI TS 119 512], Kap. 5.4.7.</td></tr></table>

Tabelle 40: Beschreibung der einzelnen Elemente des RetrieveInfoResponse-Elements

Statusinformationen und Fehler beim Aufruf der Funktion RetrieveInfo sind zu finden in ([eCard-1] Abs. 4.1 und Abs. 4.2).

<table><tr><td>Elementname</td><td>Fehlercode</td></tr><tr><td>dss:ResultMajor</td><td>/resultmajor#ok/resultmajor#error</td></tr><tr><td>dss:ResultMinor</td><td>/resultminor/al/common#noPermission/resultminor/al/common#internalError/resultminor/al/common#parameterError/resultminor/ar1/notSupported\( ^{19} \)</td></tr></table>

Tabelle 41: Auflistung der möglichen Statuswerte für RetrieveInfoResponse -Element

# 3.9 Funktion: ArchiveTrace

Die Funktion ArchiveTrace erlaubt es, eine Dokumentation der bei der Verarbeitung eines Archivdatenobjekts innerhalb des Bewahrungsproduktes bzw. -diensst ausgeführten Schritte abzurufen. Diese Dokumentation kann beispielweise im Zuge eines Audits verwendet werden.

## 3.9.1 Eingabeparameter: ArchiveTraceRequest

<table><tr><td>Name</td><td>ArchiveTraceRequest</td></tr><tr><td>Beschreibung</td><td>Mit dem Eingabeparameter ArchiveTraceRequest wird beim Aufruf der Funktion ArchiveTrace vorgegeben, nach welcher Verarbeitungsdokumentation (z.B. Logdateien) für welches Archivdatenobjekt eines Bewahrungsproduktes bzw. -dienstes gesucht wird.</td></tr><tr><td>Details</td><td>Der Eingabeparameter ArchiveTraceRequest weist folgenden Aufbau auf und kann wie folgt parametrisiert werden.</td></tr></table>

$ ^{19} $ [RFC4998] muss, [RFC6283] kann unterstützt werden.

<!-- page: 46 -->

<table><tr><td>Name</td><td>ArchiveTraceRequest</td></tr><tr><td></td><td></td></tr></table>

Tabelle 42: Aufbau des ArchiveTraceRequest-Elements

<table><tr><td>Elementname</td><td>Beschreibung</td></tr><tr><td>dss:OptionalInputs</td><td>Es werden standardmäßig keine optionalen Eingabeelemente unterstützt.</td></tr><tr><td>tr:AOID</td><td>Mit Hilfe dieses Parameters muss das Archivdatenobjekt, dessen Verarbeitungsdokumentation ermittelt werden soll, referenziert werden.</td></tr></table>

Tabelle 43: Beschreibung der einzelnen Elemente des ArchiveTraceRequest-Elements

# 3.9.2 Ausgabeparameter: ArchiveTraceResponse

<table><tr><td>Name</td><td>ArchiveTraceResponse</td></tr><tr><td>Beschreibung</td><td>Als Antwort auf den Eingabeparameter ArchiveTraceRequest wird ein ArchiveTraceResponse-Element zurückgeliefert, das die angeforderte Verarbeitungsdokumentation des gewünschten Archivdatenobjekts beinhaltet.</td></tr><tr><td>Details</td><td>Der Ausgabeparameter ArchiveTraceResponse weist folgenden Aufbau auf und kann wie folgt parametrisiert werden.</td></tr></table>

Tabelle 44: Aufbau des ArchiveTraceResponse -Elements

<!-- page: 47 -->

<table><tr><td>Elementname</td><td>Beschreibung bzgl. ArchiveTraceResponse</td></tr><tr><td>dss:Result</td><td>Das Element enthält die Statusinformationen und die Fehler zu einer durchgeführten Aktion. Die Struktur dieses Elements ist in [eCard-1] und unten näher beschrieben.</td></tr><tr><td>dss:OptionalOutputs</td><td>Es werden standardmäßigkeineoptionalen Ausgabeelemente unterstützt.</td></tr><tr><td>pres:Trace</td><td>Die Rückgabe der Funktionmussdas pres:Trace-Element enthalten.Im Erfolgsfallmussdieses Element zumindest ein Unterelement pres:Event beinhalten. Die genaue Ausgestaltung des pre:Event-Elements ist dem Kap. 5.4.10 in [ETSI TS 119 512] zu entnehmen.In einem Fehlerfall kann das pres:Trace-Element leer sein.</td></tr></table>

Tabelle 45: Beschreibung der einzelnen Elemente des ArchiveTraceResponse -Elements

Statusinformationen und Fehler beim Aufruf der Funktion ArchiveTrace sind zu finden in ( [eCard-1] Abs. 4.1 und Abs. 4.2).

<table><tr><td>Elementname</td><td>Fehlercode</td></tr><tr><td>dss:ResultMajor</td><td>/resultmajor#ok/resultmajor#error</td></tr><tr><td>dss:ResultMinor</td><td>/resultminor/al/common#noPermission/resultminor/al/common#internalError/resultminor/al/common#parameterError/resultminor/arl/notSupported20/resultminor/arl/unknownAOID</td></tr></table>

Tabelle 46: Auflistung der möglichen Statuswerte für ArchiveTraceResponse -Element

$ ^{20} $ Im ResultMessage-Element sollen nähere Informationen darüber zurückgeliefert werden, welche angeforderte Funktionalität nicht unterstützt wird.

<!-- page: 48 -->

# 4. Funktionen der Preservation-API gemäß ETSI TS 119 512 in der Profilierung [TR-ESOR-TRANS]

Neben der in Abs. 3 spezifizierten TR-ESOR-S.4 Schnittstelle steht mit der „Preservation-API“ aus [ETSI TS 119 512] in der Profilierung [TR-ESOR-TRANS] eine funktional weitgehend äquivalente, international standardisierte Alternative zur Verfügung, die zusätzlich oder anstatt der TR-ESOR-S.4-Schnittstelle als Eingangsschnittstelle zur TR-ESOR-Middleware genutzt werden kann.

(A4.0-1) Für den Einsatz der „Preservation-API“ gemäß [ETSI TS 119 512] in der Profilierung [TR-ESOR-TRANS] im Rahmen der vorliegenden Technischen Richtlinie müssen die folgenden Mindestanforderungen unterstützt werden:

- RetrieveInfo gemäß Abs. 3.1 von [TR-ESOR-TRANS] muss unterstützt werden. Hierbei muss zumindest ein Bewahrungsprofil unterstützt werden, welches das Bewahrungsschema http://uri.etsi.org/19512/scheme/pds+pgd+aug+wst+ers gemäß Annex F.1 von [ETSI TS 119 512] umsetzt.

- PreservePO gemäß Abs. 3.2 von [TR-ESOR-TRANS] muss unterstützt werden, wobei zumindest eines der in [TR-ESOR-F] definierten Archivdatenobjekt-Formate (XAIP, LXAIP oder ASiC-AIP) unterstützt werden muss.

- RetrievePO gemäß Abs. 3.4 von [TR-ESOR-TRANS] muss unterstützt werden, wobei zumindest eines der in [TR-ESOR-F] definierten Archivdatenobjekt-Formate (XAIP, LXAIP oder ASiC-AIP) sowie Evidence Records gemäß [RFC4998] bzw. gemäß [RFC4998] in der Profilierung gemäß [TR-ESOR-ERS] unterstützt werden müssen.

- DeletePO gemäß Abs. 3.5 von [TR-ESOR-TRANS] muss unterstützt werden.

- UpdatePOC gemäß Abs. 3.3 von [TR-ESOR-TRANS] muss unterstützt werden.

- RetrieveTrace gemäß Abs. 5.3.7 von [ETSI TS 119 512] kann unterstützt werden.

- ValidateEvidence gemäß Abs. 3.6 von [TR-ESOR-TRANS] muss unterstützt werden. Sofern diese Operation unterstützt wird, muss zumindest die Validierung von Evidence Records gemäß [RFC4998] oder gemäß [RFC4998] in der Profilierung gemäß [TR-ESOR-ERS], Basic-ERS-Profile und die Validierung der in [TR-ESOR-F] definierten Archivdatenobjekt-Formate (XAIP, LXAIP oder ASiC-AIP) unterstützt werden. Darüber hinaus kann die Validierung von Evidence Records gemäß [RFC6283] unterstützt werden.

- Search gemäß Abs. 3.7 von [TR-ESOR-TRANS] kann unterstützt werden.

(A4.0-2) Die Belegung der Eingabe- und Ausgabe-Parameter der unterstützten Funktionen im Rahmen des „Preservation-APIs“ muss gemäß dem TR-ESOR-Anlage [TR-ESOR-TRANS] erfolgen, der eine geeignet profilierte Ausprägung der Preservation-API gemäß [ETSI TS 119 512] spezifiziert, die auf die TR-S.4-Schnittstelle gemäß [TR-ESOR-E] abgebildet werden kann.

(A4.0-3) Für den Einsatz der „Preservation-API“ gemäß [ETSI TS 119 512] in der Profilierung [TR-ESOR-TRANS] im Rahmen der vorliegenden Technischen Richtlinie müssen die folgenden Basistypen für „Request“ und „Response“ unterstützt werden:

- Falls das OptionalInputs Element vorhanden ist, dann muss es eine Sub-Komponente, wie definiert in ([OASIS DSS-X], Kapitel 4.1.8), enthalten.

- Falls das OptionalOutputs Element vorhanden ist, dann muss es eine Sub-Komponente, wie definiert in ([OASIS DSS-X], Kapitel 4.1.9), enthalten.

## 4.1 Vergleich der TR-S.512- mit der TR-S.4-Schnittstelle

Hierbei entspricht die Preservation-API gemäß [ETSI TS 119 512] in der Profilierung [TR-ESOR-TRANS] – TR-S.512 – der Eingangsschnittstelle TR-S.4 zur TR-ESOR-Middleware [TR-ESOR-E], wie in der folgenden Tabelle dargestellt.

<!-- page: 49 -->

Tabelle 47: Vergleich ETSI TS 119 512 (prof. [TR-ESOR-TRANS]) Preservation-API mit TR-ESOR-S.4-Schnittstelle

<table><tr><td>ETSI TS 119 512 (prof. [TR-ESOR-TRANS])</td><td>Verbindlichkeitsgrad</td><td>TR-ESOR V1.3 ff</td><td>Verbindlichkeitsgrad</td></tr><tr><td>PreservePO</td><td>verpflichtend</td><td>ArchiveSubmission</td><td>verpflichtend</td></tr><tr><td>DeletePO</td><td>verpflichtend</td><td>ArchiveDeletion</td><td>verpflichtend</td></tr><tr><td>RetrievePO</td><td>verpflichtend</td><td>ArchiveEvidence</td><td>verpflichtend</td></tr><tr><td>RetrievePO</td><td>verpflichtend</td><td>ArchiveRetrieval</td><td>verpflichtend</td></tr><tr><td>UpdatePOC</td><td>verpflichtend</td><td>ArchiveUpdate</td><td>verpflichtend</td></tr><tr><td>ValidateEvidence</td><td>verpflichtend</td><td>Verify</td><td>verpflichtend</td></tr><tr><td>RetrieveInfo</td><td>verpflichtend</td><td>RetrieveInfo</td><td>verpflichtend</td></tr><tr><td>RetrieveTrace</td><td>optional</td><td>ArchiveTrace</td><td>optional</td></tr><tr><td>Search</td><td>optional</td><td>ArchiveData</td><td>optional</td></tr></table>

<!-- page: 50 -->

# 5. Funktionen der internen Schnittstellen

In diesem Abschnitt werden die internen Schnittstellen der Referenzarchitektur TR-S.1 bis TR-S.3 und TR-S.5 bis TR-S.6 (vgl. Abbildung 3 und Abbildung 4) erläutert:

• TR-S.1 (ArchiSafe-Modul – Krypto-Modul) (siehe Abs. 5.1)

• TR-S.2 (ArchiSig-Modul – ECM-/Langzeitspeichersystem) (siehe Abs. 0)

• TR-S.3 (ArchiSig-Modul – Krypto-Modul) (siehe Abs. 5.3)

• TR-S.5 (ArchiSafe-Modul – ECM-/Langzeitspeichersystem) (siehe Abs. 0)

• TR-S.6 (ArchiSafe-Modul – ArchiSig-Modul) (siehe Abs.5.5.

## 5.1 TR-S.1 (ArchiSafe-Modul – Krypto-Modul)

Dieser Abschnitt beschreibt, wie die Abbildung 3 und Abbildung 4 dargestellte Schnittstelle TR-S.1 auf Basis des eCard-API-Frameworks (vgl. [TR-03112]) umgesetzt werden kann.

Diese Schnittstelle TR-S.1 umfasst zwei wesentliche Funktionen:

- Prüfung von digitalen Signaturen, beweisrelevanten Daten, Beweisdaten und Archivdatenobjekten (Funktion VerifyRequest)

• Anforderung von digitalen Signaturen (optional) (Funktion SignRequest)

### 5.1.1 Prüfung von digitalen Signaturen, beweisrelevanten Daten, Beweisdaten und Archivdatenobjekten

Für die Prüfung von digitalen Signaturen, beweisrelevanten Daten (Zertifikaten, Zertifikatstatusinformationen, Zeitstempeln, etc.), Beweisdaten (Evidence Records) und Archivdatenobjekten (XAIPs bzw. LXAIPs bzw. ASiC-AIP) ist in [OASIS-DSS] und [eCard-2] der Funktionsaufruf VerifyRequest und die zugehörige Antwort VerifyResponse definiert. Entsprechende Korrekturen und Ergänzungen sind darüber hinaus in [TR-ESOR-VR] bzw. in Abs. 0 erläutert.

(A5.1.1-1) Die Durchführung der eigentlichen Prüffunktion von beweisrelevanten Daten sowie Beweisdaten muss im Krypto-Modul (siehe Anlage [TR-ESOR-M.2]) als Komponente der TR-ESOR-Middleware oder in einem vom Krypto-Modul aufgerufenen, (qualifizierten) Vertrauensdienst erfolgen. Die für die Prüfung notwendiger Prüfinformationen (z. B. OCSP-Antworten oder Sperrlisten) müssen von den Vertrauensdiensteanbietern abgerufen werden.

## 5.1.2 Anforderung einer digitalen Signatur

Für die Anforderung einer digitalen Signatur ist in [OASIS-DSS] und [eCard-2] die Anfrage SignRequest und die zugehörige Antwort SignResponse definiert.

### 5.1.2.1 SignRequest (Anforderung einer digitalen Signatur)

Ein SignRequest im Kontext der Schnittstelle S.1 übergibt ein Archivdatenobjekt (XAIP- bzw. LXAIP- bzw. ASiC-AIP-Dokument) an das Krypto-Modul zur Anforderung einer digitalen Signatur.

<!-- page: 51 -->

<table><tr><td>Name</td><td>SignRequest</td></tr><tr><td>Beschreibung</td><td>(A5.1.2-1) Mit dem Funktionseingabeparameter SignRequest aus [eCard-2] kann für das übergebene Archivdatenobjekt eine digitale Signatur von einem (qualifizierten) Vertrauensdiensteanbieter gemäß [eIDAS-VO], Artikel 3 Nr. 19 bzw. Nr. 20 angefordert werden.</td></tr><tr><td>Details</td><td>Der Eingabeparameter SignRequest weist folgenden Aufbau auf und kann wie folgt parametrisiert werden.</td></tr></table>

Tabelle 48: Aufbau des SignRequest -Elements

<table><tr><td>Elementname</td><td>Beschreibung bzgl. SignRequest</td></tr><tr><td>dss:OptionalInputs</td><td>Kann eines oder mehrere der in [eCard-2] definierten optionalen Eingabeelemente enthalten.</td></tr><tr><td>dss:InputDocuments</td><td>Enthält die zu signierenden Dokumente oder Datenstrukturen. Weitere Informationen hierzu finden sich in [OASIS-DSS] und [eCard-2].</td></tr></table>

Tabelle 49: Beschreibung der einzelnen Elemente des SignRequest -Elements

5.1.2.2 SignResponse

<table><tr><td>Name</td><td>SignResponse</td></tr><tr><td>Beschreibung</td><td>Als Antwort auf einen SignRequest wird vom Krypto-Modul ein entsprechendes SignResponse-Element gemäß Abs. 3.2.1 von [eCard-2] zurückgeliefert.</td></tr><tr><td>Details</td><td>Der Ausgabeparameter SignResponse weist folgenden Aufbau auf und kann wie folgt parametrisiert werden.</td></tr></table>

Tabelle 50: Aufbau des SignResponse -Elements

<!-- page: 52 -->

<table><tr><td>Elementname</td><td>Beschreibung bzgl. SignResponse</td></tr><tr><td>dss:Result</td><td>Dieses Element enthält die Statusinformationen und die Fehler zu einer durchgeführten Aktion. Die Struktur dieses Elements und die möglichen Fehlercodes sind in Abs. 4.1.2 von [eCard-1] und in Abs. 3.2.1 von [eCard-2] beschrieben.</td></tr><tr><td>dss:OptionalOutputs</td><td>Kann ein DocumentwithSignature-Element enthalten, in denen z.B. ein XAIP-Element mit der eingebetteten digitalen Signatur enthalten ist. Details finden sich in Abs. 3.2.1 von [eCard-2].</td></tr><tr><td>dss:SignatureObject</td><td>Kann eine erzeugte digitale Signatur in Form eines dss:SignatureObject-Elementes enthalten. Details finden sich in Abs. 3.2.1 von [eCard-2]. Sofern die erstellte digitale Signatur bereits im oben genannten DocumentwithSignature-Element vorhanden ist, wird kein dss:SignatureObject-Element zurückgeliefert.</td></tr></table>

Tabelle 51: Auflistung der möglichen Statuswerte für SignResponse -Element

# 5.2 TR-S.2 (ArchiSig-Modul – ECM-/Langzeitspeichersystem)

Dieser Abschnitt beschreibt in den folgenden Unterkapiteln, wie die in Abbildung 3 und Abbildung 4 dargestellte Schnittstelle TR-S.2 auf Basis der auch dem eCard-API-Frameworks (vgl. [TR-03112] zu Grunde liegenden Basistypen aus [OASIS-DSS] umgesetzt werden kann.

Diese Schnittstelle umfasst drei wesentliche Funktionen:

- Speichern eines Archivdatenobjektes (Funktion ArchiveSubmission)

- Ergänzen einer neuen Version eines Archivdatenobjektes (Funktion ArchiveUpdate)

Auslesen eines Archivdatenobjektes (Funktion ArchiveRetrieval).

(A5.2-1) Neben der Umsetzung der Funktion „Speichern eines Archivdatenobjektes“ (ArchiveSubmission) auf Basis der, auch dem eCard-API-Frameworks [TR-03112] zu Grunde liegenden, Basistypen aus [OASIS-DSS] kann diese Funktion auch als „Upload-Request“ beliebig anders technisch umgesetzt werden, um den Upload von Datenobjekten im Rahmen eines logischen XAIP (LXAIP) gemäß [TR-ESOR-F], Abs. 3.2 technisch performant zu ermöglichen. Dabei müssen die Anforderungen gemäß [TR-ESOR], Abs. 7, insbesondere Abs. 7.2 und Abs. 7.4.4 erfüllt werden.

(A5.2-2) Laut [ETSI TS 119 511] muss die folgende Anforderung erfüllt sein: „OVR-7.8-02 [WST] The preservation service shall be integrated in the IT environment implemented in such a way that all storage access by the preservation client changing the content of the storage shall only be done by the preservation service“. Daher ist es erforderlich, dass die eigentliche „Upload-Komponente“ ein (eigenständiges) Modul der TR-ESOR-Middleware darstellen muss und logisch als Teil des TR-ESOR-Systems zu betrachten sein muss.

## 5.2.1 Speichern eines Archivdatenobjektes

Für das Speichern eines Archivdatenobjektes ist in Abbildung 3 und Abbildung 4 die Anfrage ArchiveSubmissionRequest und die zugehörige Antwort ArchiveSubmissionResponse gemäß Abs. 3.1 vorgesehen.

<!-- page: 53 -->

# 5.2.2 Ergänzen einer neuen Version eines Archivdatenobjektes

Für das Ergänzen einer neuen Version eines Archivdatenobjektes ist in Abbildung 3 und Abbildung 4 die Anfrage ArchiveUpdateRequest und die zugehörige Antwort ArchiveUpdateResponse gemäß Abs.3.2 vorgesehen.

# 5.2.3 Auslesen von Archivdatenobjekten

Für das Auslesen von Archivdatenobjekten ist in Abbildung 3 und Abbildung 4 die Anfrage ArchiveRetrievalRequest und ArchiveRetrievalResponse gemäß Abs. 3.3 vorgesehen.

# 5.3 TR-S.3 (ArchiSig-Modul – Krypto-Modul)

Dieser Abschnitt beschreibt, wie die in Abbildung 3 und Abbildung 4 dargestellte Schnittstelle TR-S.3 auf Basis des eCard-API-Frameworks [TR-03112] umgesetzt werden kann.

Die Schnittstelle TR-S.3 umfasst drei wesentliche Funktionen:

• Anfordern eines (qualifizierten) Zeitstempels (Funktion SignRequest)

- Prüfen eines (qualifizierten) Zeitstempels (Funktion VerifyRequest)

• Berechnung eines Hashwertes (Funktion HashSet)

## 5.3.1 Anfordern eines (qualifizierten) Zeitstempels

Zum Anfordern eines (qualifizierten) Zeitstempels kann eine geeignet profilierte Anfrage SignRequest mit entsprechender Antwort SignResponse gemäß [OASIS-DSS] bzw. [eCard-2] genutzt werden.

(A5.3.1-1) Der qualifizierte Zeitstempel muss von einem qualifizierten Vertrauensdiensteanbieter gemäß [eIDAS-VO], Artikel 3 Nr. 20 durch das Krypto-Modul (siehe Anlage [TR-ESOR-M.2]) als eine Komponente der Middleware angefordert werden.

### 5.3.1.1 SignRequest für das Anfordern eines Zeitstempels

<table><tr><td>Name</td><td>SignRequest</td></tr><tr><td>Beschreibung</td><td>Ein SignRequest im Kontext der Schnittstelle S.3 übergibt einen Hashwert, zu dem ein (qualifizierter) Zeitstempel erstellt werden soll, an das Krypto-Modul.</td></tr><tr><td>Details</td><td>Der Eingabeparameter SignRequest weist folgenden Aufbau auf und kann wie folgt parametrisiert werden.</td></tr></table>

Tabelle 52: Aufbau des SignRequest -Elements

<table><tr><td>Elementname</td><td>Beschreibung bzgl. SignRequest</td></tr><tr><td>dss:OptionalInputs</td><td>Enthält genau ein Element SignatureType mit der URI urn:ietf:rfc:3161, durch die klargestellt wird, dass ein Zeitstempel gemäß [RFC3161] erzeugt werden soll.</td></tr></table>

<!-- page: 54 -->

<table><tr><td>Elementname</td><td>Beschreibung bzgl. SignRequest</td></tr><tr><td>dss:InputDocuments</td><td>(A5.3.1-2) Während das Element dss:InputDocuments in [OASIS-DSS] und [eCard-2] optional ist, muss es hier vorhanden sein und genau ein dss:Document-Element in der DocumentHash-Ausprägung enthalten. Dieses Element enthält den Hashwert, aus dem ein (qualifizierter) Zeitstempel erzeugt werden soll.</td></tr></table>

Tabelle 53: Beschreibung der einzelnen Elemente des SignRequest -Elements

5.3.1.2 SignResponse mit Zeitstempel

<table><tr><td>Name</td><td>SignResponse</td></tr><tr><td>Beschreibung</td><td>Als Antwort auf einen SignRequest wird vom Krypto-Modul ein entsprechendes SignResponse-Element gemäß Abs. 3.2.1 von [eCard-2] zurückgeliefert. Im Kontext der Schnittstelle S.3 wird hier ein (qualifizierter) Zeitstempel zurückgeliefert.</td></tr><tr><td>Details</td><td>Der Ausgabeparameter SignResponse weist folgenden Aufbau auf und kann wie folgt parametrisiert werden.</td></tr></table>

Tabelle 54: Aufbau des SignResponse -Elements mit Zeitstempel

<table><tr><td>Elementname</td><td>Beschreibung bzgl. SignResponse -Elements mit Zeitstempel</td></tr><tr><td>dss:Result</td><td>Enthält die Statusinformationen und die Fehler zu einer durchgeführten Aktion. Die Struktur dieses Elements und die möglichen Fehlercodes sind in Abs. 4.1.2 von [eCard-1] und in Abs. 3.2.1 von [eCard-2] beschrieben.</td></tr><tr><td>dss:OptionalOutputs</td><td>Das optionale Element dss:OptionalOutputs ist nicht vorhanden.</td></tr><tr><td>dss:SignatureObject</td><td>Enthält - sofern kein Fehler aufgetreten ist - genau ein dss:SignatureObject-Element, das ein dss:Timestamp-Element enthält, in dem der Zeitstempel in Form eines RFC3161TimeStampToken-Elementes enthalten ist.</td></tr></table>

Tabelle 55: Beschreibung der einzelnen Elemente des SignResponse -Elements mit Zeitstempel

<!-- page: 55 -->

# 5.3.2 Prüfen eines (qualifizierten) Zeitstempels

Zum Prüfen eines (qualifizierten) Zeitstempels ist in TR-S.3 (vgl. Abbildung 3 und Abbildung 4) die Anfrage VerifyRequest und die Antwort VerifyResponse gemäß [OASIS-DSS] und [eCard-2] vorgesehen.

(A5.3.2-1) Die Durchführung der eigentlichen Prüffunktion eines (qualifizierten Zeitstempels) muss im Krypto-Modul (siehe Anlage [TR-ESOR-M.2]) als Komponente der TR-ESOR-Middleware oder in einem, vom Krypto-Modul aufgerufen, externen Validierungsdienst eines (qualifizierten) Vertrauensdiensteanbieters erfolgen. Die für die Prüfung notwendigen Prüfinformationen (z. B. OCSP-Antworten oder Sperrlisten) müssen von den (qualifizierten) Vertrauensdiensteanbietern abgerufen werden.

## 5.3.2.1 VerifyRequest

<table><tr><td>Name</td><td>VerifyRequest</td></tr><tr><td>Beschreibung</td><td>Ein VerifyRequest im Kontext der Schnittstelle S.3 übergibt einen (qualifizierten) Zeitstempel an das Krypto-Modul zur Verifikation der darin enthaltenen digitalen Signatur. Außerdem werden die für die Prüfung genutzten Zertifikate und Sperrinformationen in den zurück gelieferten Zeitstempel eingefügt. Entsprechende Empfehlungen für die Ablage dieser Informationen finden sich in [TR-ESOR-F].</td></tr><tr><td>Details</td><td>Der Eingabeparameter VerifyRequest weist folgenden Aufbau auf und kann wie folgt parametrisiert werden.</td></tr></table>

Tabelle 56: Aufbau des VerifyRequest -Elements mit Zeitstempel

<!-- page: 56 -->

<table><tr><td>Elementname</td><td>Beschreibung bzgl. VerifyRequest -Elements mit Zeitstempel</td></tr><tr><td>dss:OptionalInputs</td><td>Kann optionale Eingabeelemente enthalten.(A5.3.2-2) Gemäß der vorliegenden Spezifikation muss das optionale Eingabeelement ReturnUpdatedSignature aus Abs. 4.5.8 von [OASIS-DSS] unterstützt werden, bei dem mit dem Type-Attribut:http://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-timestamphttp://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-timestamp/shell oderhttp://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-timestamp/chainklargestellt wird, dass:1) alle bei der Prüfung verwendeten Zertifikate und Sperrinformationen und Prüfinformationen, wie in [TR-ESOR-F] spezifiziert, in den Zeitstempel eingefügt werdenmüssen.2) alle digitalen Signaturinformationen (Signaturen, Siegel, Zeitstempel, Zertifikate, Sperrilisten, OCSP-Responses etc.) bis hin zu einer vertrauenswürdigen Wurzel bzw. Vertrauensanker gemäß der vom [TR-ESOR-PEPT] abgeleiteten und veröffentlichten Preservation Policy (PEP) des TR-ESOR-Produktes bzw. Bewahrungsdienstes geprüft werdenmüssen.(A5.3.2-3) Darüber hinaussoll das optionale Eingabeelement ReturnVerificationReport unterstützt werden, sodass für den entsprechenden Zeitstempel ein Prüfbericht gemäß [OASIS-VR] zurückgeliefert werden kann.</td></tr><tr><td>dss:InputDocuments</td><td>Das optionale Element dss:InputDocumentssollnichtvorhandensein und wird ignoriert.</td></tr><tr><td>dss:SignatureObject</td><td>Es ist genau ein dss:SignatureObject-Element in der dss:TimeStamp/RFC3161TimeStampToken Ausprägung vorhanden, das den zu prüfenden Zeitstempel enthält.</td></tr></table>

Tabelle 57: Beschreibung der einzelnen Elemente des VerifyRequest - Elements mit Zeitstempel

<!-- page: 57 -->

# 5.3.2.2 VerifyResponse

<table><tr><td>Name</td><td>VerifyResponse</td></tr><tr><td>Beschreibung</td><td>Als Antwort auf einen VerifyRequest wird vom Krypto-Modul ein entsprechendes VerifyResponse-Element gemäß Abs. 3.2.2 von [eCard-2] zurückgeliefert.</td></tr><tr><td>Details</td><td>Der Ausgabeparameter VerifyResponse weist folgenden Aufbau auf und kann wie folgt parametrisiert werden.</td></tr></table>

Tabelle 58: Aufbau des VerifyResponse -Elements

<table><tr><td>Elementname</td><td>Beschreibung bzgl. VerifyResponse</td></tr><tr><td>dss:Result</td><td>Enthält die Statusinformationen und die Fehler zu einer durchgeführten Aktion. Die Struktur dieses Elements und die möglichen Fehlercodes sind in Abs. 4.1.2 von [eCard-1] und in Abs. 3.2.2 von [eCard-2] beschrieben.</td></tr><tr><td>dss:OptionalOutputs</td><td>Sofern nicht ein Fehler aufgetreten ist, muss ein UpdatedSignature-Element vorhanden sein, das ein dss:SignatureObject-Element in der dss:TimeStamp/RFC3161TimeStampToken-Ausprägung enthält, in dem sich der um die bei der Prüfung genutzten Zertifikate und Sperrinformationen ergänzte Zeitstempel befindet.Darüber hinaus kann ein VerificationReport-Element gemäß [OASIS VR] vorhanden sein, das im IndividualReport/Details-Element ein IndividualTimeStampReport-Element enthält.</td></tr></table>

Tabelle 59: Beschreibung der einzelnen Elemente des VerifyResponse -Elements

# 5.3.3 Berechnung eines Hashwertes

Zur Berechnung eines Hashwertes ist in TR-S.3 (vgl. Abbildung 3 und Abbildung 4) die Anfrage HashRequest und die Antwort HashResponse aus [eCard-4] in Verbindung mit dem Generic Cryptography-Protokoll aus [eCard-7] vorgesehen.

<!-- page: 58 -->

# 5.3.3.1 HashRequest

<table><tr><td>Name</td><td>HashRequest</td></tr><tr><td>Beschreibung</td><td>Bei einem Hash-Aufruf im Kontext der Schnittstelle TR-S.3 wird für die übergebenen Daten ein Hashwert berechnet.</td></tr><tr><td>Details</td><td>Der Eingabeparameter HashRequest weist folgenden Aufbau auf und kann wie folgt parametrisiert werden.</td></tr></table>

Tabelle 60: Aufbau des HashRequest -Elements

<table><tr><td>Elementname</td><td>Beschreibung bzgl. HashRequest</td></tr><tr><td>ConnectionHandle</td><td>Das ConnectionHandle-Element (vgl. [eCard-4], Abs. 3.1.3) gibt bei Bedarf an, auf welchem Hardwaremodul oder entfernten eCard-API-Framework die Berechnung des Hashwertes erfolgen soll. Sofern die Berechnung des Hashwertes durch das lokale Software-Modul erfolgen soll, soll das ConnectionHandle-Element leer sein.</td></tr><tr><td>DIDName21</td><td>Dieser Parameter spezifiziert den zu verwendenden Hashalgorithmus. Welche kryptographischen Algorithmen zu einem bestimmten Zeitpunkt als geeignet erachtet werden, ist Gegenstand von [ETSI TS 119 312] und [SOG-IS].</td></tr><tr><td>DIDScope</td><td>Löst im [ISO 24727-3] Standard Mehrdeutigkeiten zwischen lokalen und globalen DIDs mit gleichem Namen auf. Dieser Parameter wird hier nicht verwendet und sofern vorhanden ignoriert.</td></tr><tr><td>Message</td><td>Enthält die Nachricht (bzw. einen Teil derselben, siehe [eCard-7]), aus der ein Hashwert berechnet werden soll.Wird als Inhalt von Message-Feld ein asic:DataObjectReference-Element gem. [TR-ESOR-F], Kap. 3.2.1 übergeben, so wird der Hashwert nicht über den Elementinhalt selbst, sondern über die aus dem Element referenzierten Daten berechnet. Die referenzierten Daten sind entsprechend anhand der mitgeführten Referenz zu ermitteln</td></tr></table>

$ ^{21} $ Im Falle eines XML-basierten Archivinformationspakets sind die folgenden diskreten Adressierung von XML Datenelementen möglich: XPath (siehe http://www.w3.org/TR/2007/REC-xpath20-20070123/).

<!-- page: 59 -->

Tabelle 61: Beschreibung der einzelnen Elemente des HashRequest -Elements

5.3.3.2 HashResponse

<table><tr><td>Name</td><td>HashResponse</td></tr><tr><td>Beschreibung</td><td>Als Antwort auf einen Hash-Aufruf wird vom Krypto-Modul ein entsprechendes HashResponse-Element gemäß Abs. 3.5.4 von [eCard-4] zurückgeliefert.</td></tr><tr><td>Details</td><td>Der Ausgabeparameter HashResponse weist folgenden Aufbau auf und kann wie folgt parametrisiert werden.</td></tr></table>

Tabelle 62: Aufbau des HashResponse-Elements

<table><tr><td>Elementname</td><td>Beschreibung bzgl. HashResponse</td></tr><tr><td>dss:Result</td><td>Enthält die Statusinformationen und die Fehler zu einer durchgeführten Aktion. Die Struktur dieses Elements und die möglichen Fehlercodes sind in Abs. 4.1.2 von [eCard-1] und in Abs. 3.5.4 von [eCard-4] beschrieben.</td></tr><tr><td>Hash</td><td>Enthält den Hashwert, sofern ein solcher berechnet werden konnte.</td></tr></table>

Tabelle 63: Beschreibung der einzelnen Elemente des HashResponse -Elements

## 5.4 TR-S.5 (ArchiSafe-Modul / Krypto-Modul - ECM-Langzeitspeichersystem)

Dieser Abschnitt beschreibt in den folgenden Unterkapiteln, wie die in TR-S.5 (vgl. Abbildung 3 und Abbildung 4) skizzierte Schnittstelle auf Basis der auch dem eCard-API-Framework [TR-03112] zu Grunde liegenden Basistypen aus [OASIS-DSS] umgesetzt werden kann.

Die in TR-S.5 definierte Schnittstelle umfasst die folgenden Funktionen:

- Abfrage beweiswerterhaltend archivierter Daten (Funktion ArchiveRetrieval)

- Löschen von Archivdatenobjekten (Funktion ArchiveDeletion)

• Abfrage diskreter Datenobjekte (Funktion ArchiveData)

(A5.4-1) Neben der Umsetzung der Funktion „Abfrage beweiswerterhaltend archivierter Daten (ArchiveRetrieval)“ auf Basis der, auch dem eCard-API-Frameworks [TR-03112] zu Grunde liegenden, Basistypen aus [OASIS-DSS] kann diese Funktion auch mittels eines „Download-Requests“ beliebig anders technisch umgesetzt werden, um den Download von Datenobjekten im Rahmen eines LXAIP gemäß [TR-ESOR-F], Abs. 3.2 technisch performant zu ermöglichen. In diesem Fall müssen die Anforderungen gemäß [TR-ESOR], Abs. 7 und insbesondere Abs. 7.2 und Abs. 7.4.5 erfüllt werden.

<!-- page: 60 -->

# 5.4.1 Abfrage beweiswerterhaltend archivierter Daten

Für die Abfrage beweiswerterhaltend archivierter Daten ist die Anfrage ArchiveRetrievalRequest und die Antwort ArchiveRetrievalResponse gemäß Abs. 3.3 vorgesehen.

# 5.4.2 Abfrage diskreter Datenobjekte

Für die Abfrage diskreter Datenobjekte ist die Anfrage ArchiveDataRequest und ArchiveDataResponse gemäß Abs. 0 vorgesehen.

# 5.4.3 Löschen von Archivdatenobjekten

Für das Löschen von Archivdatenobjekten ist die Anfrage ArchiveDeletionRequest und ArchiveDeletionResponse gemäß Abs. 0 vorgesehen.

# 5.5 TR-ESOR-S.6 (ArchiSafe-Modul – ArchiSig-Modul)

Dieser Abschnitt beschreibt, wie die in Abbildung 3 und Abbildung 4 dargestellte Schnittstelle TR-S.6 auf Basis der auch dem eCard-API-Framework [TR-03112] zu Grunde liegenden Basistypen aus [OASIS-DSS] umgesetzt werden kann.

Die in Abbildung 3 und Abbildung 4 dargestellte Schnittstelle TR-S.6 umfasst die folgenden Funktionen:

- Beweiswerterhaltende Archivierung elektronischer Daten (Funktion ArchiveSubmission)

- Ergänzen einer neuen Version eines Archivdatenobjektes (Funktion ArchiveUpdate)

- Rückgabe technischer Beweisdaten (Funktion ArchiveEvidence)

## 5.5.1 Beweiswerterhaltende Archivierung elektronischer Daten

Für die beweiswerterhaltende Archivierung elektronischer Daten ist die Anfrage ArchiveSubmissionRequest und die Antwort ArchiveSubmissionResponse gemäß Abs. 3.1 vorgesehen.

## 5.5.2 Ergänzen einer neuen Version eines Archivdatenobjektes

Für das Ergänzen einer neuen Version eines Archivdatenobjektes ist die Anfrage ArchiveUpdateRequest und die Antwort ArchiveUpdateResponse gemäß Abs. 3.2.2 vorgesehen.

## 5.5.3 Rückgabe technischer Beweisdaten

Für die Rückgabe technischer Beweisdaten ist die Anfrage ArchiveEvidenceRequest und die Antwort ArchiveEvidenceResponse gemäß Abs. 0 vorgesehen.

<!-- page: 61 -->

## 6. Upload/Download-Schnittstelle

Die genaue Ausgestaltung der Upload/Download-Schnittstelle wird grundsätzlich dem einzelnen Hersteller überlassen. Die bereits genannten Anforderungen an die Upload/Download-Schnittstelle müssen aber stets eingehalten werden, darüber hinaus werden in den nachfolgenden Kapiteln einige wichtige Aspekte der Schnittstelle präzisiert, die bei der Umsetzung zwingend zu beachten sind.

## 6.1 Upload-Funktion

Mit Hilfe der Upload-Funktion können binäre Daten (BIN gem. HINWEIS 5) an die Middleware initial übermittelt werden, die erst im Nachgang mit Hilfe der Funktionen ArchiveSubmission (vgl. Kap. 3.1) bzw. ArchiveUpdate (vgl. Kap. 3.2) unter Verwendung des korrespondierenden LXAIP bzw. DLXAIP in die beweiswerterhaltende Bewahrung aufgenommen werden (vgl. auch hierzu [TR-ESOR], Kap. 7.5.1 und Kap. 7.5.2). Ohne diesen Aufruf der Funktionen ArchiveSubmission (vgl. Kap. 3.1) bzw. ArchiveUpdate (vgl. Kap. 3.2) erfolgt keine beweiswerterhaltende Bewahrung der zuvor übermittelten Daten und diese binären Daten werden nach Ablauf einer Frist unwiderruflich gelöscht.

## 6.1.1 Upload-Anfrage

<table><tr><td>Name</td><td>Upload-Anfrage</td></tr><tr><td>Beschreibung</td><td>Upload-Anfrage kann binäre Daten in die Middleware übermitteln.</td></tr><tr><td>Details</td><td>(A6.1-1) Es dürfen ausschließlich die im HINWEIS 5 als BIN definierten Datenformate angenommen werden. Ausgeschlossen sind explizit folgende Formate:XAIP gem. [TR-ESOR-F], Kap. 3.1LXAIP gem. [TR-ESOR-F, Kap. 3.2ASiC-AIP gem. [TR-ESOR-F], Kap. 3.3.(A6.1-2) Die übermittelten Datenobjekte müssen in einer Relation mit einem LXAIP gem. [TR-ESOR-F] Kap. 3.2 stehen.</td></tr></table>

Tabelle 64: Beschreibung der einzelnen Elemente des UploadRequest - Elements

<!-- page: 62 -->

# 6.1.2 Upload-Antwort

<table><tr><td>Name</td><td>Upload-Antwort</td></tr><tr><td>Beschreibung</td><td>Als Antwort auf eine Upload-Anfrage wird von der Upload/Download-Schnittstelle für je ein übermitteltes Datenobjekt eine asic:DataObjectReference zurückgeliefert. Im Falle eines Fehlers muss der Zustand an die übermittelnde Instanz deutlich signalisiert werden.</td></tr><tr><td>Details</td><td>Folgende Darstellung einer möglichen Upload-Antwort in Form des Elements UploadResponse stellt eine Empfehlung für die Umsetzung</td></tr></table>

Tabelle 65: Aufbau des UploadResponse-Elements

<table><tr><td>Elementname</td><td>Beschreibung bzgl. des UploadResponse -Elements</td></tr><tr><td>dss:Result</td><td>Enthält die Statusinformationen und die Fehler zu einer durchgeführten Aktion. Die Struktur dieses Elements und die möglichen Fehlercodes sind in Abs. 4.1.2 von [eCard-1] und in Abs. 3.2.1 von [eCard-2] beschrieben.</td></tr><tr><td>dss:OptionalOutputs</td><td>Das optionale Element dss:OptionalOutputs ist nicht vorhanden.</td></tr><tr><td>asic:DataObjectReference</td><td>Enthält – sofern kein Fehler aufgetreten ist – mindestens eine Instanz des Elements asic:DataObjectReference gem. [TR-ESOR-F], Kap. 3.2.1, die das übermittelte Datenobjekt eindeutig referenziert.</td></tr></table>

Tabelle 66: Beschreibung der einzelnen Elemente des UploadResponse -Elements

Statusinformationen und Fehler beim Aufruf der Funktion UploadResponse (vgl. [eCard-1] Abs. 4.1 und Abs. 4.2).

<!-- page: 63 -->

<table><tr><td>Elementname</td><td>Fehlercode</td></tr><tr><td>ResultMajor</td><td>/resultmajor#ok/resultmajor#error</td></tr><tr><td>ResultMinor</td><td>/resultminor/arli/uploadDataFormatNotSupported</td></tr></table>

Tabelle 67: Auflistung der möglichen Statuswerte für das UploadResponse-Element

# 6.2 Download-Funktion

Mit Hilfe der Download-Funktion können in einem zuvor bewahrten LXAIP bzw. DLXAIP referenzierten Datenobjekte ausgelesen werden.

## 6.2.1 Download-Anfrage

<table><tr><td>Name</td><td>Download-Anfrage</td></tr><tr><td>Beschreibung</td><td>Mit Hilfe der Download-Anfrage wird ein (oder mehrere) zuvor im Langzeitspeicher und in einem LXAIP referenziertes/-en Datenobjekt(e) ausgelesen werden.</td></tr><tr><td>Details</td><td>Folgende Darstellung einer möglichen Download-Anfrage in Form des Elements DownloadRequest stellt eine Empfehlung für die Umsetzung dar.</td></tr></table>

Tabelle 68: Aufbau des DownloadRequest -Elements

<table><tr><td>Elementname</td><td>Beschreibung des DownloadRequest -Elements</td></tr><tr><td>dss:OptionalInputs</td><td>Das optionale Element dss:OptionalInputs ist nicht vorhanden.</td></tr><tr><td>asic:DataObjectReference</td><td>Enthält mindestens eine Instanz des Elements asic:DataObjectReference gem. [TR-ESOR-F], Kap. 3.2.1, die das zuvor übermittelte und im zugehörigen LXAIP referenzierte Datenobjekt eindeutig beschreibt.</td></tr></table>

Tabelle 69: Beschreibung der einzelnen Elemente des Down loadRequest -Elements

<!-- page: 64 -->

# 6.2.2 Download-Antwort

<table><tr><td>Name</td><td>Download-Antwort</td></tr><tr><td>Beschreibung</td><td>Als Antwort auf eine Download-Anfrage wird von der Upload/Download-Schnittstelle zu jedem mit einer Instanz des Elements asic:DataObjectReference angefragten Datenobjekt dieses auch ausgeliefert.Wenn die Anfrage nicht erfolgreich ausgeführt werden kann, muss eine Fehlermeldung zurückgegeben werden</td></tr><tr><td>Details</td><td>Folgende Darstellung einer möglichen Download-Antwort in Form des Elements DownloadResponse stellt eine Empfehlung für die Umsetzung im Falle eines Fehlers dar.</td></tr></table>

Tabelle 70: Aufbau des DownloadResponse -Elements

<table><tr><td>Name</td><td>Beschreibung</td></tr><tr><td>dss:Result</td><td>Enthält die Statusinformationen und die Fehler zu einer durchgeführten Aktion. Die Struktur dieses Elements und die möglichen Fehlercodes sind in Abs. 4.1.2 von [eCard-1] und in Abs. 3.2.1 von [eCard-2] beschrieben.</td></tr><tr><td>dss:OptionalOutputs</td><td>Das optionale Element dss:OptionalOutputs ist nicht vorhanden.</td></tr></table>

Tabelle 71: Beschreibung der einzelnen Elemente des DownloadResponse -Elements

Statusinformationen und Fehler beim Aufruf der Funktion DownloadResponse befinden sich in ([eCard-1] Abs. 4.1 und Abs. 4.2).

<table><tr><td>Elementname</td><td>Fehlercode</td></tr><tr><td>ResultMajor</td><td>/resultmajor#ok/resultmajor#error</td></tr><tr><td>ResultMinor</td><td>/resultminor/arL/unknownDataObjectReference</td></tr></table>

Tabelle 72: Auflistung der möglichen Statuswerte für das DownloadResponse -Element

<!-- page: 65 -->

# 7. Fehlercodes

Die vorliegende Spezifikation nutzt die folgenden generellen Fehlercodes aus [eCard-1]:

- .../resultmajor#ok

- .../resultmajor#error

- .../resultmajor#warning

- .../resultminor/al/common#noPermission

- .../resultminor/al/common#internalError

- .../resultminor/al/common#parameterError

Darüber hinaus werden zusätzlich die folgenden Fehlercodes definiert:

<table><tr><td>Fehlercode</td><td>Beschreibung</td></tr><tr><td>.../resultminor/arl/DXAIP_NOK</td><td>Die Syntax des beim ArchiveUpdateRequest übergebenen Delta-XAIP-Elements ist nicht korrekt.</td></tr><tr><td>.../resultminor/arl/DXAIP_NOK_AOID</td><td>Die AOID in dem beim ArchiveUpdateRequest übergebenen Delta-XAIP ist nicht bekannt.</td></tr><tr><td>.../resultminor/arl/DXAIP_NOK_EXPIRED</td><td>Das beim ArchiveUpdateRequest übergebene Delta-XAIP-Element kann nicht abgelegt werden, da die Aufbewahrungsfrist abgelaufen ist.</td></tr><tr><td>.../resultminor/arl/DXAIP_NOK_SUBMITME</td><td>Die beim ArchiveUpdateRequest im übergebenen Delta-XAIP-Element angegebene submissionTime ist nicht korrekt, da sie in der Zukunft liegt.</td></tr><tr><td>.../resultminor/arl/DXAIP_NOK_SIG</td><td>Das beim ArchiveUpdateRequest übergebene Delta-XAIP-Element enthält zumindest eine ungültige digitale Signatur.</td></tr><tr><td>.../resultminor/arl/DXAIP_NOK_ER</td><td>Das beim ArchiveUpdateRequest übergebene Delta-XAIP-Element enthält zumindest einen ungültigen Evidence Record.</td></tr><tr><td>.../resultminor/arl/DXAIP_NOK_ID</td><td>Die beim ArchiveUpdateRequest in einem placeholder-Element übergebene XML-ID ist im bereits abgelegten XAIP-Element nicht vorhanden.</td></tr><tr><td>.../resultminor/arl/DXAIP_NOK_Version</td><td>Die beim ArchiveUpdateRequest im prevVersion-Element übergebene Version ist nicht die aktuellste Version.</td></tr><tr><td>.../resultminor/arl/DASiC_AIP_NOK</td><td>Die Syntax des beim ArchiveUpdateRequest übergebenen Delta-ASiC-AIP-Containers ist nicht korrekt.</td></tr><tr><td>.../resultminor/arl/DASiC_AIP_NOK_AOID</td><td>Die AOID in dem beim ArchiveUpdateRequest übergebenen Delta-ASiC-AIP ist nicht bekannt.</td></tr><tr><td>.../resultminor/arl/DASiC_AIP_NOK_EXPIRED</td><td>Das beim ArchiveUpdateRequest übergebene Delta-ASiC-AIP-Container kann nicht abgelegt werden, da die Aufbewahrungsfrist abgelaufen ist.</td></tr><tr><td>.../resultminor/arl/DASiC_AIP_NOK_SUBMTIME</td><td>Die beim ArchiveUpdateRequest im übergebenen Delta-ASiC-AIP-Container angegebene submissionTime ist nicht korrekt, da sie in der Zukunft liegt.</td></tr></table>

<!-- page: 66 -->

<table><tr><td>Fehlercode</td><td>Beschreibung</td></tr><tr><td>.../resultminor/arl/DASiC AIP_NOK_SIG</td><td>Das beim ArchiveUpdateRequest übergebene Delta-ASiC-AIP-Element enthält zumindest eine ungültige digitale Signatur.</td></tr><tr><td>.../resultminor/arl/DASiC AIP_NOK_ER</td><td>Das beim ArchiveUpdateRequest übergebene Delta-ASiC-AIP-Element enthält zumindest einen ungültigen Evidence Record.</td></tr><tr><td>.../resultminor/arl/DASiC AIP_NOK_ID</td><td>Die beim ArchiveUpdateRequest in einem placeHolder-Element übergebene XML -ID ist im bereits abgelegten ASiC-AIP-Container nicht vorhanden.</td></tr><tr><td>.../resultminor/arl/DASiC AIP_NOK_Version</td><td>Die beim ArchiveUpdateRequest im prevVersion-Element übergebene Version ist nicht die aktuellste Version.</td></tr><tr><td>.../resultminor/arl/existingAOID</td><td>Die im Rahmen des ArchiveSubmissionRequest übergebene AOID existiert bereits.</td></tr><tr><td>.../resultminor/arl/existingPackage InfoWarning</td><td>Bei der ArchiveUpdateRequest-Funktion wird ein Delta-XAIP-Element übergeben, das ein packageInfo-Element enthält. Da im vorher existierenden XAIP bereits das packageInfo-Element belegt war, wird das übergebene packageInfo-Element ignoriert und eine entsprechende Warnung zurückgeliefert.</td></tr><tr><td>.../resultminor/arl/lowSpaceWarning</td><td>Diese Warnung gibt an, dass der verfügbare Speicherplatz einen kritischen Wert unterschritten hat.</td></tr><tr><td>.../resultminor/arl/missingReasonOf Deletion</td><td>Da beim ArchiveDeletionRequest kein ReasonOfDeletion-Element übergeben wurde, muss der Löschvorgang abgewiesen werden.</td></tr><tr><td>.../resultminor/arl/noSpaceError</td><td>Diese Fehlermeldung gibt an, dass kein Speicherplatz verfügbar war und deshalb das Archivdatenobjekt nicht abgelegt werden konnte.</td></tr><tr><td>.../resultminor/arl/notSupported</td><td>Diese Fehlermeldung gibt an, dass eine angeforderte Funktion, ein angefordertes Format oder ein übergebener optionaler Eingabeparameter nicht unterstützt wird.</td></tr><tr><td>.../resultminor/arl/requestOnlyPartly SuccessfulWarning</td><td>Diese Warnung gibt an, dass nicht alle angeforderten Daten zurückgeliefert werden konnten.</td></tr><tr><td>.../resultminor/arl/unknownArchiveDataType</td><td>Es wird ein binäres Datenobjekt mit einem nicht unterstützten Datenformat übergeben.</td></tr><tr><td>.../resultminor/arl/unknownLocation</td><td>Die im ArchiveDataRequest angegebene DataLocation ist nicht vorhanden bzw. fehlerhaft.</td></tr><tr><td>.../resultminor/arl/unknownAOID</td><td>Die übergebene AOID existiert nicht.</td></tr><tr><td>.../resultminor/arl/unknownVersionID</td><td>Die übergebene VersionID ist im entsprechenden XAIP nicht bekannt.</td></tr><tr><td>.../resultminor/arl/XAIP_NOK</td><td>Die Syntax des übergebenen (L)XAIP-Containers ist nicht korrekt.</td></tr></table>

<!-- page: 67 -->

<table><tr><td>Fehlercode</td><td>Beschreibung</td></tr><tr><td>.../resultminor/arl/XAIP_NOK_ER</td><td>Der übergebene (L)XAIP-Container enthält zumindest einen ungültigen Evidence Record.</td></tr><tr><td>.../resultminor/arl/XAIP_NOK_EXPIRED</td><td>Der übergebene (L)XAIP-Container kann nicht abgelegt werden, da die Aufbewahrungsfrist abgelaufen ist.</td></tr><tr><td>.../resultminor/arl/XAIP_NOK_SIG</td><td>Der übergebene (L)XAIP-Container enthält zumindest eine ungültige Signatur.</td></tr><tr><td>.../resultminor/arl/XAIP_NOK_SUBM TIME</td><td>Die im übergebenen (L)XAIP-Container angegebene submissionTime ist nicht korrekt, da sie in der Zukunft liegt.</td></tr><tr><td>.../resultminor/arl/ASiC_AIP_NOK</td><td>Die Syntax des übergebenen ASiC-AIP-Containers ist nicht korrekt.</td></tr><tr><td>.../resultminor/arl/ASiC_AIP_NOK_ER</td><td>Der übergebene ASiC-AIP-Container enthält zumindest einen ungültigen Evidence Record.</td></tr><tr><td>.../resultminor/arl/ASiC_AIP_NOK_EXPIRED</td><td>Der übergebene ASiC-AIP-Container kann nicht abgelegt werden, da die Aufbewahrungsfrist abgelaufen ist.</td></tr><tr><td>.../resultminor/arl/ASiC_AIP_NOK_SIG</td><td>Der übergebene ASC-AIP-Container enthält zumindest eine ungültige Signatur.</td></tr><tr><td>.../resultminor/arl/ASiC_AIP_NOK_SUBMTIME</td><td>Die im übergebenen ASiC-AIP-Container angegebene submissionTime ist nicht korrekt, da sie in der Zukunft liegt.</td></tr><tr><td>.../resultminor/arl/noDataAccessWarning</td><td>Der Zugriff auf die in einem übergebenen LXAIP referenzierten Daten ist nicht möglich.</td></tr><tr><td>.../resultminor/arl/unknownPOFormat</td><td>Der angeforderte POFormat- Typ ist nicht bekannt.</td></tr><tr><td>.../resultminor/arl/uploadDataFormatNotSupported</td><td>Das Datenformat ist für den Upload nicht zugelassen.</td></tr><tr><td>.../resultminor/arl/unknownDataObjectReference</td><td>Das durch eine Instanz von asic:DataObjectReference beschriebene Datenobjekt ist nicht bekannt.</td></tr><tr><td>.../resultminor/sal#invalidSignature</td><td>Die übergebene Signatur ist falsch.</td></tr></table>

Tabelle 73: Zusätzliche Fehlercodes.

<!-- page: 68 -->

# 8. Spezifikation einer Webservice-basierten Schnittstelle

Die Spezifikation der Webservice-basierten Schnittstelle besteht aus zwei Bestandteilen: Zunächst werden die Aufruf- und Rückgabeparameter als XML-Schema [XSD] spezifiziert (vgl. Abs. 8.1). Darauf aufbauend wird in einem zweiten Schritt eine Webservice-Spezifikation gemäß [WSDL] entwickelt.

Abschnitt 8.2 enthält die Webservice-Spezifikation der Schnittstelle TR-S.4 (vgl. Abs. 3). Die internen Schnittstellen der TR-ESOR-Middleware können bei Bedarf leicht daraus abgeleitet werden, indem nur die benötigte Teilmenge der Funktionen genutzt wird.

(A8.0-1) Die Unterstützung des optimierten Nachrichtenübertragungsmechanismus „SOAP Message Transmission Optimization Mechanism (MTOM)“ $ ^{22} $ kann durch den Import des geringfügig angepassten XAIP-Schema (tr-esor-xaip-v1.3.xsd) erfolgen.

## 8.1 Spezifikation der Aufruf- und Rückgabeparameter als XML-Schema

```xml
<?xml version="1.0" encoding="UTF-8"?>
<schema xmlns="http://www.w3.org/2001/XMLSchema"
    xmlns:tr="http://www.bsi.bund.de/tr-esor/api/1.3"
    xmlns:xaip="http://www.bsi.bund.de/tr-esor/xaip"
    xmlns:ers="urn:ietf:params:xml:ns:ers"
    xmlns:ec="http://www.bsi.bund.de/ecard/api/1.1"
    xmlns:dss="urn:oasis:names:tc:dss:1.0:core:schema"
    xmlns:saml="urn:oasis:names:tc:SAML:2.0:assertion"
    xmlns:xmime="http://www.w3.org/2005/05/xmlime"
    xmlns:pres="http://uri.etsi.org/19512/v1.1.2#"
    xmlns:asic="http://uri.etsi.org/02918/v1.2.1#"
    targetNamespace="http://www.bsi.bund.de/tr-esor/api/1.3"
    elementFormDefault="qualified" attributeFormDefault="unqualified"
    version="1.3.0">
    <!-- ====== -->
    <!-- Version 1.3.0 vom 14.03.2022 -->
    <!-- ====== -->
    <import namespace="http://www.bsi.bund.de/tr-esor/xaip"
    schemaLocation="tr-esor-xaip-v1.3.xsd"/>
    <import namespace="urn:oasis:names:tc:dss:1.0:core:schema"
    schemaLocation="./deps/oasis-dss-core-schema-v1.0-os.xsd"/>
    <import namespace="urn:ietf:params:xml:ns:ers"
    schemaLocation="./deps/xml-ers-rfc6283.xsd"/>
    <import namespace="http://www.bsi.bund.de/ecard/api/1.1"
    schemaLocation="./deps/eCard.xsd"/>
    <import namespace="urn:oasis:names:tc:SAML:2.0:assertion"
    schemaLocation="./deps/saml-schema-assertion-2.0.xsd"/>
    <import namespace="http://www.w3.org/2005/05/xmlmime"
    schemaLocation="./deps/xmlmime.xsd"/>
    <import namespace="http://uri.etsi.org/19512/v1.1.2#"
    schemaLocation="19512-Preservation-API_V.1.1.2.xsd"/>
    <import namespace="http://uri.etsi.org/02918/v1.2.1#"
    schemaLocation="./deps/en_31916201v010101.xsd"/>
    <!-- ===================== -->
    <!-- Uebergreifende Definitionen -->
    <!-- ===================== -->
    <complexType name="RequestType">
    <complexContent>
    <restriction base="dss:RequestBaseType">
    <sequence>
    <element ref="dss:OptionalInputs" minOccurs="0"/>
    </sequence>
    </restriction>
    </complexContent>
```

$ ^{22} $  Im ResultMessage-Element sollen nähere Informationen darüber zurückgeliefert werden, welche angeforderte Funktionalität nicht unterstützt wird.

<!-- page: 69 -->

```xml
</complexType>
<complexType name="ResponseType">
  <complexContent>
    <restriction base="dss:ResponseBaseType">
      <sequence>
        <element ref="dss:Result"/>
        <element ref="dss:OptionalOutputs" minOccurs="0"/>
      </sequence>
    </restriction>
</complexContent>
</complexType>
<element name="AODI" type="string"/>
<element name="VerifyUnderSignaturePolicy" type="anyURI"/>
<element name="XPathFilter" type="string"/>
<!-- =====================-->
<!-- RetrieveInfo =====================-->
<!-- =====================-->
<element name="RetrieveInfoRequest">
  <complexType>
    <complexContent>
      <extension base="tr:RequestType">
        <sequence>
          <element name="ProfileIdentifier" type="anyURI" minOccurs="0"/>
          <element name="Status" type="pres:StatusType" minOccurs="0"/>
        </sequence>
      </extension>
    </complexContent>
</complexType>
</element>
<element name="RetrieveInfoResponse">
  <complexType>
    <complexContent>
      <extension base="tr:ResponseType">
        <sequence>
          <element ref="pres:Profile" minOccurs="0" maxOccurs="unbounded"/>
        </sequence>
      </extension>
    </complexContent>
</complexType>
</element>
<!-- ArchiveSubmission -->
<!-- ArchiveSubmission -->
<complexType name="ArchiveDataType" xmime:expectedContentTypes="*/*">
  <simpleContent>
    <extension base="base64Binary">
      <attribute name="Type" type="anyURI" use="required"/>
      <attribute name="archiveDataType" type="ID" use="required"/>
      <attribute name="MimeType" type="string" use="optional"/>
      <attribute name="relatedObjects" type="IDREFS" use="optional"/>
      </extension>
    </simpleContent>
</complexType>
<element name="ImportEvidence" type="tr:ImportEvidenceType"/>
<complexType name="ImportEvidenceType">
  <choice>
    <element ref="xaip:evidenceRecord" maxOccurs="unbounded"/>
    <element name="CredentialID" type="string" maxOccurs="unbounded"/>
  </choice>
</complexType>
<element name="ArchiveSubmissionRequest">
  <complexType>
    <complexContent>
      <extension base="tr:RequestType">
        <choice>
          <element ref="xaip:XAIP"/>
          <element name="ArchiveData" type="tr:ArchiveDataType" maxOccurs="unbounded"/>
        </choice>
      </extension>
    </complexContent>
</complexType>
```

<!-- page: 70 -->

```xml
</element>
<element name="ArchiveSubmissionResponse">
  <complexType>
    <complexContent>
      <extension base="tr:ResponseType">
        <sequence>
          <element name="AOID" type="string" minOccurs="0"/>
      </sequence>
    </extension>
  </complexContent>
</complexType>
</element>
<!-- ===================== -->
<!-- ===================== -->
<!-- ===================== -->
<element name="ArchiveUpdateRequest">
  <complexType>
    <complexContent>
      <extension base="tr:RequestType">
        <choice>
          <element ref="xaip:DXAIP"/>
          <element name="DeltaArchiveData" type="tr:ArchiveDataType"/>
        </choice>
      </extension>
    </complexContent>
</complexType>
</element>
<element name="ArchiveUpdateResponse">
  <complexType>
    <complexContent>
      <extension base="tr:ResponseType">
        <sequence>
          <element name="VersionID" type="string" minOccurs="0"/>
        </sequence>
      </extension>
    </complexContent>
</complexType>
</element>
<!-- ===================== -->
<!-- ArchiveRetrieval -->
<!-- ===================== -->
<element name="ArchiveRetrievalRequest">
  <complexType>
    <complexContent>
      <extension base="tr:RequestType">
        <sequence>
          <element name="AOID" type="string"/>
          <element name="VersionID" type="string" minOccurs="0" maxOccurs="unbounded"/>
        </sequence>
      </complexContent>
    </complexType>
</element>
<element name="IncludeERS" type="anyURI"/>
<element name="ArchiveRetrievalResponse">
  <complexType>
    <complexContent>
      <extension base="tr:ResponseType">
        <choice minOccurs="0">
          <element ref="xaip:XAIP" minOccurs="0"/>
          <element name="ArchiveData" type="tr:ArchiveDataType"/>
        </sequence>
      </extension>
    </complexContent>
</complexType>
</element>
<!-- ArchiveEvidence -->
<!-- <element name="ArchiveEvidenceRequest">
  <complexType>

<!-- page: 71 -->

```
```xml
<complexContent>
  <extension base="tr:RequestType">
    <sequence>
      <element name="AOID" type="string"/>
      <element name="VersionID" type="string" minOccurs="0" maxOccurs="unbounded"/>
    </sequence>
  </extension>
</complexContent>
</complexType>
</element>
<element name="ERSFormat" type="anyURI"/>
<element name="ArchiveEvidenceResponse">
  <complexType>
    <complexContent>
      <extension base="tr:ResponseType">
        <sequence>
          <element ref="xaip:evidenceRecord" minOccurs="0" maxOccurs="unbounded"/>
        </sequence>
      </extension>
    </complexContent>
</complexType>
</element>
<element name="AIDD" type="string"/>
  </sequence>
  </extension>
</complexContent>
</complexType>
</element>
<element name="ReasonOfDeletion">
  <complexType>
    <sequence>
      <element name="RequestorName" type="saml:NameIDType"/>
      <element name="RequestInfo" type="string"/>
    </sequence>
  </complexType>
</element>
<element name="ArchiveDeletionResponse" type="tr:ResponseType"/>
  <!--
    ArchiveData
  <!--
    <element name="ArchiveDataRequest">
      <complexType>
        <complexContent>
          <extension base="tr:RequestType">
            <sequence>
              <element name="AOID" type="string"/>
          </sequence>
          <element ref="tr:DataLocation" maxOccurs="unbounded"/>
        </sequence>
      </extension>
    </complexContent>
  </complexType>
</element>
<element name="DataLocation">
  <complexType>
    <complexContent>
      <extension base="anyType">
        <attribute name="Type" type="anyURI"/>
      </extension>
    </complexContent>
  </complexType>
</element>
<element name="ArchiveDataResponse">
  <complexType>

<!-- page: 72 -->

```
```xml
<complexContent>
  <extension base="tr:ResponseType">
    <sequence>
      <element name="XAIPData" maxOccurs="unbounded">
        <complexType>
          <sequence>
            <element ref="dss:Result"/>
            <element ref="tr:DataLocation"/>
            <element name="Value" type="anyType" minOccurs="0"/>
        </sequence>
      </complexType>
    </element>
  </sequence>
</extension>
</complexContent>
</complexType>
</element>
<!-- ===================== -->
<!-- ArchiveTrace -->
<!-- ===================== -->
<element name="ArchiveTraceRequest">
  <complexType>
    <extension base="tr:RequestType">
      <sequence>
        <element ref="tr:AOID"/>
      </sequence>
    </extension>
  </complexContent>
</complexType>
</element>
<element name="ArchiveTraceResponse">
  <complexType>
    <complexContent>
      <extension base="tr:ResponseType">
        <sequence>
          <element ref="pres:Trace"/>
        </sequence>
      </extension>
    </complexContent>
</complexType>
</element>
<!-- ===================== -->
<!-- Upload -->
<!-- ===================== -->
<element name="UploadResponse">
  <complexType>
    <complexContent>
      <extension base="tr:ResponseType">
        <sequence>
          <element ref="asic:DataObjectReference" minOccurs="0" maxOccurs="unbounded"/>
        </sequence>
      </extension>
    </complexType>
</element>
<!-- ===================== -->
<!-- ===================== -->
<!-- ===================== -->
<element name="DownloadRequest">
  <complexType>
    <complexContent>
      <extension base="tr:RequestType">
        <sequence>
          <element ref="asic:DataObjectReference" maxOccurs="unbounded"/>
        </sequence>
      </extension>
    </complexContent>
</complexType>
</element>
<element name="DownloadResponse">

<!-- page: 73 -->

```
```xml
<complexType>
  <complexContent>
    <extension base="tr:ResponseType"/>
  </complexContent>
</complexType>
</element>
</schema>
```

## 8.2 WSDL-Spezifikation der Schnittstelle TR-S.4

```xml
<?xml version="1.0" encoding="UTF-8"?>
<wsdl:definitions xmlns:wsdl="http://schemas.xmlsoap.org/wsdl/"
         xmlns:xsd="http://www.w3.org/2001/XMLSchema"
         xmlns:soap="http://schemas.xmlsoap.org/wsdl/soap/"
         xmlns:dss="urn:oasis:names:tc:dss:1.0:core:schema"
         xmlns:tr="http://www.bsi.bund.de/tr-esor/api/1.3"
         targetNamespace="http://www.bsi.bund.de/tr-esor/api/1.3">
```

<!-- page: 74 -->

```xml
<wsdl:part name="parameters" element="tr:ArchiveEvidenceResponse"/>
</wsdl:message>
<!-- ArchiveDeletion -->
<wsdl:message name="ArchiveDeletionRequest">
    <wsdl:part name="parameters" element="tr:ArchiveDeletionRequest"/>
</wsdl:message>
<wsdl:message name="ArchiveDeletionResponse">
    <wsdl:part name="parameters" element="tr:ArchiveDeletionResponse"/>
</wsdl:message>
<!-- ArchiveData -->
<wsdl:message name="ArchiveDataRequest">
    <wsdl:part name="parameters" element="tr:ArchiveDataRequest"/>
</wsdl:message>
<wsdl:message name="ArchiveDataResponse">
    <wsdl:part name="parameters" element="tr:ArchiveDataResponse"/>
</wsdl:message>
<!-- Verify -->
<wsdl:message name="VerifyRequest">
    <wsdl:part name="parameters" element="dss:VerifyRequest"/>
</wsdl:message>
<wsdl:part name="parameters" element="dss:VerifyResponse"/>
</wsdl:message>
<!-- ArchiveTrace -->
<wsdl:message name="ArchiveTraceRequest">
    <wsdl:part name="parameters" element="tr:ArchiveTraceRequest"/>
</wsdl:message>
<wsdl:message name="ArchiveTraceResponse">
    <wsdl:part name="parameters" element="tr:ArchiveTraceResponse"/>
</wsdl:message>
<!-- Definition of portType -->
<!--
<wsdl:portType name="S4">
    <wsdl:operation name="RetrieveInfo">
        <wsdl:input message="tr:RetrieveInfoRequest"/>
        <wsdl:output message="tr:RetrieveInfoResponse"/>
    </wsdl:operation>
    <wsdl:operation name="ArchiveSubmission">
        <wsdl:input message="tr:ArchiveSubmissionRequest"/>
        <wsdl:output message="tr:ArchiveSubmissionResponse"/>
    </wsdl:operation>
    <wsdl:operation name="ArchiveUpdate">
        <wsdl:input message="tr:ArchiveUpdateRequest"/>
        <wsdl:output message="tr:ArchiveUpdateResponse"/>
    </wsdl:operation>
    <wsdl:operation name="ArchiveRetrieval">
        <wsdl:input message="tr:ArchiveRetrievalRequest"/>
        <wsdl:output message="tr:ArchiveRetrievalResponse"/>
    </wsdl:operation>
    <wsdl:operation name="ArchiveEvidence">
        <wsdl:input message="tr:ArchiveEvidenceRequest"/>
        <wsdl:output message="tr:ArchiveEvidenceResponse"/>
    </wsdl:operation>
    <wsdl:operation name="ArchiveDeletion">
        <wsdl:input message="tr:ArchiveDeletionRequest"/>
        <wsdl:output message="tr:ArchiveDeletionResponse"/>
    </wsdl:operation>
    <wsdl:operation name="ArchiveData">
        <wsdl:input message="tr:ArchiveDataRequest"/>
        <wsdl:output message="tr:ArchiveDataResponse"/>
    </wsdl:operation>
    <wsdl:operation name="Verify">
        <wsdl:input message="tr:VerifyRequest"/>
        <wsdl:output message="tr:VerifyResponse"/>
    </wsdl:operation>
    <wsdl:operation name="ArchiveTrace">
        <wsdl:input message="tr:ArchiveTraceRequest"/>
        <wsdl:output message="tr:ArchiveTraceResponse"/>
    </wsdl:operation>
</wsdl:portType>
```

<!-- page: 75 -->

<!-- ===================== -->
<!-- Definition of Binding -->
<!-- ===================== -->
<wsdl:binding name="S4" type="tr:S4">
<soap:binding style="document" transport="http://schemas.xmlsoap.org/soap/http"/>
<wsdl:operation name="RetrieveInfo">
<soap:operation soapAction="http://www.bsi.bund.de/tr-esor/RetrieveInfo"/>
<wsdl:input>
<soap:body use="literal"/>
</wsdl:input>
<wsdl:output>
<soap:body use="literal"/>
</wsdl:output>
</wsdl:operation>
<wsdl:operation name="ArchiveSubmission">
<soap:operation soapAction="http://www.bsi.bund.de/tr-esor/ArchiveSubmission"/>
<wsdl:input>
<soap:body use="literal"/>
</wsdl:input>
<wsdl:output>
<soap:body use=literal"/>
</wsdl:output>
</wsdl:operation>
<wsdl:operation name="ArchiveUpdate">
<soap:operation soapAction="http://www.bsi.bund.de/tr-esor/ArchiveUpdate"/>
<wsdl:input>
<soap:body use="literal"/>
</wsdl:input>
<wsdl:output>
<soap:body use="literal"/>
</wsdl:output>
</wsdl:operation>
<wsdl:operation name="ArchiveRetrieval">
<soap:operation soapAction="http://www.bsi.bund.de/tr-esor/ArchiveRetrieval"/>
<wsdl:input>
<soap:body use="literal"/>
</wsdl:input>
<wsdl:output>
<soap:body use="/literal"/>
</wsdl:output>
</wsdl:operation>
<wsdl:operation name="ArchiveEvidence">
<soap:operation soapAction="http://www.bsi.bund.de/tr-esor/ArchiveEvidence"/>
<wsdl:input>
<soap:body use="/literal"/>
</wsdl:input>
<wsdl:output>
<soap:body use="/literal"/>
</wsdl:output>
</wsdl:operation/>
<wsdl:operation name="ArchiveDeletion">
<soap:operation soapAction="http://www.bsi.bund.de/tr-esor/ArchiveDeletion"/>
<wsdl:input>
<soap:body use="/literal"/>
</wsdl:input>
<wsdl:output>
<soap:body use="literal"/>
</wsdl:output>
</wsdl:operation>
<wsdl:operation name="ArchiveData">
<soap:operation soapAction="http://www.bsi.bund.de/tr-esor/ArchiveData"/>
<wsdl:input>
<soap:body use="/literal"/>
</wsdl:input>
<wsdl:output>
<soap:body use="/literal"/>
</wsdl:output>
</wsdl:operation>
<wsdl:operation name="Verify">
<soap:operation soapAction="http://www.bsi.bund.de/tr-esor/Verify"/>
<wsdl:input>

<!-- page: 76 -->

```xml
<soap:body use="literal"/>
</wsdl:input>
<wsdl:output>
<soap:body use="literal"/>
</wsdl:output>
</wsdl:operation>
<wsdl:operation name="ArchiveTrace">
<soap:operation soapAction="http://www.bsi.bund.de/tr-esor/ArchiveTrace"/>
<wsdl:input>
<soap:body use="literal"/>
</wsdl:input>
<wsdl:output>
<soap:body use="literal"/>
</wsdl: output>
</wsdl:operation>
</wsdl:binding>
<!-- ===================== -->
<!-- Definition of Service -->
<!-- ===================== -->
<wsdl:service name="S4">
<wsdl:port name="S4" binding="tr:S4">
<soap:address location="http://127.0.0.1:18080"/>
</wsdl:port>
</wsdl:service>
</wsdl:definitions>
```
