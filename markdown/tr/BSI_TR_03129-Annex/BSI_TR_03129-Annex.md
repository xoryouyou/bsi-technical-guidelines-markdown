---
source: "tr/BSI_TR_03129-Annex.pdf"
doc: "BSI_TR_03129-Annex"
pages: 12
sha256: "0da69aac3da0855217f854f98e5d3742b63bee6e4c3f1aa16716f7dd2e41048b"
converter: "baidu/Unlimited-OCR-2 (transformers 4.57.1, revision 5632329a32e1)"
figures: 2
converted: 2026-12-06
---

## Inhaltsverzeichnis

- [Table of Contents](#table-of-contents)
- [Tables](#tables)
- [1.1 Terminology](#1-1-terminology)
- [2.1 Signed Data Container](#2-1-signed-data-container)
- [3.1 Content Types](#3-1-content-types)
- [3.2 Encapsulated Content Types](#3-2-encapsulated-content-types)
- [3.4.1 Digest Algorithms](#3-4-1-digest-algorithms)

<!-- page: 0 -->

# Annex to BSI TR-03129

Cryptographic Message Syntax profile for content signature

Version 1.0

![Figure](images/image_000000_c0c798d79fef665e.png)

<!-- page: 1 -->

# Document history

<table><tr><td>Version</td><td>Date</td><td>Description</td></tr><tr><td>0.9</td><td>2022</td><td>Initial Draft</td></tr><tr><td>1.0</td><td>2022</td><td>First Version</td></tr></table>

<!-- page: 2 -->

## Table of Contents

Document history....2

1 Introduction......5

1.1 Terminology....5

2 CMS Container Profiles....6

2.1 Signed Data Container....6

3 Additional Configurations....9

3.1 Content Types....9

3.2 Encapsulated Content Types....9

3.3 Signed Attributes....10

3.4 Cryptographic Details....11

3.4.1 Digest Algorithms.... 11

3.4.2 Signature Algorithms.... 11

3.4.3 Domain Parameters.... 11

Reference Documentation.... 12

## Tables

Table 1: Key Words....5

Table 2: General CMS Container....8

Tabelle 3: ContentType and Object Identifiers....9

Tabelle 4: ContentType and Object Identifiers....10

Table 5: Specific Attributes....10

Table 6: Specific Digest Algorithms....11

Table 7: Specific Signature Algorithms....11

Table 8: Specific Domain Parameters....11

<!-- page: 3 -->

![Figure](images/image_000001_72dffe005d7f7f71.png)

<!-- page: 4 -->

# 1 Introduction

In the eID infrastructure, data exchange takes place between the entities of the associated PKI. This data exchange, which uses the SOAP messaging protocol, is specified in the BSI TR-03129 series [TR-03129-1], [TR-03129-2] and [TR-03129-3]. Certain messages within this data exchange include a Cryptographic Message Syntax (CMS) container, which contains a signed data structure. The respective content placed in these CMS containers is thereby signed by a dedicated private key. Now the receiving entity of the CMS container is able to verify the authenticity of the respective content if it possesses the corresponding certificate belonging to the sending entity.

In the context of the eID infrastructure, the receiving entity refers to the DV (which in this case is called "BerCA"). The sending entity refers to the individual eID servers. A dedicated Request Signer Certificate (RSC) is used to sign the CMS container.

This document specifies the profile of the CMS containers which are used for this purpose. The specification of the Request Signer Certificates for eID applications is defined in [CP-eID].

## 1.1 Terminology

The key words "MUST", "MUST NOT", "REQUIRED", "SHALL", "SHALL NOT", "SHOULD", "SHOULD NOT", "RECOMMENDED", "MAY", and "OPTIONAL" in this document are to be interpreted as described in [RFC 2119]. The key word "CONDITIONAL" is to be interpreted as follows:

CONDITIONAL: The usage of an item is dependent on the usage of other items. It is therefore further qualified under which conditions the item is REQUIRED or RECOMMENDED.

When used in tables (profiles), the key words are abbreviated as shown in Table 1.

<table><tr><td>Key word</td><td>Equivalent</td><td>Abbrev.</td></tr><tr><td>MUST / SHALL</td><td>REQUIRED</td><td>m</td></tr><tr><td>MUST NOT / SHALL NOT</td><td>-</td><td>x</td></tr><tr><td>SHOULD</td><td>RECOMMENDED</td><td>r</td></tr><tr><td>MAY</td><td>OPTIONAL</td><td>o</td></tr><tr><td>-</td><td>CONDITIONAL</td><td>c</td></tr></table>

Table 1: Key Words

<!-- page: 5 -->

# 2 CMS Container Profiles

CMS and the general structure of a CMS container is described in [RFC 5652]. A CMS container gets defined using the ASN.1 data structure described in [X.208-88]. In the following, the general profile of the applied CMS containers will be specified concretely.

## 2.1 Signed Data Container

Table 2 specifies the general profile of the applied CMS container with the type Signed Data. Using this CMS container type, it is possible to embed data in a CMS container and then sign that data digitally.

According to [RFC 5652], the SignedData structure is defined within the sequence ContentInfo,

ContentInfo ::= SEQUENCE {
    contentType ContentType,
    content [0] EXPLICIT ANY DEFINED BY contentType
}

The ContentType is application-specific and defined in chapter 3.1. The content itself is the SignedData structure according to table 2.

<table><tr><td>Field</td><td>Comment</td><td>Type</td><td>Value</td></tr><tr><td>SignedData</td><td>MUST</td><td>SEQUENCE</td><td></td></tr><tr><td>version</td><td>MUST</td><td>CMSVersion(= INTEGER)</td><td>&#x27;3&#x27;</td></tr><tr><td>digestAlgorithms</td><td>MUST</td><td>DigestAlgorithmIdentifiers(= SET OF DigestAlgorithmIdentifier; = AlgorithmIdentifier)</td><td>Covered in chapter 3.4.1</td></tr><tr><td>encapContentInfo</td><td>MUST</td><td>EncapsulatedContentInfo(= SEQUENCE)</td><td>Contains the content to be signed.</td></tr><tr><td>eContentType</td><td>MUST</td><td>ContentType(= OBJECT IDENTIFIER)</td><td>Covered in chapter 3.2</td></tr><tr><td>eContent</td><td>MUST</td><td>OCTET STRING</td><td>Contains the specific content.</td></tr><tr><td>certificates</td><td>MAY</td><td>CertificateSet(= SET OF CertificateChoices; = CHOICE { certificate Certificate, extendedCertificate ExtendedCertificate, v1AttrCert AttributeCertificateV1, v2AttrCert AttributeCertificateV2, other OtherCertificateFormat })</td><td>The field is optional. It can contain the self-signed X.509 certificate with which the content is signed (i.e. the RSC). If the certificate is included, a cross-check must be performed by the recipient with the</td></tr></table>

<!-- page: 6 -->

<table><tr><td>Field</td><td>Comment</td><td>Type</td><td>Value</td></tr><tr><td></td><td></td><td></td><td>stored certificate.</td></tr><tr><td>crls</td><td>MUST NOT</td><td>RevocationInfoChoices(= SET OF RevocationInfoChoice; = CHOICE { crl CertificateList, other OtherRevocationInfoFormat })</td><td>(Not applicable)</td></tr><tr><td>signerInfos</td><td>MUST</td><td>SignerInfos(= SET OF SignerInfo; = SEQUENCE)</td><td>Contains necessary information regarding the signature. Only one SignerInfo shall be provided within this field.</td></tr><tr><td>version</td><td>MUST</td><td>CMSVersion(= INTEGER)</td><td>&#x27;1&#x27;</td></tr><tr><td>sid</td><td>MUST</td><td>SignerIdentifier(= CHOICE { issuerAndSerialNumber_ IssuerAndSerialNumber, subjectKeyIdentifier SubjectKeyIdentifier })</td><td>Contains the DN of the certificate issuer and an issuer-specific certificate serial number to identify the respective certificate.</td></tr><tr><td>digestAlgorithm</td><td>MUST</td><td>DigestAlgorithmIdentifier(= AlgorithmIdentifier)</td><td>Covered in chapter 3.4.1</td></tr><tr><td>signedAttrs</td><td>MUST</td><td>SignedAttributes(= SET SIZE (1..MAX) OF Attribute; = SEQUENCE)</td><td>Contains a collection of attributes which get signed additionally. The specific attributes are covered in chapter 3.3.</td></tr><tr><td>attrType</td><td>MUST</td><td>OBJECT IDENTIFIER</td><td>Contains the type of the respective attribute.</td></tr><tr><td>attrValues</td><td>MUST</td><td>SET OF AttributeValue(= ANY)</td><td>Contains the value of the respective attribute.</td></tr><tr><td>signatureAlgorithm</td><td>MUST</td><td>SignatureAlgorithmIdentifier(= AlgorithmIdentifier)</td><td>Covered in chapter 3.4.2</td></tr><tr><td>signature</td><td>MUST</td><td>SignatureValue(= OCTET STRING)</td><td>Contains the result of the signature generation.</td></tr></table>

<!-- page: 7 -->

<table><tr><td>Field</td><td>Comment</td><td>Type</td><td>Value</td></tr><tr><td>unsignedAttrs</td><td>MUST NOT</td><td>UnsignedAttributes(= SET SIZE (1..MAX) OF Attribute:= SEQUENCE)</td><td>(Not applicable)</td></tr></table>

Table 2: General CMS Container

<!-- page: 8 -->

# 3 Additional Configurations

This section specifies additional configurations, which are referred by table 2.

## 3.1 Content Types

The ContentType and the object identifier of the SignedData element depends on the use case

<table><tr><td>ContentType</td><td>Object Identifier</td><td>Description</td></tr><tr><td>id-eIDServer-webserverCertificate</td><td>itu-t(0) identified-organization(4) etsi(0) reserved(127) etsi-identified-organization(0) bsi-de(7) applications (3) eID (2) id-eID-PKI (4) id-eID-PKI-certificates (1) id-eIDServer-certificates (1) id-eIDServer-webserverCertificate(1)</td><td>TLS server certificate for the entanglement</td></tr><tr><td>id-eIDServer-PKIComTLSCertificateRequest</td><td>itu-t(0) identified-organization(4) etsi(0) reserved(127) etsi-identified-organization(0) bsi-de(7) applications (3) eID (2) id-eID-PKI (4) id-eID-PKI-certificates (1) id-eIDServer-certificates (1) id-eIDServer-PKIComTLSCertificate(2) id-eIDServer-PKIComTLSCertificateRequest(1)</td><td>Certificate Signing Request (CSR) for the PKI communication</td></tr><tr><td>id-eIDServer-requestSignerCertificate</td><td>itu-t(0) identified-organization(4) etsi(0) reserved(127) etsi-identified-organization(0) bsi-de(7) applications (3) eID (2) id-eID-PKI (4) id-eID-PKI-certificates (1) id-eIDServer-certificates (1) id-eIDServer-requestSignerCertificate(3)</td><td>Request Signer Certificate (RSC)</td></tr></table>

Tabelle 3: ContentType and Object Identifiers

## 3.2 Encapsulated Content Types

The ContentType and the object identifier of the eContentType element depends on the use case

<table><tr><td>eContentType</td><td>Object Identifier</td><td>Description</td></tr><tr><td>pkix(7)</td><td>{iso(1) identified-organization(3) dod(6)internet(1) security(5)</td><td>X.509 certificate according to [RFC 5280]</td></tr></table>

<!-- page: 9 -->

<table><tr><td>eContentType</td><td>Object Identifier</td><td>Description</td></tr><tr><td></td><td>mechanisms (5) pkix(7)}</td><td></td></tr><tr><td>PKCS-10</td><td>{iso(1) member-body(2) us(840)rsadsi(113549) pkcs(1) pkcs-10(10)}</td><td>Certificate Signing Request(CSR)according to [RFC 2986]</td></tr></table>

Tabelle 4: ContentType and Object Identifiers

# 3.3 Signed Attributes

Within the set of attributes to be signed, the following attributes have to be present.

The object identifiers of these attributes were obtained from [RFC 5652].

<table><tr><td>Type</td><td>Value</td></tr><tr><td>content-type attribute</td><td></td></tr><tr><td>attrType</td><td>{ iso(1) member-body(2) us(840) rsadsi(113549) pkcs(1) pkcs-9(9) id-contentType(3) }</td></tr><tr><td>attrValues</td><td>Contains the &#x27;eContentType&#x27; of the respective container as type OBJECT IDENTIFIER.</td></tr><tr><td>message-digest attribute</td><td></td></tr><tr><td>attrType</td><td>{ iso(1) member-body(2) us(840) rsadsi(113549) pkcs (1) pkcs-9(9) id-messageDigest(4) }</td></tr><tr><td>attrValues</td><td>Contains the message digest of the &#x27;eContent&#x27; of the respective container as type OCTET STRING.</td></tr></table>

Table 5: Specific Attributes

# 3.4 Cryptographic Details

Request Signer Certificates are self-signed X.509 certificates according to [RFC 5280]. The domain parameters of the public key of a Request Signer Certificate must correspond to the domain parameters of CVCA certificates. The domain parameters of CVCA certificates are specified in [TR-03116-2]. Depending on this, the matching cryptographic algorithms and parameters must be used within the CMS container.

## 3.4.1 Digest Algorithms

The digests algorithms listed in table 6 have to be applied.

The object identifiers of these algorithms are obtained from [RFC 5754].

<!-- page: 10 -->

<table><tr><td>Algorithm</td><td>Length</td><td>Object Identifier</td></tr><tr><td>SHA-256</td><td>256 Bit</td><td>{ joint-iso-itu-t(2) country(16) us(840) organization(1) gov(101) csor(3) nistAlgorithms(4) hashalgs(2) sha256(1) }</td></tr></table>

Table 6: Specific Digest Algorithms

# 3.4.2 Signature Algorithms

The signature algorithms listed in table 7 have to be applied.

The object identifiers of these algorithms are obtained from [TR-03111].

<table><tr><td>Algorithm</td><td>Length</td><td>Object Identifier</td></tr><tr><td>ECDSA</td><td>256 Bit</td><td>{ itu-t(0) identified-organization(4) etsi(0) reserved(127) etsi-identified-organization(0) bsi-de(7) algorithms(1) id-ecc(1) signatures(4) ecdsa-plain-signatures(1) ecdsa-plain-SHA256(3) }</td></tr></table>

Table 7: Specific Signature Algorithms

# 3.4.3 Domain Parameters

The domain parameters for elliptic curves listed in table 8 have to be applied.

The object identifiers of these specific curves are obtained from [RFC 5639].

<table><tr><td>Curve</td><td>Length</td><td>Object Identifier</td></tr><tr><td>brainpoolP256r1</td><td>256 Bit</td><td>{ iso(1) identified-organization(3) teletrust(36) algorithm(3) signatureAlgorithm(3) ecSign(2) ecStdCurvesAndGeneration(8) ellipticCurve(1) versionOne(1) brainpoolP256r1(7) }</td></tr></table>

Table 8: Specific Domain Parameters

<!-- page: 11 -->

# Reference Documentation

<table><tr><td>TR-03129-1</td><td>BSI: Protocols for the Management of Certificates and CRLs in Public-Key-Infrastructures (PKIs), Part 1: Common Specifications, 2022</td></tr><tr><td>TR-03129-2</td><td>BSI: PKIs for Machine Readable Travel Documents, Part 2: Supplemental specifications for public and official authorities, 2017</td></tr><tr><td>TR-03129-3</td><td>BSI: Protocols for the Management of Certificates and CRLs in Public-Key-Infrastructures (PKIs), Part 3: Electronic Identity (eID) documents based on Extended Access Control (EAC), 2022</td></tr><tr><td>CP-eID</td><td>BSI: Certificate Policy für die Country Verifying Certification Authority, eID-Anwendung, 2021</td></tr><tr><td>RFC 2119</td><td>S. Bradner: Key words for use in RFCs to Indicate Requirement Levels, 1997</td></tr><tr><td>RFC 5652</td><td>R. Housley: Cryptographic Message Syntax (CMS), 2009</td></tr><tr><td>X.208-88</td><td>CCITT: Recommendation X.208: Specification of Abstract Syntax Notation One (ASN.1), 1988</td></tr><tr><td>RFC 5280</td><td>D. Cooper, et al.: Internet X.509 Public Key Infrastructure Certificate and Certificate Revocation List (CRL) Profile, 2008</td></tr><tr><td>RFC 2986</td><td>M. Nystrom, B. Kaliski: PKCS #10: Certification Request Syntax Specification Version 1.7, 2000</td></tr><tr><td>TR-03116-2</td><td>BSI: Kryptographische Vorgaben für Projekte der Bundesregierung, Teil 2: Hoheitliche und eID-Dokumente, 2022</td></tr><tr><td>RFC 5754</td><td>S. Turner: Using SHA2 Algorithms with Cryptographic Message Syntax, 2010</td></tr><tr><td>TR-03111</td><td>BSI: Elliptic Curve Cryptography, 2018</td></tr><tr><td>RFC 5639</td><td>M. Lochter, et al.: Elliptic Curve Cryptography (ECC) Brainpool Standard Curves and Curve Generation, 2010</td></tr></table>
