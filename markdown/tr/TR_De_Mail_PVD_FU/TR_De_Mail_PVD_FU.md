---
source: "tr/TR_De_Mail_PVD_FU.pdf"
doc: "TR_De_Mail_PVD_FU"
pages: 76
sha256: "c644a2de3716af3710f097fd7e4798cf005b3e15294287b1eb994a688c92e7fa"
converter: "baidu/Unlimited-OCR-2 (transformers 4.57.1, revision 5632329a32e1)"
figures: 2
converted: 2026-12-06
---

## Inhaltsverzeichnis

- [Inhaltsverzeichnis](#inhaltsverzeichnis)
- [Abbildungsverzeichnis](#abbildungsverzeichnis)
- [Tabellenverzeichnis](#tabellenverzeichnis)
- [3.1 Postfachdienst und Postfach](#3-1-postfachdienst-und-postfach)
- [3.1.2 Empfang und Abruf von Nachrichten](#3-1-2-empfang-und-abruf-von-nachrichten)
- [3.1.2.3 Abruf der Nachrichten](#3-1-2-3-abruf-der-nachrichten)
- [3.1.2.4 Entschlüsselung der Nachrichten und Überprüfung von Signaturen](#3-1-2-4-entschl-sselung-der-nachrichten-und-berpr-fung-von-signaturen)
- [3.1.3 Weitere Funktionen des Postfachdienstes und des Postfaches](#3-1-3-weitere-funktionen-des-postfachdienstes-und-des-postfaches)
- [3.1.3.2 Automatisierte Weiterleitung an eine andere De-Mail-Adresse](#3-1-3-2-automatisierte-weiterleitung-an-eine-andere-de-mail-adresse)
- [3.1.3.3 Nachsendeauftrag an eine andere De-Mail-Adresse](#3-1-3-3-nachsendeauftrag-an-eine-andere-de-mail-adresse)
- [3.1.3.4 Export von Nachrichten](#3-1-3-4-export-von-nachrichten)
- [3.1.3.5 Zugriff auf Adressbuch und ÖVD](#3-1-3-5-zugriff-auf-adressbuch-und-vd)
- [3.1.3.6 Weiterleiten und Beantworten von Nachrichten](#3-1-3-6-weiterleiten-und-beantworten-von-nachrichten)
- [3.2.1 Benachrichtigung bei falscher Adressierung oder vollständiger Sperrung](#3-2-1-benachrichtigung-bei-falscher-adressierung-oder-vollst-ndiger-sperrung)
- [3.2.2 Transport von Nachrichten innerhalb von De-Mail](#3-2-2-transport-von-nachrichten-innerhalb-von-de-mail)
- [3.3 Versandoptionen](#3-3-versandoptionen)
- [3.3.1 Persönlich](#3-3-1-pers-nlich)
- [3.3.2 Absenderbestätigt](#3-3-2-absenderbest-tigt)
- [3.3.3 Versandbestätigung](#3-3-3-versandbest-tigung)
- [3.3.4 Eingangsbestätigung](#3-3-4-eingangsbest-tigung)
- [3.3.5 Abholbestätigung](#3-3-5-abholbest-tigung)
- [4.1 Speicherplatz](#4-1-speicherplatz)
- [4.2 Transportzeiten](#4-2-transportzeiten)
- [4.3 System-Adressen](#4-3-system-adressen)
- [5.1 Nachrichten](#5-1-nachrichten)
- [5.2 Bestätigungen und Bestätigungsnachrichten](#5-2-best-tigungen-und-best-tigungsnachrichten)
- [5.3 Meldungen und Meldungsnachrichten](#5-3-meldungen-und-meldungsnachrichten)
- [6.1 Erstellen von Nachrichten durch den Absender](#6-1-erstellen-von-nachrichten-durch-den-absender)
- [7.1 Durch das System ausgeführte Funktionen](#7-1-durch-das-system-ausgef-hrte-funktionen)

<!-- page: 0 -->

# BSI – Technische Richtlinie

Bezeichnung: Postfach- und Versanddienst Funktionalitätsspezifikation

Anwendungsbereich: De-Mail

Kürzel: BSI TR 01201 Teil 3.1

Version: 1.8

<!-- page: 1 -->

Bundesamt für Sicherheit in der Informationstechnik

Postfach 20 03 63

53133 Bonn

Tel.: +49 22899 9582-0

E-Mail: de-mail@bsi.bund.de

Internet: https://www.bsi.bund.de

© Bundesamt für Sicherheit in der Informationstechnik 2024

<!-- page: 2 -->

## Inhaltsverzeichnis

1 Einleitung......5

2 Gesamtüberblick....6

3 Funktionale Anforderungen......8

3.1 Postfachdienst und Postfach....8

3.2 Versanddienst....12

3.3 Versandoptionen....13

4 Besondere nicht-funktionale Anforderungen....16

4.1 Speicherplatz....16

4.2 Transportzeiten....16

4.3 System-Adressen....16

5 Datenstrukturen....17

5.1 Nachrichten....17

5.2 Bestätigungen und Bestätigungsnachrichten....21

5.3 Meldungen und Meldungsnachrichten....21

6 Funktionale Beschreibung....23

6.1 Erstellen von Nachrichten durch den Absender....23

6.2 Entgegennahme von Nachrichten durch Postfachdienst des Absenders....28

6.3 Transport von Nachrichten durch Versanddienst des Absenders....37

6.4 Transport von Nachrichten durch Versanddienst des Empfängers....40

6.5 Empfangen der Nachrichten durch Postfachdienst des Empfängers....44

6.6 Abrufen der Nachrichten durch Empfänger....57

6.7 Empfang und Lesen der Nachricht durch Empfänger....61

7 Weitere Funktionen....64

7.1 Durch das System ausgeführte Funktionen....64

7.2 Durch den Nutzer initiierte Funktionen....65

8 Obligatorische und optionale Funktionalität....76

## Abbildungsverzeichnis

Abbildung 1: Architekturüberblick über den PVD......6

Abbildung 2: Transport von Nachrichten innerhalb von De-Mail....13

## Tabellenverzeichnis

Tabelle 1: Liste der in dem PVD verwendeten System-Adressen....16

Tabelle 2: Metadaten einer Nachricht....21

Tabelle 3: Schritte zum Erstellen von Nachrichten....28

Tabelle 4: Schritte zum Versenden von Nachrichten....37

Tabelle 5: Schritte zum Transport von Nachrichten durch Versanddienst des Absenders......40

Tabelle 6: Schritte zum Transport von Nachrichten durch Versanddienst des Empfängers......43

Tabelle 7: Schritte zum Empfangen der Nachrichten....56

<!-- page: 3 -->

Tabelle 8: Schritte zum Abrufen und Lesen der Nachrichten....61

Tabelle 9: Durch das System ausgeführte Funktionen....65

Tabelle 10: Durch den Nutzer initiierte Funktionen....75

Tabelle 11: Obligatorische und optionale Funktionalität....76

<!-- page: 4 -->

# 1 Einleitung

Dieses Modul beinhaltet die funktionalen Spezifikationen des Postfach- und Versanddienstes und ist Bestandteil von [TR DM PVD M].

In diesem Modul werden die zwingenden Anforderungen an den PVD von De-Mail technikneutral beschrieben. Eine Spezifikation von Protokollen und zugehörigen Parametern erfolgt nur dort, wo dies aus funktionaler Sicht explizit erforderlich ist.

<!-- page: 5 -->

# 2 Gesamtüberblick

Der Postfachdienst von De-Mail ermöglicht dem Nutzer als elektronischer Briefkasten, elektronische Nachrichten sowohl zu versenden als auch zu empfangen. Der Versanddienst ist für das verbindliche Versenden der Nachrichten verantwortlich. Beide Dienste sind eng miteinander verknüpft. Einerseits kann ein Nutzer ohne Postfachdienst keine an ihn adressierten Nachrichten empfangen, und andererseits wird der Versanddienst benötigt, um Nachrichten von einem Nutzer an einen anderen zu versenden. Die Abbildung 1 gibt einen Überblick über die Architektur des PVD. Die Bestandteile der Architektur und deren Zusammenwirken werden in den nachfolgenden Abschnitten beschrieben.

![Figure](images/image_000000_1ca48647c3b3ebcf.png)

Absender und Empfänger von Nachrichten greifen über einen lokalen Web- oder Nachrichten-Client auf ihren Postfachdienst zu.

Der Postfachdienst erlaubt dem Nutzer, elektronische Nachrichten sowohl zu versenden als auch zu empfangen (siehe Abschnitt 3.1). Er sichert vor dem Versand von Nachrichten deren Integrität und schützt die Nachrichten durch Verschlüsselung vor dem Einblick unberechtigter Dritter. Beim Empfang entschlüsselt der Dienst die Nachrichten und prüft deren Integrität vor Abruf durch den Empfänger.

Empfangene und versendete Nachrichten werden im Postfach des Nutzers gespeichert und können dort von diesem verwaltet werden. Mit dem Postfach werden die De-Mail-Adressen des De-Mail-Kontos des Nutzers verbunden (primäre und pseudonyme Adressen, vgl. [TR DM ACM FU]). Unter dieser Adresse ist er einerseits als Empfänger erreichbar, andererseits kann er Nachrichten darunter als Absender versenden.

Zugriff erhält ein Nutzer auf sein Postfach über den Postfachdienst, wenn er sich an seinem De-Mail-Konto erfolgreich angemeldet hat (s. a. [TR DM ACM FU]). Das Authentisierungsniveau, mit dem der Nutzer sich am De-Mail-Konto anmeldet, wird sowohl beim Versand einer Nachricht als auch beim Lesen von empfangenen Nachrichten berücksichtigt.

Möchte der Absender die Nachricht zusätzlich elektronisch signieren und/oder Ende-zu-Ende-verschlüsseln, so kann er dies mit einer lokalen Signaturanwendungskomponente (SAK) bzw. mit

<!-- page: 6 -->

einer lokalen Verschlüsselungskomponente durchführen. Diese Komponenten können auch in dem lokalen Web- oder Nachrichten-Client, mit dem er die Nachrichten erstellt, integriert sein und können auch unabhängig von De-Mail genutzt werden. Auf diese Weise signierte und/oder verschlüsselte Nachrichten kann der Empfänger ebenfalls mit lokalen Komponenten entschlüsseln und vorhandene Signaturen prüfen. Der DMDA gewährleistet die transparente Weiterleitung von bereits auf Nutzerseite verschlüsselten und/oder signierten Nachrichten.

Für das zuverlässige Versenden von elektronischen Nachrichten steht dem Nutzer der Versanddienst zur Verfügung (siehe Abschnitt 3.2). Dieser ermöglicht es, Nachrichten zu versenden und vom DMDA entsprechende Bestätigungen darüber zu erlangen, ob die Nachrichten versendet oder im Postfach des Empfängers eingegangen sind.

Nachrichten, die innerhalb des De-Mail-Verbundes versendet oder empfangen werden, werden obligatorisch auf Schadsoftware geprüft. Für qualifiziert signierte Nachrichtenanhänge kann der DMDA des Empfängers optional eine Signaturprüfung durchführen.

<!-- page: 7 -->

# 3 Funktionale Anforderungen

Die funktionalen Anforderungen an den PVD von De-Mail werden in diesem Abschnitt beschrieben.

## 3.1 Postfachdienst und Postfach

Jeder Nutzer von De-Mail besitzt mindestens ein Postfach. Auf dieses erhält er über den Postfachdienst Zugriff, wenn er sich an seinem De-Mail-Konto erfolgreich angemeldet hat (vgl. [TR DM ACM FU]). Das Authentisierungsniveau, mit dem der Nutzer sich am De-Mail-Konto angemeldet hat, wird sowohl beim Versand einer Nachricht als auch beim Abruf von Nachrichten (siehe Abschnitt 3.1.2.3) berücksichtigt.

In dem Postfach werden vom Nutzer versendete und an ihn übermittelte Nachrichten abgelegt. Zusätzlich können in dem Postfach z. B. Entwürfe von Nachrichten gespeichert werden.

Nachrichten werden an den Versanddienst für den zuverlässigen Transport an den oder die Empfänger übergeben und, wenn gefordert, Bestätigungen für den Versand, Eingang oder Abholung ausgestellt.

### 3.1.1 Erstellen und Versenden von Nachrichten

Bei der Erstellung der Nachrichten kann der Nutzer mindestens auswählen

• Versandoptionen (vgl. Abschnitt 3.3)

• Absenderadresse

Der Nutzer hat die Auswahl zwischen der primären und einer ggf. gewählten pseudonymen De-Mail-Adresse, die dem De-Mail-Konto zugeordnet ist. Andere Adressen können nicht genutzt werden.

- Empfängeradresse

Die Adressen können aus dem persönlichen Adressbuch, dem ÖVD oder manuell eingegeben werden. Es werden die Adressierungsarten „To:“ (Primärer Adressat), „CC:“ (Carbon Copy, Kopie) und „BCC:“ (Blind Carbon Copy, Blindkopie) unterstützt.

- Nachrichtentext

- Anhänge

Die Anhänge können von dem lokalen Dateisystem des Nutzers oder aus der DA (optional) ausgewählt werden.

Des Weiteren kann die Nachricht optional durch den Nutzer mit einer (qualifizierten) Signatur versehen oder zusätzlich Ende-zu-Ende-verschlüsselt werden. Dies hat der DMDA in geeigneter Weise zu ermöglichen.

#### 3.1.1.1 Übergabe einer Nachricht an den Postfachdienst zum Versand

Die erstellte Nachricht wird vom lokalen Web- oder Nachrichten-Client mitsamt den ausgewählten Versandoptionen an den Postfachdienst des DMDA des Absenders übergeben.

<!-- page: 8 -->

Hat der Absender sich mit dem Authentisierungsniveau „normal“ am Postfachdienst angemeldet, so darf dieser pro Tag höchstens 100 Nachrichten versenden, wobei insgesamt (d.h. für alle 100 Nachrichten zusammen) höchstens 300 Empfänger adressiert werden dürfen. Dies soll verhindern, dass über eine kompromittierte De-Mail-Adresse Massensendungen verteilt werden.

Nach Entgegennahme der Nachricht durch den Postfachdienst prüft dieser die Nachricht auf Schadsoftware (vgl. Abschnitt 3.1.3.1), sofern die Nachricht nicht Ende-zu-Ende verschlüsselt ist. Wenn keine Schadsoftware gefunden worden ist, werden notwendige Metadaten der Nachricht, wie z. B. die korrekte Absender-Adresse oder die aktuelle Zeit, kontrolliert und ggf. ergänzt. Falls Schadsoftware gefunden worden ist, wird der Nutzer über das weitere Vorgehen informiert.

Der Postfachdienst versieht die Nachricht unter Einbeziehung der Metadaten mit einer Integritätssicherung. Die Nachricht wird über einen sicheren Kommunikationskanal an den Versanddienst übertragen und verschlüsselt im Postfach abgelegt (s. a. Abschnitt 3.2.2). Falls vom Absender eine Versandbestätigung angefordert wurde, wird ihm diese von seinem Versanddienst ausgestellt und in Form einer Nachricht in sein Postfach abgelegt.

## 3.1.2 Empfang und Abruf von Nachrichten

### 3.1.2.1 Ablage von Nachrichten im Postfach des Empfängers

Der Postfachdienst des Empfängers nimmt von seinem Versanddienst die übermittelten Nachrichten entgegen, legt diese im Postfach des Empfängers ab und erstellt eine Eingangsbestätigung, falls dies der Absender der Nachricht angefordert hat. Diese wird in einer separaten Nachricht an den Absender übermittelt. Der Empfänger der ursprünglichen Nachricht erhält eine Kopie der Eingangsbestätigung.

### 3.1.2.2 Darstellung der Nachrichten im Postfach

Im Postfach des Nutzers gespeicherte Nachrichten werden durch den Postfachdienst zu einer Liste zusammengefasst und entsprechend im lokalen Web- oder Nachrichten-Client dargestellt. Neu empfangene und noch nicht gelesene Nachrichten werden besonders gekennzeichnet. Weiterhin werden verschiedene Merkmale der Nachricht kenntlich gemacht. Der Nutzer hat die Möglichkeit, die Nachrichten nach diesen Merkmalen zu sortieren oder anzeigen zu lassen.

Nach folgenden Merkmalen muss in der Übersicht der eingegangenen Nachrichten mindestens differenziert werden können:

- Betreff der Nachricht,

• Absendezeitpunkt der Nachricht,

• Name des Absenders bzw. seine Adresse,

• Vorhandensein von Nachrichtenanhängen,

- Hinweis, ob vom Absender die Versandoptionen „Persönlich“ und/oder „Absenderbestätigt“ gewählt worden sind.

Folgende Informationen können optional in der Übersichtsansicht, müssen obligatorisch jedenfalls in der Einzelansicht einer Nachricht ersichtlich sein:

• Name des Empfängers bzw. seine Adresse,

• Authentisierungsniveau des Absenders,

<!-- page: 9 -->

• Vorhandensein einer Verschlüsselung,

• Vorhandensein von Signaturen (ggf. inkl. Prüfergebnisse),

- Hinweis, ob vom Absender eine Versand-, Eingangs- und/oder Abholbestätigung angefordert worden ist.

## 3.1.2.3 Abruf der Nachrichten

Der Postfachdienst muss sicherstellen, dass der Nutzer mit Authentisierungsniveau „normal“ nicht auf Nachrichten zugreifen kann, falls für die Nachricht die Versandoption „persönlich“ oder die Versandoption „Abholbestätigung“ gewählt wurde.

Sofern ein ausreichendes Authentisierungsniveau gegeben ist, entschlüsselt der Postfachdienst die Nachricht und überträgt diese an den Nutzer.

## 3.1.2.4 Entschlüsselung der Nachrichten und Überprüfung von Signaturen

Bei Ende-zu-Ende verschlüsselten Nachrichten oder Nachrichtenanhängen kann eine lokale Entschlüsselungskomponente dem Nutzer ermöglichen, diese auf seinem System zu entschlüsseln. Unabhängig von einer Signaturprüfung (s. a. Abschnitt 3.2.2) durch den DMDA, die optional durchgeführt werden kann, kann der Empfänger auch eine eigene, auf seinem lokalen System installierte Verifikationskomponente zur Prüfung der Signaturen nutzen.

Der DMDA hat den Einsatz derartiger Komponenten in geeigneter Weise zu unterstützen.

## 3.1.3 Weitere Funktionen des Postfachdienstes und des Postfaches

Neben Erstellung, Versand und Empfang von Nachrichten unterstützt der Postfachdienst von De-Mail in diesem Zusammenhang relevante Funktionen, die in den nachfolgenden Abschnitten aufgeführt werden.

### 3.1.3.1 Prüfung auf Schadsoftware

Der Postfachdienst überprüft Nachrichten vom Absender, die er an diesen für den Versand übergeben hat, auf Schadsoftware. Nachrichten, in denen Schadsoftware festgestellt wurde, dürfen nicht weiterversendet werden, der Absender ist entsprechend zu informieren und die Nachricht in einen dafür vorgesehenen Ordner zu verschieben oder zu löschen.

Nachrichten, die der Postfachdienst des Empfängers entgegen nimmt, werden ebenfalls auf Schadsoftware geprüft. Nachrichten, in denen Schadsoftware festgestellt wurde, dürfen dem Empfänger nicht übermittelt werden. Sowohl der Absender als auch der Empfänger der Nachricht erhalten eine entsprechende Information.

Wurde vom DMDA des Empfängers keine Schadsoftware gefunden, wird die Nachricht zugestellt. Beim Abruf der Nachricht darf der Nutzer diese erneut auf Schadsoftware untersuchen lassen. Wird nun eine solche gefunden, darf der Nutzer erst nach einem expliziten Warnhinweis auf diese Nachricht zugreifen, die sich dann in einem dafür vorgesehenen Ordner befinden muss.

## 3.1.3.2 Automatisierte Weiterleitung an eine andere De-Mail-Adresse

Der Nutzer muss die Möglichkeit haben an sein De-Mail-Konto gesendete Nachrichten automatisch an eine andere De-Mail-Adresse weiterleiten zu lassen. Bei der automatisierten Weiterleitung wird

<!-- page: 10 -->

die Nachricht im Postfach des Nutzers abgelegt, bevor eine Kopie an die Weiterleitungs-Adresse gesendet wird. Die Weiterleitung an eine Adresse, die keine De-Mail-Adresse ist, ist unzulässig. Eine ggf. angeforderte Eingangsbestätigung wird bei Ablage der Nachricht nur im Postfach des ursprünglichen Empfängers erzeugt.

Für Nachrichten mit der Versandoption „persönlich“ kann der Nutzer eine Weiterleitung ausschließen. In diesem Fall erfolgt keine Weiterleitung, sondern nur eine Benachrichtigung an die Weiterleitungsadresse über den Eingang einer Nachricht (vgl §5 Absatz 11„De-Mail-G). Andernfalls wird eine Kopie der Nachricht ebenfalls mit Versandoption „persönlich“ an die Weiterleitungsadresse weitergeleitet.

Für Nachrichten mit der Versandoption „Abholbestätigung“ erfolgt keine Weiterleitung, sondern eine Benachrichtigung an die Weiterleitungsadresse.

## 3.1.3.3 Nachsendeauftrag an eine andere De-Mail-Adresse

Von der automatisierten Weiterleitung ist der Nachsendeauftrag an eine andere De-Mail-Adresse abzugrenzen. Innerhalb eines Auflösungsantrags zu seinem De-Mail-Konto (vgl. [TR DM ACM FU]) muss der DMDA dem Nutzer die Möglichkeit anbieten, einen Nachsendeauftrag an eine andere De-Mail-Adresse zu stellen. Alle empfangenen Nachrichten werden während einer festgelegten Übergangszeit an diese weitergeleitet. Bei einem Nachsendeauftrag wird keine Kopie im Postfach des Nutzers abgelegt. Eine ggf. angeforderte Eingangsbestätigung oder Abholbestätigung wird erst durch den Postfachdienst erzeugt, an den die Nachricht nachgesendet worden ist.

## 3.1.3.4 Export von Nachrichten

Der Nutzer muss die Möglichkeit haben, empfangene und versendete Nachrichten und deren Anhänge auf sein lokales System zu exportieren. Der Export erfolgt durch den Postfachdienst auf Anforderung des Nutzers, inkl. des Integritätsschutzes (vgl. Abschnitt 3.2.2).

## 3.1.3.5 Zugriff auf Adressbuch und ÖVD

Über den Postfachdienst kann der Nutzer auf die Kontaktdaten zugreifen, die in dem Adressbuch seines De-Mail-Kontos hinterlegt sind.

Zusätzlich zu dem persönlichen Adressbuch kann der Nutzer auch den ÖVD von De-Mail (siehe [TR DM IT-BInfra FU]) nutzen, in dem die freigegebenen Kontaktdaten der De-Mail-Nutzer veröffentlicht sind.

## 3.1.3.6 Weiterleiten und Beantworten von Nachrichten

Der Nutzer hat die Möglichkeit, eine Nachricht an andere De-Mail-Empfänger weiterzuleiten und diese zu beantworten. Standardmäßig wird die ursprüngliche Nachricht als Anhang einer neuen Nachricht weitergeleitet, sodass die Metadaten der ursprünglichen Nachricht erhalten bleiben. Andere Weiterleitungsformate (z. B. ein „>“ vor jeder Zeile der ursprünglichen Nachricht) kann der Nutzer konfigurieren. Es ergeben sich die gleichen Anforderungen wie für eine neue Nachricht (vgl. Abschnitt 3.1.1).

<!-- page: 11 -->

# 3.1.3.7 Ablage von Nachrichten in Kategorien

Nachrichten können vom Nutzer in eigene Kategorien sortiert werden. Eine Kategorie entspricht einem Ordner, in dem die Nachricht abgelegt werden kann. Die Möglichkeit einer Zuordnung zu mehreren Kategorien kann optional durch den DMDA angeboten werden.

Es ist optional auch möglich, Nachrichten automatisch bei Empfang im Postfach entsprechenden Kategorien zuzuordnen. Eine Administration dieser Regeln erfolgt durch den Nutzer selbst.

# 3.1.3.8 Suchfunktionen für Nachrichten

Der Nutzer muss eine Suchfunktion des Postfachdienstes nutzen können, um Nachrichten innerhalb seines Postfaches aufzufinden. Optional können Anhänge von Nachrichten mit Office- und PDF-Dokumenten durchsucht werden, sofern diese nicht Ende-zu-Ende-verschlüsselt sind.

# 3.1.3.9 Löschen von Nachrichten

Nachrichten dürfen durch den Nutzer nur in einem 2-Stufen-Prozess gelöscht werden können:

1. Stufe: Verschieben der zu löschenden Nachricht in einen Papierkorb, in dem zu löschende Dokumente abgelegt werden.

2. Stufe: Endgültiges und unwiederbringliches Löschen von allen bzw. einzelnen Nachrichten aus dem Papierkorb.

Nachrichten, bei denen sich der Empfänger mit Authentisierungsniveau „hoch“ anmelden muss, um auf die Nachrichten zugreifen zu können, dürfen nur gelöscht werden, wenn sich der Empfänger auf diesem Authentisierungsniveau angemeldet hat. Dies gilt auch für Abholbestätigungen, da sie mit der Versandoption „persönlich“ gekennzeichnet sind, sowie für Nachrichten, für die eine Abholbestätigung ausgestellt wurde/werden soll. Eine Nachricht, für die eine Versand- oder Eingangsbestätigung erteilt worden ist, darf durch den Empfänger mit Authentisierungsniveau „normal“ erst 90 Tage nach ihrem Eingang gelöscht werden können.

# 3.2 Versanddienst

Der Versanddienst stellt zusammen mit dem Postfachdienst sicher, dass Nachrichten von einem De-Mail-Nutzer zu einem anderen De-Mail-Nutzer vertraulich und verbindlich übermittelt werden. Weiterhin ermöglichen beide Dienste, Bestätigungen darüber zu erlangen, ob die Nachricht versendet wurde oder im Postfach des Empfängers eingegangen ist (siehe Abschnitte 3.2.2).

## 3.2.1 Benachrichtigung bei falscher Adressierung oder vollständiger Sperrung

Bei Empfang einer Nachricht an

- eine nicht existierende De-Mail-Adresse oder

• an ein vollständig gesperrtes De-Mail-Konto (vgl. [TR DM ACM FU]),

sendet der Versanddienst eine Fehlermeldung an den Absender. Es darf keine Eingangsbestätigung ausgestellt werden.

## 3.2.2 Transport von Nachrichten innerhalb von De-Mail

Die Übermittlung der Nachrichten vom Postfachdienst des Absenders zum Postfachdienst des Empfängers erfolgt innerhalb von De-Mail ausschließlich über sichere Transportkanäle (vgl. [TR DM IS GS] bzw. [TR DM IS 27001]).

<!-- page: 12 -->

![Figure](images/image_000001_c769d79e68834726.png)

Unmittelbar nach Entgegennahme der Nachricht vom Sender überprüft der Postfachdienst die Nachricht auf Schadsoftware und die übermittelten Metadaten auf Validität. Der DMDA ergänzt weitere Metadaten wie z. B. die aktuelle Zeit und versieht die Nachricht inklusive der Metadaten mit einer Integritätssicherung. Die Metadaten sind der Nachricht eindeutig zugeordnet.

Anschließend wird die Nachricht sowohl für den Postfachdienst des Empfängers als auch für den Postfachdienst des Absenders verschlüsselt. Die so gesicherte Nachricht wird vom Postfachdienst sowohl in das Postfach des Absenders als auch an den Versanddienst des Absenders übertragen.

Der Versanddienst des Absenders übermittelt die gesicherte Nachricht anschließend an den Versanddienst des Empfängers, der prüft, ob er die Nachricht zustellen kann. Im positiven Fall leitet er die Nachricht an den Postfachdienst weiter. Nach Entgegennahme durch den Postfachdienst wird die Nachricht wiederum temporär entschlüsselt und auf Schadsoftware geprüft. Die Nachricht wird im Postfach des Empfängers verschlüsselt abgelegt.

Ein Abruf von Nachrichten durch den Empfänger erfolgt über einen sicheren Transportkanal. Der Postfachdienst prüft hierbei, ob das aktuelle Authentisierungsniveau des Empfängers für den Zugriff auf die konkrete Nachricht ausreicht. Nachfolgend entschlüsselt der Postfachdienst die abgerufene Nachricht, kontrolliert die Integritätssicherung und übermittelt sie an den lokalen Web- oder Nachrichten-Client.

## 3.3 Versandoptionen

Die Einführung elektronischer Versandoptionen mit einer definierten und standardisierten Anzahl von Produktausprägungen ist eine wesentliche Aufgabe von De-Mail.

Bei dem Versand von Nachrichten innerhalb von De-Mail sind die folgenden Merkmale von wesentlicher Bedeutung:

- Authentizität des Empfängers einer Nachricht

- Authentizität des Absenders einer Nachricht

- Bestätigungen über den jeweiligen Zustand einer Nachricht

- Integritätssicherung von Nachrichten

<!-- page: 13 -->

Die oben aufgeführten Merkmale sind in den nachfolgend beschriebenen Versandoptionen abgebildet.

Alle Versandoptionen müssen vom DMDA angeboten werden. Die Versandoptionen können einzeln auswählbar sein. Der DMDA kann Kombinationen der Versandoptionen anbieten.

In der Bezeichnung muss sichergestellt sein, dass alle Versandoptionen für den Nutzer klar erkennbar sind. Der Nutzer ist bei Kombinationen darüber zu informieren, welche Versandoptionen in diesen enthalten sind.

## 3.3.1 Persönlich

Hiermit kann der Absender zum Ausdruck bringen, dass er besonderen Wert auf den sicheren Zugang seiner Nachricht beim Empfänger selbst legt. Hier muss das erforderliche Authentisierungsniveau des Empfängers „hoch“ sein, um die Nachricht lesen zu können. Um diese Option wählen zu können, muss das Authentisierungsniveau des Absenders ebenfalls „hoch“ sein. Verfügt der Empfänger nicht über das Authentisierungsniveau "hoch", wird die Nachricht von seinem Postfachdienst mit einer Fehlermeldung an den Absender zurückgeschickt.

## 3.3.2 Absenderbestätigt

Hiermit kann der Absender gegenüber dem Empfänger zum Ausdruck bringen, dass er sich zum Absenden der Nachricht sicher angemeldet hat. Um diese Option wählen zu können, muss das Authentisierungsniveau des Absenders „hoch“ sein. Der DMDA des Absenders versieht die Nachricht und die Metadaten mit einer qualifizierten Signatur.

Die Versandoption darf nicht von natürlichen Personen in Kombination mit einer Pseudonym-Adresse verwendet werden können.

## 3.3.3 Versandbestätigung

Hiermit erhält der Absender einen Nachweis über den ordnungsgemäßen Versand seiner Nachricht. Die Versandbestätigung wird vom Versanddienst des Absenders erzeugt und diesem per Nachricht übermittelt.

## 3.3.4 Eingangsbestätigung

Hiermit erhalten Absender und Empfänger einen Nachweis darüber, wann der DMDA des Empfängers die Nachricht im Postfach des Empfängers abgelegt hat. Die Eingangsbestätigung wird vom Postfachdienst des Empfängers erzeugt und dem Absender sowie dem Empfänger der ursprünglichen Nachricht per Nachricht übermittelt.

## 3.3.5 Abholbestätigung

Hiermit erhalten Absender und Empfänger einen Nachweis darüber, wann der DMDA die Nachricht im Postfach des Empfängers abgelegt hat und dass sich der Empfänger nach dem Eingang der Nachricht an seinem De-Mail-Konto mit Authentisierungsniveau „hoch“ angemeldet hat. Die Abholbestätigung wird vom Postfachdienst des Empfängers erzeugt, wenn sich der Empfänger das erste Mal nach dem Ablegen der Nachricht in seinem Postfach mit Authentisierungsniveau „hoch“ anmeldet. Es ist die Nachrichtenoption „persönlich“ zu setzen.

Die Abholbestätigung wird dem Absender sowie dem Empfänger der ursprünglichen Nachricht per Nachricht übermittelt.

Diese Option steht beim Versand nur berechtigten öffentlichen Stellen zur Verfügung. Für den Versand muss der Versender mit dem Authentisierungsniveau „hoch“ angemeldet sein.

<!-- page: 14 -->

Verfügt der Empfänger nicht über die Möglichkeit sich mit dem Authentisierungsniveau „hoch“ anzumelden, wird eine entsprechende Meldungsnachricht erzeugt.

<!-- page: 15 -->

# 4 Besondere nicht-funktionale Anforderungen

## 4.1 Speicherplatz

Jeder Nutzer eines De-Mail-Kontos hat einen Mindest-Speicherplatz (vgl. [TR DM]) zur Verfügung. Die Größenbegrenzung einer Nachricht darf in der Inter-DMDA-Kommunikation nicht unter 45 MiB (brutto) liegen. Dem Nutzer werden damit Nachrichten mit einer Maximalgröße von 20 MiB (netto) ermöglicht.

Der Nutzer muss gewarnt werden, sobald der freie Speicherplatz seines Postfaches nur noch über weniger als 10% des maximalen Speicherplatzes verfügt.

Wenn der Speicherplatz belegt ist, kann der DMDA den Versand weiterer Nachrichten unterbinden. Der Empfang von Nachrichten muss weiterhin möglich sein.

## 4.2 Transportzeiten

Nachrichten, die über den PVD versendet werden, müssen spätestens acht Stunden nach Absendung beim DMDA des Empfängers im Postfach liegen und durch den Empfänger abgerufen werden können. Erfolgt der Versand von Nachrichten an einen Empfänger eines anderen DMDAs, muss der DMDA des Absenders die Nachricht spätestens nach 4 Stunden dem DMDA des Empfängers übermittelt haben.

## 4.3 System-Adressen

In der nachfolgenden Tabelle werden die System-Adressen (siehe [TR DM ACM FU]) aufgelistet, die innerhalb des PVD verwendet werden müssen.

<table><tr><td>Verwendungszweck</td><td>De-Mail-Adresse</td></tr><tr><td>Versandbestätigung</td><td>Versandbestaetigung@</td></tr><tr><td>Eingangsbestätigung</td><td>Eingangsbestaetigung@</td></tr><tr><td>Abholbestätigung</td><td>Abholbestaetigung@</td></tr><tr><td>Warnung vor Schadsoftware</td><td>Schadsoftware-Warnung@</td></tr><tr><td>Meldung</td><td>Meldung@</td></tr></table>

Tabelle 1: Liste der in dem PVD verwendeten System-Adressen

Weitere Adressen können durch den DMDA für eigene Verwendungszwecke selbst definiert werden.

<!-- page: 16 -->

# 5 Datenstrukturen

Im PVD sind insbesondere „Nachrichten“, „Bestätigungsnachrichten“ und „Meldungsnachrichten“ zu unterscheiden.

## 5.1 Nachrichten

Konzeptuell ist von einer Nachricht ein Nachrichtenentwurf als Vorstufe zu einer Nachricht zu unterscheiden. Eine Nachricht, die noch nicht vom Postfachdienst vollständig entgegengenommen und für den Versand vorbereitet worden ist, gilt als Nachrichtenentwurf. Eine Nachricht ist für den Versand vorbereitet, wenn die Metadaten in der Nachricht durch den Postfachdienst (siehe Abschnitt 6, Schritt 29) gesetzt worden sind.

Nachrichten bestehen aus Metadaten und dem Nachrichtentext.

Die Metadaten werden zusammen mit der Nachricht übermittelt und an entsprechender Stelle im Kontrollfluss des PVD ausgewertet. In Abhängigkeit der eingestellten Werte werden die dazu vorgesehenen Aktivitäten ausgeführt. Die Metadaten einer Nachricht sind im folgenden aufgeführt:

<table><tr><td>Nr.</td><td>Bezeichnung</td><td>Werte</td><td>Beschreibung</td></tr><tr><td>1</td><td>Versandbestätigung</td><td>ja / nein</td><td>Dieses Feld entspricht der Versandoption „Versandbestätigung“. Es ist auf „ja“ gesetzt, falls diese Option in Schritt 1 ausgewählt wurde. In diesem Fall generiert der PVD des Absenders eine Versandbestätigung, sobald diese Nachricht versendet worden ist (Schritt 36 ff.).</td></tr><tr><td>2</td><td>Eingangsbestätigung</td><td>ja / nein</td><td>Dieses Feld entspricht der Versandoption „Eingangsbestätigung“. Es ist auf „ja“ gesetzt, falls diese Option in Schritt 1 ausgewählt wurde. In diesem Fall generiert der PVD des Empfängers eine Eingangsbestätigung, sobald diese Nachricht im Postfach des Empfängers abgelegt worden ist (Schritt 67 ff.).</td></tr><tr><td>3</td><td>Abholbestätigung</td><td>ja / nein</td><td>Dieses Feld entspricht der Versandoption „Abholbestätigung“. Es ist auf „ja“ gesetzt, falls diese Option in Schritt 1 ausgewählt wurde. Der Absender muss zum Zeitpunkt des Versendens mit Authentisierungsniveau „hoch“ am De-Mail-Konto angemeldet sein (Prüfung erfolgt in Schritt 19). Eine Abholbestätigung darf nur durch berechtigte öffentliche Stellen angefordert werden (Prüfung erfolgt in Schritt 24).</td></tr></table>

<!-- page: 17 -->

<table><tr><td>Nr.</td><td>Bezeichnung</td><td>Werte</td><td>Beschreibung</td></tr><tr><td></td><td></td><td></td><td>Ist diese Versandoption gesetzt, generiert der PVD des Empfängers eine Abholbestätigung, nachdem diese Nachricht in dessen Postfach abgelegt worden ist und der Nutzer sich das nächste Mal an seinem De-Mail-Konto mit Authentisierungsniveau „hoch“ anmeldet.</td></tr><tr><td>4</td><td>Absenderbestätigt</td><td>ja / nein</td><td>Dieses Feld entspricht der Versandoption „Absenderbestätigt“. Es ist auf „ja“ gesetzt, falls diese Option ausgewählt wurde. Der Absender muss zum Zeitpunkt des Versendens mit Authentisierungsniveau „hoch“ am De-Mail-Konto angemeldet sein (Prüfung erfolgt in Schritt 19).</td></tr><tr><td>5</td><td>Persönlich</td><td>ja / nein</td><td>Dieses Feld entspricht der Versandoption „Persönlich“. Es ist auf „ja“ gesetzt, falls diese Option ausgewählt wurde. Der Empfänger muss zum Zeitpunkt des Abrufs mit Authentisierungsniveau „hoch“ am De-Mail-Konto angemeldet sein (Prüfung erfolgt in Schritt 78). Der Absender muss zum Zeitpunkt des Versendens mit Authentisierungsniveau „hoch“ am De-Mail-Konto angemeldet sein (Prüfung erfolgt in Schritt 19).</td></tr><tr><td>6</td><td>Absender-Adresse</td><td>De-Mail-Adresse</td><td>Die vom Absender in Schritt 2 gewählte De-Mail-Adresse, unter der die Nachricht versendet werden soll (Prüfung der Gültigkeit erfolgt in Schritt 12).</td></tr><tr><td>7</td><td>Empfänger-Adresse(n) (auch für CC, BCC)</td><td>De-Mail-Adresse</td><td>Die vom Absender in Schritt 3 gewählten Empfänger-Adressen, an die die Nachricht versendet werden soll (Prüfung auf Validität in Schritt 15).Hinweis: Nur die eigene BCC-Adresse wird für den jeweiligen BCC-Empfänger innerhalb der Metadaten auf der Empfänger-Seite belassen.</td></tr><tr><td>8</td><td>Betreff</td><td>Text</td><td>Der vom Absender in Schritt 4 angegebene „Betreff“ zur Nachricht.</td></tr><tr><td>9</td><td>Nachrichten-Kennung des Absenders</td><td>Text</td><td>Die vom Absender in Schritt 4 angegebene „Nachrichten-Kennung“ ermöglicht dem Absender, einer Nachricht zusätzlich zum Betreff eine Information mitzugeben. Anhand dieser</td></tr></table>

<!-- page: 18 -->

<table><tr><td>Nr.</td><td>Bezeichnung</td><td>Werte</td><td>Beschreibung</td></tr><tr><td></td><td></td><td></td><td>Kennung kann er andere Nachrichten, die die Nachrichten-Kennung referenzieren, wie z. B. Bestätigungsnachrichten, einem internen Vorgang zuordnen.</td></tr><tr><td>10</td><td>Antwort-Adresse</td><td>De-Mail-Adresse</td><td>Optionale Angabe, an welche De-Mail-Adresse eine Antwort auf diese Nachricht adressiert werden soll (wird in Schritt 3 gesetzt). An diese Adresse werden auch eventuell angeforderte Bestätigungsnachrichten gesendet (Prüfung auf Validität in Schritt 12).</td></tr><tr><td>11</td><td>Authentisierungs-niveau</td><td>normal/hoch</td><td>Das Authentisierungsniveau, mit dem der Absender zum Zeitpunkt des Versendens der Nachricht am De-Mail-Konto angemeldet war (wird in Schritt 29 gesetzt).</td></tr><tr><td>12</td><td>Authentisierungs-Mechanismus</td><td>Text</td><td>Bezeichnung des Authentisierungsmechanismus, mit dem der Absender sich zum Zeitpunkt des Versendens der Nachricht am De-Mail-Konto angemeldet hatte (wird in Schritt 29 gesetzt).Hinweis: Dieses Feld wird im PVD nicht weiter ausgewertet. Es soll jedoch Absendern und Empfängern ermöglichen, sich bilateral auf einen für ein bestimmtes Fachverfahren notwendigen Authentisierungsmechanismus zu verständigen.</td></tr><tr><td>13</td><td>Versanddatum und -zeit</td><td>Datum &amp; Zeit</td><td>Datum und sekundengenaue Zeitangabe für den Zeitpunkt, an dem der Postfachdienst die Nachricht an den Versanddienst weiterleitet (wird in Schritt 29 gesetzt).</td></tr><tr><td>14</td><td>Message-ID</td><td>Text</td><td>Eindeutige Kennung der Nachricht, die vom Postfachdienst generiert wird. Mit dieser Kennung soll es möglich sein, Nachrichten im Rahmen einer Postfach-internen Verwaltung schnell zu referenzieren (wird in Schritt 29 gesetzt).</td></tr><tr><td>15</td><td>De-Mail-Server</td><td>Text</td><td>Eindeutige Bezeichnung des DMDA-Servers, der diese Metadaten erstellt (wird in Schritt 29 gesetzt).</td></tr><tr><td>16</td><td>Nachrichten-Typ</td><td>Bestätigungs-nachricht/ Meldungs-</td><td>In diesem Feld können spezielle Nachrichten, die automatisiert vom Empfänger-System behandelt werden sollen, als solche gekennzeichnet werden</td></tr></table>

<!-- page: 19 -->

<table><tr><td>Nr.</td><td>Bezeichnung</td><td>Werte</td><td>Beschreibung</td></tr><tr><td></td><td></td><td>nachricht/ nicht weiter spezifizierte De-Mail-Nachricht</td><td>(siehe z. B. Schritt 29, Schritt 38, Schritt 56 und Schritt 69). Damit soll verhindert werden, dass der Inhalt aller Nachrichten aufwändig analysiert werden muss, um die entsprechenden Nachrichten zu identifizieren.Innerhalb des PVD sind als spezielle Nachrichten Bestätigungs- und Meldungsnachrichten vorgesehen.</td></tr><tr><td>17</td><td>Hash-Wert / Signatur</td><td>Message Digest / Signatur</td><td>Message Digest, der über die Metadaten-Felder 1 bis 16, sowie über alle Abschnitte des Nachrichtentexts berechnet wird. Der Message Digest wird vom Postfachdienst des Absenders in Schritt 29 erstellt.Falls die Versandoption „Absenderbestätigt“ vom Nutzer gewählt wurde und dieser auch mit Authentisierungsniveau „hoch“ am De-Mail-Konto zum Zeitpunkt des Nachrichtenversandes angemeldet war, wird in Schritt 31 eine qualifizierte Signatur erzeugt und in dem Feld gespeichert.Die Metadaten werden nach Versand durch den Postfachdienst des Absenders im Kontrollfluss des PVD nicht verändert.</td></tr><tr><td>18</td><td>Signaturzertifikat des DMDA</td><td>Signatur</td><td>Dieses Feld wird durch den DMDA nur gesetzt (Schritt 31), falls die Versandoption „Absenderbestätigt“, vom Nutzer gewählt wurde und dieser auch mit Authentisierungsniveau „hoch“ am De-Mail-Konto zum Zeitpunkt des Nachrichtenversandes angemeldet war.Dieses Feld enthält das für die Signatur verwendete Zertifikat des DMDA.</td></tr><tr><td>19</td><td>Empfänger-Adressen für den Transport</td><td>De-Mail-Adresse</td><td>Hinweis: Beim Transport können die Empfänger-Adressen bei Weiterleitungen umgeschrieben werden (vgl. Schritt 50 und Schritt 72). Im Initial-Zustand müssen diese Adressen denen von Nr. 7 entsprechen (erfolgt in Schritt 29).</td></tr><tr><td>20</td><td>Weiterleitungs-Absender</td><td>De-Mail-Adresse</td><td>Dieses Feld wird durch den Postfachdienst des Empfängers nur gesetzt (Schritt 72), falls eine</td></tr></table>

<!-- page: 20 -->

<table><tr><td>Nr.</td><td>Bezeichnung</td><td>Werte</td><td>Beschreibung</td></tr><tr><td></td><td></td><td></td><td>automatische Weiterleitung eingerichtet wurde. Das Feld wird auf die De-Mail-Adresse gesetzt, von der die Nachricht weitergeleitet wird.</td></tr><tr><td>21</td><td>Vollständiger Name des Kontoinhabers</td><td>Nat.Pers.: vollständiger Vor- und Nachname / PseudonymIn stitution: vollständiger Name / Bezeichnung der Institution</td><td>Das Feld enthält bei nat. Personen den Namen und die Vornamen bzw. nur das Pseudonym bei Pseudonymadressen und bei Institutionen den Namen oder die Bezeichnung des Kontoinhabers.</td></tr></table>

Tabelle 2: Metadaten einer Nachricht

Die Metadaten 1 bis 5 („Versandoptionen“) entsprechen den vom Absender einer Nachricht ausgewählten Versandoptionen (vgl. Abschnitt 3.3). Falls ein Nutzer eine Nachricht oder Nachrichtenanhänge (qualifiziert) signiert oder Ende-zu-Ende-verschlüsselt, so werden in diesem Fall die ausgewählten Nachrichten-Teile direkt signiert und/oder verschlüsselt, ohne dies in den Metadaten explizit zu speichern.

Die Metadaten 6 bis 10 („Adressen und Betreff“) werden bei der Erstellung des Nachrichtentwurfs (vgl. Abschnitt 6.1) durch den Nutzer spezifiziert. Die Metadaten 11 bis 19 („interne Verwaltungsdaten“) werden vom Postfachdienst des Absenders erstellt bzw. vordefiniert, wenn aus dem Nachrichtentwurf eine Nachricht geworden ist (Schritt 29 und Schritt 31). Das Metadatum „Weiterleitungs-Absender“ (Feld 20) wird erst vom PVD des jeweiligen Empfängers gesetzt, von dem die Nachricht weitergeleitet wird.

## 5.2 Bestätigungen und Bestätigungsnachrichten

Bestätigungsnachrichten sind Nachrichten, die vom PVD generiert werden, wenn eine Versand-, Eingangs- oder Abholbestätigung angefordert wurde.

Die Inhalte der Bestätigungsnachrichten sind in [TR DM PVD IO] beschrieben.

## 5.3 Meldungen und Meldungsnachrichten

Meldungen sind Informationen des DMDA an den Nutzer, um ihn über bestimmte Ereignisse zu informieren.

Wenn in diesem Dokument von einer „Meldungsnachricht“ gesprochen wird, so ist die Meldung in Form einer Meldungsnachricht zu verschicken. Ist hingegen nur von „Meldung“ die Rede, so kann diese in Abhängigkeit von der Benutzerschnittstelle auch anders verschickt bzw. dargestellt werden.

<!-- page: 21 -->

Die Inhalte einer Meldungsnachricht sind in [TR DM PVD IO] spezifiziert.

<!-- page: 22 -->

# 6 Funktionale Beschreibung

Im Folgenden werden die einzelnen Schritte für das Erstellen, Versenden, Empfangen und Abrufen von Nachrichten mit dem PVD von De-Mail beschrieben. Funktionen, die der Nutzer interaktiv aufrufen kann, wenn er an seinem Postfach angemeldet ist, werden in Abschnitt 7 dargestellt. Die referenzierten Funktionen des Accountmanagements, der Schadsoftwareprüfung und des Zeitdienstes werden in [TR DM ACM FU] und [TR DM IT-BInfra FU] erläutert.

Im Kontrollfluss des PVD werden an verschiedenen Stellen neue Nachrichten, wie z. B. Bestätigungsnachrichten, automatisch erzeugt und an den Empfänger versendet. In diesen Fällen werden die in diesem Abschnitt beschriebenen Schritte für das Erstellen und Versenden von Nachrichten rekursiv durchlaufen. Die die Nachricht erzeugende Stelle wird damit zum Absender einer Nachricht.

Es werden in den nachfolgenden Tabellen die wichtigsten Fehlerfälle dargestellt, die vom DMDA bei dem von ihm angebotenen PVD mindestens zu berücksichtigen sind. Weitere können durch den DMDA hinzugefügt werden. Die Darstellung der Fehlerfälle für den Nutzer kann durch den DMDA gewählt werden.

## 6.1 Erstellen von Nachrichten durch den Absender

Die vorgegebene Reihenfolge für das Erstellen einer Nachricht (Schritt 1 bis Schritt 4) ist beispielhaft zu verstehen.

<table><tr><td>Schritt 1</td><td>Versandoption festlegen</td></tr><tr><td>Kurzbeschreibung</td><td>Der Absender erstellt einen neuen Nachrichtenentwurf und legt die Versandoptionen der Nachricht fest (vgl. Abschnitt 3.3).</td></tr><tr><td>Akteure</td><td>Absender</td></tr><tr><td>Auslöser</td><td>Absender</td></tr><tr><td>Vorbedingung</td><td>Fall a) Der Absender ist am De-Mail-Konto über Web-Schnittstelle angemeldet.Fall b) Der Absender verwendet einen lokalen Nachrichten-Client.</td></tr><tr><td>Input</td><td>Werte der Versandoptionen (ja/nein)Versand-, Eingangs- und/oder AbholbestätigungenPersönlichAbsenderbestätigt</td></tr><tr><td>Ergebnis</td><td>Versandoptionen für den entsprechenden Nachrichtententwurf festgelegt</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Absender erstellt einen neuen Nachrichtententwurf durch die Funktionen „Neue Nachricht“, „Beantworten“ oder „Weiterleiten“</td></tr></table>

<!-- page: 23 -->

<table><tr><td></td><td>• Absender legt die Versandoptionen fest</td></tr><tr><td>Fehlerfälle</td><td></td></tr><tr><td>Schritt 2</td><td>Absender-Adresse auswählen</td></tr><tr><td>Kurzbeschreibung</td><td>Der Absender wählt aus, unter welcher zur Verfügung stehenden Absender-Adresse die Nachricht versendet werden soll.</td></tr><tr><td>Akteure</td><td>Absender</td></tr><tr><td>Auslöser</td><td>Absender</td></tr><tr><td>Vorbedingung</td><td>Fall a) Der Absender ist am De-Mail-Konto über Web-Schnittstelle angemeldet.Fall b) Der Absender verwendet einen lokalen Nachrichten-Client.</td></tr><tr><td>Input</td><td>Default-Absender-Adresse oder Auswahl der ihm zur Verfügung stehenden Absender-Adressen (primäre De-Mail-Adresse bzw. zum De-Mail-Konto zugehörige und gültige Pseudonym-Adressen).</td></tr><tr><td>Ergebnis</td><td>Absender-Adresse festgelegt</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Für Fall a)Absender übernimmt die durch die Applikation angezeigte Default-Absender-Adresse ohne Änderung, oderAbsender wählt aus den zur Verfügung stehenden Kennungen eine Absender-Adresse aus.Für Fall b)Absender übernimmt die durch die Applikation angezeigte Default-Absender-Adresse ohne Änderung, oderAbsender wählt aus den zur Verfügung stehenden Kennungen eine Absender-Adresse aus, oderAbsender editiert die Absender-Adresse frei.Hinweis: Nutzt der Absender einen lokalen Nachrichten-Client, hängt es von diesem ab, ob die Absender-Adresse frei editiert werden kann oder nur vorgegebene ausgewählt werden können.Die ausgewählte Absender-Adresse wird in den Metadaten des Nachrichtentenwurfs gespeichert.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Ungültiges AdressformatFC-02: Keine De-Mail-Adresse</td></tr><tr><td>Schritt 3</td><td>Empfänger-Adressen und optionale Antwort-Adresse angeben</td></tr><tr><td>Kurzbeschreibung</td><td>Der Absender legt die Empfänger der Nachricht durch Angabe der Empfänger-Adressen fest. Weiterhin kann er optional auch eine Antwort-Adresse angeben.</td></tr></table>

<!-- page: 24 -->

<table><tr><td>Akteure</td><td>Absender</td></tr><tr><td>Auslöser</td><td>Absender</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Empfänger-Adressen (De-Mail-Adresse) und Antwort-Adresse (De-Mail-Adresse)</td></tr><tr><td>Ergebnis</td><td>Empfänger-Adressen angegeben</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Absender editiert die Empfängeradressen frei oder wählt sie aus seinem persönlichen Adressbuch oder dem ÖVD (vgl. Funktion 7, Abschnitt 7) ausEmpfänger-Adressen und Antwort-Adresse werden in den Metadaten des Nachrichtentwurfes gespeichert.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Ungültiges Adressformat</td></tr><tr><td>Schritt 4</td><td>Nachrichteninhalt editieren und Anhänge hinzufügen</td></tr><tr><td>Kurzbeschreibung</td><td>Der Absender editiert den Betreff der Nachricht, den Nachrichteninhalt und fügt ggf. Dateianhänge hinzu.</td></tr><tr><td>Akteure</td><td>Absender, DA (optional)</td></tr><tr><td>Auslöser</td><td>Absender</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Nachrichtentext, Dateianhänge</td></tr><tr><td>Ergebnis</td><td>Nachricht editiert und ggf. Dateianhänge hinzugefügt</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Absender editiertden BetreffNachrichten-Kennung (optional)NachrichtentextAbsender fügt Anhänge hinzuvon lokaler Festplateaaus der DA (optional)Daten in Nachrichtentwurf speichern</td></tr><tr><td>Fehlerfälle</td><td></td></tr><tr><td>Schritt 5</td><td>Entscheidungsknoten: Ende-zu-Ende Signatur erwünscht?</td></tr><tr><td>Kurzbeschreibung</td><td>Auswertung, ob der Absender den Nachrichtentwurf elektronisch signieren möchte.</td></tr></table>

<!-- page: 25 -->

<table><tr><td>ja</td><td>Schritt 6</td></tr><tr><td>nein</td><td>Schritt 7</td></tr><tr><td>Schritt 6</td><td>Elektronisch signieren</td></tr><tr><td>Kurzbeschreibung</td><td>Der Absender signiert den Nachrichtentwurf und/oder Anhänge des Nachrichtentwurfs.</td></tr><tr><td>Akteure</td><td>Signaturanwendungskomponente (SAK)</td></tr><tr><td>Auslöser</td><td>Absender</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Nachrichtentwurf</td></tr><tr><td>Ergebnis</td><td>Signierter Nachrichtentwurf</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Übergabe der zu signierenden Informationen an eine SAKSignieren des Nachrichtentwurfs innerhalb der SAKIntegration der signierten Nachrichtenbestandteile und der Signatur in den Nachrichtentwurf</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Warnung: Versenden der Adresse unter einer Pseudonym-Adresse, Zertifikatsinformationen können weitere Informationen zur Person enthalten.FC-02: Keine SAK gefundenFC-03: Keine gültige SSEE gefunden</td></tr><tr><td>Schritt 7</td><td>Entscheidungsknoten: Ende-zu-Ende-Verschlüsselung erwünscht?</td></tr><tr><td>Kurzbeschreibung</td><td>Auswertung, ob der Absender den Nachrichtentwurf Ende-zu-Ende-verschlüsseln möchte.</td></tr><tr><td>ja</td><td>Schritt 8</td></tr><tr><td>nein</td><td>Schritt 9</td></tr><tr><td>Schritt 8</td><td>Nachrichtentwurf verschlüsseln</td></tr><tr><td>Kurzbeschreibung</td><td>Der Absender verschlüsselt den Nachrichtentwurf für die Empfänger.</td></tr><tr><td>Akteure</td><td>Absender</td></tr><tr><td>Auslöser</td><td>Absender</td></tr><tr><td>Vorbedingung</td><td>Der Absender hat die Empfänger-Adressen angegeben und den Nachrichtentwurf ggf. signiert.Die Zertifikate der Empfänger liegen dem Absender über das persönliche Adressbuch oder den ÖVD vor.</td></tr><tr><td>Input</td><td>Nachrichtentwurf</td></tr><tr><td>Ergebnis</td><td>Verschlüsselter Nachrichtentwurf</td></tr></table>

<!-- page: 26 -->

<table><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Der zu verschlüsselnde Nachrichtenentwurf inklusive der Dateianhänge wird an eine Verschlüsselungsfunktion übergeben.Die Verschlüsselungsfunktion sucht die Zertifikate der Empfänger im persönlichen Adressbuch und/oder dem ÖVD.Die Zertifikate werden hinsichtlich der Vertrauenswürdigkeit und der Gültigkeit verifiziert.Es werden die symmetrischen Verschlüsselungsschlüssel generiert.Der Nachrichtentext des Nachrichtenentwurfs wird mit dem Verschlüsselungsschlüssel verschlüsselt.Der Verschlüsselungsschlüssel wird mit den öffentlichen Schlüsseln des Absenders und der Empfänger verschlüsselt.Der symmetrische Verschlüsselungsschlüssel wird sicher gelöscht.Die Verschlüsselungsinformationen und die verschlüsselten Nachrichtenbestandteile werden in den Nachrichtenentwurf eingebettet.Der zu verschlüsselnde Inhalt wird verworfen.Hinweis: Die Generierung des Verschlüsselungsschlüssels und die Verschlüsselung des Nachrichtenentwurfs müssen auf dem System des Nutzers erfolgen. Der zu verschlüsselnde Nachrichtenentwurf darf nicht auf dem DMDA-Server temporär zwischengespeichert werden.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Kein Zertifikat gefundenFC-02: Zertifikat nicht vertrauenswürdigFC-03: Zertifikat ungültig</td></tr><tr><td>Schritt 9</td><td>Nachrichtenentwurf an Postfachdienst Absender versenden</td></tr><tr><td>Kurzbeschreibung</td><td>Der Nachrichtenentwurf wird vom Web- oder Nachrichten-Client des Absenders zu dessen Postfachdienst gesendet.</td></tr><tr><td>Akteure</td><td>Absender, Postfachdienst Absender</td></tr><tr><td>Auslöser</td><td>Absender</td></tr><tr><td>Vorbedingung</td><td>Absender an seinem De-Mail-Konto angemeldetSicherer Kanal zwischen Client des Nutzers und dem Postfachdienst des Absenders aufgebaut</td></tr><tr><td>Input</td><td>Nachrichtenentwurf</td></tr><tr><td>Ergebnis</td><td>Nachrichtenentwurf ist zum Postfachdienst des Absenders abgeschickt</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Nachrichtenentwurf wird vom zum Postfachdienst übermittelt</td></tr></table>

<!-- page: 27 -->

<table><tr><td>Fehlerfälle</td><td>FC-01: Nutzer nicht am De-Mail-Konto angemeldetFC-02: Absender nicht autorisiert, Nachrichten zu verschicken (z.B. De-Mail-Konto gesperrt)FC-03: Postfachdienst hat Nachrichtentwurf nicht vollständig angenommen</td></tr></table>

Tabelle 3: Schritte zum Erstellen von Nachrichten

# 6.2 Entgegennahme von Nachrichten durch Postfachdienst des Absenders

<table><tr><td>Schritt 10</td><td>Nachrichtentwurf vom Absender empfangen</td></tr><tr><td>Kurzbeschreibung</td><td>Der Postfachdienst des Absenders empfängt den Nachrichtentwurf vom System des Absenders.</td></tr><tr><td>Akteure</td><td>Postfachdienst Absender</td></tr><tr><td>Auslöser</td><td>Absender</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Nachrichtentwurf</td></tr><tr><td>Ergebnis</td><td>Nachrichtentwurf vom Postfachdienst angenommen</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Nachrichtentwurf wird vom Postfachdienst empfangenPrüfen, ob Nachricht syntaktisch korrekt ist</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Nachrichtentwurf nicht vollständig übertragenFC-02: Nachricht enthält syntaktische Fehler</td></tr><tr><td>Schritt 11</td><td>Nachrichtentwurf im Postausgang ablegen</td></tr><tr><td>Kurzbeschreibung</td><td>Der Nachrichtentwurf wird vom Postfachdienst im Postausgang des Absender-Postfaches abgelegt.</td></tr><tr><td>Akteure</td><td>Postfachdienst Absender</td></tr><tr><td>Auslöser</td><td>Postfachdienst Absender</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Nachrichtentwurf</td></tr><tr><td>Ergebnis</td><td>Nachrichtentwurf im Postausgang</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Nachrichtentwurf wird im Postausgang des Absender-Postfaches abgelegt.</td></tr></table>

<!-- page: 28 -->

<table><tr><td>Fehlerfälle</td><td>FC-01: Kapazitätsgrenze des Absender-Postfaches erreicht</td></tr><tr><td>Schritt 12</td><td>Prüfung Absender-Adresse</td></tr><tr><td>Kurzbeschreibung</td><td>Prüfung, ob die im Nachrichtenentwurf angegebene Absender-Adresse dem De-Mail-Konto zugeordnet ist.</td></tr><tr><td>Akteure</td><td>Postfachdienst Absender, Account-Dienst</td></tr><tr><td>Auslöser</td><td>Postfachdienst Absender</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Nachrichtenentwurf</td></tr><tr><td>Ergebnis</td><td>Ergebnis der Prüfung (ok / nicht ok)</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Unter Zuhilfenahme des De-Mail-Kontos, an dem der Absender angemeldet ist, werden die dem De-Mail-Konto zugeordneten De-Mail-Adresse ermittelt.Absender-Adresse (Nr. 6) des Nachrichtenentwurfs prüfen, ob diese dem De-Mail-Konto zugeordnet ist.Prüfung, ob die optionale Antwort-Adresse (Nr. 10) eine De-Mail-Adresse ist.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Antwort-Adresse ist keine De-Mail-Adresse</td></tr><tr><td>Schritt 13</td><td>Entscheidungsknoten: Prüfung OK?</td></tr><tr><td>Kurzbeschreibung</td><td>Ergebnis der Prüfung, ob Absender-Adresse dem De-Mail-Konto des Absenders zugeordnet ist.</td></tr><tr><td>ja</td><td>Schritt 15</td></tr><tr><td>nein</td><td>Schritt 14</td></tr><tr><td>Schritt 14</td><td>Meldung an Absender</td></tr><tr><td>Kurzbeschreibung</td><td>Der Postfachdienst erzeugt eine Meldung für den Absender, dass in seinem Nachrichtenentwurf eine ihm nicht zugeordnete Absender-Adresse gefunden wurde.</td></tr><tr><td>Akteure</td><td>Postfachdienst Absender</td></tr><tr><td>Auslöser</td><td>Postfachdienst Absender</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Prüfergebnis aus Schritt 12</td></tr><tr><td>Ergebnis</td><td>Meldung</td></tr><tr><td>Nachbedingung</td><td>Anhalten</td></tr><tr><td>Ablauf</td><td>Meldung an den NutzerNachrichtenentwurf löschen und aus Postausgang entfernen</td></tr></table>

<!-- page: 29 -->

<table><tr><td>Fehlerfälle</td><td>FC-01: Meldung konnte nicht abgesendet/dargestellt werden.</td></tr><tr><td>Schritt 15</td><td>Prüfung der Empfänger-Adressen</td></tr><tr><td>Kurzbeschreibung</td><td>Prüfung des Nachrichtenentwurfs, ob die dort eingetragenen Empfänger-Adressen De-Mail-Adressen sind.</td></tr><tr><td>Akteure</td><td>Postfachdienst Absender</td></tr><tr><td>Auslöser</td><td>Postfachdienst Absender</td></tr><tr><td>Vorbedingung</td><td>Es sind Empfänger im Nachrichtenentwurf angegeben.</td></tr><tr><td>Input</td><td>Nachrichtenentwurf</td></tr><tr><td>Ergebnis</td><td>Ergebnis der Prüfung (ok / nicht ok)</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Prüfen, ob jede Empfänger-Adresse eine De-Mail-Adresse ist</td></tr><tr><td>Fehlerfälle</td><td></td></tr><tr><td>Schritt 16</td><td>Entscheidungsknoten: Prüfung OK?</td></tr><tr><td>Kurzbeschreibung</td><td>Ergebnis der Empfänger-Adressen-Prüfung auswerten</td></tr><tr><td>ja</td><td>Schritt 18</td></tr><tr><td>nein</td><td>Schritt 17</td></tr><tr><td>Schritt 17</td><td>Meldung an Absender</td></tr><tr><td>Kurzbeschreibung</td><td>Der Postfachdienst erzeugt eine Meldung für den Absender, dass in seinem Nachrichtenentwurf Empfänger außerhalb von De-Mail adressiert sind.</td></tr><tr><td>Akteure</td><td>Postfachdienst Absender</td></tr><tr><td>Auslöser</td><td>Postfachdienst Absender</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Prüfergebnis aus Schritt 15</td></tr><tr><td>Ergebnis</td><td>Meldung</td></tr><tr><td>Nachbedingung</td><td>Anhalten</td></tr><tr><td>Ablauf</td><td>• Meldung an den Nutzer• Nachrichtenentwurf löschen und aus Postausgang entfernen</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Meldung konnte nicht abgesendet/dargestellt werden</td></tr><tr><td>Schritt 18</td><td>Aktuelles Authentisierungsniveau des Absenders ermitteln</td></tr><tr><td>Kurzbeschreibung</td><td>Das aktuelle Authentisierungsniveau des Absenders wird ermittelt.</td></tr><tr><td>Akteure</td><td>Postfachdienst Absender, Account-Dienst</td></tr><tr><td>Auslöser</td><td>Postfachdienst Absender</td></tr><tr><td>Vorbedingung</td><td></td></tr></table>

<!-- page: 30 -->

<table><tr><td>Input</td><td>Nutzer-Kennung des De-Mail-Kontos, Nachrichtentwurf</td></tr><tr><td>Ergebnis</td><td>Aktuelles Authentisierungsniveau des Absenders</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>De-Mail-Konto ermittelnAnfrage an Account-Dienst, welches aktuelle Authentisierungsniveau der Absender besitzt</td></tr><tr><td>Fehlerfälle</td><td></td></tr><tr><td>Schritt 19</td><td>Entscheidungsknoten: Authentisierungsniveau für Versandoptionen OK?</td></tr><tr><td>Kurzbeschreibung</td><td>Wert für Versandoption „Absenderbestätigt“ aus Metadaten des Nachrichtenentwurfs ermittelnWert für Versandoption „Persönlich“ aus Metadaten des Nachrichtenentwurfs ermittelnWert für Versandoption „Abholbestätigung“ aus Metadaten des Nachrichtenentwurfs ermittelnPrüfung, ob die Versandoption „Abholbestätigung“, „Absenderbestätigt“ und/oder „Persönlich“ im Nachrichtenentwurf gewählt wurde und ob in diesem Fall das Authentisierungsniveau des Absenders „hoch“ ist.</td></tr><tr><td>ja</td><td>Schritt 21</td></tr><tr><td>nein</td><td>Schritt 20</td></tr><tr><td>Schritt 20</td><td>Meldung an Absender: „Versandoptionen „Abholbestätigung“, „Absenderbestätigt“ und „Persönlich“ erfordern Authentisierungsniveau „hoch“</td></tr><tr><td>Kurzbeschreibung</td><td>Der Postfachdienst erzeugt eine Meldung für den Absender mit der Aufforderung, sich mit Authentisierungsniveau „hoch“ am De-Mail-Konto anzumelden.</td></tr><tr><td>Akteure</td><td>Postfachdienst Absender</td></tr><tr><td>Auslöser</td><td>Postfachdienst Absender</td></tr><tr><td>Vorbedingung</td><td>Prüfung Versandoption „Abholbestätigung“, „Absenderbestätigt“ / „Persönlich“ nicht ok</td></tr><tr><td>Input</td><td>Nachrichtentwurf</td></tr><tr><td>Ergebnis</td><td>Meldung</td></tr><tr><td>Nachbedingung</td><td>Anhalten</td></tr><tr><td>Ablauf</td><td>Meldung an den NutzerNachrichtentwurf löschen und aus Postausgang entfernen</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Meldung konnte nicht abgesendet/dargestellt werden</td></tr><tr><td>Schritt 21</td><td>Entscheidungsknoten: Prüfung, ob Pseudonym-Adresse als Absender</td></tr></table>

<!-- page: 31 -->

<table><tr><td></td><td>gewählt und Versandoption „Absenderbestätigt“?</td></tr><tr><td>Kurzbeschreibung</td><td>Wert für Versandoption „Absenderbestätigt“ aus Metadaten des Nachrichtenentwurfs ermittelnWert für Absenderadresse aus Metadaten des Nachrichtenentwurfs ermittelnPrüfung, ob Pseudonym-Adresse als Absender gewählt und Versandoption „Absenderbestätigt“?</td></tr><tr><td>ja</td><td>Schritt 22</td></tr><tr><td>nein</td><td>Schritt 23</td></tr><tr><td>Schritt 22</td><td>Meldung an Absender: Versandoption „Absenderbestätigt“ kann nicht in Kombination mit einer Pseudonymadresse verwendet werden.</td></tr><tr><td>Kurzbeschreibung</td><td>Der Postfachdienst erzeugt eine Meldung für den Absender mit dem Hinweis, dass die Versandoption „Absenderbestätigt“ nicht in Kombination mit einer Pseudonymadresse verwendet werden kann.</td></tr><tr><td>Akteure</td><td>Postfachdienst Absender</td></tr><tr><td>Auslöser</td><td>Postfachdienst Absender</td></tr><tr><td>Vorbedingung</td><td>Pseudonym-Adresse als Absender gewählt und Versandoption „Absenderbestätigt“</td></tr><tr><td>Input</td><td>Nachrichtenentwurf</td></tr><tr><td>Ergebnis</td><td>Meldung</td></tr><tr><td>Nachbedingung</td><td>Anhalten</td></tr><tr><td>Ablauf</td><td>Meldung an den NutzerNachrichtenentwurf löschen und aus Postausgang entfernen</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Meldung konnte nicht abgesendet/dargestellt werden</td></tr><tr><td>Schritt 23</td><td>Prüfung der Berechtigung zur Nutzung Versandoption „Abholbestätigung“</td></tr><tr><td>Kurzbeschreibung</td><td>Prüfung des Nachrichtenentwurfs, ob eine Berechtigung zur Nutzung der Versandoption Abholbestätigung für den Nutzer besteht</td></tr><tr><td>Akteure</td><td>Postfachdienst Absender, Account-Dienst</td></tr><tr><td>Auslöser</td><td>Postfachdienst Absender</td></tr><tr><td>Vorbedingung</td><td>Es ist die Versandoption „Abholbestätigung“ im Nachrichtenentwurf angegeben.</td></tr><tr><td>Input</td><td>Nachrichtenentwurf</td></tr><tr><td>Ergebnis</td><td>Ergebnis der Prüfung (ok / nicht ok)</td></tr><tr><td>Nachbedingung</td><td></td></tr></table>

<!-- page: 32 -->

<table><tr><td>Ablauf</td><td>Prüfen, ob die Nutzung der Versandoption „Abholbestätigung“ durch den Nutzer möglich ist (vgl. [TR DM ACM FU])</td></tr><tr><td>Fehlerfälle</td><td></td></tr><tr><td>Schritt 24</td><td>Entscheidungsknoten: Berechtigung zur Nutzung der Versandoption „Abholbestätigung“ OK?</td></tr><tr><td>Kurzbeschreibung</td><td>Ergebnis der Berechtigung zur Nutzung der Versandoption „Abholbestätigung“ auswerten.</td></tr><tr><td>ja</td><td>Schritt 26</td></tr><tr><td>nein</td><td>Schritt 25</td></tr><tr><td>Schritt 25</td><td>Meldung an Absender: „Versandoption „Abholbestätigung“ nicht gestattet</td></tr><tr><td>Kurzbeschreibung</td><td>Der Postfachdienst erzeugt eine Meldung für den Absender, dass die Nutzung der Versandoption „Abholbestätigung“ aufgrund der Berechtigungen nicht möglich ist</td></tr><tr><td>Akteure</td><td>Postfachdienst Absender</td></tr><tr><td>Auslöser</td><td>Postfachdienst Absender</td></tr><tr><td>Vorbedingung</td><td>Berechtigung zur Nutzung der Versandoption „Abholbestätigung“ nicht OK</td></tr><tr><td>Input</td><td>Nachrichtenentwurf</td></tr><tr><td>Ergebnis</td><td>Meldung</td></tr><tr><td>Nachbedingung</td><td>Anhalten</td></tr><tr><td>Ablauf</td><td>Meldung an den NutzerNachrichtenentwurf löschen und aus Postausgang entfernen</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Meldung konnte nicht abgesendet/dargestellt werden</td></tr><tr><td>Schritt 26</td><td>Auf Nachrichtenbegrenzung und Schadsoftware prüfen</td></tr><tr><td>Kurzbeschreibung</td><td>Hat der Absender sich nur mit dem Authentisierungsniveau „normal“ am Postfachdienst angemeldet, so kann er nur eine begrenzte Anzahl von Nachrichten in einem bestimmten Zeitraum versenden (vgl. 3.1.1.1)Danach erfolgt eine Prüfung auf Schadsoftware.</td></tr><tr><td>Akteure</td><td>Postfachdienst Absender, Account-Dienst, Schadsoftware-Dienst</td></tr><tr><td>Auslöser</td><td>Postfachdienst Absender</td></tr><tr><td>Vorbedingung</td><td>Prüfung der Berechtigung bei Nutzung der Versandoption „Abholbestätigung“ OK</td></tr><tr><td>Input</td><td>Nachrichtenentwurf</td></tr><tr><td>Ergebnis</td><td>Ergebnis der Schadsoftware-Prüfung</td></tr><tr><td>Nachbedingung</td><td></td></tr></table>

<!-- page: 33 -->

<table><tr><td>Ablauf</td><td>Falls Authentisierungsniveau des Absenders „normal“, dannAnzahl der versendeten Nachrichten für den vergangenen Zeitraum bestimmen,Prüfen, ob noch weitere Nachrichten mit Authentisierungsniveau „normal“ verschickt werden können (vgl. Abschnitt 3.1.1.1.).Nachrichtenentwurf an Schadsoftware-Dienst übergeben (s. a. Funktion 2, Abschnitt 7).</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Nachrichtenentwurf nicht prüfbar</td></tr><tr><td>Schritt 27</td><td>Entscheidungsknoten: Prüfung OK?</td></tr><tr><td>Kurzbeschreibung</td><td>Ergebnis der Schadsoftware-Prüfung auswerten</td></tr><tr><td>ja</td><td>Schritt 29</td></tr><tr><td>nein</td><td>Schritt 28</td></tr><tr><td>Schritt 28</td><td>Meldung an Absender</td></tr><tr><td>Kurzbeschreibung</td><td>Der Postfachdienst erzeugt eine Meldung dasszum aktuellen Zeitpunkt keine Nachrichten mit Authentisierungsniveau „normal“ versenden darf oderin seinem Nachrichtenentwurf Schadsoftware gefunden wurde.</td></tr><tr><td>Akteure</td><td>Postfachdienst Absender</td></tr><tr><td>Auslöser</td><td>Postfachdienst Absender</td></tr><tr><td>Vorbedingung</td><td>Schadsoftware-Prüfung durchgeführt</td></tr><tr><td>Input</td><td>Ergebnis der Schadsoftware-Prüfung</td></tr><tr><td>Ergebnis</td><td>Meldung</td></tr><tr><td>Nachbedingung</td><td>Anhalten</td></tr><tr><td>Ablauf</td><td>Meldung an den NutzerDie Nachricht ist in einen dafür vorgesehenen Ordner zu verschieben oder der Nachrichtentwurf ist zu löschen und aus dem Postausgang zu entfernen</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Meldung konnte nicht abgesendet/dargestellt werden</td></tr><tr><td>Schritt 29</td><td>Metadaten setzen und Integrität sichern</td></tr><tr><td>Kurzbeschreibung</td><td>Die Metadaten in dem Nachrichtentwurf, die nicht durch den Nutzer vorgegeben werden, werden durch den Postfachdienst ausgefüllt.Anschließend wird der Hash-Wert zum Nachrichtentwurf berechnet und in den Metadaten gespeichert.</td></tr><tr><td>Akteure</td><td>Postfachdienst Absender, Zeitdienst, Account-Dienst</td></tr><tr><td>Auslöser</td><td>Postfachdienst Absender</td></tr></table>

<!-- page: 34 -->

<table><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Nachrichtentwurf</td></tr><tr><td>Ergebnis</td><td>Aktuelle Metadaten in der Nachricht gesetzt</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Falls Empfänger mit BCC adressiert werden, müssen in diesem Schritt a) die BCC-Empfänger-Adressen aus Element &lt;Empfänger-Adresse(n)&gt; (Nr. 7) und Element &lt;Empfänger-Adressen für den Transport&gt; (Nr. 19) entfernt werden, sowie b) für die BCC-Empfänger-Adressen jeweils eigene Nachrichten mit eigener eindeutiger Message-ID in Element &lt;Message-ID&gt; (Nr. 14) generiert werden (siehe nachfolgende Beschreibung).Hinweis: Dieses Vorgehen ermöglicht, dass die BCC-Empfänger für die über TO und CC adressierten Empfänger nicht erkennbar sind, und trotzdem die Hash-Werte für jeden Nachrichten-Empfänger korrekt erstellt werden.Folgende Metadaten werden vom Postfachdienst in der Nachricht gesetzt:Zeit in Element &lt;Versanddatum und –Zeit&gt; (Nr. 13) der Metadaten schreiben.Aktuelles Authentisierungsniveau in Element &lt;Authentisierungsniveau&gt; (Nr. 11) schreiben.Aktuellen Authentisierungs-Mechanismus in Element &lt;Authentisierungs-Mechanismus&gt; (Nr. 12) schreiben.Name des aktuellen Servers in Element &lt;De-Mail-Server&gt; (Nr. 15) schreiben.Empfänger-Adressen aus dem Element &lt;Empfänger-Adresse(n)&gt; (Nr. 7) in das Element &lt;Empfänger-Adressen für den Transport&gt; (Nr. 19) schreiben.In Element &lt;Nachrichten-Typ&gt; (Nr. 16) den Typ der Nachricht setzen.Eindeutige Message-ID generieren und in Element &lt;Message-ID&gt; (Nr. 14) schreiben.Hash-Wert über Metadaten Nr. 1 bis Nr. 16 und Nachrichtentext berechnen und in Element &lt;Hash-Wert&gt; (Nr. 17) schreiben.Hinweis: Mit dem Setzen der Metadaten innerhalb des Nachrichtenentwurfes wird aus diesem eine Nachricht.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Keine De-Mail-Zeit ermittelbar</td></tr><tr><td>Schritt 30</td><td>Entscheidungsknoten: Nachricht signieren?</td></tr><tr><td>Kurzbeschreibung</td><td>Prüfung, ob die Nachricht signiert verschickt werden soll. Dies ist der Fall,</td></tr></table>

<!-- page: 35 -->

<table><tr><td></td><td>wenn• die Versandoption „absenderbestätigt“ gesetzt ist oder• es sich um eine Bestätigungsnachricht handelt</td></tr><tr><td>ja</td><td>Schritt 31</td></tr><tr><td>nein</td><td>Schritt 32</td></tr><tr><td>Schritt 31</td><td>Signatur durch DMDA</td></tr><tr><td>Kurzbeschreibung</td><td>Der DMDA signiert den Hash-Wert (Nr. 17) in den Metadaten. der Nachricht, dass er diese Nachricht vom Absender unverändert entgegengenommen hat, dieser mit Authentisierungsniveau „hoch“ am De-Mail-Konto angemeldet war und die Versandoption „Absenderbestätigt“ gewählt hat.</td></tr><tr><td>Akteure</td><td>Postfachdienst Absender</td></tr><tr><td>Auslöser</td><td>Postfachdienst Absender</td></tr><tr><td>Vorbedingung</td><td>Versandoption „Absenderbestätigte“ Nachricht vom Absender gewählt oder es handelt sich um eine Bestätigungsnachricht</td></tr><tr><td>Input</td><td>Nachricht</td></tr><tr><td>Ergebnis</td><td>Qualifizierte elektronische Signatur über Hash-Wert (Nr. 17) in Element &lt;Signatur des DMDA&gt; (Nr. 18) der Metadaten der Nachricht gespeichert.</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>• Hash-Wert aus Metadaten (Nr. 17) der Nachricht mit einer qualifizierten elektronischen Signatur signieren.• Signatur in Feld &lt;Signatur des DMDA&gt; (Nr. 18) der Metadaten der Nachricht speichern.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Signatur konnte nicht erstellt werden.</td></tr><tr><td>Schritt 32</td><td>Nachrichteninhalt verschlüsseln</td></tr><tr><td>Kurzbeschreibung</td><td>Die Nachricht wird ohne Metadaten an den eigenen (sendenden) und den empfangenden DMDA verschlüsselt.</td></tr><tr><td>Akteure</td><td>Postfachdienst Absender</td></tr><tr><td>Auslöser</td><td>Postfachdienst Absender</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Nachricht, Verschlüsselungsschlüssel des eigenen und des empfangenden DMDA</td></tr><tr><td>Ergebnis</td><td>Verschlüsselte Nachricht</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>• Nachricht mit Verschlüsselungsschlüssel des Empfänger-DMDA und des Absender-DMDA verschlüsseln</td></tr></table>

<!-- page: 36 -->

<table><tr><td></td><td>Nicht-verschlüsselte Nachricht wird durch verschlüsselte Nachricht ersetztLöschen der nicht-verschlüsselten Nachricht</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Verschlüsselung nicht durchführbar</td></tr><tr><td>Schritt 33</td><td>Nachricht an Versanddienst Absender übermitteln</td></tr><tr><td>Kurzbeschreibung</td><td>Die (verschlüsselte) Nachricht wird vom Postfachdienst des Absenders zum Versanddienst des Absenders übermittelt.</td></tr><tr><td>Akteure</td><td>Postfachdienst Absender, Versanddienst Absender</td></tr><tr><td>Auslöser</td><td>Postfachdienst Absender</td></tr><tr><td>Vorbedingung</td><td>Sicherer Kommunikationskanal zwischen Postfachdienst und Versanddienst</td></tr><tr><td>Input</td><td>Nachricht</td></tr><tr><td>Ergebnis</td><td>Nachricht zum Versanddienst gesendet</td></tr><tr><td>Nachbedingung</td><td>Anhalten</td></tr><tr><td>Ablauf</td><td>Nachricht wird vom Postfachdienst des Absenders zum Versanddienst des Absenders übermittelt.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Versanddienst hat Nachricht nicht vollständig angenommen.</td></tr><tr><td>Schritt 34</td><td>Nachricht als gesendet kennzeichnen</td></tr><tr><td>Kurzbeschreibung</td><td>Nach erfolgreicher Übermittlung der Nachricht vom Postfachdienst zum Versanddienst wird sie im Postfach des Senders als „gesendet“ gekennzeichnet.</td></tr><tr><td>Akteure</td><td>Postfachdienst Absender</td></tr><tr><td>Auslöser</td><td>Postfachdienst Absender</td></tr><tr><td>Vorbedingung</td><td>Erfolgreiche Übermittlung der Nachricht vom Postfachdienst zum Versanddienst.</td></tr><tr><td>Input</td><td>Nachricht</td></tr><tr><td>Ergebnis</td><td>Nachricht als gesendet gekennzeichnet</td></tr><tr><td>Nachbedingung</td><td>Anhalten</td></tr><tr><td>Ablauf</td><td>Nachricht als „gesendet“ kennzeichnen</td></tr><tr><td>Fehlerfälle</td><td></td></tr></table>

Tabelle 4: Schritte zum Versenden von Nachrichten

# 6.3 Transport von Nachrichten durch Versanddienst des Absenders

<table><tr><td>Schritt 35</td><td>Nachricht vom Postfachdienst des Absenders entgegennehmen</td></tr><tr><td>Kurzbeschreibung</td><td>Nachricht wird vom Postfachdienst des Absenders entgegengenommen.</td></tr></table>

<!-- page: 37 -->

<table><tr><td>Akteure</td><td>Versanddienst Absender, Postfachdienst Absender</td></tr><tr><td>Auslöser</td><td>Postfachdienst Absender</td></tr><tr><td>Vorbedingung</td><td>Schritt 33sicherer Kommunikationskanal zwischen Postfachdienst und Versanddienst</td></tr><tr><td>Input</td><td>Nachricht</td></tr><tr><td>Ergebnis</td><td>Nachricht vom Postfachdienst des Absenders entgegennehmen</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Nachricht wird entgegengenommen</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Nachricht nicht vollständig übertragen</td></tr><tr><td>Schritt 36</td><td>Prüfung, ob Versandbestätigung erstellt werden soll</td></tr><tr><td>Kurzbeschreibung</td><td>Metadaten der Nachricht auswerten, ob eine Versandbestätigung angefordert wurde. Im Rahmen von automatisierten Weiterleitungen und Nachsendeaufträgen darf keine erneute Versandbestätigung erstellt werden, da eine Versandbestätigung nur vom ursprünglichen Absender angefordert werden soll.</td></tr><tr><td>Akteure</td><td>Versanddienst Absender</td></tr><tr><td>Auslöser</td><td>Versanddienst Absender</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Nachricht</td></tr><tr><td>Ergebnis</td><td>Versandbestätigung erstellen / nicht erstellen</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Wert für Versandoption „Versandbestätigung“ ermittelnPrüfung, ob Empfänger-Adresse in den Elementen &lt;Empfänger-Adresse(n)&gt; (Nr.) und &lt;Empfänger-Adressen für den Transport&gt; (Nr.) unterschiedlich sind,dann ist Nachricht ein Nachsendeauftrag oder Weiterleitung und es wird keine Versandbestätigung erstellt</td></tr><tr><td>Fehlerfall</td><td></td></tr><tr><td>Schritt 37</td><td>Entscheidungsknoten: Versandbestätigung?</td></tr><tr><td>Kurzbeschreibung</td><td>Metadaten der Nachricht auswerten, ob eine Versandbestätigung angefordert wurde.Hinweis: Im Rahmen von automatisierten Weiterleitungen (siehe Schritt 70) und Nachsendeaufträgen (siehe Schritt 50) darf keine erneute Versandbestätigung erstellt werden, da eine Versandbestätigung nur vom ursprünglichen Absender angefordert werden soll.</td></tr><tr><td>ja</td><td>Schritt 38</td></tr></table>

<!-- page: 38 -->

<table><tr><td>nein</td><td>Schritt 40</td></tr><tr><td>Schritt 38</td><td>Versandbestätigung erstellen</td></tr><tr><td>Kurzbeschreibung</td><td>Vom Versanddienst des Absenders wird eine Versandbestätigung erstellt.</td></tr><tr><td>Akteure</td><td>Versanddienst Absender</td></tr><tr><td>Auslöser</td><td>Versanddienst Absender</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Nachricht</td></tr><tr><td>Ergebnis</td><td>Bestätigungsnachricht</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Versandbestätigung erzeugen (siehe Abschnitt 5)Bestätigungsnachricht auf Grundlage der Versandbestätigung erstellenEs werden keine Versandoptionen gesetzt, nur falls in der ursprünglichen Nachricht die Versandoption „Persönlich“ gesetzt war, wird auch die Bestätigungsnachricht mit der Versandoption „Persönlich“ versendet.Empfänger-Adresse ist auf die Absender-Adresse bzw. falls angegeben, auf die Antwort-Adresse, der ursprünglichen Nachricht zu setzenElement &lt;Nachrichten-Kennung des Absenders&gt; (Nr. 9) von der ursprünglichen Nachricht in die Bestätigungsnachricht übernehmen.Absender-Adresse ist auf die System-Adresse des DMDA für Versandbestätigungen zu setzenDie Bestätigung ist mit einer qualifizierten elektronischen Signatur zu signieren</td></tr><tr><td>Fehlerfälle</td><td>FC-01: keine Signaturerstellung möglich</td></tr><tr><td>Schritt 39</td><td>Bestätigungsnachricht an Absender versenden</td></tr><tr><td>Kurzbeschreibung</td><td>Eine Bestätigungsnachricht mit der Versandbestätigung wird zum Absender versendet.</td></tr><tr><td>Akteure</td><td>Versanddienst Absender, Postfachdienst Absender</td></tr><tr><td>Auslöser</td><td>Versanddienst Absender</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Versandbestätigung</td></tr><tr><td>Ergebnis</td><td>Bestätigungsnachricht versendet</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Die Bestätigungsnachricht versenden</td></tr></table>

<!-- page: 39 -->

<table><tr><td>Fehlerfälle</td><td>FC-01: Nachricht kann nicht versendet werden</td></tr><tr><td>Schritt 40</td><td>Nachricht an Versanddienst Empfänger übermitteln</td></tr><tr><td>Kurzbeschreibung</td><td>Die Nachricht wird, für Empfänger innerhalb von De-Mail, zum Versanddienst des Empfängers übermittelt.</td></tr><tr><td>Akteure</td><td>Versanddienst Absender, Versanddienst Empfänger</td></tr><tr><td>Auslöser</td><td>Versanddienst Absender</td></tr><tr><td>Vorbedingung</td><td>Sicherer Kanal zwischen Versanddiensten von Absender und Empfänger aufgebaut</td></tr><tr><td>Input</td><td>Transportgesicherte Nachricht</td></tr><tr><td>Ergebnis</td><td>Nachricht zum Versanddienst Empfänger übermittelt</td></tr><tr><td>Nachbedingung</td><td>Anhalten</td></tr><tr><td>Ablauf</td><td>Die Adresse des Versanddienst Empfänger aus Empfänger-Adresse ermittelnNachricht zum Versanddienst Empfänger übermitteln</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Nachricht vom Versanddienst Empfänger nicht vollständig angenommen</td></tr></table>

Tabelle 5: Schritte zum Transport von Nachrichten durch Versanddienst des Absenders

# 6.4 Transport von Nachrichten durch Versanddienst des Empfängers

<table><tr><td>Schritt 41</td><td>Nachricht vom Versanddienst des Absenders entgegennehmen</td></tr><tr><td>Kurzbeschreibung</td><td>Der Versanddienst des Empfängers nimmt die Nachricht vom Versanddienst des Absenders entgegen.</td></tr><tr><td>Akteure</td><td>Versanddienst Empfänger, Versanddienst Absender</td></tr><tr><td>Auslöser</td><td>Versanddienst Absender</td></tr><tr><td>Vorbedingung</td><td>Sicherer Kanal zwischen Versanddiensten des Absenders und Empfängers aufgebaut</td></tr><tr><td>Input</td><td>Nachricht</td></tr><tr><td>Ergebnis</td><td>Nachricht vom Versanddienst des Empfängers entgegengenommen</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Nachricht wird entgegengenommen.Prüfen, ob Nachricht syntaktisch korrekt ist.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Nachricht nicht vollständig übertragenFC-02: Nachricht enthält syntaktische FehlerMeldungsnachrichten sind auch bei Auftreten syntaktischer Fehler</td></tr></table>

<!-- page: 40 -->

<table><tr><td></td><td>zuzustellen, sofern die folgenden Header syntaktisch korrekt befüllt sind:X-de-mail-senderX-de-mail-chosen-recipientSubjectX-de-mail-originator-providerX-de-mail-message-typeX-de-mail-actual-recipientFür den Typ der Meldungsnachricht “X-de-mail-notification-type” kann “other” angenommen werden, sofern kein anderer gültiger Meldungsnachrichtentyp angegeben ist.</td></tr><tr><td>Schritt 42</td><td>Zustellbarkeit prüfen</td></tr><tr><td>Kurzbeschreibung</td><td>Der Versanddienst des Empfängers überprüft, ob die Nachricht zustellbar ist:Der Empfänger muss existieren.Bei Nachrichten mit gewählter Versandoption „Persönlich“:der Empfänger muss sich mit Authentisierungsniveau „hoch“ am De-Mail-Konto anmelden können.Bei Nachrichten mit gewählter Versandoption „Abholbestätigung“:der Empfänger muss sich mit Authentisierungsniveau „hoch“ am De-Mail-Konto anmelden können.Das De-Mail-Konto des Empfängers darf nicht vollständig gesperrt sein.</td></tr><tr><td>Akteure</td><td>Versanddienst Empfänger, Account-Dienst Empfänger, Postfachdienst Empfänger</td></tr><tr><td>Auslöser</td><td>Versanddienst Empfänger, Account-Dienst Empfänger</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Nachricht</td></tr><tr><td>Ergebnis</td><td>Prüfergebnis: Nachricht ist zustellbar oder nicht</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Empfänger-Adresse aus Nachricht ermittelnAnfrage beim Accountmanagement, ob Empfänger existiertFalls nein: nicht zustellbarAnfrage beim Postfachdienst, ob Nachsendeauftrag aktivfalls nein, zusätzlich prüfen:Bei Versandoption „Persönlich“: Anfrage beim Account-</td></tr></table>

<!-- page: 41 -->

<table><tr><td></td><td>Dienst, ob Empfänger „persönliche“ Nachrichten abrufen kannFalls nein: nicht zustellbarAnfrage beim Account-Dienst, ob das De-Mail-Konto vollständig gesperrt istFalls ja: nicht zustellbarAnfragen auswerten</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Account-Dienst nicht erreichbarFC-02: Postfachdienst nicht erreichbarFC-03: Versanddienst für Empfänger-Adresse nicht zuständig (weil z.B. falscher DMDA)</td></tr><tr><td>Schritt 43</td><td>Entscheidungsknoten: Zustellbarkeit OK?</td></tr><tr><td>Kurzbeschreibung</td><td>Das Ergebnis der Prüfung der Zustellbarkeit wird ausgewertet.ja: bei Ergebnis „OK“nein: bei Ergebnissen: „Empfänger unbekannt“, „Empfänger kann keine Nachrichten mit Versandoption „Persönlich“ abrufen“ oder „Empfänger-De-Mail-Konto vollständig gesperrt“</td></tr><tr><td>ja</td><td>Schritt 44</td></tr><tr><td>nein</td><td>Schritt 45</td></tr><tr><td>Schritt 44</td><td>Nachricht an den Postfachdienst Empfänger übermitteln</td></tr><tr><td>Kurzbeschreibung</td><td>Die Nachricht wird vom Versanddienst des Empfängers zum Postfachdienst des Empfängers übermittelt.</td></tr><tr><td>Akteure</td><td>Versanddienst Empfänger, Postfachdienst Empfänger</td></tr><tr><td>Auslöser</td><td>Versanddienst Empfänger</td></tr><tr><td>Vorbedingung</td><td>Sicherer Kommunikationskanal zwischen Versanddienst und Postfachdienst</td></tr><tr><td>Input</td><td>Nachricht</td></tr><tr><td>Ergebnis</td><td>Nachricht an den Postfachdienst des Empfängers übermittelt</td></tr><tr><td>Nachbedingung</td><td>Anhalten</td></tr><tr><td>Ablauf</td><td>Nachricht wird zum Postfachdienst des Empfängers übermittelt</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Nachricht vom Postfachdienst des Empfängers nicht vollständig angenommen.</td></tr><tr><td>Schritt 45</td><td>Meldungsnachricht an ursprünglichen Absender versenden</td></tr><tr><td>Kurzbeschreibung</td><td></td></tr><tr><td>Akteure</td><td>Versanddienst Empfänger</td></tr></table>

<!-- page: 42 -->

<table><tr><td>Auslöser</td><td>Versanddienst Empfänger</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Prüfergebnis, (ursprüngliche) Nachricht</td></tr><tr><td>Ergebnis</td><td>Meldungsnachricht an den Absender versendet</td></tr><tr><td>Nachbedingung</td><td>Anhalten</td></tr><tr><td>Ablauf</td><td>Absender-Adresse aus der ursprünglichen Nachricht ermittelnFalls Absender-Adresse eine System-Adresse ist (d.h. die ursprüngliche Nachricht ist i.d.R. eine Meldungs- oder Bestätigungsnachricht), danndie ursprüngliche Nachricht löschenAnhaltenansonsten:Meldungstext muss das Prüfergebnis und die entsprechende Empfänger-Adresse beinhalten und der Meldungstext muss ermöglichen, die ursprüngliche Nachricht zu referenzieren.Meldungsnachricht erstellen.Keine Versandoptionen werden gesetzt.Element. Nachrichten-Kennung des Absenders.&gt; (Nr. 9) von der ursprünglichen Nachricht in die Meldungsnachricht übernehmen.Prüfung, ob ein Element.&lt;Weiterleitungs-Absender&gt; (Nr. 20) gesetzt ist.Falls ja: Empfänger-Adresse ist auf Weiterleitungs-Absender zu setzen.Falls nein: Empfänger-Adresse ist auf die Absender- bzw. falls angegeben, auf die Antwort-Adresse, der ursprünglichen Nachricht zu setzen.Absender-Adresse ist auf die System-Adresse für Meldungsnachrichten zu setzen.Die Meldungsnachricht wird an den Versanddienst des Absenders übermitteltUrsprüngliche Nachricht, die nicht im Postfach des Empfängers abgelegt werden kann, löschen</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Meldungsnachricht kann nicht versendet werden.</td></tr></table>

Tabelle 6: Schritte zum Transport von Nachrichten durch Versanddienst des Empfängers

<!-- page: 43 -->

# 6.5 Empfangen der Nachrichten durch Postfachdienst des Empfängers

<table><tr><td>Schritt 46</td><td>Nachricht vom Versanddienst Empfänger entgegennehmen</td></tr><tr><td>Kurzbeschreibung</td><td>Die vom Versanddienst des Empfängers übermittelte Nachricht wird vom Postfachdienst des Empfängers entgegengenommen.</td></tr><tr><td>Akteure</td><td>Versanddienst Empfänger, Postfachdienst Empfänger</td></tr><tr><td>Auslöser</td><td>Versanddienst Empfänger</td></tr><tr><td>Vorbedingung</td><td>Sicherer Kommunikationskanal zwischen Versanddienst und Postfachdienst des Empfängers</td></tr><tr><td>Input</td><td>Nachricht</td></tr><tr><td>Ergebnis</td><td>Nachricht vom Postfachdienst des Empfängers entgegengenommen</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Nachricht wird vom Postfachdienst Empfänger entgegengenommen.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Nachricht nicht vollständig übertragen.</td></tr><tr><td>Schritt 47</td><td>Von Kopie der Nachrichten Domänen-Verschlüsselung entfernen</td></tr><tr><td>Kurzbeschreibung</td><td>Der Postfachdienst des Empfängers erstellt eine Kopie der empfangenen Nachricht und entfernt von dieser die Domänen-Verschlüsselung.</td></tr><tr><td>Akteure</td><td>Postfachdienst Empfänger</td></tr><tr><td>Auslöser</td><td>Postfachdienst Empfänger</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Nachricht</td></tr><tr><td>Ergebnis</td><td>Entschlüsselte Nachrichten-Kopie</td></tr><tr><td>Nachbedingung</td><td>Spätestens nach Beendigung / Abbruch der Schritte zum „Empfang von Nachrichten durch den Postfachdienst des Empfängers“ muss die entschlüsselte Nachrichten-Kopie gelöscht werden.</td></tr><tr><td>Ablauf</td><td>Kopie der verschlüsselten Nachrichten erstellen und diese entschlüsseln. Hinweis: Im weiteren Verlauf wird bis zur Ablage der Nachricht in das Postfach des Empfänger mit der entschlüsselten Kopie weitergearbeitet (sofern nicht anders angegeben).</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Entschlüsselung konnte nicht durchgeführt werden.</td></tr><tr><td>Schritt 48</td><td>Integritätssicherung prüfen</td></tr><tr><td>Kurzbeschreibung</td><td>Die Integritätsicherung der Nachricht wird geprüft.Bei normalen Nachrichten handelt es sich um einen Hash-Wert.Bei Nachrichten mit der Versandoption „Absenderbestätigt“ und</td></tr></table>

<!-- page: 44 -->

<table><tr><td></td><td>Bestätigungsnachrichten handelt es sich um eine Signatur.</td></tr><tr><td>Akteure</td><td>Postfachdienst Empfänger</td></tr><tr><td>Auslöser</td><td>Postfachdienst Empfänger</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Nachricht, Signatur, Zertifikat (von DMDA des Absender)</td></tr><tr><td>Ergebnis</td><td>Prüfergebnis</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Berechnung des Hash-Wertes und Vergleich mit dem in den Metadaten der Nachricht gespeicherten Hash (Metadaten Nr. 17).Bei Signatur durch DMDA (Metadaten Nr. 17)Mathematische Prüfung der Signatur mit Signaturprüfschlüssel aus ZertifikatPrüfung der Gültigkeit des ZertifikatesPrüfung ZertifikatskettePrüfung Status des ZertifikatesAggregation der Prüfergebnisse</td></tr><tr><td>Fehlerfälle</td><td>FC-01: IntegritätsverletzungFC-02: Zertifikat ungültigFC-03: Der Status des Zertifikates konnte nicht online geprüft werdenFC-04: Keine Signatur bei einer Nachricht mit Versandoption „Absenderbestätigt“</td></tr><tr><td>Schritt 49</td><td>Entscheidungsknoten: Nachsendeauftrag aktiv?</td></tr><tr><td>Kurzbeschreibung</td><td>Überprüfung, ob vom Empfänger ein Nachsendeauftrag1 (an eine andere De-Mail-Adresse) verlangt wurde (siehe Funktion 3 in Abschnitt 7).</td></tr><tr><td>ja</td><td>Schritt 50</td></tr><tr><td>nein</td><td>Schritt 54</td></tr><tr><td>Schritt 50</td><td>Nachricht als Nachsendeauftrag aufbereiten</td></tr><tr><td>Kurzbeschreibung</td><td>Der Empfänger der Nachricht wird an die im Nachsendeauftrag angegebene Adresse umgeschrieben.</td></tr><tr><td>Akteure</td><td>Postfachdienst Empfänger</td></tr><tr><td>Auslöser</td><td>Postfachdienst Empfänger</td></tr><tr><td>Vorbedingung</td><td>Nachsendeauftrag ist aktiv</td></tr></table>

1 Von einem Nachsendeauftrag ist eine Weiterleitung (siehe Schritt 71) zu unterscheiden. Bei einem Nachsendeauftrag werden Eingangsbestätigungen erst durch den Postfachdienst ausgestellt, an den der Nachsendeauftrag gerichtet war.

<!-- page: 45 -->

<table><tr><td>Input</td><td>Nachricht, Nachsendeauftrag</td></tr><tr><td>Ergebnis</td><td>Nachricht mit geänderter Empfänger-Adresse</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Prüfung auf Nachrichten-Schleife (forwarding loop)Empfänger-Adresse aus Nachsendeauftrag ermittelnEmpfänger-Adresse aus Nachsendeauftrag in Element &lt;Empfänger-Adressen für den Transport&gt; (Feld 19) schreiben.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Nachrichten-Schleife entdeckt</td></tr><tr><td>Schritt 51</td><td>Nachrichteninhalt an neuen Empfänger verschlüsseln</td></tr><tr><td>Kurzbeschreibung</td><td>Die Nachricht wird ohne Metadaten an den eigenen und den neuen empfangenden DMDA verschlüsselt (s. a. Schritt 32).</td></tr><tr><td>Akteure</td><td>Postfachdienst Empfänger</td></tr><tr><td>Auslöser</td><td>Postfachdienst Empfänger</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Nachricht, Verschlüsselungsschlüssel des eigenen und des neuen empfangenden DMDA</td></tr><tr><td>Ergebnis</td><td>Verschlüsselte Nachricht</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Nachricht mit Verschlüsselungsschlüssel des eigenen DMDA und des neuen Empfänger-DMDA verschlüsseln.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Verschlüsselung nicht durchführbar</td></tr><tr><td>Schritt 52</td><td>Nachrichten-Kopie ohne Domänen-Verschlüsselung löschen</td></tr><tr><td>Kurzbeschreibung</td><td>Der Postfachdienst löscht die entschlüsselte Kopie der Nachricht.</td></tr><tr><td>Akteure</td><td>Postfachdienst Empfänger</td></tr><tr><td>Auslöser</td><td>Postfachdienst Empfänger</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Nachricht ohne Domänen-Verschlüsselung</td></tr><tr><td>Ergebnis</td><td>Entschlüsselte Nachricht ist gelöscht</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Entschlüsselte Nachrichten löschen</td></tr><tr><td>Fehlerfälle</td><td></td></tr><tr><td>Schritt 53</td><td>Nachricht an neuen Empfänger versenden</td></tr><tr><td>Kurzbeschreibung</td><td>Die Nachricht wird über eigenen Versanddienst zum neuen Empfänger versendet.</td></tr></table>

<!-- page: 46 -->

<table><tr><td>Akteure</td><td>Postfachdienst Empfänger, Versanddienst Empfänger</td></tr><tr><td>Auslöser</td><td>Postfachdienst Empfänger</td></tr><tr><td>Vorbedingung</td><td>Sicherer Kommunikationskanal zwischen Postfachdienst Empfänger und Versanddienst Empfänger</td></tr><tr><td>Input</td><td>Nachricht</td></tr><tr><td>Ergebnis</td><td>Nachricht an Versanddienst Empfänger versendet</td></tr><tr><td>Nachbedingung</td><td>Aufgrund des Nachsendeauftrags darf der Versanddienst keine Versandbestätigung ausstellen.Anhalten</td></tr><tr><td>Ablauf</td><td>Nachricht an den neuen Empfänger ohne weitere Änderungen in den Metadaten versendenHinweis: Eine ggf. angeforderte Versandbestätigung des ursprünglichen Absenders wird an dieser Stelle nicht ausgestellt.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Versanddienst hat Nachricht nicht vollständig angenommen.</td></tr><tr><td>Schritt 54</td><td>Auf Schadsoftware prüfen</td></tr><tr><td>Kurzbeschreibung</td><td>Nachricht wird auf Schadsoftware geprüft.</td></tr><tr><td>Akteure</td><td>Postfachdienst Empfänger, Schadsoftware-Dienst Empfänger</td></tr><tr><td>Auslöser</td><td>Postfachdienst Empfänger</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Nachricht</td></tr><tr><td>Ergebnis</td><td>Nachricht auf Schadsoftware geprüft</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Wenn Nachricht nicht Ende-zu-Ende-verschlüsselt, Nachricht an Schadsoftware-Dienst übergeben (s. a. Funktion 2, Abschnitt 7)</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Schadsoftware-Prüfung konnte nicht durchgeführt werden.FC-02: Nachricht für Empfänger verschlüsselt, nicht prüfbar.</td></tr><tr><td>Schritt 55</td><td>Entscheidungsknoten: Schadsoftware-Prüfung OK?</td></tr><tr><td>Kurzbeschreibung</td><td>Ergebnis der Schadsoftware-Prüfung auswerten</td></tr><tr><td>ja</td><td>Schritt 58</td></tr><tr><td>nein</td><td>Schritt 56</td></tr><tr><td>Schritt 56</td><td>Meldungs-/Bestätigungnachricht über gefundene Schadsoftware versenden</td></tr><tr><td>Kurzbeschreibung</td><td>Der Postfachdienst versendet eine Meldungsnachricht über gefundene Schadsoftware an den Absender und Empfänger. Bei Nachrichten, die eine Versand- und/oder Eingangsbestätigung angefordert haben, wird anstelle</td></tr></table>

<!-- page: 47 -->

<table><tr><td></td><td>der einfachen Meldungsnachricht eine Schadsoftware-Bestätigungsnachricht an den Absender und Empfänger gesendet.In der Schadsoftware-Meldungs- oder Bestätigungsnachricht wird zum Ausdruck gebracht, dass eine Kenntnisnahme aufgrund der enthaltenen Schadsoftware ggf. nicht möglich ist.</td></tr><tr><td>Akteure</td><td>Postfachdienst Empfänger</td></tr><tr><td>Auslöser</td><td>Postfachdienst Empfänger</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Nachricht, Ergebnis</td></tr><tr><td>Ergebnis</td><td>Meldung und/oder Bestätigung über gefundene Schadsoftware erstellt und versendet</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Prüfung, ob Nachricht eine Versand-, Eingangs- und/oder Abholbestätigung erfordertFalls nein:Eine Meldungsnachricht an den Absender (oder falls angegeben an dessen Antwort-Adresse) und den Empfänger der ursprünglichen Nachricht erzeugen, dass die empfangene Nachricht Schadsoftware enthält.Element. Nachrichten-Kennung des Absenders. (Nr. 9) von der ursprünglichen Nachricht in die Meldungsnachricht übernehmenMeldung versenden/darstellenFalls ja:Schadsoftware-Bestätigung erzeugen mit dem expliziten Hinweis, dass für die betreffende Nachricht eine Versand-, Eingangs-und/oder Abholbestätigung angefordert worden ist.Schadsoftware-Bestätigung um den Hinweis ergänzen, dass aufgrund der gefundenen Schadsoftware nicht von einer Kenntnisnahme der Nachricht durch den Empfänger ausgegangen werden kein.Die Bestätigung ist mit einer qualifizierten elektronischen Signatur zu signieren.Bestätigungsnachricht auf Grundlage der Schadsoftware-Bestätigung erstellenKeine Versandoptionen werden gesetztElement. Nachrichten-Kennung des Absenders. (Nr. 9) von der ursprünglichen Nachricht in die Schadsoftware-Bestätigungsnachricht übernehmen.</td></tr></table>

<!-- page: 48 -->

<table><tr><td></td><td>○ Empfänger-Adresse ist auf den Absender der ursprünglichen Nachricht zu setzen (mit Absender- oder falls angegeben mit seiner Antwort-Adresse)○ In Kopie (Carbon Copy, CC) ist der Empfänger der ursprünglichen Nachricht zu setzen○ Absender-Adresse ist auf die System-Adresse des DMDA für Schadsoftware-Warnung zu setzen• Die Bestätigungsnachricht versenden</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Meldung konnte nicht abgesendet/dargestellt werden.FC-02: Signatur konnte nicht erstellt werden.FC-03: Bestätigungsnachricht konnte nicht versendet werden.</td></tr><tr><td>Schritt 57</td><td>Nachricht mit Schadsoftware löschen</td></tr><tr><td>Kurzbeschreibung</td><td>Der Postfachdienst löscht die Nachricht mit der gefundenen Schadsoftware.</td></tr><tr><td>Akteure</td><td>Postfachdienst Empfänger</td></tr><tr><td>Auslöser</td><td>Postfachdienst Empfänger</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Nachricht mit Schadsoftware</td></tr><tr><td>Ergebnis</td><td>Nachricht ist gelöscht</td></tr><tr><td>Nachbedingung</td><td>Anhalten</td></tr><tr><td>Ablauf</td><td>Der Postfachdienst löscht die Nachricht mit der gefundenen Schadsoftware.</td></tr><tr><td>Fehlerfälle</td><td></td></tr><tr><td>Schritt 58</td><td>Entscheidungsknoten: Versandoption „Persönlich“ oder Abholbestätigung?</td></tr><tr><td>Kurzbeschreibung</td><td>Metadaten der Nachricht auswerten, ob die Versandoption „Persönlich“ oder „Abholbestätigung“ gewählt wurde.</td></tr><tr><td>ja</td><td>Schritt 59</td></tr><tr><td>nein</td><td>Schritt 60</td></tr><tr><td>Schritt 59</td><td>Meldung an Empfänger versenden</td></tr><tr><td>Kurzbeschreibung</td><td>Der Postfachdienst des Empfängers kann eine Meldung mit der Information für den Empfänger erstellen, dass für ihn eine (andere) Nachricht mit der Versandoption „Persönlich“ oder „Abholbestätigung“ vorliegt, die zum Abruf und zum Lesen das Authentisierungsniveau „hoch“ erfordert. Die Abholbestätigung hat die höhere Priorität, wenn beide Versandoptionen gewählt wurden.</td></tr><tr><td>Akteure</td><td>Postfachdienst Empfänger</td></tr><tr><td>Auslöser</td><td>Postfachdienst Empfänger</td></tr></table>

<!-- page: 49 -->

<table><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td></td></tr><tr><td>Ergebnis</td><td>Meldung an den Empfänger versendet</td></tr><tr><td>Nachbedingung</td><td>Anhalten</td></tr><tr><td>Ablauf</td><td>Meldung erstellen.Informationstext einfügen, dass eine Nachricht vorliegt und mit dem Authentisierungsniveau „hoch“ abgerufen werden muss. Bei Nachrichten, für die eine Versand- und/oder eine Eingangsbestätigung angefordert worden ist, ist explizit darauf hinzuweisen.Die Meldung an den Empfänger versenden.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Meldung kann nicht versendet werden.</td></tr><tr><td>Schritt 60</td><td>Entscheidungsknoten: Spezieller Nachrichten-Typ?</td></tr><tr><td>Kurzbeschreibung</td><td>Feststellen, ob Nachricht ein spezieller Nachrichten-Typ (Metadaten Nr. 16) ist, um Validitätsprüfungen durchzuführen.Hinweis: Dieser Schritt, Schritt 61 und Schritt 62 sind optional und können – müssen jedoch nicht – vom DMDA angeboten werden.</td></tr><tr><td>ja</td><td>Schritt 61</td></tr><tr><td>nein</td><td>Schritt 63</td></tr><tr><td>Schritt 61</td><td>Validitätsprüfung für spezielle Nachrichten-Typen durchführen</td></tr><tr><td>Kurzbeschreibung</td><td>Der Postfachdienst führt für spezielle Nachrichten-Typen2 eine Validitätsprüfung durch. Der Nachrichten-Typ ist in den Metadaten (Nr. 16) einer Nachricht definiert.</td></tr><tr><td>Akteure</td><td>Postfachdienst Empfänger</td></tr><tr><td>Auslöser</td><td>Postfachdienst Empfänger</td></tr><tr><td>Vorbedingung</td><td>Spezieller Nachrichten-Typ</td></tr><tr><td>Input</td><td>Nachricht</td></tr><tr><td>Ergebnis</td><td>Prüfprotokoll der Validitätsprüfung</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Bei Bestätigungsnachrichten:Prüfung, ob Nachrichten-spezifische Absender-Adresse des DMDA für Versand-, Eingangs- und Abholbestätigung verwendet wurde.Prüfung, ob Aussteller der Bestätigung auch zum Absender der</td></tr></table>

2 Andere De-Mail-Dienste können neue Nachrichten-Typen definieren und damit auch neue spezifische Validitätsprüfungen für diesen Schritt erfordern.

<!-- page: 50 -->

<table><tr><td></td><td>Nachricht passt.Bei Meldungsnachrichten:Prüfung, ob Nachrichten-spezifische Absender-Adresse verwendet wurde.Prüfung, ob Aussteller der Meldung auch zum Absender der Nachricht passt.</td></tr><tr><td>Fehlerfälle</td><td></td></tr><tr><td>Schritt 62</td><td>Ergebnis der Prüfung als Meldung versenden</td></tr><tr><td>Kurzbeschreibung</td><td>Das Ergebnis (Prüfprotokoll) der Validitätsprüfung wird als Meldung an den Empfänger versendet.</td></tr><tr><td>Akteure</td><td>Postfachdienst Empfänger</td></tr><tr><td>Auslöser</td><td>Postfachdienst Empfänger</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Nachricht, Prüfprotokoll der Validitätsprüfung</td></tr><tr><td>Ergebnis</td><td>Prüfprotokoll als Meldung an Empfänger versendet</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Aus dem Protokoll der Validitätsprüfung eine Meldung erzeugen.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Die Meldung konnte nicht versendet werden.</td></tr><tr><td>Schritt 63</td><td>Nachricht signiert und nicht verschlüsselt?</td></tr><tr><td>Kurzbeschreibung</td><td>Feststellen, ob die Nachricht oder Nachrichtenanhänge durch den Absender qualifiziert signiert wurden und nicht verschlüsselt sind.Hinweis:Dieser Schritt, Schritt 64 und Schritt 65 sind optional und können aber vom DMDA angeboten werden.</td></tr><tr><td>ja</td><td>Schritt 64</td></tr><tr><td>nein</td><td>Schritt 66</td></tr><tr><td>Schritt 64</td><td>Signatur- und Zertifikatsprüfung für Anhänge durchführen</td></tr><tr><td>Kurzbeschreibung</td><td>Der Postfachdienst führt eine Prüfung der qualifizierten Signatur(en) sowie des Zertifikates für Nachrichtenanhänge durch.</td></tr><tr><td>Akteure</td><td>Postfachdienst Empfänger</td></tr><tr><td>Auslöser</td><td>Postfachdienst Empfänger</td></tr><tr><td>Vorbedingung</td><td>Nachricht qualifiziert signiert und nicht verschlüsselt</td></tr><tr><td>Input</td><td>Nachricht</td></tr><tr><td>Ergebnis</td><td>Prüfprotokoll der Signatur- und Zertifikatsprüfung</td></tr><tr><td>Nachbedingung</td><td></td></tr></table>

<!-- page: 51 -->

<table><tr><td>Ablauf</td><td>Mathematische Prüfung der qualifizierten Signatur(en) mit Signaturprüfschlüssel aus ZertifikatPrüfung der Gültigkeit des ZertifikatesPrüfung ZertifikatskettePrüfung Status des ZertifikatesPrüfergebnisse zusammenfassen in Prüfprotokoll</td></tr><tr><td>Fehlerfälle</td><td>FC-01: IntegritätsverletzungFC-02: Zertifikat ungültigFC-03: Der Status des Zertifikates konnte nicht online geprüft werden</td></tr><tr><td>Schritt 65</td><td>Ergebnis der Prüfung als Meldung versenden</td></tr><tr><td>Kurzbeschreibung</td><td>Das Ergebnis (Prüfprotokoll) der Signatur- und Zertifikatsprüfung wird als Meldung an den Empfänger versendet.</td></tr><tr><td>Akteure</td><td>Postfachdienst Empfänger</td></tr><tr><td>Auslöser</td><td>Postfachdienst Empfänger</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Nachricht, Prüfprotokoll</td></tr><tr><td>Ergebnis</td><td>Prüfprotokoll als Meldung versendet.</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Aus dem Protokoll der Signatur- und Zertifikatsprüfung eine Meldung erzeugen.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Meldung kann nicht versendet werden.</td></tr><tr><td>Schritt 66</td><td>Nachricht mit Domänen-Sicherung ins Postfach des Empfängers ablegen</td></tr><tr><td>Kurzbeschreibung</td><td>Der Postfachdienst des Empfängers legt die empfangene Nachricht verschlüsselt ins Postfach des Empfängers ab.Hinweis: Ab diesem Schritt ist die Nachricht im Eingangsbereich des Empfängers.</td></tr><tr><td>Akteure</td><td>Postfachdienst Empfänger</td></tr><tr><td>Auslöser</td><td>Postfachdienst Empfänger</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Nachricht mit Domänen-Sicherung</td></tr><tr><td>Ergebnis</td><td>Nachricht im Postfach des Empfängers abgelegt</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Nachricht mit der nicht entfernten Domänen-Verschlüsselung im Postfach des Empfängers ablegen</td></tr></table>

<!-- page: 52 -->

<table><tr><td></td><td>Aufruf Funktion 11 (siehe Abschnitt 7) zur automatischen Sortierung von NachrichtenOptional: Meldung versenden, dass eine neue Nachricht eingetroffen ist3</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Nachricht kann nicht ins Postfach des Empfängers abgelegt werden</td></tr><tr><td>Schritt 67</td><td>Prüfung, ob Eingangsbestätigung erstellt werden soll</td></tr><tr><td>Kurzbeschreibung</td><td>Metadaten der Nachricht auswerten, ob eine Eingangsbestätigung angefordert wurde. Im Rahmen von automatisierten Weiterleitungen (siehe Schritt 70) darf keine erneute Eingangsbestätigung erstellt werden, da eine Eingangsbestätigung nur vom ursprünglichen Empfänger verschickt werden soll.</td></tr><tr><td>Akteure</td><td>Postfachdienst Empfänger</td></tr><tr><td>Auslöser</td><td>Postfachdienst Empfänger</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Nachricht</td></tr><tr><td>Ergebnis</td><td>Eingangsbestätigung erstellen / nicht erstellen</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Wert für Versandoption „Eingangsbestätigung“ ermittelnPrüfung, ob das Elemente &lt;Weiterleitungs-Absender&gt; (Nr.) und gesetzt ist, dann handelt es sich um eine weitergeleitete Nachricht und es wird keine Eingangsbestätigung erstellen</td></tr><tr><td>Fehlerfälle</td><td></td></tr><tr><td>Schritt 68</td><td>Entscheidungsknoten: Eingangsbestätigung?</td></tr><tr><td>Kurzbeschreibung</td><td>Metadaten der Nachricht auswerten, ob eine Eingangsbestätigung gewünscht wird.</td></tr><tr><td>Ja</td><td>Schritt 69</td></tr><tr><td>Nein</td><td>Schritt 71</td></tr><tr><td>Schritt 69</td><td>Eingangsbestätigung erstellen</td></tr><tr><td>Kurzbeschreibung</td><td>Vom Postfachdienst des Empfängers wird eine Eingangsbestätigung erstellt.</td></tr><tr><td>Akteure</td><td>Postfachdienst Empfänger</td></tr><tr><td>Auslöser</td><td>Postfachdienst Empfänger</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Nachricht ohne Domänen-Verschlüsselung</td></tr><tr><td>Ergebnis</td><td>Eingangsbestätigung</td></tr></table>

3 Diese Meldung kann bspw. genutzt werden, um den Nutzer auf seinen Wunsch hin über den Eingang neuer Nachrichten mittels SMS zu informieren.

<!-- page: 53 -->

<table><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Berechnung des Hash-Wertes und Vergleich mit dem in den Metadaten der Nachricht gespeicherten (Metadatum Nr. 17)4.Falls Vergleich der Hash-Werte OK:Eingangsbestätigung erstellen (siehe Abschnitt 5.2).Die Bestätigung ist mit einer qualifizierten elektronischen Signatur zu signieren.Falls Vergleich der Hash-Werte nicht OK:Es ist eine Meldung an den Empfänger und Absender der Nachricht zu übermitteln.Die Meldung ist mit einer qualifizierten elektronischen Signatur zu signieren.Bestätigungsnachricht auf Grundlage der Eingangsbestätigung erstellen.Es werden keine Versandoptionen gesetzt, nur falls in der ursprünglichen Nachricht die Versandoption „Persönlich“ gesetzt war, wird auch die Bestätigungsnachricht mit der Versandoption „Persönlich“ versendet.Element &lt;Nachrichten-Kennung des Absenders&gt; (Nr. 9) von der ursprünglichen Nachricht in die Bestätigungsnachricht übernehmen.Die Empfänger-Adresse ist auf die Absender- bzw. falls angegeben, auf die Antwort-Adresse, der ursprünglichen Nachricht zu setzen.In Kopie (Carbon Copy, CC) ist der Empfänger der ursprünglichen Nachricht zu setzen.Absender-Adresse ist auf die System-Adresse des DMDA für Eingangsbestätigungen zu setzen.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Berechneter Hash-Wert stimmt nicht mit dem in den Metadaten gespeicherten Hash-Wert überein.FC-02: Keine Signaturerstellung möglich.</td></tr><tr><td>Schritt 70</td><td>Bestätigungsnachricht an Absender und Empfänger versenden</td></tr><tr><td>Kurzbeschreibung</td><td>Die Bestätigungsnachricht wird an den Absender und den Empfänger der Nachricht versendet.</td></tr><tr><td>Akteure</td><td>Postfachdienst Empfänger</td></tr><tr><td>Auslöser</td><td>Postfachdienst Empfänger</td></tr><tr><td>Vorbedingung</td><td></td></tr></table>

4 Eine Prüfung des Hash-Wertes erfolgt auch bereits in Schritt 48. Das Ergebnis dieser Berechnung kann verwendet werden.

<!-- page: 54 -->

<table><tr><td>Input</td><td>Eingangsbestätigung</td></tr><tr><td>Ergebnis</td><td>Bestätigungsnachricht versendet</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Die Bestätigungsnachricht versenden.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Nachricht kann nicht versendet werden.</td></tr><tr><td>Schritt 71</td><td>Entscheidungsknoten: Weiterleitung aktiv?</td></tr><tr><td>Kurzbeschreibung</td><td>Überprüfung, ob vom Empfänger eine automatische Weiterleitung5 aktiviert wurde (siehe Funktion 8 in Abschnitt 7).</td></tr><tr><td>Ja</td><td>Schritt 72</td></tr><tr><td>Nein</td><td>Schritt 75</td></tr><tr><td>Schritt 72</td><td>Nachricht zur Weiterleitung aufbereiten</td></tr><tr><td>Kurzbeschreibung</td><td>Der Empfänger der Nachricht wird an die im Weiterleitungsauftrag angegebene Adresse umgeschrieben.</td></tr><tr><td>Akteure</td><td>Postfachdienst Empfänger</td></tr><tr><td>Auslöser</td><td>Postfachdienst Empfänger</td></tr><tr><td>Vorbedingung</td><td>Weiterleitung ist aktiv</td></tr><tr><td>Input</td><td>Nachricht, Weiterleitungsauftrag</td></tr><tr><td>Ergebnis</td><td>Nachricht mit geänderter Empfänger-Adresse</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Prüfung auf Nachrichten-Schleife (forwarding loop).Wird eine Nachrichtenschleife festgestellt, wird die Nachricht nicht weitergeleitet.Empfänger-Adresse aus Weiterleitungsauftrag in Element &lt;Empfänger-Adressen für den Transport&gt; (Nr. 19) schreiben.In Element &lt;Weiterleitungs-Absender&gt; (Nr. 20) die aktuelle De-Mail-Adresse des Empfängers schreiben.Hinweis: Alle anderen Metadaten bleiben erhalten. Insbesondere erfolgt keine erneute Integritätssicherung.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Nachrichten-Schleife entdeckt.</td></tr><tr><td>Schritt 73</td><td>Nachrichteninhalt an neuen Empfänger verschlüsseln</td></tr><tr><td>Kurzbeschreibung</td><td>Die Nachricht wird ohne Metadaten an den neuen Empfänger-DMDA verschlüsselt (s. a. Schritt 32).</td></tr><tr><td>Akteure</td><td>Postfachdienst Empfänger</td></tr><tr><td>Auslöser</td><td>Postfachdienst Empfänger</td></tr></table>

5 Weiterleitungen sind von Nachsendeaufträgen zu unterscheiden (siehe 6.5).

<!-- page: 55 -->

<table><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Nachricht, Verschlüsselungsschlüssel des neuen Empfänger-DMDA</td></tr><tr><td>Ergebnis</td><td>Verschlüsselte Nachricht</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Nachricht mit Verschlüsselungsschlüssel des eigenen DMDA und des neuen Empfänger-DMDA verschlüsseln</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Verschlüsselung nicht durchführbar</td></tr><tr><td>Schritt 74</td><td>Nachricht an neuen Empfänger versenden</td></tr><tr><td>Kurzbeschreibung</td><td>Die Nachricht wird über eigenen Versanddienst an neuen Empfänger versendet.</td></tr><tr><td>Akteure</td><td>Postfachdienst Empfänger, Versanddienst Empfänger</td></tr><tr><td>Auslöser</td><td>Postfachdienst Empfänger</td></tr><tr><td>Vorbedingung</td><td>Sicherer Kommunikationskanal zwischen Postfachdienst Empfänger und Versanddienst Empfänger aufgebaut</td></tr><tr><td>Input</td><td>Nachricht</td></tr><tr><td>Ergebnis</td><td>Nachricht an Versanddienst Empfänger versendet</td></tr><tr><td>Nachbedingung</td><td>Aufgrund der Weiterleitung darf der Versanddienst keine neue Versandbestätigung ausstellen.</td></tr><tr><td>Ablauf</td><td>Nachricht an den neuen Empfänger versenden.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Versanddienst hat Nachricht nicht vollständig angenommen.</td></tr><tr><td>Schritt 75</td><td>Nachrichten-Kopie ohne Domänen-Verschlüsselung löschen</td></tr><tr><td>Kurzbeschreibung</td><td>Der Postfachdienst löscht die entschlüsselte Kopie der Nachricht.</td></tr><tr><td>Akteure</td><td>Postfachdienst Empfänger</td></tr><tr><td>Auslöser</td><td>Postfachdienst Empfänger</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Nachricht ohne Domänen-Verschlüsselung</td></tr><tr><td>Ergebnis</td><td>Entschlüsselte Nachricht ist gelöscht</td></tr><tr><td>Nachbedingung</td><td>Anhalten</td></tr><tr><td>Ablauf</td><td>Entschlüsselte Nachrichten löschen.</td></tr><tr><td>Fehlerfälle</td><td></td></tr></table>

Tabelle 7: Schritte zum Empfangen der Nachrichten

<!-- page: 56 -->

6.6 Abrufen der Nachrichten durch Empfänger

<table><tr><td>Schritt 76</td><td>Empfänger greift auf Postfachdienst zu</td></tr><tr><td>Kurzbeschreibung</td><td>Der Empfänger greift auf den Postfachdienst zu, um eingegangene Nachrichten abzurufen.</td></tr><tr><td>Akteure</td><td>Empfänger, Postfachdienst Empfänger</td></tr><tr><td>Auslöser</td><td>Empfänger</td></tr><tr><td>Vorbedingung</td><td>Empfänger an seinem De-Mail-Konto angemeldetSicherer Kommunikationskanal aufgebaut</td></tr><tr><td>Input</td><td></td></tr><tr><td>Ergebnis</td><td>Postfachdienst geöffnet</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>- Autorisierung des Empfängers prüfen.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Nutzer nicht am De-Mail-Konto angemeldet.FC-02: Empfänger nicht autorisiert, Nachrichten abzurufen.</td></tr><tr><td>Schritt 77</td><td>Aktuelles Authentisierungsniveau des Empfängers ermitteln</td></tr><tr><td>Kurzbeschreibung</td><td>Das aktuelle Authentisierungsniveau des Empfängers wird ermittelt.</td></tr><tr><td>Akteure</td><td>Postfachdienst Empfänger, Account-Dienst Empfänger</td></tr><tr><td>Auslöser</td><td>Postfachdienst Empfänger</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Nutzer-Kennung des De-Mail-Kontos</td></tr><tr><td>Ergebnis</td><td>Aktuelles Authentisierungsniveau</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>De-Mail-Konto ermitteln.Anfrage an Account-Dienst, welches aktuelle Authentisierungsniveau der Empfänger besitzt.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Account-Dienst nicht erreichbar.</td></tr><tr><td>Schritt 78</td><td>Entscheidungsknoten: Aktuelles Authentisierungsniveau „hoch“</td></tr><tr><td>Kurzbeschreibung</td><td>Prüfen, ob das aktuelle Authentisierungsniveau des Empfängers „hoch“ ist.</td></tr><tr><td>ja</td><td>Schritt 79</td></tr><tr><td>nein</td><td>Schritt 80</td></tr><tr><td>Schritt 79</td><td>Alle Nachrichten zum Abruf anbieten</td></tr><tr><td>Kurzbeschreibung</td><td>Alle Nachrichten werden zum Abruf angeboten.</td></tr></table>

<!-- page: 57 -->

<table><tr><td>Akteure</td><td>Postfachdienst Empfänger</td></tr><tr><td>Auslöser</td><td>Postfachdienst Empfänger</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Liste aller Nachrichten</td></tr><tr><td>Ergebnis</td><td>Alle vorhandenen Nachrichten aufgelistet.</td></tr><tr><td>Nachbedingung</td><td>Schritt 81</td></tr><tr><td>Ablauf</td><td>Nachrichten auflisten</td></tr><tr><td>Fehlerfälle</td><td></td></tr><tr><td>Schritt 80</td><td>Nur Nachrichten mit Authentisierungsniveau-Empfänger &lt; „hoch“ zum Abruf anbieten</td></tr><tr><td>Kurzbeschreibung</td><td>Nur Nachrichten, die mit Authentisierungsniveau “normal“ gelesen werden dürfen, werden zum Abruf angeboten (d.h. keine Nachrichten mit der Versandoption „Persönlich“ und „Abholbestätigung“).</td></tr><tr><td>Akteure</td><td>Postfachdienst Empfänger</td></tr><tr><td>Auslöser</td><td>Postfachdienst Empfänger</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Liste aller Nachrichten</td></tr><tr><td>Ergebnis</td><td>Alle vorhandenen Nachrichten mit Authentisierungsniveau-Empfänger &lt; „hoch“ aufgelistet</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Nur Nachrichten anzeigen, für die die Versandoption „Persönlich“ und Abholbestätigung“ nicht gewählt wurden.Falls Nachrichten vorhanden sind, die nur mit Authentifizierungsniveau „hoch“ einsehbar sind, wird mit einer Meldung auf diese Tatsache hingewiesen.</td></tr><tr><td>Fehlerfälle</td><td></td></tr><tr><td>Schritt 81</td><td>Nachrichten auswählen</td></tr><tr><td>Kurzbeschreibung</td><td>Der Empfänger wählt eine oder mehrere Nachrichten zum Abruf aus.</td></tr><tr><td>Akteure</td><td>Empfänger, Postfachdienst Empfänger</td></tr><tr><td>Auslöser</td><td>Empfänger</td></tr><tr><td>Vorbedingung</td><td>Liste von auswählbaren Nachrichten</td></tr><tr><td>Input</td><td>Nachrichtenliste</td></tr><tr><td>Ergebnis</td><td>Ausgewählte Nachrichten</td></tr><tr><td>Nachbedingung</td><td></td></tr></table>

<!-- page: 58 -->

<table><tr><td>Ablauf</td><td>Empfänger wählt Nachrichten aus Nachrichtenliste aus.</td></tr><tr><td>Fehlerfälle</td><td></td></tr><tr><td>Schritt 82</td><td>Nachrichteninhalt entschlüsseln</td></tr><tr><td>Kurzbeschreibung</td><td>Zum Abruf oder zum Lesen der Nachrichten entschlüsselt der Postfachdienst die Nachrichten (s. a. Schritt 47).</td></tr><tr><td>Akteure</td><td>Postfachdienst Empfänger</td></tr><tr><td>Auslöser</td><td>Postfachdienst Empfänger</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Nachricht(en), Entschlüsselungsschlüssel</td></tr><tr><td>Ergebnis</td><td>Entschlüsselte Nachrichten-Kopie</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Ursprünglich verschlüsselte Nachrichten verbleiben in Postfach des Empfängers.Kopie der verschlüsselten Nachrichten erstellen und diese entschlüsseln.Hinweis: Im weiteren Verlauf wird bis zum vollständigen Abruf der Nachrichten durch den Empfänger mit den entschlüsselten Kopien weitergearbeitet (sofern nicht anders angegeben).</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Entschlüsselung konnte nicht durchgeführt werden.</td></tr><tr><td>Schritt 83</td><td>Integritätssicherung prüfen</td></tr><tr><td>Kurzbeschreibung</td><td>Eine durch den Postfachdienst des Absenders angebrachte Integritätssicherung (Hash-Wert und – sofern Versandoption „Absenderbestätigt“ gewählt – die Signatur des DMDA) wird vom Postfachdienst des Empfängers geprüft.</td></tr><tr><td>Akteure</td><td>Postfachdienst Empfänger</td></tr><tr><td>Auslöser</td><td>Postfachdienst Empfänger</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Nachricht, Signatur, Zertifikat (DMDA Absender)</td></tr><tr><td>Ergebnis</td><td>Prüfergebnis</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Berechnung des Hash-Wertes und Vergleich mit dem in den Metadaten der Nachricht gespeicherten Hash-Wertes (Metadatum Nr. 17).Bei Signatur durch DMDA (Metadatum Nr. 18)Mathematische Prüfung der Signatur mit Signaturprüfschlüssel aus Zertifikat</td></tr></table>

<!-- page: 59 -->

<table><tr><td></td><td>Prüfung der Gültigkeit des Zertifikates (sofern vorhanden)Prüfung Zertifikatskette (sofern vorhanden)Prüfung Status des Zertifikates (sofern vorhanden)Aggregation der PrüfergebnisseHinweis: Eine Prüfung der Integritätssicherung erfolgte bereits bei der Annahme der Nachricht durch den Versanddienst des Empfängers in Schritt 48. In Schritt 83 muss zumindest die Berechnung des Hash-Wertes inkl. Vergleich mit dem Wert aus den Metadaten und die mathematische Prüfung der Signatur des DMDA neu erfolgen, um zwischenzeitliche Änderungen an der Nachricht erkennen zu können.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: IntegritätsverletzungFC-02: Zertifikat ungültigFC-03: Der Status des Zertifikates konnte nicht online geprüft werdenFC-04: Keine Signatur bei einer Nachricht mit Versandoption „Absenderbestätigt“</td></tr><tr><td>Schritt 84</td><td>Nachricht zum Empfänger übertragen</td></tr><tr><td>Kurzbeschreibung</td><td>Die Nachricht wird vom Postfachdienst des Empfängers zum Client des Empfängers übertragen.</td></tr><tr><td>Akteure</td><td>Empfänger, Postfachdienst Empfänger</td></tr><tr><td>Auslöser</td><td>Postfachdienst Empfänger</td></tr><tr><td>Vorbedingung</td><td>Sicherer Kanal zwischen Postfachdienst Empfänger und Client</td></tr><tr><td>Input</td><td>NachrichtParameter, ob Integritätssicherung zusammen mit der Nachricht übertragen werden soll (vgl. Funktion 14 in Abschnitt 7)</td></tr><tr><td>Ergebnis</td><td>Nachricht übertragen</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Ermittlung, ob die Integritätssicherung zusammen mit der Nachricht übertragen werden soll.Übertragung der Nachricht vom Postfachdienst zum Client des Empfängers.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Client hat Nachricht nicht entgegengenommen.</td></tr><tr><td>Schritt 85</td><td>Nachrichten-Kopie ohne Domänen-Verschlüsselung löschen</td></tr><tr><td>Kurzbeschreibung</td><td>Der Postfachdienst löscht die entschlüsselte Kopie der Nachricht.</td></tr><tr><td>Akteure</td><td>Postfachdienst Empfänger</td></tr><tr><td>Auslöser</td><td>Postfachdienst Empfänger</td></tr><tr><td>Vorbedingung</td><td></td></tr></table>

<!-- page: 60 -->

<table><tr><td>Input</td><td>Nachricht ohne Domänen-Verschlüsselung</td></tr><tr><td>Ergebnis</td><td>Entschlüsselte Nachricht ist gelöscht</td></tr><tr><td>Nachbedingung</td><td>Anhalten</td></tr><tr><td>Ablauf</td><td>Entschlüsselte Nachricht löschen.</td></tr><tr><td>Fehlerfälle</td><td></td></tr></table>

Tabelle 8: Schritte zum Abrufen und Lesen der Nachrichten

6.7 Empfang und Lesen der Nachricht durch Empfänger

<table><tr><td>Schritt 86</td><td>Nachricht vom Postfachdienst entgegennehmen</td></tr><tr><td>Kurzbeschreibung</td><td>Der Client des Empfängers nimmt die Nachricht vom Postfachdienst des Empfängers entgegen.</td></tr><tr><td>Akteure</td><td>Empfänger, Postfachdienst Empfänger</td></tr><tr><td>Auslöser</td><td>Postfachdienst Empfänger</td></tr><tr><td>Vorbedingung</td><td>Sicherer Kanal zwischen Kommunikationspartnern aufgebaut</td></tr><tr><td>Input</td><td>Nachricht</td></tr><tr><td>Ergebnis</td><td>Nachricht vom Client des Empfängers entgegengenommen</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Der Client des Empfängers nimmt die Nachricht vom Postfachdienst entgegen.Prüfen, ob Nachricht syntaktisch korrekt ist.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Nachricht nicht vollständig übertragen.FC-02: Nachricht enthält syntaktische Fehler.Meldungsnachrichten sind gemäß Schritt 41 auch bei Auftreten syntaktischer Fehler zuzustellen.</td></tr><tr><td>Schritt 87</td><td>Entscheidungsknoten: Nachricht -verschlüsselt?</td></tr><tr><td>Kurzbeschreibung</td><td>Feststellen, ob die Nachricht Ende-zu-Ende-verschlüsselt ist.</td></tr><tr><td>ja</td><td>Schritt 88</td></tr><tr><td>nein</td><td>Schritt 89</td></tr><tr><td>Schritt 88</td><td>Nachricht entschlüsseln</td></tr><tr><td>Kurzbeschreibung</td><td>Die Nachricht wird lokal beim Empfänger entschlüsselt.</td></tr><tr><td>Akteure</td><td>Empfänger</td></tr><tr><td>Auslöser</td><td>Empfänger</td></tr><tr><td>Vorbedingung</td><td>Nachricht ist verschlüsselt</td></tr></table>

<!-- page: 61 -->

<table><tr><td>Input</td><td>Nachricht, Entschlüsselungsschlüssel von Empfänger</td></tr><tr><td>Ergebnis</td><td>Entschlüsselte Nachricht</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Die zu entschlüsselnde Nachricht inklusive der Anhänge wird an die Entschlüsselungsfunktion übergeben.Die Entschlüsselungsfunktion greift auf den privaten Schlüssel des Empfängers zu.Die Entschlüsselungsfunktion entschlüsselt mit dem privaten Schlüssel des Empfängers den symmetrischen Verschlüsselungsschlüssel der Nachricht.Der Nachrichtentext der Nachricht inklusive der Dateianhänge wird mit dem symmetrischen Verschlüsselungschlüssel entschlüsselt.Hinweis: Die Entschlüsselung der Nachricht muss auf dem System des Nutzers erfolgen. Die entschlüsselte Nachricht darf auf dem DMDA-Server auch nicht temporär zwischengespeichert werden.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Nachricht konnte nicht entschlüsselt werden.</td></tr><tr><td>Schritt 89</td><td>Entscheidungsknoten: Signatur prüfen?</td></tr><tr><td>Kurzbeschreibung</td><td>Feststellen, ob eine Signatur vorhanden ist und der Empfänger die Signatur prüfen möchte.</td></tr><tr><td>ja</td><td>Schritt 90</td></tr><tr><td>nein</td><td>Schritt 91</td></tr><tr><td>Schritt 90</td><td>Signatur- und Zertifikatsprüfung durchführen</td></tr><tr><td>Kurzbeschreibung</td><td>Der Client des Empfängers führt eine Prüfung der Signatur sowie des Zertifikates durch.</td></tr><tr><td>Akteure</td><td>Empfänger</td></tr><tr><td>Auslöser</td><td>Empfänger</td></tr><tr><td>Vorbedingung</td><td>Nachricht signiert</td></tr><tr><td>Input</td><td>Nachricht</td></tr><tr><td>Ergebnis</td><td>Ergebnis der Prüfung</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Mathematische Prüfung der Signatur mit Signaturprüfschlüssel aus ZertifikatPrüfung der Gültigkeit des ZertifikatesPrüfung ZertifikatskettePrüfung Status des ZertifikatesPrüfergebnisse zusammenfassen in Prüfprotokoll</td></tr></table>

<!-- page: 62 -->

<table><tr><td>Fehlerfälle</td><td>FC-01: IntegritätsverletzungFC-02: Zertifikat ungültigFC-03: Der Status des Zertifikates konnte nicht online geprüft werden.</td></tr><tr><td>Schritt 91</td><td>Nachricht darstellen</td></tr><tr><td>Kurzbeschreibung</td><td>Die Nachricht, die Ergebnisse der Signatur- und Zertifikatsprüfung des Clients, sowie die Prüfprotokolle vom Postfachdienst werden dargestellt.</td></tr><tr><td>Akteure</td><td>Empfänger</td></tr><tr><td>Auslöser</td><td>Empfänger</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Nachricht</td></tr><tr><td>Ergebnis</td><td>Nachricht dargestellt</td></tr><tr><td>Nachbedingung</td><td>Anhalten</td></tr><tr><td>Ablauf</td><td>Die Nachricht, die Ergebnisse der Signatur- und Zertifikatsprüfung des Clients sowie ggf. vorhandene Prüfprotokolle vom Postfachdienst darstellen.</td></tr><tr><td>Fehlerfälle</td><td></td></tr></table>

<!-- page: 63 -->

# 7 Weitere Funktionen

Die in diesem Abschnitt beschriebenen Funktionen werden entweder vom System ausgeführt oder können vom Nutzer interaktiv aufgerufen werden, während dieser am De-Mail-Konto angemeldet ist.

## 7.1 Durch das System ausgeführte Funktionen

<table><tr><td>Funktion 1</td><td>Abholbestätigungen versenden</td></tr><tr><td>Kurzbeschreibung</td><td>Für alle Nachrichten in dem Postfach, die eine Abholbestätigung erfordern und für die noch keine Abholbestätigung erstellt und versendet wurde, wird jeweils eine Abholbestätigung erstellt und versendet.</td></tr><tr><td>Akteure</td><td>Postfachdienst Empfänger</td></tr><tr><td>Auslöser</td><td>Empfänger</td></tr><tr><td>Vorbedingung</td><td>Anmeldung am De-Mail-Konto mit Authentisierungsniveau „hoch“. Nachrichten, die eine Abholbestätigung erfordern und für die noch keine Abholbestätigung erstellt und versendet wurde</td></tr><tr><td>Input</td><td>Nachrichten, die eine Abholbestätigung erfordern</td></tr><tr><td>Ergebnis</td><td>Erfolgter Versand der Abholbestätigungen für Nachrichten, die mit dieser Versandoption erstellt wurdenNachrichten wurden gekennzeichnet, dass die Abholbestätigung versendet wurde</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Selektion der Nachrichten mit der Versandoption „Abholbestätigung“, mit folgenden Bedingung:noch keine Abholbestätigung erstellt und versendetkeine automatisch weitergeleiteten Nachrichten sindBestätigungsnachrichten auf Grundlage der Abholbestätigung erstellen.Es wird jeweils die Versandoption „Persönlich“ gesetzt.Element. Nachrichten-Kennung des Absenders&gt; (Nr. 9) von der ursprünglichen Nachricht in die jeweilige Bestätigungsnachricht übernehmen.Die Empfänger-Adresse ist auf die Absender- bzw. falls angegeben, auf die Antwort-Adresse, der jeweiligen ursprünglichen Nachricht zu setzen.In Kopie (Carbon Copy, CC) ist der Empfänger der jeweiligen ursprünglichen Nachricht zu setzen.</td></tr></table>

<!-- page: 64 -->

<table><tr><td></td><td>Absender-Adresse ist auf die System-Adresse des DMDA für Abholbestätigungen zu setzen.Die Bestätigungsnachrichten versenden.Kennzeichnung der Nachrichten, für die eine Abholbestätigung erstellt wurden</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Nachricht kann nicht versendet werden</td></tr></table>

Tabelle 9: Durch das System ausgeführte Funktionen

# 7.2 Durch den Nutzer initiierte Funktionen

<table><tr><td>Funktion 2</td><td>Schadsoftware-Dienst: Prüfung auf Schadsoftware</td></tr><tr><td>Kurzbeschreibung</td><td>Es erfolgt eine Prüfung der vom Nutzer ausgewählten Nachrichten auf Schadsoftware (z.B. Viren, Würmer und Trojaner)</td></tr><tr><td>Akteure</td><td>Nutzer, Postfachdienst</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td>Prüfprogramme mit aktuellen Prüfkonfigurationen</td></tr><tr><td>Input</td><td>Nachricht</td></tr><tr><td>Ergebnis</td><td>Warnung, wenn Inhalt Schadsoftware enthält</td></tr><tr><td>Nachbedingung</td><td>Auf Nachrichten mit Schadsoftware darf ein Nutzer nur nach expliziter Warnung zugreifen, dass das Öffnen der Nachricht auf eigene Gefahr erfolgt und er sich mit dem Absender in Verbindung setzen sollte.</td></tr><tr><td>Ablauf</td><td>Nachrichten werden zum Schadsoftware-Scanner übergebenBei Erkennung von Schadsoftware werden die Nachrichten entsprechend gekennzeichnet. Auf Nachrichten mit Schadsoftware darf der Nutzer nur nach expliziter Warnung zugreifen.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Dateianhang unbekannt und kann nicht auf Schadsoftware geprüft werden.</td></tr><tr><td>Funktion 3</td><td>Nachsendeauftrag an eine andere De-Mail-Adresse einrichten</td></tr><tr><td>Kurzbeschreibung</td><td>Der Nutzer stellt einen Nachsendeauftrag an eine andere De-Mail-Adresse. Alle empfangenen Nachrichten werden während einer festgelegten Übergangszeit an diese weitergeleitet.(siehe Abschnitt 3.1.3.2).</td></tr><tr><td>Akteure</td><td>Nutzer, Postfachdienst</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td>Anmeldung am De-Mail-Konto mit Authentisierungsniveau „hoch“, Antrag auf Vertragbeendigung des De-Mail-Kontos liegt vor (vgl. [TR DM</td></tr></table>

<!-- page: 65 -->

<table><tr><td></td><td>ACM FUJ).</td></tr><tr><td>Input</td><td>Nachsendeauftrag</td></tr><tr><td>Ergebnis</td><td>Nachsendeauftrag aktiviert</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Nutzer stellt einen Nachsendeauftrag.DMDA prüft, ob eine Vertragsbeendigung des De-Mail-Kontos beantragt wurde.Nachsendeauftrag wird mit der Vertragsbeendigung des De-Mail-Kontos aktiviert.Nach einem vorgegebenem Zeitraum wird der Nachsendeauftrag automatisch deaktiviert.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Keine Änderung möglich, da nicht hinreichendes Authentisierungsniveau bei der Anmeldung genutzt.FC-02: De-Mail-Konto-Vertragsbeendigung nicht beantragtFC-03: Keine gültige De-Mail-Adresse.FC-04: Zeitraum der Aktivierung nicht zulässig.FC-05: Angegebene De-Mail-Adresse für den Nachsendeauftrag entspricht der aktuellen De-Mail-Adresse</td></tr><tr><td>Funktion 4</td><td>Export von Nachrichten</td></tr><tr><td>Kurzbeschreibung</td><td>Der Nutzer exportiert Nachrichten aus seinem Postfach zu seinem lokalen IT-System.</td></tr><tr><td>Akteure</td><td>Nutzer, Postfachdienst</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td>Anmeldung am De-Mail-Konto</td></tr><tr><td>Input</td><td>Kennung(en) der zu exportierenden Nachricht(en)</td></tr><tr><td>Ergebnis</td><td>Nachricht(en) inkl. Anhänge und Metadaten; Bestätigungen; Signatur-Prüfprotokolle sind in ein für Im- und Export standardisiertes De-Mail-Format exportiert</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Nachrichten werden durch entsprechende Kennungen (bspw. Message-ID) ausgewählt.Der Nutzer wählt einen Speicherort auf seinem lokalen IT-System für die zu exportierenden Nachricht(en).Die Nachricht(en) wird in ein für Im- und Export standardisiertes De-Mail-Format konvertiert.</td></tr></table>

<!-- page: 66 -->

<table><tr><td></td><td>Die Nachricht mitsamt den Metadaten und der Integritätssicherung wird zum lokalen IT-System des Nutzers übertragen und dort gespeichert.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Authentisierungsniveau des Anfragenden ist kleiner als das Authentisierungsniveau (Versandoption „Persönlich“ oder „Abholbestätigung“) der NachrichtFC-02: Keine Nachricht ausgewählt.</td></tr><tr><td>Funktion 5</td><td>Import von Nachrichten (optional)</td></tr><tr><td>Kurzbeschreibung</td><td>Der Nutzer importiert Nachrichten von seinem lokalen IT-System zu seinem Postfach.</td></tr><tr><td>Akteure</td><td>Nutzer, Postfachdienst</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td>Anmeldung am De-Mail-Konto mit hinreichendem Authentisierungsniveau</td></tr><tr><td>Input</td><td>Importdatei in einem für Im- und Export standardisiertem De-Mail-Format</td></tr><tr><td>Ergebnis</td><td>Nachricht(en) (Nachricht(en) inkl. Anhänge und Metadaten; Bestätigungen; Signatur-Prüfprotokolle) sind im Postfach.</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Importdatei wird für den Import ausgewählt.Die Datei wird zum DMDA versandt.Die Nachrichten werden in das Postfach abgelegt, zuvor sollte eine Schadsoftwareprüfung durchgeführt werden..</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Keine Nachricht gefunden.FC-02: Nachricht existiert bereits im Postfach.</td></tr><tr><td>Funktion 6</td><td>Zugriff auf persönliches Adressbuch</td></tr><tr><td>Kurzbeschreibung</td><td>Der Nutzer greift auf sein persönliches Adressbuch zu, um Kontakte einzusehen, zu erfassen, zu ändern oder zu löschen (vgl. [TR DM IT-BInfra FU]).</td></tr><tr><td>Akteure</td><td>Nutzer, Postfachdienst</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td>Anmeldung am De-Mail-Konto</td></tr><tr><td>Input</td><td>Folgende Möglichkeiten zum Auffinden eines Kontakts existieren:Liste der vorhandenen KontakteSuche über Bestandteile der KontaktdatenLesen der KontaktdatenDarstellung mit Kopier- bzw. Übernahmemöglichkeit der Kontaktdaten</td></tr></table>

<!-- page: 67 -->

<table><tr><td></td><td>Editieren der KontaktdatenErfassung von neuen oder geänderten Daten zum Kontakt Löschung des KontaktesAuswahl bzw. Angabe des zu löschenden Kontaktes</td></tr><tr><td>Ergebnis</td><td>Kontakt angelegt, geändert, gelöscht, gelesen</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Adressbuch wird geöffnetBei Einsicht, Löschung oder Änderung eines Kontakts:Auffinden des entsprechenden KontaktsDarstellung des KontaktsÄnderung oder Löschung des KontaktsBei Erfassung eines neuen Kontaktes:neu anlegenmanuelle ErfassungKontaktinformationen aus Nachricht entnehmenKontaktinformationen vom ÖVD übernehmenSpeicherung</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Kontakt enthält keine DatenFC-02: Übernahme von Empfängeradresse und Zertifikat nicht möglich</td></tr><tr><td>Funktion 7</td><td>Anfrage an ÖVD</td></tr><tr><td>Kurzbeschreibung</td><td>Der Nutzer greift auf den ÖVD seines DMDAs zu</td></tr><tr><td>Akteure</td><td>Nutzer, ÖVD</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td>Anmeldung am De-Mail-Konto</td></tr><tr><td>Input</td><td>Suchbegriffe (Kombination [Vorname, Name, [Ort oder Unternehmen]] oder De-Mail-Adresse)</td></tr><tr><td>Ergebnis</td><td>Informationen aus ÖVD (De-Mail-Adresse, Zertifikate, etc.)</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>ÖVD aufrufenSuchbegriff(e) eingebenSuchergebnisse des ÖVD auswertenSuchergebnisse in Nachrichtenentwurf oder persönliches Adressbuch übernehmen</td></tr></table>

<!-- page: 68 -->

<table><tr><td>Fehlerfälle</td><td>FC-01: Zu wenig Merkmal zur SucheFC-02: Über 200 Treffer. Schränken Sie die Suche weiter ein.</td></tr><tr><td>Funktion 8</td><td>Automatisierte Weiterleitungen von Nachrichten verwalten (Erstellen, Löschen, Ändern)</td></tr><tr><td>Kurzbeschreibung</td><td>Der Nutzer verwaltet eine Weiterleitung von Nachrichten. Hierbei kann die automatisierte Weiterleitung erstellt, geändert oder auch gelöscht werden.(siehe Abschnitt 3.1.3.2).</td></tr><tr><td>Akteure</td><td>Nutzer, Postfachdienst</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td>Anmeldung am De-Mail-Konto mit Authentisierungsniveau „hoch“.Nur bei Änderung oder Löschung: Weiterleitung existiert bereits</td></tr><tr><td>Input</td><td>a) Bei Erstellung: Angabe einer Weiterleitungsadresse (De-Mail-Adresse)b) Bei Änderung: andere Weiterleitungsadresse (De-Mail-Adresse)c) Bei Löschung: Markierung der zu löschenden Weiterleitungsadresse</td></tr><tr><td>Ergebnis</td><td>a+b) Weiterleitungsfunktion definiert bzw. geändertc) Angaben zur Weiterleitungsfunktion gelöscht</td></tr><tr><td>Nachbedingung</td><td>Ist eine Weiterleitungsfunktion aktiviert, muss der Nutzer bei jedem Zugriff auf sein Postfach darauf hingewiesen werden</td></tr><tr><td>Ablauf</td><td>Bei Erstellung und Änderung:Nutzer definiert die WeiterleitungsadresseNutzer bestätigt die editierte AdresseBei Löschung:Nutzer löscht die Angaben zur WeiterleitungsfunktionNutzer bestätigt die Löschung</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Weiterleitungsadresse ist keine De-Mail-AdresseFC-02: Keine De-Mail-Adresse angegebenFC-03: Weiterleitungsadresse entspricht der aktuellen De-Mail-Adresse</td></tr><tr><td>Funktion 9</td><td>Verwaltung von Kategorien</td></tr><tr><td>Kurzbeschreibung</td><td>Der Nutzer legt beliebige eigene Kategorien in seinem Postfach an bzw. benennt diese um oder löscht diese. Eine hierarchische Anordnung der Kategorien ist optional möglich.</td></tr><tr><td>Akteure</td><td>Nutzer, Postfachdienst</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr></table>

<!-- page: 69 -->

<table><tr><td>Vorbedingung</td><td>Anmeldung am De-Mail-KontoBei Umbenennen oder Löschung: Vorhandensein von zu behandelnden Kategorien</td></tr><tr><td>Input</td><td>a) Funktion Erstellen: Kategorie-Bezeichnungb) Funktion Löschen: Kategorie-Bezeichnungc) Funktion Umbenennung: Kategorie-Bezeichnung_alt, Kategorie-Bezeichnung_neu</td></tr><tr><td>Ergebnis</td><td>a) Kategorie existiertb) Kategorie existiert nicht mehrc) Kategorie existiert mit neuem Namen (vorherige Zuordnungen von Nachrichten bleiben bestehen)</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>a) Funktion ErstellenAufruf der Funktion zum Erstellen von Kategorien im PostfachAngabe der Bezeichnung (ggf. inklusive der übergeordneten Kategorien)Bestätigung und Anlegen der Kategorieb) Funktion LöschenAufruf der Funktion zum Löschen von Kategorien im PostfachAngabe der Bezeichnung (ggf. inklusive der übergeordneten Kategorien)Bestätigungund Löschen der Kategoriec) Funktion UmbenennungAufruf der Funktion zum Umbenennen von Kategorien im PostfachAuswahl der umzubenennenden KategorieAngabe der neuen BezeichnungBestätigungund Umbenennung der Kategorie</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Kategorie kann nicht gelöscht werden, da noch Nachrichten zugeordnet sindFC-02: Kategorie-Bezeichnung schon vorhanden</td></tr><tr><td>Funktion 10</td><td>Manuelle Zuordnung von Nachrichten zu Kategorien</td></tr><tr><td>Kurzbeschreibung</td><td>Der Nutzer ordnet manuell Nachrichten den im Postfach angelegten</td></tr></table>

<!-- page: 70 -->

<table><tr><td></td><td>Kategorien zu.</td></tr><tr><td>Akteure</td><td>Nutzer, Postfachdienst</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td>Anmeldung am De-Mail-Konto mit hinreichendem Authentisierungsniveau</td></tr><tr><td>Input</td><td>Nachrichten, Kategorien</td></tr><tr><td>Ergebnis</td><td>Nachrichten sind in Kategorien auffindbar</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Markierung der entsprechenden NachrichtenAufruf der Funktion zur Zuordnung zu einer KategorieWahl bzw. Anlegen der KategorieBestätigung zum Verschieben (optional)</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Keine Nachrichten zum Verschieben vorhanden/gewähltFC-02: Kategorie nicht definiert</td></tr><tr><td>Funktion 11</td><td>Verwaltung von Regeln zur automatische Zuordnung von Nachrichten zu Kategorien</td></tr><tr><td>Kurzbeschreibung</td><td>Der Nutzer definiert, ändert oder löscht Regeln, nach denen Nachrichten automatisch nach dem Empfang im Postfach vom Nutzer angegebenen Kategorien zugeordnet werden.</td></tr><tr><td>Akteure</td><td>Nutzer, Postfachdienst</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td>Anmeldung am De-Mail-KontoBei Löschung, Änderung: Vorhandensein einer Regel</td></tr><tr><td>Input</td><td>a) ErstellungDefinition zur Parametrisierung eines Regelwerkes zum automatisierten Zuordnen von NachrichtenParameter sind dabei mindestens:- Zeichenkette im Betreff der Nachricht- Absender-Adresse bzw. Domäne des Absenders- Versandoption „Absenderbestätigt“ ja/nein- Versandoption „Persönlich“ ja/nein- Versandoption „Versandbestätigung ja/nein- Versandoption „Eingangsbestätigung ja/nein- Versandoption „Abholbestätigung ja/nein- Ende-zu-Ende-Verschlüsselung ja/nein</td></tr></table>

<!-- page: 71 -->

<table><tr><td></td><td>- Signatur der Nachricht ja/nein- Dateianhänge (ja/nein, Speichergröße)- Nachrichten-TypBezeichnung der RegelAngabe der Abarbeitungsreihenfolge hinsichtlich bereits existierender Regelnb) ÄnderungAngabe der Änderungen hinsichtlich Bezeichnung und/oder Parameter der Regelc) LöschungAngabe der zu löschenden Regel</td></tr><tr><td>Ergebnis</td><td>a) Neue Regel erstelltb) Definierte Regel geändertc) Definierte Regel gelöscht</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>a) Regel erstellenAngabe eines BezeichnersAngabe der ParameterAngabe der AbarbeitungsreihenfolgeBestätigung der Regeldefinition (Bezeichnung und Parameter)b) Regel ändernAuswahl der Zu ändernden RegelAngabe der zu ändernden ParameterBestätigung der Regeldefinitionc) Regel löschenAuswahl der zu löschenden RegelBestätigung zum Löschen</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Parameter der Regel nicht nutzbarFC-02: Bezeichnung existiert bereits</td></tr><tr><td>Funktion 12</td><td>Such- bzw. Filter-/Sortierfunktionen für Nachrichten</td></tr><tr><td>Kurzbeschreibung</td><td>Der Nutzer sucht anhand von Suchkriterien bzw. Filterdefinitionen oder über Sortierungen nach Nachrichten in seinem Postfach.Hinweis: Die Suche in Anhängen von Nachrichten ist optional.</td></tr></table>

<!-- page: 72 -->

<table><tr><td>Akteure</td><td>Nutzer, Postfachdienst</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td>Anmeldung am De-Mail-Konto mit hinreichendem Authentisierungsniveau</td></tr><tr><td>Input</td><td>Filter- bzw. Sortierkriterien (Absender-/ Empfänger-Adresse, Subjekt, Versanddatum, Versandoption, Signatur/Verschlüsselung, Bestätigungen/Meldung)und/oderSuchkriterien (Wort bzw. Wortgruppen in Verbindung mit einer Definition, über welche Felder/Attribute (Nachrichtentext, Dateianhänge, Metadaten-Attribute) die Suchfunktion angewandt wirdHinweis: Es werden nur Nachrichten angezeigt, für die ein ausreichendes Authentisierungsniveau vorliegt.</td></tr><tr><td>Ergebnis</td><td>Liste der gefundenen Nachrichten</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Such- bzw. Filter-/Sortierkriterien angebenSuche/Filterung bzw. Sortierung startenSuchergebnisse darstellen</td></tr><tr><td>Fehlerfälle</td><td></td></tr><tr><td>Funktion 13</td><td>Löschen von Nachrichten</td></tr><tr><td>Kurzbeschreibung</td><td>Der Nutzer löscht Nachrichten aus seinen Postfach-Kategorien. Dabei ist zu unterscheiden:a) Löschen durch Zuordnung zu der Kategorie „Papierkorb“ undb) Endgültiges und unwiederbringliches Löschen aus der Kategorie „Papierkorb“Versand- und Eingangsbestätigungen und Nachrichten für die eine Versand- oder Eingangsbestätigung ausgestellt wurde, müssen mindestens mit Authentisierungsniveau „hoch“ gelöscht werden oder älter als 90 Tagesein.Nachrichten mit der Versandoption „persönlich“ können nur mit dem Authentisierungsniveau „hoch“ gelöscht werden.Ahholbestätigungen und Nachrichten, für die eine Abholbestätigung ausgestellt wurde, können nur mit Authentisierungsniveau „hoch“ gelöscht werden.</td></tr><tr><td>Akteure</td><td>Nutzer, Postfachdienst</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td>Anmeldung am De-Mail-Konto</td></tr></table>

<!-- page: 73 -->

<table><tr><td>Input</td><td>Nachricht</td></tr><tr><td>Ergebnis</td><td>a) Nachricht in Papierkorb-Kategorieb) Nachricht gelöscht</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Zu löschende Nachricht(en) auswählena) Zuordnung der zu löschenden Nachricht zu der Kategorie Papierkorbb) endgültiges und unwiederbringliches Löschen aus dem Papierkorb nach einer Bestätigung durch den NutzerHinweis: Es können nur Nachrichten ausgewählt werden, für die ein ausreichendes Authentisierungsniveau vorliegt.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Nicht löschbar, da aktuelles Authentisierungsniveau niedriger ist als für ein Lesen der Nachricht benötigt wird (Versandoption „Persönlich“).FC-02: Nicht löschbar, da Nachricht mit Eingangs- bzw. Abholbestätigung nur mit Authentisierungsniveau „hoch“ gelöscht werden kann oder älter als 90 Tage sein muss.FC-03: Nicht löschbar, da Nachricht eine Bestätigungsnachricht ist und nur mit Authentisierungsniveau „hoch“ gelöscht werden kann oder älter als 90 Tage sein muss.</td></tr><tr><td>Funktion 14</td><td>Konfiguration der Übermittlung der Integritätssicherung</td></tr><tr><td>Kurzbeschreibung</td><td>Der Nutzer konfiguriert, bei welchen Protokollen die Integritätssicherung der Nachrichten mit auf den lokalen PC des Nutzers übertragen werden soll, da ggf. bei einigen Clients Probleme bei der Verarbeitung der Integritätssicherung auftreten können.</td></tr><tr><td>Akteure</td><td>Nutzer, Postfachdienst</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td>Anmeldung am De-Mail-Konto</td></tr><tr><td>Input</td><td>Angabe des ProtokollsAngabe ob Integritätssicherung übermittelt werden soll (Ja/Nein)</td></tr><tr><td>Ergebnis</td><td>Konfiguration der Übermittlung der Integritätssicherung bei ausgewählten Protokoll</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Nutzer öffnet entsprechenden DialogNutzer wählt Aktivierung/Deaktivierung für ProtokollNutzer speichert die Änderung</td></tr><tr><td>Fehlerfälle</td><td></td></tr></table>

<!-- page: 74 -->

Tabelle 10: Durch den Nutzer initiierte Funktionen

<!-- page: 75 -->

# 8 Obligatorische und optionale Funktionalität

Die hier beschriebene Funktionalität des PVD ist obligatorisch, sofern sie in den vorherigen Abschnitten oder in der nachfolgenden Tabelle nicht explizit als optional gekennzeichnet ist.

<table><tr><td>Funktionalität</td><td>Referenz</td><td>Status6</td></tr><tr><td>Erstellen und Versenden von Nachrichten</td><td>Kap. 3.1.1</td><td>+</td></tr><tr><td>Empfang von Nachrichten</td><td>Kap. 3.1.2</td><td>+</td></tr><tr><td>Prüfung auf Schadsoftware</td><td>Kap. 3.1.3.1</td><td>+</td></tr><tr><td>Automatisierte Weiterleitung an eine andere De-Mail-Adresse</td><td>Kap. 3.1.3.2</td><td>+</td></tr><tr><td>Nachsendeauftrag an eine andere De-Mail-Adresse</td><td>Kap. 3.1.3.3</td><td>+</td></tr><tr><td>Export von Nachrichten und -inhalten</td><td>Kap. 3.1.3.4</td><td>+</td></tr><tr><td>Zugriff auf persönliches Adressbuch</td><td>Kap. 3.1.3.5</td><td>+</td></tr><tr><td>Zugriff auf ÖVD</td><td>Kap. 3.1.3.5</td><td>+</td></tr><tr><td>Weiterleiten und Beantworten von Nachrichten</td><td>Kap. 3.1.3.6</td><td>+</td></tr><tr><td>Ablage von Nachrichten in Kategorien</td><td>Kap. 3.1.3.7</td><td>+</td></tr><tr><td>Suchfunktionen für Nachrichten</td><td>Kap. 3.1.3.8</td><td>+</td></tr><tr><td>Löschen von Nachrichten</td><td>Kap. 3.1.3.9</td><td>+</td></tr><tr><td>Benachrichtigung bei falscher Adressierung</td><td>Kap. 3.2.1</td><td>+</td></tr><tr><td>Transport von Nachrichten innerhalb von De-Mail</td><td>Kap. 3.2.2</td><td>+</td></tr><tr><td>Durchleitung von Ende-zu-Ende gesicherten (signierten und/oder verschlüsselten) Nachrichten</td><td>Kap. 3.2.2</td><td>+</td></tr><tr><td>Versandoptionen</td><td>Kap. 3.3</td><td>+</td></tr></table>

Tabelle 11: Obligatorische und optionale Funktionalität

6 „+“ Funktionalität ist obligatorisch, „-“ Funktionalität ist optional
