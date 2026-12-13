---
source: "tr/TR_De_Mail_IT-Binfra_Si.pdf"
doc: "TR_De_Mail_IT-Binfra_Si"
pages: 9
sha256: "151c36627d3c1954d181fa2ab2074cc64dde5e1b1de9c03b36a057877c9a4871"
converter: "baidu/Unlimited-OCR-2 (transformers 4.57.1, revision 5632329a32e1)"
figures: 0
converted: 2026-12-06
---

## Inhaltsverzeichnis

- [2.1 Erfassung des IT-Verbundes](#2-1-erfassung-des-it-verbundes)
- [3.1 Fehlerhafte Systemzeit](#3-1-fehlerhafte-systemzeit)
- [3.2 Fehlerhafte Eintragungen im ÖVD](#3-2-fehlerhafte-eintragungen-im-vd)
- [3.3 Automatisierte ÖVD-Abfrage](#3-3-automatisierte-vd-abfrage)
- [3.4 Unberechtigter Zugriff auf den ÖVD](#3-4-unberechtigter-zugriff-auf-den-vd)
- [3.5 Fehlerhafte Einträge im DNS](#3-5-fehlerhafte-eintr-ge-im-dns)
- [4.1 Verwendung der korrekten Zeit](#4-1-verwendung-der-korrekten-zeit)
- [4.2 Korrekte Einträge innerhalb des ÖVD](#4-2-korrekte-eintr-ge-innerhalb-des-vd)
- [4.3 Korrekte Authentisierung der Nutzer](#4-3-korrekte-authentisierung-der-nutzer)
- [4.4 Korrekte Einträge im DNS](#4-4-korrekte-eintr-ge-im-dns)
- [5.1 Allgemeine Anforderungen](#5-1-allgemeine-anforderungen)

<!-- page: 0 -->

# BSI – Technische Richtlinie

Bezeichnung: IT-Basisinfrastruktur IT-Sicherheit

Anwendungsbereich: De-Mail

Kürzel: BSI TR 01201 Teil 1.3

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

# Inhaltsverzeichnis

1 Einleitung......4

2 IT-Strukturalyse....5

2.1 Erfassung des IT-Verbundes....5

3 Bedrohungen....6

3.1 Fehlerhafte Systemzeit....6

3.2 Fehlerhafte Eintragungen im ÖVD......6

3.3 Automatisierte ÖVD-Abfrage....6

3.4 Unberechtigter Zugriff auf den ÖVD......6

3.5 Fehlerhafte Einträge im DNS....6

4 Sicherheitsziele....7

4.1 Verwendung der korrekten Zeit....7

4.2 Korrekte Einträge innerhalb des ÖVD....7

4.3 Korrekte Authentisierung der Nutzer....7

4.4 Korrekte Einträge im DNS....7

5 Anforderungen....8

5.1 Allgemeine Anforderungen....8

5.2 Administration des DNS....9

<!-- page: 3 -->

# 1 Einleitung

Dieses Modul beinhaltet die IT-Sicherheitsanforderungen, die über die generellen Anforderungen aus dem Modul [TR DM IS M] hinausgehen und speziell für die IT-Basisinfrastruktur anzuwenden sind, und ist Bestandteil von [TR DM IT-BInfra M].

<!-- page: 4 -->

# 2 IT-Strukturanalyse

Die Grundlage für die Erarbeitung dieses Moduls bildet die in [TR DM IS GS] angenommene Netzinfrastruktur eines DMDA.

Bei der Erstellung des realen IT-Sicherheitskonzepts sind die hier enthaltenen Bedrohungen, Sicherheitsziele, zwingenden Anforderungen und Empfehlungen zu berücksichtigen. Näheres regelt [TR DM IS M].

## 2.1 Erfassung des IT-Verbundes

In diesem Modul wird auf den IT-Verbund verwiesen, der in [TR DM IS GS] skizziert ist.

<!-- page: 5 -->

# 3 Bedrohungen

Es werden in diesem Abschnitt nur die Bedrohungen für die IT-Basisinfrastruktur betrachtet, die sich zusätzlich zu den Bedrohungen aus dem Modul [TR DM IS M] durch die Funktionalität der IT-Basisinfrastruktur ergeben.

## 3.1 Fehlerhafte Systemzeit

Die Basisinfrastruktur stellt die Zeit für die De-Mail-Dienste zur Verfügung. Dabei gilt, dass De-Mail die gesetzliche Zeit verwendet. Es ist denkbar, dass durch bewusste Manipulation oder durch technisches Versagen eine falsche Zeit verwendet wird. Dies kann dazu führen, dass fehlerhafte Bestätigungen über den Zustand einer De-Mail-Nachricht ausgestellt werden.

## 3.2 Fehlerhafte Eintragungen im ÖVD

Fehlerhafte Einträge im ÖVD können durch Fehleingabe, technisches Versagen oder bewusste Manipulation entstehen. Solche fehlerhaften Einträge können dazu führen, dass Nachrichten an einen anderen Benutzer adressiert bzw. versendet werden und es damit zu einem Verlust hinsichtlich der Vertraulichkeit kommt.

## 3.3 Automatisierte ÖVD-Abfrage

Durch automatisierte Abfrage besteht die Möglichkeit, den gesamten Datenbestand des ÖVD abzufragen und danach für unbekannte Zwecke zu verwenden.

## 3.4 Unberechtigter Zugriff auf den ÖVD

Es besteht die Gefahr, dass unberechtigte Personen versuchen, Zugriff auf die im ÖVD verfügbaren Daten zu erlangen.

## 3.5 Fehlerhafte Einträge im DNS

Fehlerhafte Einträge im DNS können durch Fehleingaben, technisches Versagen oder bewusste Manipulation entstehen. Solche fehlerhaften Einträge können dazu führen, dass es zu Fehlfunktionen kommt.

<!-- page: 6 -->

# 4 Sicherheitsziele

Im Folgenden werden weitergehende Sicherheitsziele der IT-Basisinfrastruktur beschrieben, die über die im Modul [TR DM IS M] aufgeführten gelten.

## 4.1 Verwendung der korrekten Zeit

In den Systemen muss die korrekte Zeit eingesetzt werden, um den Zeitpunkt des Eingangs und der Weiterleitung von Nachrichten genau dokumentieren zu können.

## 4.2 Korrekte Einträge innerhalb des ÖVD

Die Inhalte des ÖVD müssen mit den Daten des Accountmanagements übereinstimmen.

## 4.3 Korrekte Authentisierung der Nutzer

Eine Nutzung und Administration darf nur durch authentisierte und autorisierte Personen erfolgen.

## 4.4 Korrekte Einträge im DNS

Die Einträge im DNS des DMDA müssen korrekt sein.

<!-- page: 7 -->

# 5 Anforderungen

## 5.1 Allgemeine Anforderungen

### 5.1.1 Zeitservice

Zeitquelle für den Zeitservice ist die gesetzliche Zeit (MEZ/MESZ), die von der Physikalisch-Technischen Bundesanstalt (PTB) als UTC (PTB) + 1 (2) realisiert und verbreitet (DFC77, Telefonzeitdienst der PTB, NTP) wird.

Folgende Anforderungen werden an den Zeitservice bei De-Mail gestellt:

- Die Uhrzeiten aller im De-Mail-System eingesetzten Komponenten sind über einen dedizierten Zeitserver, der über die oben geforderte gesetzliche Zeit verfügt, zu synchronisieren.

• Die Synchronisierung muss über gesicherte Kanäle erfolgen.

• Die Zeit wird über das separate Management-Netz verbreitet. Das Management-Netz ist ein getrenntes Netz und dient unabhängig vom Netz der Nutzdaten der Administration der Systeme. Die Administration darf nur über dieses Netz möglich sein.

• Die Zeitinformation, die der Zeitserver zur Verfügung stellt, darf max. 1 Sekunde von der gesetzlichen Zeit abweichen.

- Durch geeignete technische Maßnahmen ist sicherzustellen, dass die Zeit des Zeitservers nicht manipuliert werden kann. Es ist auch sicherzustellen, dass Manipulationen am Zeitsignal sicher erkannt werden. Dies kann beispielsweise durch den Abgleich mit der Systemzeit eines Referenzsystems erfolgen.

• Die Betriebssysteme und die Anwendungssoftware der IT-Systeme, die den Zeitservice für die jeweilige De-Mail-Infrastruktur zur Verfügung stellen, sind durch den Administrator regelmäßig, mindestens einmal täglich, auf Integrität zu überprüfen.

### 5.1.2 ÖVD

Es darf ausschließlich der Applikationsserver Schreibrechte auf den ÖVD haben.

Alle Schreibzugriffe auf den ÖVD werden protokolliert. Bei Schreibzugriffen, die nicht durch den Server erfolgen, muss eine Alarmierung durch das Protokollierungssystem erfolgen.

Alle Berechtigungsänderungen auf dem ÖVD werden protokolliert. Bei Änderungen muss eine Alarmierung durch das Protokollierungssystem erfolgen.

Die Betriebssysteme und die Anwendungssoftware der IT-Systeme, die den öffentlichen Verzeichnisdienst für den jeweiligen De-Mail-Dienst zur Verfügung stellen, sind durch den Administrator regelmäßig, mindestens einmal täglich, auf Integrität zu überprüfen.

Es dürfen ausschließlich authentisierte De-Mail-Nutzer eine Verzeichnisdienstanfrage durchführen können.

<!-- page: 8 -->

# 5.2 Administration des DNS

Die Einträge im DNS-Server sind regelmäßig auf ihre Korrektheit zu prüfen. Es sollte DNSSEC zum Einsatz kommen.
