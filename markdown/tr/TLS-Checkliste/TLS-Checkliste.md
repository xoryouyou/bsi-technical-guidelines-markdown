---
source: "tr/TLS-Checkliste.pdf"
doc: "TLS-Checkliste"
pages: 12
sha256: "c55f82b5cc7ae5a3249d0fe43ef41a0e2867cc10d94e106ef3f0c017bb66fb40"
converter: "baidu/Unlimited-OCR-2 (transformers 4.57.1, revision 5632329a32e1)"
figures: 0
converted: 2026-12-06
---

## Inhaltsverzeichnis

- [Checkliste für Diensteanbieter](#checkliste-f-r-diensteanbieter)
- [2.2 Zertifikatskette](#2-2-zertifikatskette)
- [2.6 Weitere Empfehlungen (nicht verpflichtend)](#2-6-weitere-empfehlungen-nicht-verpflichtend)
- [3 Cipher Suites](#3-cipher-suites)
- [3.1 Cipher Suites für TLS 1.2](#3-1-cipher-suites-f-r-tls-1-2)

<!-- page: 0 -->

# TLS nach TR-03116-4

## Checkliste für Diensteanbieter

Stand 2023

Datum: 7. März 2023

### 1 Einleitung

Ziel dieser Checkliste ist es, Diensteanbieter bei der Konfiguration von TLS gemäß den Vorgaben und Empfehlungen der Technischen Richtlinie BSI TR-03116-4 zu unterstützen. Der Fokus liegt hierbei auf der Konfiguration von TLS 1.2 sowie der Verwendung korrekter TLS-Versionen und Cipher Suites gemäß TR-03116-4.

Für eine erfolgreiche Prüfung müssen grundsätzlich alle Kriterien der Abschnitte 2.1-2.5 mit „Ja“ beantwortet werden. Die Erfüllung der Kriterien aus Abschnitt 2.6 wird von TR-03116-4 empfohlen. Für die Interoperabilität mit TR-konformen TLS-Clients sind hierbei insbesondere die mit '*' gekennzeichneten Punkte von besonderer Relevanz. Diese Checkliste dient lediglich zur Unterstützung, eine vollständige Konformität zur TR-03116-4 kann durch die erfolgreiche Abarbeitung nicht garantiert werden.

Hilfe bei der Konfiguration können auch entsprechende Prüfwerkzeuge (z.B. tls-check.de, sslabs.com oder entsprechende Prüfwerkzeuge anderer Hersteller) bieten.

### 2 Checkliste

#### 2.1 Server Schlüssel

<table><tr><td rowspan="2">Nr.</td><td rowspan="2">Zu prüfende Anforderungen</td><td colspan="2">Erfüllt</td></tr><tr><td>Ja</td><td>Nein</td></tr><tr><td>2.1.1*</td><td>Der Schlüssel im Server-Zertifikat entspricht den kryptographischen Mindestan-forderungen:• RSA-Schlüssel:○ Mindestens 30721Bitlänge• ECDSA-Schlüssel:○ Es wird eine der folgenden Kurven verwendet:▪ brainpoolP256r1</td><td></td><td></td></tr></table>

1 Bis Ende 2023 sind 2048 Bit übergangsweise noch zulässig.

<!-- page: 1 -->

<table><tr><td rowspan="2">Nr.</td><td rowspan="2">Zu prüfende Anforderungen</td><td colspan="2">Erfüllt</td></tr><tr><td>Ja</td><td>Nein</td></tr><tr><td></td><td>brainpoolP384r1brainpoolP512r1secp256r1secp384r1secp521r1Prüfanweisung (tls-check): Prüfung des Kriteriums in der Checklisten-Ansicht Prüfanweisung (ssllabs): Prüfung aller Einträge „Key“ in „Server Key“ und „Additional Certificates“.</td><td></td><td></td></tr><tr><td>2.1.2*</td><td>Der Signaturalgorithmus des Server-Zertifikats entspricht den Anforderungen:Signaturalgorithmus:RSAECDSAHashfunktion:SHA-256SHA-384SHA-512Prüfanweisung (tls-check): Prüfung des Kriteriums in der Checklisten-Ansicht Prüfanweisung (ssllabs): Prüfung aller Einträge „Signature Algorithm“ in „Server Key“ und „Additional Certificates“.</td><td></td><td></td></tr><tr><td>2.1.3</td><td>Das Server-Zertifikat enthält keine Wildcards.Prüfanweisung (tls-check): Prüfung des Kriteriums in der Checklisten-Ansicht Prüfanweisung (ssllabs): Prülfung, dass die URLs in „Subject“ und „Common Name“ und „Alternative Names“ kein „*“ enthalten.</td><td></td><td></td></tr><tr><td>2.1.4*</td><td>Das Server-Zertifikat enthält Information zur Rückrufprüfung, d.h. einen „CRLDistributionPoint“ oder eine „AuthorityInfoAccess“ (bei der Verwendung eines qualifizierten Webseitenzertifikats bzw. Extended-Validation-Zertifikats automatisch erfüllt).Prüfanweisung (tls-check): Prüfung des Kriteriums in der Checklisten-AnsichtPrüfanweisung (ssllabs): Prüfung, dass das Feld „Revocation Information“ „CRL“ und/oder „OCSP“ enthält.</td><td></td><td></td></tr><tr><td>2.1.5*</td><td>Das Server-Zertifikat ist nicht gesperrt.Prüfanweisung (tls-check): Prüfung des Kriteriums in der Checklisten-AnsichtPrüfanweisung (ssllabs): Prüng, dass das Feld „Revocation Status“ die Information „not revoked“ enthält.</td><td></td><td></td></tr><tr><td>2.1.6</td><td>Das Server-Zertifikat enthält eine „KeyUsage“-Extension. Folgende Bits sind gesetzt:„digitalSignature“: JA„keyCertSign“: NEIN (bei Verwendung eines qualifizierten Webseitenzertifikats bzw. Extended-Validation-Zertifikats automatisch erfüllt)„cRLSign“: NEIN (bei Verwendung eines qualifizierten Webseitenzertifi-</td><td></td><td></td></tr></table>

<!-- page: 2 -->

<table><tr><td rowspan="2">Nr.</td><td rowspan="2">Zu prüfende Anforderungen</td><td colspan="2">Erfüllt</td></tr><tr><td>Ja</td><td>Nein</td></tr><tr><td></td><td>kats bzw. Extended-Validation-Zertifikats automatisch erfüllt)Prüfanweisung (tls-check): Prüfung des Kriteriums in der Checklisten-AnsichtPrüfanweisung (sonst): Prüfung des o.g. Sachverhaltes direkt im Zertifikat.</td><td></td><td></td></tr><tr><td>2.1.7</td><td>Das Server-Zertifikat enthält eine „Extended Key Usage“-Extension mit dem Eintrag „id-kp-serverAuth“. (Bei Verwendung eines qualifizierten Webseitenzertifikats bzw. Extended-Validation-Zertifikats automatisch erfüllt.)Prüfanweisung (tls-check): Prüfung des Kriteriums in der Checklisten-AnsichtPrüfanweisung (sonst): Prüfung des o.g. Sachverhaltes direkt im Zertifikat.</td><td></td><td></td></tr><tr><td>2.1.8*</td><td>Das Server-Zertifikat enthält alle (Sub-)Domain Namen, für die das Zertifikat genutzt wird.Prüfanweisung (tls-check): Prüfung des Kriteriums in der Checklisten-AnsichtPrüfanweisung (ssllabs): Prüfung, dass jeder (Sub-)Domain-Name für den das Zertifikat genutzt und im Rahmen von TLS ausgeliefert wird, im Feld „Alternativ Name“ enthalten ist.</td><td></td><td></td></tr></table>

<!-- page: 3 -->

## 2.2 Zertifikatskette

<table><tr><td rowspan="2">Nr.</td><td rowspan="2">Zu prüfende Anforderungen</td><td colspan="2">Erfüllt</td></tr><tr><td>Ja</td><td>Nein</td></tr><tr><td>2.2.1*</td><td>Alle Schlüssel der CA-Zertifikate der gesamten Zertifikatskette entsprechen den Anforderungen:• RSA-Schlüssel:○ Mindestens 30722Bitlänge• ECDSA-Schlüssel:○ Es wird eine der folgenden Kurven verwendet:▪ brainpoolP256r1▪ brainpoolP384r1▪ brainpoolP512r1▪ secp256r1▪ secp384r1▪ secp521r1Prüfanweisung (tls-check): Prüfung des Kriteriums in der Checklisten-AnsichtPrüfanweisung (ssllabs): Prüfung, dass die Schlüssel in „Certification Paths“ den o.g. Anforderungen entsprechen.</td><td></td><td></td></tr><tr><td>2.2.2*</td><td>Die Signaturalgorithmen aller untergeordneten CA-Zertifikate der Kette (d.h. CA-Zertifikate außer dem Root-Zertifikat) entsprechen den Anforderungen:Signaturalgorithmus○ RSA○ ECDSA○ Hashfunktion:○ SHA-256○ SHA-384○ SHA-512Prüfanweisung (tls-check): Prüfung des Kriteriums in der Checklisten-AnsichtPrüfanweisung (ssllabs): Prüfung, dass alle Signaturalgorithmen in „Certification Paths“ den o.g. Anforderungen entsprechen.</td><td></td><td></td></tr><tr><td>2.2.3</td><td>Alle CA-Zertifikate der Zertifikatskette enthalten keine Wildcards im „Subject“ oder „SubjectAltName“.Prüfanweisung (tls-check): Prüfung des Kriteriums in der Checklisten-AnsichtPrüfanweisung (sonst): Prüfung des o.g. Sachverhaltes direkt in den CA-Zertifikaten der Kette.</td><td></td><td></td></tr><tr><td>2.2.4*</td><td>Alle untergeordneten CA-Zertifikate der Zertifikatskette (d.h. CA-Zertifikate außer dem Root-Zertifikat) enthalten Information zur Rückrufprüfung („CRLDistributionPoint“ oder „AuthorityInfoAccess“). (Bei Verwendung von qualifizierten Webseitenzertifikaten bzw. Extended-Validation-Zertifikaten automatisch erfüllt.)Prüfanweisung (tls-check): Prüfung des Kriteriums in der Checklisten-Ansicht</td><td></td><td></td></tr></table>

2 Bis Ende 2023 sind 2048 Bit übergangsweise noch zulässig.

<!-- page: 4 -->

<table><tr><td rowspan="2">Nr.</td><td rowspan="2">Zu prüfende Anforderungen</td><td colspan="2">Erfüllt</td></tr><tr><td>Ja</td><td>Nein</td></tr><tr><td></td><td>Prüfanweisung (sonst): Prüfung des o.g. Sachverhaltes direkt allen untergeordneten CA-Zertifikaten der Kette.</td><td></td><td></td></tr><tr><td>2.2.5</td><td>Alle CA-Zertifikate enthalten eine als kritisch markierte „Basic Constraints“-Extension. (Bei Verwendung von qualifizierten Webseitenzertifikaten bzw. Extended-Validation-Zertifikaten automatisch erfüllt.)Prüfanweisung (tls-check): Prüfung des Kriteriums in der Checklisten-AnsichtPrüfanweisung (sonst): Prüfung des o.g. Sachverhaltes direkt in den CA-Zertifikaten der Kette.</td><td></td><td></td></tr><tr><td>2.2.6</td><td>Alle CA-Zertifikate enthalten eine als kritisch markierte „Key Usage“-Extension mit den gesetzten Bits „keyCertSign“ und „cRLSign“. (Bei Verwendung von qualifizierten Webseitenzertifikaten bzw. Extended-Validation-Zertifikaten automatisch erfüllt.)Prüfanweisung (tls-check): Prüfung des Kriteriums in der Checklisten-AnsichtPrüfanweisung (sonst): Prüfung des o.g. Sachverhaltes direkt in den CA-Zertifikaten der Kette.</td><td></td><td></td></tr></table>

<!-- page: 5 -->

2.3 TLS-Version und Cipher Suites

<table><tr><td rowspan="2">Nr.</td><td rowspan="2">Zu prüfende Anforderungen</td><td colspan="2">Erfüllt</td></tr><tr><td>Ja</td><td>Nein</td></tr><tr><td>2.3.1</td><td>Die verpflichtend zu unterstützenden TLS-Versionen werden unterstützt:• TLS 1.2: JAPrüfanweisung (tls-check): Prüfung des Kriteriums in der Checklisten-AnsichtPrüfanweisung (ssllabs): Prüfung, dass die verpflichtend zu unterstützenden TLS-Versionen im Eintrag „Protocols“ enthalten sind.</td><td></td><td></td></tr><tr><td>2.3.2*</td><td>Es werden nur erlaubte TLS-Versionen unterstützt:• TLS 1.3: JAP• TLS 1.2: JAP• TLS 1.1: NEIN• TLS 1.0: NEIN• SSL 3: NEIN• SSL 2: NEINPrüfanweisung (tls-check): Prüfung des Kriteriums in der Checklisten-Ansicht Prüfanweisung (ssllabs): Prüfung, dass nur erlaubte TLS-Versionen im Eintrag „Protocols“ enthalten sind.</td><td></td><td></td></tr><tr><td>2.3.3*</td><td>Die verpflichtend zu unterstützenden Cipher Suites für TLS 1.2 werden unterstützt.Prüfanweisung (tls-check): Prüfung des Kriteriums in der Checklisten-Ansicht Prüfanweisung (ssllabs): Prüfung, dass die verpflichtend zu unterstützenden Cipher Suites aus Kapitel 3 (s.u.) im Feld „Cipher Suites“ für TLS 1.2 gelistet sind.</td><td></td><td></td></tr><tr><td>2.3.4</td><td>Es werden nur erlaubte Cipher Suites für TLS 1.2 unterstützt.Prüfanweisung (tls-check): Prüfung des Kriteriums in der Checklisten-Ansicht Prüfanweisung (ssllabs): Prüfung, dass das Feld „Cipher Suites“ für TLS 1.2 keine Cipher Suites enthält, die nicht in Kapitel 3 gelistet sind.</td><td></td><td></td></tr><tr><td>2.3.5</td><td>Die Priorisierung der Cipher Suites für TLS 1.2 ist korrekt, d.h. Cipher Suites mit größerem Prioritätswert gemäß den Tabellen aus Kapitel 3 werden mit höherer Priorität eingesetzt.Prüfanweisung (tls-check): Prüfung des Kriteriums in der Checklisten-AnsichtPrüfanweisung (ssllabs): Prüfung, dass die Cipher Suites im Feld „Cipher Suites“ in „Server-preferred Order“ gelistet sind und dass die Reihenfolge den Prioritäten aus Kapitel 3 entspricht.</td><td></td><td></td></tr><tr><td>2.3.6</td><td>Es werden nur erlaubte Cipher Suites für TLS 1.3 unterstützt.Prüfanweisung (tls-check): Prüfung des Kriteriums in der Checklisten-AnsichtPrüfanweisung (ssllabs): Prüfung, dass das Feld „Cipher Suites“ für TLS 1.3 keine Cipher Suites enthält, die nicht in Kapitel 3 gelistet sind.</td><td></td><td></td></tr><tr><td>2.3.7</td><td>Es werden keine Cipher Suites für SSL2, SSL3, TLS 1.0 oder TLS 1.1 unterstützt.</td><td></td><td></td></tr></table>

<!-- page: 6 -->

<table><tr><td rowspan="2">Nr.</td><td rowspan="2">Zu prüfende Anforderungen</td><td colspan="2">Erfüllt</td></tr><tr><td>Ja</td><td>Nein</td></tr><tr><td></td><td>Prüfanweisung (tls-check): Prüfung des Kriteriums in der Checklisten-Ansicht Prüfanweisung (ssllabs): Prüfung, dass das Feld „Cipher Suites“ für SSL2, SSL3, TLS 1.0 oder TLS 1.1 keinerlei Cipher Suites enthält.</td><td></td><td></td></tr></table>

<!-- page: 7 -->

# 2.4 Algorithmen und Parameter des Handshakes

<table><tr><td rowspan="2">Nr.</td><td rowspan="2">Zu prüfende Anforderungen</td><td colspan="2">Erfüllt</td></tr><tr><td>Ja</td><td>Nein</td></tr><tr><td>2.4.1*</td><td>Die verwendeten ephemeren Parameter während des TLS-Handshakes bieten ausreichende Sicherheit:ECDHE-Cipher Suites:brainpoolP256r1brainpoolP384r1brainpoolP512r1secp256r1secp384r1secp521r1DHE-Cipher Suites:Mindestens 3072 BitPrüfanweisung (tls-check): Prüfung des Kriteriums in der Checklisten-AnsichtPrüfanweisung (ssllabs): Prüfung, dass die angezeigten Parameter zu DHE- bzw. ECDHE-Cipher Suites in Feld „Cipher Suites“ den o.g. Anforderungen entsprechen.</td><td></td><td></td></tr><tr><td>2.4.2*</td><td>Für die Erstellung und Verifikation von Signaturen während des TLS-Handshakes werden folgende Algorithmen verwendet:Signaturalgorithmus:RSAECDSAHashfunktion:SHA-256SHA-384SHA-512Prüfanweisung (tls-check): Prüfung des Kriteriums in der Checklisten-AnsichtPrüfanweisung (sonst): Prüfung der Konfigurationseinstellungen der TLS-Bibliothek.</td><td></td><td></td></tr></table>

<!-- page: 8 -->

2.5 Vorgaben zu weiteren Protokoll-Details

<table><tr><td rowspan="2">Nr.</td><td rowspan="2">Zu prüfende Anforderungen</td><td colspan="2">Erfüllt</td></tr><tr><td>Ja</td><td>Nein</td></tr><tr><td>2.5.1</td><td>Client-initierte Session Renegotiation wird nicht unterstützt.Prüfanweisung (tls-check): Prüfung des Kriteriums in der Checklisten-AnsichtPrüfanweisung (ssllabs):Prüfung, dass „Secure Client-initiated Renegotiation“ und „Insecure Client-initiated Renegotiation“ auf „No“ stehen.</td><td></td><td></td></tr><tr><td>2.5.2</td><td>TLS-Kompression wird nicht unterstützt.Prüfanweisung (tls-check): Prüfung des Kriteriums in der Checklisten-AnsichtPrüfanweisung (\( sllabs \)): Prüfung, dass der Eintrag „SSL/TLS compression“ auf „No“ steht.</td><td></td><td></td></tr><tr><td>2.5.3</td><td>Die Heartbeat-Extension wird nicht unterstützt.Prüfanweisung (\( tls-check \)): Prüfung des Kriteriums in der Checklisten-AnsichtPrüfanweisung (\( sllabs \)): Prüfung, dass der Eintrags „Heartbeat“ auf „No“ steht.</td><td></td><td></td></tr><tr><td>2.5.4</td><td>Die „truncated_hmac“-Extension wird nicht unterstützt.Prüfanweisung (\( tls-check \)): Prüfung des Kriteriums in der Checklisten-AnsichtPrüfanweisung (\( sonst \)): Prüfung der Konfigurationseinstellungen der TLS-Bibliothek.</td><td></td><td></td></tr></table>

<!-- page: 9 -->

## 2.6 Weitere Empfehlungen (nicht verpflichtend)

<table><tr><td rowspan="2">Nr.</td><td rowspan="2">Zu prüfende Anforderungen</td><td colspan="2">Erfüllt</td></tr><tr><td>Ja</td><td>Nein</td></tr><tr><td>2.6.1</td><td>Es werden nur Cipher Suites mit „Perfect Forward Secrecy“ unterstützt (nur Cipher Suites, die mit „TLS_ECDHE“ oder „TLS_DHE“ beginnen) (EMPFOHLEN).Prüfanweisung (tls-check): Prüfung des Kriteriums in der Checklisten-AnsichtPrüfanweisung (ssllabs): Prüfung, dass im Feld „Cipher Suites“ nur Cipher Suites enthalten sind, die den o.g. Anforderungen entsprechen.</td><td></td><td></td></tr><tr><td>2.6.2</td><td>Die „Encrypt-then-MAC“-Extension wird unterstützt (EMPFOHLEN).Prüfanweisung (tls-check): Prüfung des Kriteriums in der Checklisten-AnsichtPrüfanweisung (sonst): Prüfung der Konfigurationseinstellungen der TLS-Bibliothek</td><td></td><td></td></tr><tr><td>2.6.3</td><td>OCSP-Stapling wird unterstützt (EMPFOHLEN).Prüfanweisung (tls-check): Prüfung des Kriteriums in der Checklisten-Ansicht Prüfanweisung (ssllabs): Prüfung, dass der Eintrag „OCSP stapling“ auf „Yes“ steht.</td><td></td><td></td></tr><tr><td>2.6.4</td><td>Die „Extended-Master-Secret-Extension“ wird unterstützt (EMPFOHLEN).Prüfanweisung (tls-check): Prüfung des Kriteriums in der Checklisten-AnsichtPrüfanweisung (sonst): Prüfung der Konfigurationseinstellungen der TLS-Bibliothek</td><td></td><td></td></tr><tr><td>2.6.5</td><td>Das Server-Zertifikat ist ein qualifiziertes Webseiten-Zertifikat gemäß eIDAS-VO oder ein Extended-Validation-Zertifikat (EMPFOHLEN).Prüfanweisung (tls-check): Prüfung des Kriteriums in der Checklisten-AnsichtPrüfanweisung (ssllabs): Prüfung, dass der Eintrag „Extended Validation“ „Yes“ enthält.</td><td></td><td></td></tr></table>

<!-- page: 10 -->

## 3 Cipher Suites

## 3.1 Cipher Suites für TLS 1.2

<table><tr><td>Cipher Suites</td><td>Unterstützung</td><td>Priorität3</td></tr><tr><td colspan="3">Server mit EC-Public Key</td></tr><tr><td>TLS_ECDHE_ECDSA_WITH_AES_128_CBC_SHA256</td><td>MUSS</td><td>2</td></tr><tr><td>TLS_ECDHE_ECDSA_WITH_AES_128_GCM_SHA256</td><td>MUSS</td><td>2</td></tr><tr><td>TLS_ECDHE_ECDSA_WITH_AES_256_CBC_SHA384</td><td>EMPFOHLEN</td><td>2</td></tr><tr><td>TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384</td><td>EMPFOHLEN</td><td>2</td></tr><tr><td>TLS_ECDHE_ECDSA_WITH_AES_128_CCM</td><td>EMPFOHLEN</td><td>2</td></tr><tr><td>TLS_ECDHE_ECDSA_WITH_AES_256_CCM</td><td>EMPFOHLEN</td><td>2</td></tr><tr><td colspan="3">Server mit RSA-Public Key</td></tr><tr><td>TLS_ECDHE_RSA_WITH_AES_128_CBC_SHA256</td><td>MUSS</td><td>2</td></tr><tr><td>TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256</td><td>MUSS</td><td>2</td></tr><tr><td>TLS_ECDHE_RSA_WITH_AES_256_CBC_SHA384</td><td>EMPFOHLEN</td><td>2</td></tr><tr><td>TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384</td><td>EMPFOHLEN</td><td>2</td></tr><tr><td>TLS_DHE_RSA_WITH_AES_128_CBC_SHA256</td><td>OPTIONAL</td><td>1</td></tr><tr><td>TLS_DHE_RSA_WITH_AES_256_CBC_SHA256</td><td>OPTIONAL</td><td>1</td></tr><tr><td>TLS_DHE_RSA_WITH_AES_128_GCM_SHA256</td><td>OPTIONAL</td><td>1</td></tr><tr><td>TLS_DHE_RSA_WITH_AES_256_GCM_SHA384</td><td>OPTIONAL</td><td>1</td></tr><tr><td>TLS_DHE_RSA_WITH_AES_128_CCM</td><td>OPTIONAL</td><td>1</td></tr><tr><td>TLS_DHE_RSA_WITH_AES_256_CCM</td><td>OPTIONAL</td><td>1</td></tr><tr><td colspan="3">Weitere Hinweise\( ^{4} \)</td></tr></table>

3 Ein größerer Prioritätswert impliziert eine höhere Priorität.

4 Sofern mit TLS keine personenbezogenen Daten verarbeitet werden, ist prinzipiell auch möglich, zusätzlich Cipher Suites der Form TLS_ECDH_ECDSA*, TLS_DH_DSS_*, TLS_DH_RSA_* oder TLS_DH_RSA* zu unterstützen. Dies wird aber nicht empfohlen. Im Falle der Unterstützung sind diese Cipher Suites mit geringster Priorität zu verwenden, da sie keine Perfect Forward Secrecy bieten. Zudem sollten hierfür separate Schlüsselpaare und Zertifikate verwendet werden.

<!-- page: 11 -->

# 3.2 Cipher Suites für TLS 1.3

<table><tr><td>Cipher Suites</td><td>Unterstützung</td><td>Priorität3</td></tr><tr><td>TLS_AES_128_GCM_SHA256</td><td>EMPFOHLEN</td><td>1</td></tr><tr><td>TLS_AES_256_GCM_SHA384</td><td>EMPFOHLEN</td><td>1</td></tr><tr><td>TLS_AES_128_CCM_SHA256</td><td>EMPFOHLEN</td><td>1</td></tr></table>
