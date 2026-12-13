---
source: "tr/BSI_TR-03110_Part-4_V2-2.pdf"
doc: "BSI_TR-03110_Part-4_V2-2"
pages: 19
sha256: "a46ba1a1aa263edae7120bf9dda712a5742bceac62d4e547e79e6b53b16a7167"
converter: "baidu/Unlimited-OCR-2 (transformers 4.57.1, revision 5632329a32e1)"
figures: 1
converted: 2026-12-06
---

## Inhaltsverzeichnis

- [Advanced Security Mechanisms for Machine Readable Travel Documents and eIDAS Token –](#advanced-security-mechanisms-for-machine-readable-travel-documents-and-eidas-token)
- [Contents](#contents)
- [List of Figures](#list-of-figures)
- [List of Tables](#list-of-tables)
- [1.1 Requirements for eIDAS tokens and Terminals](#1-1-requirements-for-eidas-tokens-and-terminals)
- [1.2 Terminology](#1-2-terminology)
- [2.1 ePassport Application](#2-1-epassport-application)
- [2.2 eID Application](#2-2-eid-application)
- [2.2.3 Data Groups and Generic Attributes](#2-2-3-data-groups-and-generic-attributes)
- [2.2.3.2 Authorization](#2-2-3-2-authorization)
- [2.2.4 Attribute Requests and Specific Attributes](#2-2-4-attribute-requests-and-specific-attributes)
- [2.2.5 EID Application Info](#2-2-5-eid-application-info)
- [2.2.6 Certificate Description Extension](#2-2-6-certificate-description-extension)
- [2.2.6.3 PDF Format](#2-2-6-3-pdf-format)
- [2.2.7 Protocol support](#2-2-7-protocol-support)
- [3.1 European Passport](#3-1-european-passport)
- [3.2 Identity Card with Protected MRTD Application](#3-2-identity-card-with-protected-mrtd-application)
- [3.2.2 Authentication Procedure](#3-2-2-authentication-procedure)
- [3.2.3 Applications](#3-2-3-applications)
- [3.2.4 Protocols](#3-2-4-protocols)
- [3.3.1 Passwords](#3-3-1-passwords)
- [3.3.2 Authentication Procedure](#3-3-2-authentication-procedure)
- [3.3.3 Applications](#3-3-3-applications)
- [3.3.4 Protocols](#3-3-4-protocols)

<!-- page: 0 -->

# Technical Guideline TR-03110

## Advanced Security Mechanisms for Machine Readable Travel Documents and eIDAS Token –

Part 4: Applications and Document Profiles

Version 2.21

21. December 2016

![Figure](images/image_000000_30f4bff4f1cb56c2.png)

<!-- page: 1 -->

History

<table><tr><td>Version</td><td>Date</td><td>Comment</td></tr><tr><td>1.00</td><td>2006-02-08</td><td>Initial public version.</td></tr><tr><td>1.01</td><td>2006-11-02</td><td>Minor corrections and clarifications.</td></tr><tr><td>1.10</td><td>2007-08-20</td><td>Revised version.</td></tr><tr><td>1.11</td><td>2008-02-21</td><td>Minor corrections and clarifications.</td></tr><tr><td>2.00</td><td>2008-10-27</td><td>Enhanced version.</td></tr><tr><td>2.01</td><td>2009-05-05</td><td>Minor corrections and clarifications. Additional Mapping for PACE.</td></tr><tr><td>2.02</td><td>2009-11-09</td><td>Adjustments to PACE required due to international standardization.</td></tr><tr><td>2.03</td><td>2010-03-24</td><td>Clarification on the definition of a session. Standardization of domain parameters. Introduction of a secondary security object.</td></tr><tr><td>2.04</td><td>2010-09-15</td><td>Clarifications on certificate extensions. Improved handling of chip-specific keys for privileged terminals.</td></tr><tr><td>2.05</td><td>2010-10-14</td><td>Clarifications on RFU-bits, “Read access to eID” deprecated</td></tr><tr><td>2.10</td><td>2012-03-20</td><td>Split into three parts</td></tr><tr><td>2.20</td><td>2015-02-03</td><td>Enhanced version with additional mechanisms. Split into four parts.</td></tr><tr><td>2.21</td><td>2016-12-21</td><td>Clarifications, minor corrections and optimizations. Simplification of authorization handling.</td></tr></table>

Federal Office for Information Security

Post Box 20 03 63

D-53133 Bonn

Phone: +49 22899 9582-0

E-Mail: ExtendedAccessControl@bsi.bund.de

Internet: https://www.bsi.bund.de

© Federal Office for Information Security 2016

<!-- page: 2 -->

## Contents

1 Introduction......4

1.1 Requirements for eIDAS tokens and Terminals....4

1.2 Terminology....4

2 Applications and Terminals....5

2.1 ePassport Application....5

2.2 eID Application....6

2.3 eSign Application....15

3 Document Profiles....16

3.1 European Passport....16

3.2 Identity Card with Protected MRTD Application....16

3.3 Identity Card with optional EU-compliant MRTD Application....17

## List of Figures

## List of Tables

Table 1: Key words....4

Table 2: Authorization of Inspection Systems....6

Table 3: Data Groups of the eID Application....8

Table 4: Authorization of Authentication Terminals....10

Table 5: Authorization for eIDAccess....11

Table 6: Authorization for Special Functions....11

Table 7: Authorization for Specific Attributes....13

<!-- page: 3 -->

# 1 Introduction

This Part of the Technical Guideline specifies profiles of applications and profiles of documents and eIDAS tokens for electronic identification, authentication and trust services.

## 1.1 Requirements for eIDAS tokens and Terminals

This Technical Guideline specifies requirements for implementations of eIDAS tokens and terminals. While eIDAS tokens must comply with those requirements according to the terminology described in Section 1.2, requirements for terminals are to be interpreted as guidance, i.e. interoperability of eIDAS token and terminal are only guaranteed if the terminal complies with those requirements, otherwise the interaction with the eIDAS token will either fail or the behavior of the eIDAS token is undefined. In general, the eIDAS token need not enforce requirements related to terminals unless the security of the eIDAS token is directly affected.

## 1.2 Terminology

The key words "MUST", "MUST NOT", "REQUIRED", "SHALL", "SHALL NOT", "SHOULD", "SHOULD NOT", "RECOMMENDED", "MAY", and "OPTIONAL" in this document are to be interpreted as described in RFC 2119 [1]. The key word "CONDITIONAL" is to be interpreted as follows:

CONDITIONAL: The usage of an item is dependent on the usage of other items. It is therefore further qualified under which conditions the item is REQUIRED or RECOMMENDED.

When used in tables (profiles), the key words are abbreviated as shown in Table 1.

<table><tr><td colspan="2">Key word</td><td>Abbrev.</td></tr><tr><td>MUST / SHALL</td><td>REQUIRED</td><td>m</td></tr><tr><td>MUST NOT / SHALL NOT</td><td>-</td><td>x</td></tr><tr><td>SHOULD</td><td>RECOMMENDED</td><td>r</td></tr><tr><td>MAY</td><td>OPTIONAL</td><td>o</td></tr><tr><td>-</td><td>CONDITIONAL</td><td>c</td></tr></table>

Table 1: Key words

<!-- page: 4 -->

# 2 Applications and Terminals

This specification supports three applications: ePassport, eID and eSign Application.

The following object identifier SHALL be used to identify the roles and authorization levels of different terminal types:

id-roles OBJECT IDENTIFIER ::= {
    bsi-de applications(3) mrtd(1) 2
}

Note: Access rights may be declared as reserved for future use (RFU). Those access rights may be assigned in later versions of this Technical Guideline. As a consequence eIDAS tokens already issued may have to import certificates with an unexpected certificate holder authorization or unexpected authorization extensions. Due to the calculation of access rights, described in Part 3, the effective authorization will always be restricted to the access rights known by the eIDAS token at the time of personalization.

## 2.1 ePassport Application

The ePassport Application is described in Part 1 of this Technical Guideline. The issuer of a MRTD (or eIDAS token with ePassport Application) implemented according to this Part of this Technical Guideline MAY define access conditions different from those mandated by Part 1.

### 2.1.1 Application Identifier

See ICAO Doc 9303 [2].

### 2.1.2 Authentication

Access to the ePassport application MUST be restricted to inspection systems, it is RECOMMENDED to require the terminal to be authenticated as extended inspection system by the General Authentication Procedure.

### 2.1.3 Data Groups and Access Conditions

#### 2.1.3.1 Data Structures

See ICAO Doc 9303 [2] and Part 1 of this Technical Guideline.

#### 2.1.3.2 Authorization

The following Object Identifier SHALL be used for inspection systems:

id-IS OBJECT IDENTIFIER ::= {id-roles 1}

<!-- page: 5 -->

The relative authorization of the certificate holder is encoded in one byte which is to be interpreted as binary bit map as shown in Table 2. In more detail, this bit map contains a role and access rights. Both are relative to the authorization of all previous certificates in the chain.

<table><tr><td>7</td><td>6</td><td>5</td><td>4</td><td>3</td><td>2</td><td>1</td><td>0</td><td>Description</td></tr><tr><td>x</td><td>x</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>Role</td></tr><tr><td>1</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>CVCA</td></tr><tr><td>1</td><td>0</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>DV (official domestic)</td></tr><tr><td>0</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>DV (official foreign)</td></tr><tr><td>0</td><td>0</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>Inspection System</td></tr><tr><td>-</td><td>-</td><td>x</td><td>x</td><td>x</td><td>x</td><td>x</td><td>x</td><td>Access Rights</td></tr><tr><td>-</td><td>-</td><td>x</td><td>x</td><td>x</td><td>x</td><td>-</td><td>-</td><td>RFU</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>Read access to ePassport application: DG 4 (Iris)</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>Read access to ePassport application: DG 3 (Fingerprint)</td></tr></table>

Table 2: Authorization of Inspection Systems

An authenticated inspection system

- SHALL always have read access to less-sensitive data groups (e.g. DG1, DG2, DG14) of the ePassport application

• SHOULD also have read access to all data groups of the eID application.

If ICAO compliance is not required, the eIDAS token SHOULD restrict access even to less-sensitive data to terminals authenticated as extended inspection systems via Extended Access Control.

## 2.2 eID Application

This section specifies the eID application, which is an application for electronic identification. The eID application contains data groups with personal data of the eIDAS token holder. Furthermore, the eID application MAY contain an Attribute capability comprising Specific or Generic Attributes.

### 2.2.1 Application Identifier

The eID application SHALL be identified by the standard application identifier 0xE80704007F00070302 that is based on the following object identifier:

id-eID OBJECT IDENTIFIER ::= { bsi-de applications(3) 2 }

### 2.2.2 Authentication

The eID application requires the terminal to be authenticated as follows:

- To write to the eID application, the eIDAS token SHALL require the terminal to be authenticated as Authentication Terminal with authorization to write to the respective data groups of the eID application.

- To read from data groups of the eID application, the eIDAS token SHALL require the terminal to be authenticated as

<!-- page: 6 -->

- Authentication Terminal with authorization to read from the respective data groups of the eID application or as

- Inspection System, which implies authorization to read all data groups of the eID application.

- To read or write Specific Attributes or Attribute Requests to the eID application, the eIDAS token SHALL require the terminal to be authenticated as

- Attribute Terminal with the corresponding authorization.

To authenticate a terminal as Authentication Terminal, Attribute Terminal or Inspection System, the General Authentication Procedure (cf. Part 2) MUST be used.

## 2.2.3 Data Groups and Generic Attributes

The eID application consists of 22 data groups (DG1 - DG22) containing personal data. The presence of each data group is OPTIONAL at the discretion of the issuer of the eIDAS token. An overview on the data groups is given in Table 3.

Additionally, the eID application MAY contain the capability to store additional Generic Attributes. Within the eID application, Global Generic Attributes and Local Generic Attributes are distinguished.

Global Generic Attributes are registered by a central registration authority that is responsible for the coordination and decision of the allocation and specification of Global Generic Attributes and for the publication of this information.

If Global Generic Attributes are supported, they MUST be stored in data groups with file IDs (short file IDs) in the range of 0x0117 (0x17) to 0x011E(0x1E) and 0x011E to 0x01FF, starting from 0x0117 (0x17) with the first Generic Attribute allocated by the registration authority.

Local Generic Attributes do not require interoperability among different eIDAS Token issuers. These Attributes SHALL be stored in data groups with file IDs in the range of 0x0301 to 0x03FF. Administration of local Generic Attributes is out of scope of this Technical Guideline.

<!-- page: 7 -->

<table><tr><td>DG</td><td>Content</td><td>FID</td><td>SFID</td><td>ASN.1 type</td><td>R/W</td><td>Access</td></tr><tr><td>DG1</td><td>Document Type</td><td>0x0101</td><td>0x01</td><td>DocumentType</td><td>R</td><td>PACE + TA + CA</td></tr><tr><td>DG2</td><td>Issuing State, Region and Municipality</td><td>0x0102</td><td>0x02</td><td>IssuingEntity</td><td>R</td><td>PACE + TA + CA</td></tr><tr><td>DG3</td><td>Date of Expiry</td><td>0x0103</td><td>0x03</td><td>Date</td><td>R</td><td>PACE + TA + CA</td></tr><tr><td>DG4</td><td>Given Names</td><td>0x0104</td><td>0x04</td><td>GivenNames</td><td>R</td><td>PACE + TA + CA</td></tr><tr><td>DG5</td><td>Family Names</td><td>0x0105</td><td>0x05</td><td>FamilyNames</td><td>R</td><td>PACE + TA + CA</td></tr><tr><td>DG6</td><td>Nom de Plume</td><td>0x0106</td><td>0x06</td><td>NomDePlume</td><td>R</td><td>PACE + TA + CA</td></tr><tr><td>DG7</td><td>Academic Title</td><td>0x0107</td><td>0x07</td><td>AcademicTitle</td><td>R</td><td>PACE + TA + CA</td></tr><tr><td>DG8</td><td>Date of Birth</td><td>0x0108</td><td>0x08</td><td>DateOfBirth</td><td>R</td><td>PACE + TA + CA</td></tr><tr><td>DG9</td><td>Place of Birth</td><td>0x0109</td><td>0x09</td><td>PlaceOfBirth</td><td>R</td><td>PACE + TA + CA</td></tr><tr><td>DG10</td><td>Nationality</td><td>0x010A</td><td>0x0A</td><td>Nationality</td><td>R</td><td>PACE + TA + CA</td></tr><tr><td>DG11</td><td>Sex</td><td>0x010B</td><td>0x0B</td><td>Sex</td><td>R</td><td>PACE + TA + CA</td></tr><tr><td>DG12</td><td>Optional Data</td><td>0x010C</td><td>0x0C</td><td>OptionalDataR</td><td>R</td><td>PACE + TA + CA</td></tr><tr><td>DG13</td><td>Birth Name</td><td>0x010D</td><td>0x0D</td><td>BirthName</td><td>R</td><td>PACE + TA + CA</td></tr><tr><td>DG14</td><td>Written Signature</td><td>0x010E</td><td>0x0E</td><td>WrittenSignature</td><td>R</td><td>PACE + TA + CA</td></tr><tr><td>DG15</td><td>Date of Issuance</td><td>0x010F</td><td>0x0F</td><td>Date</td><td>R</td><td>PACE + TA + CA</td></tr><tr><td>DG16</td><td>--</td><td>0x0110</td><td>0x10</td><td>RFU</td><td>R</td><td>PACE + TA + CA</td></tr><tr><td>DG17</td><td>Normal Place of Residence (multiple)</td><td>0x0111</td><td>0x11</td><td>PlaceOfResidence</td><td>R/W</td><td>PACE + TA + CA</td></tr><tr><td>DG18</td><td>Municipality ID</td><td>0x0112</td><td>0x12</td><td>MunicipalityID</td><td>R/W</td><td>PACE + TA + CA</td></tr><tr><td>DG19</td><td>Residence Permit I</td><td>0x0113</td><td>0x13</td><td>ResidencePermitI</td><td>R/W</td><td>PACE + TA + CA</td></tr><tr><td>DG20</td><td>Residence Permit II</td><td>0x0114</td><td>0x14</td><td>ResidencePermitII</td><td>R/W</td><td>PACE + TA + CA</td></tr><tr><td>DG21</td><td>Phone Number</td><td>0x0115</td><td>0x15</td><td>PhoneNumber</td><td>R/W</td><td>PACE + TA + CA</td></tr><tr><td>DG22</td><td>Email Address</td><td>0x0116</td><td>0x16</td><td>EMailAddresse</td><td>R/W</td><td>PACE + TA + CA</td></tr></table>

Table 3: Data Groups of the eID Application

# 2.2.3.1 Data Structures

Each elementary file contains an ASN.1-structure as defined below. The data is encoded according to the Distinguished Encoding Rules (DER) as specified in [3].

DocumentType ::= [APPLICATION 1] ICAOString (SIZE (2))
IssuingEntity ::= [APPLICATION 2] CHOICE {
    issuingState    ICAOCountry
    issuingPlace    Place
}
DateOfExpiry ::= [APPLICATION 3] Date
GivenNames ::= [APPLICATION 4] UTF8String
FamilyNames ::= [APPLICATION 5] UTF8String
NomDePlume ::= [APPLICATION 6] UTF8String

<!-- page: 8 -->

AcademicTitle ::= [APPLICATION 7] UTF8String
DateOfBirth ::= [APPLICATION 8] Date
PlaceOfBirth ::= [APPLICATION 9] GeneralPlace
Nationality ::= [APPLICATION 10] ICAOCountry
Sex ::= [APPLICATION 11] ICAOSex
OptionalDataR ::= [APPLICATION 12] SET OF OptionalData
BirthName ::= [APPLICATION 13] UTF8String
WrittenSignature ::= [APPLICATION 14] OCTET STRING -- JPEG-2000 [4]
DateOfIssuance ::= [APPLICATION 15] Date
PlaceOfResidence ::= [APPLICATION 17] CHOICE {
    residence GeneralPlace
    multResidence SET OF GeneralPlace
    }
MunicipalityID ::= [APPLICATION 18] OCTET STRING
ResidencePermitI ::= [APPLICATION 19] Text
ResidencePermitII ::= [APPLICATION 20] Text
PhoneNumber ::= [APPLICATION 21] PrintableString
-- telephone URI according to [5] containing a global-number
EmailAddress ::= [APPLICATION 22] IA5String
ICAOString ::= PrintableString (FROM ("A"."Z" | " "))
ICAOCountry ::= ICAOString (SIZE (1|3)) -- ICAO country code
ICAOSex ::= PrintableString (FROM ("M"|"F"|" "))
Date ::= NumericString (SIZE (8)) -- YYYYMMDD
Place ::= SEQUENCE {
street [10] UTF8String OPTIONAL,
city [11] UTF8String,
state [12] UTF8String OPTIONAL, -- can also be used to denote region
country [13] ICAOCountry,
zipcode [14] PrintableString OPTIONAL
}
GeneralPlace ::= CHOICE {
structuredPlace Place
freetextPlace [1] UTF8String
noPlaceInfo [2] UTF8String
}
Text ::= CHOICE {
uncompressed [1] UTF8String
compressed [2] OCTET STRING
-- contains a DEFLATE-compressed UTF8String (cf. [6] for details on
-- the compression algorithm)
}
OptionalData ::= SEQUENCE {
type OBJECT IDENTIFIER,
data ANY DEFINED BY type OPTIONAL
}

## 2.2.3.2 Authorization

The following Object Identifier SHALL be used for Authentication Terminals:

id-AT OBJECT IDENTIFIER ::= {id-roles 2}

<!-- page: 9 -->

The relative authorization of the certificate holder is encoded in five bytes which are to be interpreted as binary bit map as shown in Table 4. In more detail, this bit map contains a role and access rights. Both are relative to the authorization of all previous certificates in the chain.

<table><tr><td>39</td><td>38</td><td>37</td><td>...</td><td>32</td><td>31</td><td>30</td><td>29</td><td>...</td><td>8</td><td>7</td><td>6</td><td>5</td><td>4</td><td>3</td><td>2</td><td>1</td><td>0</td><td>Description</td></tr><tr><td>X</td><td>X</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td colspan="2">-</td><td>-</td><td>-</td><td>Role</td></tr><tr><td>1</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>1</td><td>0</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td colspan="2">-</td><td>-</td><td>CVC</td></tr><tr><td>0</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>0</td><td>0</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td colspan="2">-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>X</td><td>X</td><td>X</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td colspan="2">- -</td><td>-</td></tr><tr><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td colspan="2">-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>...</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td colspan="3">...</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td colspan="2">-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>X</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td colspan="2">-</td><td>- -</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>X</td><td>X</td><td>X</td><td>-</td><td>-</td><td>-</td><td>-</td><td colspan="2">-</td><td>- -</td></tr><tr><td>-</td><td>-</td><td>- -</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td colspan="2">-</td><td>- -</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>...</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td colspan="2">-</td><td>...</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td colspan="2">-</td><td>- -</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>x</td><td>x</td><td>x</td><td>x</td><td>x</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>Install Qualified Certificate</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>Install Certificate</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td colspan="2">-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>PIN Management</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td rowspan="2" colspan="2">-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>CAN allowed</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>Privileged Terminal</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td></td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>Restricted Identification</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td></td><td>-1</td><td>-</td><td>1</td><td>-</td><td>Municipality ID Verification</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td></td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>Age Verification</td></tr></table>

Table 4: Authorization of Authentication Terminals

The following Authorization Extensions MAY additionally be used to encode authorizations for features of the eID application.

To denote the Authorization Extension for eID access, the following Object Identifier SHALL be used:

id-eIDAccess OBJECT IDENTIFIER ::= {id-AT 1}

<!-- page: 10 -->

The relative authorization of the certificate holder is encoded in an evolving binary bit map as defined in Table 5 $ ^{1} $ .

Evolution of this extension, i.e. adding authorization bits for new data groups, will follow the following encoding rules (Include to PSC DGx; Write/Erase DGx; Compare DGx; Read DGx).

<table><tr><td>47</td><td>46</td><td>45</td><td>44</td><td>43</td><td>...</td><td>22</td><td>21</td><td>...</td><td>0</td><td>Description</td></tr><tr><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>RFU (Include DG23 to PSC)</td></tr><tr><td>-</td><td>1</td><td>-</td><td></td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>RFU (Write/Erase DG23)</td></tr><tr><td>-</td><td>-</td><td>1</td><td>-</td><td></td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>RFU (Compare DG23)</td></tr><tr><td>-</td><td>-</td><td>-</td><td>1</td><td></td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>RFU (Read DG23)</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td></td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>Include DG22 to PSC</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td></td><td>-</td><td>...</td><td>-</td><td>-</td><td>-</td><td>...</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td></td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>Include DG1 to PSC</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td></td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>Compare DG22</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td></td><td>-</td><td>-</td><td>-</td><td>-</td><td>...</td><td>...</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td></td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1 Compare DG1</td></tr></table>

Table 5: Authorization for eIDAccess

Authorization Extensions to be used for local Generic Attributes are out of scope of this Technical Guideline.

To denote the Authorization Extension for Access to special functions the following Object Identifier SHALL be used:

id-specialFunctions OBJECT IDENTIFIER ::= {id-AT 2}

The relative authorization of the certificate holder is encoded in an evolving binary bit map as defined in Table 6 $ ^{2} $ .

<table><tr><td>7</td><td>6</td><td>5</td><td>4</td><td>3</td><td>2</td><td>1</td><td>0</td><td>Description</td></tr><tr><td>x</td><td>x</td><td>x</td><td>x</td><td>x</td><td>x</td><td>x</td><td>x</td><td>Access Rights (Special Functions)</td></tr><tr><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>PSC</td></tr><tr><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>PSM</td></tr><tr><td>-</td><td>-</td><td>x</td><td>x</td><td>x</td><td>x</td><td>x</td><td>x</td><td>RFU</td></tr></table>

Table 6: Authorization for Special Functions

An authenticated Authentication Terminal SHALL always have access to the following functions:

- Restricted Identification unless the eIDAS token requires the terminal to be authorized to use the function (authorizedOnly is set, cf. Part 3, Appendix A)

1 The bit Include DGx to PSC defines whether the Authentication Terminal is authorized to include the corresponding data group into the computation of the Pseudonymous Signature of Credentials or not.

2 The bits Restricted Identification/PSA/PSM/PSC define whether the Authentication Terminal is authorized to get access to a pseudonym for the corresponding protocol that requires explicit authorization.

<!-- page: 11 -->

• Document Validity Verification.

If Chip Authentication Version 3 is supported by the eIDAS Token, the following setting for ps1-authInfo and ps2-authInfo is RECOMMENDED in PSAInfo:

- ps1-authInfo=0

- ps2-authInfo≠0

If PSM is supported by the eIDAS Token, the following setting for ps1-authInfo and ps2-authInfo is RECOMMENDED in PSMInfo

- ps1-authInfo=2

- ps2-authInfo≠2

If PSC is supported by the eIDAS Token, the following setting for ps1-authInfo and ps2-authInfo is RECOMMENDED in PSCInfo

- ps1-authInfo=2

- ps2-authInfo≠2

## 2.2.4 Attribute Requests and Specific Attributes

The eID application MAY support Attribute Requests and Specific Attributes stored in data containers as specified in Part 3 of this Technical Guideline.

### 2.2.4.1 Authorization

The Object Identifier id-ERAspecific SHALL be used for Attribute Terminals:

id-CVCExtension OBJECT IDENTIFIER ::= {
iso(1) member-body(2) fr(250) type-org(1) anssi(223) eIDASToken(1001) 1
}
id-ERAspecific OBJECT IDENTIFIER ::= { id-CVCExtension 3}

The relative authorization of the certificate holder is encoded in an evolving binary bit map as shown in Table 7 $ ^{4} $ .

If the access right Access to all Terminal Sectors is not set, the eIDAS token SHALL restrict read access and deletion of Attributes tied to the Terminals Sector included in the certificate of the Attribute Terminal. If the access right is set, the eIDAS token SHALL grant read access and deletion to all Attributes.

3 The bit Include Specific Attributes to PSC defines whether the Authentication Terminal is authorized to include Specific Attributes into the computation of the Pseudonymous Signature of Credentials or not.

<!-- page: 12 -->

<table><tr><td>7</td><td>6</td><td>5</td><td>4</td><td>3</td><td>2</td><td>1</td><td>0</td><td>Description</td></tr><tr><td>x</td><td>x</td><td>x</td><td>x</td><td>x</td><td>x</td><td>x</td><td>x</td><td>Access Rights (Attributes)</td></tr><tr><td>x</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>RFU</td></tr><tr><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>Include Specific Attributes to PSC</td></tr><tr><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>Access to all Terminal Sectors</td></tr><tr><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>Delete Specific Attributes</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>Write Specific Attribute</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>Read Specific Attribute</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>Write Attribute Request</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>Read Attribute Request</td></tr></table>

Table 7: Authorization for Specific Attributes

Attribute Providers SHALL have access right Read Attribute Requests. Attribute Providers with authorization to provide Specific Attributes MUST have access right Write Specific Attribute.

## 2.2.5 EID Application Info

The EIDapplicationInfo is a SecurityInfo (cf. Part 3 of this Technical Guideline) and MAY be used within CardSecurity and ChipSecurity to provide information on the functionality supported by the eID application. It SHOULD be present if the eIDAS token supports Generic or Specific Attributes or the compare command for Auxiliary Data Verification.

EIDApplicationInfo: This data structure provides information on the functionality supported by the eID application

- The sequence eIDApp1RequiredData SHALL contain information about the eID application.

- supportedGlobalDGs SHALL indicate the global generic data groups (including DG1-DG22 and Generic Attributes) that are supported by the eID application. If no global data groups are supported, this SHALL be indicated by an empty structure.

- supportedLocalDGs SHALL contain local data groups (Local Generic Attributes) that are supported by the eID application. If no local data groups are supported, this SHALL be indicated by an empty structure.

The field attrRequests SHALL indicate whether or not storage of Attribute Requests is supported by the eID application.

The field specAttributeCap SHALL indicate whether or not Specific Attributes are supported by the eID application.

The boolean compareInfo MUST be used to indicate whether or not the ICC supports the compare command for all Auxiliary Data Verification information.

The set of object identifiers supportedAuxDataVerification MUST be used to indicate the supported Auxiliary Data Verification functionality. An empty structure indicates that Auxiliary Data Verification is not supported by the eIDAS token.

id-eIDApplicationInfo ::= {

<!-- page: 13 -->

bsi-de protocols(2) smartcards(2) 13
}
EIDApplicationInfo ::= SEQUENCE {
    protocol OBJECT IDENTIFIER(id-eIDApplicationInfo),
    eIDApplRequiredData EIDApplRequiredData
}
EIDApplRequiredData ::= SEQUENCE {
    supportedGlobalDGs SET OF INTEGER,
    supportedLocalDGs SET OF INTEGER,
    attrRequestsCap BOOLEAN,
    specAttributeCap BOOLEAN,
    compareInfo BOOLEAN,
    supportedAuxDataVerification SET OF OBJECT IDENTIFIER,
}

## 2.2.6 Certificate Description Extension

The certificate description is used by the user device as part of the user interaction for online authentication of an eID server (cf. Part 2) and may be ignored by the eIDAS token.

The following object identifier SHALL be used for this extension:

id-description OBJECT IDENTIFIER ::= {id-extensions 1}

The following context specific data object is used to encode the certificate description:

- 0x80: Hash of CertificateDescription
CertificateDescription ::= SEQUENCE {
    descriptionType OBJECT IDENTIFIER,
    issuerName [1] UTF8String,
    issuerURL [2] PrintableString OPTIONAL,
    subjectName [3] UTF8String,
    subjectURL [4] PrintableString OPTIONAL,
    termsOfUsage [5] ANY DEFINED BY descriptionType,
    redirectURL [6] PrintableString OPTIONAL,
    commCertificates [7] SET OF OCTET STRING OPTIONAL
}

The set commCertificates MAY contain hash values of admissible X.509 certificates of the remote terminal. The hash function to be used SHALL be defined by the hash function used to sign the CV-certificate. The input for the hash function is the respective DER-encoded X.509 certificate including tag and length. The hash function to be used to generate the content of the extension SHALL be defined by the hash function used to sign the certificate.

### 2.2.6.1 Plain Text Format

The following object identifier SHALL be used to identify terms of usage in plain text format:

id=plainFormat OBJECT IDENTIFIER ::= {id-description 1}
PlainTermsOfUsage ::= UTF8String

### 2.2.6.2 HTML Format

The following object identifier SHALL be used to identify terms of usage in HTML format:

id-htmlFormat OBJECT IDENTIFIER ::= {id-description 2}

<!-- page: 14 -->

HtmlTermsOfUsage ::= IA5String

## 2.2.6.3 PDF Format

The following object identifier SHALL be used to identify terms of usage in PDF format [7]:

id-pdfFormat OBJECT IDENTIFIER ::= {id-description 3}
PdfTermsOfUsage ::= OCTET STRING

## 2.2.7 Protocol support

If the eID application is supported by the eIDAS token, the following rules apply related to the availability of protocols:

- If supported by the eIDAS token, Restricted Identification, PSM and PSC MUST be available for Authentication Terminals within the eID application. Additionally, the protocols MAY be available on Master File level.

- If Chip Authentication Version 3 is supported by the eIDAS token, PSA MAY be available in the eID application.

# 2.3 eSign Application

The eSign application supported by this Technical Guideline is specified in the Technical Report [8]. The Technical Report contains two flavors of the eSign Application that differ in the complexity and functionality and may be accessed by different terminal types, i.e. Signature Terminal (Simple eSign Application) or. Signature Management Terminal (eSign Application with supplementary features), and the corresponding authentication procedures and access conditions.

<!-- page: 15 -->

# 3 Document Profiles

This section defines Document Profiles based on the Application Profiles from the preceding section.

## 3.1 European Passport

### 3.1.1 Passwords

This Document Profile requires support for the following Passwords:

• MRZ (see Part 1) (REQUIRED)

• CAN (see Part 1) (OPTIONAL)

### 3.1.2 Authentication Procedure

This Document Profile requires implementation of the following Authentication Procedure for access to DG 3 and DG 4 of the ePassport Application:

• Advanced Inspection Procedure (see Part 1) (REQUIRED)

### 3.1.3 Applications

This Document Profile requires implementation of the following Applications:

• ePassport Application (see Section 2.1) (REQUIRED)

### 3.1.4 Protocols

This Document Profile requires implementation of the following Protocols:

• PACE (see Part 1) (REQUIRED)

• Terminal Authentication Version 1 (see Part 1) (REQUIRED)

• Chip Authentication Version 1 (see Part 1) (REQUIRED)

## 3.2 Identity Card with Protected MRTD Application

### 3.2.1 Passwords

This Document Profile requires support for the following Passwords:

<!-- page: 16 -->

• MRZ (see Part 1) (REQUIRED)

• CAN (see Part 1) (REQUIRED)

• PIN (see Part 2) (REQUIRED)

• PUK (see Part 2) (REQUIRED)

The PIN-Management operation Change PIN MUST be supported for unauthenticated terminals for PACE with PIN (but not with PUK) and for Authentication Terminals with effective Authorization for PIN Management. The PUK MUST be non-blocking, i.e. Resume PUK MUST NOT be supported.

## 3.2.2 Authentication Procedure

This Document Profile requires implementation of the following Authentication Procedure

- General Authentication Procedure (see Part 2) (REQUIRED)

## 3.2.3 Applications

This Document Profile requires implementation of the following Applications:

• ePassport Application (see Section 2.1) (REQUIRED)

Access to the ePassport application MUST be restricted to extended inspection systems authenticated by the General Authentication Procedure.

• eID Application (see Section 2.2) (REQUIRED)

As part of the eID Application, the eIDAS token MUST support Auxiliary Data Verification for Data Groups 3, 8 and 18.

• eSign Application (see Section 2.3) (REQUIRED)

The eSign Application MUST comply to the eSign Application according to [8].

## 3.2.4 Protocols

This Document Profile requires implementation of the following Protocols:

• PACE (see Part 2) (REQUIRED)

• Terminal Authentication Version 2 (see Part 2) (REQUIRED)

• Chip Authentication Version 2 (see Part 2) (REQUIRED)

• Restricted Identification (see Part 2) (REQUIRED)

# 3.3 Identity Card with optional EU-compliant MRTD Application

## 3.3.1 Passwords

This Document Profile requires support for the following Passwords:

<!-- page: 17 -->

• MRZ (see Part 1) (CONDITIONAL)

MUST be supported if an EU-compliant MRTD Application is present.

• CAN (see Part 1) (REQUIRED)

• PIN (see Part 2) (REQUIRED)

• PUK (see Part 2) (REQUIRED)

Password Verification SHALL be based on PACE. The PIN-Management operation Change PIN MUST be supported.

## 3.3.2 Authentication Procedure

This Document Profile requires implementation of the following Authentication Procedure

• General Authentication Procedure (see Part 2) (REQUIRED)

• Advanced Inspection Procedure (see Part 1) (CONDITIONAL)

MUST be supported if an EU-compliant MRTD Application is present.

## 3.3.3 Applications

This Document Profile requires implementation of the following Applications:

• ePassport Application (OPTIONAL)

Access to DG 3 and DG 4 MUST be restricted to extended inspection systems with particular authorization.

• eID Application (see Section 2.2) (REQUIRED)

As part of the eID Application, the eIDAS token MUST support Auxiliary Data Verification for Data Groups 3, 8 and 18.

• eSign Application (see Section 2.3) (REQUIRED)

The eSign Application MUST comply to the eSign Application according to [8].

## 3.3.4 Protocols

This Document Profile requires implementation of the following Protocols:

• PACE (see Part 2) (REQUIRED)

• Terminal Authentication Version 2 (see Part 2) (REQUIRED)

- Chip Authentication Version 2 (see Part 2) (REQUIRED)

- Restricted Identification (see Part 2) (REQUIRED)

• Terminal Authentication Version 1 (see Part 1) (CONDITIONAL)

MUST be supported if an EU-compliant MRTD Application is present.

• Chip Authentication Version 1 (see Part 1) (CONDITIONAL)

MUST be supported if an EU-compliant MRTD Application is present.

<!-- page: 18 -->

# Bibliography

[1] Bradner, Scott. Key words for use in RFCs to indicate requirement levels, RFC 2119, 1997

[2] ICAO. Machine Readable Travel Documents, ICAO Doc 9303, 2015

[3] ITU-T. Information Technology – ASN.1 encoding rules: Specification of Basic Encoding Rules(BER), Canonical Encoding Rules (CER) and Distinguished Encoding Rules (DER), X.690, 2002

[4] ISO/IEC 15444-1. Information technology - JPEG 2000 image coding system: Core coding system, 2009

[5] H. Schulzrinne. The tel URI for Telephone Numbers, RFC 3966, 2004

[6] Deutsch, Peter. DEFLATE compressed data format specification version 1.3., RFC 1951, 1996

[7] ISO 32000-1:2008. Document management – Portable document format – Part 1: PDF 1.7, 2008

[8] Technical Report - Signature creation and administration for eIDAS Token, Version 1.0. TR-Sign,
