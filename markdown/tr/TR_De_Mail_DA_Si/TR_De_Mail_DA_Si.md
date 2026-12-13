---
source: "tr/TR_De_Mail_DA_Si.pdf"
doc: "TR_De_Mail_DA_Si"
pages: 8
sha256: "8d61b7b1785a1d58d400e44c335ab77d981ac5bddbfb2aeb499e0878175cae7d"
converter: "baidu/Unlimited-OCR-2 (transformers 4.57.1, revision 5632329a32e1)"
figures: 0
converted: 2026-12-06
---

## Inhaltsverzeichnis

- [2.1 Erfassung des IT-Verbundes](#2-1-erfassung-des-it-verbundes)
- [3.1 Verlust der Vertraulichkeit](#3-1-verlust-der-vertraulichkeit)
- [3.2 Verlust der Integrität](#3-2-verlust-der-integrit-t)
- [3.3 Verlust der Verfügbarkeit](#3-3-verlust-der-verf-gbarkeit)
- [5.1 Kryptokonzept](#5-1-kryptokonzept)
- [5.2 Backup-Konzept](#5-2-backup-konzept)

<!-- page: 0 -->

# BSI – Technische Richtlinie

Bezeichnung: Dokumentenablage
IT-Sicherheit

Anwendungsbereich: De-Mail

Kürzel: BSI TR 01201 Teil 5.3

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

2 IT-Strukturanalyse....5

2.1 Erfassung des IT-Verbundes....5

3 Bedrohungen....6

3.1 Verlust der Vertraulichkeit....6

3.2 Verlust der Integrität....6

3.3 Verlust der Verfügbarkeit....6

4 Sicherheitsziele....7

5 Anforderungen....8

5.1 Kryptokonzept....8

5.2 Backup-Konzept....8

<!-- page: 3 -->

# 1 Einleitung

Dieses Modul beinhaltet die IT-Sicherheitsanforderungen, die über die generellen Anforderungen aus dem Modul [TR DM IS M] hinausgehen und speziell für die DA anzuwenden sind, und ist Bestandteil von [TR DM DA M]. Dies gilt, sofern die DA angeboten wird.

<!-- page: 4 -->

# 2 IT-Strukturanalyse

Die Grundlage für die Erarbeitung dieses Moduls bildet die in [TR DM IS GS] angenommene Netzinfrastruktur eines DMDA.

Bei der Erstellung des realen IT-Sicherheitskonzeptes sind die hier enthaltenen Bedrohungen, Sicherheitsziele, zwingenden Anforderungen und Empfehlungen zu berücksichtigen. Näheres regelt das Modul [TR DM IS M].

## 2.1 Erfassung des IT-Verbundes

In diesem Modul wird auf den IT-Verbund verwiesen, der bereits in der [TR DM IS GS] skizziert ist.

<!-- page: 5 -->

# 3 Bedrohungen

Es gelten die im Modul [TR DM IS M] formulierten Bedrohungen, sowie weitere speziell für die DA geltenden Aspekte.

## 3.1 Verlust der Vertraulichkeit

Der Verlust der Vertraulichkeit wird bereits im Modul [TR DM IS M] berücksichtigt. Die Gefahr des Verlustes der Vertraulichkeit besteht im Fall der Dokumentenablage auf unterschiedlichen Ebenen:

- durch den Zugriff von Administratoren, auf die Daten oder auf die Suchindizes, die eine Suche in den Daten ermöglichen,

– durch den Diebstahl von Speichermedien.

## 3.2 Verlust der Integrität

Der Verlust der Integrität betrifft in diesem Zusammenhang zum einen die Manipulation von Daten durch Unbefugte und zum anderen die Veränderung der Daten durch technisches Versagen.

## 3.3 Verlust der Verfügbarkeit

Der Verlust der Verfügbarkeit betrifft in diesem Zusammenhang zum einen die Nicht-Erreichbarkeit des Dienstes insgesamt sowie die Verfügbarkeit der in der Dokumentenablage abgelegten Daten. Eine unberechtigte Löschung der Daten kann z. B. dazu führen, dass der Nutzer nicht mehr auf seine Daten zugreifen kann.

<!-- page: 6 -->

# 4 Sicherheitsziele

Es gelten die Sicherheitsziele, die im Modul [TR DM IS M] formuliert wurden.

<!-- page: 7 -->

# 5 Anforderungen

## 5.1 Kryptokonzept

Da die Speicherung personenbezogener Daten durch den Nutzer ein wesentlicher Zweck der Dokumentenablage ist, sind besondere Maßnahmen bei der Speicherung zu ergreifen. Es sind daher neben den Anforderungen aus dem Modul [TR DM IS M] zum Kryptokonzept die nachfolgenden Anforderungen an die Dokumentenablage umzusetzen.

### 5.1.1 Vertrauliche Speicherung der Daten

Die Speicherung sämtlicher vom Nutzer eingestellter Daten auf den Systemen des DMDA hat verschlüsselt zu erfolgen.

Die Verschlüsselung der Daten hat so früh wie möglich nach Eingang auf den Systemen des DMDA zu erfolgen.

Danach darf eine Entschlüsselung der Daten nur automatisiert erfolgen und ausschließlich

• zur Prüfung auf Viren oder Schadsoftware und

• zur Auslieferung an den Nutzer.

Die Verschlüsselung kann mit einem Schlüssel für alle Nutzer erfolgen.

Es gelten folgende Regelungen für die Daten hinsichtlich

• langfristiger Speicherung (z.B. Daten in der DA):

• Die Daten müssen einzeln oder in einem Container verschlüsselt gespeichert werden.

- kurzfristiger Speicherung (z.B. in Warteschlange bei Virenscanner):

Das Dateisystem, auf dem die Daten abgelegt werden, muss verschlüsselt sein.

Bei der Erstellung von Suchindizes, für die Suche innerhalb der in der DA abgelegten Daten sind diese ebenfalls verschlüsselt abzulegen.

### 5.1.2 Integere Speicherung der Daten

Die Speicherung der Daten auf den Systemen des DMDA hat unverfälscht zu erfolgen.

Dazu muss die Integritätssicherung der Daten so früh wie möglich nach Eingang auf den Systemen des DMDA erfolgen.

Die Integritätsprüfung erfolgt bei der Speicherung sowie beim Abruf der Daten.

## 5.2 Backup-Konzept

Maßnahmen zur Sicherung der Daten sind zu berücksichtigen (vgl. Modul [TR DM IS M]).
