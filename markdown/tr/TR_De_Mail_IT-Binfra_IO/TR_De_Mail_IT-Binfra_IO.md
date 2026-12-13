---
source: "tr/TR_De_Mail_IT-Binfra_IO.pdf"
doc: "TR_De_Mail_IT-Binfra_IO"
pages: 22
sha256: "7c1d58e22cffb8af6f1b8e739ef8b4e2a612098a339f1131e63022b1505be895"
converter: "baidu/Unlimited-OCR-2 (transformers 4.57.1, revision 5632329a32e1)"
figures: 2
converted: 2026-12-06
---

## Inhaltsverzeichnis

- [Inhaltsverzeichnis](#inhaltsverzeichnis)
- [Abbildungsverzeichnis](#abbildungsverzeichnis)
- [Tabellenverzeichnis](#tabellenverzeichnis)
- [6.1 LDAP-Schema](#6-1-ldap-schema)
- [6.1.3 Institution](#6-1-3-institution)
- [6.2 De-Mail-Schema](#6-2-de-mail-schema)
- [objects ###](#objects)

<!-- page: 0 -->

# BSI – Technische Richtlinie

Bezeichnung: IT-Basisinfrastruktur
Interoperabilitätsspezifikation

Anwendungsbereich: De-Mail

Kürzel: BSI TR 01201 Teil 1.4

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

1 Einleitung......4

2 Transportverschlüsselung....5

3 Domänenverschlüsselung......6

4 Zertifikate für die Inter-DMDA-Kommunikation....7

5 Domain Name Service....8

6 Verzeichnisdienst....10

6.1 LDAP-Schema....10

6.2 De-Mail-Schema....15

6.3 Verzeichnisdienstabfragen....19

7 Liste der vertrauenswürdigen DMDA-Domains....21

## Abbildungsverzeichnis

Abbildung 1: LDAP-Modell....18

Abbildung 2: Beispielhafte Instanziierung des LDAP-Modells....19

## Tabellenverzeichnis

Tabelle 1: Übersicht der Verbindungen, Protokolle sowie der Clientauthentisierung......5

Tabelle 2: Inhalte der Zertifikate....7

Tabelle 3: LDAP-Attribute natürlicher Personen....11

Tabelle 4: LDAP-Attribute von Institutionen....12

Tabelle 5: LDAP-Attribute von Nutzern bei einer Institution: Beschäftigte....13

Tabelle 6: LDAP-Attribute von Nutzern bei einer Institution: Rollen / Funktionspostfächer......14

Tabelle 7: LDAP-Attribute von Nutzern bei einer Institution: Organisationseinheiten......14

<!-- page: 3 -->

# 1 Einleitung

Dieses Modul ist Bestandteil von [TR DM IT-BInfra M]. Hier werden Datenstrukturen und Datenformate der IT-Basisinfrastruktur spezifiziert.

<!-- page: 4 -->

# 2 Transportverschlüsselung

Alle Verbindungen zu einem DMDA müssen mittels Transport Layer Security (TLS) verschlüsselt erfolgen.

Es sind die Anforderungen aus der aktuellen Version der [TR 03116-4] zu erfüllen.

Wenn eine Clientauthentisierung für die Verbindung gefordert wird, gelten die folgenden Anforderungen:

- Bei der Prüfung der verwendeten Zertifikate muss eine Prüfung auf Zertifikatwiderruf erfolgen. Dies kann durch einen OCSP-Zugriff oder gegen eine lokal gespeicherte Zertifikatsperrliste (CRL) erfolgen. Eine CRL kann via HTTP oder LDAP aus dem Verzeichnisdienst des PKI-Betreibers beschafft werden. Die Prüfung des Zertifikats, welches zur Authentisierung der Gegenseite verwendet wird, muss mindestens alle 24 Stunden erfolgen und kann bis zur nächsten Prüfung zwischengespeichert werden.

- Wenn die Prüfung des Zertifikats fehlschlägt, darf die Verbindung nicht aufgebaut werden.

- Die Verbindung kann nach der Übertragung offengehalten werden. Dies verhindert, dass bei häufiger Übertragung von Daten von einem DMDA zu einem anderen der aufwändige Verbindungsaufbau wiederholt stattfindet. Bei der nächsten Gültigkeitsprüfung muss ein erneuter Verbindungsaufbau erfolgen.

In der folgenden Tabelle werden alle möglichen Verbindungen, das dabei zu verwendende Protokoll und eine Kennzeichnung, ob eine Clientauthentisierung erforderlich ist, aufgelistet.

<table><tr><td>Quelle</td><td>Ziel</td><td>Protokoll</td><td>Port</td><td>Clientauthentisierung</td></tr><tr><td>Nutzer</td><td>DMDA</td><td>HTTPS</td><td>443</td><td>kann</td></tr><tr><td>Nutzer</td><td>DMDA</td><td>Alle weiteren Protokolle zur Anbindung</td><td></td><td>kann</td></tr><tr><td>PVD DMDA 1</td><td>PVD DMDA 2</td><td>SMTP über TLS</td><td>1465</td><td>muss</td></tr><tr><td>ÖVD DMDA 1</td><td>ÖVD DMDA 2</td><td>LDAPS</td><td>636</td><td>muss</td></tr></table>

Tabelle 1: Übersicht der Verbindungen, Protokolle sowie der Clientauthentisierung

Im Falle der Übertragung einer De-Mail-Nachricht von einem DMDA zu einem anderen wird die Verschlüsselung des Kanals mittels TLS initiiert (implizites TLS). Die Übertragung der Nachrichten muss dabei via SMTP über TLS auf Port 1465 stattfinden.

<!-- page: 5 -->

# 3 Domänenverschlüsselung

Die Domänenverschlüsselung dient dem Schutz jeder einzelnen De-Mail-Nachricht auf dem Transportweg von einem DMDA zu einem anderen. Dazu muss die De-Mail-Nachricht vor dem Versand verschlüsselt und beim Empfang entschlüsselt werden.

Die Verschlüsselung der De-Mail-Nachrichten muss mittels S/MIME nach den Vorgaben der [TR 03116-4] realisiert werden, wobei S/MIME Version 4.0 [RFC 8551] gemäß [TR 03116-4] verwendet und unterstützt werden muss und zusätzlich Version 3.1 [RFC 3851] unterstützt werden muss.

Bei der Domänenverschlüsselung müssen Verschlüsselungs- und Hash-Algorithmen aus [TR 03116-4] verwendet werden.

<!-- page: 6 -->

# 4 Zertifikate für die Inter-DMDA-Kommunikation

Im Folgenden werden die Inhalte der Zertifikate definiert, die für die Transport- und die Domänenverschlüsselung zwischen den DMDA verwendet werden. Sofern nicht explizit erwähnt, sind die Inhalte der Zertifikate für die Transport- und die Domänenverschlüsselung gleich.

<table><tr><td>Attribut</td><td></td></tr><tr><td>CN</td><td>[DMDA-Domain]</td></tr><tr><td>OU</td><td>De-Mail</td></tr><tr><td>O</td><td>Bund</td></tr><tr><td>C</td><td>de</td></tr><tr><td>Schlüssel-verwendung</td><td>keyEnciphermentdigitalSignature</td></tr><tr><td>Extended Key Usage</td><td>Serverauthentifizierung (Webserver) 1.3.6.1.5.5.7.3.1Client authentication 1.3.6.1.5.5.7.3.2Email Protection 1.3.6.1.5.5.7.3.4</td></tr></table>

Tabelle 2: Inhalte der Zertifikate

Die Qualität der verwendeten Schlüssel muss mindestens den Anforderungen aus [TR 03116-4] genügen.

Die Beantragung der Zertifikate erfolgt bei der zuständigen Behörde. Die Behörde, die die PKI verwaltet, sorgt für die Einhaltung der Namensgebung in den ausgestellten Zertifikaten.

Die von dem DMDA aktuell verwendeten Zertifikate für die Domänenverschlüsselung müssen im DNS-Record gemäß [RFC 4398] als PKIX-Typ hinterlegt werden.

Der Abruf der Zertifikate muss über den Eintrag im DNS-Record des DMDA erfolgen.

Ein Zertifikat muss direkt nach dem Abruf auf seine Authentizität und Gültigkeit hin überprüft werden. Die Prüfung beinhaltet eine Prüfung gegen eine Sperrliste oder einen OCSP-Responder. Erst danach darf es für maximal 24 Stunden zwischengespeichert werden.

<!-- page: 7 -->

# 5 Domain Name Service

Jeder DMDA muss für seine, ausschließlich für De-Mail verwendeten Domain(s) einen eigenen Name-Server (Domain Name System, [RFC 1034], [RFC 1035]) betreiben.

Die Auskünfte des DNS-Servers sollten mittels DNSSEC (siehe [RFC 4033]) gesichert werden. Die Sicherung sollte für alle Domänen des DMDA genutzt werden.

Es muss ein autoritativer DNS-Server für die Domäne definiert werden (NS). Außerdem müssen die Einträge für die vom DMDA angebotenen De-Mail-Dienste definiert werden, damit diese gefunden werden können.

Für alle DMDA-Domains und -Subdomains muss ein SRV-Record „_ldaps._tcp“ existieren, der auf den ÖVD des DMDA verweist.

Für alle DMDA-Domains und -Subdomains muss ein SRV-Record „_smtp._tcp“ existieren, der auf den PVD des DMDA verweist.

Für DMDA-Domains und -Subdomains dürfen MX Resource Records oder A Resource Records nur dann existieren, wenn technisch sichergestellt ist, dass der Zustellversuch einer Nachricht vom E-Mail-Server des Absenders zum De-Mail Server aktiv beim Verbindungsaufbau abgelehnt wird.

Beispiel-Zonefile für den DNS-Server eines DMDA:

```xml
;zonefile for <De-Mail-Domäne>
$TTL 1D
@ IN SOA ns.<dmda>. hostmaster.<dmda>. (
    1 ; Serial
    8H ; Refresh
    2H ; Retry
    1W ; Expire
    1D) ; Minimum TTL
NS ns ;the authoritative name server
```

_smtp._tcp IN SRV 10 0 1465 mail ;the SRV RR for the mail server
_ldaps._tcp IN SRV 10 0 636 dir ; the SRV RR for the directory service
ns A X.Y.Z.A
mail A X.Y.Z.B
dir A X.Y.Z.C
;Zertifikat für Domänenverschlüsselung
IN CERT PKIX [Zertifikat gemäß RFC 4398]

Beispiel-Zonefile für den DNS-Server. In diesem Beispiel wird die Institution Firma beim DMDA gehostet:

;zonefile for <Institution>.<De-Mail-Domäne>
$TTL 1D

<!-- page: 8 -->

```xml
@ IN SOA ns.<Institution>.<De-Mail-Domäne>.
hostmaster.<Institution>.<De-Mail-Domäne>.
```

1 ; Serial
8H ; Refresh
2H ; Retry
1W ; Expire
1D) ; Minimum TTL
IN NS ns.<dmda>.de

```xml
_smtp._tcp IN SRV 0 0 1465 mail
_ldaps._tcp IN SRV 0 0 636 dir
dns A <ns.DMDA-IP-Adresse>
mail A <mail.DMDA -IP-Adresse>
dir A <dir.DMDA -IP-Adresse>
```

de-mail A <de-mail.DMDA -IP-Adresse>

<!-- page: 9 -->

# 6 Verzeichnisdienst

## 6.1 LDAP-Schema

Als Objektklasse („objectclass“) muss für natürliche Personen inetOrgPerson verwendet werden. Neu definierte Attribute für De-Mail müssen demail als Präfix erhalten. Die benötigten neuen Objektklassen müssen zudem Object als Postfix erhalten.

Für die Identitätsattribute und die vorgegebenen ergänzenden Attribute werden die zwei Objektklassen demailPersonObject und demailLegalPersonObject definiert. Diese nehmen die neu definierten Attribute sowie einige bereits vorhandene auf, aber keine der in inetOrgPerson enthaltenen Attribute (da es sich bei dem Attribut mail um ein Identitätsattribut handeln soll, reicht inetOrgPerson hier nicht aus). Beide Objektklassen sind Hilfsklassen (Typ AUXILIARY). In den folgenden Tabellen zu natürlichen Personen und Institutionen werden die möglichen Angaben in Auflistungen zusammengefasst und das jeweils zu verwendende LDAP-Attribut definiert. Hierbei ist ebenfalls angegeben, ob es sich im LDAP um ein MUST- oder MAY-Attribut (Pflicht vs. Optional) handelt.

Die aufgeführten Attribute umfassen:

- Identitätsattribute bzgl. der Erfassung, die durch den DMDA verifiziert sein müssen

- Zusätzliche Angaben, die nicht durch den DMDA verifiziert sein müssen.

Dem DMDA ist freigestellt, die zusätzlichen, nicht verifizierten Attribute zu erfassen. Sofern ein DMDA zusätzliche, nicht verifizierte Attribute führt, müssen diese bei Erfassung und Darstellung im ÖVD eindeutig als nicht durch den DMDA verifizierte Angaben in Form eines Hinweissatzes gekennzeichnet werden. Der Hinweissatz ist durch den DMDA mit BMI und BfDI abzustimmen.

### 6.1.1 Attribute

Sofern nicht anders angegeben, darf ein Attribut nur einmal verwendet werden, selbst wenn der entsprechende Attributtyp („attributetype“) im LDAP-Schema eine mehrfache Verwendung zulässt. Die Ausnahme hinsichtlich der Verzeichnisdienst-Einträge ist das Verschlüsselungs-Zertifikat („userCertificate“).

### 6.1.2 Natürliche Personen

Folgende Attribute können veröffentlicht werden. Es handelt sich bei den aufgeführten Attributen um Identitätsattribute, die durch den DMDA verifiziert sein müssen. Es dürfen nur die genannten Attribute veröffentlicht werden.

<table><tr><td>AttributPrimär De-Mail-Adresse</td><td>AttributPseudonym De-Mail-Adresse</td><td>LDAP-Attribut</td><td>Objektklasse</td></tr><tr><td>Vorname</td><td>[kein Eintrag]1</td><td>givenName (MAY)</td><td>inetOrgPerson</td></tr></table>

1 „[kein Eintrag]“ stellt dar, dass das Feld nicht befüllt wird.

<!-- page: 10 -->

<table><tr><td>AttributPrimär De-Mail-Adresse</td><td>AttributPseudonym De-Mail-Adresse</td><td>LDAP-Attribut</td><td>Objektklasse</td></tr><tr><td>Nachname</td><td>Pseudonym-Bezeichner</td><td>sn (MUST)</td><td>person</td></tr><tr><td>Name2</td><td>Pseudonym-Bezeichner</td><td>cn (MUST)</td><td>person</td></tr><tr><td>Displayname3</td><td>Pseudonym-Bezeichner</td><td>displayName (MUST)</td><td>inetOrgPerson</td></tr><tr><td>Titel</td><td>[kein Eintrag]</td><td>personalTitle (MAY)</td><td>deemailPersonObject</td></tr><tr><td>Hauptwohnsitz_Straße</td><td>[kein Eintrag]</td><td rowspan="2">street (MAY)</td><td rowspan="2">organizationalPerson</td></tr><tr><td>Hauptwohnsitz_Hausnummer</td><td>[kein Eintrag]</td></tr><tr><td>Hauptwohnsitz_Postleitzahl</td><td>[kein Eintrag]</td><td>postalCode (MAY)</td><td>organizationalPerson</td></tr><tr><td>Hauptwohnsitz_Ort</td><td>[kein Eintrag]</td><td>1 (MAY)</td><td>organizationalPerson</td></tr><tr><td>Hauptwohnsitz_Staat</td><td>[kein Eintrag]</td><td>c (MAY)</td><td>deemailPersonObject</td></tr><tr><td>Primär De-Mail-Adresse</td><td>Pseudonym De-Mail-Adresse</td><td>mail (MUST)</td><td>deemailPersonObject</td></tr><tr><td>Höchstes Authentisierungsniveau</td><td>Höchstes Authentisierungsniveau</td><td>deemailMaxAuthLevel (MUST)</td><td>deemailPersonObject</td></tr><tr><td>Verschlüsselungs-Zertifikat</td><td>Verschlüsselungs-Zertifikat</td><td>userCertificate (MAY)</td><td>inetOrgPerson</td></tr><tr><td>Zugangseröffnung4</td><td>[kein Eintrag]</td><td>deMailAccessOpening (MAY)5</td><td>deemailPersonObject</td></tr><tr><td>PGP</td><td>[kein Eintrag]6</td><td>pgpKeyInfo (MAY)</td><td>pgpkeyserver</td></tr></table>

Tabelle 3: LDAP-Attribute natürlicher Personen

Für die eindeutige Abbildung kann das Attribut mail verwendet werden.

2 Der Name besteht aus der Zusammensetzung von [Vorname Nachname] oder bei Künstler-/Ordens-Name aus dem angegebenen Bezeichner.

3 Der Displayname besteht aus der Zusammensetzung von [Nachname, Vorname], wenn der Vorname freigegeben wurde, ansonsten nur aus dem Nachname oder bei Künstler-/Ordens-Name aus dem angegebenen Bezeichner.

4 Kennzeichnung gem. §7 Abs. 3 De-Mail-Gesetz: TRUE, falls die Zugangseröffnung im Sinne von §3a Verwaltungsverfahrensgesetz, §36a Absatz 1 des Ersten Buches Sozialgesetzbuch und des §87a Absatz 1 Satz 1 der Abgabenordnung durch den Nutzer erteilt wurde, ansonsten FALSE.

5 Falls das Attribut bei bestehenden Einträgen fehlt, muss davon ausgegangen werden, dass keine Zugangseröffnung erteilt wurde. Bei künftigen Einträgen ist dieses Attribut verpflichtend zu füllen.

6 „[kein Eintrag]“ stellt dar, dass das Feld nicht befüllt wird.

<!-- page: 11 -->

Das Attribut ⊂ muss mit dem zweistelligen Country Code gemäß ISO 3166 gefüllt werden.

Bei Eintrag eines Künstler- oder Ordensnamens in der primären De-Mail-Adresse darf anstelle von Vor- und Nachnamen nur der entsprechende Künstler- bzw. Ordensname veröffentlicht werden.

Bei Pseudonym-Adressen dürfen nur technische Informationen veröffentlicht werden:

• De-Mail-Adresse (MUSS),

• maximales Authentisierungsniveaus (MUSS) und

• Verschlüsselungszertifikat (KANN)

• das Pseudonym als „Nachname“ eingetragen.

Informationen, die eine Möglichkeit zur Auflösung des Pseudonyms bieten, d. h. Vor- und Nachname sowie Wohnsitz-Daten, dürfen somit in diesem Fall nicht veröffentlicht werden. Für die Inhalte des Verschlüsselungszertifikats (z.B. Common Name im Zertifikat) ist der Nutzer verantwortlich.

Folgende Attribute können veröffentlicht werden. Es handelt sich bei den aufgeführten Attributen um Identitätsattribute, die nicht durch den DMDA verifiziert werden müssen. Die Attribute dürfen nur dann veröffentlicht werden, wenn ebenfalls eine Veröffentlichung der verifizierten Adresse erfolgt. Hierbei darf die verifizierte Adresse unbefüllt sein. Unverifizierte Attribute müssen bei Erfassung und Darstellung im ÖVD durch die Anzeige eines Hinweissatzes als solche kenntlich gemacht werden. Der Hinweissatz ist durch den DMDA mit BMI und BfDI abzustimmen.

<table><tr><td>AttributPrimär De-Mail-Adresse</td><td>AttributPseudonym De-Mail-Adresse</td><td>LDAP-Attribut</td><td>Objektklasse</td></tr><tr><td>Unverifizierte Adresse</td><td>[kein Eintrag]7</td><td>postalAddress (MAY)</td><td>organizationalPerson</td></tr><tr><td>Unverifizierte Information</td><td>[kein Eintrag]</td><td>description (MAY)</td><td>person</td></tr></table>

Tabelle 4: Unverifizierte LDAP-Attribute natürlicher Personen

## 6.1.3 Institution

Das Feld sn ist ein Pflichtfeld, das bei Accounts von Institutionen genauso wie cn zu belegen ist.

Hinweis: das Attribut c in der Klasse demailBaseObject ist wegen der Nationalität einer Institution erforderlich.

Bei den Feldern postalAddress und description handelt es sich um nicht durch den DMDA verifizierte Informationen, die durch die Institution eigenverantwortlich gepflegt werden können. Die Attribute dürfen nur dann veröffentlicht werden, wenn ebenfalls eine Veröffentlichung der verifizierten Adresse erfolgt. Hierbei darf die verifizierte Adresse unbefüllt sein. Unverifizierte Attribute müssen bei Erfassung und Darstellung im ÖVD durch die Anzeige eines Hinweissatzes als solche kenntlich gemacht werden. Der Hinweissatz ist durch den DMDA mit BMI und BfDI abzustimmen.

7 „[kein Eintrag]“ stellt dar, dass das Feld nicht befüllt wird.

<!-- page: 12 -->

<table><tr><td>Attribut</td><td>LDAP-Attribut</td><td>Objektklasse</td></tr><tr><td>De-Mail-Domain der Institution</td><td>dc (MUST; Alias für domainComponent)</td><td>dcObject</td></tr><tr><td>Name - Langform</td><td>o (MUST)displayname (MUST)</td><td>Organizationdemal|LegalPersonObject</td></tr><tr><td>Anschrift - Straße</td><td rowspan="2">street (MAY)</td><td rowspan="2">organization</td></tr><tr><td>Anschrift - Hausnummer</td></tr><tr><td>Anschrift - Postleitzahl</td><td>postalCode (MAY)</td><td>organization</td></tr><tr><td>Anschrift - Ort</td><td>l (MAY)</td><td>organization</td></tr><tr><td>Anschrift - Staat</td><td>c (MAY)</td><td>demal|LegalPersonObject</td></tr><tr><td>De-Mail-Adresse</td><td>mail (MUST)</td><td>demal|LegalPersonObject</td></tr><tr><td>Höchstes Authentisierungsniveau</td><td>demal|MaxAuthLevel (MUST)</td><td>demal|LegalPersonObject</td></tr><tr><td>Verschlüsselungs-Zertifikat</td><td>userCertificate (MAY)</td><td>pkiUser</td></tr><tr><td>PGP</td><td>pgpKeyInfo (MAY)</td><td>pgpkeyserver</td></tr><tr><td>Unverifizierte Adresse</td><td>postalAddress (MAY)</td><td>organizationalPerson</td></tr><tr><td>Unverifizierte Information</td><td>description (MAY)</td><td>person</td></tr></table>

Tabelle 5: LDAP-Attribute von Institutionen

Nutzer der Institution können sowohl als Person als auch als Rolle abgebildet werden. Werden Anschriftsdaten oder Daten zu Geschäftsfeld/Gegenstand der Institution bei Rollen oder Personen eingetragen, sind die Daten der entsprechenden Institution zu verwenden. Ausnahmen bilden hier Angaben zu nicht verifizierten Adressdaten sowie nicht verifizierten Informationen, die sowohl für „Beschäftigte“, als auch „Rollen / Funktionspostfächer“ abweichend erfasst werden können.

„Beschäftigte“, als auch „Rollen / Funktionspostfächer“ abweichend erfasst werden können. Unverifizierte Attribute dürfen nur dann veröffentlicht werden, wenn ebenfalls eine Veröffentlichung der verifizierten Adresse erfolgt. Hierbei darf die verifizierte Adresse unbefüllt sein. Unverifizierte Attribute müssen bei Erfassung und Darstellung im ÖVD durch die Anzeige eines Hinweissatzes als solche kenntlich gemacht werden. Der Hinweissatz ist durch den DMDA mit BMI und BfDI abzustimmen.

<table><tr><td>Attribut</td><td>LDAP-Attribut</td><td>Objektklasse</td></tr><tr><td>Vorname</td><td>givenName (MAY)</td><td>inetOrgPerson</td></tr><tr><td>Nachname</td><td>sn (MUST)</td><td>person</td></tr><tr><td>Name[= Vorname</td><td>cn (MUST)</td><td>person</td></tr></table>

<!-- page: 13 -->

<table><tr><td>Attribut</td><td>LDAP-Attribut</td><td>Objektklasse</td></tr><tr><td>Nachname]</td><td></td><td></td></tr><tr><td>Displayname [Nachname, Vorname]</td><td>displayName (MUST)</td><td>inetOrgPerson</td></tr><tr><td>Name – Langform der Institution</td><td>○ (MUST)</td><td>demailLegalPersonUserObject</td></tr><tr><td>Anschrift - Straße</td><td rowspan="2">street (MAY)</td><td rowspan="2">inetOrgPerson</td></tr><tr><td>Anschrift - Hausnummer</td></tr><tr><td>Anschrift - Postleitzahl</td><td>postalCode (MAY)</td><td>inetOrgPerson</td></tr><tr><td>Anschrift - Ort</td><td>l (MAY)</td><td>inetOrgPerson</td></tr><tr><td>Anschrift - Staat</td><td>c (MAY)</td><td>demailLegalPersonUserObject</td></tr><tr><td>De-Mail-Adresse</td><td>mail (MUST)</td><td>demailLegalPersonUserObject</td></tr><tr><td>Verschlüsselungszertifikat</td><td>userCertificate (MAY)</td><td>inetOrgPerson</td></tr><tr><td>Höchstes Authentisierungsniveau</td><td>demailMaxAuthLevel (MUST)</td><td>demailLegalPersonUserObject</td></tr><tr><td>PGP</td><td>pgpKeyInfo (MAY)</td><td>pgpkeyserver</td></tr><tr><td>Unverifizierte Adresse</td><td>postalAddress (MAY)</td><td>organizationalPerson</td></tr><tr><td>Unverifizierte Information</td><td>description (MAY)</td><td>person</td></tr></table>

Tabelle 6: LDAP-Attribute von Nutzern bei einer Institution: Beschäftigte

<table><tr><td>Attribut</td><td>LDAP-Attribut</td><td>Objektklasse</td></tr><tr><td>Bezeichner [= local-part der De-Mail-Adresse]</td><td>cn (MUST)displayName (MUST)</td><td>organizationalRoleemailLegalPersonUserObject</td></tr><tr><td>Anschrift - Straße</td><td rowspan="2">street (MAY)</td><td rowspan="2">organizationalRole</td></tr><tr><td>Anschrift - Hausnummer</td></tr><tr><td>Anschrift - Postleitzahl</td><td>postalCode (MAY)</td><td>organizationalRole</td></tr><tr><td>Anschrift - Ort</td><td>l (MAY)</td><td>organizationalRole</td></tr><tr><td>Anschrift - Staat</td><td>c (MAY)</td><td>emailLegalPersonUserObject</td></tr></table>

<!-- page: 14 -->

<table><tr><td>Attribut</td><td>LDAP-Attribut</td><td>Objektklasse</td></tr><tr><td>Name – Langform der Institution</td><td>○ (MUST)</td><td>demailLegalPersonUserObject</td></tr><tr><td>De-Mail-Adresse</td><td>mail (MUST)</td><td>demailLegalPersonUserObject</td></tr><tr><td>Verschlüsselungszertifikat</td><td>userCertificate (MAY)</td><td>pkiUser</td></tr><tr><td>Höchstes Authentisierungsniveau</td><td>demailMaxAuthLevel (MUST)</td><td>demailLegalPersonUserObject</td></tr><tr><td>PGP</td><td>pgpKeyInfo (MAY)</td><td>pgpkeyserver</td></tr><tr><td>Unverifizierte Adresse</td><td>postalAddress (MAY)</td><td>organizationalPerson</td></tr><tr><td>Unverifizierte Information</td><td>description (MAY)</td><td>person</td></tr></table>

Tabelle 7: LDAP-Attribute von Nutzern bei einer Institution: Rollen / Funktionspostfächer

Zur Strukturierung einer Institution in Organisationseinheiten kann der in der nachfolgenden Tabelle dargestellte Knoten verwendet werden. Werden Anschriftsdaten oder Daten zu Geschäftsfeld/Gegenstand der Institution bei Rollen / Funktionen oder Beschäftigten eingetragen, sind die Daten der entsprechenden Institution zu verwenden.

<table><tr><td>Attribut</td><td>LDAP-Attribut</td><td>Objektklasse</td></tr><tr><td>Sub-Domain der De-Mail-Domain der Institution</td><td>dc (MUST)</td><td>dcObject</td></tr><tr><td>Name - Langform</td><td>ou (MUST)displayname (MUST)</td><td>organizationalUnitdemailLegalPersonUserObject</td></tr><tr><td>Anschrift - Straße</td><td rowspan="2">street (MAY)</td><td rowspan="2">organizationalUnit</td></tr><tr><td>Anschrift - Hausnummer</td></tr><tr><td>Anschrift - Postleitzahl</td><td>postalCode (MAY)</td><td>organizationalUnit</td></tr><tr><td>Anschrift - Ort</td><td>l (MAY)</td><td>organizationalUnit</td></tr><tr><td>Anschrift - Staat</td><td>c (MAY)</td><td>demailLegalPersonUserObject</td></tr><tr><td>Name – Langform der Institution</td><td>o (MUST)</td><td>demailLegalPersonUserObject</td></tr><tr><td>De-Mail-Adresse</td><td>mail (MUST)</td><td>demailLegalPersonUserObject</td></tr><tr><td>Verschlüsselungs-Zertifikat</td><td>userCertificate (MAY)</td><td>pkiUser</td></tr><tr><td>Höchstes</td><td>demailMaxAuthLevel (MUST)</td><td>demailLegalPersonObject</td></tr></table>

<!-- page: 15 -->

<table><tr><td>Attribut</td><td>LDAP-Attribut</td><td>Objektklasse</td></tr><tr><td>Authentisierungsniveau</td><td></td><td></td></tr><tr><td>PGP</td><td>pgpKeyInfo (MAY)</td><td>pgpkeyserver</td></tr></table>

Tabelle 8: LDAP-Attribute von Nutzern bei einer Institution: Organisationseinheiten

Es muss durch den DMDA sichergestellt sein, dass jede De-Mail-Adresse im Attribut mail nur einmal im Verzeichnisdienst eingetragen wird.

Das Attribut c muss mit dem zweistelligen Country Code gemäß ISO 3166 gefüllt werden.

## 6.2 De-Mail-Schema

Das u.a. Schema muss verwendet werden.

# LDAP schema extension for citizen portal
# Prefix for OIDs: 1.3.6.1.4.1.7924.2.1
# Prefix for names: demail
# Postfix for object classes: Object
attributetype (1.3.6.1.4.1.7924.2.1.1.1
    NAME 'demailMaxAuthLevel'
    DESC 'describes the maximum authentication the person is capable of (NORMAL/HIGH)'
    EQUALITY caseignoreMatch
    SYNTAX 1.3.6.1.4.1.1466.115.121.1.15
    SINGLE VALUE
attributetype (1.3.6.1.4.1.7924.2.1.1.2
    NAME 'demailAccessOpening'
    DESC 'person has granted access opening'
    EQUALITY booleanMatch
    SYNTAX 1.3.6.1.4.1.1466.115.121.1.7
    SINGLE-VALUE
attributetype (1.3.6.1.4.1.7924.2.1.1.3
    NAME 'pgpKey'
    DESC 'public PGP key as string'
    EQUALITY caseIgnoreIA5Match
    SYNTAX 1.3.6.1.4.1.1466.115.121.1.26
    SINGLE-VALUE

<!-- page: 16 -->

)
attributetype (1.3.6.1.4.1.7924.2.1.1.4
NAME 'pgpKeyID'
DESC 'pgpKeyID attribute for PGP'
EQUALITY caseIgnoreMatch
SUBSTR caseIgnoreSubstringsMatch
SYNTAX 1.3.6.1.4.1.1466.115.121.1.15
SINGLE-VALUE
)
## objects ###

objectclass (1.3.6.1.4.1.7924.2.1.2.1
NAME 'demailBaseObject'
SUP top
AUXILIARY
MUST (mail)
MAY (c))

objectclass (1.3.6.1.4.1.7924.2.1.2.2
NAME 'demailSecurityObject'
SUP (demailBaseObject)
AUXILIARY
MUST (demailMaxAuthLevel)
MAY (demailAccessOpening)

objectclass (1.3.6.1.4.1.7924.2.1.2.3
NAME 'demailPersonObject'
SUP (demailSecurityObject)
AUXILIARY
MAY (personalTitle))

objectclass (1.3.6.1.4.1.7924.2.1.2.4
NAME 'demailLegalPersonObject'
SUP (demailSecurityObject)
AUXILIARY
MUST (displayName))

<!-- page: 17 -->

objectclass (1.3.6.1.4.1.7924.2.1.2.5
    NAME 'demailLegalPersonUserObject'
    SUP (demailSecurityObject)
    AUXILIARY
    MUST (displayName $ o))
objectClass (1.3.6.1.4.1.7924.2.1.2.6
    NAME 'pgpKeyInfo'
    DESC 'PGP defined objectclass to maintain information about a PGP key'
    SUP demailBaseObject
    AUXILIARY
    MUST (pgpKey)
    MAY (pgpKeyID)
)
# end of schema
personalTitle ist im COSINE LDAP/X.500 Schema-Schema definiert (siehe RFC 4524).

<!-- page: 18 -->

# 6.2.1 De-Mail-LDAP-Modell

In der Abbildung 1 ist das Modell der Verzeichnisdienst-Struktur für einen DMDA dargestellt.

![Figure](images/image_000000_d0f930abfc4c1350.png)

In der Abbildung 2 ist eine beispielhafte Instanzierung des De-Mail-LDAP-Modells dargestellt.

<!-- page: 19 -->

![Figure](images/image_000001_1fe324efe4101baa.png)

# 6.3 Verzeichnisdienstabfragen

Für die Kommunikation der ÖVD untereinander (DMDA zu DMDA) muss LDAPv3 verwendet werden. Zur Übertragung muss der ÖVD implizites TLS (also LDAPS) über Port 636/tcp einsetzen (siehe Abschnitt 2).

Die Authentisierung zwischen den DMDA muss mittels TLS-ClientAuthentication erfolgen.

Der Zugriff auf den ÖVD eines DMDA muss allen anderen DMDA ermöglicht werden.

Die Suchbasis muss direkt aus der De-Mail-Adresse abgeleitet werden können. Jedem Level der Domain muss ein Verzeichnis der Suchbasis in entsprechender Reihenfolge gleichkommen.

Ein ÖVD muss einen namingContext „cn=de-mail“ bereitstellen. Die Suchbasis bei Suchoperationen muss cn=de-mail oder spezifischer sein.

Beispiel:

De-Mail-Adresse: info@institution.de-mail.de

Suchbasis: dc=institution, dc=de-mail, dc=de, cn=de-mail

Bei allen DM-Domains und Subdomains kann der zugehörige Verzeichnisdienst anhand von SRV-Records („_ldaps._tcp“) der entsprechenden Domain ausfindig gemacht werden.

<!-- page: 20 -->

Beispiel:

DM-Domain: institution.de-mail.de

SRV-Record des ÖVD: _ldaps._tcp.institution.de-mail.de

<!-- page: 21 -->

# 7 Liste der vertrauenswürdigen DMDA-Domains

Um den DMDAs und auch den Nutzern eine Liste der vertrauenswürdigen De-Mail-Domains der DMDAs für das Routing von De-Mails zur Verfügung zu stellen, wird eine Trusted Service List (gemäß [ETSI TS 102 231] in der jeweils aktuellen Version) durch die zuständige Behörde erstellt und für alle Abfragenden zur Verfügung gestellt. Diese enthält die Domains aller akkreditierten DMDA.

Das Dokument muss durch den DMDA ausgewertet werden, um die gültigen De-Mail-Domains zu ermitteln.

Für jeden akkreditierten DMDA ist ein <tsl:TrustServiceProviderList>-Eintrag vorhanden.

Für jede Domäne des DMDAs gibt es einen <tsl:TSPService>-Eintrag.

Dort ist unter <tsl:ServiceName> die Domäne des DMDA hinterlegt.

Es ist jeweils der Status für einen DMDA zu prüfen, ob dieser aktiv ist.

Der Zeitpunkt für das nächste Update ist im Eintrag <tsl:NextUpdate> enthalten.

Die URL zum Abruf teilt die zuständige Behörde auf ihrer Webseite mit.
