---
source: "tr/TR_De_Mail_DA_FU.pdf"
doc: "TR_De_Mail_DA_FU"
pages: 61
sha256: "db8c99b0c9d5a57fb6eac9a70d8ec6decce2382db172fd8bc10be20cdec67dbe"
converter: "baidu/Unlimited-OCR-2 (transformers 4.57.1, revision 5632329a32e1)"
figures: 6
converted: 2026-12-06
---

## Inhaltsverzeichnis

- [Inhaltsverzeichnis](#inhaltsverzeichnis)
- [Tabellenverzeichnis](#tabellenverzeichnis)
- [2.1 Zugriff auf Dokumente in der DA](#2-1-zugriff-auf-dokumente-in-der-da)
- [2.2.1 Kategorien](#2-2-1-kategorien)
- [2.2.2 Erstellung neuer Kategorien](#2-2-2-erstellung-neuer-kategorien)
- [2.2.3 Einstellen neuer Dokumente](#2-2-3-einstellen-neuer-dokumente)
- [2.2.4 Herunterladen von Dokumenten](#2-2-4-herunterladen-von-dokumenten)
- [2.2.5 Umbenennen von Dokumenten und Kategorien](#2-2-5-umbenennen-von-dokumenten-und-kategorien)
- [2.2.6 Löschen von Dokumenten](#2-2-6-l-schen-von-dokumenten)
- [2.2.7 Löschen von Kategorien](#2-2-7-l-schen-von-kategorien)
- [2.2.8 Änderung der Berechtigungen für Dokumente und Kategorien](#2-2-8-nderung-der-berechtigungen-f-r-dokumente-und-kategorien)
- [2.4 Protokollierung der Aktivitäten](#2-4-protokollierung-der-aktivit-ten)
- [4.1 Datei](#4-1-datei)
- [5 Aktivitätsdiagramm](#5-aktivit-tsdiagramm)
- [6.1 Upload und Download von Dateien](#6-1-upload-und-download-von-dateien)
- [6.2.1 Erstellen einer Kategorie](#6-2-1-erstellen-einer-kategorie)
- [7.1 Durch das System ausgeführte Funktionen](#7-1-durch-das-system-ausgef-hrte-funktionen)

<!-- page: 0 -->

# BSI – Technische Richtlinie

Bezeichnung: Dokumentenablage
Funktionalitätsspezifikation

Anwendungsbereich: De-Mail

Kürzel: BSI TR 01201 Teil 5.1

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

2 Funktionale Anforderungen......6

2.1 Zugriff auf Dokumente in der DA......6

2.1.1 Authentisierung und Autorisierung......6

2.1.2 Zugriffsoperationen....6

2.2 Ablage von Dokumenten....7

2.2.1 Kategorien....7

2.2.2 Erstellung neuer Kategorien....7

2.2.3 Einstellen neuer Dokumente....7

2.2.4 Herunterladen von Dokumenten....8

2.2.5 Umbenennen von Dokumenten und Kategorien....8

2.2.6 Löschen von Dokumenten....8

2.2.7 Löschen von Kategorien....8

2.2.8 Änderung der Berechtigungen für Dokumente und Kategorien....9

2.3 Suchen und Finden....9

2.4 Protokollierung der Aktivitäten....10

2.5 Verschlüsselung....11

2.6 Konfiguration....11

3 Nicht-funktionale Anforderungen....12

4 Datenstrukturen....13

4.1 Datei....13

4.2 Kategorien....14

4.3 Meldungen....14

5 Aktivitätsdiagramm....16

6 Funktionale Beschreibung....23

6.1 Upload und Download von Dateien....23

6.1.1 Upload einer Datei in die DA....23

6.1.2 Download von Dateien....30

6.2 Verwaltung von Dateien/Kategorien....35

6.2.1 Erstellen einer Kategorie....35

6.2.2 Umbenennen von Dateien/Kategorien....39

6.2.3 Löschen von Dateien/Kategorien....43

6.2.4 Ändern der Berechtigungen für Dokumente und Kategorien....47

6.3 Suche und Anzeige von Dokumenten und Kategorien....51

7 Weitere Funktionen....56

7.1 Durch das System ausgeführte Funktionen....56

7.2 Durch den Nutzer initiierte Funktionen....57

8 Legende zum Aktivitätsdiagramm....59

9 Legende zu Schritten der Ablaufbeschreibung....61

<!-- page: 3 -->

## Tabellenverzeichnis

Tabelle 1: Metadaten einer Datei....13

Tabelle 2: Daten der Kategorie (Teil 1)....14

Tabelle 3: Metadaten der Kategorie (Teil 2)....14

Tabelle 4: Schritte zum Upload von Dateien....28

Tabelle 5: Schritte zum Download von Dateien....33

Tabelle 6: Schritte zum Erstellen einer Kategorie....37

Tabelle 7: Schritte zum Umbenennen....41

Tabelle 8: Schritte zum Löschen....45

Tabelle 9: Schritte zur Änderung von Berechtigungen....49

Tabelle 10: Schritte zur Suche und Anzeige von Kategorien/ Dateien....53

Tabelle 11: Durch das System ausgeführte Funktionen....55

Tabelle 12: Durch den Nutzer initiierte Funktionen....56

Tabelle 13: Legende zum Aktivitätsdiagramm....58

Tabelle 14: Legende zu Schritten....59

<!-- page: 4 -->

# 1 Einleitung

Dieses Modul beinhaltet die funktionalen Spezifikationen der Dokumentenablage und ist Bestandteil von [TR DM DA M].

<!-- page: 5 -->

# 2 Funktionale Anforderungen

Nachfolgend werden die funktionalen Anforderungen beschrieben, die erfüllt werden müssen, damit ein Dienst zur Ablage und Verwaltung von elektronischen Dokumenten und anderen Dateien als De-Mail-Dienst anerkannt werden kann.

Über den De-Mail-Versanddienst empfangene Dokumente kann der Nutzer von seinem De-Mail-Postfach in seine DA kopieren. Weiterhin kann der Nutzer Dokumente aus seiner DA über den PVD an Dritte verschicken (vgl. [TR DM PVD FU]).

Alle Aktionen sind in geeigneter Weise zu protokollieren.

## 2.1 Zugriff auf Dokumente in der DA

Ein Nutzer darf auf Dokumente in seiner DA nur Zugriff erhalten, wenn er sich vorher erfolgreich an seinem De-Mail-Konto angemeldet hat.

### 2.1.1 Authentisierung und Autorisierung

Nach erfolgreicher Anmeldung am De-Mail-Konto hat der Nutzer Zugriff auf alle Dokumente und Kategorien in der seinem Konto zugeordneten DA (vgl. Abschnitt 2.2.1).

Um auf den Inhalt und die Metadaten eines Dokumentes oder einer Kategorie zugreifen zu können, muss der Nutzer beim Einstellen festlegen können, für welche Zugriffsoperationen welches Authentisierungsniveau notwendig sein soll. Legt der Nutzer die Berechtigungen nicht fest, so wird automatisch das Authentisierungsniveau verwendet, mit dem der Nutzer zu diesem Zeitpunkt angemeldet ist. Ein Zugriff auf das Dokument erfordert sodann eine Anmeldung des Nutzers mit mindestens diesem Authentisierungsniveau.

Das Authentisierungsniveau für einen Zugriff auf ein Dokument kann durch den Nutzer herabgestuft werden, wenn sein aktuelles Authentisierungsniveau einen Zugriff auf das Dokument erlaubt. Das minimale Authentisierungsniveau eines Dokuments kann durch den Nutzer bis auf das Niveau erhöht werden, das seinem aktuellen Authentisierungsniveau entspricht.

### 2.1.2 Zugriffsoperationen

Folgende Zugriffsoperationen auf Dokumente müssen in Abhängigkeit von den jeweiligen Authentisierungsniveaus von der DA unterstützt werden:

- Lesen

- Schreiben (und Löschen)
Unter „Schreiben“ fallen das Einstellen von neuen Dokumenten und das Ändern von vorhandenen Dokumenten.

<!-- page: 6 -->

# 2.2 Ablage von Dokumenten

## 2.2.1 Kategorien

Um das spätere Suchen und Auffinden von Dokumenten zu erleichtern, muss es in der DA möglich sein, Dokumente bestimmten Kategorien zuzuordnen, die bspw. als Ordner in einer Hierarchie abgebildet werden können. Es müssen mindestens zwei vordefinierte Kategorien existieren. Eine Standardkategorie, der Dokumente zugeordnet werden, z.B. wenn vom Nutzer noch keine Kategorie erstellt wurde, sowie die Kategorie „Papierkorb“, der Dokumente zugeordnet werden, die gelöscht werden sollen.

Kategorien können hierarchisch in mehreren Ebenen gestaffelt werden.

## 2.2.2 Erstellung neuer Kategorien

Bei der Erstellung einer neuen Kategorie muss geprüft werden, ob in der übergeordneten Kategorie bereits eine Kategorie mit dem selben Namen existiert und ob für den Nutzer Schreibrechte bestehen.

Das Authentisierungsniveau für die neue Kategorie muss mindestens dem der übergeordneten Kategorie entsprechen. In Unterkategorien kann das geforderte Authentisierungsniveau nur erhöht werden.

## 2.2.3 Einstellen neuer Dokumente

Der Nutzer kann neue Dokumente

• von seinem Rechnersystem in die DA hochladen,

- eine Nachricht aus seinem Postfach in die DA speichern oder,

- einen Anhang einer Nachricht aus dem Postfach in der DA ablegen.

Die Dokumente können einer oder mehreren Kategorien zugeordnet werden. Wird für ein Dokument keine Kategorie ausgewählt, so wird es der Standardkategorie zugeordnet. Der Nutzer muss die notwendige Zugriffsberechtigung für die Kategorie(n) besitzen.

Das Dokument wird durch den DMDA einer Prüfung auf Schadsoftware unterzogen. Bei einer positiven Prüfung wird das Dokument nicht gespeichert, der Nutzer erhält eine entsprechende Meldung.

Wenn nicht genügend freier Speicherplatz verfügbar ist, muss der Nutzer per Meldung informiert werden.

Für das Dokument wird standardmäßig folgende Berechtigung gesetzt:

- Lesen: Dies ist gestattet für den angemeldeten Nutzer mit dem aktuellen Authentisierungsniveau,

<!-- page: 7 -->

- Schreiben: Dies ist gestattet für den angemeldeten Nutzer mit dem aktuellen Authentisierungsniveau. Die Berechtigung des Dokuments muss mindestens dem geforderten Authentisierungsniveau der Kategorie entsprechen, der das Dokument zugeordnet wird.

Es wird für jede eingestellte Datei ein Hashwert berechnet und gespeichert.

## 2.2.4 Herunterladen von Dokumenten

Der Nutzer darf nur Dokumente herunterladen können, für die er die Zugriffsberechtigung zum Lesen besitzt.

Vor dem Herunterladen muss der DMDA das Dokument auf Schadsoftware prüfen. Bei einer positiven Prüfung ist der Nutzer per Meldung zu informieren.

Der DMDA muss den Hashwert des Dokumentes prüfen. Stimmt der neu berechnete Hashwert nicht mit dem ursprünglichen Wert überein, so ist der Nutzer per Meldung zu informieren.

Danach ist das Herunterladen des Dokuments möglich.

## 2.2.5 Umbenennen von Dokumenten und Kategorien

Dokumente und Kategorien müssen umbenannt werden können.

Die Umbenennung findet statt, wenn der Nutzer schreibend auf das Dokument oder die Kategorie zugriffsberechtigt ist und der neue Name in der übergeordneten Kategorie noch nicht vorhanden ist.

Der Nutzer kann Dokumente und Kategorien nur umbenennen, wenn er die notwendige Berechtigung besitzt.

## 2.2.6 Löschen von Dokumenten

Der Nutzer kann Dokumente nur löschen, wenn er die notwendige Berechtigung besitzt.

Für die Löschung von Dokumenten ist ein zweistufiges Verfahren vorzusehen. Im ersten Schritt werden die Dokumente in die Kategorie „Papierkorb“ verschoben. Alle Zuordnungen zu anderen Kategorien werden entfernt. Im zweiten Schritt können die Dokumente aus der Kategorie „Papierkorb“ endgültig gelöscht werden.

Bei der endgültigen Löschung müssen die Dokumente sicher gelöscht werden. Alle Informationen zu den Dokumenten sind vollständig zu entfernen. Dies betrifft auch die Metadaten der Dokumente.

Der Nutzer muss ein oder mehrere Dokumente löschen können.

## 2.2.7 Löschen von Kategorien

Zur Löschung einer Kategorie muss der Nutzer die notwendige Berechtigung haben.

Die zu löschende Kategorie darf keine untergeordneten Kategorien oder zugeordnete Dateien enthalten.

<!-- page: 8 -->

Die vordefinierten Kategorien (Standardkategorie und „Papierkorb“) können nicht gelöscht werden.

## 2.2.8 Änderung der Berechtigungen für Dokumente und Kategorien

Bei der Änderung einer Berechtigung muss geprüft werden, ob

- das Authentisierungsniveau des Nutzers ausreichend ist, um die Dokumente oder Kategorie zu ändern.

- das aktuelle Authentisierungsniveau des Nutzers mindestens dem Authentisierungsniveau entspricht, das gesetzt werden soll.

Wenn die Bedingungen erfüllt sind, werden die Berechtigungen innerhalb der Metadaten entsprechend geändert.

Bei der rekursiven Änderung von Berechtigungen (wenn eine Kategorie geändert wird, die weitere Kategorien oder Dateien enthält) gelten folgende Regeln:

- Wird das Authentisierungsniveau einer Kategorie erhöht, so werden die Berechtigungen aller darin enthaltenen Dokumenten und Kategorien erhöht, für die das Authentisierungsniveau „normal“ benötigt wird. Die Berechtigungen aller anderen Dokumenten und Kategorien bleiben bestehen.

- Wenn das Authentisierungsniveau herabgesetzt wird, können die Berechtigungen aller enthaltenen Dokumente und Kategorien bestehen bleiben oder auf Wunsch ebenfalls herabgesetzt werden.

# 2.3 Suchen und Finden

Die Suchfunktion muss sowohl die Suche nach Kriterien wie Dateinamen und Kategorien als auch nach Dokumentinhalten von Standard-Dateiformaten in nicht durch den Nutzer zusätzlich verschlüsselten Dokumenten ermöglichen.

Suchkriterien können sein:

- Teile des Namens oder vollständiger Name der Datei, einschließlich Datei-Endung

• Teile des Namens oder vollständiger Name der Kategorie

• Datei-MIME-Typ (Format)

- Inhalt der Datei (Text)

- Einschränkungen hinsichtlich der Kategorien

• Datum und Zeit der letzten Änderung in der DA

Der Suchindex muss verschlüsselt gespeichert werden.

Die Ergebnisliste muss beinhalten:

<!-- page: 9 -->

- bei Kategorien:

- Kategorie-Pfad inkl. aller Kategoriebezeichnungen

URL

- bei Dokumenten

- Kategorie-Pfad inkl. aller Kategoriebezeichnungen

Dateiname

- Datum der letzten Änderung in der DA

URL

Bei der Suche wird beachtet, dass ausschließlich die Dokumente oder Kategorien berücksichtigt werden, die für den Nutzer und seinem derzeitigen Authentisierungsniveau lesbar sind.

Die Ergebnisliste muss nach Abschluss der Suche durch den DMDA sicher gelöscht werden.

## 2.4 Protokollierung der Aktivitäten

Um Anwendungsfehler oder Missbrauch feststellen zu können, müssen alle Aktionen protokolliert werden, die Dokumente und Kategorien betreffen.

Bei der Protokollierung der Aktionen ist sicher festzuhalten:

- Nutzerkennung

• Authentisierungsniveau des Nutzers

- Neue Metadaten

- Datum und Uhrzeit.

Der Nutzer kann auf Wunsch ein Protokoll über die Aktivitäten in der DA anfordern, das mit einer qualifizierten Signatur des DMDA versehen ist. Das Protokoll kann dem Nutzer mittels Anhang einer De-Mail oder als Download zur Verfügung gestellt werden.

Das Protokoll muss beinhalten:

- eine Liste der eingestellten Dokumente mit dem jeweiligen Hashwert und dem Namen des Hashalgorithmus,

• das aktuelle Authentisierungsniveau,

- eine Änderungshistorie der Dokumente.

Das Protokoll kann anhand folgender Merkmale eingeschränkt werden:

- Kategorie,

- Dateinamen,

- Zeitraum.

<!-- page: 10 -->

# 2.5 Verschlüsselung

Alle in der DA von De-Mail abgelegten Dokumente müssen durch den DMDA verschlüsselt abgelegt werden. Der DMDA hat zudem Sorge dafür zu tragen, dass vom Nutzer aus der DA angeforderten Dokumente entschlüsselt werden.

Darüber hinaus muss der Nutzer bei Bedarf auch seinerseits zusätzlich verschlüsselte Dokumente ablegen können. Der DMDA sollte hierzu geeignete Software empfehlen oder kann diese selbst zur Verfügung stellen.

# 2.6 Konfiguration

Die Konfiguration der DA sollte der Nutzer über eine Web-Oberfläche durchführen können.

Folgende Merkmale müssen je Dokument bzw. je Kategorie konfigurierbar sein:

• Erlaubte Zugriffsoperationen (vgl. Abschnitt 2.1.2)

- Minimales Authentisierungsniveau für die jeweilige Zugriffsoperation (vgl. Abschnitt 2.1.1)

<!-- page: 11 -->

# 3 Nicht-funktionale Anforderungen

Die in der DA eingestellten Dokumente müssen dem Nutzer vollständig und unverändert zur Verfügung gestellt werden, bis der Nutzer die betreffenden Dokumente selbst löscht oder das zugehörige De-Mail-Konto aufgelöst worden ist.

Jeder Nutzer eines De-Mail-Kontos hat einen minimalen Speicherplatz pro Konto zur Verfügung. Ist dieser Speicher noch nicht durch Daten des Nutzers belegt, muss ein Dokument in der DA abgelegt werden können. Der Nutzer muss gewarnt werden, falls seine DA nur noch über 10% freien Speicher verfügt, gemessen am maximal vorgesehenen Speicherplatz des De-Mail-Kontos.

<!-- page: 12 -->

# 4 Datenstrukturen

In diesem Abschnitt werden die in der DA verwendeten Datenstrukturen beschrieben. Es werden die Elemente der Datenstrukturen bestimmt und abstrakt definiert.

Die formale Definition der Datenstrukturen darf jeder DMDA selbst vornehmen.

## 4.1 Datei

In der DA eines Nutzers können beliebige Dateien gespeichert werden.

Zu jeder Datei werden die nachfolgend definierten Metadaten in der DA des Nutzers abgelegt.

<table><tr><td>Nr</td><td>Bezeichnung</td><td>Werte</td><td>Bemerkung</td></tr><tr><td>1</td><td>Nutzerkennung</td><td>Kennung und zugehörige De-Mail-Adresse</td><td>Kennzeichnung des Besitzers der Datei</td></tr><tr><td>2</td><td>Verweis auf Datei</td><td>Dateiname</td><td>Dateiname ist in der zugehörigen Kategorie eindeutig</td></tr><tr><td>3</td><td>Authentisierungs-Niveau</td><td>Normal/Hoch</td><td>Authentisierungsniveau des Nutzers bei der letzten Änderung</td></tr><tr><td>4</td><td>Datum und Zeit der letzten Änderung in der DA</td><td>Datum &amp; Zeit</td><td>sekundengenau</td></tr><tr><td>5</td><td>Kategorie-Zuordnung</td><td>Numerische Schlüsselwerte (siehe 4.2)</td><td>Optional, Mehrfachbelegung</td></tr><tr><td>6</td><td>Hashwert der Datei</td><td>Message-Digest</td><td></td></tr><tr><td>7</td><td>Größe der Datei</td><td>Numerischer Wert</td><td></td></tr><tr><td>8</td><td>Autorisierter Nutzer</td><td>Kennung oder zugehörige De-Mail-Adresse</td><td></td></tr><tr><td>9</td><td>Mindest-Auth.-Niveau - Lesen</td><td>Normal/Hoch</td><td></td></tr><tr><td>10</td><td>Mindest-Auth.-Niveau – Schreiben/Löschen</td><td>Normal/Hoch</td><td></td></tr></table>

Tabelle 1: Metadaten einer Datei

Der autorisierte Nutzer ist immer identisch mit der Nutzerkennung aus Tabelle 1. Die Metadaten werden von der DA des Nutzers erzeugt. Für jede einzelne Datei werden neue Metadaten definiert. Bei Änderungen oder Löschung der Datei oder der zugehörigen Zugriffsrechte werden die Metadaten ebenfalls geändert bzw. gelöscht.

<!-- page: 13 -->

# 4.2 Kategorien

Kategorien sind eigene Objekte, die hierarchisch angeordnet werden können. Sie können beispielsweise als Ordner oder Verzeichnisse abgebildet werden.

Jede Kategorie wird mindestens durch folgende Daten beschrieben:

<table><tr><td>Nr</td><td>Bezeichnung</td><td>Wert</td><td>Bemerkung</td></tr><tr><td>1</td><td>Schlüsselwert</td><td>Numerisch</td><td>Eindeutiger Wert in der DA des Nutzers (für die Zuordnung zur Datei)</td></tr><tr><td>2</td><td>Bezeichnung</td><td>Text</td><td></td></tr><tr><td>3</td><td>Übergeordnete Kategorie-Ebene</td><td>Numerisch</td><td>Optional: Referenz zu Nr.1</td></tr></table>

Tabelle 2: Daten der Kategorie (Teil 1)

Zusätzlich muss zu jedem Kategorie-Objekt folgende Ausprägung von Metadaten existieren:

<table><tr><td>Nr</td><td>Bezeichnung</td><td>Wert</td><td>Bemerkung</td></tr><tr><td>1</td><td>Nutzerkennung</td><td>Kennung und zugehörige De-Mail-Adresse</td><td>Kennzeichnung des Besitzers der Kategorie</td></tr><tr><td>2</td><td>Authentisierungs-Niveau</td><td>Normal/Hoch</td><td>Authentisierungsniveau des Nutzers bei der letzten Änderung</td></tr><tr><td>3</td><td>Datum und Zeit der letzten Änderung</td><td>Datum &amp; Zeit</td><td>Sekundengenau für jede Kategorie (unabhängig von Dateizuordnungen)</td></tr><tr><td>4</td><td>Autorisierter Nutzer</td><td>Kennung oder zugehörige De-Mail-Adresse</td><td></td></tr><tr><td>5</td><td>Mindest-Auth.-Niveau - Lesen</td><td>Normal/Hoch</td><td></td></tr><tr><td>6</td><td>Mindest-Auth.-Niveau – Ändern/Löschen</td><td>Normal/Hoch</td><td></td></tr></table>

Tabelle 3: Metadaten der Kategorie (Teil 2)

Der autorisierte Nutzer ist immer identisch mit der Nutzerkennung aus Tabelle 3.

# 4.3 Meldungen

Meldungen sind Informationen der DA an den Nutzer und können in Abhängigkeit der Benutzerschnittstelle, die der Nutzer verwendet, unterschiedlich dargestellt und bekannt gemacht

<!-- page: 14 -->

werden. Bspw. können sie im Webbrowser dargestellt oder auch als Meldungs-Nachricht (siehe [TR DM FU PVD]) in das Postfach des Nutzers übermittelt werden.

<!-- page: 15 -->

# 5 Aktivitätsdiagramm

In diesem Abschnitt wird der funktionale Ablauf der DA für Upload, Download sowie zur Verwaltung und Suche von Dateien (in diesem Zusammenhang die Dokumente) in einem Aktivitätsdiagramm dargestellt. Eine Legende zu den Symbolen des Aktivitätsdiagramms findet sich in Abschnitt 8. Eine detaillierte technisch-funktionale Beschreibung der einzelnen Aktionen bzw. Schritte des Aktivitätsdiagramms erfolgt im Abschnitt 6.

<!-- page: 16 -->

![Figure](images/image_000000_71714e31f2b6b82f.png)

<!-- page: 17 -->

![Figure](images/image_000001_54a9760e166d0a4b.png)

<!-- page: 18 -->

![Figure](images/image_000002_cef152c6d95d56d7.png)

<!-- page: 19 -->

![Figure](images/image_000003_4d1532a879cc8f84.png)

<!-- page: 20 -->

![Figure](images/image_000004_e14dc0e1882a54e5.png)

<!-- page: 21 -->

## 5 Aktivitätsdiagramm

![Figure](images/image_000005_52bc317dd0224db0.png)

<!-- page: 22 -->

# 6 Funktionale Beschreibung

Im Folgenden werden die einzelnen Schritte des Aktivitätsdiagramms aus Abschnitt 5 für Upload, Download sowie zur Verwaltung und Suche von Dokumenten und Dateien beschrieben. Eine Beschreibung, wie die einzelnen Schritte strukturiert sind, findet sich in Abschnitt 9. Alternativ zu der unten dargestellten Schrittfolge kann eine Anmeldung auch vor Schritt 1 erfolgen, z.B. bei Web-basierten Anwendungen. Funktionen, die vom System wiederholt ausgeführt werden oder vom Nutzer interaktiv aufgerufen werden können, wenn er an seiner DA angemeldet ist, werden in Abschnitt 7 dargestellt. Die referenzierten Funktionen des Account-, Schadsoftware- und Zeitdienstes werden in [TR DM ACM FU] und [TR DM IT-BInfra FU] erläutert.

## 6.1 Upload und Download von Dateien

### 6.1.1 Upload einer Datei in die DA

<table><tr><td>Schritt 1</td><td>Datei(en) auswählen</td></tr><tr><td>Kurzbeschreibung</td><td>Der Nutzer wählt die Datei(en) im lokalen System, die er in der DA speichern möchte.</td></tr><tr><td>Akteure</td><td>Nutzer</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Datei(en)(Die ausgewählten Dateien können bereits durch den Nutzer verschlüsselt worden sein)</td></tr><tr><td>Ergebnis</td><td>Datei(en) ausgewählt</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Auswahl der Datei(en) in einem lokal verfügbaren Speicherbereich</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Keine Auswahl getroffen</td></tr><tr><td>Schritt 2</td><td>Entscheidungsknoten: Soll die Datei(en) verschlüsselt werden, bevor sie auf dem Server gespeichert wird</td></tr><tr><td>Kurzbeschreibung</td><td>Durch den Nutzer wird entschieden, ob die Datei(en) verschlüsselt werden soll.</td></tr><tr><td>ja</td><td>Schritt 3</td></tr><tr><td>nein</td><td>Schritt 4</td></tr><tr><td>Schritt 3</td><td>Datei(en) auf Nutzer-Seite verschlüsseln</td></tr><tr><td>Kurzbeschreibung</td><td>Die Datei(en) werden auf Seite des Nutzers verschlüsselt.</td></tr></table>

<!-- page: 23 -->

<table><tr><td>Akteure</td><td>Nutzer</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>VerschlüsselungsmethodeVerschlüsselungsschlüssel des NutzersDatei(en)</td></tr><tr><td>Ergebnis</td><td>Verschlüsselte Datei(en)</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Es wird mit einem auf dem Nutzer-System verfügbarenVerschlüsselungstool eine Verschlüsselung der Datei vorgenommen.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: kein geeigneter Verschlüsselungsschlüssel vorhandenFC-02: Verschlüsselungsmethode wird nicht unterstützt</td></tr><tr><td>Schritt 4</td><td>Kategorie(n) auswählen</td></tr><tr><td>Kurzbeschreibung</td><td>Es wird definiert, zu welchen Kategorie(n) und welcher Kategorie-Ebene die Datei(en) zugeordnet werden sollen.Hinweis: Welche Kategorien existieren, kann über die Suche-Funktion in Abschnitt 6.3 erfahren werden.</td></tr><tr><td>Akteure</td><td>DA-Dienst</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Kategorie-EbeneKategorie(n)</td></tr><tr><td>Ergebnis</td><td>Zuordnung der Kategorie(n) bzw. der Kategorie-Ebene(n) getroffen.</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Der Nutzer wählt die Kategorie(n) aus, die der heraufzuladenden Datei(en) zugeordnet werden sollen.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Keine Kategorie(n) ausgewählt.FC-02: Kategorie vom Typ Papierkorb kann nicht gewählt werden.</td></tr><tr><td>Schritt 5</td><td>Datei(en) auf den De-Mail-Server übertragen</td></tr><tr><td>Kurzbeschreibung</td><td>Die Datei(en) werden an den DA-Dienst übertragen, der diese entgegennimmt.</td></tr><tr><td>Akteure</td><td>Nutzer, DA-Dienst</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td>Sicherer Kanal zwischen Kommunikationspartnern aufgebaut</td></tr></table>

<!-- page: 24 -->

<table><tr><td></td><td>Kategorie(n) und Datei(en) ausgewählt.</td></tr><tr><td>Input</td><td>Kategorie(n) und jeweilige Kategorie-Ebenen Datei(en)</td></tr><tr><td>Ergebnis</td><td>Datei(en) auf Seite des Nutzers versendet.</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Der Nutzer initiiert den Upload der Datei(en).Der DA-Dienst nimmt die Daten entgegen.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: DA hat die Datei(en) nicht angenommen.</td></tr><tr><td>Schritt 6</td><td>Datei(en) auf dem De-Mail-Server empfangen</td></tr><tr><td>Kurzbeschreibung</td><td>Die Datei(en) werden durch den DA-Dienst empfangen.</td></tr><tr><td>Akteure</td><td>DA-Dienst</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td>Sicherer Kanal zwischen Kommunikationspartnern aufgebaut.</td></tr><tr><td>Input</td><td>Kategorie(n) und jeweilige Kategorie-EbeneDatei(en)</td></tr><tr><td>Ergebnis</td><td>Datei(en) sind auf Seiten des DA-Dienstes entgegengenommen worden.</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Der DA-Dienst nimmt die Daten entgegen.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Nutzer nicht am De-Mail-Konto angemeldet.</td></tr><tr><td>Schritt 7</td><td>Prüfung zur Speicherung</td></tr><tr><td>Kurzbeschreibung</td><td>Der Upload wird hinsichtlich der Berechtigungen geprüft.</td></tr><tr><td>Akteure</td><td>DA-Dienst, Account-Dienst</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Kategorie(n) und zugehörige Kategorie-EbenenDatei(en)Authentisierungsniveau des Nutzers</td></tr><tr><td>Ergebnis</td><td>Prüfungen sind abgeschlossen</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Prüfung, ob die Kategorien in der jeweiligen Kategorie-Ebenen existieren,Prüfung, ob die Berechtigungen zum Schreiben gegeben sind,Prüfung, ob die Datei(en) nicht bereits mit dem gleichen</td></tr></table>

<!-- page: 25 -->

<table><tr><td></td><td>Dateinamen in den Kategorien existieren,Prüfung, ob ausreichend Speicher in der DA verfügbar ist,Aufruf der Funktion 2.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Kategorien nicht existentFC-02: Berechtigungen reichen nicht ausFC-03: Dateiname ist bereits in einer der angegebenen Kategorien existentFC-04: Zu wenig SpeicherplatzFC-05: Datei(en) enthalten Malware</td></tr><tr><td>Schritt 8</td><td>Entscheidungsknoten: positiv abgeschlossene Prüfung</td></tr><tr><td>Kurzbeschreibung</td><td>Existieren aus Schritt 7 keine Fehler, gilt die Prüfung als positiv abgeschlossen.</td></tr><tr><td>ja</td><td>Schritt 10</td></tr><tr><td>nein</td><td>Schritt 9</td></tr><tr><td>Schritt 9</td><td>Fehlermeldung erstellen</td></tr><tr><td>Kurzbeschreibung</td><td>Es wird eine Fehlermeldung erstellt und an den Nutzer übermittelt.</td></tr><tr><td>Akteure</td><td>DA-Dienst</td></tr><tr><td>Auslöser</td><td>DA-Dienst</td></tr><tr><td>Vorbedingung</td><td>Sicherer Kanal zwischen Kommunikationspartnern aufgebaut</td></tr><tr><td>Input</td><td>Fehlercode</td></tr><tr><td>Ergebnis</td><td>Fehlermeldung ist erstellt und an den Nutzer gesandt.</td></tr><tr><td>Nachbedingung</td><td>Stopp</td></tr><tr><td>Ablauf</td><td>Der Fehlermeldung wird aus dem Fehlercode abgeleitet.Die Fehlermeldung wird an den Nutzer gesandt.</td></tr><tr><td>Fehlerfälle</td><td></td></tr><tr><td>Schritt 10</td><td>Default-Berechtigungen setzen</td></tr><tr><td>Kurzbeschreibung</td><td>Für die Datei(en) werden die Default-Berechtigungen gesetzt.</td></tr><tr><td>Akteure</td><td>DA-Dienst, Account-Dienst</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Datei(en)Authentisierungsniveau</td></tr><tr><td>Ergebnis</td><td>Default-Berechtigungen sind gesetzt.</td></tr></table>

<!-- page: 26 -->

<table><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Durch das System werden die Standard-Werte für die Berechtigungen gesetzt:Lesen – gestattet für angemeldeten Nutzer mit aktuellen Authentisierungsniveau,Schreiben – gestattet für angemeldeten Nutzer mit aktuellen AuthentisierungsniveauDie Berechtigung des Dokuments muss mindestens dem geforderten Authentisierungsniveau der Kategorie entsprechen, in die das Dokument eingefügt wird.</td></tr><tr><td>Fehlerfälle</td><td></td></tr><tr><td>Schritt 11</td><td>Hashwerte der Datei ermitteln</td></tr><tr><td>Kurzbeschreibung</td><td>Es werden die Hashwerte der Datei(en) ermittelt.</td></tr><tr><td>Akteure</td><td>DA-Dienst</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Datei(en)</td></tr><tr><td>Ergebnis</td><td>Ein Hashwert für die Metadaten wurde pro Datei ermittelt.</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Es werden Hashwerte der Datei(en) ermittelt, der in den Metadaten der jeweiligen Datei gespeichert wird.</td></tr><tr><td>Fehlerfälle</td><td></td></tr><tr><td>Schritt 12</td><td>Datei(en) durch den DMDA verschlüsseln</td></tr><tr><td>Kurzbeschreibung</td><td>Die Datei(en) werden mittels einem DMDA-Schlüssel verschlüsselt</td></tr><tr><td>Akteure</td><td>DA-Dienst</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Unverschlüsselte Datei(en), Verschlüsselungsschlüssel (DMDA)</td></tr><tr><td>Ergebnis</td><td>Die Datei(en) liegen nur noch als verschlüsselte Datei auf Seite des DMDA vor.</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Verschlüsselung der Datei(en)Unverschlüsselte Datei(en) im Speicher löschen</td></tr><tr><td>Fehlerfälle</td><td>FC-01: kein DMDA-bezogenere Verschlüsselungsschlüssel vorhanden</td></tr></table>

<!-- page: 27 -->

<table><tr><td>Schritt 13</td><td>Datei(en) speichern</td></tr><tr><td>Kurzbeschreibung</td><td>Die verschlüsselten Datei(en) werden in der DA gespeichert.</td></tr><tr><td>Akteure</td><td>DA-Dienst</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Kategorie-Ebene, Kategorie(n)Verschlüsselte Datei(en)</td></tr><tr><td>Ergebnis</td><td>Verschlüsselte Datei(en) im DA des Nutzers gespeichert.</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Die Datei(en) werden im DA gespeichert.Ist nur noch &lt;10 % des Speicherplatzes innerhalb der DA frei, ist eine Meldung an den Nutzer zu senden (Funktion 3).</td></tr><tr><td>Fehlerfälle</td><td></td></tr><tr><td>Schritt 14</td><td>Meta-Daten speichern</td></tr><tr><td>Kurzbeschreibung</td><td>Die Metadaten zu den Datei(en) werden gespeichert.</td></tr><tr><td>Akteure</td><td>DA-Dienst</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>DateizuordnungAuthentisierungsniveauBerechtigungenDatum und Zeit zum Zeitpunkt der Speicherung im De-SafeHashwerte der Datei(en)</td></tr><tr><td>Ergebnis</td><td>Die Metadaten wurden in der DA des Nutzers gespeichert und der jeweiligen Datei(en) zugeordnet.</td></tr><tr><td>Nachbedingung</td><td>Funktion 1</td></tr><tr><td>Ablauf</td><td>Die einzelnen Attribute der Metadaten werden genommen und als Metadatensatz gespeichert.Es erfolgt eine Meldung an den Nutzer.</td></tr><tr><td>Fehlerfälle</td><td></td></tr><tr><td>Schritt 15</td><td>Meldung an den Nutzer</td></tr><tr><td>Kurzbeschreibung</td><td>Es wird eine Erfolgsmeldung an den Nutzer geschickt.</td></tr><tr><td>Akteure</td><td>DA-Dienst</td></tr></table>

<!-- page: 28 -->

<table><tr><td>Auslöser</td><td>DA-Dienst</td></tr><tr><td>Vorbedingung</td><td>Sicherer Kanal zwischen Kommunikationspartnern aufgebaut</td></tr><tr><td>Input</td><td>Erfolgsmeldung</td></tr><tr><td>Ergebnis</td><td>Eine Erfolgsmeldung wurde erstellt und an den Nutzer übermittelt.</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Es wird eine Meldung erstellt.Diese Meldung wird an den Nutzer übermittelt.</td></tr><tr><td>Fehlerfälle</td><td></td></tr><tr><td>Schritt 16</td><td>Meldung empfangen</td></tr><tr><td>Kurzbeschreibung</td><td>Eine Meldung wird auf Nutzerseite empfangen.</td></tr><tr><td>Akteure</td><td>Nutzer</td></tr><tr><td>Auslöser</td><td>DA-Dienst</td></tr><tr><td>Vorbedingung</td><td>Sicherer Kanal zwischen Kommunikationspartnern aufgebaut</td></tr><tr><td>Input</td><td>Meldung</td></tr><tr><td>Ergebnis</td><td>Die Meldung wurde auf Nutzerseite empfangen.</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Die Meldung wird vom Nutzer entgegengenommen.</td></tr><tr><td>Fehlerfälle</td><td></td></tr><tr><td>Schritt 17</td><td>Meldung darstellen</td></tr><tr><td>Kurzbeschreibung</td><td>Die Meldung wird auf Seite des Nutzers dargestellt.</td></tr><tr><td>Akteure</td><td>Nutzer</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Meldung</td></tr><tr><td>Ergebnis</td><td>Die Darstellung der Meldung erfolgte.</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Die Meldungsinformationen werden durch die Client-Komponente interpretiert.Die Darstellung erfolgt entsprechend den Inhalten der Meldung (Fehler, Erfolg).</td></tr><tr><td>Fehlerfälle</td><td></td></tr></table>

Tabelle 4: Schritte zum Upload von Dateien

<!-- page: 29 -->

# 6.1.2 Download von Dateien

<table><tr><td>Schritt 18</td><td>Herunterzuladende Datei(en) auswählen</td></tr><tr><td>Kurzbeschreibung</td><td>Der Nutzer wählt die Dateien, die aus seiner DA auf den Speicher des Nutzersystems als Kopie heruntergeladen werden sollen.</td></tr><tr><td>Akteure</td><td>Nutzer</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td>Zusammenstellung der Liste, ggf. über die Suche-Funktion (siehe 6.3)</td></tr><tr><td>Input</td><td>Datei(en) und die zugehörigen Kategorie-Ebenen und Kategorien</td></tr><tr><td>Ergebnis</td><td>Liste der herunterzuladenden Dateien</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Erstellung der Liste der herunterzuladenden Dateien mit Adressierung (Kategorie)</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Liste ist leer</td></tr><tr><td>Schritt 19</td><td>Liste der herunterzuladenden Dateien übermitteln</td></tr><tr><td>Kurzbeschreibung</td><td>Die Liste wird durch den Nutzer an den DA-Dienst übergeben.</td></tr><tr><td>Akteure</td><td>Nutzer, DA-Dienst</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td>Sicherer Kanal zwischen Kommunikationspartnern aufgebaut</td></tr><tr><td>Input</td><td>Liste der herunterzuladenden Dateien mit Adressierung (Kategorie)</td></tr><tr><td>Ergebnis</td><td>Die Liste der herunterzuladenden Dateien wurde an den DA-Dienst übergeben.</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Der Nutzer übergibt die Liste an den DA-Dienst.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: keine Liste übermitteltFC-02: Liste ist leer</td></tr><tr><td>Schritt 20</td><td>Liste der herunterzuladenden Dateien empfangen</td></tr><tr><td>Kurzbeschreibung</td><td>Die Liste wird durch den DA-Dienst empfangen.</td></tr><tr><td>Akteure</td><td>DA-Dienst</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td>Sicherer Kanal zwischen Kommunikationspartnern aufgebaut</td></tr><tr><td>Input</td><td>Liste der herunterzuladenden Dateien mit Adressierung (Kategorie)</td></tr><tr><td>Ergebnis</td><td>Die Liste der herunterzuladenden Dateien wurde vom DA-Dienst</td></tr></table>

<!-- page: 30 -->

<table><tr><td></td><td>empfangen.</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Die Liste wird durch den DA-Dienst zur weiteren Verarbeitung empfangen.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: keine Liste übermitteltFC-02: Liste ist leerFC-03: Nutzer am De-Mail-Konto nicht angemeldet</td></tr><tr><td>Schritt 21</td><td>Möglichkeit zum Herunterladen prüfen</td></tr><tr><td>Kurzbeschreibung</td><td>Die Liste zum Herunterladen von Dateien wird hinsichtlich der Berechtigungen geprüft.</td></tr><tr><td>Akteure</td><td>DA-Dienst, Account-Dienst</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td>Liste der herunterzuladenden Dateien wurde an den DA-Dienst übertragen.</td></tr><tr><td>Input</td><td>Liste der herunterzuladenden Dateien Authentisierungsniveau</td></tr><tr><td>Ergebnis</td><td>Prüfungen sind abgeschlossen.</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Prüfung, ob die Dateien in den jeweiligen angegebenen Kategorie-Ebene existierenPrüfung, ob die Berechtigung zum Lesen mit dem Authentisierungsniveau des angemeldeten Nutzers gegeben istAufruf von Funktion 2</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Datei nicht existentFC-02: Berechtigungen reichen nicht ausFC-03: Datei enthält Malware</td></tr><tr><td>Schritt 22</td><td>Entscheidungsknoten: positiv abgeschlossene Prüfung</td></tr><tr><td>Kurzbeschreibung</td><td>Existieren aus Schritt 21 keine Fehler, gilt die Prüfung als positiv abgeschlossen.</td></tr><tr><td>ja</td><td>Schritt 24</td></tr><tr><td>nein</td><td>Schritt 23</td></tr><tr><td>Schritt 23</td><td>Fehler- bzw. Warnmeldung an den Nutzer</td></tr><tr><td>Kurzbeschreibung</td><td>Im Fall von FC-01 und FC-02 wird eine Fehlermeldung erstellt und an den Nutzer übermittelt.Im Fall von FC-03 Warnmeldung mit Auswahl für den Nutzer, ob die</td></tr></table>

<!-- page: 31 -->

<table><tr><td></td><td>Malware-infizierte Datei trotz der Gefahren heruntergeladen werden soll.</td></tr><tr><td>Akteure</td><td>DA-Dienst</td></tr><tr><td>Auslöser</td><td>DA-Dienst</td></tr><tr><td>Vorbedingung</td><td>Sicherer Kanal zwischen Kommunikationspartnern aufgebaut</td></tr><tr><td>Input</td><td>Fehlercode</td></tr><tr><td>Ergebnis</td><td>Eine Meldung mit der Fehlerbeschreibung wurde erstellt.</td></tr><tr><td>Nachbedingung</td><td>Bei FC-01, FC-02 und bei Nutzer-bestätigten Abbruch bei FC-03:StoppBei Nutzer-bestätigten Fortführung des Downloads: Schritt 24</td></tr><tr><td>Ablauf</td><td>Bei FC01-, FC-02:Das System erstellt eine Fehlermeldung.Das System übermittelt diese Fehlermeldung an den Nutzer.Bei FC-03:Das System erstellt eine Warnmeldung mit der Wahl zur Fortführung des Downloads oder Abbruch des Downloads durch den NutzerDas System übermittelt diese Warnmeldung an den Nutzer.Das System wertet die Entscheidung des Nutzers aus.Das System führt die entsprechende Nachbedingung aus.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Fehlermeldung wird vom Nutzer-System nicht angenommen.</td></tr><tr><td>Schritt 24</td><td>Entschlüsseln der Datei durch den DMDA</td></tr><tr><td>Kurzbeschreibung</td><td>Die durch den DMDA verschlüsselte Datei wird durch den DMDA entschlüsselt.</td></tr><tr><td>Akteure</td><td>DA-Dienst</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td>Positiv abgeschlossene Prüfung in Schritt 22</td></tr><tr><td>Input</td><td>Verschlüsselte Datei, Entschlüsselungsschlüssel des DMDA</td></tr><tr><td>Ergebnis</td><td>Entschlüsselte Datei für die Übermittlung an den Nutzer, die in der DA gespeicherte Datei bleibt verschlüsselt</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Entschlüsselung der Datei</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Kein DMDA-bezogener Entschlüsselungsschlüssel vorhanden</td></tr><tr><td>Schritt 25</td><td>Integrität prüfen</td></tr></table>

<!-- page: 32 -->

<table><tr><td>Kurzbeschreibung</td><td>Es wird geprüft, ob die Dateien dem Zustand entsprechen, in dem sie bei der Speicherung durch den Nutzer übergeben wurden.</td></tr><tr><td>Akteure</td><td>DA-Dienst</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Herunterzuladende Dateien und zugehörige Metadaten</td></tr><tr><td>Ergebnis</td><td>Abgeschlossene Verifikation hinsichtlich der Integrität der Dateien</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Das System erstellt den Hashwert der herunterzuladenden Datei und vergleicht diesen mit dem Hashwert, der bei der Speicherung der Datei in den Metadaten erfasst wurde.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Integrität nicht gegeben, Datei oder Metadaten-Eintrag wurde geändert</td></tr><tr><td>Schritt 26</td><td>Dateien an den Nutzer-Client übermitteln</td></tr><tr><td>Kurzbeschreibung</td><td>Die Dateien, die zum Herunterladen angefragt sind, werden an den Nutzer-Client übertragen.</td></tr><tr><td>Akteure</td><td>DA-Dienst, Nutzer</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td>Sicherer Kanal zwischen Kommunikationspartnern aufgebaut</td></tr><tr><td>Input</td><td>Dateien und zugehörige Kategorie</td></tr><tr><td>Ergebnis</td><td>Dateien wurden an das Client-System transferiert.</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Es werden die Dateien inkl. der Kategorien an das Client-System transferiert.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Daten werden vom Client nicht angenommen</td></tr><tr><td>Schritt 27</td><td>Dateien auf dem Nutzer-Client empfangen</td></tr><tr><td>Kurzbeschreibung</td><td>Die Dateien, die zum Herunterladen angefragt sind, werden auf Seite des Nutzer-Client empfangen.</td></tr><tr><td>Akteure</td><td>Nutzer</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td>Sicherer Kanal zwischen Kommunikationspartnern aufgebaut</td></tr><tr><td>Input</td><td>Dateien und zugehörige Kategorie</td></tr><tr><td>Ergebnis</td><td>Dateien wurden auf dem Client-System gespeichert</td></tr><tr><td>Nachbedingung</td><td></td></tr></table>

<!-- page: 33 -->

<table><tr><td>Ablauf</td><td>Das Client-System übernimmt die Daten oder Meldungen in den Speicher.</td></tr><tr><td>Fehlerfälle</td><td></td></tr><tr><td>Schritt 28</td><td>Entscheidungsknoten: Ist die Datei auf dem Nutzer-Client verschlüsselt worden</td></tr><tr><td>Kurzbeschreibung</td><td>Prüfung, ob die Datei durch den Nutzer vor der Übermittlung an den DA-Dienst verschlüsselt wurde.</td></tr><tr><td>ja</td><td>Schritt 29</td></tr><tr><td>nein</td><td>Schritt 30</td></tr><tr><td>Schritt 29</td><td>Dateien auf dem Nutzer-Client entschlüsseln</td></tr><tr><td>Kurzbeschreibung</td><td>Die Dateien, die durch den Nutzer verschlüsselt an den DA-Dienst übertragen worden sind, werden auf dem Client wieder entschlüsselt.</td></tr><tr><td>Akteure</td><td>Nutzer</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td>Die Daten waren vor der Speicherung in der DA verschlüsselt.</td></tr><tr><td>Input</td><td>Zu entschlüsselnde DateiEntschlüsselungsmethodeEntschlüsselungsschlüssel des Nutzers</td></tr><tr><td>Ergebnis</td><td>Dateien wurden wieder entschlüsselt und liegen unverschlüsselt vor</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Entschlüsselung der verschlüsselten DateiLöschen der verschlüsselten Datei</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Ungültiger Nutzer-bezogener EntschlüsselungsschlüsselFC-02: Nicht unterstützte Entschlüsselungsmethode</td></tr><tr><td>Schritt 30</td><td>Dateien auf dem Datenträger des Nutzers speichern</td></tr><tr><td>Kurzbeschreibung</td><td>Die heruntergeladenen und unverschlüsselten Dateien werden auf dem Datenträger des Nutzers gespeichert.</td></tr><tr><td>Akteure</td><td>Nutzer</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td>Schritt 29 (bei verschlüsselten Dateien) oder Schritt 28 (bei unverschlüsselten Dateien)</td></tr><tr><td>Input</td><td>Heruntergeladene Dateien und zugehörige KategorienDatenträger des Nutzers und Download-Verzeichnisses</td></tr><tr><td>Ergebnis</td><td>Dateien sind auf dem Datenträger innerhalb des Download-Verzeichnisses des Nutzers gespeichert. (Wenn die Datei durch den</td></tr></table>

<!-- page: 34 -->

<table><tr><td></td><td>Nutzer vor dem Hochladen bereits verschlüsselt wurde, muss der Nutzer die Datei noch entschlüsseln)</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Der Nutzer gibt den Datenträger und das Download-Verzeichnis an.Das Client-System speichert die Dateien im Download-Verzeichnis ab.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Datenträger existiert nichtFC-02: Download-Verzeichnis existiert nichtFC-03: Datei existiert bereits im entsprechenden Datenträger-Verzeichnis</td></tr></table>

Tabelle 5: Schritte zum Download von Dateien

# 6.2 Verwaltung von Dateien/Kategorien

## 6.2.1 Erstellen einer Kategorie

<table><tr><td>Schritt 31</td><td>Antrag für eine neue Kategorie erstellen</td></tr><tr><td>Kurzbeschreibung</td><td>Der Nutzer beantragt eine beliebige neue Kategorie in seiner DA.</td></tr><tr><td>Akteure</td><td>Nutzer</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Kategorie-BezeichnungKategorie-Ebene (Default: Wurzel im DA des Nutzers)</td></tr><tr><td>Ergebnis</td><td>Antrag für eine neue Kategorie wurde erstellt</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Aufruf der Funktion zum Erstellen von Kategorien im DAAngabe der Bezeichnung und weiterer Daten zur Kategorie</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Keine Bezeichnung angegebenFC-02: Ungültige Bezeichnung</td></tr><tr><td>Schritt 32</td><td>Antrag für neue Kategorie übermitteln</td></tr><tr><td>Kurzbeschreibung</td><td>Der Antrag für neue Kategorie wurde übermittelt.</td></tr><tr><td>Akteure</td><td>Nutzer</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr></table>

<!-- page: 35 -->

<table><tr><td>Vorbedingung</td><td>Sicherer Kanal zwischen Kommunikationspartnern aufgebaut</td></tr><tr><td>Input</td><td>Antrag (Kategorie-Bezeichnung, Kategorie-Ebene)</td></tr><tr><td>Ergebnis</td><td>Antrag wurde an den DA-Dienst übergeben</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Antrag wurde an den DA-Dienst übermittelt</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Antrag wird vom DA-Dienst nicht angenommen</td></tr><tr><td>Schritt 33</td><td>Antrag für neue Kategorie entgegengenommen</td></tr><tr><td>Kurzbeschreibung</td><td>Der DA-Dienst nimmt den Antrag für eine neue Kategorie entgegen.</td></tr><tr><td>Akteure</td><td>DA-Dienst</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td>Sicherer Kanal zwischen Kommunikationspartnern aufgebaut</td></tr><tr><td>Input</td><td>Antrag (Kategorie-Bezeichnung, Kategorie-Ebene)</td></tr><tr><td>Ergebnis</td><td>Antrag wurde durch den DA-Dienst entgegengenommen.</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Antrag wird durch den DA-Dienst entgegengenommen.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Nutzer nicht am De-Mail-Konto angemeldet</td></tr><tr><td>Schritt 34</td><td>Beantragte Daten prüfen</td></tr><tr><td>Kurzbeschreibung</td><td>Der DA-Dienst prüft den Antrag.</td></tr><tr><td>Akteure</td><td>DA-Dienst, Account-Dienst</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Kategorie-BezeichnungKategorie-EbeneAuthentisierungsniveau des NutzersWeitere Metadaten zur eigenen Berechtigung</td></tr><tr><td>Ergebnis</td><td>Kategorie verifiziert</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Entgegennahme der AntragsdatenPrüfung, ob die Kategorie-Ebene existiertPrüfung, ob die Schreibrechte innerhalb der Kategorie-Ebene bei genutztem Authentisierungsniveau ausreichenPrüfung, ob bereits die gleiche Kategorie-Bezeichnung in der Kategorie-Ebene existiert</td></tr></table>

<!-- page: 36 -->

<table><tr><td>Fehlerfälle</td><td>FC-01: Kategorie-Bezeichnung in der Kategorie-Ebene schon vorhandenFC-02: angegebene Kategorie-Ebene existiert nichtFC-03: Keine Schreibberechtigung bei genutztem Authentisierungsniveau</td></tr><tr><td>Schritt 35</td><td>Entscheidungsknoten: positiv abgeschlossene Prüfung</td></tr><tr><td>Kurzbeschreibung</td><td>Existieren aus Schritt 34 keine Fehler, gilt die Prüfung als positiv abgeschlossen.</td></tr><tr><td>ja</td><td>Schritt 37</td></tr><tr><td>nein</td><td>Schritt 36</td></tr><tr><td>Schritt 36</td><td>Fehlermeldung an den Nutzer senden</td></tr><tr><td>Kurzbeschreibung</td><td>Es wird eine Fehlermeldung erstellt und an den Nutzer übermittelt.</td></tr><tr><td>Akteure</td><td>DA-Dienst</td></tr><tr><td>Auslöser</td><td>DA-Dienst</td></tr><tr><td>Vorbedingung</td><td>Sicherer Kanal zwischen Kommunikationspartnern aufgebaut</td></tr><tr><td>Input</td><td>Fehlercode</td></tr><tr><td>Ergebnis</td><td>Eine Meldung mit der Fehlerbeschreibung wurde erstellt.</td></tr><tr><td>Nachbedingung</td><td>Stopp</td></tr><tr><td>Ablauf</td><td>Das System erstellt eine Fehlermeldung.Das System übermittelt diese Fehlermeldung an den Nutzer.</td></tr><tr><td>Fehlerfälle</td><td></td></tr><tr><td>Schritt 37</td><td>Kategorie erstellen</td></tr><tr><td>Kurzbeschreibung</td><td>Im DA wird eine neue Kategorie erstellt.</td></tr><tr><td>Akteure</td><td>DA-Dienst</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td>Schritt 34 ohne Fehlermeldung</td></tr><tr><td>Input</td><td>Kategorie-BezeichnungKategorie-EbeneAuthentisierungsniveauWeitere Metadaten zur eigenen Berechtigung</td></tr><tr><td>Ergebnis</td><td>Kategorie existiert</td></tr><tr><td>Nachbedingung</td><td>Funktion 1</td></tr><tr><td>Ablauf</td><td>Erstellung der Meta-Daten</td></tr></table>

<!-- page: 37 -->

<table><tr><td></td><td>Anlegen der KategorieDas Authentisierungsniveau muss mindestens dem der übergeordneten Kategorie entsprechen. In Unterkategorien kann das geforderte Authentisierungsniveau nur erhöht werden.Meldung an den Nutzer</td></tr><tr><td>Fehlerfälle</td><td></td></tr><tr><td>Schritt 38</td><td>Meldung an den Nutzer</td></tr><tr><td>Kurzbeschreibung</td><td>Es wird eine Meldung erstellt und an den Nutzer übermittelt.</td></tr><tr><td>Akteure</td><td>DA-Dienst</td></tr><tr><td>Auslöser</td><td>DA-Dienst</td></tr><tr><td>Vorbedingung</td><td>Sicherer Kanal zwischen Kommunikationspartnern aufgebaut</td></tr><tr><td>Input</td><td>Erfolgsmeldung</td></tr><tr><td>Ergebnis</td><td>Eine Meldung wurde erstellt.</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Das System erstellt eine Meldung.Das System übermittelt diese Meldung an den Nutzer.</td></tr><tr><td>Fehlerfälle</td><td></td></tr><tr><td>Schritt 39</td><td>Meldung empfangen</td></tr><tr><td>Kurzbeschreibung</td><td>Es wird eine Meldung durch den Nutzer empfangen.</td></tr><tr><td>Akteure</td><td>Nutzer</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td>Sicherer Kanal zwischen Kommunikationspartnern aufgebaut</td></tr><tr><td>Input</td><td></td></tr><tr><td>Ergebnis</td><td>Meldung wurde auf Seite des Nutzers empfangen.</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Empfang der Meldung des DA-Dienstes durch den Nutzer</td></tr><tr><td>Fehlerfälle</td><td></td></tr><tr><td>Schritt 40</td><td>Meldung darstellen</td></tr><tr><td>Kurzbeschreibung</td><td>Die Inhalte der Meldung</td></tr><tr><td>Akteure</td><td>Nutzer</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Meldungsinhalte</td></tr></table>

<!-- page: 38 -->

<table><tr><td>Ergebnis</td><td>Die Meldung wurde dem Nutzer dargestellt.</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Die vom DA-Dienst empfangene Nachricht wird dem Benutzer nach Aufarbeitung dargestellt.</td></tr><tr><td>Fehlerfälle</td><td></td></tr></table>

Tabelle 6: Schritte zum Erstellen einer Kategorie

# 6.2.2 Umbenennen von Dateien/Kategorien

<table><tr><td>Schritt 41</td><td>Antrag zum Umbenennen einer Datei/Kategorie erstellen</td></tr><tr><td>Kurzbeschreibung</td><td>Der Nutzer beantragt eine Umbenennung einer in seiner DA existierenden Datei/Kategorie</td></tr><tr><td>Akteure</td><td>Nutzer</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td>Kenntnis der umzubenennenden Datei/Kategorie und der Kategorie-Ebene, ggf. über die Suche-Funktion (siehe 6.3)</td></tr><tr><td>Input</td><td>Datei/Kategorie-Bezeichnung_altKategorie-EbeneDatei/Kategorie-Bezeichnung_neu</td></tr><tr><td>Ergebnis</td><td>Antrag für die Umbenennung einer Datei/Kategorie wurde erstellt</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Angabe der umzubenennenden Datei/Kategorie und der Kategorie-EbeneAngabe der neuen Bezeichnung</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Fehlende neue BezeichnungFC-02: Fehlende Bezeichnung der umzubenennenden Datei/Kategorie</td></tr><tr><td>Schritt 42</td><td>Antrag zum Umbenennen einer Datei/Kategorie übermitteln</td></tr><tr><td>Kurzbeschreibung</td><td>Antrag zum Umbenennen einer Datei/Kategorie an den DA-Dienst übermitteln</td></tr><tr><td>Akteure</td><td>Nutzer</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td>Sicherer Kanal zwischen Kommunikationspartnern aufgebaut</td></tr><tr><td>Input</td><td>Antrag</td></tr><tr><td>Ergebnis</td><td>Antrag wurde an den DA-Dienst übergeben.</td></tr></table>

<!-- page: 39 -->

<table><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Antrag wurde an den DA-Dienst übermittelt.</td></tr><tr><td>Fehlerfälle</td><td></td></tr><tr><td>Schritt 43</td><td>Antrag zum Umbenennen einer Datei/Kategorie empfangen</td></tr><tr><td>Kurzbeschreibung</td><td>Der Antrag zum Umbenennen einer Datei/Kategorie wird vom DA-Dienst empfangen.</td></tr><tr><td>Akteure</td><td>DA-Dienst</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td>Sicherer Kanal zwischen Kommunikationspartnern aufgebaut</td></tr><tr><td>Input</td><td>Antrag</td></tr><tr><td>Ergebnis</td><td>Antrag ist entgegengenommen.</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Der Antrag wird vom DA-Dienst entgegengenommen.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Nutzer nicht am De-Mail-Konto angemeldet</td></tr><tr><td>Schritt 44</td><td>Antrag zur Umbenennung einer Datei/Kategorie prüfen</td></tr><tr><td>Kurzbeschreibung</td><td>Es wird geprüft, ob der Antrag zur Umbenennung der Datei/Kategorie angenommen werden kann.</td></tr><tr><td>Akteure</td><td>DA-Dienst, Account-Dienst</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Datei/Kategorie-Bezeichnung_altKategorie-EbeneDatei/Kategorie-Bezeichnung_neAuhentisierungsniveau</td></tr><tr><td>Ergebnis</td><td>Antrag wurde geprüft</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Prüfung der Berechtigung zur UmbenennungPrüfung, ob die umzubenennende Datei/Kategorie existiertPrüfung, ob die neue Datei/Kategorie bereits existiertPrüfung, ob die umzubenennende Kategorie vom Typ Papierkorb ist</td></tr><tr><td>Fehlerfälle</td><td>FC-01: die umzubenennende Datei/Kategorie existiert nichtFC-02: der gewünschte Datei-/Kategoriename existiert bereits in der Kategorieebene</td></tr></table>

<!-- page: 40 -->

<table><tr><td></td><td>FC-03: Funktion ist bei dem genutzten Authentisierungsniveau nicht gestattetFC-04: Kategorie vom Typ Papierkorb kann nicht umbenannt werden</td></tr><tr><td>Schritt 45</td><td>Entscheidungsknoten: positiv abgeschlossene Prüfung</td></tr><tr><td>Kurzbeschreibung</td><td>Existieren aus Schritt 44 keine Fehler, gilt die Prüfung als positiv abgeschlossen.</td></tr><tr><td>ja</td><td>Schritt 47</td></tr><tr><td>nein</td><td>Schritt 46</td></tr><tr><td>Schritt 46</td><td>Fehlermeldung an den Nutzer</td></tr><tr><td>Kurzbeschreibung</td><td>Es wird eine Fehlermeldung erstellt und an den Nutzer übermittelt.</td></tr><tr><td>Akteure</td><td>DA-Dienst</td></tr><tr><td>Auslöser</td><td>DA-Dienst</td></tr><tr><td>Vorbedingung</td><td>Sicherer Kanal zwischen Kommunikationspartnern aufgebaut</td></tr><tr><td>Input</td><td>Fehlercode</td></tr><tr><td>Ergebnis</td><td>Eine Meldung mit der Fehlerbeschreibung wurde erstellt.</td></tr><tr><td>Nachbedingung</td><td>Stopp</td></tr><tr><td>Ablauf</td><td>Das System erstellt eine Fehlermeldung.Das System übermittelt diese Fehlermeldung an den Nutzer.</td></tr><tr><td>Fehlerfälle</td><td></td></tr><tr><td>Schritt 47</td><td>Aktivierung der Umbenennung einer Datei/Kategorie</td></tr><tr><td>Kurzbeschreibung</td><td>Die Datei / Kategorie wird umbenannt.</td></tr><tr><td>Akteure</td><td>DA-Dienst</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td>Positiv abgeschlossenen Prüfung in Schritt 45</td></tr><tr><td>Input</td><td>Datei/Kategorie-Bezeichnung_altKategorie-EbeneDatei/Kategorie-Bezeichnung_neAuhentisierungsniveau</td></tr><tr><td>Ergebnis</td><td>Datei/Kategorie existiert mit neuem Namen</td></tr><tr><td>Nachbedingung</td><td>Funktion 1</td></tr><tr><td>Ablauf</td><td>Die Metadaten zur Datei/Kategorie werden geändert.Es erfolgt eine Meldung an den Nutzer.Hinweis: Sollte der Dateiname der gespeicherten Datei nicht über Meta-</td></tr></table>

<!-- page: 41 -->

<table><tr><td></td><td>Daten, sondern direkt an der gespeicherten Datei geändert werden, ist vor der Umbenennung eine DMDA-bezogenen Entschlüsselung der Datei und nach der Umbenennung eine DMDA-bezogene Verschlüsselung der Datei mit anschließender Löschung der entschlüsselten Datei zu realisieren.</td></tr><tr><td>Fehlerfälle</td><td></td></tr><tr><td>Schritt 48</td><td>Meldung an den Nutzer</td></tr><tr><td>Kurzbeschreibung</td><td>Es wird eine Meldung erstellt und an den Nutzer übermittelt.</td></tr><tr><td>Akteure</td><td>DA-Dienst</td></tr><tr><td>Auslöser</td><td>DA-Dienst</td></tr><tr><td>Vorbedingung</td><td>Sicherer Kanal zwischen Kommunikationspartnern aufgebaut</td></tr><tr><td>Input</td><td>Erfolgsmeldung</td></tr><tr><td>Ergebnis</td><td>Eine Meldung wurde erstellt.</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Das System erstellt eine Meldung.Das System übermittelt diese Meldung an den Nutzer.</td></tr><tr><td>Fehlerfälle</td><td></td></tr><tr><td>Schritt 49</td><td>Meldung empfangen</td></tr><tr><td>Kurzbeschreibung</td><td>Es wird eine Meldung durch den Nutzer empfangen.</td></tr><tr><td>Akteure</td><td>Nutzer</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td>Sicherer Kanal zwischen Kommunikationspartnern aufgebaut</td></tr><tr><td>Input</td><td></td></tr><tr><td>Ergebnis</td><td>Meldung wurde auf Seite des Nutzers empfangen.</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Empfang der Meldung des DA-Dienstes durch den Nutzer</td></tr><tr><td>Fehlerfälle</td><td></td></tr><tr><td>Schritt 50</td><td>Meldung darstellen</td></tr><tr><td>Kurzbeschreibung</td><td>Die Inhalte der Meldung werden dem Nutzer dargestellt.</td></tr><tr><td>Akteure</td><td>Nutzer</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Meldungsinhalte</td></tr></table>

<!-- page: 42 -->

<table><tr><td>Ergebnis</td><td>Die Meldung wurde dem Nutzer dargestellt.</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Die vom DA-Dienst empfangene Nachricht wird dem Benutzer nach Aufarbeitung dargestellt.</td></tr><tr><td>Fehlerfälle</td><td></td></tr></table>

Tabelle 7: Schritte zum Umbenennen

# 6.2.3 Löschen von Dateien/Kategorien

<table><tr><td>Schritt 51</td><td>Antrag auf Löschung einer Datei/Kategorie erstellen</td></tr><tr><td>Kurzbeschreibung</td><td>Der Nutzer wählt die Dateien/Kategorien, die in seiner DA gelöscht werden sollen.</td></tr><tr><td>Akteure</td><td>Nutzer</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td>Zusammenstellung der Liste, ggf. über die Suche-Funktion (siehe 6.3)</td></tr><tr><td>Input</td><td>Bei Dateien: Datei(en) und die zugehörigen Kategorie-Ebenen und Bei Kategorien: Kategorie-Bezeichnung und Kategorie-Ebene</td></tr><tr><td>Ergebnis</td><td>Liste der zu löschenden Dateien/Kategorien</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Erstellung der Liste der zu löschenden Dateien bzw. Kategorien</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Liste ist leerFC-02: Keine Bezeichnung angegebenFC-03: Ungültige Bezeichnung</td></tr><tr><td>Schritt 52</td><td>Liste der zu löschenden Dateien/Kategorien übermitteln</td></tr><tr><td>Kurzbeschreibung</td><td>Antrag zum Löschen einer Kategorie an den DA-Dienst übermitteln</td></tr><tr><td>Akteure</td><td>Nutzer, DA-Dienst</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td>Gegenseitig authentisierter und verschlüsselter Kommunikationskanal aufgebaut</td></tr><tr><td>Input</td><td>Liste der zu löschenden Dateien/Kategorien</td></tr><tr><td>Ergebnis</td><td>Die Liste der zu löschenden Dateien/Kategorien wurde an den DA-Dienst übergeben</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Liste wurde an den DA-Dienst übermittelt.</td></tr></table>

<!-- page: 43 -->

<table><tr><td>Fehlerfälle</td><td></td></tr><tr><td>Schritt 53</td><td>Liste der zu löschenden Dateien/Kategorien empfangen</td></tr><tr><td>Kurzbeschreibung</td><td>Die Liste wird vom DA-Dienst empfangen.</td></tr><tr><td>Akteure</td><td>DA-Dienst</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td>Sicherer Kanal zwischen Kommunikationspartnern aufgebaut</td></tr><tr><td>Input</td><td>Liste der zu löschenden Dateien/Kategorien</td></tr><tr><td>Ergebnis</td><td>Die Liste der zu löschenden Dateien/Kategorien wurde von dem DA-Dienst empfangen.</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Die Liste wird vom DA-Dienst entgegengenommen.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Nutzer nicht am De-Mail-Konto angemeldetFC-02: Liste ist leer</td></tr><tr><td>Schritt 54</td><td>Antrag zum Löschen prüfen</td></tr><tr><td>Kurzbeschreibung</td><td>Die in der Liste angegebenen Dateien/Kategorien werden hinsichtlich der Berechtigungen zum Löschen geprüft.</td></tr><tr><td>Akteure</td><td>DA-Dienst, Account-Dienst</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Liste der zu löschenden Dateien/KategorienAuthentisierungsniveau des Nutzers</td></tr><tr><td>Ergebnis</td><td>Prüfungen sind abgeschlossen.</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Für DateienPrüfung, ob die Datei(en) in der jeweiligen angegebenen Kategorie-Ebene existiert.Prüfung, ob die Berechtigung zum Löschen mit dem Authentisierungsniveau des Nutzers gegeben ist.Für KategorienPrüfung, ob die zu löschende Kategorie existiert.Prüfung, ob die Löschung bei dem Authentisierungsniveau gestattet ist.Prüfung, ob keine weiteren Kategorien in der Kategorie existieren.</td></tr></table>

<!-- page: 44 -->

<table><tr><td></td><td>Prüfung, ob der Kategorie keine Dateien zugeordnet sind.Prüfung, ob die zu löschende Kategorie vom Typ Papierkorb ist.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Berechtigungen reichen nicht ausFC-02: Kategorie/Datei existiert nichtFC-03: Dateien sind der Kategorie zugeordnetFC-04: Es gibt Kategorien in dieser KategorieFC-05: Kategorie vom Typ Papierkorb kann nicht gelöscht werden</td></tr><tr><td>Schritt 55</td><td>Entscheidungsknoten: positiv abgeschlossene Prüfung</td></tr><tr><td>Kurzbeschreibung</td><td>Existieren aus Schritt 54 keine Fehler, gilt die Prüfung als positiv abgeschlossen.</td></tr><tr><td>ja</td><td>Schritt 57</td></tr><tr><td>nein</td><td>Schritt 56</td></tr><tr><td>Schritt 56</td><td>Fehlermeldung an den Nutzer</td></tr><tr><td>Kurzbeschreibung</td><td>Es wird eine Fehlermeldung erstellt und an den Nutzer übermittelt.</td></tr><tr><td>Akteure</td><td>DA-Dienst</td></tr><tr><td>Auslöser</td><td>DA-Dienst</td></tr><tr><td>Vorbedingung</td><td>Sicherer Kanal zwischen Kommunikationspartnern aufgebaut</td></tr><tr><td>Input</td><td>Fehlercode</td></tr><tr><td>Ergebnis</td><td>Eine Meldung mit der Fehlerbeschreibung wurde erstellt.</td></tr><tr><td>Nachbedingung</td><td>Stopp</td></tr><tr><td>Ablauf</td><td>Das System erstellt eine Fehlermeldung.Das System übermittelt diese Fehlermeldung an den Nutzer.</td></tr><tr><td>Fehlerfälle</td><td></td></tr><tr><td>Schritt 57</td><td>Dateien/Kategorien löschen</td></tr><tr><td>Kurzbeschreibung</td><td>Die Dateien, die in der Liste der zu löschenden Dateien enthalten sind, und die zugehörigen Metadaten werden in die Kategorie Papierkorb verschoben. Dateien der Kategorie Papierkorb werden unwiederbringlich gelöscht. Zu löschende Kategorien werden entfernt.</td></tr><tr><td>Akteure</td><td>DA-Dienst</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Liste zu löschender Dateien/Kategorien</td></tr><tr><td>Ergebnis</td><td>Für Dateien: Dateien sind der Kategorie Papierkorb zugeordnet, oder gelöscht und lassen sich nicht wiederherstellen.</td></tr></table>

<!-- page: 45 -->

<table><tr><td></td><td>Für Kategorien: Kategorie existiert nicht mehr.</td></tr><tr><td>Nachbedingung</td><td>Funktion 1</td></tr><tr><td>Ablauf</td><td>Für Dateien:Das System löscht die in der Liste angegebenen Dateien innerhalb des DA des angemeldeten Benutzers, wenn diese der Kategorie Papierkorb zugeordnet waren. Die zugehörigen Metadaten der Dateien werden ebenfalls gelöscht.oderDas System setzt für die zu löschenden Dateien, die bisher nicht der Kategorie Papierkorb zugeordnet waren, die Kategorie Papierkorb und entfernt Zuordnungen zu anderen Kategorien.Für Kategorien:Die Kategorie wird mit den zugehörigen Metadaten gelöscht.</td></tr><tr><td>Fehlerfälle</td><td></td></tr><tr><td>Schritt 58</td><td>Meldung an den Nutzer</td></tr><tr><td>Kurzbeschreibung</td><td>Es wird eine Meldung erstellt und an den Nutzer übermittelt.</td></tr><tr><td>Akteure</td><td>DA-Dienst</td></tr><tr><td>Auslöser</td><td>DA-Dienst</td></tr><tr><td>Vorbedingung</td><td>Sicherer Kanal zwischen Kommunikationspartnern aufgebaut</td></tr><tr><td>Input</td><td>Erfolgsmeldung</td></tr><tr><td>Ergebnis</td><td>Eine Meldung wurde erstellt.</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Das System erstellt eine Meldung.Das System übermittelt diese Meldung an den Nutzer.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Meldung wird vom Nutzer-System nicht angenommen.</td></tr><tr><td>Schritt 59</td><td>Meldung empfangen</td></tr><tr><td>Kurzbeschreibung</td><td>Es wird eine Meldung durch den Nutzer empfangen.</td></tr><tr><td>Akteure</td><td>Nutzer</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td>Sicherer Kanal zwischen Kommunikationspartnern aufgebaut</td></tr><tr><td>Input</td><td></td></tr><tr><td>Ergebnis</td><td>Meldung wurde auf Seite des Nutzers empfangen.</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Empfang der Meldung des DA-Dienstes durch den Nutzer.</td></tr></table>

<!-- page: 46 -->

<table><tr><td>Fehlerfälle</td><td></td></tr><tr><td>Schritt 60</td><td>Meldung darstellen</td></tr><tr><td>Kurzbeschreibung</td><td>Die Inhalte der Meldung werden dem Nutzer dargestellt.</td></tr><tr><td>Akteure</td><td>Nutzer</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Meldungsinhalte</td></tr><tr><td>Ergebnis</td><td>Die Meldung wurde dem Nutzer dargestellt.</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Die vom DA-Dienst empfangene Nachricht wird dem Benutzer nach Aufarbeitung dargestellt.</td></tr><tr><td>Fehlerfälle</td><td></td></tr></table>

Tabelle 8: Schritte zum Löschen

# 6.2.4 Ändern der Berechtigungen für Dokumente und Kategorien

<table><tr><td>Schritt 61</td><td>Antrag auf Änderung der Berechtigung erstellen</td></tr><tr><td>Kurzbeschreibung</td><td>Der Nutzer beantragt eine Änderung einer Berechtigung von Dateien/Kategorien in seiner DA.</td></tr><tr><td>Akteure</td><td>Nutzer</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td>Kenntnis der Dateien/Kategorien, für die die Änderung durchgeführt werden soll, ggf. über die Suche-Funktion (siehe 6.3)</td></tr><tr><td>Input</td><td>Kategorie-EbeneKategorie-BezeichnungUnterkategorien rekursiv ändernDatei (optional)Neue Berechtigungsdaten</td></tr><tr><td>Ergebnis</td><td>Antrag auf Änderung der Berechtigung wurde erstellt</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Angabe der Änderungen</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Keine Änderung angegeben</td></tr><tr><td>Schritt 62</td><td>Antrag zur Änderung von Berechtigungen übermitteln</td></tr><tr><td>Kurzbeschreibung</td><td>Antrag zur Änderung von Berechtigungen an den DA-Dienst übermitteln</td></tr></table>

<!-- page: 47 -->

<table><tr><td>Akteure</td><td>Nutzer</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td>Sicherer Kanal zwischen Kommunikationspartnern aufgebaut</td></tr><tr><td>Input</td><td>Antrag</td></tr><tr><td>Ergebnis</td><td>Antrag wurde an den DA-Dienst übergeben.</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Antrag wurde an den DA-Dienst übermittelt.</td></tr><tr><td>Fehlerfälle</td><td></td></tr><tr><td>Schritt 63</td><td>Antrag zur Änderung von Berechtigungen empfangen</td></tr><tr><td>Kurzbeschreibung</td><td>Antrag zur Änderung von Berechtigungen durch den DA-Dienst empfangen</td></tr><tr><td>Akteure</td><td>Nutzer</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td>Sicherer Kanal zwischen Kommunikationspartnern aufgebaut</td></tr><tr><td>Input</td><td>Antrag</td></tr><tr><td>Ergebnis</td><td>Antrag wurde durch den DA-Dienst empfangen.</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Empfang des Antrages</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Nutzer am De-Mail-Konto nicht angemeldet</td></tr><tr><td>Schritt 64</td><td>Antrag prüfen</td></tr><tr><td>Kurzbeschreibung</td><td>Der DA-Dienst prüft den Antrag zur Änderung der Berechtigungen.</td></tr><tr><td>Akteure</td><td>DA-Dienst, Account-Dienst</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Kategorie-EbeneKategorie-BezeichnungUnterkategorien rekursiv ändernDatei (optional)Neue BerechtigungsdatenFür die Anmeldung genutztes Authentisierungsniveau</td></tr><tr><td>Ergebnis</td><td>Der Antrag wurde geprüft.</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Prüfung, ob die Kategorie bzw. die Datei innerhalb der</td></tr></table>

<!-- page: 48 -->

<table><tr><td></td><td>Kategorie existiert.Prüfung, ob das genutzte Authentisierungsniveau ausreicht.Prüfung, ob das Authentisierungsniveau der Anmeldung gleich oder höher dem zu setzenden Authentisierungsniveau in den Berechtigungsdaten ist.Prüfung, ob die Berechtigung zum Ändern der Kategorie oder Datei vorhanden ist.Prüfung, ob die Berechtigung in sich stimmig ist. Das Authentisierungsniveau für die Datei/Kategorie muss mindestens der übergeordneten Kategorie entsprechen.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Datei existiert nichtFC-02: Kategorie existiert nichtFC-03: Keine Berechtigungen zur ÄnderungFC-04: Authentisierungsniveau zu niedrigFC-05: Berechtigungen in sich nicht stimmigFC-06: Authentisierungsniveau kann nicht zugeordnet werden</td></tr><tr><td>Schritt 65</td><td>Entscheidungsknoten: positiv abgeschlossene Prüfung</td></tr><tr><td>Kurzbeschreibung</td><td>Existieren aus Schritt 64 keine Fehler, gilt die Prüfung als positiv abgeschlossen.</td></tr><tr><td>ja</td><td>Schritt 67</td></tr><tr><td>nein</td><td>Schritt 66</td></tr><tr><td>Schritt 66</td><td>Fehlermeldung an den Nutzer</td></tr><tr><td>Kurzbeschreibung</td><td>Es wird eine Fehlermeldung erstellt und an den Nutzer übermittelt.</td></tr><tr><td>Akteure</td><td>DA-Dienst</td></tr><tr><td>Auslöser</td><td>DA-Dienst</td></tr><tr><td>Vorbedingung</td><td>Sicherer Kanal zwischen Kommunikationspartnern aufgebaut</td></tr><tr><td>Input</td><td>Fehlercode</td></tr><tr><td>Ergebnis</td><td>Eine Meldung mit der Fehlerbeschreibung wurde erstellt.</td></tr><tr><td>Nachbedingung</td><td>Stopp</td></tr><tr><td>Ablauf</td><td>Das System erstellt eine FehlermeldungDas System übermittelt diese Fehlermeldung an den Nutzer</td></tr><tr><td>Fehlerfälle</td><td></td></tr><tr><td>Schritt 67</td><td>Berechtigungen ändern</td></tr><tr><td>Kurzbeschreibung</td><td>Die beantragten Berechtigungen werden in der DA geändert.</td></tr></table>

<!-- page: 49 -->

<table><tr><td>Akteure</td><td>DA-Dienst</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Kategorie-EbeneKategorie-BezeichnungUnterkategorien rekursiv ändernDatei (optional)Neue BerechtigungsdatenFür die Anmeldung genutztes Authentisierungsniveau</td></tr><tr><td>Ergebnis</td><td>Die Berechtigungen sind neu gesetzt.</td></tr><tr><td>Nachbedingung</td><td>Funktion 1</td></tr><tr><td>Ablauf</td><td>Die Berechtigungen werden innerhalb der Metadaten neu erfasst.Bei der rekursiven Änderung gelten folgende Regeln:Wenn das Authentisierungsniveau erhöht wird, bleiben höhere Anforderungen bestehenWenn das Authentisierungsniveau erniedrigt wird, werden die Rechte komplett überschrieben.Die Datei/Kategorie hat das Mindest-Auth.-Niveau gleich oder höher als seine Kategorie in der sie sich befindet.</td></tr><tr><td>Fehlerfälle</td><td></td></tr><tr><td>Schritt 68</td><td>Meldung an den Nutzer</td></tr><tr><td>Kurzbeschreibung</td><td>Es wird eine Meldung erstellt und an den Nutzer übermittelt.</td></tr><tr><td>Akteure</td><td>DA-Dienst</td></tr><tr><td>Auslöser</td><td>DA-Dienst</td></tr><tr><td>Vorbedingung</td><td>Sicherer Kanal zwischen Kommunikationspartnern aufgebaut</td></tr><tr><td>Input</td><td>Erfolgsmeldung</td></tr><tr><td>Ergebnis</td><td>Eine Meldung wurde erstellt.</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Das System erstellt eine Meldung.Das System übermittelt diese Meldung an den Nutzer.</td></tr><tr><td>Fehlerfälle</td><td></td></tr><tr><td>Schritt 69</td><td>Meldung empfangen</td></tr><tr><td>Kurzbeschreibung</td><td>Es wird eine Meldung durch den Nutzer empfangen.</td></tr></table>

<!-- page: 50 -->

<table><tr><td>Akteure</td><td>Nutzer</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td>Sicherer Kanal zwischen Kommunikationspartnern aufgebaut</td></tr><tr><td>Input</td><td></td></tr><tr><td>Ergebnis</td><td>Meldung wurde auf Seite des Nutzers empfangen.</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Empfang der Meldung des DA-Dienstes durch den Nutzer</td></tr><tr><td>Fehlerfälle</td><td></td></tr><tr><td>Schritt 70</td><td>Meldung darstellen</td></tr><tr><td>Kurzbeschreibung</td><td>Die Inhalte der Meldung werden dem Nutzer dargestellt.</td></tr><tr><td>Akteure</td><td>Nutzer</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Meldungsinhalte</td></tr><tr><td>Ergebnis</td><td>Die Meldung wurde dem Nutzer dargestellt.</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Die vom DA-Dienst empfangene Nachricht wird dem Benutzer nach Aufarbeitung dargestellt.</td></tr><tr><td>Fehlerfälle</td><td></td></tr></table>

Tabelle 9: Schritte zur Änderung von Berechtigungen

# 6.3 Suche und Anzeige von Dokumenten und Kategorien

<table><tr><td>Schritt 71</td><td>Erstellen einer Suchanfrage</td></tr><tr><td>Kurzbeschreibung</td><td>Der Nutzer erstellt eine Suchanfrage, in der die Suchkriterien enthalten sind.</td></tr><tr><td>Akteure</td><td>Nutzer</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Suchkriterien können sein:Teile des Namens oder vollständiger Name der Datei, einschließlich Datei-EndungTeile des Namens oder vollständige Bezeichnung der Kategorie</td></tr></table>

<!-- page: 51 -->

<table><tr><td></td><td>Datei-MIME-Typ (Format)Inhalt der Datei (Text)Einschränkungen hinsichtlich der KategorienLetztes Änderungsddatum der Datei</td></tr><tr><td>Ergebnis</td><td>Anfrage erstellt</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Angabe der Suchkriterien</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Keine Suchkriterien erfasst</td></tr><tr><td>Schritt 72</td><td>Suchanfrage übermitteln</td></tr><tr><td>Kurzbeschreibung</td><td>Suchanfrage an den DA-Dienst übermitteln</td></tr><tr><td>Akteure</td><td>Nutzer</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td>Sicherer Kanal zwischen Kommunikationspartnern aufgebaut</td></tr><tr><td>Input</td><td>Suchanfrage</td></tr><tr><td>Ergebnis</td><td>Suchanfrage wurde an den DA-Dienst übergeben.</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Suchanfrage wird an den DA-Dienst übermittelt.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Suchanfrage wurde vom DA-Dienst nicht angenommen.</td></tr><tr><td>Schritt 73</td><td>Suchanfrage empfangen</td></tr><tr><td>Kurzbeschreibung</td><td>Suchanfrage wird vom DA-Dienst empfangen.</td></tr><tr><td>Akteure</td><td>DA-Dienst</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td>Sicherer Kanal zwischen Kommunikationspartnern aufgebaut</td></tr><tr><td>Input</td><td>Suchanfrage</td></tr><tr><td>Ergebnis</td><td>Suchanfrage ist entgegengenommen</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Suchanfrage wird vom DA-Dienst entgegengenommen.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Nutzer am De-Mail-Konto nicht angemeldet</td></tr><tr><td>Schritt 74</td><td>Entschlüsseln der Dateien</td></tr><tr><td>Kurzbeschreibung</td><td>Die durch den DMDA verschlüsselten Dateien bzw. die nutzerbezogenen Suchindex-Dateien werden durch den DMDA entschlüsselt.</td></tr></table>

<!-- page: 52 -->

<table><tr><td>Akteure</td><td>DA-Dienst</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Verschlüsselte Dateien / Suchindex-Dateien, Entschlüsselungsschlüssel des DMDA</td></tr><tr><td>Ergebnis</td><td>Entschlüsselte Dateien / Suchindex-Dateien für die Durchführung der Suche, die im DA gespeicherte Dateien/Suchindex-Dateien bleibt verschlüsselt.</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Entschlüsselung der Dateien / Suchindex-Dateien</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Kein DMDA-bezogener Entschlüsselungsschlüssel vorhanden</td></tr><tr><td>Schritt 75</td><td>Suche durchführen</td></tr><tr><td>Kurzbeschreibung</td><td>Die Suche wird innerhalb der DA des angemeldeten Nutzers ausgeführt. Eine Ergebnisliste wird erstellt.</td></tr><tr><td>Akteure</td><td>DA-Dienst</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>SuchkriterienAuthentisierungsniveau</td></tr><tr><td>Ergebnis</td><td>Es wurde eine Liste mit den Ergebnissen der Suche erstellt und dem Nutzer übermittelt.Liste beinhaltetbei Kategorie:Kategorie-Pfad inkl. aller KategoriebezeichnungenURLbei DateienKategorie-Pfad inkl. aller KategoriebezeichnungenDateinameDatum der letzten Änderung in der DAURL</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Die auf der Basis der Suchkriterien definierte Suche wird ausgeführt. Dabei wird beachtet, dass die Suche ausschließlich die Kategorien bzw. Dateien berücksichtigt, die für den Nutzer und seinem derzeitigen Authentisierungsniveau lesbar sind.</td></tr></table>

<!-- page: 53 -->

<table><tr><td>Fehlerfälle</td><td></td></tr><tr><td>Schritt 76</td><td>Löschung entschlüsselter Dateien</td></tr><tr><td>Kurzbeschreibung</td><td>Die für die Suchanfrage entschlüsselten Dateien /Suchindex-Dateien werden sicher gelöscht.</td></tr><tr><td>Akteure</td><td>DA-Dienst</td></tr><tr><td>Auslöser</td><td>DA-Dienst</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td>Entschlüsselte Dateien / Suchindex-Dateien</td></tr><tr><td>Ergebnis</td><td>Entschlüsselte Dateien / Suchindex-Dateien sind gelöscht</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Der DA-Dienst löscht die durch den DMDA entschlüsselten Dateien / Suchindex-Dateien unwiederbringlich.</td></tr><tr><td>Fehlerfälle</td><td></td></tr><tr><td>Schritt 77</td><td>Liste an den Nutzer senden</td></tr><tr><td>Kurzbeschreibung</td><td>Es wird die Liste mit den Suchergebnissen an den Nutzer übermittelt.</td></tr><tr><td>Akteure</td><td>DA-Dienst, Nutzer</td></tr><tr><td>Auslöser</td><td>DA-Dienst</td></tr><tr><td>Vorbedingung</td><td>Sicherer Kanal zwischen Kommunikationspartnern aufgebaut</td></tr><tr><td>Input</td><td>Liste mit Suchergebnissen</td></tr><tr><td>Ergebnis</td><td>Eine Liste wurde an den Nutzer gesandt.</td></tr><tr><td>Nachbedingung</td><td>Die Ergebnisliste wird durch den DMDA sicher gelöscht.</td></tr><tr><td>Ablauf</td><td>Das System übermittelt die Liste an den Nutzer.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Suchergebnisse werden vom Nutzer-System nicht angenommen</td></tr><tr><td>Schritt 78</td><td>Liste mit Suchergebnissen empfangen</td></tr><tr><td>Kurzbeschreibung</td><td>Es wird eine Liste durch den Nutzer empfangen.</td></tr><tr><td>Akteure</td><td>Nutzer</td></tr><tr><td>Auslöser</td><td>Nutzer, DA-Dienst</td></tr><tr><td>Vorbedingung</td><td>Sicherer Kanal zwischen Kommunikationspartnern aufgebaut</td></tr><tr><td>Input</td><td>Liste</td></tr><tr><td>Ergebnis</td><td>Liste wurde auf Seite des Nutzers empfangen.</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Empfang der Liste des DA-Dienstes durch den Nutzer</td></tr><tr><td>Fehlerfälle</td><td></td></tr></table>

<!-- page: 54 -->

<table><tr><td>Schritt 79</td><td>Darstellung der Liste mit den Ergebnissen der Suche</td></tr><tr><td>Kurzbeschreibung</td><td>Der Nutzer sieht die List der Suchergebnisse ein.</td></tr><tr><td>Akteure</td><td>Nutzer</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td></td></tr><tr><td>Input</td><td></td></tr><tr><td>Ergebnis</td><td>Es wurde eine Liste mit den Ergebnissen der Suche dargestellt.</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Die Ergebnisliste wird für den Nutzer dargestellt.</td></tr><tr><td>Fehlerfälle</td><td></td></tr></table>

Tabelle 10: Schritte zur Suche und Anzeige von Kategorien/ Dateien

<!-- page: 55 -->

# 7 Weitere Funktionen

Die in diesem Abschnitt beschriebenen Funktionen werden entweder vom System ausgeführt oder können vom Nutzer interaktiv aufgerufen werden, während er an seiner DA angemeldet ist. Eine Beschreibung, wie die einzelnen Funktionen dargestellt werden, findet sich in Abschnitt 9.

## 7.1 Durch das System ausgeführte Funktionen

<table><tr><td>Funktion 1</td><td>Protokollierung von Änderung</td></tr><tr><td>Kurzbeschreibung</td><td>Aktionen, die zur Änderung der Metadaten führen, werden protokolliert.</td></tr><tr><td>Akteure</td><td>DA-Dienst</td></tr><tr><td>Auslöser</td><td>jede Änderung der Metadaten zu einer Kategorie bzw. einer Datei</td></tr><tr><td>Vorbedingung</td><td>Änderung eines Meta-Datums</td></tr><tr><td>Input</td><td>NutzerkennungAuthentisierungsniveau neue MetadatenDatum und Zeit</td></tr><tr><td>Ergebnis</td><td>Revisionssichere Speicherung der Änderung von Metadaten</td></tr><tr><td>Nachbedingung</td><td>Auswertbarkeit der Protokolldaten muss zu jeder Zeit gegeben sein.</td></tr><tr><td>Ablauf</td><td>Erstellung des LogsRevisionssichere Speicherung und Archivierung</td></tr><tr><td>Fehlerfälle</td><td></td></tr><tr><td>Funktion 2</td><td>Prüfung Schadsoftware</td></tr><tr><td>Kurzbeschreibung</td><td>Es wird eine Prüfung von zu speichernden Dateien hinsichtlich Schadsoftware:Viren,Trojanern,Würmervorgenommen.</td></tr><tr><td>Akteure</td><td>DA-Dienst, Schadsoftware-Dienst</td></tr><tr><td>Auslöser</td><td>Upload und Download von Dateien (siehe Abschnitt 6.1)</td></tr><tr><td>Vorbedingung</td><td>Prüfprogramme mit aktuellen Prüfkonfigurationen</td></tr><tr><td>Input</td><td>Datei</td></tr><tr><td>Ergebnis</td><td>Information, falls in der Datei Schadsoftware gefunden wird</td></tr></table>

<!-- page: 56 -->

<table><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Datei wird zum Schadsoftware-Scanner übergeben.Datei wird vom Schadsoftware-Scanner entgegengenommen.Datei wird an die Schadsoftware-Prüfung übergeben.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Dateiformat unbekannt und kann nicht auf Schadsoftware geprüft werden.</td></tr><tr><td>Funktion 3</td><td>Benachrichtigung bei hohem verbrauchten Speicher</td></tr><tr><td>Kurzbeschreibung</td><td>Wenn der Nutzer nur noch 10 % seines Speichers in seinem DA frei hat, meldet das System bei Übergang dieser Grenze diesen Zustand.</td></tr><tr><td>Akteure</td><td>DA-Dienst</td></tr><tr><td>Auslöser</td><td>Speicherung von Dateien (siehe Abschnitt 6.1.1)</td></tr><tr><td>Vorbedingung</td><td>10 % des zugeordnetes Speichers frei</td></tr><tr><td>Input</td><td></td></tr><tr><td>Ergebnis</td><td>Meldung erfolgte an den Nutzer.</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>DA-Dienst misst freien Speicher.Bei Unterschreiten der Grenze von 11 nach 10 % des noch verfügbaren freien Speicherplatzes wird eine Meldung erstellt.Die Meldung wird an den Nutzer übermittelt.</td></tr><tr><td>Fehlerfälle</td><td></td></tr></table>

Tabelle 11: Durch das System ausgeführte Funktionen

# 7.2 Durch den Nutzer initiierte Funktionen

<table><tr><td>Funktion 4</td><td>Einsicht in das Protokoll</td></tr><tr><td>Kurzbeschreibung</td><td>Einsicht in das Protokoll der DAHinweis: Es werden nur Kategorien bzw. Dateien berücksichtigt, die mit dem aktuellen Authentisierungsniveau des Nutzers lesbar sind.</td></tr><tr><td>Akteure</td><td>Nutzer</td></tr><tr><td>Auslöser</td><td>Nutzer</td></tr><tr><td>Vorbedingung</td><td>Anmeldung am De-Mail-Konto</td></tr><tr><td>Input</td><td>Kategorie-EbeneKategoriebezeichnungOptional: [Dateiname] oder [Liste über alle in der Kategorie vorhanden</td></tr></table>

<!-- page: 57 -->

<table><tr><td></td><td>Dateien]ZeitraumEinschluss aller Sub-KategorienBei der Anmeldung genutztes Authentisierungsniveau</td></tr><tr><td>Ergebnis</td><td>Logging-Protokoll</td></tr><tr><td>Nachbedingung</td><td></td></tr><tr><td>Ablauf</td><td>Der Nutzer stellt eine Anfrage für die Einsicht in das Protokoll.In der Anfrage gibt er an: Kategorie-Ebene,Kategoriebezeichnung, optional ein Dateiname, einen Zeitraum.Der Antrag wird vom DA-Dienst entgegengenommen.Der DA-Dienst erstellt über den Filter der im Antrag angegebenen Daten und dem angemeldeten Nutzer inkl. dessen genutztes Authentisierungsniveau ein Protokoll.Der DA-Dienst signiert dieses Protokoll mit einer dauerhaft überprüfbaren qualifizierten Signatur und stellt dem Nutzer das Protokoll zur Verfügung (Download oder per Meldungsnachricht)sendet dieses über den Versanddienst an das Postfach des Nutzers.Hinweis: Es werden nur Kategorien bzw. Dateien berücksichtigt, die mit dem Authentisierungsniveau bei der Anmeldung lesbar sind.</td></tr><tr><td>Fehlerfälle</td><td>FC-01: Kein Protokoll für die Datei / Kategorie gefundenFC-02: angegebene Kategorie nicht gefundenFC-03: angegebene Datei nicht gefunden</td></tr></table>

Tabelle 12: Durch den Nutzer initiierte Funktionen

<!-- page: 58 -->

# 8 Legende zum Aktivitätsdiagramm

<table><tr><td></td><td>StartknotenDer Startknoten ist der Startpunkt eines Prozesses. Ein Prozess darf mehrere Startknoten haben, in diesem Fall beginnen beim Start des Prozesses mehrere Abläufe. Es ist möglich, dass ein Prozess keinen Startknoten besitzt, sondern von einem Ereignis angestoßen wird.</td></tr><tr><td></td><td>EndknotenDer Endknoten gibt an, dass die Ausführung des Prozesses abgeschlossen ist. Es kann in einem Prozessdiagramm mehrere Ausgänge in Form dieser Endknoten geben. Gibt es zum Zeitpunkt des Erreichens des Endknoten mehrere parallele Abläufe innerhalb des Prozesses, werden beim Erreichen eines Endknoten alle Abläufe gestoppt.</td></tr><tr><td></td><td>AblaufendeDas Ablaufende terminiert einen Ablauf. Im Unterschied zum Endknoten, der einen ganzen Prozess beendet, hat das Erreichen des Ablaufenden keinen Effekt auf andere parallele Abläufe, die zu diesem Zeitpunkt innerhalb des Prozesses abgearbeitet werden. Auf diese Weise lassen sich parallele Abläufe gezielt und einzeln beenden.</td></tr><tr><td></td><td>KanteDie als Pfeile dargestellten Kanten verbinden die einzelnen Komponenten des Diagramms und stellen den Kontrollfluss dar.</td></tr><tr><td></td><td>AktionEine Aktion ist ein einzelner Schritt innerhalb eines Prozesses, der nicht mehr weiter zerlegt wird. Das bedeutet nicht unbedingt, dass die Aktion in der realen Welt nicht mehr weiter zerlegbar wäre, sondern dass die Aktion in diesem Diagramm nicht mehr weiter verfeinert wird. Die Aktion kann Ein- und Ausgabeinformationen besitzen. Der Output einer Aktion kann der Input einer Folge-Aktion sein.</td></tr><tr><td></td><td>Aufruf einer AktivitätMit diesem Symbol kann aus einer Aktivität (Prozess) heraus eine weitere Aktivität aufgerufen werden. Der Aufruf selbst ist eine Aktion, der aufgerufene Ablauf eine weitere Aktivität.</td></tr><tr><td></td><td>Empfang eines EreignissesDiese Aktion wartet auf das Eintreten eines Ereignisses. Nach dem Empfang des Ereignisses wird der im Aktivitätsdiagramm definierte, von dieser Aktion ausgehende Ablauf abgearbeitet.</td></tr></table>

<!-- page: 59 -->

<table><tr><td></td><td>Senden von SignalenDas Senden von Signalen bedeutet, dass ein Signal an eine empfangende Aktivität gesendet wird. Die empfangende Aktivität nimmt das Signal mit der Aktion „Ereignis empfangen“ entgegen und kann entsprechend darauf reagieren.</td></tr><tr><td></td><td>EntscheidungsknotenDie Raute stellt eine Verzweigung im Kontrollfluss dar. Eine Verzweigung hat einen Eingang und zwei oder mehrere Ausgänge. Jeder Ausgang wird mit einer Bedingung versehen. Trifft eine Bedingung zu, wird am entsprechenden Ausgang weiter verfahren.</td></tr><tr><td></td><td>DatenobjektDatenobjekte gehören üblicherweise nicht zum Symbolumfang in UML-Aktivitätsdiagrammen. Sie sind hier jedoch eingeführt worden, um an entscheidender Stelle zu verdeutlichen, welche Datenobjekte, insbesondere im Fokus der Schutzbedarfsanalyse, vorliegen.</td></tr></table>

Tabelle 13: Legende zum Aktivitätsdiagramm

<!-- page: 60 -->

# 9 Legende zu Schritten der Ablaufbeschreibung

Schritte im Aktivitätsdiagramm bezeichnen im Kontrollfluss eingebundene einmalig ablaufende Aktionen.

Schritte werden in diesem Modul als Aktionen auf folgende Art und Weise beschrieben:

<table><tr><td>Schritt</td><td>Eindeutiger Name der Aktion</td></tr><tr><td>Kurzbeschreibung</td><td>Innerhalb der Kurzbeschreibung erfolgt eine verbale Beschreibung der wesentlichen Funktionalität der Aktion.</td></tr><tr><td>Akteure</td><td>Alle Rollen bzw. Dienste, die innerhalb der Aktion in irgendeiner Weise beteiligt sind, werden aufgezählt.</td></tr><tr><td>Auslöser</td><td>Der Auslöser ist ein Akteur, durch den die Aktion aufgerufen bzw. initialisiert wird.</td></tr><tr><td>Vorbedingung</td><td>Unter Vorbedingungen werden die Bedingungen verstanden, die nicht aus einer unmittelbar vorhergehenden Aktion folgen, sondern asynchron erzielt werden müssen. Diese Aktivitäten sind nicht unbedingt in diesem Dokument beschrieben, die Ergebnisse sind jedoch als Vorbedingungen für die Ausführung der hier beschriebenen Aktion notwendig. Auf die Erfüllung dieser Vorbedingungen muss sich die nutzende Aktion verlassen können.</td></tr><tr><td>Input</td><td>Der Auslöser muss bei Initialisierung der Aktion die entsprechenden Informationen an diese übergeben oder durch die Aktion abfragen lassen, so dass eine Verarbeitung der Informationen innerhalb der Aktion erfolgen kann.</td></tr><tr><td>Ergebnis</td><td>Nach Beendigung der Aktion muss eine bestimmte Information als Resultat erarbeitet bzw. bereitgestellt werden.</td></tr><tr><td>Nachbedingung</td><td>Unter Nachbedingungen werden Bedingungen verstanden, die innerhalb dieser Aktion nicht betrachtet werden und durch unmittelbar nachfolgende Aktionen aufgegriffen und dort behandelt werden müssen.</td></tr><tr><td>Ablauf</td><td>Für die innerhalb der Aktion definierte Logik wird ein konkreter Ablauf beschrieben. Die definierte Abfolge muss innerhalb der Aktion durchgeführt und abgeschlossen werden.</td></tr><tr><td>Fehlerfälle</td><td>Als Fehlerfall wird ein Ergebnis einer Funktion bezeichnet, der innerhalb der Funktionsspezifikation liegt, aber kein Standard-Ergebnis darstellt.Die konkrete Behandlung eines Fehlerfalls ist implementierungsabhängig. Je nach Fall können unterschiedliche Lösungsstrategien verwendet werden, bspw. kann eine Aktion zu einem späteren Zeitpunkt wiederholt oder die Aktion abgebrochen werden. Bei Abbruch einer Aktion ist der Nutzer mindestens darüber zu informieren und alle bis zu diesem Schritt generierten temporären Daten müssen gelöscht werden. In den Beschreibungen der Fehlerfälle der Aktionen werden nur mögliche Fehler beschrieben, die innerhalb der Funktionsspezifikation liegen.</td></tr></table>

Tabelle 14: Legende zu Schritten
