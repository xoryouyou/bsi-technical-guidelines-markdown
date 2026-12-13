---
source: "tr/BSI_TR-03110_Part-3_V2-1.pdf"
doc: "BSI_TR-03110_Part-3_V2-1"
pages: 82
sha256: "6049ade77b0c791cb5c8cae7a41476796bdb6a5eb6267752100717f34e3d5886"
converter: "baidu/Unlimited-OCR-2 (transformers 4.57.1, revision 5632329a32e1)"
figures: 6
converted: 2026-12-06
---

## Inhaltsverzeichnis

- [1.1 Requirements for MRTD Chips and Terminals](#1-1-requirements-for-mrtd-chips-and-terminals)
- [1.2 Terminology](#1-2-terminology)
- [2.1 Country Verifying CA](#2-1-country-verifying-ca)
- [2.2 Document Verifiers](#2-2-document-verifiers)
- [2.3 Card Verifiable Certificates](#2-3-card-verifiable-certificates)
- [2.5.1 General Procedure](#2-5-1-general-procedure)
- [2.5.2 Example Procedure](#2-5-2-example-procedure)
- [2.6 Effective Authorization](#2-6-effective-authorization)
- [2.7 Terminal Sector for Restricted Identification](#2-7-terminal-sector-for-restricted-identification)
- [2.7.2 Sector-Specific Revocation of MRTD Chips](#2-7-2-sector-specific-revocation-of-mrtd-chips)
- [2.7.3 Generation of Revocation Lists](#2-7-3-generation-of-revocation-lists)
- [2.7.4 Validity Period](#2-7-4-validity-period)
- [A.1. Information on Supported Security Protocols](#a-1-information-on-supported-security-protocols)
- [A.1.1.2. Chip Authentication](#a-1-1-2-chip-authentication)
- [A.1.1.3. Terminal Authentication](#a-1-1-3-terminal-authentication)
- [A.1.1.4. Restricted Identification](#a-1-1-4-restricted-identification)
- [A.1.1.5. CardInfoLocator (Part 2-documents only)](#a-1-1-5-cardinfolocator-part-2-documents-only)
- [A.1.1.6. eIDSecurityInfo (Part 2-documents only)](#a-1-1-6-eidsecurityinfo-part-2-documents-only)
- [A.1.1.7. PrivilegedTerminalInfo (Part 2-documents only)](#a-1-1-7-privilegedterminalinfo-part-2-documents-only)
- [A.1.1.8. Other Protocols](#a-1-1-8-other-protocols)
- [A.1.2.1. CardAccess (CONDITIONAL)](#a-1-2-1-cardaccess-conditional)
- [A.1.2.2. CardSecurity (CONDITIONAL)](#a-1-2-2-cardsecurity-conditional)
- [A.1.2.3. ChipSecurity (OPTIONAL)](#a-1-2-3-chipsecurity-optional)
- [A.1.2.4. ePassport DG14 (CONDITIONAL)](#a-1-2-4-epassport-dg14-conditional)
- [A.1.2.5. Signature Format for CardSecurity and ChipSecurity](#a-1-2-5-signature-format-for-cardsecurity-and-chipsecurity)
- [A.2. Key Agreement](#a-2-key-agreement)
- [A.2.1.2. Explicit Domain Parameters](#a-2-1-2-explicit-domain-parameters)
- [A.2.1.3. PACE and Chip Authentication](#a-2-1-3-pace-and-chip-authentication)
- [A.2.1.4. Restricted Identification](#a-2-1-4-restricted-identification)
- [A.2.2.1. PACE and Chip Authentication](#a-2-2-1-pace-and-chip-authentication)
- [A.2.2.2. Restricted Identification](#a-2-2-2-restricted-identification)
- [A.2.2.3. Public Key Compression](#a-2-2-3-public-key-compression)
- [A.2.3. Key Derivation Function](#a-2-3-key-derivation-function)
- [A.2.3.1. 3DES](#a-2-3-1-3des)
- [A.2.3.2. AES](#a-2-3-2-aes)
- [A.2.4. Authentication Token](#a-2-4-authentication-token)
- [A.2.4.1. 3DES](#a-2-4-1-3des)
- [A.2.4.2. AES](#a-2-4-2-aes)
- [A.3.1. PACE with DH](#a-3-1-pace-with-dh)
- [A.3.2. PACE with ECDH](#a-3-2-pace-with-ecdh)
- [A.3.4.1. Generic Mapping](#a-3-4-1-generic-mapping)
- [A.3.5.1. Generic Mapping](#a-3-5-1-generic-mapping)
- [A.3.5.2. Integrated Mapping](#a-3-5-2-integrated-mapping)
- [A.4.1. Chip Authentication Key Pair](#a-4-1-chip-authentication-key-pair)
- [A.4.2. Chip Authentication with DH](#a-4-2-chip-authentication-with-dh)
- [A.4.3. Chip Authentication with ECDH](#a-4-3-chip-authentication-with-ecdh)
- [A.5.1. MRTD Chip Private Key](#a-5-1-mrtd-chip-private-key)
- [A.6.1. Public Key References](#a-6-1-public-key-references)
- [A.6.2. Public Key Import](#a-6-2-public-key-import)
- [A.6.3. Terminal Authentication with RSA](#a-6-3-terminal-authentication-with-rsa)
- [A.6.4. Terminal Authentication with ECDSA](#a-6-4-terminal-authentication-with-ecdsa)
- [A.6.5.1. Object Identifier](#a-6-5-1-object-identifier)
- [A.6.5.2. Age Verification](#a-6-5-2-age-verification)
- [B.1. PACE](#b-1-pace)
- [B.1.2.1. Generic Mapping](#b-1-2-1-generic-mapping)
- [B.1.2.2. Integrated Mapping](#b-1-2-2-integrated-mapping)
- [B.2.1. Ephemeral Public Key](#b-2-1-ephemeral-public-key)
- [B.2.2. Nonce](#b-2-2-nonce)
- [B.2.3. Authentication Token](#b-2-3-authentication-token)
- [B.4.1. Public Key](#b-4-1-public-key)
- [B.4.2. Sector-specific Identifier](#b-4-2-sector-specific-identifier)
- [1. Verify](#1-verify)
- [B.6.1. Unblock or Change PIN](#b-6-1-unblock-or-change-pin)
- [B.6.2. Activate or Deactivate PIN](#b-6-2-activate-or-deactivate-pin)
- [B.9.1. MRTD Chips](#b-9-1-mrtd-chips)
- [B.9.2. Terminals](#b-9-2-terminals)
- [B.9.3. Errors](#b-9-3-errors)
- [B.10.1. MRTD Chips](#b-10-1-mrtd-chips)
- [B.11.1. MSE:Set AT](#b-11-1-mse-set-at)
- [B.11.2. General Authenticate](#b-11-2-general-authenticate)
- [B.11.3. MSE:Set KAT](#b-11-3-mse-set-kat)
- [C.1. Certificate Profile](#c-1-certificate-profile)
- [C.2.1. Certificate Profile Identifier](#c-2-1-certificate-profile-identifier)
- [C.2.2. Certification Authority Reference](#c-2-2-certification-authority-reference)
- [C.2.3. Public Key](#c-2-3-public-key)
- [Inner Signature](#inner-signature)
- [(REQUIRED)](#required)
- [Outer Signature](#outer-signature)
- [(CONDITIONAL)](#conditional)
- [C.3.1. Certificate Description](#c-3-1-certificate-description)
- [C.3.1.1. Plain Text Format](#c-3-1-1-plain-text-format)
- [C.3.1.2. HTML Format](#c-3-1-2-html-format)
- [C.3.1.3. PDF Format](#c-3-1-3-pdf-format)
- [C.3.2. Terminal Sector](#c-3-2-terminal-sector)
- [C.4. Roles and Authorization Levels](#c-4-roles-and-authorization-levels)
- [C.4.2. Authentication Terminals](#c-4-2-authentication-terminals)
- [C.4.3. Signature Terminals](#c-4-3-signature-terminals)
- [C.5.1. Procedures](#c-5-1-procedures)
- [D.1. ASN.1](#d-1-asn-1)
- [D.2. Data Objects](#d-2-data-objects)
- [D.2.1.1. Unsigned Integers](#d-2-1-1-unsigned-integers)
- [D.2.1.2. Elliptic Curve Points](#d-2-1-2-elliptic-curve-points)
- [D.2.1.3. Dates](#d-2-1-3-dates)
- [D.2.1.7. Sequences](#d-2-1-7-sequences)
- [D.3. Public Key Data Objects](#d-3-public-key-data-objects)
- [E.1. Message Structure of Secure Messaging APDUs](#e-1-message-structure-of-secure-messaging-apdus)
- [E.1.2. Response APDU](#e-1-2-response-apdu)
- [E.1.3. Padding](#e-1-3-padding)
- [E.1.4. Examples](#e-1-4-examples)
- [E.2. Cryptographic Algorithms](#e-2-cryptographic-algorithms)
- [E.2.1. 3DES](#e-2-1-3des)
- [E.2.2. AES](#e-2-2-aes)
- [E.3. Send Sequence Counter](#e-3-send-sequence-counter)
- [E.4. Secure Messaging Errors](#e-4-secure-messaging-errors)

<!-- page: 0 -->

Technical Guideline TR-03110-3

# Advanced Security Mechanisms for Machine Readable Travel Documents –

Part 3 – Common Specifications

Version 2.10

20. March 2012

<!-- page: 1 -->

History

<table><tr><td>Version</td><td>Date</td><td>Comment</td></tr><tr><td>1.00</td><td>2006-02-08</td><td>Initial public version.</td></tr><tr><td>1.01</td><td>2006-11-02</td><td>Minor corrections and clarifications.</td></tr><tr><td>1.10</td><td>2007-08-20</td><td>Revised version.</td></tr><tr><td>1.11</td><td>2008-02-21</td><td>Minor corrections and clarifications.</td></tr><tr><td>2.00</td><td>2008-10-27</td><td>Enhanced version.</td></tr><tr><td>2.01</td><td>2009-05-05</td><td>Minor corrections and clarifications. Additional Mapping for PACE.</td></tr><tr><td>2.02</td><td>2009-11-09</td><td>Adjustments to PACE required due to international standardization.</td></tr><tr><td>2.03</td><td>2010-03-24</td><td>Clarification on the definition of a session. Standardization of domain parameters. Introduction of a secondary security object.</td></tr><tr><td>2.04</td><td>2010-09-15</td><td>Clarifications on certificate extensions. Improved handling of chip-specific keys for privileged terminals.</td></tr><tr><td>2.05</td><td>2010-10-14</td><td>Clarifications on RFU-bits, “Read access to eID” deprecated</td></tr><tr><td>2.10</td><td>2012-03-20</td><td>Split into three parts</td></tr></table>

Bundesamt für Sicherheit in der Informationstechnik

Postfach 20 03 63

53133 Bonn

E-Mail: ExtendedAccessControl@bsi.bund.de

Internet: https://www.bsi.bund.de

© Bundesamt für Sicherheit in der Informationstechnik 2012

<!-- page: 2 -->

# Contents

1 Introduction......7

1.1 Requirements for MRTD Chips and Terminals....7

1.2 Terminology....7

1.3 Abbreviations....9

2 Public Key Infrastructure....10

2.1 Country Verifying CA....10

2.2 Document Verifiers....11

2.3 Card Verifiable Certificates....11

2.4 Certificate Scheduling....12

2.5 Certificate Validation....12

2.6 Effective Authorization....14

2.7 Terminal Sector for Restricted Identification....15

A. ASN.1 Specifications (Normative)....19

A.1. Information on Supported Security Protocols....19

A.2. Key Agreement....30

A.3. PACE....35

A.4. Chip Authentication....37

A.5. Restricted Identification....38

A.6. Terminal Authentication....40

B. ISO 7816 Mapping (Normative)......47

B.1. PACE....47

B.2. Chip Authentication....48

B.3. Terminal Authentication....49

B.4. Restricted Identification....50

B.5. Auxiliary Data Verification....50

B.6. PIN Management....51

B.7. eSign Application....51

B.8. Reading Data Groups....51

B.9. Extended Length....52

B.10. Command Chaining....52

B.11. APDU Specification....53

C. CV Certificates (normative)....62

C.1. Certificate Profile....62

C.2. Certificate Requests....64

C.3. Certificate Extensions for Terminal Authentication Version 2....66

C.4. Roles and Authorization Levels....68

C.5. Certificate Policy....70

D. DER Encoding (Normative)....72

D.1. ASN.1....72

<!-- page: 3 -->

# Contents

D.2. Data Objects....72

D.3. Public Key Data Objects....75

E. Secure Messaging (Normative)....77

E.1. Message Structure of Secure Messaging APDUs....77

E.2. Cryptographic Algorithms....78

E.3. Send Sequence Counter....79

E.4. Secure Messaging Errors....80

# List of Figures

Figure 1: Public Key Infrastructure....10

Figure 2: Certificate Scheduling....12

Figure 3: Revocation....17

Figure 4: Transformation of a command APDU....80

Figure 5: Transformation of a command APDU if no data is available....81

Figure 6: Transformation of a response APDU....81

# List of Tables

Table 1: Key words....8

Table 2: Elementary Files CardAccess, CardSecurity and ChipSecurity....27

Table 3: Algorithms and Formats for Key Agreement....30

Table 4: Standardized Domain Parameters....31

Table 5: Encoding of Passwords....33

Table 6: Object Identifiers for PACE with DH....35

Table 7: Object Identifiers for PACE with ECDH....36

Table 8: Object Identifiers for Chip Authentication with DH....38

Table 9: Object Identifiers for Chip Authentication with ECDH....38

Table 10: Object Identifiers for Restricted Identification with DH....39

Table 11: Object Identifiers for Restricted Identification with ECDH....39

Table 12: Certificate Holder Reference....40

Table 13: Elementary File EF.CVCA....42

Table 14: Object Identifiers for Terminal Authentication with RSA....43

Table 15: Object Identifiers for Terminal Authentication with ECDSA....44

Table 16: Authenticated Auxiliary Data....45

Table 17: CV Certificate Profile....62

<!-- page: 4 -->

Table 18: CV Certificate Request Profile....64

Table 19: Certificate Extensions....66

Table 20: Authorization of Inspection Systems....68

Table 21: Authorization of Authentication Terminals....69

Table 22: Authorization of Signature Terminals....70

Table 23: Overview on Data Objects (sorted by Tag)....72

Table 24: ISO/IEC 8859-1 Character Set....74

Table 25: RSA Public Key....75

Table 26: DH Public Key....76

Table 27: EC Public Keys....76

Table 28: Usage of Secure Messaging Data Objects....77

<!-- page: 5 -->

# 1 Introduction

This Part of the Technical Guideline gives the common specifications, comprising the PKI used for Access Control as well as a mapping of the protocols to ASN.1- and APDU-specifications, for the protocols defined in Part 1 and Part 2:

- Part 1:

- Terminal Authentication version 1

- Chip Authentication version 1

- Part 2:

- Password Authenticated Connection Establishment (PACE)

- Chip Authentication version 2

- Terminal Authentication version 2

- Restricted Identification

Although the specifications of PACEv2 in [10] are compatible to the specifications in this document, please refer to [10] for an implementation of PACE according to Part 1.

In this Guideline documents which only implement the protocols described in Part 1 of this Guideline are designated “Part 1-documents”, while documents implementing protocols from Part 2 or from both Parts are designated “Part 2-documents”.

## 1.1 Requirements for MRTD Chips and Terminals

This Technical Guideline specifies requirements for implementations of MRTD chips and terminals. While MRTD chips must comply with those requirements according to the terminology described in Section 1.2, requirements for terminals are to be interpreted as guidance, i.e. interoperability of MRTD chip and terminal are only guaranteed if the terminal complies with those requirements, otherwise the interaction with the MRTD chip will either fail or the behavior of the MRTD chip is undefined. In general, the MRTD chip need not enforce requirements related to terminals unless the security of the MRTD chip is directly affected.

## 1.2 Terminology

The key words "MUST", "MUST NOT", "REQUIRED", "SHALL", "SHALL NOT", "SHOULD", "SHOULD NOT", "RECOMMENDED", "MAY", and "OPTIONAL" in this document are to be interpreted as described in RFC 2119 [2]. The key word "CONDITIONAL" is to be interpreted as follows:

<!-- page: 6 -->

CONDITIONAL: The usage of an item is dependent on the usage of other items. It is therefore further qualified under which conditions the item is REQUIRED or RECOMMENDED.

When used in tables (profiles), the key words are abbreviated as shown in Table 1.

<table><tr><td colspan="2">Key word</td><td>Abbrev.</td></tr><tr><td>MUST / SHALL</td><td>REQUIRED</td><td>m</td></tr><tr><td>MUST NOT / SHALL NOT</td><td>-</td><td>x</td></tr><tr><td>SHOULD</td><td>RECOMMENDED</td><td>r</td></tr><tr><td>MAY</td><td>OPTIONAL</td><td>o</td></tr><tr><td>-</td><td>CONDITIONAL</td><td>c</td></tr></table>

Table 1: Key words

<!-- page: 7 -->

# 1.3 Abbreviations

The following abbreviations are commonly used throughout this specification.

<table><tr><td>Name</td><td>Abbreviation</td></tr><tr><td>Binary Coded Digit</td><td>BCD</td></tr><tr><td>Card Verifiable</td><td>CV</td></tr><tr><td>Card/Chip Security Object</td><td>\( SO_{c} \)</td></tr><tr><td>Certification Authority</td><td>CA</td></tr><tr><td>Chip Identifier</td><td>\( ID_{PICC} \)</td></tr><tr><td>Chip Authentication Public Key</td><td>\( PK_{PICC} \)</td></tr><tr><td>Chip Authentication Private Key</td><td>\( SK_{PICC} \)</td></tr><tr><td>Country Signing CA</td><td>CSCA</td></tr><tr><td>Country Verifying CA</td><td>CVCA</td></tr><tr><td>Country Verifying CA Certificate</td><td>\( C_{CVCA} \)</td></tr><tr><td>Document Security Object</td><td>\( SO_{D} \)</td></tr><tr><td>Data Group</td><td>DG</td></tr><tr><td>Document Verifier</td><td>DV</td></tr><tr><td>Document Verifier Certificate</td><td>\( C_{DV} \)</td></tr><tr><td>Domain Parameters</td><td>D</td></tr><tr><td>Ephemeral Private Key</td><td>\( \overline{SK} \)</td></tr><tr><td>Ephemeral Public Key</td><td>\( \overline{PK} \)</td></tr><tr><td>Hash Function</td><td>H</td></tr><tr><td>International Civil Aviation Organization</td><td>ICAO</td></tr><tr><td>Key Agreement Function</td><td>KA</td></tr><tr><td>Key Derivation Function</td><td>KDF</td></tr><tr><td>Logical Data Structure</td><td>LDS</td></tr><tr><td>Machine Readable Travel Document</td><td>MRTD</td></tr><tr><td>Proximity Integrated Circuit Chip</td><td>PICC</td></tr><tr><td>Proximity Coupling Device</td><td>PCD</td></tr><tr><td>Restricted Identification Public Key</td><td>\( PK_{ID} \)</td></tr><tr><td>Restricted Identification Private Key</td><td>\( SK_{ID} \)</td></tr><tr><td>Sector Public Key</td><td>\( PK_{Sector} \)</td></tr><tr><td>Sector Private Key</td><td>\( SK_{Sector} \)</td></tr><tr><td>Sector-specific Identifier</td><td>\( I_{ID}^{Sector} \)</td></tr><tr><td>Terminal Authentication Public Key</td><td>\( PK_{PCD} \)</td></tr><tr><td>Terminal Authentication Private Key</td><td>\( SK_{PCD} \)</td></tr><tr><td>Terminal Certificate</td><td>\( C_{T} \)</td></tr></table>

<!-- page: 8 -->

# 2 Public Key Infrastructure

Terminal Authentication requires the terminal to prove to the MRTD chip that it is entitled to access sensitive data. Such a terminal is equipped with at least one Terminal Certificate, encoding the terminal's public key and access rights, and the corresponding private key. After the terminal has proven knowledge of this private key, the MRTD chip grants the terminal access to sensitive data as indicated in the Terminal Certificate.

The PKI required for issuing and validating Terminal Certificates consists of the following entities:

1. Country Verifying CAs (CVCAs)

2. Document Verifiers (DVs)

3. Terminals

This PKI forms the basis of Extended Access Control. It is illustrated in Figure 1.

## 2.1 Country Verifying CA

Every State is required to set up one trust-point that issues Document Verifier Certificates: the Country Verifying CA (CVCA).

Note: The Country Signing CA issuing certificates for Document Signers (cf. [8], [9]) and the Country Verifying CA MAY be integrated into a single entity, e.g. a Country CA. However, even in this case, separate key pairs MUST be used for different roles.

A CVCA determines the access rights to national MRTD chips for all DVs (i.e. official domestic DVs as well as the foreign/commercial DVs) by issuing certificates for DVs entitled to access some sensitive data. The conditions under which a CVCA grants a DV access to sensitive data is out of the scope of this document and SHOULD be stated in a certificate policy (cf. Appendix C.5).

Document Verifier Certificates MUST contain information, such as which data a certain DV is entitled to access. To diminish the potential risk introduced by lost or stolen terminals Document Veri-

![Figure](images/image_000000_32aaa83cfe0ca3dc.png)

<!-- page: 9 -->

fier Certificates MUST contain a short validity period. The validity period is assigned by the issuing CVCA at its own choice and this validity period may differ depending on the Document Verifier the certificate is issued to.

## 2.2 Document Verifiers

A Document Verifier (DV) is an organizational unit that manages a group of terminals (e.g. terminals operated by a State's border police) by – inter alia – issuing Terminal Certificates. A Document Verifier is therefore a CA, authorized by at least the national CVCA to issue certificates for its terminals. The Terminal Certificates issued by a DV usually inherit both the access rights and the validity period from the Document Verifier Certificate, however, the Document Verifier MAY choose to further restrict the access rights or the validity period depending on the terminal the certificate is issued for.

If a Document Verifier requires its terminals to access sensitive data stored on other States’ MRTD chips, it MUST apply for a DV Certificate issued by the CVCA of the respective States. The Document Verifier MUST also ensure that all received Document Verifier Certificates are forwarded to the terminals within its domain.

## 2.3 Card Verifiable Certificates

CVCA Link Certificates, DV Certificates, and Terminal Certificates are to be validated by MRTD chips. Due to the computational restrictions of those chips, the certificates MUST be in a card verifiable format:

• The certificate format and profile specified in Appendix C.1 SHALL be used.

- The signature algorithm, domain parameters, and key sizes to be used are determined by the CVCA of the issuing State, i.e. the same signature algorithm, domain parameters and key sizes MUST be used within a certificate chain.$^{1}$

- CVCA Link Certificates MAY include a public key that deviates from the current parameters, i.e. the CVCA MAY switch to a new signature algorithm, new domain parameters, or key sizes.

1 As a consequence Document Verifiers and terminals will have to be provided with several key pairs.

<!-- page: 10 -->

![Figure](images/image_000001_bbfcebb27181bd90.png)

# 2.4 Certificate Scheduling

Each certificate MUST contain a validity period. This validity period is identified by two dates, the certificate effective date and the certificate expiration date.

Certificate Effective Date: The certificate effective date SHALL be the date of the certificate generation.

Certificate Expiration Date: The certificate expiration date SHALL be the date after which the certificate expires. It may be arbitrarily chosen by the certificate issuer.

When generating certificates the issuer MUST carefully plan the roll-over of certificates, as sufficient time for propagation of certificates and set up of certificate chains MUST be provided. Obviously, a new certificate must be generated before the current certificate expires. The resulting maximum distribution time equals the certificate expiration date of the old certificate minus the certificate effective date of the new certificate. For the application and distribution of certificates, the communication protocols specified in TR-03129 [4] are RECOMMENDED. Certificate scheduling is illustrated in Figure 2.

# 2.5 Certificate Validation

To validate a Terminal Certificate, the MRTD chip MUST be provided with a certificate chain starting at a trust-point stored on the MRTD chip. Those trust-points are more or less recent public keys of the MRTD chip's CVCA. The initial trust-point(s) SHALL be stored securely in the MRTD chip's memory in the production or (pre-) personalization phase.

<!-- page: 11 -->

As the key pair used by the CVCA changes over time, CVCA Link Certificates have to be produced. The MRTD chip is REQUIRED to internally update its trust-point(s) according to received valid link certificates.

Note: Due to the scheduling of CVCA Link Certificates (cf. Figure 2), at most two trust-points per application need to be stored on the MRTD chip.

The MRTD chip MUST accept expired CVCA Link Certificates but it MUST NOT accept expired DV and Terminal Certificates. To determine whether a certificate is expired, the MRTD chip SHALL use its current date.

Current Date: If the MRTD chip has no internal clock, the current date SHALL be approximated as described in the following. The current date stored on the MRTD chip is initially the date of the (pre-) personalization. This date is then autonomously approximated by the MRTD chip using the most recent certificate effective date contained in a valid CVCA Link Certificate, a DV Certificate or an Accurate Terminal Certificate.

Accurate Terminal Certificate: A Terminal Certificate is accurate, if the issuing Document Verifier is trusted by the MRTD chip to produce Terminal Certificates with the correct certificate effective date.

A terminal MAY send CVCA Link Certificates, DV Certificates, and Terminal Certificates to an MRTD chip to update the current date and the trust-point stored on the MRTD chip even if the terminal does not intend to or is not able to continue with Terminal Authentication.

Note: The MRTD chip only verifies that a certificate is apparently recent (i.e. with respect to the approximated current date).

## 2.5.1 General Procedure

The certificate validation procedure consists of two steps:

1. Certificate Verification: The signature MUST be valid and unless the certificate is a CVCA Link Certificate, the certificate MUST NOT be expired. If the verification fails, the procedure SHALL be aborted.

2. Internal Status Update: The current date MUST be updated, the public key and the attributes (including relevant certificate extensions) MUST be imported, new trust-points MUST be enabled, expired trust-points MUST be disabled for the verification of DV Certificates.

The operation of updating the current date and the operations of enabling and disabling a trust-point MUST be implemented as an atomic operation.

Enabling a trust-point: The new trust-point SHALL be added to the list of trust-points.

Disabling a trust-point: Expired trust-points MUST NOT be used for the verification of DV Certificates but MUST remain usable for the verification of CVCA Link Certificates. Disabled trust-points MAY be deleted after the successful import of the successive Link Certificate.

## 2.5.2 Example Procedure

The following validation procedure, provided as an example, MAY be used to validate a certificate chain. For each received certificate the MRTD chip performs the following steps:

<!-- page: 12 -->

1. The MRTD chip verifies the signature on the certificate. If the signature is incorrect, the verification fails.

2. If the certificate is not a CVCA Link Certificate, the certificate expiration date is compared to the MRTD chip's current date. If the expiration date is before the current date, the verification fails.

3. The certificate is accepted as valid and the public key and the attributes (including relevant certificate extensions) contained in the certificate are imported.

a) For CVCA, DV, and Accurate Terminal Certificates: The certificate effective date is compared to the MRTD chip's current date. If the current date is before the effective date, the current date is updated to the effective date.

b) For CVCA Link Certificates: The new CVCA public key is added to the list of trust-points stored securely in the MRTD chip's memory. The new trust-point is then enabled.

c) For DV and Terminal Certificates: The new DV or terminal public key is temporarily imported for subsequent certificate verification or Terminal Authentication, respectively.

4. Expired trust-points stored securely in the MRTD chip's memory are disabled for the verification of DV Certificates and may be removed from the list of trust-points.

## 2.6 Effective Authorization

Each certificate SHALL contain a Certificate Holder Authorization Template (cf. Appendix C.1.5.) that identifies the terminal type (cf. Parts 1 and 2 of this Technical Guideline) and determines the relative authorization of the certificate holder assigned by the issuing certificate authority. To determine the effective authorization of a certificate holder, the MRTD chip MUST calculate a bitwise Boolean 'and' of the relative authorization contained in the Terminal Certificate, the referenced Document Verifier Certificate, and the referenced CVCA Certificate.

### 2.6.1 Confined Authorization (Part 2-documents only)

The effective authorization may be further restricted by using the General Authentication Procedure (cf. Part 2 of this Technical Guideline). In this case the terminal MUST indicate the terminal type and the confined authorization (i.e. the effective authorization required by the terminal) as part of PACE. For the computation of the effective authorization the MRTD chip SHALL include the confined authorization similarly by calculating a bitwise Boolean 'and'.

Note: The MRTD chip MUST verify that the terminal type indicated in the confined authorization and the terminal type in the relative authorization of each certificate of the certificate chain are equal. If a mismatch is detected, the MRTD chip SHALL reset the access rights and indicate an error (cf. Appendix B.11.7.).

### 2.6.2 Interpretation (all document types)

The effective authorization SHALL be interpreted by the MRTD chip as follows:

<!-- page: 13 -->

• The effective role is a CVCA:

- This link certificate was issued by the national CVCA.

The MRTD chip MUST update its internal trust-point, i.e. the public key and the effective authorization.

The certificate issuer is a trusted source of time and the MRTD chip MUST update its current date using the Certificate Effective Date.

The MRTD chip MUST NOT grant the CVCA access to sensitive data (i.e. the effective authorization SHOULD be ignored).

• The effective role is a DV:

- The certificate was issued by the national CVCA for an authorized DV.

The certificate issuer is a trusted source of time and the MRTD chip MUST update its current date using the Certificate Effective Date.

The MRTD chip MUST NOT grant a DV access to sensitive data (i.e. the effective authorization SHOULD be ignored).

• The effective role is a Terminal:

The certificate was issued by either an official domestic, a foreign, or a non-official DV.

If the certificate is an accurate terminal certificate (cf. Section 2.5), the issuer is a trusted source of time and the MRTD chip MUST update its current date using the Certificate Effective Date.

The MRTD chip MUST grant the authenticated terminal access to sensitive data according to the effective authorization.

A valid Terminal Certificate MUST be accepted as accurate by the MRTD chip if it was issued by an official domestic DV and SHOULD NOT be accepted as accurate otherwise.

## 2.7 Terminal Sector for Restricted Identification

To support Restricted Identification terminals MUST be assigned a Terminal Sector. The Terminal Sector SHALL be contained in the Terminal Certificate and thus, it is RECOMMENDED that the Terminal Sector is generated by the certifying Document Verifier. In any case the Terminal Sector MUST NOT be chosen by the terminal itself.

The Terminal Sector is always a public key. It MAY be chosen either verifiably at random with an unknown private key to disable tracing completely (in this case linking sector-specific identifiers across sectors is computationally impossible) or as key pair to enable revocation based on sector-specific identifiers.

### 2.7.1 Sector Key Pair

Sector Key Pairs MUST be generated by all Document Verifiers that support sector-specific revocation of MRTD chips.

Each Document Verifier SHALL perform the following steps for every subordinated sector:

<!-- page: 14 -->

1. Generate a new Sector Key Pair based on the Revocation Sector Public Key.

2. Store the Sector Private Key securely (at the Document Verifier).

3. Include the Sector Public Key in every Terminal Certificate of all terminals belonging to the corresponding sector.

The Revocation Sector Key Pair SHALL be generated by the CVCA. The CVCA MAY delegate the revocation service to a service provider.

## 2.7.2 Sector-Specific Revocation of MRTD Chips

At the (pre-) personalization of the MRTD chip a key pair for Restricted Identification SHALL be generated. The private key SHALL be stored in the MRTD chip, the public key SHALL be stored in a database together with other data identifying the holder of the MRTD.

Note: The generation of the key pair for Restricted Identification MAY be performed within the MRTD chip or externally. The key pair MUST be chosen to be unique and MAY be either chip-specific or holder-specific (i.e. the same key pair will be used on subsequent MRTD chips). At least one key pair used for Restricted Identification MUST be chip-specific.

To revoke the MRTD chip, the chip-specific public key of the MRTD chip is looked up in the database and transferred to the CVCA. The CVCA then transforms the public key using its Revocation Sector Private Key. The transformed public key is then transferred to all subordinated Document Verifiers. Each Document Verifier calculates the sector-specific identifiers using the Sector Private Keys for all subordinated Terminal Sectors. Finally, the sector-specific identifier is transferred to all terminals of the corresponding sector.

## 2.7.3 Generation of Revocation Lists

The CVCA publishes the Revocation Sector Public Key  $ PK_{Revocation} $  and the domain parameters D. Each Document Verifier randomly chooses a Sector Private Key  $ SK_{Sector} $  for every subordinated sector and calculates the Sector Public Key as  $ PK_{Sector} = \mathbf{KA}(SK_{Sector}, PK_{Revocation}, D) $ .

<!-- page: 15 -->

![Figure](images/image_000002_ea7c99b76eff8ed6.png)

To revoke an MRTD chip a revocation request is sent to the CVCA containing the Restricted Identification Public Key  $ PK_{ID} $ . The sector-specific identities are calculated as follows:

1. The CVCA calculates  $ PK_{ID}^{Revocation}=KA(SK_{Revocation}, PK_{ID}, D) $  using its private key  $ SK_{Revocation} $  and the Restricted Identification Public Key  $ PK_{ID} $  received with the revocation request. The transformed public key  $ PK_{ID}^{Revocation} $  is forwarded to all subordinated Document Verifiers.

2. Each Document Verifier calculates the sector-specific identifier for all subordinated sectors. For each sector the Document Verifier calculates

$$
I _ {I D} ^ {S e c t o r} = \mathbf {H} \left(\mathbf {K A} \left(S K _ {S e c t o r}, P K _ {I D} ^ {R e v o c a t i o n}, D\right)\right)
$$

using the corresponding Sector Private Key  $ SK_{Sector} $  and the received public key  $ PK_{ID}^{Revocation} $  of the MRTD chip to be revoked. The sector-specific identifier  $ I_{ID}^{Sector} $  is then forwarded to the terminals of the corresponding sector.

## 2.7.4 Validity Period

In contrast to the Terminal Key Pair (for Terminal Authentication), the Sector Key Pair is valid for a long time and MUST be chosen appropriately.

<!-- page: 16 -->

# 2.7.5 Migrating Terminals

To migrate a terminal from one Document Verifier to another Document Verifier, the sector key pair of the terminal MUST be transferred securely to the new Document Verifier.

Note: Migrating a terminal to a Document Verifier supervised by another CVCA is not possible.

<!-- page: 17 -->

# A. ASN.1 Specifications (Normative)

The object identifiers used in the following appendices are contained in the subtree of bsi-de:

bsi-de OBJECT IDENTIFIER ::= {
    itu-t(0) identified-organization(4) etsi(0)
    reserved(127) etsi-identified-organization(0) 7
}

## A.1. Information on Supported Security Protocols

The ASN.1 data structure SecurityInfos SHALL be provided by the MRTD chip to indicate supported security protocols. The data structure is specified as follows:

SecurityInfos ::= SET OF SecurityInfo
SecurityInfo ::= SEQUENCE {
protocol OBJECT IDENTIFIER,
requiredData ANY DEFINED BY protocol,
optionalData ANY DEFINED BY protocol OPTIONAL
}

The elements contained in a SecurityInfo data structure have the following meaning:

- The object identifier protocol identifies the supported protocol.

- The open type requiredData contains protocol specific mandatory data.

- The open type optionalData contains protocol specific optional data.

### A.1.1. Supported Protocols

The ASN.1 specifications for the protocols provided in this specification are described in the following.

Note: MRTD chips implemented according to Version 1.0.x of this specification will only provide a ChipAuthenticationPublicKeyInfo.

In this case the terminal SHOULD assume the following:

• The MRTD chip supports Chip Authentication in version 1.

• The MRTD chip may support Terminal Authentication in version 1.

To determine whether or not sensitive data protected by Terminal Authentication is stored on the MRTD chip, the terminal may consult the Document Security Object and the elementary file EF.CVCA.

#### A.1.1.1. PACE

To indicate support for PACE SecurityInfos may contain the following entries:

- At least one PACEInfo using a standardized domain parameter MUST be present.

- For each supported set of explicit domain parameters a PACEDomainParameterInfo MUST be present.

<!-- page: 18 -->

PACEInfo: This data structure provides detailed information on an implementation of PACE.

- The object identifier protocol SHALL identify the algorithms to be used (i.e. key agreement, symmetric cipher and MAC).

- The integer version SHALL identify the version of the protocol. Version 1 is deprecated and it is RECOMMENDED to only use version 2.

- The integer parameterId is used to indicate the domain parameter identifier. It MUST be used if the MRTD chip uses standardized domain parameters (cf. Table 4) or provides multiple explicit domain parameters for PACE.

id-PACE OBJECT IDENTIFIER ::= {
    bsi-de protocols(2) smartcard(2) 4
}
id-PACE-DH-GM OBJECT IDENTIFIER ::= {id-PACE 1}
id-PACE-DH-GM-3DES-CBC-CBC OBJECT IDENTIFIER ::= {id-PACE-DH-GM 1}
id-PACE-DH-GM-AES-CBC-CMAC-128 OBJECT IDENTIFIER ::= {id-PACE-DH-GM 2}
id-PACE-DH-GM-AES-CBC-CMAC-192 OBJECT IDENTIFIER ::= {id-PACE-DH-GM 3}
id-PACE-DH-GM-AES-CBC-CMAC-256 OBJECT IDENTIFIER ::= {id-PACE-DH-GM 4}
id-PACE-ECDH-GM OBJECT IDENTIFIER ::= {id-PACE 2}
id-PACE-ECDH-GM-3DES-CBC-CBC OBJECT IDENTIFIER ::= {id-PACE-ECDH-GM 1}
id-PACE-ECDH-GM-AES-CBC-CMAC-128 OBJECT IDENTIFIER ::= {id-PACE-ECDH-GM 2}
id-PACE-ECDH-GM-AES-CBC-CMAC-192 OBJECT IDENTIFIER ::= {id-PACE-ECDH-GM 3}
id-PACE-ECDH-GM-AES-CBC-CMAC-256 OBJECT IDENTIFIER ::= {id-PACE-ECDH-GM 4}
id-PACE-DH-IM OBJECT IDENTIFIER ::= {id-PACE 3}
id-PACE-DH-IM-3DES-CBC-CBC OBJECT IDENTIFIER ::= {id-PACE-DH-IM 1}
id-PACE-DH-IM-AES-CBC-CMAC-128 OBJECT IDENTIFIER ::= {id-PACE-DH-IM 2}
id-PACE-DH-IM-AES-CBC-CMAC-192 OBJECT IDENTIFIER ::= {id-PACE-DH-IM 3}
id-PACE-DH-IM-AES-CBC-CMAC-256 OBJECT IDENTIFIER ::= {id-PACE-DH-IM 4}
id-PACE-ECDH-IM OBJECT IDENTIFIER ::= {id-PACE 4}
id-PACE-ECDH-IM-3DES-CBC-CBC OBJECT IDENTIFIER ::= {id-PACE-ECDH-IM 1}
id-PACE-ECDH-IM-AES-CBC-CMAC-128 OBJECT IDENTIFIER ::= {id-PACE-ECDH-IM 2}
id-PACE-ECDH-IM-AES-CBC-CMAC-192 OBJECT IDENTIFIER ::= {id-PACE-ECDH-IM 3}
id-PACE-ECDH-IM-AES-CBC-CMAC-256 OBJECT IDENTIFIER ::= {id-PACE-ECDH-IM 4}
PACEInfo ::= SEQUENCE {
protocol OBJECT IDENTIFIER {
id-PACE-DH-GM-3DES-CBC-CBC |
id-PACE-DH-GM-AES-CBC-CMAC-128 |
id-PACE-DH-GM-AES-CBC-CMAC-192 |
id-PACE-DH-GM-AES-CBC-CMAC-256 |
id-PACE-ECDH-GM-3DES-CBC-CBC |
id-PACE-ECDH-GM-AES-CBC-CMAC-128 |
id-PACE-ECDH-GM-AES-CBC-CMAC-192 |
id-PACE-ECDH-GM-AES-CBC-CMAC-256 |
id-PACE-DH-IM-3DES-CBC-CBC |
id-PACE-DH-IM-AES-CBC-CMAC-128 |
id-PACE-DH-IM-AES-CBC-CMAC-192 |
id-PACE-DH-IM-AES-CBC-CMAC-256 |
id-PACE-ECDH-IM-3DES-CBC-CBC |
id-PACE-ECDH-IM-AES-CBC-CMAC-128 |
id-PACE-ECDH-IM-AES-CBC-CMAC-192 |
id-PACE-ECDH-IM-AES-CBC-CMAC-256),
version INTEGER, -- SHOULD be 2
parameterId INTEGER OPTIONAL

<!-- page: 19 -->

}

PACEDomainParameterInfo: This data structure provides one set of explicit domain parameters for PACE of the MRTD chip.

- The object identifier protocol SHALL identify the type of the domain parameters (i.e. DH or ECDH).

- The sequence domainParameter SHALL contain the domain parameters.

- The integer parameterId MAY be used to indicate the local domain parameter identifier. It MUST be used if the MRTD chip provides multiple explicit domain parameters for PACE.

PACEDomainParameterInfo ::= SEQUENCE {
    protocol OBJECT IDENTIFIER(
    id-PACE-DH-GM |
    id-PACE-ECDH-GM |
    id-PACE-DH-IM |
    id-PACE-ECDH-IM),
    domainParameter AlgorithmIdentifier,
    parameterId INTEGER OPTIONAL
}

## A.1.1.2. Chip Authentication

To indicate support for Chip Authentication SecurityInfos may contain the following entries:

- At least one ChipAuthenticationPublicKeyInfo MUST be present.

- At least one ChipAuthenticationInfo MUST be present.

- At least one ChipAuthenticationDomainParameterInfo MUST be present for Chip Authentication in version 2.

If more than one Chip Authentication Public Key is present the optional keyId MUST be used in all three data structures to indicate the local key identifier. All public keys MUST have different domain parameters.

ChipAuthenticationInfo: This data structure provides detailed information on an implementation of Chip Authentication.

- The object identifier protocol SHALL identify the algorithms to be used (i.e. key agreement, symmetric cipher and MAC).

- The integer version SHALL identify the version of the protocol. Currently, versions 1 and 2 are supported.

- The integer keyId MAY be used to indicate the local key identifier. It MUST be used if the MRTD chip provides multiple public keys for Chip Authentication.

id-CA OBJECT IDENTIFIER ::= {
    bsi-de protocols(2) smartcard(2) 3
}
id-CA-DH OBJECT IDENTIFIER ::= {id-CA 1}
id-CA-DH-3DES-CBC-CBC OBJECT IDENTIFIER ::= {id-CA-DH 1}
id-CA-DH-AES-CBC-CMAC-128 OBJECT IDENTIFIER ::= {id-CA-DH 2}

<!-- page: 20 -->

id-CA-DH-AES-CBC-CMAC-192 OBJECT IDENTIFIER ::= {id-CA-DH 3}
id-CA-DH-AES-CBC-CMAC-256 OBJECT IDENTIFIER ::= {id-CA-DH 4}
id-CA-ECDH OBJECT IDENTIFIER ::= {id-CA 2}
id-CA-ECDH-3DES-CBC-CBC OBJECT IDENTIFIER ::= {id-CA-ECDH 1}
id-CA-ECDH-AES-CBC-CMAC-128 OBJECT IDENTIFIER ::= {id-CA-ECDH 2}
id-CA-ECDH-AES-CBC-CMAC-192 OBJECT IDENTIFIER ::= {id-CA-ECDH 3}
id-CA-ECDH-AES-CBC-CMAC-256 OBJECT IDENTIFIER ::= {id-CA-ECDH 4}
ChipAuthenticationInfo ::= SEQUENCE {
protocol OBJECT IDENTIFIER(
    id-CA-DH-3DES-CBC-CBC |
    id-CA-DH-AES-CBC-CMAC-128 |
    id-CA-DH-AES-CBC-CMAC-192 |
    id-CA-DH-AES-CBC-CMAC-256 |
    id-CA-ECDH-3DES-CBC-CBC |
    id-CA-ECDH-AES-CBC-CMAC-128 |
    id-CA-ECDH-AES-CBC-CMAC-192 |
    id-CA-ECDH-AES-CBC-CMAC-256),
    version INTEGER, -- MUST be 1 for CAv1 or 2 for CAv2
    keyId INTEGER OPTIONAL
}

ChipAuthenticationDomainParameterInfo: This data structure provides one set of domain parameters for Chip Authentication version 2 of the MRTD chip.

- The object identifier protocol SHALL identify the type of the domain parameters (i.e. DH or ECDH).

- The sequence domainParameter SHALL contain the domain parameters.

- The integer keyId MAY be used to indicate the local key identifier. It MUST be used if the MRTD chip provides multiple public keys for Chip Authentication.

ChipAuthenticationDomainParameterInfo ::= SEQUENCE {
protocol OBJECT IDENTIFIER(id-CA-DH | id-CA-ECDH),
domainParameter AlgorithmIdentifier,
keyId INTEGER OPTIONAL
}

ChipAuthenticationPublicKeyInfo: This data structure provides a public key for Chip Authentication of the MRTD chip.

- The object identifier protocol SHALL identify the type of the public key (i.e. DH or ECDH).

- The sequence chipAuthenticationPublicKey SHALL contain the public key in encoded form.

- The integer keyId MAY be used to indicate the local key identifier. It MUST be used if the MRTD chip provides multiple public keys for Chip Authentication.

id-PK OBJECT IDENTIFIER ::= {
    bsi-de protocols(2) smartcard(2) 1
}
id-PK-DH OBJECT IDENTIFIER ::= {id-PK 1}
id-PK-ECDH OBJECT IDENTIFIER ::= {id-PK 2}
ChipAuthenticationPublicKeyInfo ::= SEQUENCE {

<!-- page: 21 -->

protocol OBJECT IDENTIFIER(id-PK-DH | id-PK-ECDH), chipAuthenticationPublicKey SubjectPublicKeyInfo, keyId INTEGER OPTIONAL
}

## A.1.1.3. Terminal Authentication

To indicate support for Terminal Authentication SecurityInfos may contain the following entry:

- At least one TerminalAuthenticationInfo SHOULD be present.

TerminalAuthenticationInfo: This data structure provides detailed information on an implementation of Terminal Authentication.

- The object identifier protocol SHALL identify the general Terminal Authentication Protocol as the specific protocol may change over time.

- The integer version SHALL identify the version of the protocol. Currently, versions 1 and 2 are supported.

- The sequence efCVCA MAY be used in version 1 to indicate a (short) file identifier of the file EF.CVCA. It MUST be used, if the default (short) file identifier is not used.

id-TA OBJECT IDENTIFIER ::= {
    bsi-de protocols(2) smartcard(2) 2
}
id-TA-RSA OBJECT IDENTIFIER ::= {id-TA 1}
id-TA-RSA-v1-5-SHA-1 OBJECT IDENTIFIER ::= {id-TA-RSA 1}
id-TA-RSA-v1-5-SHA-256 OBJECT IDENTIFIER ::= {id-TA-RSA 2}
id-TA-RSA-PSS-SHA-1 OBJECT IDENTIFIER ::= {id-TA-RSA 3}
id-TA-RSA-PSS-SHA-256 OBJECT IDENTIFIER ::= {id-TA-RSA 4}
id-TA-RSA-v1-5-SHA-512 OBJECT IDENTIFIER ::= {id-TA-RSA 5}
id-TA-RSA-PSS-SHA-512 OBJECT IDENTIFIER ::= {id-TA-RSA 6}
id-TA-ECDSA OBJECT IDENTIFIER ::= {id-TA 2}
id-TA-ECDSA-SHA-1 OBJECT IDENTIFIER ::= {id-TA-ECDSA 1}
id-TA-ECDSA-SHA-224 OBJECT IDENTIFIER ::= {id-TA-ECDSA 2}
id-TA-ECDSA-SHA-256 OBJECT IDENTIFIER ::= {id-TA-ECDSA 3}
id-TA-ECDSA-SHA-384 OBJECT IDENTIFIER ::= {id-TA-ECDSA 4}
id-TA-ECDSA-SHA-512 OBJECT IDENTIFIER ::= {id-TA-ECDSA 5}
TerminalAuthenticationInfo ::= SEQUENCE {
protocol OBJECT IDENTIFIER(id-TA),
version INTEGER, -- MUST be 1 for TAv1 or 2 for TAv2
efCVCA FileID OPTIONAL -- MUST NOT be used for version 2
}
FileID ::= SEQUENCE {
    fid OCTET STRING (SIZE(2)),
    sfid OCTET STRING (SIZE(1)) OPTIONAL
}

## A.1.1.4. Restricted Identification

To indicate support for Restricted Identification SecurityInfos may contain the following entry:

<!-- page: 22 -->

- At least one RestrictedIdentificationInfo MUST be present.

- At most one RestrictedIdentificationDomainParameterInfo MAY be present.

RestrictedIdentificationInfo: This data structure provides detailed information on an implementation of Restricted Identification.

- The object identifier protocol SHALL identify the algorithms to be used (i.e. key agreement).

- The integer version SHALL identify the version of the protocol. Currently, only version 1 is supported.

- The integer keyId SHALL identify the private key to be used.

- The boolean authorizedOnly SHALL indicate whether explicit authorization is REQUIRED to use the corresponding secret key.

- The integer maxKeyLen MAY be used to indicate the maximum length of the supported sector specific public keys.

id-RI OBJECT IDENTIFIER ::= {
    bsi-de protocols(2) smartcard(2) 5
}

id-RI-DH OBJECT IDENTIFIER ::= {id-RI 1}
id-RI-DH-SHA-1 OBJECT IDENTIFIER ::= {id-RI-DH 1}
id-RI-DH-SHA-224 OBJECT IDENTIFIER ::= {id-RI-DH 2}
id-RI-DH-SHA-256 OBJECT IDENTIFIER ::= {id-RI-DH 3}
id-RI-DH-SHA-384 OBJECT IDENTIFIER ::= {id-RI-DH 4}
id-RI-DH-SHA-512 OBJECT IDENTIFIER ::= {id-RI-DH 5}
id-RI-ECDH OBJECT IDENTIFIER ::= {id-RI 2}
id-RI-ECDH-SHA-1 OBJECT IDENTIFIER ::= {id-RI-ECDH 1}
id-RI-ECDH-SHA-224 OBJECT IDENTIFIER ::= {id-RI-ECDH 2}
id-RI-ECDH-SHA-256 OBJECT IDENTIFIER ::= {id-RI-ECDH 3}
id-RI-ECDH-SHA-384 OBJECT IDENTIFIER ::= {id-RI-ECDH 4}
id-RI-ECDH-SHA-512 OBJECT IDENTIFIER ::= {id-RI-ECDH 5}

RestrictedIdentificationInfo ::= SEQUENCE {
protocol OBJECT IDENTIFIER(
    id-RI-DH-SHA-1 |
    id-RI-DH-SHA-224 |
    id-RI-DH-SHA-256 |
    id-RI-DH-SHA-384 |
    id-RI-DH-SHA-512 |
    id-RI-ECDH-SHA-1 |
    id-RI-ECDH-SHA-224 |
    id-RI-ECDH-SHA-256 |
    id-RI-ECDH-SHA-384 |
    id-RI-ECDH-SHA-512),
params ProtocolParams,
maxKeyLen INTEGER OPTIONAL
}
ProtocolParams ::= SEQUENCE {
    version INTEGER, -- MUST be 1
    keyId INTEGER,
    authorizedOnly BOOLEAN

<!-- page: 23 -->

}

RestrictedIdentificationDomainParameterInfo: This data structure provides the set of domain parameters that have been used for the generation of the public key  $ PK_{ID} $  for revocation of the MRTD chip.

- The object identifier protocol SHALL identify the type of the domain parameters (i.e. DH or ECDH).

- The sequence domainParameter SHALL contain the domain parameters.

RestrictedIdentificationDomainParameterInfo ::= SEQUENCE {
    protocol OBJECT IDENTIFIER(id-RI-DH | id-RI-ECDH),
    domainParameter AlgorithmIdentifier
}

## A.1.1.5. CardInfoLocator (Part 2-documents only)

To provide information about card capabilities and the structure of the card SecurityInfos may contain the following entry:

• Exactly one CardInfoLocator SHOULD be present.

CardInfoLocator: This data structure provides detailed information where to retrieve the CardInfo file [5].

- The string url SHALL define the location that provides the most recent CardInfo file for the respective MRTD type and version.

- The sequence efCardInfo MAY be used to indicate a (short) file identifier of the file EF.CardInfo.

id=CI OBJECT IDENTIFIER ::= {
    bsi-de protocols(2) smartcard(2) 6
}
CardInfoLocator ::= SEQUENCE {
    protocol OBJECT IDENTIFIER(id=CI),
    url IA5string,
    efCardInfo FileID OPTIONAL
}
FileID ::= SEQUENCE {
    fid OCTET STRING (SIZE(2)),
    sfid OCTET STRING (SIZE(1)) OPTIONAL
}

## A.1.1.6. eIDSecurityInfo (Part 2-documents only)

To protect data stored in the eID application SecurityInfos may contain the following entry:

• Exactly one eIDSecurityInfo SHOULD be present.

eIDSecurityInfo: This data structure provides hash values of selected data groups of the eID application.

- The sequence eIDSecurityObject SHALL define the hash values of selected data groups.

<!-- page: 24 -->

- The sequence eIDVersionInfo MAY be used to identify the version of the eID-application.

id-eIDSecurity OBJECT IDENTIFIER ::= {
    bsi-de protocols(2) smartcard(2) 7
}
eIDSecurityInfo ::= SEQUENCE {
    protocol OBJECT IDENTIFIER(id-eIDSecurity),
    eIDSecurityObject EIDSecurityObject,
    eIDVersionInfo EIDVersionInfo OPTIONAL
}
EIDSecurityObject ::= SEQUENCE {
    hashAlgorithm AlgorithmIdentifier,
    dataGroupHashValues SEQUENCE OF DataGroupHash
}
DataGroupHash ::= SEQUENCE {
    dataGroupNumber INTEGER,
    dataGroupHashValue OCTET STRING
}
EIDVersionInfo ::= SEQUENCE {
    eIDVersion PrintableString,
    unicodeVersion PrintableString
}

## A.1.1.7. PrivilegedTerminalInfo (Part 2-documents only)

To provide additional information about Chip Authentication keys restricted to privileged terminals SecurityInfos may contain the following entry:

- Exactly one PrivilegedTerminalInfo MUST be present, if some Chip Authentication keys are only available to privileged terminals.

PrivilegedTerminalInfo: This data structure provides SecurityInfos related to Chip Authentication using chip-individual keys that are only available to privileged terminals.

- The set privilegedTerminalInfos SHALL encapsulate SecurityInfos corresponding to Chip Authentication keys that are only available to privileged terminals.

id-PT OBJECT IDENTIFIER ::= {
    bsi-de protocols(2) smartcard(2) 8
}
PrivilegedTerminalInfo ::= SEQUENCE {
    protocol OBJECT IDENTIFIER(id-PT),
    privilegedTerminalInfos SecurityInfos
}

## A.1.1.8. Other Protocols

SecurityInfos MAY contain references to protocols that are not contained in this specification (including Active Authentication and Basic Access Control).

<!-- page: 25 -->

<table><tr><td>File Name</td><td>EF.CardAccess</td><td>EF.CardSecurity</td><td>EF.ChipSecurity</td></tr><tr><td>File ID</td><td>0x011C</td><td>0x011D</td><td>0x011B</td></tr><tr><td>Short File ID</td><td>0x1C</td><td>0x1D</td><td>0x1B</td></tr><tr><td>Read Access</td><td>ALWAYS</td><td>PACE (m) + TA[IS, AT, ST] (o)</td><td>PACE+TA[IS or privileged AT]</td></tr><tr><td>Write Access</td><td>NEVER</td><td>NEVER</td><td>NEVER</td></tr><tr><td>Size</td><td>variable</td><td>variable</td><td>variable</td></tr><tr><td>Content</td><td>DER encoded SecurityInfos</td><td>DER encoded SignedData</td><td>DER encoded SignedData</td></tr></table>

Table 2: Elementary Files CardAccess, CardSecurity and ChipSecurity

# A.1.2. Storage on the Chip

The MRTD chip SHALL provide SecurityInfos in the following transparent elementary files contained in the master file (cf. Table 2):

- CardAccess (CONDITIONAL)

SHALL be present if PACE, Chip Authentication version 2 and/or Terminal Authentication version 2 are implemented by the chip. SHALL be readable by all terminals.

- CardSecurity (CONDITIONAL)

SHALL be present if Chip Authentication version 2, Terminal Authentication version 2 or Restricted Identification are implemented by the chip. Read access to CardSecurity SHALL be restricted to terminals having successfully performed PACE and MAY be further restricted to authenticated terminals.

- ChipSecurity (OPTIONAL)

Read access to ChipSecurity SHALL be restricted to authenticated privileged terminals. If this optional file is available, all privacy-relevant SecurityInfos SHOULD be stored in ChipSecurity and SHOULD NOT be included in CardSecurity.

If PACE according [10], Terminal Authentication version 1 or Chip Authentication version 1 are implemented, the MRTD chip SHALL provide SecurityInfos in the elementary file DG14 contained in the ePassport application.

## A.1.2.1. CardAccess (CONDITIONAL)

If present, the file CardAccess shall contain the relevant SecurityInfos that are required to access applications:

<!-- page: 26 -->

- PACEInfo (REQUIRED)

- PACEDomainParameterInfo (CONDITIONAL)

- This structure(s) MUST be present if explicit domain parameters are used.

- ChipAuthenticationInfo (CONDITIONAL)

This structure(s) MUST be present if Chip Authentication in version 2 is supported and read access to CardSecurity is restricted to authenticated terminals.

- ChipAuthenticationDomainParameterInfo (CONDITIONAL)

This structure(s) MUST be present if Chip Authentication in version 2 is supported and read access to CardSecurity is restricted to authenticated terminals.

- TerminalAuthenticationInfo (CONDITIONAL)

This structure MUST be present if Terminal Authentication in version 2 is supported.

- CardInfoLocator (RECOMMENDED)

- PrivilegedTerminalInfo (CONDITIONAL)

This structure MUST be present if some Chip Authentication version 2 keys are only available to privileged terminals and read access to CardSecurity is restricted to authenticated terminals.

- It SHALL encapsulate the corresponding SecurityInfos, i.e. for each Chip Authentication key that is restricted to privileged terminals a ChipAuthenticationInfo and ChipAuthenticationDomainParameterInfo MUST be included referencing the key identifier.

## A.1.2.2. CardSecurity (CONDITIONAL)

If present, the file CardSecurity

• SHALL contain the signed SecurityInfos supported by the MRTD chip,

- SHALL contain all SecurityInfos contained in CardAccess except PrivilegedTerminalInfo,

- if some Chip Authentication version 2 keys are only available to privileged terminals and no PrivilegedTerminalInfo is contained in CardAccess, SHALL contain a PrivilegedTerminalInfo, which encapsulates the corresponding SecurityInfos, and

- SHALL contain the corresponding ChipAuthenticationPublicKeyInfo for each key referenced by a ChipAuthenticationInfo (excluding keys encapsulated in PrivilegedTerminalInfo). Generation-specific keys SHOULD be used instead of chip-individual keys.

It is RECOMMENDED that eIDSecurityInfo is not used in this file.

## A.1.2.3. ChipSecurity (OPTIONAL)

If present, the file ChipSecurity

<!-- page: 27 -->

• SHALL contain the signed SecurityInfos supported by the MRTD chip,

• SHALL contain all SecurityInfos contained in CardAccess, and

- SHALL contain the corresponding ChipAuthenticationPublicKeyInfo for each key referenced by a ChipAuthenticationInfo. For each ChipAuthenticationInfo encapsulated in PrivilegedTerminalInfo, the corresponding ChipAuthenticationPublicKeyInfo MUST also be included in PrivilegedTerminalInfo. All keys encapsulated in PrivilegedTerminalInfo SHOULD be chip-individual keys.

It is RECOMMENDED that eIDSecurityInfo is used to provide hashes of (static) data groups related to personal data of the holder.

## A.1.2.4. ePassport DG14 (CONDITIONAL)

If PACE according to [10], Terminal Authentication version 1 or Chip Authentication version 1 are implemented by the chip, the MRTD chip SHALL also provide SecurityInfos in data group DG14 of the ePassport application. It is RECOMMENDED that DG14 and ChipSecurity (if present) contain the same keys.

## A.1.2.5. Signature Format for CardSecurity and ChipSecurity

The files CardSecurity and ChipSecurity SHALL be implemented as SignedData according to [7] with content type SecurityInfos. The Security Objects SHALL be signed by the Document Signer. The Document Signer Certificate MUST be included in SignedData. The following Object Identifier SHALL be used to identify the content type:

id=SecurityObject OBJECT IDENTIFIER ::= {
    bsi-de applications(3) eID(2) 1
}

The data structure SignedData is defined as follows; more details can be found in [7]:

SignedData ::= SEQUENCE{
    version CMSVersion,
    digestAlgorithms DigestAlgorithmIdentifiers,
    encapContentInfo EncapsulatedContentInfo,
    certificates [0] IMPLICIT CertificateSet OPTIONAL,
    crls [1] IMPLICIT RevocationInfoChoices OPTIONAL
    signerInfos SignerInfos
}
DigestAlgorithmIdentifiers ::= SET OF DigestAlgorithmIdentifier
EncapsulatedContentInfo ::= SEQUENCE {
    eContentType ContentType,
    eContent [0] EXPLICIT OCTET STRING OPTIONAL
}

<!-- page: 28 -->

<table><tr><td>Algorithm / Format</td><td>DH</td><td>ECDH</td></tr><tr><td>Key Agreement Algorithm</td><td>PKCS#3 [27]</td><td>ECKA [3]</td></tr><tr><td>X.509 Public Key Format</td><td>X9.42 [1]</td><td>ECC [3]</td></tr><tr><td>TLV Public Key Format</td><td>TLV, cf. Appendix D.3.2</td><td>TLV, cf. Appendix D.3.3</td></tr><tr><td>Public Key Compression</td><td>SHA-1 [23]</td><td>X-Coordinate</td></tr><tr><td>Ephemeral Public Key Validation</td><td>RFC 2631 [26]</td><td>ECC [3]</td></tr></table>

Table 3: Algorithms and Formats for Key Agreement

ContentType ::= OBJECT IDENTIFIER
SignerInfos ::= SET OF SignerInfo
SignerInfo ::= SEQUENCE {
    version CMSVersion,
    sid SignerIdentifier,
    digestAlgorithm DigestAlgorithmIdentifier,
    signatureAlgorithm SignatureAlgorithmIdentifier,
    signature SignatureValue
}
SignerIdentifier ::= CHOICE {
    issuerAndSerialNumber IssuerAndSerialNumber,
    subjectKeyIdentifier [0] SubjectKeyIdentifier
}
SignatureValue ::= OCTET STRING

## A.2. Key Agreement

PACE, Chip Authentication, and Restricted Identification are based on key agreement protocols. This appendix specifies the general algorithms, formats and protocols.

### A.2.1. Domain Parameters

With the exception of domain parameters contained in PACEInfo, all domain parameters SHALL be provided as AlgorithmIdentifier, the data structure is defined as follows; more details can be found in [6]:

AlgorithmIdentifier ::= SEQUENCE {
    algorithm OBJECT IDENTIFIER,
    parameters ANY DEFINED BY algorithm OPTIONAL
}

Within PACEInfo, the ID of standardized domain parameters described in Table 4 SHALL be referenced directly. Explicit domain parameters provided by PACEDomainParameterInfo MUST NOT use those IDs reserved for standardized domain parameters.

<!-- page: 29 -->

# A.2.1.1. Standardized Domain Parameters

Standardized domain parameters described in Table 4 SHOULD be used. The following object identifier SHOULD be used to reference standardized domain parameters in an AlgorithmIdentifier:

standardizedDomainParameters OBJECT IDENTIFIER ::= {
    bsi-de algorithms(1) 2
}

Within an AlgorithmIdentifier this object identifier SHALL reference the ID of the standardized domain parameter as contained in Table 4 as INTEGER.

<table><tr><td>ID</td><td>Name</td><td>Size</td><td>Type</td><td>Reference</td></tr><tr><td>0</td><td>1024-bit MODP Group with 160-bit Prime Order Subgroup</td><td>1024/160</td><td>GFP</td><td>[19]</td></tr><tr><td>1</td><td>2048-bit MODP Group with 224-bit Prime Order Subgroup</td><td>2048/224</td><td>GFP</td><td>[19]</td></tr><tr><td>2</td><td>2048-bit MODP Group with 256-bit Prime Order Subgroup</td><td>2048/256</td><td>GFP</td><td>[19]</td></tr><tr><td>3 - 7</td><td>RFU</td><td></td><td></td><td></td></tr><tr><td>8</td><td>NIST P-192 (secp192r1)</td><td>192</td><td>ECP</td><td>[25], [19]</td></tr><tr><td>9</td><td>BrainpoolP192r1</td><td>192</td><td>ECP</td><td>[20]</td></tr><tr><td>10</td><td>NIST P-224 (secp224r1)*</td><td>224</td><td>ECP</td><td>[25], [19]</td></tr><tr><td>11</td><td>BrainpoolP224r1</td><td>224</td><td>ECP</td><td>[20]</td></tr><tr><td>12</td><td>NIST P-256 (secp256r1)</td><td>256</td><td>ECP</td><td>[25], [19]</td></tr><tr><td>13</td><td>BrainpoolP256r1</td><td>256</td><td>ECP</td><td>[20]</td></tr><tr><td>14</td><td>BrainpoolP320r1</td><td>320</td><td>ECP</td><td>[20]</td></tr><tr><td>15</td><td>NIST P-384 (secp384r1)</td><td>384</td><td>ECP</td><td>[25], [19]</td></tr><tr><td>16</td><td>BrainpoolP384r1</td><td>384</td><td>ECP</td><td>[20]</td></tr><tr><td>17</td><td>BrainpoolP512r1</td><td>512</td><td>ECP</td><td>[20]</td></tr><tr><td>18</td><td>NIST P-521 (secp521r1)</td><td>521</td><td>ECP</td><td>[25], [19]</td></tr><tr><td>19-31</td><td>RFU</td><td></td><td></td><td></td></tr></table>

* This curve cannot be used with the integrated mapping.

Table 4: Standardized Domain Parameters

## A.2.1.2. Explicit Domain Parameters

Explicit domain parameters may be contained in the following structures:

• PACEDomainParameterInfo,

- ChipAuthenticationPublicKeyInfo,

- ChipAuthenticationDomainParameterInfo, and

<!-- page: 30 -->

- RestrictedIdentificationDomainParameterInfo

The object identifier dhpublicnumber or ecPublicKey for DH or ECDH, respectively, SHALL be used to reference explicit domain parameters in an AlgorithmIdentifier:

dhpublicnumber OBJECT IDENTIFIER ::= {
    iso(1) member-body(2) us(840) ansi-x942(10046) number-type(2) 1
}
ecPublicKey OBJECT IDENTIFIER ::= {
    iso(1) member-body(2) us(840) ansi-x962(10045) keyType(2) 1
}

In the case of elliptic curves domain parameters MUST be described explicitly in the ECParameters structure, i.e. named curves and implicit domain parameters MUST NOT be used.

## A.2.1.3. PACE and Chip Authentication

The MRTD chip MAY support more than one set of domain parameters (i.e. the chip may support different algorithms and/or key lengths) for PACE and Chip Authentication version 1 and 2.

- Domain parameters contained in EF.CardAccess, i.e. PACEDomainParameterInfo and ChipAuthenticationDomainParameterInfo (for Chip Authentication version 2), are unprotected and may be insecure. Using insecure domain parameters may lead to attacks, e.g. using insecure domain parameters for PACE will leak the used password.

- MRTD chips MUST support at least one set of standardized domain parameters for PACE and Chip Authentication version 2, if the respective protocols are implemented, as specified in Table 4.

- Terminals MUST NOT use unverified domain parameters for PACE or Chip Authentication version 2, i.e. only standardized domain parameters or domain parameters explicitly known by the terminal to be secure are to be used.

- Domain parameters contained in ChipAuthenticationDomainParameterInfo and ChipAuthenticationPublicKeyInfo are protected by the Security Object.

- Chip Authentication in version 1 MUST provide at least one set of explicit domain parameters.

## A.2.1.4. Restricted Identification

The domain parameters for Restricted Identification are defined by the Document Verifier and MUST be provided together with the Sector Public Key in a public key data object as part of Restricted Identification (cf. Appendix D.3 and Appendix B.4.1). The hash of this public key data object MUST be contained in the Terminal Certificate as Terminal Sector extension (cf. Appendix C.3.2). The MRTD chip MUST verify the Sector Public Key using the Terminal Sector extension.

<!-- page: 31 -->

<table><tr><td>Password</td><td>Encoding</td></tr><tr><td>MRZ</td><td>SHA-1(Serial Number || Date of Birth || Date of Expiry)</td></tr><tr><td>CAN</td><td>Character String (cf. Appendix D.2.1.4)</td></tr><tr><td>PIN</td><td>Character String (cf. Appendix D.2.1.4)</td></tr><tr><td>PUK</td><td>Character String (cf. Appendix D.2.1.4)</td></tr></table>

Table 5: Encoding of Passwords

# A.2.2. Ephemeral Public Keys

## A.2.2.1. PACE and Chip Authentication

The domain parameters contained in PACEFInfo or PACEDomainParameterInfo and ChipAuthenticationDomainParameterInfo or ChipAuthenticationPublicKeyInfo MUST be used by the terminal for the generation of an ephemeral public key for PACE and Chip Authentication version 1/2, respectively. Ephemeral public keys MUST be exchanged as plain public key values. More information on the encoding can be found in Appendix D.3.4.

Note: The validation of ephemeral public keys is RECOMMENDED. For DH, the validation algorithm requires the MRTD chip to have a more detailed knowledge of the domain parameters (i.e. the order of the used subgroup) than usually provided by PKCS#3.

## A.2.2.2. Restricted Identification

For Restricted Identification ephemeral public keys are not used.

## A.2.2.3. Public Key Compression

The terminal's compressed ephemeral public key $\mathbf{Comp}(\widehat{PK_{PCD}})$ as required for Terminal Authentication is defined as follows:

- For DH the compressed ephemeral public key is the SHA-1 hash of the DH public value, i.e. an octet string of fixed length 20.

- For ECDH the compressed ephemeral public key is the x-coordinate of the ECDH public point, i.e. an octet string of fixed length $\lceil \log_{256} P \rceil$.

## A.2.3. Key Derivation Function

Let  $ \mathbf{KDF}_{\mathrm{Enc}}(K,[r])=\mathbf{KDF}(K,[r],1) $ ,  $ \mathbf{KDF}_{\mathrm{MAC}}(K,[r])=\mathbf{KDF}(K,[r],2) $ , be key derivation functions to derive encryption and authentication keys, respectively, from a shared secret K and an optional nonce r. Let  $ \mathbf{KDF}_{\pi}(\pi)=\mathbf{KDF}(f(\pi),3) $ , be a key derivation function to derive encryption keys from a password  $ \pi $ . The encoding of passwords, i.e.  $ K=f(\pi) $  is specified in Table 5.

<!-- page: 32 -->

The key derivation function  $ \mathbf{KDF}(K,[r],c) $ , is defined as follows:

Input: The following inputs are required:

• The shared secret value K (REQUIRED)

• A nonce r (OPTIONAL)

• A 32-bit, big-endian integer counter c (REQUIRED)

Output: An octet string keydata.

Actions: The following actions are performed:

1. keydata = H(K || r || c)

2. Output octet string keydata

The key derivation function  $ \mathbf{KDF}(K,[r],c) $  requires a suitable hash function denoted by  $ \mathbf{H}() $ , i.e. the bit-length of the hash function SHALL be greater or equal to the bit-length of the derived key. The hash value SHALL be interpreted as big-endian byte output.

The nonce r is used for Chip Authentication version 2 only.

Note: The shared secret K is defined as an octet string. If the shared secret is generated with ECKA [3], the x-coordinate of the generated point SHALL be used.

## A.2.3.1. 3DES

To derive 112-bit 3DES [21] keys the hash function SHA-1 [23] SHALL be used and the following additional steps MUST be performed:

- Use octets 1 to 8 of keydata to form keydataA and octets 9 to 16 of keydata to form key-dataB; additional octets are not used.

- Adjust the parity bits of keydataA and keydataB to form correct DES keys (OPTIONAL).

## A.2.3.2. AES

To derive 128-bit AES [22] keys the hash function SHA-1 [23] SHALL be used and the following additional step MUST be performed:

• Use octets 1 to 16 of keydata; additional octets are not used.

To derive 192-bit and 256-bit AES [22] keys SHA-256 [23] SHALL be used. For 192-bit AES keys the following additional step MUST be performed:

• Use octets 1 to 24 of keydata; additional octets are not used.

## A.2.4. Authentication Token

The authentication token used in PACE and Chip Authentication in version 2 SHALL be computed over a public key data object (cf. Appendix D.3) containing the object identifier of the protocol used, i.e. PACE or Chip Authentication (as indicated in MSE:Set AT, cf. Appendix B.11.1), and the

<!-- page: 33 -->

received ephemeral public key using an authentication code and the key  $ K_{MAC} $  derived from the key agreement.

## A.2.4.1. 3DES

3DES [21] SHALL be used in Retail-mode according to ISO/IEC 9797-1 [16] MAC algorithm 3 / padding method 2 with block cipher DES and IV = 0.

## A.2.4.2. AES

AES [22] SHALL be used in CMAC-mode [24] with a MAC length of 8 bytes.

# A.3. PACE

## A.3.1. PACE with DH

For PACE with DH the respective algorithms and formats from Table A.2 and Table 6 MUST be used.

<table><tr><td>OID</td><td>Mapping</td><td>Sym. Cipher</td><td>Key Len</td><td>Secure Messaging</td><td>Auth. Token</td></tr><tr><td>id-PACE-DH-GM-3DES-CBC-CBC</td><td>Generic</td><td>3DES</td><td>112</td><td>CBC / CBC</td><td>CBC</td></tr><tr><td>id-PACE-DH-GM-AES-CBC-CMAC-128</td><td>Generic</td><td>AES</td><td>128</td><td>CBC / CMAC</td><td>CMAC</td></tr><tr><td>id-PACE-DH-GM-AES-CBC-CMAC-192</td><td>Generic</td><td>AES</td><td>192</td><td>CBC / CMAC</td><td>CMAC</td></tr><tr><td>id-PACE-DH-GM-AES-CBC-CMAC-256</td><td>Generic</td><td>AES</td><td>256</td><td>CBC / CMAC</td><td>CMAC</td></tr><tr><td>id-PACE-DH-IM-3DES-CBC-CBC</td><td>Integrated</td><td>3DES</td><td>112</td><td>CBC / CBC</td><td>CBC</td></tr><tr><td>id-PACE-DH-IM-AES-CBC-CMAC-128</td><td>Integrated</td><td>AES</td><td>128</td><td>CBC / CMAC</td><td>CMAC</td></tr><tr><td>id-PACE-DH-IM-AES-CBC-CMAC-192</td><td>Integrated</td><td>AES</td><td>192</td><td>CBC / CMAC</td><td>CMAC</td></tr><tr><td>id-PACE-DH-IM-AES-CBC-CMAC-256</td><td>Integrated</td><td>AES</td><td>256</td><td>CBC / CMAC</td><td>CMAC</td></tr></table>

Table 6: Object Identifiers for PACE with DH

## A.3.2. PACE with ECDH

For PACE with ECDH the respective algorithms and formats from Table A.2 and Table 7 MUST be used.

<!-- page: 34 -->

<table><tr><td>OID</td><td>Mapping</td><td>Sym. Cipher</td><td>Key Len</td><td>Secure Messaging</td><td>Auth. Token</td></tr><tr><td>id-PACE-ECDH-GM-3DES-CBC-CBC</td><td>Generic</td><td>3DES</td><td>112</td><td>CBC / CBC</td><td>CBC</td></tr><tr><td>id-PACE-ECDH-GM-AES-CBC-CMAC-128</td><td>Generic</td><td>AES</td><td>128</td><td>CBC / CMAC</td><td>CMAC</td></tr><tr><td>id-PACE-ECDH-GM-AES-CBC-CMAC-192</td><td>Generic</td><td>AES</td><td>192</td><td>CBC / CMAC</td><td>CMAC</td></tr><tr><td>id-PACE-ECDH-GM-AES-CBC-CMAC-256</td><td>Generic</td><td>AES</td><td>256</td><td>CBC / CMAC</td><td>CMAC</td></tr><tr><td>id-PACE-ECDH-IM-3DES-CBC-CBC</td><td>Integrated</td><td>3DES</td><td>112</td><td>CBC / CBC</td><td>CBC</td></tr><tr><td>id-PACE-ECDH-IM-AES-CBC-CMAC-128</td><td>Integrated</td><td>AES</td><td>128</td><td>CBC / CMAC</td><td>CMAC</td></tr><tr><td>id-PACE-ECDH-IM-AES-CBC-CMAC-192</td><td>Integrated</td><td>AES</td><td>192</td><td>CBC / CMAC</td><td>CMAC</td></tr><tr><td>id-PACE-ECDH-IM-AES-CBC-CMAC-256</td><td>Integrated</td><td>AES</td><td>256</td><td>CBC / CMAC</td><td>CMAC</td></tr></table>

Table 7: Object Identifiers for PACE with ECDH

# A.3.3. Encrypted Nonce

The MRTD chip SHALL randomly and uniformly select the nonce  $ s \in_{R}\{0\ldots2^{l}-1\} $  as a binary bit string of length l, where l is a multiple of the block size in bits of the respective block cipher E() chosen by the MRTD chip.

- The nonce $s$ SHALL be encrypted in CBC mode according to ISO 10116 [12] using the key $K_{\pi} = \mathbf{KDF}_{\pi}(\pi)$ derived from the password $\pi$ and $IV = 0$.

- The nonce $s$ SHALL be converted to a random generator using an algorithm-specific mapping function $\mathbf{Map}$.

Note: Several different algorithms exist for implementing the mapping of the nonce to ephemeral domain parameters. Currently, all specified mappings implementing  $ \widetilde{D}=\mathbf{Map}(D_{PICC},s) $  map the nonce to an ephemeral generator. It is RECOMMENDED to implement the mapping as a randomized function.

# A.3.4. ECDH Mapping

Let G and  $ \widetilde{G} $  be the static and an ephemeral base point on the elliptic curve.

## A.3.4.1. Generic Mapping

The function $\mathbf{Map}: G \mapsto \widetilde{G}$ is defined as $\widetilde{G} = s \cdot G + H$, where $H \in \langle G \rangle$ is chosen s.th. $\log_G H$ is unknown. The point $H$ SHALL be calculated by an anonymous Diffie-Hellman Key Agreement [3].

Note: The key agreement algorithm ECKA prevents small subgroup attacks by using compatible cofactor multiplication.

<!-- page: 35 -->

# A.3.4.2. Integrated Mapping

The Integrated ECDH Mapping is specified by ICAO [10].

# A.3.5. DH Mapping

Let $ g $ and $ \tilde{g} $ be the static and an ephemeral generator.

## A.3.5.1. Generic Mapping

The function Map: $ g \mapsto \tilde{g} $ is defined as $ \tilde{g} = g^s \cdot h $, where $ h \in \langle g \rangle $ is chosen s.th. $ \log_g h $ is unknown. The group element $ h $ SHALL be calculated by an anonymous Diffie-Hellman Key Agreement.

Note: The public key validation method described in RFC 2631 [26] MUST be used to prevent small subgroup attacks.

## A.3.5.2. Integrated Mapping

The Integrated DH Mapping is specified by ICAO [10].

# A.4. Chip Authentication

## A.4.1. Chip Authentication Key Pair

The Chip Authentication Key Pair(s) MUST be stored on the MRTD chip.

- The private key SHALL be stored securely in the MRTD chip's memory.

- The public key SHALL be provided as SubjectPublicKeyInfo in the ChipAuthenticationPublicKeyInfo structure.

- The domain parameters MAY be additionally provided as AlgorithmIdentifier in the ChipAuthenticationDomainParameterInfo structure.

The data structures SubjectPublicKeyInfo and AlgorithmIdentifier are defined as follows; more details can be found in [6]:

SubjectPublicKeyInfo ::= SEQUENCE {
    algorithm AlgorithmIdentifier,
    subjectPublicKey BIT STRING
}
AlgorithmIdentifier ::= SEQUENCE {
    algorithm OBJECT IDENTIFIER,
    parameters ANY DEFINED BY algorithm OPTIONAL
}

The MRTD chip MAY support more than one Chip Authentication Key Pair (i.e. the chip may support different algorithms and/or key lengths). In this case the local key identifier MUST be dis-

<!-- page: 36 -->

closed in the corresponding ChipAuthenticationInfo, ChipAuthenticationPublicKeyInfo, and ChipAuthenticationDomainParameterInfo.

## A.4.2. Chip Authentication with DH

For Chip Authentication with DH the respective algorithms and formats from Table A.2 and Table 8 MUST be used. For Chip Authentication in version 1 PKCS#3 [27] MUST be used instead of X9.42 [1].

<table><tr><td>OID</td><td>Sym. Cipher</td><td>Key Length</td><td>Secure Messaging</td><td>Auth. Token</td></tr><tr><td>id-CA-DH-3DES-CBC-CBC</td><td>3DES</td><td>112</td><td>CBC / CBC</td><td>CBC</td></tr><tr><td>id-CA-DH-AES-CBC-CMAC-128</td><td>AES</td><td>128</td><td>CBC / CMAC</td><td>CMAC</td></tr><tr><td>id-CA-DH-AES-CBC-CMAC-192</td><td>AES</td><td>192</td><td>CBC / CMAC</td><td>CMAC</td></tr><tr><td>id-CA-DH-AES-CBC-CMAC-256</td><td>AES</td><td>256</td><td>CBC / CMAC</td><td>CMAC</td></tr></table>

Table 8: Object Identifiers for Chip Authentication with DH

## A.4.3. Chip Authentication with ECDH

For Chip Authentication with ECDH the respective algorithms and formats from Table A.2 and Table 9 MUST be used.

<table><tr><td>OID</td><td>Sym. Cipher</td><td>Key Length</td><td>Secure Messaging</td><td>Auth. Token</td></tr><tr><td>id-CA-ECDH-3DES-CBC-CBC</td><td>3DES</td><td>112</td><td>CBC / CBC</td><td>CBC</td></tr><tr><td>id-CA-ECDH-AES-CBC-CMAC-128</td><td>AES</td><td>128</td><td>CBC / CMAC</td><td>CMAC</td></tr><tr><td>id-CA-ECDH-AES-CBC-CMAC-192</td><td>AES</td><td>192</td><td>CBC / CMAC</td><td>CMAC</td></tr><tr><td>id-CA-ECDH-AES-CBC-CMAC-256</td><td>AES</td><td>256</td><td>CBC / CMAC</td><td>CMAC</td></tr></table>

Table 9: Object Identifiers for Chip Authentication with ECDH

# A.5. Restricted Identification

## A.5.1. MRTD Chip Private Key

The generation of the private key  $ SK_{ID} $  is out of the scope of this specification. If  $ SK_{ID} $  is generated as encrypted sequential counter or as encrypted document number, the secret encryption key SHALL be generated and stored securely by a third party.

<!-- page: 37 -->

# A.5.2. Sector Public Keys

The Sector Public Keys MUST be generated by a (trusted) third party.

- If the third party MUST be able to link sector-specific identifier across sectors, then the third party SHALL generate Sector Key Pairs and store the Sector Private Keys securely.

- If the third party MUST NOT be able to link sector-specific identifier across sectors, then the third party SHALL generate Sector Public Keys in a way that the corresponding private keys are unknown.

# A.5.3. Restricted Identification with DH

For Restricted Identification with DH the respective algorithms and formats from Table A.2 and Table 10 MUST be used.

<table><tr><td>OID</td><td>Hash</td></tr><tr><td>id-RI-DH-SHA-1</td><td>SHA-1</td></tr><tr><td>id-RI-DH-SHA-224</td><td>SHA-224</td></tr><tr><td>id-RI-DH-SHA-256</td><td>SHA-256</td></tr><tr><td>id-RI-DH-SHA-384</td><td>SHA-384</td></tr><tr><td>id-RI-DH-SHA-512</td><td>SHA-512</td></tr></table>

Table 10: Object Identifiers for Restricted Identification with DH

# A.5.4. Restricted Identification with ECDH

For Restricted Identification with ECDH the respective algorithms and formats from Table A.2 and Table 11 MUST be used. Input to the hash function SHALL be the x-coordinate of the point generated by ECKA [3].

<table><tr><td>OID</td><td>Hash</td></tr><tr><td>id-RI-ECDH-SHA-1</td><td>SHA-1</td></tr><tr><td>id-RI-ECDH-SHA-224</td><td>SHA-224</td></tr><tr><td>id-RI-ECDH-SHA-256</td><td>SHA-256</td></tr><tr><td>id-RI-ECDH-SHA-384</td><td>SHA-384</td></tr><tr><td>id-RI-ECDH-SHA-512</td><td>SHA-512</td></tr></table>

Table 11: Object Identifiers for Restricted Identification with ECDH

<!-- page: 38 -->

# A.6. Terminal Authentication

## A.6.1. Public Key References

Public keys to be used for Terminal Authentication MUST be contained in CV Certificates according to the certificate profile defined in Appendix C.1. Each CV Certificate MUST contain two public key references, a Certificate Holder Reference and a Certification Authority Reference:

Certificate Holder Reference: The Certificate Holder Reference is an identifier for the public key provided in the certificate that SHALL be used to reference this public key.

Certification Authority Reference: The Certification Authority Reference is a reference to the (external) public key of the certification authority that SHALL be used to verify the signature of the certificate.

Note: As a consequence the Certification Authority Reference contained in a certificate MUST be equal to the Certificate Holder Reference in the corresponding certificate of the issuing certification authority.

<table><tr><td></td><td>Encoding</td><td>Length</td></tr><tr><td>Country Code</td><td>ISO 3166-1 ALPHA-2</td><td>2F</td></tr><tr><td>Holder Mnemonic</td><td>ISO/IEC 8859-1</td><td>9V</td></tr><tr><td>Sequence Number</td><td>ISO/IEC 8859-1</td><td>5F</td></tr></table>

F: fixed length (exact number of octets)

V: variable length (up to number of octets)

Table 12: Certificate Holder Reference

The Certificate Holder Reference SHALL consist of the following concatenated elements: Country Code, Holder Mnemonic, and Sequence Number. Those elements MUST be chosen according to Table 12 and the following rules:

### 1. Country Code

The Country Code SHALL be the ISO 3166-1 ALPHA-2 code of the certificate holder's country.

### 2. Holder Mnemonic

The Holder Mnemonic SHALL be assigned as unique identifier as follows:

- The Holder Mnemonic of a CVCA SHALL be assigned by the CVCA itself.

- The Holder Mnemonic of a DV SHALL be assigned by the domestic CVCA.

- The Holder Mnemonic of an IS SHALL be assigned by the supervising DV.

### 3. Sequence Number

The Sequence Number SHALL be assigned by the certificate holder.

<!-- page: 39 -->

- The Sequence Number MUST be numeric or alphanumeric:

- A numeric Sequence Number SHALL consist of the characters “0”...“9”.

- An alphanumeric Sequence Number SHALL consist of the characters “0”...“9” and “A”...“Z”.

- The Sequence Number MAY start with the ISO 3166-1 ALPHA-2 country code of the certifying certification authority, the remaining three characters SHALL be assigned as alphanumeric Sequence Number.

- The Sequence Number MAY be reset if all available Sequence Numbers are exhausted.

## A.6.2. Public Key Import

Public keys imported by the certificate validation procedure (cf. Section 2.5) are either permanently or temporarily stored on the MRTD chip. The MRTD chip SHOULD reject to import a public key, if the Certificate Holder Reference is already known to the MRTD chip.

### A.6.2.1. Permanent Import

Public keys contained in CVCA Link Certificates SHALL be permanently imported by the MRTD chip and MUST be stored securely in the MRTD chip's memory. A permanently imported public key and its metadata SHALL fulfill the following conditions:

- It MAY be overwritten after expiration by a subsequent permanently imported public key.

- Either it MUST be overwritten by a subsequent permanently imported public key with the same Certificate Holder Reference or the import MUST be rejected.

- It MUST NOT be overwritten by a temporarily imported public key.

Note: It is RECOMMENDED to reject to import a public key, if the Certificate Holder Reference is already known to the MRTD chip.

Enabling and disabling a permanently imported public key MUST be an atomic operation.

### A.6.2.2. Temporary Import

Public keys contained in DV and Terminal Certificates SHALL be temporarily imported by the MRTD chip. A temporarily imported public key and its metadata SHALL fulfill the following conditions:

- It SHALL NOT be selectable or usable after a power down of the MRTD chip.

- It MUST remain usable until the subsequent cryptographic operation is successfully completed (i.e. PSO:Verify Certificate or External Authenticate).

- It MAY be overwritten by a subsequent temporarily imported public key.

A terminal MUST NOT make use of any temporarily imported public key but the most recently imported.

<!-- page: 40 -->

<table><tr><td>File Name</td><td>EF.CVCA</td></tr><tr><td>File ID</td><td>0x011C (default)</td></tr><tr><td>Short File ID</td><td>0x1C (default)</td></tr><tr><td>Read Access</td><td>BAC or PACE (conditional to protocol support)</td></tr><tr><td>Write Access</td><td>NEVER (internally updated only)</td></tr><tr><td>Size</td><td>36 bytes (fixed) padded with octets of value 0x00</td></tr><tr><td>Content</td><td>[CARi][||CARi-i][||0x00..00]</td></tr></table>

Table 13: Elementary File EF.CVCA

# A.6.2.3. Imported Metadata

For each permanently or temporarily imported public key the following additional data contained in the certificate (cf. Appendix C.1) MUST be stored:

• Certificate Holder Reference

• Certificate Holder Authorization (effective role and effective authorization)

• Certificate Effective Date

• Certificate Expiration Date

• Certificate Extensions (where applicable)

The calculation of the effective role (CVCA, DV, or Terminal) and the effective authorization of the certificate holder is described in Section 2.6.

Note: The format of the stored data is operating system dependent and out of the scope of this specification.

# A.6.2.4. EF.CVCA

Support for the elementary file EF.CVCA is CONDITIONAL. If the MRTD chip supports Terminal Authentication in version 1 it MUST make the references of CVCA public keys suitable for inspection systems available in a transparent elementary file EF.CVCA contained in the ePassport application as specified in Table 13.

This file SHALL contain a sequence of Certification Authority Reference (CAR) data objects (cf. Appendix D.2) suitable for Terminal Authentication.

- It SHALL contain at most two Certification Authority Reference data objects.

- The most recent Certification Authority Reference SHALL be the first data object in this list.

• The file MUST be padded by appending octets of value 0x00.

The file EF.CVCA has a default file identifier and short file identifier. If the default values cannot be used, the (short) file identifier SHALL be specified in the OPTIONAL parameter efCVCA of the TerminalAuthenticationInfo. If efCVCA is used to indicate the file identifier to be used,

<!-- page: 41 -->

the default file identifier is overridden. If no short file identifier is given in efCVCA, the file EF.CVCA MUST be explicitly selected using the given file identifier.

## A.6.3. Terminal Authentication with RSA

For Terminal Authentication with RSA the following algorithms and formats MUST be used.

### A.6.3.1. Signature Algorithm

RSA [18], [28] as specified in Table 14 SHALL be used. The default parameters to be used with RSA-PSS are defined as follows:

- Hash Algorithm: The hash algorithm is selected according to Table 14.

- Mask Generation Algorithm: MGF1 [18], [28] using the selected hash algorithm.

- Salt Length: Octet length of the output of the selected hash algorithm.

- Trailer Field: 0xBC

### A.6.3.2. Public Key Format

The TLV-Format [15] as described in Appendix D.3.1 SHALL be used.

• The object identifier SHALL be taken from Table 14.

• The bit length of the modulus SHALL be 1024, 1280, 1536, 2048, or 3072.

• The bit length of the exponent SHALL be at most 32.

## A.6.4. Terminal Authentication with ECDSA

For Terminal Authentication with ECDSA the following algorithms and formats MUST be used.

<table><tr><td>OID</td><td>Signature</td><td>Hash</td><td>Parameters</td></tr><tr><td>id-TA-RSA-v1-5-SHA-1</td><td>RSASSA-PKCS1-v1_5</td><td>SHA-1</td><td>N/A</td></tr><tr><td>id-TA-RSA-v1-5-SHA-256</td><td>RSASSA-PKCS1-v1_5</td><td>SHA-256</td><td>N/A</td></tr><tr><td>id-TA-RSA-v1-5-SHA-512</td><td>RSASSA-PKCS1-v1_5</td><td>SHA-512</td><td>N/A</td></tr><tr><td>id-TA-RSA-PSS-SHA-1</td><td>RSASSA-PSS</td><td>SHA-1</td><td>default</td></tr><tr><td>id-TA-RSA-PSS-SHA-256</td><td>RSASSA-PSS</td><td>SHA-256</td><td>default</td></tr><tr><td>id-TA-RSA-PSS-SHA-512</td><td>RSASSA-PSS</td><td>SHA-512</td><td>default</td></tr></table>

Table 14: Object Identifiers for Terminal Authentication with RSA

<!-- page: 42 -->

<table><tr><td>OID</td><td>Signature</td><td>Hash</td></tr><tr><td>id-TA-ECDSA-SHA-1</td><td>ECDSA</td><td>SHA-1</td></tr><tr><td>id-TA-ECDSA-SHA-224</td><td>ECDSA</td><td>SHA-224</td></tr><tr><td>id-TA-ECDSA-SHA-256</td><td>ECDSA</td><td>SHA-256</td></tr><tr><td>id-TA-ECDSA-SHA-384</td><td>ECDSA</td><td>SHA-384</td></tr><tr><td>id-TA-ECDSA-SHA-512</td><td>ECDSA</td><td>SHA-512</td></tr></table>

Table 15: Object Identifiers for Terminal Authentication with ECDSA

# A.6.4.1. Signature Algorithm

ECDSA with plain signature format [3] as specified in Table 15 SHALL be used.

# A.6.4.2. Public Key Format

The TLV-Format [15] as described in Appendix D.3.3 SHALL be used.

• The object identifier SHALL be taken from Table 15.

• The bit length of the curve SHALL be 160, 192, 224, 256, 320, 384 or 512.

• Domain Parameters SHALL be compliant to [3].

# A.6.5. Authenticated Auxiliary Data for Terminal Authentication Version 2

Usage of auxiliary data in Terminal Authentication is CONDITIONAL. It MUST be used if further operations performed by the terminal require authenticated auxiliary data (details can be found in the following sections):

- For age verification, the terminal MUST commit to the required date of birth.

- For document validity verification the terminal MUST commit to the current date.

- For community ID verification the terminal MUST commit to (parts of) the community ID.

<!-- page: 43 -->

Authenticated auxiliary data MUST be structured as specified in Table 16:

- An authentication data object that contains a sequence of discretionary data templates.

• Each discretionary data template contains an object identifier and a discretionary data object. The content of the discretionary data object is defined by the object identifier.

Only after a successful authentication of the terminal the MRTD chip SHALL interpret and make the data contained in the discretionary data object available for further operations.

Note: If the authentication data object contains more than one discretionary data template with the same object identifier, the data of the last discretionary data template SHALL be made available for further operations.

## A.6.5.1. Object Identifier

The following object identifier SHALL be used to identify authenticated auxiliary data:

id-AuxiliaryData OBJECT IDENTIFIER ::= {
    bsi-de applications(3) mrtd(1) 4
}

## A.6.5.2. Age Verification

The following object identifier SHALL be used for age verification:

id-DateOfBirth OBJECT IDENTIFIER ::= {id-AuxiliaryData 1}

The discretionary data object SHALL contain the date of birth encoded as Date (cf. Part 2) that is required by the terminal. The MRTD chip SHALL compare the stored date of birth to the required date of birth. Age Verification is successful if the stored date of birth is not after the required date of birth.

<table><tr><td>Data Object</td></tr><tr><td>Authentication</td></tr><tr><td>Discretionary Data Template</td></tr><tr><td>Object Identifier</td></tr><tr><td>Discretionary Data</td></tr><tr><td>Discretionary Data Template</td></tr><tr><td>Object Identifier</td></tr><tr><td>Discretionary Data</td></tr><tr><td>...</td></tr></table>

Table 16: Authenticated Auxiliary Data

<!-- page: 44 -->

# A.6.5.3. Document Validity Verification

The following object identifier SHALL be used for document validity verification:

id-DateOfExpiry OBJECT IDENTIFIER ::= {id-AuxiliaryData 2}

The discretionary data object SHALL contain the current date of the terminal encoded as Date (cf. Part 2). The MRTD chip SHALL compare the stored date of expiry to the current date. Document Validity Verification is successful if the stored date of expiry is not before the given current date.

# A.6.5.4. Community ID Verification

The following object identifier SHALL be used for community ID verification:

id-CommunityID OBJECT IDENTIFIER ::= {id-AuxiliaryData 3}

The discretionary data object SHALL contain (parts of) the community ID encoded as Octet-String (cf. Part 2). The MRTD chip SHALL compare the leftmost octets of the stored community ID to the transmitted (part of the) requested community ID. Community ID Verification is successful if the leftmost octets of the stored data are identical to the transmitted data.

<!-- page: 45 -->

# B. ISO 7816 Mapping (Normative)

In this Appendix the protocols for PACE, Chip Authentication and Terminal Authentication are mapped to ISO 7816 APDUs (Application Protocol Data Units).

## B.1. PACE

The following sequence of commands SHALL be used to implement PACE. Secure messaging is CONDITIONAL. It MUST be used for the second execution of PACE if the protocol is executed twice:

1. MSE:Set AT

2. General Authenticate

The protocol specific data objects SHALL be exchanged in a chain of General Authenticate commands as shown below:

<table><tr><td>Step</td><td>Description</td><td>Protocol Command Data</td><td>Protocol Response Data</td></tr><tr><td>1.</td><td>Encrypted Nonce</td><td>- Absent2</td><td>0x80 Encrypted Nonce</td></tr><tr><td>2.</td><td>Map Nonce</td><td>0x81 Mapping Data</td><td>0x82 Mapping Data</td></tr><tr><td>3.</td><td>Perform Key Agreement</td><td>0x83 Ephemeral Public Key</td><td>0x84 Ephemeral Public Key</td></tr><tr><td>4.</td><td>Mutual Authentication</td><td>0x85 Authentication Token</td><td>0x86 Authentication Token0x87 Certification Authority Reference (CONDITIONAL)0x88 Certification Authority Reference (CONDITIONAL)</td></tr></table>

The Certificate Authority Reference(s) are REQUIRED if PACE is used with a Certificate Holder Authorization Template, i.e. if PACE is to be followed by Terminal Authentication version 2. In this case the data object 0x87 SHALL contain the most recent Certificate Authority Reference with respect to the terminal type indicated in the Certificate Holder Authorization Template. The data object 0x88 MAY contain the previous Certificate Authority Reference.

Note: The domain parameters for PACE supported by the chip are made available in EF.CardAccess (cf. Appendix A.1.2.). If more than one set of domain parameters is supported, the terminal MUST select the domain parameters to be used within MSE:Set AT.

### B.1.1. Encrypted Nonce

The encrypted nonce (cf. Appendix A.3.3) SHALL be encoded as octet string.

2 This implies an empty Dynamic Authentication Data Object.

<!-- page: 46 -->

# B.1.2. Mapping Data

The exchanged data is specific to the used mapping.

## B.1.2.1. Generic Mapping

The ephemeral public keys (cf. Appendix A.2.2 and Appendix D.3.4) SHALL be encoded as elliptic curve point (ECDH) or unsigned integer (DH).

## B.1.2.2. Integrated Mapping

The Integrated Mapping is specified by ICAO [10].

# B.1.3. Authentication Token

The authentication token (cf. Appendix A.2.4) SHALL be encoded as octet string.

# B.1.4. Certification Authority Reference

The MRTD chip SHALL return the Certificate Authority References of appropriate CVCA public keys stored on the MRTD chip:

- The references MUST by dynamically chosen to suit the terminal type indicated by PACE.

- It SHALL return at most two Certification Authority Reference data objects.

- The most recent Certification Authority Reference SHALL be contained in data object 0x87.

# B.2. Chip Authentication

The following command SHALL be used with secure messaging to implement Chip Authentication in version 1 with 3DES Secure Messaging:

1. MSE:Set KAT

Note: MSE:Set KAT MUST NOT be used for any other algorithms than id-CA-DH-3DES-CBC-CBC and id-CA-ECDH-3DES-CBC-CBC, i.e. Secure Messaging is restricted to 3DES.

The following sequence of commands SHALL be used with secure messaging

• to implement Chip Authentication in version 1 with AES and

• to implement Chip Authentication in version 2.

Additionally, this sequence MAY be used to implement Chip Authentication version 1 with 3DES.

1. MSE:Set AT

2. General Authenticate

<!-- page: 47 -->

The protocol specific data objects SHALL be exchanged with a General Authenticate command as shown below:

<table><tr><td>Step</td><td>Description</td><td>Protocol Command Data</td><td>Protocol Response Data</td></tr><tr><td>1.</td><td>Chip Authentication</td><td>0x80 Ephemeral Public Key</td><td>0x81 Nonce0x82 Authentication Token</td></tr></table>

Note: Support of Protocol Response Data is CONDITIONAL: It MUST be provided for version 2 but MUST NOT be provided for version 1.

Note: The public keys for Chip Authentication supported by the chip are made available in the Security Objects (cf. Appendix A.1.2.). If more than one public key is supported, the terminal MUST select the corresponding private key of the chip to be used within MSE:Set AT.

## B.2.1. Ephemeral Public Key

The ephemeral public keys (cf. Appendix A.2.2 and Appendix D.3.4) SHALL be encoded as elliptic curve point (ECDH) or unsigned integer (DH).

## B.2.2. Nonce

The nonce SHALL be encoded as octet string of size 8 octets.

## B.2.3. Authentication Token

The authentication token (cf. Appendix A.2.4) SHALL be encoded as octet string.

# B.3. Terminal Authentication

The following sequence of commands SHALL be used with secure messaging to implement Terminal Authentication:

1. MSE:Set DST

2. PSO:Verify Certificate

3. MSE:Set AT

4. Get Challenge

5. External Authenticate

Steps 1 and 2 are repeated for every CV certificate to be verified (CVCA Link Certificates, DV Certificate, Terminal Certificate).

For Terminal Authentication in version 2 the MRTD chip MUST in addition support the usage of Get Challenge before step 1, i.e. the MRTD chip MUST keep a generated challenge upon usage by External Authenticate.

<!-- page: 48 -->

# B.4. Restricted Identification

The following sequence of commands SHALL be used with secure messaging to implement Restricted Identification:

1. MSE:Set AT

2. General Authenticate

The protocol specific data objects SHALL be exchanged with General Authenticate commands as shown below, command chaining MUST NOT be used. At least one of the steps MUST be executed:

<table><tr><td>Step</td><td>Description</td><td>Protocol Command Data</td><td>Protocol Response Data</td></tr><tr><td>1.</td><td>Restricted Identification (CONDITIONAL)</td><td>0xA0 1stSector Public Key</td><td>0x81 1stSector-specific Identifier</td></tr><tr><td>2.</td><td>Restricted Identification (CONDITIONAL)</td><td>0xA2 2ndSector Public Key</td><td>0x83 2ndSector-specific Identifier</td></tr></table>

Note: The private keys for Restricted Identification supported by the chip are indicated in the relevant Security Objects (cf. Appendix A.1.2.). If more than one private key is supported, the terminal MUST select the private key to be used within MSE:Set AT.

## B.4.1. Public Key

The Sector Public Key  $ PK_{Sector} $  SHALL be encoded as public key data object without tag 0x7F49 (i.e. 0x7F49 is replaced by 0xA0/0xA2, respectively) (cf. Appendix D.3), the domain parameters MUST be included.

## B.4.2. Sector-specific Identifier

The sector-specific identifier  $ I_{ID}^{Sector} $  SHALL be encoded as octet string.

# B.5. Auxiliary Data Verification

The following application specific command SHALL be used with secure messaging to implement the verification function:

## 1. Verify

The following authenticated auxiliary data MUST have been sent to the MRTD chip as as part of Terminal Authentication:

- For Age Verification the terminal MUST have sent the required date of birth.

- For Document Validity Verification the terminal MUST have sent the current date.

- For Community ID Verification the terminal MUST have sent the (part of the) community ID.

<!-- page: 49 -->

# B.6. PIN Management

## B.6.1. Unblock or Change PIN

The following command SHALL be used with secure messaging to implement unblocking and/or changing of the PIN:

1. Reset Retry Counter

- To set a new PIN and reset the retry counter the terminal SHALL use Reset Retry Counter with the new PIN as data.

• To reset the retry counter the terminal SHALL use Reset Retry Counter with no data.

Usage of the command SHALL be restricted to authorized terminals: Before using this command the terminal must either authenticate as Authentication Terminal with effective authorization for PIN Management or by using PACE with the PUK/PIN.

## B.6.2. Activate or Deactivate PIN

The following command SHALL be used with secure messaging to activate the PIN:

1. Activate

The following command SHALL be used with secure messaging to deactivate the PIN:

1. Deactivate

Usage of the command SHALL be restricted to authorized terminals: Before using this command the terminal must authenticate as Authentication Terminal with effective authorization for PIN Management.

# B.7. eSign Application

Commands for installing, updating, and using the eSign application are out of scope of this specification.

# B.8. Reading Data Groups

The APDUs for selecting and reading EAC-protected data groups already specified by ICAO [8], [9] SHALL be used (i.e. Select File and Read Binary). In accordance with ICAO specifications any unauthorized access to EAC-protected data groups SHALL be denied and the MRTD chip MUST respond with status bytes 0x6982 (“Security status not satisfied”).

<!-- page: 50 -->

# B.9. Extended Length

Depending on the size of the cryptographic objects (e.g. public keys, signatures), APDUs with extended length fields MUST be used to send this data to the MRTD chip. For details on extended length see [13].

## B.9.1. MRTD Chips

For MRTD chips support of extended length is CONDITIONAL. If the cryptographic algorithms and key sizes selected by the issuing state require the use of extended length, the MRTD chips SHALL support extended length. If the MRTD chip supports extended length this MUST be indicated in the ATR/ATS or in EF.ATR/INFO as specified in [13].

## B.9.2. Terminals

For terminals support of extended length is REQUIRED. A terminal SHOULD examine whether or not support for extended length is indicated in the MRTD chip's ATR/ATS or in EF.ATR/INFO before using this option. The terminal MUST NOT use extended length for APDUs other than the following commands unless the exact input and output buffer sizes of the MRTD chip are explicitly stated in the ATR/ATS or in EF.ATR/INFO.

• PSO:Verify Certificate

- MSE:Set KAT

- General Authenticate

• External Authenticate

## B.9.3. Errors

The MRTD chip SHALL indicate extended length errors with status bytes 0x6700.

# B.10. Command Chaining

Command chaining is only used for the General Authenticate command. For details on command chaining see [13].

## B.10.1. MRTD Chips

For MRTD chips support of command chaining is REQUIRED and support for command chaining MUST be indicated in the historical bytes of the ATR/ATS or in the EF.ATR/INFO as specified in [13].

<!-- page: 51 -->

# B.10.2. Terminals

For terminals support of command chaining is REQUIRED. A terminal SHOULD test whether or not the MRTD chip supports command chaining before using this option.

# B.10.3. Errors

If the MRTD chip expects the end of the chain, but receives a command that is not marked as the last command, the MRTD chip SHALL indicate that the last command in a chain was expected with status bytes 0x6883.

# B.11. APDU Specification

In the following the APDUs required to implement the protocols are described. The MRTD chip SHALL implement the APDUs as described but MAY deviate from the description if the APDUs are used in other contexts.

The omitted CLA byte SHALL be set to indicate secure messaging with authenticated header, command chaining and application specific encoding as required by the protocols (cf. Appendix E.1.).

## B.11.1. MSE:Set AT

The command MSE:Set AT is used to select and initialize the following protocols: PACE, Chip Authentication, Terminal Authentication, and Restricted Identification.

<!-- page: 52 -->

<table><tr><td colspan="4">Command</td></tr><tr><td>INS</td><td>0x22</td><td colspan="2">Manage Security Environment</td></tr><tr><td rowspan="3">P1/P2</td><td>0xC1A4</td><td colspan="2">PACE:Set Authentication Template for mutual authentication.</td></tr><tr><td>0x41A4</td><td colspan="2">Chip Authentication / Restricted Identification:Set Authentication Template for internal authentication.</td></tr><tr><td>0x81A4</td><td colspan="2">Terminal Authentication:Set Authentication Template for external authentication.</td></tr><tr><td rowspan="4">Data</td><td>0x80</td><td>Cryptographic mechanism referenceObject Identifier of the protocol to select (value only, Tag 0x06 is omitted). This data object is REQUIRED for all protocols except Terminal Authentication in version 1.</td><td>CONDITIONAL</td></tr><tr><td>0x83</td><td>Reference of a public key / secret keyThis data object is REQUIRED for the following protocols:For PACE to indicate the password to be used:0x01: MRZ0x02: CAN0x03: PIN0x04: PUKFor Terminal Authentication to select the public key of the terminal by its ISO 8859-1 encoded name.</td><td>CONDITIONAL</td></tr><tr><td>0x84</td><td>Reference of a private key / Reference for computing a session keyThis data object is REQUIRED for the following protocols (cf. Appendix A.2):For PACE to indicate the identifier of the domain parameters to be used if the domain parameters are ambiguous, i.e. more than one set of domain parameters is available for PACE.For Chip Authentication to indicate the identifier of the private key to be used if the private key is ambiguous, i.e. more than one private key is available for Chip Authentication.For Restricted Identification to indicate the private key to be used i.e. more than one private key is available for Restricted Identification.</td><td>CONDITIONAL</td></tr><tr><td>0x67</td><td>Auxiliary authenticated dataThis data object is REQUIRED for Terminal Authentication (version 2) if age verification, document validity verification, or community ID verification shall be used.</td><td>CONDITIONAL</td></tr><tr><td>0x91</td><td>Ephemeral Public Key</td><td>CONDITIONAL</td></tr></table>

<!-- page: 53 -->

<table><tr><td></td><td>0x7F4C</td><td>This data object is REQUIRED for Terminal Authentication if the terminal&#x27;s ephemeral public key \( \overline{PK_{PCD}} \) is unknown or ambiguous to the MRTD chip when Terminal Authentication is performed (i.e. version 2). In this case the terminal&#x27;s compressed ephemeral public key Comp (\( \overline{PK_{PCD}} \)) MUST be sent to the MRTD chip. Certificate Holder Authorization Template This data object is REQUIRED for PACE if Terminal Authentication version 2 shall be used after PACE.</td><td>CONDITIONAL</td></tr></table>

Response

<table><tr><td>Data</td><td>-</td><td>Absent</td></tr><tr><td rowspan="3">Status Bytes</td><td>0x9000</td><td>Normal operationThe protocol has been selected and initialized.</td></tr><tr><td>0x6A80</td><td>Incorrect parameters in the command data field• Algorithm not supported or initialization failed.• Terminal Type indicated by Certificate Holder Authorization Template is not authorized to use referenced password. (PACE)</td></tr><tr><td>0x6A88</td><td>Referenced data not foundThe referenced data (i.e. password, private key, public key, domain parameter) is not available.</td></tr><tr><td>PACE</td><td>0x63CX</td><td>WarningThe password has been selected. X indicates the number of remaining verification tries, if not equal to the initial value:X=1: The password is suspended. The password MUST be resumed.X=0: The password is blocked. The password MUST be unblocked.</td></tr><tr><td rowspan="2">PACE</td><td>0x6283</td><td>WarningThe password is deactivated.</td></tr><tr><td>other</td><td>Operating system dependent errorThe initialization of the protocol failed.</td></tr></table>

# Note:

- Some operating systems accept the selection of an unavailable public key and return an error only when the public key is used for the selected purpose.

- Resuming and unblocking a password requires explicitly setting the CAN or the PUK using MSE:Set AT.

## B.11.2. General Authenticate

The command General Authenticate is used to perform the following protocols: PACE, Chip Authentication, and Restricted Identification.

<!-- page: 54 -->

<table><tr><td colspan="4">Command</td></tr><tr><td>INS</td><td>0x86</td><td colspan="2">General Authenticate</td></tr><tr><td>P1/P2</td><td>0x0000</td><td colspan="2">Keys and protocol implicitly known.</td></tr><tr><td>Data</td><td>0x7C</td><td>Dynamic Authentication Data Protocol specific data objects.</td><td>REQUIRED</td></tr><tr><td colspan="4">Response</td></tr><tr><td>Data</td><td>0x7C</td><td>Dynamic Authentication Data Protocol specific data objects.</td><td>REQUIRED</td></tr><tr><td rowspan="11">Status Bytes</td><td>0x9000</td><td>Normal operationThe protocol (step) was successful.</td><td></td></tr><tr><td>0x6300</td><td>Authentication failedThe protocol (step) failed.</td><td></td></tr><tr><td>0x63CX</td><td>Authentication failedThe protocol (step) failed. X indicates the number of remaining verification tries:X=1: The password is suspended. The password MUST be resumed.X=0: The password is blocked. The password MUST be unblocked.</td><td></td></tr><tr><td>0x6982</td><td>Security status not satisfiedThe terminal is not authorized to perform the protocol (e.g. the password is blocked, deactivated, or suspended).</td><td></td></tr><tr><td>0x6983</td><td>Authentication method blockedThe password is blocked.</td><td></td></tr><tr><td>0x6984</td><td>Reference data not usableThe password is deactivated.</td><td></td></tr><tr><td>0x6985</td><td>Conditions of use not satisfiedThe password is suspended.</td><td></td></tr><tr><td>0x6A80</td><td>Incorrect parameters in data fieldProvided data is invalid.</td><td></td></tr><tr><td>other</td><td>Operating system dependent errorThe protocol (step) failed.</td><td></td></tr></table>

Note: The MRTD chip MAY indicate a blocked, deactivated, or suspended password by responding with status bytes 0x6982 instead of using status bytes 0x6983, 0x6984, or 0x6985, respectively.

## B.11.3. MSE:Set KAT

The command MSE:Set KAT is used to perform Chip Authentication version 1 with 3DES.

<!-- page: 55 -->

<table><tr><td colspan="4">Command</td></tr><tr><td>INS</td><td>0x22</td><td colspan="2">Manage Security Environment</td></tr><tr><td>P1/P2</td><td>0x41A6</td><td colspan="2">Set Key Agreement Template for computation.</td></tr><tr><td rowspan="2">Data</td><td>0x91</td><td>Ephemeral Public Key PKPCD (cf. Appendix A.2) encoded as plain public key value.</td><td rowspan="2">REQUIRED CONDITIONAL</td></tr><tr><td>0x84</td><td>Reference of a private key This data object is REQUIRED if the private key is ambiguous, i.e. more than one key pair is available for Chip Authentication (cf. Appendix A.1.1.2 and Appendix A.4.1).</td></tr><tr><td colspan="4">Response</td></tr><tr><td>Data</td><td>-</td><td colspan="2">Absent</td></tr><tr><td rowspan="3">Status Bytes</td><td>0x9000</td><td colspan="2">Normal operationThe key agreement operation was successfully performed. New session keys have been derived.</td></tr><tr><td>0x6A80</td><td colspan="2">Incorrect Parameters in the command data fieldThe validation of the ephemeral public key failed. The previously established session keys remain valid.</td></tr><tr><td>other</td><td colspan="2">Operating system dependent errorThe previously established session keys remain valid.</td></tr></table>

# B.11.4. MSE:Set DST

The command MSE:Set DST is used to setup certificate verification for Terminal Authentication.

<table><tr><td colspan="4">Command</td></tr><tr><td>INS</td><td>0x22</td><td colspan="2">Manage Security Environment</td></tr><tr><td>P1/P2</td><td>0x81B6</td><td colspan="2">Set Digital Signature Template for verification.</td></tr><tr><td>Data</td><td>0x83</td><td>Reference of a public keyISO 8859-1 encoded name of the public key to be set</td><td>REQUIRED</td></tr><tr><td colspan="4">Response</td></tr><tr><td>Data</td><td>-</td><td colspan="2">Absent</td></tr><tr><td rowspan="3">Status Bytes</td><td>0x9000</td><td colspan="2">Normal OperationThe key has been selected for the given purpose.</td></tr><tr><td>0x6A88</td><td colspan="2">Referenced data not foundThe selection failed as the public key is not available.</td></tr><tr><td>other</td><td colspan="2">Operating system dependent errorThe key has not been selected.</td></tr></table>

Note: Some operating systems accept the selection of an unavailable public key and return an error only when the public key is used for the selected purpose.

<!-- page: 56 -->

# B.11.5. PSO:Verify Certificate

The command PSO:Verify Certificate is used to verify and import certificates for Terminal Authentication.

<table><tr><td colspan="4">Command</td></tr><tr><td>INS</td><td>0x2A</td><td colspan="2">Perform Security Operation</td></tr><tr><td>P1/P2</td><td>0x00BE</td><td colspan="2">Verify self-descriptive certificate.</td></tr><tr><td rowspan="2">Data</td><td>0x7F4E</td><td>Certificate bodyThe body of the certificate to be verified.</td><td>REQUIRED</td></tr><tr><td>0x5F37</td><td>SignatureThe signature of the certificate to be verified.</td><td>REQUIRED</td></tr><tr><td colspan="4">Response</td></tr><tr><td>Data</td><td>-</td><td colspan="2">Absent</td></tr><tr><td rowspan="2">Status Bytes</td><td>0x9000</td><td colspan="2">Normal operationThe certificate was successfully validated and the public key has been imported.</td></tr><tr><td>other</td><td colspan="2">Operating system dependent errorThe public key could not be imported (e.g. the certificate was not accepted).</td></tr></table>

# B.11.6. Get Challenge

The command Get Challenge is used to perform Terminal Authentication.

<table><tr><td colspan="4">Command</td></tr><tr><td>INS</td><td>0x84</td><td colspan="2">Get Challenge</td></tr><tr><td>P1/P2</td><td>0x0000</td><td colspan="2"></td></tr><tr><td>Data</td><td>-</td><td colspan="2">Absent</td></tr><tr><td>Le</td><td>0x08</td><td></td><td>REQUIRED</td></tr><tr><td colspan="4">Response</td></tr><tr><td>Data</td><td>\( r_{PICC} \)</td><td colspan="2">8 bytes of randomness.</td></tr><tr><td>Status</td><td>0x9000</td><td colspan="2">Normal operation</td></tr><tr><td>Bytes</td><td>other</td><td colspan="2">Operating system dependent error</td></tr></table>

# B.11.7. External Authenticate

The command External Authenticate is used to perform Terminal Authentication.

<!-- page: 57 -->

<table><tr><td colspan="4">Command</td></tr><tr><td>INS</td><td>0x82</td><td colspan="2">External Authenticate</td></tr><tr><td>P1/P2</td><td>0x0000</td><td colspan="2">Keys and Algorithms implicitly known.</td></tr><tr><td>Data</td><td></td><td>Signature generated by the terminal.</td><td>REQUIRED</td></tr><tr><td colspan="4">Response</td></tr><tr><td>Data</td><td>-</td><td colspan="2">Absent</td></tr><tr><td rowspan="5">Status Bytes</td><td>0x9000</td><td colspan="2">Normal operationThe authentication was successful. Access to data groups will be granted according to the effective authorization of the corresponding verified certificate.</td></tr><tr><td>0x6300</td><td colspan="2">WarningSignature verification failed.</td></tr><tr><td>0x6982</td><td colspan="2">Security status not satisfiedThe authentication failed as the current authentication level of the terminal does not allow to use Terminal Authentication (e.g. Terminal Authentication was already performed, etc.).</td></tr><tr><td>0x6985</td><td colspan="2">Conditions of use not satisfiedTerminal type set by PACE does not match terminal type contained in certificate chain.</td></tr><tr><td>other</td><td colspan="2">Operating system dependent errorThe authentication failed.</td></tr></table>

# B.11.8. Verify

The command Verify is used to verify authenticated auxiliary data, i.e. to perform age verification, document validity verification, or Community ID verification.

Note: Due to the application specific coding the proprietary class (with secure messaging and no chaining) MUST be used, i.e. CLA=0x8C.

<!-- page: 58 -->

<table><tr><td colspan="4">Command</td></tr><tr><td>INS</td><td>0x20</td><td colspan="2">Verify</td></tr><tr><td>P1/P2</td><td>0x8000</td><td colspan="2">Verify authenticated auxiliary data.</td></tr><tr><td>Data</td><td></td><td>Object Identifier of the auxiliary data to be verified.</td><td>REQUIRED</td></tr><tr><td colspan="4">Response</td></tr><tr><td>Data</td><td>-</td><td colspan="2">Absent</td></tr><tr><td rowspan="6">Status Bytes</td><td>0x9000</td><td colspan="2">Normal operationVerification successful.</td></tr><tr><td>0x6300</td><td colspan="2">Verification failedVerification failed.</td></tr><tr><td>0x6A88</td><td colspan="2">Referenced data not foundThe referenced data was not found.</td></tr><tr><td>0x6982</td><td colspan="2">Security status not satisfiedThe terminal is not authorized to perform verification.</td></tr><tr><td>other</td><td colspan="2">Operating system dependent errorVerification failed.</td></tr></table>

# B.11.9. Reset Retry Counter

The command Reset Retry Counter is used to unblock or change the PIN.

<table><tr><td colspan="4">Command</td></tr><tr><td>INS</td><td>0x2C</td><td colspan="2">Reset Retry Counter</td></tr><tr><td>P1</td><td>0x02-0x03</td><td colspan="2">see below</td></tr><tr><td>P2</td><td></td><td colspan="2">0x02: CAN0x03: PIN</td></tr><tr><td>Data</td><td></td><td>Context specific reset data depending on P1:P1=0x02: new PIN/CANP1=0x03: Absent</td><td>REQUIRED</td></tr></table>

<table><tr><td colspan="4">Response</td></tr><tr><td>Data</td><td>-</td><td>Absent</td><td></td></tr><tr><td rowspan="3">Status Bytes</td><td>0x9000</td><td>Normal operation</td><td></td></tr><tr><td>0x6982</td><td>Unblocking or changing of the PIN was successful.</td><td></td></tr><tr><td>other</td><td>Security status not satisfiedThe terminal is not authorized to unblock or change the PIN.Operating system dependent errorUnblocking or changing of the PIN failed.</td><td></td></tr></table>

Note: As the CAN is a non-blocking password, unblocking the CAN is not necessary. The MRTD chip MAY however support changing the CAN.

<!-- page: 59 -->

# B.11.10. Activate

The command Activate is used to set the PIN to the state activated.

<table><tr><td colspan="3">Command</td></tr><tr><td>INS</td><td>0x44</td><td>Activate</td></tr><tr><td>P1</td><td>0x10</td><td>Activate PIN referenced by parameter P2.</td></tr><tr><td>P2</td><td></td><td>0x03: PIN</td></tr><tr><td>Data</td><td></td><td>Absent</td></tr><tr><td colspan="3">Response</td></tr><tr><td>Data</td><td>-</td><td>Absent</td></tr><tr><td>Status Bytes</td><td>0x9000</td><td>Normal operationPIN state has been set to activated.</td></tr><tr><td></td><td>0x6982</td><td>Security status not satisfiedThe terminal is not authorized to change the PIN state.</td></tr><tr><td></td><td>other</td><td>Operating system dependent errorChanging of the PIN state failed.</td></tr></table>

# B.11.11. Deactivate

The command Deactivate is used to set the PIN to the state deactivated.

<table><tr><td colspan="3">Command</td></tr><tr><td>INS</td><td>0x04</td><td>Deactivate</td></tr><tr><td>P1</td><td>0x10</td><td>Deactivate PIN referenced by parameter P2.</td></tr><tr><td>P2</td><td></td><td>0x03: PIN</td></tr><tr><td>Data</td><td></td><td>Absent</td></tr><tr><td colspan="3">Response</td></tr><tr><td>Data</td><td>-</td><td>Absent</td></tr><tr><td rowspan="3">Status Bytes</td><td>0x9000</td><td>Normal operationPIN state has been set to deactivated.</td></tr><tr><td>0x6982</td><td>Security status not satisfiedThe terminal is not authorized to change the PIN state.</td></tr><tr><td>other</td><td>Operating system dependent errorChanging of the PIN state failed.</td></tr></table>

<!-- page: 60 -->

# C. CV Certificates (normative)

## C.1. Certificate Profile

Self-descriptive card verifiable (CV) certificates according to ISO 7816 (cf. [13], [14], [15]) and the certificate profile specified in Table 17 SHALL be used. Details on the encoding of the data objects used in the certificate profile can be found in Appendix D.2.

### C.1.1. Certificate Profile Identifier

The version of the profile is indicated by the Certificate Profile Identifier. Version 1 as specified in Table 17 is identified by a value of 0.

### C.1.2. Certification Authority Reference

The Certification Authority Reference is used to identify the public key to be used to verify the signature of the certification authority (CVCA or DV). The Certification Authority Reference MUST be equal to the Certificate Holder Reference in the corresponding certificate of the certification authority (CVCA Link Certificate or DV Certificate). Details on the Certification Authority Reference can be found in Appendix A.6.1.

### C.1.3. Public Key

Details on the encoding of public keys can be found in Appendix D.3.

<table><tr><td>Data Object</td><td>Cert</td></tr><tr><td>CV Certificate</td><td>m</td></tr><tr><td>Certificate Body</td><td>m</td></tr><tr><td>Certificate Profile Identifier</td><td>m</td></tr><tr><td>Certification Authority Reference</td><td>m</td></tr><tr><td>Public Key</td><td>m</td></tr><tr><td>Certificate Holder Reference</td><td>m</td></tr><tr><td>Certificate Holder Authorization Template</td><td>m</td></tr><tr><td>Certificate Effective Date</td><td>m</td></tr><tr><td>Certificate Expiration Date</td><td>m</td></tr><tr><td>Certificate Extensions</td><td>o</td></tr><tr><td>Signature</td><td>m</td></tr></table>

Table 17: CV Certificate Profile

<!-- page: 61 -->

# C.1.4. Certificate Holder Reference

The Certificate Holder Reference is used to identify the public key contained in the certificate. Details on the Certificate Holder Reference can be found in Appendix A.6.1.

# C.1.5. Certificate Holder Authorization Template

The role and authorization of the certificate holder SHALL be encoded in the Certificate Holder Authorization Template. This template is a sequence that consists of the following data objects:

1. An object identifier that specifies the terminal type and the format of the template.

2. A discretionary data object that encodes the relative authorization, i.e. the role and authorization of the certificate holder relative to the certification authority.

The content and evaluation of the Certificate Holder Authorization Template is described in Appendix C.4.

# C.1.6. Certificate Effective/Expiration Date

Indicates the validity period of the certificate. The Certificate Effective Date MUST be the date of the certificate generation.

# C.1.7. Certificate Extensions for Terminal Authentication Version 2

Terminal Certificates for Authentication Terminals (cf. Appendix C.4.2.) MAY contain extensions as defined in Appendix C.3.

# C.1.8. Signature

The signature on the certificate SHALL be created over the encoded certificate body (i.e. including tag and length). The Certification Authority Reference SHALL identify the public key to be used to verify the signature.

<!-- page: 62 -->

# C.2. Certificate Requests

Certificate requests are reduced CV certificates that may carry an additional signature. The certificate request profile specified in Table 18 SHALL be used. Details on the encoding of the data objects used in the certificate request profile can be found in Appendix D.2.

## C.2.1. Certificate Profile Identifier

The version of the profile is identified by the Certificate Profile Identifier. Version 1 as specified in Table 18 is identified by a value of 0.

## C.2.2. Certification Authority Reference

The Certification Authority Reference SHOULD be used to inform the certification authority about the private key that is expected by the applicant to be used to sign the certificate. If the Certification Authority Reference contained in the request deviates from the Certification Authority Reference contained in the issued certificate (i.e. the issued certificate is signed by a private key that is not expected by the applicant), the corresponding certificate of the certification authority SHOULD also be provided to the applicant in response.

Details on the Certification Authority Reference can be found in Appendix A.6.1.

## C.2.3. Public Key

Details on the encoding of public keys can be found in Appendix D.3.

<table><tr><td>Data Object</td><td>Req</td></tr><tr><td>Authentication</td><td>c</td></tr><tr><td>CV Certificate</td><td>m</td></tr><tr><td>Certificate Body</td><td>m</td></tr><tr><td>Certificate Profile Identifier</td><td>m</td></tr><tr><td>Certification Authority Reference</td><td>r</td></tr><tr><td>Public Key</td><td>m</td></tr><tr><td>Certificate Holder Reference</td><td>m</td></tr><tr><td>Certificate Extensions</td><td>o</td></tr><tr><td>Signature</td><td>m</td></tr><tr><td>Certification Authority Reference</td><td>c</td></tr><tr><td>Signature</td><td>c</td></tr></table>

Table 18: CV Certificate Request Profile

<!-- page: 63 -->

# C.2.4. Certificate Holder Reference

The Certificate Holder Reference is used to identify the public key contained in the request and the resulting certificate. Details on the Certificate Holder Reference can be found in Appendix A.6.1.

# C.2.5. Certificate Extensions for Terminal Authentication Version 2

Requests for terminal certificates of Authentication Terminals (cf. Appendix C.4.2.) MAY contain extensions as defined in Appendix C.3.

# C.2.6. Signature(s)

A certificate request may have two signatures, an inner signature and an outer signature:

## Inner Signature

## (REQUIRED)

The certificate body is self-signed, i.e. the inner signature SHALL be verifiable with the public key contained in the certificate request. The signature SHALL be created over the encoded certificate body (i.e. including tag and length).

## Outer Signature

## (CONDITIONAL)

- The signature is OPTIONAL if an entity applies for the initial certificate. In this case the request MAY be additionally signed by another entity trusted by the receiving certification authority (e.g. the national CVCA may authenticate the request of a DV sent to a foreign CVCA).

- The signature is REQUIRED if an entity applies for a successive certificate. In this case the request MUST be additionally signed by the applicant using a recent key pair previously registered with the receiving certification authority.

If the outer signature is used, an authentication data object SHALL be used to nest the CV Certificate (Request), the Certification Authority Reference and the additional signature. The Certification Authority Reference SHALL identify the public key to be used to verify the additional signature. The signature SHALL be created over the concatenation of the encoded CV Certificate and the encoded Certification Authority Reference (i.e. both including tag and length).

<!-- page: 64 -->

<table><tr><td>Data Object</td></tr><tr><td>Certificate Extensions</td></tr><tr><td>Discretionary Data Template</td></tr><tr><td>Object Identifier</td></tr><tr><td>Context Specific Data Object 1</td></tr><tr><td>...</td></tr><tr><td>Context Specific Data Object n</td></tr><tr><td>Discretionary Data Template</td></tr><tr><td>Object Identifier</td></tr><tr><td>Context Specific Data Object 1</td></tr><tr><td>...</td></tr><tr><td> Context Specific Data Object m</td></tr><tr><td>...</td></tr></table>

Table 19: Certificate Extensions

# C.3. Certificate Extensions for Terminal Authentication Version 2

The certificate extension is a sequence of discretionary data templates, where every discretionary data template SHALL contain a sequence of the following data objects also shown in Table 19:

1. An object identifier that specifies the content and the format of the extension.

2. One or more context specific data objects that contain the encoded extension.

The following base object identifier is used to identify the certificate extensions defined below:

id-extensions OBJECT IDENTIFIER ::= {
    bsi-de applications(3) mrtd(1) 3
}

Note: The certificate validation procedure described in Section 2.5.1 does not take certificate extensions into account. Thus, extensions are uncritical attributes and the MRTD chip MUST NOT reject certificates due to unknown extensions. Unknown extensions and extensions irrelevant for the MRTD chip SHOULD NOT be imported.

## C.3.1. Certificate Description

The following object identifier SHALL be used for this extension:

id-description OBJECT IDENTIFIER ::= {id-extensions 1}

The following context specific data object is used to encode the certificate description:

• 0x80: Hash of CertificateDescription

<!-- page: 65 -->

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

Note: The certificate description is used by a local terminal as part of the user interaction for online authentication of a remote terminal (cf. Part 2) and may be ignored by the MRTD chip.

## C.3.1.1. Plain Text Format

The following object identifier SHALL be used to identify terms of usage in plain text format:

id=plainFormat OBJECT IDENTIFIER ::= {id-description 1}
PlainTermsOfUsage ::= UTF8String

## C.3.1.2. HTML Format

The following object identifier SHALL be used to identify terms of usage in HTML format:

id-htmlFormat OBJECT IDENTIFIER ::= {id-description 2}
HtmlTermsOfUsage ::= IA5String

## C.3.1.3. PDF Format

The following object identifier SHALL be used to identify terms of usage in PDF format [11]:

id-pdfFormat OBJECT IDENTIFIER ::= {id-description 3}
PdfTermsOfUsage ::= OCTET STRING

## C.3.2. Terminal Sector

The following object identifier SHALL be used for this extension:

id-sector OBJECT IDENTIFIER ::= {id-extensions 2}

The following context specific data objects are used to encode the terminal sector:

- 0x80: Hash of $1^{\text{st}}$ sector public key data object (cf. Appendix D.3).

- 0x81: Hash of $2^{\text{nd}}$ sector public key data object (cf. Appendix D.3).

The hash function to be used SHALL be defined by the hash function used to sign the certificate. The public key itself is not contained in the certificate and MUST be provided by the terminal as

<!-- page: 66 -->

part of Restricted Identification. The MRTD chip SHALL compute the hash over the received public key and compare it to the received hash.

Note: Context-specific tagging is used for the sector public key in Restricted Identification (cf. Appendix B.4.1). The MRTD chip MUST replace the context-specific tag 0xA0 by the application-specific tag 0x7F49 before computing the hash value.

## C.4. Roles and Authorization Levels

The following object identifier SHALL be used to identify roles and authorization levels different terminal types:

id-roles OBJECT IDENTIFIER ::= {
    bsi-de applications(3) mrtd(1) 2
}

Note: Access rights may be declared as reserved for future use (RFU). Those access rights may be assigned in later versions of this Technical Guideline. As a consequence MRTD chips already issued may have to import certificates with an unexpected certificate holder authorization. Due to the calculation of access rights, described in Section 2.6, the effective authorization will always be restricted to the access rights known by the MRTD chip at the time of personalization.

### C.4.1. Inspection Systems

The following Object Identifier SHALL be used for inspection systems:

id-IS OBJECT IDENTIFIER ::= {id-roles 1}

The relative authorization of the certificate holder is encoded in one byte which is to be interpreted as binary bit map as shown in Table 20. In more detail, this bit map contains a role and access rights. Both are relative to the authorization of all previous certificates in the chain.

<table><tr><td>7</td><td>6</td><td>5</td><td>4</td><td>3</td><td>2</td><td>1</td><td>0</td><td>Description</td></tr><tr><td>x</td><td>x</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>Role</td></tr><tr><td>1</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>CVCA</td></tr><tr><td>1</td><td>0</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>DV (official domestic)</td></tr><tr><td>0</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>DV (official foreign)</td></tr><tr><td>0</td><td>0</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>Inspection System</td></tr><tr><td>-</td><td>-</td><td>x</td><td>x</td><td>x</td><td>x</td><td>x</td><td>x</td><td>Access Rights</td></tr><tr><td>-</td><td>-</td><td>x</td><td>x</td><td>x</td><td>x</td><td>-</td><td>-</td><td>RFU</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>Read access to ePassport application: DG 4 (Iris)</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>Read access to ePassport application: DG 3 (Fingerprint)</td></tr></table>

Table 20: Authorization of Inspection Systems

<!-- page: 67 -->

An authenticated inspection system SHALL always have read access to less-sensitive datagroups (e.g. DG1, DG2, DG14) of the ePassport application. It SHOULD also have read access to all datagroups of the eID application.

## C.4.2. Authentication Terminals

The following Object Identifier SHALL be used for authentication terminals:

id-AT OBJECT IDENTIFIER ::= {id-roles 2}

The relative authorization of the certificate holder is encoded in five bytes which are to be interpreted as binary bit map as shown in Table 21. In more detail, this bit map contains a role and access rights. Both are relative to the authorization of all previous certificates in the chain.

An authenticated authentication terminal SHALL always have access to the following functions:

<table><tr><td>39</td><td>38</td><td>37</td><td>...</td><td>33</td><td>32</td><td>...</td><td>29</td><td>28</td><td>...</td><td>8</td><td>7</td><td>6</td><td>5</td><td>4</td><td>3</td><td>2</td><td>1</td><td>0</td><td>Description</td></tr><tr><td>X</td><td>X</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td colspan="2">-</td><td>-</td><td>-</td><td>-</td><td>Role</td></tr><tr><td>1</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>1</td><td>0</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td colspan="2">-</td><td>-</td><td>-</td><td>CVC A</td></tr><tr><td>0</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>0</td><td>0</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td colspan="2">-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>X</td><td>X</td><td>X</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td colspan="2">- -</td><td>- -</td><td>- -</td></tr><tr><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td colspan="2">-</td><td>- -</td></tr><tr><td>-</td><td>-</td><td>-</td><td>...</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td colspan="2">-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>X</td><td>X</td><td>X</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>X</td><td>X</td><td>X</td><td>-</td><td>-</td><td>-</td><td>+</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>X</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td rowspan="2">-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td colspan="6">-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>-</td><td>-

<!-- page: 68 -->

- Restricted Identification unless the MRTD chip requires the terminal to be authorized to use the function (authorizedOnly is set, cf. Appendix A.1.1.4)

• Document Validity Verification

## C.4.3. Signature Terminals

The following Object Identifier SHALL be used for signature terminals:

id-ST OBJECT IDENTIFIER ::= {id-roles 3}

The relative authorization of the certificate holder is encoded in one byte which is to be interpreted as binary bit map as shown in Table 22. In more detail, this bit map contains a role and access rights. Both are relative to the authorization of all previous certificates in the chain.

# C.5. Certificate Policy

It is RECOMMENDED that each CVCA and every DV publishes a certificate policy and/or a certification practice statement.

## C.5.1. Procedures

The certificate policy SHOULD specify the following procedures:

• Entity identification, authentication, and registration;

• Certificate application, issuance, and distribution;

• Compromise and disaster recovery;

- Auditing.

<table><tr><td>7</td><td>6</td><td>5</td><td>4</td><td>3</td><td>2</td><td>1</td><td>0</td><td>Description</td></tr><tr><td>x</td><td>x</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>Role</td></tr><tr><td>1</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>CVCA</td></tr><tr><td>1</td><td>0</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>DV (Accreditation Body)</td></tr><tr><td>0</td><td>1</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>DV (Certification Service Provider)</td></tr><tr><td>0</td><td>0</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>Signature Terminal</td></tr><tr><td>-</td><td>-</td><td>x</td><td>x</td><td>x</td><td>x</td><td>x</td><td>x</td><td>Access Rights (eSign)</td></tr><tr><td>-</td><td>-</td><td>x</td><td>x</td><td>x</td><td>x</td><td>-</td><td>-</td><td>RFU</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>-</td><td>Generate qualified electronic signature</td></tr><tr><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>-</td><td>1</td><td>Generate electronic signature</td></tr></table>

Table 22: Authorization of Signature Terminals

<!-- page: 69 -->

# C.5.2. Usage Restrictions

The certificate policy SHOULD imply restrictions on the devices used to store/process corresponding private keys and other sensitive (personal) data:

• Physical and operational security;

- Access control mechanisms;

- Evaluation and certification (e.g. Common Criteria Protection Profiles);

- Data Protection.

<!-- page: 70 -->

# D. DER Encoding (Normative)

The Distinguished Encoding Rules (DER) according to X.690 [17] SHALL be used to encode both ASN.1 data structures and (application specific) data objects. The encoding results in a Tag-Length-Value (TLV) structure as follows:

Tag: The tag is encoded in one or two octets and indicates the content.

Length: The length is encoded as unsigned integer in one, two, or three octets resulting in a maximum length of 65535 octets. The minimum number of octets SHALL be used.

Value: The value is encoded in zero or more octets.

## D.1. ASN.1

The encoding of data structures defined in ASN.1 syntax is described in X.690 [17].

## D.2. Data Objects

Table 23 gives an overview on the tags, lengths, and values of the data objects used in this specification.

Note: The tag 0x7F4C is not yet defined by ISO/IEC 7816. The allocation is requested.

<table><tr><td>Name</td><td>Tag</td><td>Len</td><td>Value</td><td>Comment</td></tr><tr><td>Object Identifier</td><td>0x06</td><td>V</td><td>Object Identifier</td><td>-</td></tr><tr><td>Certification Authority Reference</td><td>0x42</td><td>16V</td><td>Character String</td><td>Identifies the public key of the issuing certification authority in a certificate.</td></tr><tr><td>Discretionary Data</td><td>0x53</td><td>V</td><td>Octet String</td><td>Contains arbitrary data.</td></tr><tr><td>Certificate Holder Reference</td><td>0x5F20</td><td>16V</td><td>Character String</td><td>Associates the public key contained in a certificate with an identifier.</td></tr><tr><td>Certificate Expiration Date</td><td>0x5F24</td><td>6F</td><td>Date</td><td>The date after which the certificate expires.</td></tr><tr><td>Certificate Effective Date</td><td>0x5F25</td><td>6F</td><td>Date</td><td>The date of the certificate generation.</td></tr><tr><td>Certificate Profile Identifier</td><td>0x5F29</td><td>1F</td><td>Unsigned Integer</td><td>Version of the certificate and certificate request format.</td></tr><tr><td>Signature</td><td>0x5F37</td><td>V</td><td>Octet String</td><td>Digital signature produced by an asymmetric cryptographic algorithm.</td></tr><tr><td>Certificate Extensions</td><td>0x65</td><td>V</td><td>Sequence</td><td>Nests certificate extensions.</td></tr><tr><td>Authentication</td><td>0x67</td><td>V</td><td>Sequence</td><td>Contains authentication related data objects.</td></tr><tr><td>Discretionary Data Template</td><td>0x73</td><td>V</td><td>Sequence</td><td>Nests arbitrary data objects.</td></tr><tr><td>CV Certificate</td><td>0x7F21</td><td>V</td><td>Sequence</td><td>Nests certificate body and signature.</td></tr><tr><td>Public Key</td><td>0x7F49</td><td>V</td><td>Sequence</td><td>Nests the public key value and the domain parameters.</td></tr><tr><td>Certificate Holder Authorization Template</td><td>0x7F4C</td><td>V</td><td>Sequence</td><td>Encodes the role of the certificate holder (i.e. CVCA, DV, Terminal) and assigns read/write access rights.</td></tr><tr><td>Certificate Body</td><td>0x7F4E</td><td>V</td><td>Sequence</td><td>Nests data objects of the certificate body.</td></tr></table>

F: fixed length (exact number of octets), V: variable length (up to number of octets)

Table 23: Overview on Data Objects (sorted by Tag)

<!-- page: 71 -->

# D.2.1. Encoding of Values

The basic value types used in this specification are the following: (unsigned) integers, elliptic curve points, dates, character strings, octet strings, object identifiers, and sequences.

## D.2.1.1. Unsigned Integers

All integers used in this specification are unsigned integers. An unsigned integer SHALL be converted to an octet string using the binary representation of the integer in big-endian format. The minimum number of octets SHALL be used, i.e. leading octets of value 0x00 MUST NOT be used.

Note: In contrast the ASN.1 type INTEGER is always a signed integer.

## D.2.1.2. Elliptic Curve Points

The conversion of Elliptic Curve Points to octet strings is specified in [3]. The uncompressed format SHALL be used.

## D.2.1.3. Dates

A date is encoded in 6 digits $ d_1 \cdots d_6 $ in the format YYMMDD using timezone GMT. It is converted to an octet string $ o_1 \cdots o_6 $ by encoding each digit $ d_j $ to an octet $ o_j $ as unpacked BCDs ($ 1 \leq j \leq 6 $).

The year YY is encoded in two digits and to be interpreted as 20YY, i.e. the year is in the range of 2000 to 2099.

<!-- page: 72 -->

<table><tr><td>Code</td><td>0</td><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td><td>6</td><td>7</td><td>8</td><td>9</td><td>A</td><td>B</td><td>C</td><td>D</td><td>E</td><td>F</td></tr><tr><td>0</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>1</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr></table>

<table><tr><td>2</td><td>SP</td><td>!</td><td>&quot;</td><td>#</td><td>$</td><td>%</td><td>&amp;</td><td>,</td><td>( )</td><td>*</td><td>+</td><td>,</td><td>-</td><td>.</td><td>/</td></tr><tr><td>3</td><td>0</td><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td><td>6</td><td>7</td><td>8</td><td>9</td><td>:</td><td>;</td><td>&lt;</td><td>=</td><td>&gt;</td><td>?</td></tr><tr><td>4</td><td>@</td><td>A</td><td>B</td><td>C</td><td>D</td><td>E</td><td>F</td><td>G</td><td>H</td><td>I</td><td>J</td><td>K</td><td>L</td><td>M</td><td>N</td><td>O</td></tr><tr><td>5</td><td>P</td><td>Q</td><td>R</td><td>S</td><td>T</td><td>U</td><td>V</td><td>W</td><td>X</td><td>Y</td><td>Z</td><td>[</td><td>\</td><td>]</td><td>^</td><td>_</td></tr><tr><td>6</td><td>‘</td><td>a</td><td>b</td><td>c</td><td>d</td><td>e</td><td>f</td><td>g</td><td>h</td><td>i</td><td>j</td><td>k</td><td>l</td><td>m</td><td>n</td><td>o</td></tr><tr><td>7</td><td>p</td><td>q</td><td>r</td><td>s</td><td>t</td><td>u</td><td>v</td><td>w</td><td>x</td><td>y</td><td>z</td><td>{</td><td>|</td><td>}</td><td>~</td><td></td></tr><tr><td>8</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>9</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr></table>

<table><tr><td>A</td><td>NBSP</td><td>i</td><td>ç</td><td>£</td><td>Ω</td><td>¥</td><td>|</td><td>§</td><td>”</td><td>©</td><td>a</td><td>«</td><td>¬</td><td>SHY</td><td>®</td><td>-</td></tr><tr><td>B</td><td>°</td><td>±</td><td>2</td><td>3</td><td>’</td><td>μ</td><td>¶</td><td>.</td><td>.</td><td>1</td><td>°</td><td>»</td><td>\( \frac{1}{4} \)</td><td>\( \frac{1}{2} \)</td><td>\( \frac{3}{4} \)</td><td>¿</td></tr><tr><td>C</td><td>À</td><td>Á</td><td>Â</td><td>Ã</td><td>Ã</td><td>Ã</td><td>Æ</td><td>Ç</td><td>È</td><td>É</td><td>Ê</td><td>Ë</td><td>Ì</td><td>Í</td><td>Î</td><td>Ï</td></tr><tr><td>D</td><td>Đ</td><td>Ñ</td><td>Ò</td><td>Ó</td><td>Ô</td><td>Õ</td><td>Õ</td><td>×</td><td>∅</td><td>Ù</td><td>Ú</td><td>Ù</td><td>Ü</td><td>Ý</td><td>p</td><td>ß</td></tr><tr><td>E</td><td>à</td><td>á</td><td>â</td><td>ã</td><td>ä</td><td>å</td><td>æ</td><td>ç</td><td>è</td><td>é</td><td>ê</td><td>ë</td><td>ì</td><td>í</td><td>î</td><td>ï</td></tr><tr><td>F</td><td>ð</td><td>ñ</td><td>ò</td><td>ó</td><td>ô</td><td>õ</td><td>ö</td><td>÷</td><td>ø</td><td>ù</td><td>ú</td><td>û</td><td>ü</td><td>ý</td><td>p</td><td>ÿ</td></tr></table>

SP: Space, NBSP: Non-breaking Space, SHY: Soft Hyphen

Table 24: ISO/IEC 8859-1 Character Set

# D.2.1.4. Character Strings

A character string  $ c_{1}\cdots c_{n} $  is a concatenation of n characters  $ c_{j} $  with  $ 1\leq j\leq n $ . It SHALL be converted to an octet string  $ o_{1}\cdots o_{n} $  by converting each character  $ c_{j} $  to an octet  $ o_{j} $  using the ISO/IEC 8859-1 character set. For informational purposes the character set can be found in Table 24.

The character codes 0x00-0x1F and 0x7F-0x9F are unassigned and MUST NOT be used. The conversion of an octet to an unassigned character SHALL result in an error.

# D.2.1.5. Octet Strings

An octet string  $ o_{1}\cdots o_{n} $  is a concatenation of n octets  $ o_{j} $  with  $ 1 \leq j \leq n $ . Every octet  $ o_{j} $  consists of 8 bits.

# D.2.1.6. Object Identifiers

An object identifier  $ i_{1}.i_{2}.\cdots.i_{n} $  is encoded as an ordered list of n unsigned integers  $ i_{j} $  with  $ 1 \leq j \leq n $ . It SHALL be converted to an octet string  $ o_{1}\cdots o_{n-1} $  using the following procedure:

<!-- page: 73 -->

1. The first two integers  $ i_{1} $  and  $ i_{2} $  are packed into a single integer i that is then converted to the octet string  $ o_{1} $ . The value i is calculated as follows:

$$
i = i _ {1} \cdot 4 0 + i _ {2}
$$

2. The remaining integers  $ i_{j} $  are directly converted to octet strings  $ o_{j-1} $  with  $ 3 \leq j \leq n $ .

More details on the encoding can be found in [17].

Note: The unsigned integers are encoded as octet strings using the big-endian format as described in Appendix D.2.1.1, however only bits 1-7 of each octet are used. Bit 8 (the leftmost bit) set to one is used to indicate that this octet is not the last octet in the string.

## D.2.1.7. Sequences

A sequence  $ D_{1}\cdots D_{n} $  is an ordered list of n data objects  $ D_{j} $  with  $ 1 \leq j \leq n $ . The sequence SHALL be converted to a concatenated list of octet strings  $ O_{1}\cdots O_{n} $  by DER encoding each data object  $ D_{j} $  to an octet string  $ O_{j} $ .

## D.3. Public Key Data Objects

A public key data object contains a sequence of an object identifier and several context specific data objects:

- The object identifier is application specific and refers not only to the public key format (i.e. the context specific data objects) but also to its usage.

- The context specific data objects are defined by the object identifier and contain the public key value and the domain parameters.

The format of public keys data objects used in this specification is described below.

### D.3.1. RSA Public Keys

The data objects contained in an RSA public key are shown in Table 25. The order of the data objects is fixed.

<table><tr><td>Data Object</td><td>Abbrev.</td><td>Tag Type</td><td>CV Certificate</td></tr><tr><td>Object Identifier</td><td></td><td>0x06 Object Identifier</td><td>m</td></tr><tr><td>Composite modulus</td><td>n</td><td>0x81 Unsigned Integer</td><td>m</td></tr><tr><td>Public exponent</td><td>e</td><td>0x82 Unsigned Integer</td><td>m</td></tr></table>

Table 25: RSA Public Key

### D.3.2. Diffie Hellman Public Keys

The data objects contained in a DH public key are shown in Table 26. The order of the data objects is fixed.

<!-- page: 74 -->

<table><tr><td>Data Object</td><td colspan="2">Abbrev. Tag Type</td></tr><tr><td>Object Identifier</td><td></td><td>0x06 Object Identifier</td></tr><tr><td>Prime modulus</td><td>p</td><td>0x81 Unsigned Integer</td></tr><tr><td>Order of the subgroup</td><td>q</td><td>0x82 Unsigned Integer</td></tr><tr><td>Generator</td><td>g</td><td>0x83 Unsigned Integer</td></tr><tr><td>Public value</td><td>y</td><td>0x84 Unsigned Integer</td></tr></table>

Table 26: DH Public Key

# D.3.3. Elliptic Curve Public Keys

The data objects contained in an EC public key are shown in Table 27. The order of the data objects is fixed, CONDITIONAL domain parameters MUST be either all present, except the cofactor, or all absent as follows:

<table><tr><td>Data Object</td><td colspan="2">Abbrev. Tag Type</td><td>CV Certificate</td></tr><tr><td>Object Identifier</td><td></td><td>0x06 Object Identifier</td><td>m</td></tr><tr><td>Prime modulus</td><td>p</td><td>0x81 Unsigned Integer</td><td>c</td></tr><tr><td>First coefficient</td><td>a</td><td>0x82 Unsigned Integer</td><td>c</td></tr><tr><td>Second coefficient</td><td>b</td><td>0x83 Unsigned Integer</td><td>c</td></tr><tr><td>Base point</td><td>G</td><td>0x84 Elliptic Curve Point</td><td>c</td></tr><tr><td>Order of the base point</td><td>r</td><td>0x85 Unsigned Integer</td><td>c</td></tr><tr><td>Public point</td><td>Y</td><td>0x86 Elliptic Curve Point</td><td>m</td></tr><tr><td>Cofactor</td><td>f</td><td>0x87 Unsigned Integer</td><td>c</td></tr></table>

Table 27: EC Public Keys

• CVCA Link Certificates MAY contain domain parameters.

- DV and Terminal Certificates MUST NOT contain domain parameters. The domain parameters of DV and terminal public keys SHALL be inherited from the respective CVCA public key.

• Certificate Requests MUST always contain domain parameters.

# D.3.4. Ephemeral Public Keys

For ephemeral public keys the format and the domain parameters are already known. Therefore, only the plain public key value, i.e. the public value y for Diffie-Hellman public keys and the public point Y for Elliptic Curve public keys, is used to convey the ephemeral public key in a context specific data object.

<!-- page: 75 -->

# E. Secure Messaging (Normative)

Secure Messaging provides a secure channel (i.e. encrypted and authenticated) between MRTD chip and terminal. Secure Messaging can be set up by Chip Authentication, PACE, or Basic Access Control. The provided security level however depends on the mechanism used to set up Secure Messaging.

A session is started when secure messaging is established. The session only ends with the release of secure messaging, e.g. by sending a command without secure messaging. Within a session the secure messaging keys (i.e. established by Chip Authentication, PACE, or Basic Access Control) may be changed.

Note: The MRTD chip MAY implicitly select the Master File when a session is terminated.

As this guideline only considers command APDUs with even instruction byte, Appendix F solely takes into account Secure Messaging for command/response pairs where the command APDU has an even INS byte.

## E.1. Message Structure of Secure Messaging APDUs

Secure Messaging Data Objects SHALL be used according to Table 28 in the following order:

- Command APDU: [DO‘87’] [DO‘97’] DO‘8E’

- Response APDU: [DO‘87’] DO‘99’ DO‘8E’

All secure messaging data objects SHALL be encoded in DER (cf. Appendix D.2). The actual value of Lc will be modified to Lc' after application of secure messaging. If required, an appropriate data object may optionally be included into the APDU data part in order to convey the original value of Le. In the protected command APDU the new Le byte SHALL be set to '00'.

Note: Secure messaging MUST be indicated by using class byte CLA = ‘XC’, with a bit mask X, where bit 8 (set to 0) indicates the interindustry class and bit 5 (set to 1) indicates command chaining.

### E.1.1. Command APDU

The command with applied Secure Messaging therefore SHALL have the following structure, depending on the case of the respective unsecured command:

<table><tr><td>Name</td><td>Tag</td><td>Len</td><td>Command</td><td>Response</td></tr><tr><td>Padding-content indicator followed by cryptogram</td><td>0x87</td><td>V</td><td>c</td><td>c</td></tr><tr><td>Protected Le</td><td>0x97</td><td>2V</td><td>c</td><td>x</td></tr><tr><td>Processing Status</td><td>0x99</td><td>2F</td><td>x</td><td>m</td></tr><tr><td>Cryptographic Checksum</td><td>0x8E</td><td>8F</td><td>m</td><td>m</td></tr></table>

F: fixed length (exact number of octets), V: variable length (up to number of octets)

Table 28: Usage of Secure Messaging Data Objects

<!-- page: 76 -->

Case 1: CH || Lc' || DO'8E' || new Le

Case 2: CH || Lc' || DO'97' || DO'8E' || new Le

Case 3: CH || Lc' || DO'87' || DO'8E' || new Le

Case 4: CH || Lc' || DO'87' || DO'97' || DO'8E' || new Le

with CH: Command Header (CLA INS P1 P2)

## E.1.2. Response APDU

The response with applied Secure Messaging SHALL have the following structure, depending on the case of the respective unsecured command:

Case 1: DO'99' || DO'8E' || SW1SW2

Case 2: DO'87' || DO'99' || DO'8E' || SW1SW2

Case 3: DO'99' || DO'8E' || SW1SW2

Case 4: DO'87' || DO'99' || DO'8E' || SW1SW2

## E.1.3. Padding

The data to be encrypted SHALL be padded according to ISO 7816-4 [13] using padding-content indicator 0x01. For the calculation of the cryptographic checksum the APDU SHALL be padded according to ISO 7816-4 [13].

Note: Padding is always performed by the secure messaging layer not by the underlying cryptographic algorithm.

## E.1.4. Examples

Three Examples are provided at the end of this section:

- Figure 4 shows the transformation of an unprotected command APDU to a protected command APDU in the case Data and/or Le are available. If no Data is available, leave building DO '87' out. If Le is not available, leave building DO '97' out.

- Figure 5 shows the transformation of an unprotected command APDU to a protected command APDU in the case Data and Le are not available.

- Figure 6 shows the transformation of an unprotected response APDU to a protected response APDU in the case Data are available. If no Data is available, leave building DO '87' out.

## E.2. Cryptographic Algorithms

Secure Messaging is based on either 3DES [21] or AES [22] in encrypt-then-authenticate mode, i.e. data is encrypted first and afterwards the formatted encrypted data is input to the authentication calculation. The session keys SHALL be derived from PACE or Chip Authentication using the key derivation function described in Appendix A.2.3.

<!-- page: 77 -->

Note: If a command does not contain command data, no encryption applies for the command. If a response does not contain response data, no encryption applies for the response.

## E.2.1. 3DES

3DES is specified in [21].

### E.2.1.1. 3DES Encryption

For message encryption two key 3DES SHALL be used in CBC-mode according to ISO 10116 [12] with key $ K_{Enc} $ and $ IV = 0 $.

### E.2.1.2. 3DES Authentication

For message authentication 3DES SHALL be used in Retail-mode according to ISO/IEC 9797-1 [16] MAC algorithm 3 with block cipher DES, key $ K_{MAC} $ and $ IV = 0 $. The datagram to be authenticated SHALL be prepended by the Send Sequence Counter.

## E.2.2. AES

AES is specified in [22].

### E.2.2.1. AES Encryption

For message encryption AES SHALL be used in CBC-mode according to ISO 10116 [12] with key $ K_{Enc} $ and $ IV = \mathbf{E}(K_{Enc}, SSC) $.

### E.2.2.2. AES Authentication

For message authentication AES SHALL be used in CMAC-mode [24] with  $ K_{MAC} $  with a MAC length of 8 bytes. The datagram to be authenticated SHALL be prepended by the Send Sequence Counter.

## E.3. Send Sequence Counter

An unsigned integer SHALL be used as Send Sequence Counter (SSC). The bitsize of the SSC SHALL be equal to the blocksize of the block cipher used for Secure Messaging, i.e. 64 bit for 3DES and 128 bit for AES.

The SSC SHALL be increased every time before a command or response APDU is generated, i.e. if the starting value is x, in the next command the value of the SSC is  $ x+1 $ . The value of SSC for the first response is  $ x+2 $ .

If Secure Messaging is restarted, the SSC is used as follows:

<!-- page: 78 -->

- The commands used for key agreement are protected with the old session keys and old SSC. This applies in particular for the response of the last command used for session key agreement.

- The Send Sequence Counter is set to its new start value, i.e. within this specification the SSC is set to 0.

- The new session keys and the new SSC are used to protect subsequent commands/responses.

## E.4. Secure Messaging Errors

The MRTD chip MUST abort Secure Messaging if and only if a plain APDU is received or a Secure Messaging error occurs:

- If expected Secure Messaging data objects are missing, the MRTD chip SHALL respond with status bytes 0x6987

- If Secure Messaging data objects are incorrect, the MRTD chip SHALL respond with status bytes 0x6988

If Secure Messaging is aborted, the MRTD chip SHALL delete the stored session keys and reset the terminal's access rights.

![Figure](images/image_000003_9829beb253eec429.png)

<!-- page: 79 -->

![Figure](images/image_000004_772370893e66ae0b.png)

![Figure 5: Transformation of a command APDU if no data is available](images/image_000005_96c254747daa6bff.png)

*Figure 5: Transformation of a command APDU if no data is available*

<!-- page: 80 -->

# Bibliography

[1] ANSI. Public Key Cryptography for the Financial Services Industry: Agreement of Symmetric Keys Using Discrete Logarithm Cryptography, ANSI X9.42-2000, 1999

[2] Bradner, Scott. Key words for use in RFCs to indicate requirement levels, RFC 2119, 1997

[3] BSI. Elliptic Curve Cryptography (ECC) Version 1.11, TR-03111, 2009

[4] BSI. PKIs for Machine Readable Travel Documents – Protocols for the Management of Certificates and CRLs, TR-03129, 2009

[5] BSI. eCard-API-Framework - ISO24727-3 Interface Version 1.1.1, TR-03112-4, 2011

[6] Cooper, David; Santesson, Stefan; Farrell, Stephen; Boeyen, Sharon; Housley, Russell and Polk, Tim. Internet X.509 public key infrastructure - certificate and certificate revocation list (CRL) profile, RFC 5280, 2008

[7] Housley, Russel. Cryptographic message syntax (CMS), RFC 5652, 2009

[8] ICAO, Machine Readable Travel Documents - Part 1: Machine Readable Passport, Specifications for electronically enabled passports with biometric identification capabilities, ICAO Doc 9303, 2006

[9] ICAO, Machine Readable Travel Documents - Part 3: Machine Readable Official Travel Documents, Specifications for electronically enabled official travel documents with biometric identification capabilities, ICAO Doc 9303, 2008

[10] ICAO. Supplemental Access Control for Machine Readable Travel Documents, Technical Report, 2010

[11] ISO 32000-1:2008. Document management – Portable document format – Part 1: PDF 1.7, 2008

[12] ISO/IEC 10116:2006. Information technology – Security techniques – Modes of operation for an n-bit block cipher, 2006

[13] ISO/IEC 7816-4:2005. Identification cards – Integrated circuit cards – Part 4: Organization, security and commands for interchange, 2005

[14] ISO/IEC 7816-6:2004. Identification cards – Integrated circuit cards – Part 6: Interindustry data elements for interchange, 2004

[15] ISO/IEC 7816-8:2004. Identification cards – Integrated circuit cards – Part 8: Commands for security operations, 2004

[16] ISO/IEC 9797-1:1999. Information technology – Security techniques – Message Authentication Codes (MACs) – Part 1: Mechanisms using a block cipher, 1999

[17] ITU-T. Information Technology – ASN.1 encoding rules: Specification of Basic Encoding Rules(BER), Canonical Encoding Rules (CER) and Distinguished Encoding Rules (DER), X.690, 2002

<!-- page: 81 -->

[18] Jonsson, Jakob and Kaliski, Burt. Public-key cryptography standards (PKCS)#1: RSA cryptography specifications version 2.1, RFC 3447, 2003

[19] Lepinski, Matt; Kent, Stephen. Additional Diffie-Hellman Groups for Use with IETF Standards, RFC 5114, 2008

[20] Lochter, Manfred; Merkle, Johannes. Elliptic Curve Cryptography (ECC) Brainpool Standard Curves and Curve Generation, RFC 5639, 2010

[21] NIST. Data Encryption Standard (DES), FIPS PUB 46-3, 1999

[22] NIST. Specification for the Advanced Encryption Standard (AES), FIPS PUB 197, 2001

[23] NIST. Secure hash standard (and Change Notice to include SHA-224), FIPS PUB 180-2, 2002

[24] NIST. Recommendation for Block Cipher Modes of Operation: The CMAC Mode for Authentication, Special Publication 800-38B, 2005

[25] NIST. Digital Signature Standard (DSS), FIPS 186-3, 2009

[26] Rescorla, Eric. Diffie-Hellman key agreement method, RFC 2631, 1999

[27] RSA Laboratories. PKCS#3: Diffie-Hellman key-agreement standard, RSA Laboratories Technical Note, 1993

[28] RSA Laboratories. PKCS#1 v2.1: RSA cryptography standard, RSA Laboratories Technical Note, 2002
