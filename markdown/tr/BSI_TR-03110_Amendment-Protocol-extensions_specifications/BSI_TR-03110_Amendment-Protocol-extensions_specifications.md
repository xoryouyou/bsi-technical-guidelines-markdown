---
source: "tr/BSI_TR-03110_Amendment-Protocol-extensions_specifications.pdf"
doc: "BSI_TR-03110_Amendment-Protocol-extensions_specifications"
pages: 7
sha256: "a249597925bc677d31695004cbe67b798f5c414dea167323601f7a2d21fec611"
converter: "baidu/Unlimited-OCR-2 (transformers 4.57.1, revision 5632329a32e1)"
figures: 2
converted: 2026-12-06
---

## Inhaltsverzeichnis

- [1.1 Terminology](#1-1-terminology)
- [2.1 Mobile Document Type](#2-1-mobile-document-type)
- [2.2 Mobile eID Security Mechanism](#2-2-mobile-eid-security-mechanism)

<!-- page: 0 -->

# Technical Guideline TR-03110

Amendment: Protocol extensions and specifications for Smart-eID

Version 1.0

14.10.2021

![Figure](images/image_000000_a1ec2ef6aef99a4d.png)

<!-- page: 1 -->

Document history

<table><tr><td>Version</td><td>Date</td><td>Description</td></tr><tr><td>1.0</td><td>14.10.2021</td><td>Initial Version</td></tr></table>

Federal Office for Information Security

Post Box 20 03 63

D-53133 Bonn

Phone: +49 22899 9582-0

E-Mail: ExtendedAccessControl@bsi.bund.de

Internet: https://www.bsi.bund.de

© Federal Office for Information Security 2021

<!-- page: 2 -->

# Contents

Document history....2

1 Introduction....5

1.1 Terminology....5

2 Document Type....6

2.1 Mobile Document Type....6

2.2 Mobile eID Security Mechanism....6

Bibliography....7

# Tables

Table 1: Key words....5

<!-- page: 3 -->

![Figure](images/image_000001_72dffe005d7f7f71.png)

<!-- page: 4 -->

# 1 Introduction

This Amendment to the Technical Guideline TR-03110 specifies the electronic security mechanisms for the mobile ID (Smart-eID). In addition to the DocumentType of the mobile ID, the MobileEIDTypeInfo is defined, which describes the underlying realization of the mobile ID enabling eID-Client and eID-Server to distinguish between the different types.

## 1.1 Terminology

The key words "MUST", "MUST NOT", "REQUIRED", "SHALL", "SHALL NOT", "SHOULD", "SHOULD NOT", "RECOMMENDED", "MAY", and "OPTIONAL" in this document are to be interpreted as described in RFC 2119 [1]. The key word "CONDITIONAL" is to be interpreted as follows:

CONDITIONAL: The usage of an item is dependent on the usage of other items. It is therefore further qualified under which conditions the item is REQUIRED or RECOMMENDED.

When used in tables (profiles), the key words are abbreviated as shown in Table 1.

<table><tr><td colspan="2">Key word</td><td>Abbrev.</td></tr><tr><td>MUST / SHALL</td><td>REQUIRED</td><td>m</td></tr><tr><td>MUST NOT / SHALL NOT</td><td>-</td><td>x</td></tr><tr><td>SHOULD</td><td>RECOMMENDED</td><td>r</td></tr><tr><td>MAY</td><td>OPTIONAL</td><td>o</td></tr><tr><td>-</td><td>CONDITIONAL</td><td>c</td></tr></table>

Table 1: Key words

<!-- page: 5 -->

# 2 Document Type

## 2.1 Mobile Document Type

The document type of any mobile electronic identity is defined in TR-03127 [2] and MUST be:

Document type: "OA"

The document type must be encoded in data group 1 (DG1) of the eID application.

The Security Objects of the file CardSecurity SHALL be signed by a dedicated Document Signer, which is exclusively allowed to issue mobile electronic identities. The DocumentType extension of that Document Signer MUST indicate the document type for mobile electronic identities and MUST NOT indicate any other document type.

## 2.2 Mobile eID Security Mechanism

Any mobile electronic identity MUST provide evidence on the underlying security mechanism used. Therefore SecurityInfos of EF.CardAccess and EF.CardSecurity MUST contain the following entry:

- Exactly one MobileEIDTypeInfo MUST be present.

MobileEIDTypeInfo: This data structure provides info on the security mechanism used by the mobile electronic identity (eID Type) as defined in section 4 of TR-03159 [3] and MUST be set accordingly.

id-eIDType OBJECT IDENTIFIER ::= {
    bsi-de applications(3) eID(2) 3
}
id-cardEIDType OBJECT IDENTIFIER ::= {
    id-eIDType 1
}
id-mobileEIDType OBJECT IDENTIFIER ::= {
    id-eIDType 2
}
id-mobileEIDType-SECertified OBJECT IDENTIFIER ::= {id-mobileEIDType 1}
id-mobileEIDType-SEEndorsed OBJECT IDENTIFIER ::= {id-mobileEIDType 2}
id-mobileEIDType-HWKeyStore OBJECT IDENTIFIER ::= {id-mobileEIDType 3}
MobileEIDTypeInfo ::= SEQUENCE {
    protocol OBJECT IDENTIFIER (
    id-mobileEIDType-SECertified |
    id-mobileEIDType-SEEndorsed |
    id-mobileEIDType-HWKeyStore)
    version INTEGER, -- SHOULD be 1
}

<!-- page: 6 -->

# Bibliography

[1] S. Bradner. RFC 2119, Key words for use in RFCs to indicate requirement levels, 1997

[2] BSI: Technische Richtline TR-03127, eID-Dokumente basierend auf Extended Access Control

[3] BSI: Technische Richtlinie TR-03159, Mobile Identities
