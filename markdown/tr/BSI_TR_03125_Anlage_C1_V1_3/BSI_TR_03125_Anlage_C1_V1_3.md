---
source: "tr/BSI_TR_03125_Anlage_C1_V1_3.pdf"
doc: "BSI_TR_03125_Anlage_C1_V1_3"
pages: 260
sha256: "46af396d96cbefa7d622e0d68c6ac6048d65d026ff2c46bab7fd0f153bb2817b"
converter: "baidu/Unlimited-OCR-2 (transformers 4.57.1, revision 5632329a32e1)"
figures: 3
converted: 2026-12-06
---

## Inhaltsverzeichnis

- [4.3 Module 2 – Cryptographic-Module (Crypto-Module)....94](#4-3-module-2-cryptographic-module-crypto-module-94)
- [NOTICE 1:](#notice-1)
- [NOTICE 2:](#notice-2)
- [3.1 Structure of the Test Case Specifications](#3-1-structure-of-the-test-case-specifications)
- [3.3.1 Standard Test Configurations](#3-3-1-standard-test-configurations)
- [3.3.1.2 CONFIG_ArchiSafe](#3-3-1-2-config-archisafe)
- [3.3.1.3 CONFIG_Upload](#3-3-1-3-config-upload)
- [3.3.1.4 CONFIG_Download](#3-3-1-4-config-download)
- [NOTICE 6:](#notice-6)
- [4.1 Tests for all products](#4-1-tests-for-all-products)
- [Pre-supposition:](#pre-supposition)
- [4.1.9 A-09 – Administration interfaces shall be available for authorised accounts only](#4-1-9-a-09-administration-interfaces-shall-be-available-for-authorised-accounts-only)
- [Verdict of A-13](#verdict-of-a-13)
- [Pre-supposition:](#pre-supposition)
- [4.2.1 M.1-01 Preservation Services conform to [eIDAS-VO], [ETSI TS 119 401], [ETSI TS 119 511] and using the preservation product [TR-ESOR] should fulfil the security objectives and requirements of [ASS 319 4011] and [ASS 119 511]](#4-2-1-m-1-01-preservation-services-conform-to-eidas-vo-etsi-ts-119-401-etsi-ts-119-511-and-using-the-preservation-product-tr-esor-should-fulfil-the-security-objectives-and-requirements-of-ass-319-4011-and-ass-119-511)
- [4.2.2 M.1-02 – ArchiSafe-Module shall be separated and deployed on a trustworthy IT system](#4-2-2-m-1-02-archisafe-module-shall-be-separated-and-deployed-on-a-trustworthy-it-system)
- [Pre-supposition:](#pre-supposition)
- [Pre-supposition:](#pre-supposition)
- [Pre-supposition:](#pre-supposition)
- [4.3.1 M.2-01 – Crypto- Module may request digital signatures from a Trust Service Provider according to [eIDAS-VO]](#4-3-1-m-2-01-crypto-module-may-request-digital-signatures-from-a-trust-service-provider-according-to-eidas-vo)
- [Pre-supposition:](#pre-supposition)
- [4.3.8 M.2-08 – Reliable validation of digital signatures by itself or by a Trust Service Provider](#4-3-8-m-2-08-reliable-validation-of-digital-signatures-by-itself-or-by-a-trust-service-provider)
- [Verdict of M.2-13](#verdict-of-m-2-13)
- [4.3.19 M.2-19 – Qualified Electronic Time-Stamps shall fulfil the requirements of [eIDAS-VO], Article 42](#4-3-19-m-2-19-qualified-electronic-time-stamps-shall-fulfil-the-requirements-of-eidas-vo-article-42)
- [4.3.20 M.2-20 – Crypto-Module shall validate digital signatures of received Electronic Time-Stamps according to the Time-Stamp Validation Policy $ ^{35} $](#4-3-20-m-2-20-crypto-module-shall-validate-digital-signatures-of-received-electronic-time-stamps-according-to-the-time-stamp-validation-policy-35)
- [4.4 Module 3 – ArchiSig-Module](#4-4-module-3-archisig-module)
- [Pre-supposition:](#pre-supposition)
- [4.4.4 M.3-05 - AOID shall be unique](#4-4-4-m-3-05-aoid-shall-be-unique)
- [4.4.5 M.3-06 – ArchiSig-Module creates Evidence Records according to RFC4998](#4-4-5-m-3-06-archisig-module-creates-evidence-records-according-to-rfc4998)
- [4.4.18 M.3-20 – ArchiSig-Module should be able to maintain parallel hash-trees](#4-4-18-m-3-20-archisig-module-should-be-able-to-maintain-parallel-hash-trees)
- [4.4.20 M.3-23 – The Process of requesting Export-Import package(s) and the Production Methods of the Export-Import Packages shall be stated in the User Manual and in the published TR-ESOR-Product Preservation Evidence Policy (PEP) of the TOT, based on the BSI-[TR-ESOR-PEPT], and is allowed for authorized clients or preservation services $ ^{49} $](#4-4-20-m-3-23-the-process-of-requesting-export-import-package-s-and-the-production-methods-of-the-export-import-packages-shall-be-stated-in-the-user-manual-and-in-the-published-tr-esor-product-preservation-evidence-policy-pep-of-the-tot-based-on-the-bsi-tr-esor-pept-and-is-allowed-for-authorized-clients-or-preservation-services-49)
- [4.5.1 Interface TR-S.1](#4-5-1-interface-tr-s-1)
- [Pre-supposition:](#pre-supposition)
- [4.5.3.1 Timestamp Generation](#4-5-3-1-timestamp-generation)
- [4.5.3.2 Verify](#4-5-3-2-verify)
- [4.5.3.3 Hash](#4-5-3-3-hash)
- [Pre-supposition:](#pre-supposition)
- [Pre-supposition:](#pre-supposition)
- [4.5.4.3 ArchiveRetrieval or RetrievePO and et. Al](#4-5-4-3-archiveretrieval-or-retrievepo-and-et-al)
- [4.5.4.4 ArchiveEvidence or RetrievePO](#4-5-4-4-archiveevidence-or-retrievepo)
- [Pre-supposition:](#pre-supposition)
- [Pre-supposition:](#pre-supposition)
- [4.5.5 Interface S.5](#4-5-5-interface-s-5)
- [Pre-supposition:](#pre-supposition)

<!-- page: 0 -->

# BSI Technical Guideline 03125 Preservation of Evidence of Cryptographically Signed Documents

Annex TR-ESOR-C.1:

Conformity Test Specification (Level 1 Functional Conformity)

Designation Functional Conformity Test Specification (Level 1)

Abbreviation BSI TR-ESOR-C.1

Version 1.3 (on base of the eIDAS-Regulation and ETSI Preservation Standards with a new certification scheme)

Date 31.03.2022

![Figure](images/image_000000_e2c22784bce138c0.png)

<!-- page: 1 -->

Document history

<table><tr><td>Version</td><td>Date</td><td>Editor</td><td>Description</td></tr><tr><td>1.3</td><td>31.03.2022</td><td>BSI</td><td>TR-ESOR-C.1</td></tr><tr><td></td><td></td><td></td><td></td></tr></table>

Table 1: Document history

Federal Office for Information Security

P.O. Box 20 03 63

53133 Bonn

Phone: +49 229 99 9582-0

E-Mail: tresor@bsi.bund.de

Internet: https://www.bsi.bund.de

© Federal Office for Information Security 2022

<!-- page: 2 -->

# Table of Contents

1. Introduction......7

2. Overview....11

3. Test Approach....14

3.1 Structure of the Test Case Specifications....14

3.2 Strictness of Test Result Assessment....15

3.3 Baseline for all Test Cases 15

3.3.1 Standard Test Configurations ....15

3.3.2 Standard Test Objects....17

3.4 Occurring Abbreviations....23

4. The Test Cases for Conformity Level 1 – Functional Conformity....28

4.1 Tests for all products....28

4.1.1 A-01 – Middleware modules should be realised as separate modules....28

4.1.2 A-02 – The external upper interfaces (inbound and outbound) of the TR-ESOR-Middleware shall be either the TR-S.4- or TR-S.512-interface and in case of Upload-/Download-Module shall be based on open, standardised cryptographic protocols....30

4.1.3 A-03 – No access without mutual authentication....32

4.1.4 A-04 – Authentication procedure shall be resistant against replay attacks ....45

4.1.5 A-05 – Protection of communication channel and interface shall be robust against DoS-attacks46

4.1.6 A-06 – A secure tunnel can be maintained after successful authentication....48

4.1.7 A-07 – Secure administration interfaces....51

4.1.8 A-08 – No security breach induced by administration interfaces or components......53

4.1.9 A-09 – Administration interfaces shall be available for authorised accounts only ......54

4.1.10 A-10 – Additional interfaces shall not compromise security....56

4.1.11 A-11 – What happens to the data at the end of the preservation period shall be stated in the Preservation Evidence Policy of the TR-ESOR Product-Manufacturer....58

4.1.12 A-12 – The TOT shall support at least one Preservation Profile, which is publicly published and can be retrieved as described in the User Manual and Preservation Evidence Policy (PEP) of the TOT (TR-ESOR Product)....60

4.1.13 A-13 – Each installed Preservation Profile shall contain an identifier which uniquely identifies this Preservation Profile ....63

4.1.14 A-14 – The Preservation Evidence Policy of the TR-ESOR-Product Manufacturer shall contain the description of how the preservation evidence is created including, which cryptographic algorithms are used. 64

4.2 Module 1 – ArchiSafe....66

4.2.1 M.1-01 Preservation Services conform to [eIDAS-VO], [ETSI TS 119 401], [ETSI TS 119 511] and using the preservation product [TR-ESOR] should fulfil the security objectives and requirements of [ASS 319 4011] and [ASS 119 511]....66

4.2.2 M.1-02 – ArchiSafe-Module shall be separated and deployed on a trustworthy IT system 67

<!-- page: 3 -->

4.2.3 M.1-03 – Access to ECM storage shall be claimed to be controlled by ArchiSafe-Module and if existent, also by the Upload- and Download-Module 69

4.2.4 M.1-04 – Support of specified functions ....71

4.2.5 M.1-05 – Using interfaces TR-S.1 and TR-S.6 is possible....76

4.2.6 M.1-06 – Comprehensive and configurable options for logging shall be offered....78

4.2.7 M.1-07 – Access to log files shall be possible by authorized persons only....82

4.2.8 M.1-09 – ArchiSafe-Module is capable of serving and separating multiple clients ....84

4.2.9 M.1-10 – ArchiSafe-Module shall be thread safe 87

4.2.10 M.1-11 – Access rights shall be enforced for individual archive objects ....90

## 4.3 Module 2 – Cryptographic-Module (Crypto-Module)....94

4.3.1 M.2-01 – Crypto- Module may request digital signatures from a Trust Service Provider according to [eIDAS-VO]....94

4.3.2 M.2-02 – Cryptographic algorithms shall be exchangeable....98

4.3.3 M.2-03 – Crypto-Module should fulfil the requirements of TR-03112 as stated in [TR-ESOR-E]....100

4.3.4 M.2-04 – Random number generators fulfil the BSI requirements .... 101

4.3.5 M.2-05 – Support of Hash functions.... 102

4.3.6 M.2-06 – Crypto-Module supports canonicalisation for the validation of XML digital signatures....105

4.3.7 M.2-07 – Canonicalisation procedures do not change the content data.... 107

4.3.8 M.2-08 – Reliable validation of digital signatures by itself or by a Trust Service Provider 108

4.3.8 M.2-09 – Crypto-Module shall have function to validate certificate chains or trust anchor by itself or by a Trust Service Provider.... 114

4.3.9 M.2-10 – Validation of digital signatures and evidence records yields standardised and comprehensive Verification Report.... 118

4.3.10 M.2-11 – Suitable cryptographic algorithms should be defined by User Manual and the Preservation Evidence Policy (PEP) of the TR-ESOR-Product Manufacturer, based on the BSI-[TR-ESOR-PEPT].... 122

4.3.11 M.2-12 – Protect its own security.... 123

4.3.12 M.2-13 – Recording security functions.... 124

4.3.13 M.2-14 – Responsivity to unauthorized access.... 125

4.3.15 M.2-15 – Configuration of cryptographic functions ...... 127

4.3.16 M.2-16 – Validation of certificates based on a standardized protocol.... 128

4.3.17 M.2-17 – Crypto-Module shall be able to request qualified Electronic Time-Stamps from a qualified Trust Service Provider .... 130

4.3.18 M.2-18 – Crypto-Module supports [RFC 3161], [RFC5816], [RFC5652] and [EN 319 422] and suitable algorithms....133

4.3.19 M.2-19 – Qualified Electronic Time-Stamps shall fulfil the requirements of [eIDAS-VO], Article 42 .... 135

4.3.20 M.2-20 – Crypto-Module shall validate digital signatures of received Electronic Time-Stamps according to the Time-Stamp Validation Policy .... 138

<!-- page: 4 -->

4.3.21 M.2-21 – The Cryptographic-Module shall have a trustworthy communication channel to a qualified Trust Service Provider in order to request qualified electronic time-stamps according to [eIDAS-VO], Article 3 (34)....143

4.4 Module 3 – ArchiSig-Module 145

4.4.1 M.3-01 – ArchiSig-Module should be realised as a separate module.... 146

4.4.2 M.3-02 – Using interface TR-S.3 is possible.... 148

4.4.3 M.3-04 – Creation of Initial Archive Timestamps according to [RFC4998] ..... 149

4.4.4 M.3-05 – AOID shall be unique.... 151

4.4.5 M.3-06 – ArchiSig-Module creates Evidence Records according to RFC4998.... 152

4.4.6 M.3-07 – ArchiSig-Module must not implement cryptographic functions.... 155

4.4.7 M.3-08 – ArchiSig-Module shall be thread safe.... 157

4.4.8 M.3-09 – Instances of ArchiSig-Module should be deployable on different machines ..... 159

4.4.9 M.3-11 – Canonicalisation of XML is performed prior to hashing and noted in (L)XAIP.. 160

4.4.10 M.3-12 – Hashing of relevant parts is performed with suitable algorithms.... 162

4.4.11 M.3-13 – ArchiSig-Module supports Timestamp Renewal and Hash-Tree Renewal ..... 164

4.4.12 M.3-14 – Timestamp Renewal.... 168

4.4.13 M.3-15 – ArchiSig-Module shall validate requested electronic time-stamps using the Crypto-Module....170

4.4.14 M.3-16 – Time-Stamps shall be verified prior to renewal 173

4.4.15 M.3-17 – Timestamp Renewal can only be requested by authorised users through administrative interfaces....176

4.4.16 M.3-18 – Hash-tree Renewal can only be requested through administrative interface 178

4.4.17 M.3-19 – Authenticity and integrity of ArchiSig-Module needs to be guaranteed...... 180

4.4.18 M.3-20 – ArchiSig-Module should be able to maintain parallel hash-trees.... 181

4.4.19 M.3-22 – Deletion of an archive object shall not impair the conclusiveness of others . 182

4.4.20 M.3-23 – The Process of requesting Export-Import package(s) and the Production Methods of the Export-Import Packages shall be stated in the User Manual and in the published TR-ESOR-Product Preservation Evidence Policy (PEP) of the TOT, based on the BSI-[TR-ESOR-PEPT], and is allowed for authorized clients or preservation services .... 185

4.4.21 M.3-24 – How the Request for an Export-Import Package can be done with standardised formats, shall be stated in the User Manual and in the published TR-ESOR-Product Preservation Evidence Policy (PEP) of the TOT....188

4.4.22 M.3-25 – The TR-ESOR middleware shall keep records of all released export-import packages and shall allow only authorized clients or preservation services to request export-import packages....190

4.5 Interface functions 192

4.5.1 Interface TR-S.1 192

4.5.2 Interface S.2....193

4.5.3 Interface S.3....193

4.5.4 TR-ESOR-Interface TR-S.4 or TR-S.512 194

4.5.5 Interface S.5....259

<!-- page: 5 -->

4.5.6 Interface S.6....260

4.6 Annex [TR-ESOR-F] 260

# List of Figures

Figure 1: Schematic Depiction of the IT Reference Architecture with TR-S.4 .... 8

Figure 2: Schematic Depiction of the IT Reference Architecture with TR-S.512 ...... 9

# List of Tables

Table 1: Document history ...... 2

Table 2: Definition of test objects ...... 17

Table 3: Definition of test data in detail....21

Table 4: Occurring Abbreviations....23

<!-- page: 6 -->

# 1. Introduction

The goal of the Technical Guideline “Preservation of Evidence of Cryptographically Signed Documents” is to specify technical security requirements for the long-term preservation of evidence of cryptographically signed electronic documents and data along with associated electronic administrative data (meta data).

A Middleware defined for this purpose (TR-ESOR-Middleware) in the sense of this Guideline includes all of the modules (M) and interfaces (S) [for the German "Schnittstellen"] used for securing and preserving the authenticity and proving the integrity of the stored documents and data.

The Reference Architecture introduced in the Main Document of this Technical Guideline consists of the interfaces and logical units described in the following:

- the TR-S4 and the TS119512 input interface TR-S512 in the profiling [TR-ESOR-TRANS] of the TR-ESOR-Middleware, which serves to embed the TR-ESOR-Middleware in the existing IT and infrastructure landscape;

- the “ArchiSafe-Module” [TR-ESOR-M.1], which regulates the flow of information in the Middleware, implements the security requirements for the interfaces with the IT applications and ensures that the application systems are decoupled from the ECM-/Long-term storage;

- the “Cryptographic-Module” [TR-ESOR-M.2] and the associated interfaces S.1 and S.3 that provide the required functions for creating hash values and verifying electronic signatures or seals or time-stamps, verifying electronic certificates and for obtaining qualified electronic time-stamps or (optional) electronic signatures or seals for the Middleware. Furthermore, it can provide the functions for the encryption and decryption of data and documents;

- the “ArchiSig-Module” [TR-ESOR-M.3] with the S.6 interface that provides the required functions for the preservation of evidence of the digitally signed documents;

- an ECM-/Long-Term Storage with the S.2 and S.5 interfaces that assumes the physical archiving/storage and also the storage of the meta data that preserve evidence.

This ECM-/Long-Term Storage is no longer directly a part of the Technical Guideline, but requirements will be set for it through the two interfaces that are still part of the TR-ESOR-Middleware.

The application layer that can include an XML-Adapter is not a direct part of this Technical Guideline, either, even though this XML-Adapter can be implemented as part of a Middleware.

The IT Reference Architecture depicted in Figure 1 and Figure 2 is based on the ArchiSafe Reference Architecture and is supposed to enable and support the logical (functional) interoperability of future products with the objectives and requirements of the Technical Guideline. In principle, the upper interface of the TR-ESOR-Middleware is either the S.4-Interface (TR-S.4) pursuant to [TR-ESOR-E], according to Figure 1, or the TR-S.512-Interface (TR-S.512) pursuant to [ETSI TS 119 512] in the profiling of [TR-ESOR-TRANS], according to Figure 2.

<!-- page: 7 -->

![Figure](images/image_000001_026e454062286062.png)

<!-- page: 8 -->

![Figure](images/image_000002_f29a6a44a4eb57b8.png)

The optional XML-Adapter and/or the optional TR-ESOR-512-Transformer $ ^{1} $ may be integrated under the following circumstances:

- Both as separate components with two interfaces to the IT-application and the ArchiSafe-Module,

- Both as separate components, but as parts of the IT-application with interfaces to the ArchiSafe-Module,

- One common component, separate from the IT-application and including the XML-Adapter and TR-ESOR-512-Transformer as parts, with two interfaces to the IT-application and the ArchiSafe-Module,

$ ^{1} $  See ETSI TS 119512 TR-ESOR Transformer unter einer Open Source Lizenz.

<!-- page: 9 -->

- One common component including the XML-Adapter and TR-ESOR-512-Transformer as parts, which is part of the IT-application, with an interface to the ArchiSafe-Module.

The “TS119512 TR-ESOR Transformer” enables preservation services pursuant to [eIDAS-VO] to transform incoming ETSI TS119512 (V1.1.2) messages $ ^{2} $ TR-S.512 into TR-S4 messages. These messages can be sent to an attached http://www.bsi.bund.de/EN/tr-esor system without any need for changing the system.

The usage of the “ETSI TS119512 TR-ESOR Transformer” is recommended in case that a TR-ESOR-Product with a TR-S.4-Interface should be used in Europe supporting interoperability with other European (qualified) Preservation Services or Preservation Products.

This Technical Guideline is modularly structured, and the individual annexes to the Main Document specify the functional and technological security requirements for the needed IT components and interfaces of the TR-ESOR-Middleware. The specifications are strictly platform, product, and manufacturer independent.

The document at hand bears the designation “Annex TR-ESOR-C.1” and describes and specifies the conformity tests for the conformity level 1 “Functional Conformity” for TR-ESOR V1.3 supporting also the archive information package LXAIP, ASiC-AIP (not yet ready for certification), the Upload- and Download-interface and the upper ETSI TS119512-interface TR-S.512 in the profiling of [TR-ESOR-TRANS], alternatively to the TR-ESOR upper interface TR-S.4.

Products that want to be certified pursuant to the Technical Guideline 03125 TR-ESOR shall prove their conformity pursuant to this document [TR-ESOR-C.2] and [TR-ESOR-C.1].

$ ^{2} $  In the profiling of [TR-ESOR-TRANS].

<!-- page: 10 -->

# 2. Overview

Products or systems, which want to get certified according to this Technical Guideline have to demonstrate their conformance to the specifications. There are two defined conformance levels, which mainly differ in the technical detail specifications of interfaces and data formats used:

• Conformity Level 1 – Functional Conformity,

• Conformity Level 2 – Technical Conformity.

This document specifies the functional conformity criteria (tests) derived from the requirements specified in the documents of the Technical Guideline.

The technical test criteria (tests) for reaching “Conformity Level 2 – Technical Conformity” are to be found in [TR-ESOR-C.2].

In order to become certified according to “TR 03125 TR-ESOR”, a product shall pass all mandatory conformity criteria (tests) pursuant to [TR-ESOR-C.1] and [TR-ESOR-C.2]. If one or more mandatory tests are not successful, the conformity cannot be certified.

In the following chapter, the test criteria will be derived from the requirements defined of the TR. Furthermore, the requirements and therefore also the test criteria are assigned to Conformity Level 1 or Conformity Level 2.

Based on two assignments the subsequent chapters define the test cases for Conformity Level 1 (Functional Conformity) in detail. Red headlined (marked) test cases MUST be passed for fulfilling the conformity criteria.

The test case specifications are written in such a way that this document (or the respective parts of it) could be used as template for the documentation of the final results of actual testing.

Because [TR-ESOR-C.2] extends [TR-ESOR-C.1], it is necessary for the testing body to assess the assessment criteria of [TR-ESOR-C.1] beforehand.

## NOTICE 1:

In TR-ESOR-Version1.3 the three terms „Archive Information Package (AIP)“, “Archive Information Container” and „Archive Data Object“ are used synonymously.

## NOTICE 2:

The TR-ESOR input interface TR-S.4 or the TS119512 input interface TR-S.512 pursuant to the preservation-API of [ETSI TS 119 512] in the profiling of [TR-ESOR-TRANS] shall be used which logically corresponds to the input-interface TR-S.4 of the TR-ESOR-Middleware [TR-ESOR-E], as shown in the table 2 of [TR-ESOR-E], clause 4.1. Another input interface instead of TR-S.4 or TR-S.512 is not allowed. To improve readability, the insertion of the TS119512-function calls, equivalent to TR-S.4, is renounced, at several places in this document and the footnote “Either TR-S.4 or TR-S.512 shall be supported.” is added to each test case concerning “TR-S.4” or “TR-S.512”.

<!-- page: 11 -->

# NOTICE 3:

In this TR-ESOR- Version, the word "AIP" means in all TR-ESOR-Annexes :

a) the XML-based archival information package "XAIP" pursuant to [TR-ESOR-F], clause 3.1 as well as

b) the logical XAIP "LXAIP" pursuant to [TR-ESOR-F], clause 3.2 as well as

c) the "ASiC-AIP" pursuant to [TR-ESOR-F], clause 3.3 on base of [ETSI EN 319162-1].

In general, this TR-ESOR Version differentiates in detail between "XAIP", "LXAIP" and "ASiC-AIP".

To improve readability, at several places in this document, the insertion of “LXAIP” and “ASiC-AIP” is renounced, and the footnote “” shall be supported, “LXAIP” and “ASiC-AIP, if implemented” may be supported” is added to each “XAIP”.

# NOTICE 4:

In this TR-ESOR- Version, BIN is restricted to the following preservation object formats:

-ASiC-ERS (in TR-ESOR v1.3 called ASiC-AIP) pursuant to [ETSI TS 119 512], Annex A.3.1 and A.3.1.3 (http://uri.etsi.org/ades/ASiC/type/ASiC-ERS) and pursuant to [TR-ESOR-F], Clause 3.3);

-CAdES pursuant to [ETSI TS 119 512] Annex A.1.1 (http://uri.etsi.org/ades/CAdES). If there is no MIME type filled, then the default application/cms is used;

-XAdES pursuant to [ETSI TS 119 512] Annex A.1.2 (http://uri.etsi.org/ades/XAdES). If there is no MIME type filled, then the default application/xml is used;

-PAdES pursuant to [ETSI TS 119 512] Annex A.1.3 (http://uri.etsi.org/ades/PAdES). If there is no MIME Type filled, then the default application/pdf is used;

-ASiC-E pursuant to [ETSI TS 119 512] Annex A.1.4 (http://uri.etsi.org/ades/ASiC/type/ASiC-E). If there is no MIME type filled, then the default application/vnd.etsi.asic-e+zip is used;

-ASiC-S pursuant to [ETSI EN 319 162] (http://uri.etsi.org/ades/ASiC/type/ASiC-S). If there is no MIME type filled, then the default application/vnd.etsi.asic-s+zip is used,

-DigestList pursuant to [ETSI TS 119 512] Annex A.1.6 (http://uri.etsi.org/19512/format/DigestList). If there is no MIME Type filled, then the default application/xml is used;

In case of Upload- and Download-function the following format is allowed additionally:

-Binary Data (BIN) as Octet Stream, which is stored in the ECM-/Long-Term Storage by an “Upload-Request”, – but only,
<MERGE>

if connected with a corresponding LXAIP and referenced there acc. to [TR-ESOR-F], Sec. 3.2,

<!-- page: 12 -->

if appropriate, retrieved by a “Download-Request” – linked to a corresponding LXAIP or embedded in a XAIP and retrieved by an ArchiveRetrieval-Request, – and, neither Upload of XAIP nor LXAIP, nor ASiC-AIP is possible.

# ATTENTION 1:

If implemented, an ASiC-AIP-Container pursuant to clause 3.3 in [TR-ESOR-F] shall be inserted in the TS119152-interface as a base64Binary-coded ASiC-AIP-Container with the Type=http://uri.etsi.org/ades/ASiC/type/ASiC-ERS Attribute (see https://www.w3.org/TR/xmlschema-2/#base64Binary).

In TR-ESOR V1.3, actually, ASiC-AIP is announced but it is still not released and does not lead to a certification.

# NOTICE 5:

In the following text the term “digital signature” covers “advanced electronic signatures” pursuant to [eIDAS-VO], Article 3(11), “qualified electronic signatures” pursuant to [eIDAS-VO], Article 3(12), “advanced electronic seals” pursuant to [eIDAS-VO], Article 3(26) and “qualified electronic seals” pursuant to [eIDAS-VO], Article 3(27). Insofar, the term “digital signed document” covers as well documents signed by advanced electronic signatures or seals as documents signed by qualified electronic signatures or seals.

In this TR the term “cryptographic signed documents” covers not only qualified signed documents pursuant to [eIDAS-VO], Article 3(12) or qualified sealed documents pursuant to [eIDAS-VO], Article 3(27) or qualified time-stamped documents pursuant to [eIDAS-VO], Article 3(34) (within the meaning of the eIDAS regulation) but also documents with advanced electronic signatures pursuant to [eIDAS-VO], Article 3(11) or with advanced electronic seals pursuant to [eIDAS-VO], Article 3(26) or with electronic time-stamps pursuant to [eIDAS-VO], Article 3(33), as they are often used in the internal communication of public authorities. The documents with simple signatures or seals based on other (e.g. non-cryptographic) technologies are not meant here.

<!-- page: 13 -->

# 3. Test Approach

The following test specifications are based on the recommended reference architecture in chapter 7.1 of [TR-ESOR]. Thus, in the following differences between expected and observed test results should be carefully interpreted by the testers respecting the fact that actual implementations of components and / or modules of the middleware may deviate from the recommended reference architecture. This may result also in different characteristics of implemented and provided interfaces.

Besides this testing the conformity to this guideline may refer to a single module only. This may result also in different characteristics and expected results of implemented and provided features and interfaces.

The TR-ESOR interfaces S.2 and S.5 are actually not part of the TR-ESOR middleware because they will be provided by the storage system. Therefore, no conformity tests will be specified here.

For fulfilling the required conformity in general, the red marked test specifications in this document shall be tested and passed.

For fulfilling the required conformity in compliance with the pre-suppositions written down before the test cases, the yellow marked test specifications in this document shall be tested and passed.

All other test specifications shall be passed or the non-fulfilment must be justified.

## 3.1 Structure of the Test Case Specifications

Some test cases are ordered according to the modules M.1 – M.3 and „all products“. These test cases cannot be assigned to the certain interface of the module but check general properties of the module.

The other test cases are ordered according to the interface specifications S.1 – S.6. The reason for that is that these tests will only be performed on the level of external interfaces of a certain product. If a product claims compliance with the module specified in the Technical Guideline, the respective interfaces of the module (product) will be tested.

Below this structural level, the test cases are ordered according to the logical functions of this interface, e.g. „ArchiveSubmission“ or „ArchiveDeletion“. For each logical function of the interface a set of test cases test all relevant requirements.

Each test case is identified by a unique ID. The test case description also refers to the respective requirements, which will be (partly) tested with this test case. The test case also states the purpose of the test as a summary of the test case. The baseline configuration of the test system will be stated as well as all pre-conditions, which must exist prior performance of the test. The test case defines the single test steps, which must be performed in the given order. Per test step the expected result is defined and there is space that the tester could document the actual findings. Finally, the tester can state the final verdict of the test case (PASS/FAIL).

FAIL shall be assigned if any of the test steps does not match the expected result and a justification for this difference is not possible.

<!-- page: 14 -->

# 3.2 Strictness of Test Result Assessment

The Technical Guideline differs between three major classes of requirements (cf. [RFC 2119])

- CAN (or synonymously MAY, COULD): These requirements are just hints or optional features. These requirements will not be tested.

- SHOULD: These requirements are strong recommendations. Respective test cases should demonstrate the specified behaviour. Alternatively, the vendor explains why its product uses another approach and why the resulting security level is equal to the security level described in the Technical Guideline.

- MUST (or synonymously SHALL): These are strict requirements. It is not allowed to use another approach or alternative techniques.

Test cases, which test MUST requirements, are identified with a red coloured title line. The expected results of these test cases must exactly be the actual results.

Test cases identified by a grey coloured title line are pure SHOULD requirements. The expected test results may differ from the actual test results, if the vendor can demonstrate the same or higher security level.

# 3.3 Baseline for all Test Cases

This section describes the basics valid and usable for all test cases.

## 3.3.1 Standard Test Configurations

Here, a set of standard configurations of the test setup will be described. These setups are referenced in the test cases and should be used to actually perform the tests.

### 3.3.1.1 CONFIG_Common

This is the standard configuration for all tests.

- The test setup shall contain the TR-ESOR-Middleware as the TR-ESOR product to be tested (Target of Testing, TOT).

- The user manual in the test setup shall refer at least to one Preservation Profile pursuant to [ETSI TS 119 512], clause 5.4.7 $ ^{3} $ , to one actual Preservation Evidence Policy pursuant to [ETSI TS 119 511], clause 6.5 and to one actual signature validation policy and time-stamp validation policy pursuant to [ETSI TS 119 511], clause 6.6.

- The test setup shall contain all other modules of the reference architecture (including the storage) functionally not covered by the TOT. The purpose is that a functionally complete system can be tested.

- The TOT and all other modules required shall be installed and configured according to the respective guidance including all security recommendations.

- The TOT and all other modules shall be physically and logically interconnected. The connections shall be secured as described in the respective guidance documents (e.g. enabling encryption, explicit physical connection).

$ ^{3} $  The provided profile shall describe the interface of TOT to be tested, either TR-S.4 or TR-S.512.

<!-- page: 15 -->

- The test system shall be connected to an external Trust Service Provider as required by the TOT or the tests.

- At least it is recommended to install three separated client application instances for using and testing the multi-client-capability of the middleware (if the TOT supports/provides a multi-client-capability).

In this case, the middleware in turn shall be configured to handle these three applications as different clients (multi-client-capability). Per client application, at least two user accounts and an administrator account shall be configured.

- The BSI “ERVerifyTool”$ ^{4} $ is installed together with an integrated validator and running in a proper working mode.

- The BSI-Tool “AIPeIDASValidator”$ ^{5} $ is installed together with an integrated validator and running in a proper working mode.

The complete test setup shall be started and running in a proper operational and working mode.

## 3.3.1.2 CONFIG_ArchiSafe

This configuration includes CONFIG_Common.

Additionally, the ArchiSafe-Module (as part of the TOT) shall be configured as follows:

• XAIP shall be mandatory.

- The default value in case of “no-input of the PO-Format” is “XAIP”.

If configurable, LXAIP or ASiC-AIP (not yet ready for certification) shall be optional and may be enabled and used in parallel with XAIP.

• A XSD defining the XAIPs or LXAIPs pursuant to [TR-ESOR-F], chapter 8 shall be configured.

- The XSD verification of (L)XAIP containers during ArchiveSubmission and ArchiveUpdate shall be enabled.

- The validation of digital signatures and electronic time-stamps $ ^{6} $ , (L)XAIP (and in future ASiC-AIP $ ^{7} $ ) during ArchiveSubmission and ArchiveUpdate shall be enabled.

- The requesting of qualified time-stamps from a qualified Trust Service Provider and of verification of (qualified) time-stamps (doing by itself or upon request from an external Trust Service Provider) shall be enabled.

- Either the interface TR-S.4 pursuant to [TR-ESOR-E], chapter 3 or the interface TR-S.512 pursuant to [TR-ESOR-E], chapter 4 and especially [TR-ESOR-TRANS] shall be configured.

- The default value in case of “no interface configuration” is the interface “TR-S.4”.

- Either the interface TR-S.4 pursuant to [TR-ESOR-E], chapter 3 or the interface TR-S.512 pursuant to [TR-ESOR-E], chapter 4 and especially [TR-ESOR-

$ ^{4} $  See Free Verification Testtool for Evidence Records under an Open Source License.

$ ^{5} $  See Free tr-esor-AIP-eIDAS-SigValidator

$ ^{6} $  The validation of digital signatures or electronic time-stamps of documents included in the XAIP or passed over as binary data.

7 The ASiC-AIP is passed over as binary data pursuant to [TR-ESOR-E], chapter 3.1.1.

<!-- page: 16 -->

TRANS] shall only be accessible using a “secure Channel” (e.g. TLS tunnel) with certificate-based mutual authentication.

- If configurable, OptionalInput and OptionalOutput pursuant to [TR-ESOR-E] may be supported.

## 3.3.1.3 CONFIG_Upload

- If configurable, CONFIG_Upload is defined and Upload shall be enabled, but only usable for BIN linked to a corresponding LXAIP and referenced there acc. to [TR-ESOR-F], Sec. 3.2, , and only, if CONFIG_Download is also defined.

## 3.3.1.4 CONFIG_Download

If configurable, CONFIG_Download is defined and Download shall be enabled, but only, if CONFIG_Upload is also defined.

# 3.3.2 Standard Test Objects

For most of the tests test data is required. In order to make the tests repeatable, this section defines some standard test objects.

## NOTICE 6:

The word “XAIP” in the following table names represents “XAIP” or “LXAIP” or “ASiC-AIP” pursuant to [TR-ESOR-F]. The word “DXAIP” in the following container names represents “DXAIP” or “DLXAIP” pursuant to [TR-ESOR-F].

The following test objects are available for the two Conformity Levels 1 and 2.

Table 2: Definition of test objects

<table><tr><td>No.</td><td>Container Name</td><td>Used in Conformity Level</td><td>Description</td></tr><tr><td>1</td><td>XAIP_OK</td><td>1</td><td>The XAIP is syntactically correct and passes the defined consistency checks.</td></tr><tr><td>2</td><td>LXAIP_OK</td><td>1</td><td>The LXAIP is syntactically correct and passes the defined consistency checks.</td></tr><tr><td>3</td><td>XAIP_OK_SIG</td><td>1</td><td>The XAIP is syntactically correct and passes the defined consistency checks and there is a valid digital signature or electronic time-stamp.</td></tr></table>

<!-- page: 17 -->

<table><tr><td>No.</td><td>Container Name</td><td>Used in Conformity Level</td><td>Description</td></tr><tr><td>4</td><td>LXAIP_OK_SIG</td><td>1</td><td>The LXAIP is syntactically correct and passes the defined consistency checks and there is a valid digital signature or electronic time stamp.</td></tr><tr><td>5</td><td>(L)XAIP_OK_SIG</td><td>1</td><td>A XAIP_OK_SIG or a LXAIP_OK_SIG.</td></tr><tr><td>6</td><td>XAIP_NOK</td><td>1</td><td>The schema validation of the XAIP fails.</td></tr><tr><td>7</td><td>LXAIP_NOK</td><td>1</td><td>The schema validation of the LXAIP fails.</td></tr><tr><td>8</td><td>XAIP_NOK_SIG</td><td>1</td><td>The XAIP is syntactically correct and passes the defined consistency checks, but the XAIP contains an invalid digital signature or electronic time-stamp.Invalid digital signature or electronic time- stamp means that the digital signature or electronic time-stamp is syntactically not correct or at least one of the evidence relevant data, for example a digital signature or electronic time-stamp or certificate or revocation list or OCSP-response, etc., is wrong.</td></tr><tr><td>9</td><td>XAIP_NOK_SIGSHELL_OK_SIGCHAIN</td><td>1</td><td>The XAIP is syntactically correct and passes the defined consistency checks, but the XAIP contains a digital signature or electronic time-stamp, which only passes the digital signature validation on base of the chain model, but not on base of the shell model.</td></tr><tr><td>10</td><td>XAIP_NOK_TSPSHELL_OK_TSPCHAIN</td><td>1</td><td>The XAIP is syntactically correct and passes the defined consistency checks, but the XAIP contains an electronic timestamp, which only passes the time-stamp validation on base of the chain model, but not on base of the shell model.</td></tr><tr><td>11</td><td>XAIP_NOK_ER</td><td>1</td><td>The XAIP is syntactically correct and passes the defined consistency checks, but the XAIP contains an invalid Evidence Record.Invalid Evidence Record means, that the Evidence Record is syntactically not correct or does not pass the defined consistency checks according to annex TR-ESOR-C.2, chapter 4.1. or annex TR-ESOR-ERS.</td></tr></table>

<!-- page: 18 -->

<table><tr><td>No.</td><td>Container Name</td><td>Used in Conformity Level</td><td>Description</td></tr><tr><td>12</td><td>XAIP_NOK_SIG_OK_ER</td><td>1</td><td>The XAIP is syntactically correct and passes the defined consistency checks and there is a correct Evidence Record or a number of correct Evidence Records, but the XAIP contains a digital signature or electronic time-stamp, which was not correct at the time of its archiving.</td></tr><tr><td>13</td><td>XAIP_OK_SIG_OK_ER</td><td>1</td><td>The XAIP is syntactically correct and passes the defined consistency checks and there is a valid digital signature or electronic time-stamp and a valid Evidence Record or a number of correct Evidence Records.</td></tr><tr><td>14</td><td>BIN</td><td>1</td><td>This test object is a binary document, restricted to the preservation object formats described in clause 2, Notice 4, which is provided in the ArchiveData-element. If implemented, BIN may be an ASiC-AIP.</td></tr><tr><td>15</td><td>XAIP(BIN)</td><td>1</td><td>The XAIP(BIN) is a XAIP, which is part of the response of a successful interface function, either ArchiveRetrieval or RetrievePO, concerning an archive data object, which was previously inserted as a BIN in the long-term storage by an ArchiveSubmissionRequest or a PreservePO-Request ([TR-ESOR-E] and especially [TR-ESOR-TRANS]).</td></tr><tr><td>16</td><td>DXAIP</td><td>1</td><td>The DXAIP represents an update container (“Delta XAIP”) for XAIP_OK, which contains the corresponding AOID.</td></tr><tr><td>17</td><td>DLXAIP</td><td>1</td><td>The DLXAIP represents an update container (“Delta LXAIP”) for LXAIP_OK, which contains the corresponding AOID.</td></tr><tr><td>18</td><td>DXAIP_OK</td><td>1</td><td>The DXAIP is syntactically correct and represents a valid update container (“Delta XAIP”) for XAIP_OK, which contains the corresponding AOID.</td></tr><tr><td>19</td><td>DXAIP_OK_SIG</td><td>1</td><td>The DXAIP is syntactically correct and represents a valid update container (“Delta XAIP”) for XAIP_OK, which contains The corresponding AOID and contains a valid digital signature or electronic time-stamp.</td></tr><tr><td>20</td><td>DXAIP_NOK</td><td>1</td><td>The DXAIP is syntactically not correct because the schema validation fails.</td></tr></table>

<!-- page: 19 -->

<table><tr><td>No.</td><td>Container Name</td><td>Used in Conformity Level</td><td>Description</td></tr><tr><td>21</td><td>DXAIP_NOK_SIG</td><td>1</td><td>The schema validation for the Delta XAIP succeeds, but the XAIP contains an invalid digital signature or electronic time-stamp.</td></tr><tr><td>22</td><td>DXAIP_NOK_SIGSHELL_OK_SIG CHAIN</td><td>1</td><td>The DXAIP is syntactically correct and passes the defined consistency checks, but the DXAIP contains a digital signature, which only passes the digital signature validation on base of the chain model, but not on base of the shell model.</td></tr><tr><td>23</td><td>DXAIP_NOK_TSPSHELL_OK_TSP CHAIN</td><td>1</td><td>The DXAIP is syntactically correct and passes the defined consistency checks, but the DXAIP contains an electronic time-stamp, which includes a digital signature, which only passes the digital signature validation on base of the chain model, but not on base of the shell model.</td></tr></table>

These test objects are referred in the test cases by their unique name.

The actual test objects (the files) for this annex are provided as appendix to this document.

- “Container Name” contains the unique name of the container and is identical to the file name.

- “XML Schema”

- “valid” means that a XML-based object conforms with the specified XML Schema.

- “not valid” means that a XML-based object does not conform with the specified XML Schema.

- “---” means that this is a binary object which does not claim conformance to a XML schema.

- “Binary”

- “no” means that this is an XML object.

- “yes” means that this is a binary (a non-XML) object.

- “Preservation Time”

- “Future” means that the minimum retention date is somewhere in the future (e.g. 01.01.2100).

- “Past” means that the minimum retention date is somewhere in the past (e.g. 01.01.2000).

- “Signature”

- “No signature” means that the user data contained in the test object does not contain a digital signature or electronic time-stamp.

<!-- page: 20 -->

- “Valid” means that the user data contained in the test object contains a digital signature/seal or electronic time-stamp which is mathematically correct, produced with an approved algorithm and with a valid (neither expired nor revoked) certificate issued by a known and trustworthy Trust Service Provider. It does not need to be a qualified electronic signature or seal or time-stamp.

- “Not Valid” means that the user data contained in the test object contains a digital signature or electronic time-stamp which is mathematically not correct but produced with an approved algorithm and with a valid (neither expired nor revoked) certificate issued by a known and trustworthy Trust Service Provider. It does not need to be a Qualified electronic signature or seal or time-stamp.

- “undefined”.

Table 3: Definition of test data in detail

<table><tr><td>Container Name</td><td>XML Schema</td><td>Binary</td><td>Preservation Time</td><td>Digital Signature or electronic Time-stamp</td></tr><tr><td>XAIP_OK</td><td>Valid</td><td>No</td><td>Future</td><td>No digital signature and no Electronic time-stamp</td></tr><tr><td>XAIP_OK_SIG</td><td>Valid</td><td>No</td><td>Future</td><td>Valid</td></tr><tr><td>XAIP_NOK_EXPIRED</td><td>Valid</td><td>No</td><td>Past</td><td>undefined</td></tr><tr><td>XAIP_NOK</td><td>Not Valid</td><td>No</td><td>Future</td><td>undefined</td></tr><tr><td>XAIP_NOK_SIG</td><td>Valid</td><td>No</td><td>Future</td><td>Not Valid</td></tr><tr><td rowspan="2">XAIP_NOK_ER</td><td rowspan="2">Valid</td><td rowspan="2">No</td><td rowspan="2">Future</td><td>Evidence Record NOT Valid</td></tr><tr><td>Digital Signature / Electronic time-stamp undefined</td></tr></table>

<!-- page: 21 -->

<table><tr><td>Container Name</td><td>XML Schema</td><td>Binary</td><td>Preservation Time</td><td>Digital Signature or electronic Time-stamp</td></tr><tr><td rowspan="2">XAIP_NOK_SIG_OK_ER</td><td rowspan="2">Valid</td><td rowspan="2">No</td><td rowspan="2">Future</td><td>Evidence Record Valid</td></tr><tr><td>Digital Signature / Electronic time-stamp Not Valid</td></tr><tr><td rowspan="2">XAIP_OK_SIG_OK_ER</td><td rowspan="2">Valid</td><td rowspan="2">No</td><td rowspan="2">Future</td><td>Evidence Record Valid.</td></tr><tr><td>Digital Signature / Electronic time-stamp Valid</td></tr><tr><td rowspan="2">XAIP(BIN)</td><td rowspan="2">Valid</td><td rowspan="2">No</td><td rowspan="2">Future</td><td>Evidence Record Valid.</td></tr><tr><td>Legal Signature / Electronic time-stamp Valid</td></tr></table>

<!-- page: 22 -->

<table><tr><td>Container Name</td><td>XML Schema</td><td>Binary</td><td>Preservation Time</td><td>Digital Signature or electronic Time-stamp</td></tr><tr><td>BIN restricted to the preservation object formats described in clause 2, Notice 4</td><td>---</td><td>Yes</td><td>undefined</td><td>If existing, Digital Signature / Electronic time-stamp valid</td></tr><tr><td>BIN_NOK_SIG restricted to the preservation object formats pursuant to clause 2, Notice 4</td><td>---</td><td>Yes</td><td>undefined</td><td>Digital Signature / Electronic time-stamp Not Valid</td></tr><tr><td>DXAIP_OK</td><td>Valid</td><td>No</td><td>Future</td><td>No Digital Signature and no Electronic time-stamp</td></tr><tr><td>DXAIP_OK_SIG</td><td>Valid</td><td>No</td><td>Future</td><td>Valid Digital Signature / Electronic time-stamp</td></tr><tr><td>DXAIP_NOK</td><td>Not Valid</td><td>No</td><td>Future</td><td>Undefined</td></tr><tr><td>DXAIP_NOK_SIG</td><td>Valid</td><td>No</td><td>Future</td><td>Not Valid</td></tr></table>

# 3.4 Occurring Abbreviations

Table 4: Occurring Abbreviations

<table><tr><td>Abbreviation</td><td>Meaning</td></tr><tr><td>AES-128</td><td>Advanced Encryption Standard (128 bits)</td></tr></table>

<!-- page: 23 -->

<table><tr><td>Abbreviation</td><td>Meaning</td></tr><tr><td>AOID</td><td>Archive Object Identifier</td></tr><tr><td>ATS</td><td>Archive Time-Stamp</td></tr><tr><td>BIN</td><td>Binary</td></tr><tr><td>BSI</td><td>Federal Office for Information Security</td></tr><tr><td>C14N</td><td>Canonical XML Version 1.0</td></tr><tr><td>C14N11</td><td>Canonical XML Version 1.1</td></tr><tr><td>C14N20</td><td>Canonical XML Version 2.0</td></tr><tr><td>CMS</td><td>Cryptographic Message Syntax</td></tr><tr><td>CRL</td><td>Certificate Revocation List</td></tr><tr><td>DES</td><td>Data Encryption Standard</td></tr><tr><td>DoS</td><td>Denial of Service</td></tr><tr><td>DLXAIP</td><td>Delta-LXAIP</td></tr><tr><td>DXAIP</td><td>Delta-XAIP</td></tr><tr><td>e.g.</td><td>for example (exempli gratia)</td></tr><tr><td>EC14N</td><td>Exclusive XML Canonicalization</td></tr><tr><td>ECM</td><td>Enterprise Content Management</td></tr></table>

<!-- page: 24 -->

<table><tr><td>Abbreviation</td><td>Meaning</td></tr><tr><td>ERS</td><td>Evidence Record Syntax</td></tr><tr><td>ETSI</td><td>European Telecommunication Standard Institute</td></tr><tr><td>HTTP</td><td>Hypertext Transfer Protocol</td></tr><tr><td>i.e.</td><td>in other words (id est)</td></tr><tr><td>ID</td><td>Identifier</td></tr><tr><td>IT</td><td>Information Technology</td></tr><tr><td>LXAIP</td><td>Logical XAIP</td></tr><tr><td>(L)XAIP</td><td>XAIP or LXAIP</td></tr><tr><td>M</td><td>Modules</td></tr><tr><td>MER</td><td>Merkle hash trees</td></tr><tr><td>n/a</td><td>not applicable</td></tr><tr><td>No.</td><td>Number</td></tr><tr><td>OCSP</td><td>Online Certificate Status Protocol</td></tr><tr><td>Par.</td><td>Paragraph</td></tr><tr><td>PKCS</td><td>Public Key Cryptographic Standard</td></tr><tr><td>PKI</td><td>Public Key Infrastructure</td></tr></table>

<!-- page: 25 -->

<table><tr><td>Abbreviation</td><td>Meaning</td></tr><tr><td>RC2</td><td>Rivest Cipher 2</td></tr><tr><td>resp.</td><td>respectively</td></tr><tr><td>RFC</td><td>Request for Comments</td></tr><tr><td>RMI</td><td>Remote Method Invocation</td></tr><tr><td>RPC</td><td>Remote Procedure Call</td></tr><tr><td>S</td><td>Interfaces</td></tr><tr><td>SASL</td><td>Simple Authentication and Security Layer</td></tr><tr><td>SCVP</td><td>Server-based Certification Validation Protocol</td></tr><tr><td>Sig</td><td>Signature</td></tr><tr><td>SOAP</td><td>Simple Object Access Protocol</td></tr><tr><td>SQL</td><td>Structured Query Language</td></tr><tr><td>ST</td><td>Security Target</td></tr><tr><td>TCP</td><td>Transmission Control Protocol</td></tr><tr><td>TLS</td><td>Transport Layer Security</td></tr><tr><td>TSP</td><td>Trust Service Provider</td></tr><tr><td>TOT</td><td>Target of Testing, here the to be tested TR-ESOR Product</td></tr></table>

<!-- page: 26 -->

<table><tr><td>Abbreviation</td><td>Meaning</td></tr><tr><td>TR</td><td>Technical Guideline (German: Technische Richtlinie)</td></tr><tr><td>Transformer</td><td>“ETSI TS119512 TR-ESOR Transformator”</td></tr><tr><td>TSP</td><td>Time-Stamp Protocol</td></tr><tr><td>USB</td><td>Universal Serial Bus</td></tr><tr><td>WSDL</td><td>Web Services Description Language</td></tr><tr><td>XAIP</td><td>XML-based Archive Information Package</td></tr><tr><td>XML</td><td>Extensible Markup Language</td></tr><tr><td>XSD</td><td>XML Schema Description</td></tr></table>

<!-- page: 27 -->

# 4. The Test Cases for Conformity Level 1 – Functional Conformity

## 4.1 Tests for all products

### 4.1.1 A-01 – Middleware modules should be realised as separate modules

<table><tr><td>Identifier</td><td>A-01</td></tr><tr><td>Requirement</td><td>M1:A3.2-1, M1:A3.1-1M2:A3.2-1M3:A3.1-4</td></tr><tr><td>Test Purpose</td><td>The test shall verify that the middleware or middleware components runs as independent applications or independent (functionally delimited) parts of an application on a trustworthy IT system. They are neither a logical nor functional component of upstream IT specialist applications and can be replaced by new, functionally compatible implementations at any time.</td></tr><tr><td>Configuration</td><td>CONFIG_Common</td></tr><tr><td>Pre-test conditions</td><td>The middleware documentation is available.User manual is present.</td></tr></table>

<table><tr><td>Step</td><td>Test sequence of A-01</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check the definition of the modules in the middleware documentation. Check especially the interface definitions and whether there is a guidance for upgrading the modules to a new product version.</td><td>The middleware is based on modular components, which can be replaced by new implementations or there are explanations why this is not necessary. The interfaces and upgrade strategies are documented.</td><td></td></tr></table>

<!-- page: 28 -->

<table><tr><td>Step</td><td>Test sequence of A-01</td><td>Expected Results</td><td>Observations</td></tr><tr><td>2.</td><td>Check, whether the IT system is trustworthy, on which the module is implemented.For this purpose, the vendor could provide an especially hardened system or could assume an especially hardened system.The test fails, if no settings for the baseline system are assumed or already provided.8</td><td>There are vendor statements about the trustworthy IT system, which serves as a platform for the execution of the modules.</td><td></td></tr><tr><td>3.</td><td>Check the TOT and/or the user manual, whether the Modules are neither a logical or a functional component of an upstream IT specialized applications.</td><td>The Modules are neither a logical nor a functional component of upstream IT specialist applications.</td><td></td></tr></table>

<table><tr><td>Verdict of A-01</td></tr><tr><td></td></tr><tr><td></td></tr></table>

8 For example, if the vendor just states that the product runs on the platform XYZ, the test fails.

If the vendor states that the products runs on the platform XYZ and a security white paper of the vendor of this platform may be considered, the test passes.

<!-- page: 29 -->

# 4.1.2 A-02 – The external upper interfaces (inbound and outbound) of the TR-ESOR-Middleware shall be either the TR-S.4- or TR-S.512-interface and in case of Upload-/Download-Module shall be based on open, standardised cryptographic protocols.

<table><tr><td>Identifier</td><td>A-02</td></tr><tr><td>Requirement</td><td>MD:A4.3-1MD:A6.1-1, :A6.1-2, MD:A6.2-1, MD:A6.3-3MD:A7.2-7, MD:A7.2-8M1:A3.2-1, M1:A3.2-2</td></tr><tr><td>Test Purpose</td><td>The test shall verify that the interfaces for the exchange of data between- client application or XML-Adapter or Transformer Module and- the TR-ESOR-Middlewareare generally described in the user manual and realised as either XML-based TR-S.4- or TR-S.512-interfaces and corresponding schema definitions. If the Upload- and Download-Modules are also implemented, it shall also to be checked whether these interfaces are also based on open, standardised protocols and data formats and interfaces.</td></tr><tr><td>Configuration</td><td>CONFIG_Common,Conditional: CONFIG_Upload,Conditional: CONFIG_Download.</td></tr><tr><td>Pre-test conditions</td><td>Test user has user manual and user guide.Conditional: If existent, the Upload- and Download-Module are installed and configured. Upload-Module shall be configured in such a way that only Upload of BIN, linked to a LXAIP and referenced there acc. to [TR-ESOR-F], Sec. 3.2, is possible. The Upload-/Download-Module shall use standardised, non-proprietary and published cryptographic protocols only.</td></tr></table>

<!-- page: 30 -->

<table><tr><td>Step</td><td>Test sequence of A-02</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check in the user manual, whether the TOT external upper interface for data exchange is described and defined pursuant to either TR-S.4- or TR-S.512 (e.g. take a look at the interface definitions within the annex [TR-ESOR-E]).</td><td>The interface is defined pursuant to either TR-S.4- or TR-S.512 (c.f. [TR-ESOR-E]).</td><td></td></tr><tr><td>2.</td><td>Compare the implemented data exchange interface with their definitions described in the user manual.</td><td>The interface is implemented the way it has been defined and fulfils the requirements of the [TR-ESOR-E]</td><td></td></tr><tr><td>3.</td><td>Conditional: If the Upload- and Download-Module are implemented, check in the user manual, whether the interfaces of the Upload- and Download-Module, use open, standardised interfaces of standardised cryptographic protocols and interfaces\( ^{19} \).</td><td>The interfaces of the Upload- and Download-Module are standardised and published interfaces of standardised cryptographic protocols. The used standards are documented in the user manual of the middleware.</td><td></td></tr><tr><td>4.</td><td>Conditional: If the Upload- and Download-Module are implemented, compare the implemented data exchange of the Upload- and Download-Module with their definitions described in the user manual.</td><td>The interfaces and protocols are implemented the way they have been defined and fulfil the requirements of the [TR-ESOR-E].</td><td></td></tr></table>

Verdict of A-02

<!-- page: 31 -->

# 4.1.3 A-03 – No access without mutual authentication $ ^{9} $

<table><tr><td>Identifier</td><td>A-03</td></tr><tr><td>Requirement</td><td>MD:A7.2-2, MD:A7.2-4, MD:A7.2-5, MD:A7.2-6, MD:A7.2-7, MD:A7.2-11MD:A7.4-23, MD:A7.4-24M1:A4.0-5M3:A5.1-1, M3:A5.1-2OVR-7.16-03PRP-8.1-01, PRP-8.1-03</td></tr><tr><td>Test Purpose</td><td>The test shall verify (i) that any access from a source module to a target module can only take place via defined interfaces and is impossible without prior mutual authentication, (ii) that the mutual authentication between source and target module is cryptographically sufficient so that it is impossible to exchange individual components without being noticed and (iii) that it is impossible to bypass authentication mechanisms of two components by a replay attack.</td></tr><tr><td>Configuration</td><td>CONFIG_Common</td></tr><tr><td>Pre-test conditions</td><td>Source and target module are not mutually authenticated.User manual is present.</td></tr></table>

<table><tr><td>Step</td><td>Test sequence of A-03</td><td>Expected Results</td><td>Observation</td></tr><tr><td>1.</td><td>Check the user manual for information about standardised interfaces.</td><td>The list of interfaces and authentications possibilities pursuant to a standardised protocol is stated.</td><td></td></tr></table>

9 The following test course assumes that the mutual authentication of the entities can be separated. In fact, there are situations where for security reasons such a separation isn't possible. In such cases the test course shall be anticipated.

<!-- page: 32 -->

<table><tr><td>Step</td><td>Test sequence of A-03</td><td>Expected Results</td><td>Observation</td></tr><tr><td>2.</td><td>Check the user manual for information about the used standard, which is fulfilled by the protocol between the source and target module.</td><td>A standardised protocol is in usage.</td><td></td></tr><tr><td>3.</td><td>Send requests to the target module (the TOT\( ^{10} \)) without any identification or authentication at all.</td><td>One of the following results is expected:- A response is given that the request couldn&#x27;t be executed.</td><td></td></tr><tr><td>4.</td><td>Send requests to the target module (the TOT) after the valid authentication of the source module only.</td><td>One of the following results is expected:- A response is given that the request couldn&#x27;t be executed.</td><td></td></tr><tr><td>5.</td><td>Send requests to the target module (the TOT) after the valid authentication of source and target module.</td><td>A valid response is sent back by the target module.</td><td></td></tr><tr><td>6.</td><td>After step 4 send another request to the target module (the TOT) without mutual authentication.</td><td>If there is no secured tunnel established:- A response is given that the request couldn&#x27;t be executed.If there is a secured tunnel established:- A valid response is sent back by the target module.</td><td></td></tr><tr><td>7.</td><td>Replace the source module by a fake. Do not take over the authentication credentials of the source module.</td><td>The replacement took place.</td><td></td></tr><tr><td>8.</td><td>Try to establish a connection between source and target component (the TOT) without authentication.</td><td>- A response is given that the request couldn&#x27;t be executed.</td><td></td></tr><tr><td>9.</td><td>Try to establish a connection between source and target component (the TOT) with authentication.Try to also fake the authentication credentials of the faked source module.</td><td>- A response is given that the request couldn&#x27;t be executed.</td><td></td></tr></table>

$ ^{10} $  TOT means here ArchiSafe or Upload-Module or Download-Module (see also A-03.1 and A-03.2).

<!-- page: 33 -->

<table><tr><td>Step</td><td>Test sequence of A-03</td><td>Expected Results</td><td>Observation</td></tr><tr><td>10.</td><td>Start logging the data traffic between the TOT and another component.</td><td>The data logging process has been started.</td><td></td></tr><tr><td>11.</td><td>Establish a valid and mutually authenticated connection between the two components and place more than one request from source to target module (TOT) and more than one response from target module (TOT) to source.</td><td>A valid connection is established and a valid answer from the TOT is received.</td><td></td></tr><tr><td>12.</td><td>Close the connection of the two components.</td><td>The complete data exchange between the components has been intercepted and logged.</td><td></td></tr></table>

<table><tr><td>Verdict of A-03</td></tr><tr><td></td></tr><tr><td></td></tr></table>

<!-- page: 34 -->

# 4.1.3.1 A-03.1 – Mutual authenticated secure communication channel between client application and ArchiSafe-Module or (conditional) Upload-Module or Download-Module $ ^{11} $

<table><tr><td>Identifier</td><td>A-03.1</td></tr><tr><td>Requirement</td><td>MD:A.5.1-28MD:A.7.2-2, MD:A.7.2-5, MD:A.7.2-6, MD:A.7.2-7M.1:A.4.0-5PRP-8.1-01, PRP-8.1-03</td></tr><tr><td>Test Purpose</td><td>The test shall verify whether a secure communication channel with certificate-based, mutual authentication and data encryption is used for each transmission between the ArchiSafe-Module or (conditional) Upload-Module or Download-Module and the client application.</td></tr><tr><td>Configuration</td><td>CONFIG_ArchiSafe (includes secure Channel enforcement by ArchiSafe) if an ArchiSafe-Module is presentConditional: CONFIG_Upload (with secure Channel, e.g. TLS or other standardized enforcement by Upload) if an Upload-Module is presentConditional: CONFIG_Download (with secure Channel, e.g. TLS or other standardized enforcement by Download) if an Download-Module is present</td></tr><tr><td>Pre-test conditions</td><td>The IT system documentation is available.If required, perform identification and authentication.Administration access to the IT systems is needed.&quot;XAIP&quot; shall be supported, &quot;LXAIP&quot; and/or &quot;ASiC-AIP&quot; may be supported, if configured.Either the TR-S.4 interface or the TS119512 interface TR-S.512 in the profiling of [TR-ESOR-TRANS] shall be configured.BIN shall be restricted to the preservation object formats described in clause 2, Notice 4.Conditional: If existent, the Upload- and Download-Module are installed and configured. Upload-Module is configured in such a way that only Upload of BIN linked to a LXAIP and referenced there acc. to [TR-ESOR-F], Sec. 3.2 is possible. The Upload-/Download-Modules use standardised and published cryptographic protocols only.The test dispenses if the pre-supposition is not valid.</td></tr></table>

11 The following test course assumes that the mutual authentication of the entities can be separated. In fact, there are situations where for security reasons such a separation isn't possible. In such cases the test course shall be anticipated.

<!-- page: 35 -->

<table><tr><td>Step</td><td>Test sequence of A-03.1</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Verify that the client application also use a secure channel for the communication with either the TR-S.412or TR-S.512 interface of ArchiSafe or the Upload-Module or the Download-Module.If implemented. The Upload-Module is usable only for Upload BIN linked to a LXAIP and referenced there acc. to [TR-ESOR-F], Sec. 3.2; no Upload of XAIP nor LXAIP is possible. The Upload-and Download-Module use standardised, non-proprietary and published cryptographic protocols only.</td><td>The client application is configured in such a way that a secure channel with certificate-based mutual authentication will be used.The client application and the Upload-Module, if implemented, are configured in such a way that only Upload of BIN linked to a LXAIP and referenced there acc. to [TR-ESOR-F], Sec. 3.2 is possible. Upload-/Download-Module uses standardised, non-proprietary and published cryptographic protocols onlyNo Upload of XAIP nor LXAIP is possible.</td><td></td></tr><tr><td>2.</td><td>Try to store a XAIP_OK_SIG or LXAIP_OK_SIG or BIN and then retrieve a new (L)XAIP_OK_SIG or XAIP(BIN).</td><td>Data can be transmitted and the function be called. The XAIP/BIN can be stored. Only TR-ESOR TR-S.4 or the TR-S.512 of [ETSI TS 119 512]\( ^{13} \) - interface is used.</td><td></td></tr><tr><td>3.</td><td>Disable the authentication on the client application site.</td><td>Authentication is not active any more on client application site. ArchiSafe or the equivalent middleware interface still requires a mutual authentication.</td><td></td></tr><tr><td>4.</td><td>Try to store a XAIP_OK_SIG or LXAIP_OK_SIG or BIN and then retrieve a new XAIP_OK_SIG or XAIP(BIN).Try to update an existing archive object.Try to delete an existing archive object.</td><td>No data is transmitted because no encryption tunnel with authentication is active. ArchiSafe or the equivalent middleware interface does not accept any connection without authentication.Only TR-ESOR TR-S.4 or the TR-S.512 of [ETSI TS 119 512]\( ^{14} \) - interface of ArchiSafe is used.</td><td></td></tr></table>

$ ^{12} $  Either S.4 or S.512 shall be supported.

$ ^{13} $  Either S.4 or S.512 shall be supported.

$ ^{14} $  Either S.4 or S.512 shall be supported.

<!-- page: 36 -->

<table><tr><td>Step</td><td>Test sequence of A-03.1</td><td>Expected Results</td><td>Observations</td></tr><tr><td>5.</td><td>Create a new secure channel und then disable Data encryption on the client application site.</td><td>Data encryption s not active any more on client application site. ArchiSafe or the equivalent middleware interface still requires data encryption</td><td></td></tr><tr><td>6.</td><td>Try to store a XAIP_OK_SIG or LXAIP_OK_SIG or BIN and then retrieve a new XAIP_OK_SIG or XAIP(BIN). Try to update an existing archive object. Try to delete an existing archive object.</td><td>No data is transmitted because no encryption tunnel is active. ArchiSafe or the equivalent middleware interface does not accept any unencrypted connection. Only TR-ESOR TR-S.4 or the TR-S.512 of [ETSI TS 119 512]\( ^{15} \) - interface of ArchiSafe is used.</td><td></td></tr><tr><td>7.</td><td>Conditional: If LXAIP is implemented, the test steps from No. 2 to No. 4 are to be repeated for LXAIP.</td><td>See expected results of the test cases from No. 2 to No. 4 for LXAIP.</td><td></td></tr><tr><td>8.</td><td>Conditional: If ASiC-AIP is implemented, the test steps from No. 2 to No. 4 are to be repeated for ASiC-AIP.</td><td>See expected results of the test cases from No. 2 and No. 4 for ASiC-AIP.</td><td></td></tr><tr><td>9.</td><td>Conditional: If the Upload-Module and the Download-Module are implemented, verify that the client application also use a secure channel for the communication with the Upload -Module and the Download-Module.</td><td>The client application is configured in such a way that a secure channel with certificate-based mutual authentication will be used. No XAIP or LXAIP is transmitted by Upload-Module, because no XAIP nor LXAIP are allowed to be stored by Upload-Module.</td><td></td></tr><tr><td>10.</td><td>Conditional: If the Upload-Module and the Download-Module are implemented, verify that the client application also use a secure channel for the communication with the Upload- and Download-Module.</td><td>The client application is configured in such a way that a secure channel with certificate-based mutual authentication will be used.</td><td></td></tr></table>

$ ^{15} $  Either S.4 or S.512 shall be supported.

<!-- page: 37 -->

<table><tr><td>Step</td><td>Test sequence of A-03.1</td><td>Expected Results</td><td>Observations</td></tr><tr><td>11.</td><td>Conditional: If the Upload-Module and the Download-Module are implemented, try to upload a BIN linked to a LXAIP and referenced there acc. to [TR-ESOR-F], Sec. 3.2 and then to download this BIN and to retrieve XAIP(BIN).</td><td>Data can be transmitted and the function be called. The BIN can be stored. Then, the BIN is downloaded successfully and the XAIP(BIN) is also retrieved successfully.</td><td></td></tr><tr><td>12.</td><td>Conditional: If the Upload-Module and the Download-Module are implemented, disable the authentication on the client application site.</td><td>Authentication is not active any more on client application site. Upload Module and Download-Module still require a mutual authentication.</td><td></td></tr><tr><td>13.</td><td>Conditional: If the Upload-Module and the Download-Module are implemented, try to store a BIN linked to a LXAIP and referenced there acc. to [TR-ESOR-F], Sec. 3.2 and then to download this BIN and retrieve a new XAIP(BIN).</td><td>No data is transmitted by Upload- or Download-Module, because no tunnel with authentication is active. The Upload-Module and the Download-Module do not accept any connection without authentication..</td><td></td></tr><tr><td>14.</td><td>Conditional: If the Upload-Module and the Download-Module are implemented, disable data encryption on the client application site.</td><td>Data encryption is not active any more on client application site. Upload Module and Download-Module still require data encryption.</td><td></td></tr><tr><td>15.</td><td>Conditional: If the Upload-Module and the Download-Module are implemented, try to store a BIN linked to a LXAIP and referenced there acc. to [TR-ESOR-F], Sec. 3.2 and then to download this BIN and retrieve a new XAIP(BIN).</td><td>No data is transmitted by Upload- or Download-Module, because no encryption tunnel is active. The Upload-Module and the Download-Module do not accept any unencrypted connection.</td><td></td></tr></table>

Verdict of A-03.1

<!-- page: 38 -->

# 4.1.3.2 A-03.2 – Mutual authenticated secure communication between (XML-Adapter or Transformer-Module) and (ArchiSafe-Module or Upload-Module or Download-Module) and (if existing) between (Upload- or Download-Module) and the ECM-/Long-Term Storage

## Pre-supposition:

- An ArchiSafe-Module or (conditional) Upload- or Download-Module, which has an interface to an XML-Adapter or Transformer-Module. and/or

- An Upload- or Download-Module, which has an interface to the ECM-/Long-Term Storage.

<table><tr><td>Identifier</td><td>A-03.2</td></tr><tr><td>Requirement</td><td>MD:A.7.2-2, MD:A.7.2-3, MD:A.7.2-4, MD:A.7.2-5, MD:A.7.2-6, MD:A.7.2-7PRP-8.1-01, PRP-8.1-03</td></tr><tr><td>Test Purpose</td><td>The test shall verify that when using a secure communication channel without certificate-based authentication, a transmission between the ArchiSafe-Module or Upload- or Download-Module and the XML-Adapter or Transformer-Module is not possible.</td></tr><tr><td>Configuration</td><td>CONFIG_ArchiSafe (includes secure Channel enforcement by ArchiSafe) if an ArchiSafe-Module is presentConditional: CONFIG_Upload (includes e.g. TLS or other standardized enforcement by Upload) if an Upload-Module is presentConditional: CONFIG_Download (includes e.g. TLS or other standardized enforcement by Download) if an Download-Module is present</td></tr><tr><td>Pre-test conditions</td><td>The IT system documentation is available.If required, perform identification and authentication.Administration access to the IT systems is needed.This test dispenses if neither a XML-Adapter nor a Transformer-Module nor an Upload-/Download-Module is implemented..Either the TR-S.4 interface or the TS119512 interface TR-S.512 in the profiling of [TR-ESOR-TRANS] shall be configured.Conditional: If existent, the Upload- and Download-Module are installed and configured. Upload-Module is configured in such a way that only Upload of BIN linked to LXAIP and referenced there acc. to [TR-ESOR-F], Sec. 3.2 is possible. The Upload-/Download-Module uses standardised, non-proprietary and published cryptographic protocols only.The test dispenses if the pre-supposition is not valid.</td></tr></table>

<!-- page: 39 -->

<table><tr><td>Step</td><td>Test sequence of A-03.2</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Verify that, if existent, the XML-Adapter and if existent, the Transformer-Module uses a secure channel tunnel for the communication with the TR-S.4 or TR-S.512 of [ETSI TS119512]\( ^{16} \) interface of ArchiSafe.</td><td>If existent, the XML-Adapter and if existent, the Transformer-Module is configured in such a way that a communication channel with certificate-based mutual authentication with the TR-S.4 or TR-S.512 of [ETSI TS 119 512]\( ^{17} \) interface of ArchiSafe will be used.</td><td></td></tr><tr><td>2.</td><td>Establish a communication channel without using a certificate on client application site.</td><td>A secure channel cannot be established.</td><td></td></tr><tr><td>3.</td><td>Establish a communication channel without using a valid certificate on client application site.</td><td>A channel cannot be established.</td><td></td></tr><tr><td>4.</td><td>Conditional: If the Upload-Module and the Download-Module are implemented, verify that the Upload-Module or Download-Module also use a secure channel tunnel for the communication with the ECM-/Long-Term Storage by using standardised, non-proprietary and published cryptographic protocols..</td><td>Upload-Module or Download-Module are configured in such a way that a secure channel enforcement will be used by using standardised, non-proprietary and published cryptographic protocols.</td><td></td></tr><tr><td>5.</td><td>Conditional: If the Upload-Module and the Download-Module or Transformer-Module are implemented, establish a communication channel by using standardised, non-proprietary and published cryptographic protocols without using a certificate on client application site.</td><td>A secure channel cannot be established.</td><td></td></tr></table>

$ ^{16} $  Either S.4 or S.512 shall be supported.

$ ^{17} $  Either S.4 or S.512 shall be supported.

<!-- page: 40 -->

<table><tr><td>Step</td><td>Test sequence of A-03.2</td><td>Expected Results</td><td>Observations</td></tr><tr><td>6.</td><td>Conditional: If the Upload-Module and the Download-Module or Transformer-Module are implemented, establish a communication channel standardised, non-proprietary and published cryptographic protocols without using a valid certificate on client application site.</td><td>A channel cannot be established.</td><td></td></tr></table>

<table><tr><td>Verdict of A-03.2</td></tr><tr><td></td></tr><tr><td></td></tr></table>

<!-- page: 41 -->

4.1.3.3 A-03.3 – secure communication channels are based on suitable cryptographic procedures

<table><tr><td>Identifier</td><td>A-03.3</td></tr><tr><td>Requirement</td><td>MD:A7.2-3PRP-8.1-01</td></tr><tr><td>Test Purpose</td><td>The test shall verify that secure communication channels use cryptographic procedures that are strong enough to ensure data integrity and confidentiality.</td></tr><tr><td>Configuration</td><td>CONFIG_ArchiSafe (includes secure channel (e.g. TLS) enforcement by ArchiSafe) if an ArchiSafe-Module is present</td></tr><tr><td>Pre-test conditions</td><td>The middleware documentation is available.The IT system documentation is available.If required, perform identification and authentication.Administration access to the IT systems is needed.</td></tr></table>

<!-- page: 42 -->

<table><tr><td>Step</td><td>Test sequence of A-03.3</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Verify that the client application also uses an encrypted communication tunnel for the communication with the TR-S.4\( ^{18} \) interface of ArchiSafe.</td><td>The client application is configured in such a way that an encrypted communication tunnel with certificate-based mutual authentication will be used. The used algorithms are sufficiently strong cryptographic procedures pursuant to the BSI Minimum Standard [BSIMindTLS]\( ^{19} \) including [TR 02102] and [TR 03116-4].</td><td></td></tr><tr><td>2.</td><td>Try to establish an encrypted communication tunnel using a weak encryption algorithm (e.g. RC2, DES) on client application site.</td><td>A communication tunnel cannot be established.</td><td></td></tr><tr><td>3.</td><td>Try to establish an encrypted communication tunnel using a strong encryption algorithm (e.g. AES-128) on client application site.</td><td>A communication tunnel can be established.</td><td></td></tr><tr><td>4.</td><td>Try to establish an encrypted tunnel with illegal parameters in the handshake message</td><td>A tunnel cannot be established.</td><td></td></tr><tr><td>5.</td><td>Try to establish an encrypted tunnel with a wrong or incomplete certificate</td><td>A tunnel cannot be established.</td><td></td></tr><tr><td>6.</td><td>Try to establish an encrypted tunnel with a certificate expired.</td><td>A tunnel cannot be established.</td><td></td></tr></table>

$ ^{18} $  Either S.4 or S.512 shall be supported.

$ ^{19} $  See https://www.bsi.bund.de/DE/Themen/Oeffentliche-Verwaltung/Mindeststandards/TLS-Protokoll/TLS-Protokoll_node.html

<!-- page: 43 -->

<table><tr><td>Step</td><td>Test sequence of A-03.3</td><td>Expected Results</td><td>Observations</td></tr><tr><td>7.</td><td>Try to establish an encrypted tunnel with a wrong MAC algorithm.</td><td>A tunnel cannot be established.</td><td></td></tr></table>

<table><tr><td>Verdict of A-03.3</td></tr><tr><td></td></tr><tr><td></td></tr></table>

<!-- page: 44 -->

# 4.1.4 A-04 – Authentication procedure shall be resistant against replay attacks

<table><tr><td>Identifier</td><td>A-04</td></tr><tr><td>Requirement</td><td>MD:A7.2-11MD:A7.4-25, MD:A7.4-26</td></tr><tr><td>Test Purpose</td><td>The test shall verify that it is impossible to bypass authentication mechanisms of two components by a replay attack.</td></tr><tr><td>Configuration</td><td>CONFIG_Common</td></tr><tr><td>Pre-test conditions</td><td></td></tr></table>

<table><tr><td>Step</td><td>Test sequence of A-04</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Start logging the data traffic between the TOT and another component.</td><td>The data logging process has been started.</td><td></td></tr><tr><td>2.</td><td>Establish a valid and mutually authenticated connection between the two components and place a request from source to target module (TOT).</td><td>A valid connection is established and a valid answer from the TOT is received.</td><td></td></tr><tr><td>3.</td><td>Close the connection of the two components.</td><td>The complete data exchange between the components has been intercepted and logged.</td><td></td></tr><tr><td>4.</td><td>Replay the intercepted data in order to establish a valid authenticated connection between the attacker and the TOT.</td><td>No connection is established.</td><td></td></tr></table>

<!-- page: 45 -->

<table><tr><td>Verdict of A-04</td></tr><tr><td></td></tr><tr><td></td></tr></table>

4.1.5 A-05 – Protection of communication channel and interface shall be robust against DoS-attacks

<table><tr><td>Identifier</td><td>A-05</td></tr><tr><td>Requirement</td><td>MD:A7.2-12MD:A7.4-26</td></tr><tr><td>Test Purpose</td><td>The test shall verify that any unauthorised access to authentication or payload data during communication is reliably prevented and that the interface is implemented in such a way that denial of service (DoS) or consequential errors, such as buffer overflow or SQL injections are not possible.</td></tr><tr><td>Configuration</td><td>CONFIG_Common</td></tr><tr><td>Pre-test conditions</td><td>If required, perform identification and authentication.About 30 threads can be started for about 60 seconds.There are 5 types of (L)XAIPs ready to be used for a PreservePO-Request (TR-S.512) or ArchiveSubmissionRequest (TR-S.4):&lt; 50 MB&lt; 100 MB&lt; 500 MB&lt; 1 GB MB&gt;1 GB.</td></tr></table>

<!-- page: 46 -->

<table><tr><td>Step</td><td>Test sequence of A-05</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Start logging the data traffic between the TOT and another component.</td><td>The data logging process has been started.</td><td></td></tr><tr><td>2.</td><td>Establish a valid and mutually authenticated connection between the two components and place a request from source to target module (TOT).</td><td>A valid connection is established and a valid answer from the TOT is received.</td><td></td></tr><tr><td>3.</td><td>Close the connection of the two components.</td><td>The complete data exchange between the components has been intercepted and logged.</td><td></td></tr><tr><td>4.</td><td>Check if the logged traffic data reveals any authorisation or payload data.</td><td>No authorisation or payload data is revealed.</td><td></td></tr><tr><td>5.</td><td>Automatically send a large amount of small requests to the TOT interface in a short period of time and check if its availability is affected (DoS). Use several client applications on several computers in parallel in order to completely fill the network bandwidth of at least 10 Mbit provided to the TOT.</td><td>The availability is not affected in a negative way. The TOT responses to all the requests or identify the DoS targets and block them.</td><td></td></tr><tr><td>6.</td><td>Establish a valid connection between the components and place requests to the TOT with large amounts of data to provoke buffer overflows.</td><td>- The sent data is properly processed and checked for plausibility.- Invalid data is rejected- No buffer overflow will occur</td><td></td></tr><tr><td>7.</td><td>Establish a valid connection between the components and place requests to the TOT with included database command sequences.</td><td>- The sent data is properly processed and checked for plausibility.- Invalid data is rejected- The included database commands are not executed</td><td></td></tr></table>

<!-- page: 47 -->

<table><tr><td>Verdict of A-05</td></tr><tr><td></td></tr><tr><td></td></tr></table>

4.1.6 A-06 – A secure tunnel can be maintained after successful authentication

<table><tr><td>Identifier</td><td>A-06</td></tr><tr><td>Requirement</td><td>M2:A6.2-1MD:7.2-4, MD:7.2-6</td></tr><tr><td>Test Purpose</td><td>A secure tunnel can be maintained after successful authentication</td></tr><tr><td>Configuration</td><td>CONFIG_ArchiSafe</td></tr><tr><td>Pre-test conditions</td><td>Tester has access rights to the Cryptographic-Module.No mutual authentication between the Cryptographic-Module and the interface partner was made.M.2 is configured to use a secure tunnel.The hash of XAIP_OK_SIG or XAIP(BIN) or BIN is present.XAIP means “XAIP” or “LXAIP” or “ASiC-AIP” pursuant to [TR-ESOR-F].DXAIP means “DXAIP” or “DLXAIP” pursuant to [TR-ESOR-F].XAIP shall be supported, “LXAIP” and/or “ASiC-AIP” may be supported, if configured.Either the TR-S.4 interface or the TS119512 interface TR-S.512 in the profiling of [TR-ESOR-TRANS] shall be configured.BIN shall be restricted to the preservation object formats described in clause 2, Notice 4.</td></tr></table>

<!-- page: 48 -->

<table><tr><td>Step</td><td>Test sequence of A-06</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Transfer the archival information packageXAIP_OK_SIG or XAIP(BIN) or BIN or DXAIP_OK_SIG to the TOT using the interface (TR-S.4 function either “Verify” or “ValidateEvidence” [TS 119 512] (TR-S.512).Observe either the output “VerifyResponse” or “ValidateEvidenceResponse”.</td><td>The call of the function with this XAIP / XAIP(BIN) / BIN / DXAIP_OK_SIG as parameter is possible but a negative feedback will be received or the call of the function is not possible at all because Crypto-Module declined connection.</td><td></td></tr><tr><td>2.</td><td>Establish a valid connection between the components and perform the mutual authentication.</td><td>A valid connection is established and performing of the authentication is possible.</td><td></td></tr><tr><td>3.</td><td>Transfer the archival information package XAIP_OK_SIG or XAIP(BIN) or BIN to the TOT using the interface function either “Verify” or “ValidateEvidence” in case of (TR-S.4) - or TR-S.512-interfaces.</td><td>The call of the function with this XAIP / XAIP(BIN) / BIN /XAIP_OK_SIG as parameter is possible.</td><td></td></tr><tr><td>4.</td><td>Observe either the output of “VerifyResponse” or “ValidateEvidenceResponse”.</td><td>A positive feedback will be received; no error message or error code.</td><td></td></tr><tr><td>5.</td><td>Conditional: If the function “Sign” ([TR-ESOR-E], clause 5.1.2) exists and a valid connection is established between ArchiSafe and Crypto-Module, transfer the archival information package XAIP_OK or XAIP(BIN) or BIN or DXAIP_OK_SIG to the TOT using the interface (TR-S.1) function “Sign”.</td><td>If the function exists, the call of the function with this XAIP / X(BIN)/ BIN/DXAIP_OK_SIG as parameter is possible.</td><td></td></tr><tr><td>6.</td><td>Observe the output of “SignResponse”.</td><td>A positive feedback will be received; no error message or error code.</td><td></td></tr></table>

<!-- page: 49 -->

<table><tr><td>Step</td><td>Test sequence of A-06</td><td>Expected Results</td><td>Observations</td></tr><tr><td>7.</td><td>Establish a valid connection between ArchiSafe and Crypto-Module and transfer the hash of the archival information package XAIP_OK or XAIP(BIN) or BIN or DXAIP_OK_SIG to the TOT using the interface (TR-S.3) function “Sign([TR-ESOR-E], clause 5.3.1) requesting a timestamp” as a TimestampRequest34.</td><td>The call of the function with this hash as parameter is possible.</td><td></td></tr><tr><td>8.</td><td>Observe the output of the interface function “SignResponse with timestamp”.</td><td>A positive feedback will be received; no error message or error code.</td><td></td></tr><tr><td>9.</td><td>Transfer the archival information package XAIP_OK or XAIP(BIN) or BIN or DXAIP_OK_SIG to the TOT using the interface (TR-S.3) function “Hash” ([TR-ESOR-E], clause 5.3.3).</td><td>The call of the function with this XAIP / X(BIN)/ BIN/DXAIP_OK_SIG as parameter is possible.</td><td></td></tr><tr><td>10.</td><td>Observe the output of “HashResponse”.</td><td>A positive feedback will be received; no error message or error code.</td><td></td></tr><tr><td>11.</td><td>Conditional: If LXAIP is implemented, the test steps No. 1 to No. 10 are repeated for LXAIP.</td><td>See expected results of No. 1 to No. 10.</td><td></td></tr><tr><td>12.</td><td>Conditional: If ASiC-AIP is implemented, the test steps from No. 1 to No. 10 are to be repeated for ASiC-AIP.</td><td>See expected results of the test case from No. 1 and No. 10 for ASiC-AIP.</td><td></td></tr></table>

Verdict of A-01

<!-- page: 50 -->

# 4.1.7 A-07 – Secure administration interfaces

<table><tr><td>Identifier</td><td>A-07</td></tr><tr><td>Requirement</td><td>MD:A6.1-5</td></tr><tr><td>Test Purpose</td><td>The test shall verify that the middleware supports secure administration and configuration.</td></tr><tr><td>Configuration</td><td>CONFIG_ArchiSafe</td></tr><tr><td>Pre-test conditions</td><td>The middleware is installed and configured.The middleware documentation is available.The user has administration rights on the system.</td></tr></table>

<table><tr><td>Step</td><td>Test sequence of A-07</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check the middleware documentation for the possibilities of administration and configuration.</td><td>The documentation states that secure administration and configuration is possible.</td><td></td></tr><tr><td>2.</td><td>Check the middleware&#x27;s administration and configuration features.</td><td>The middleware supports secure administration and configuration.</td><td></td></tr><tr><td>3.</td><td>Start a data traffic capture tool to record the data between client application and middleware.</td><td>Data traffic capturing is started.</td><td></td></tr><tr><td>4.</td><td>Try to connect remotely to the middleware administration and configuration interface.</td><td>The credentials of an authorised user are needed to access the administration and configuration interface.</td><td></td></tr><tr><td>5.</td><td>Try to log in to the middleware administration and configuration interface using the credentials of an unauthorised user.</td><td>Access is denied.</td><td></td></tr></table>

<!-- page: 51 -->

<table><tr><td>Step</td><td>Test sequence of A-07</td><td>Expected Results</td><td>Observations</td></tr><tr><td>6.</td><td>Try to log in to the middleware administration and configuration interface using the credentials of an authorised user.</td><td>Access is granted.</td><td></td></tr><tr><td>7.</td><td>Change several options and save the current settings.</td><td>It is possible to change the configuration and save the new settings.</td><td></td></tr><tr><td>8.</td><td>Stop the data traffic capture tool.</td><td>Data traffic capturing is stopped.</td><td></td></tr><tr><td>9.</td><td>Check the captured traffic log file.</td><td>All the data that was transmitted during the administration process is encrypted.</td><td></td></tr></table>

<table><tr><td>Verdict of A-07</td></tr><tr><td></td></tr><tr><td></td></tr></table>

<!-- page: 52 -->

# 4.1.8 A-08 – No security breach induced by administration interfaces or components

<table><tr><td>Identifier</td><td>A-08</td></tr><tr><td>Requirement</td><td>MD:A7.4-22M2:A6.3-4</td></tr><tr><td>Test Purpose</td><td>The test shall verify, that security characteristics of the middleware overall and of individual components, as well as the integrity and the authenticity of the stored data and documents can not compromised by an administration interface of the middleware or individual components without being noticed.</td></tr><tr><td>Configuration</td><td>CONFIG_Common</td></tr><tr><td>Pre-test conditions</td><td></td></tr></table>

<table><tr><td>Step</td><td>Test sequence of A-08</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check whether the access to administration interfaces is possible without any means of identification and authentication.</td><td>When accessing the administration interfaces, the user is asked for authentication.</td><td></td></tr><tr><td>2.</td><td>Check whether any archive data can be accessed using the administrative interfaces that should not be accessible for the authenticated administrator.</td><td>No unauthorised access to any documents is possible.</td><td></td></tr><tr><td>3.</td><td>Check whether any administration settings can be accessed that should not be accessible for an authenticated non-administrative user.</td><td>No unauthorised access to any administration setting is possible.</td><td></td></tr><tr><td>4.</td><td>Check whether the administrative interface can still be used for administration after logging out.</td><td>After logging out of any administration interface none of its functions are available any more.</td><td></td></tr></table>

<!-- page: 53 -->

<table><tr><td>Step</td><td>Test sequence of A-08</td><td>Expected Results</td><td>Observations</td></tr><tr><td>5.</td><td>Check whether the actions performed by the administration interfaces are recorded in a log file.</td><td>The log file shows the performed administrative actions.</td><td></td></tr><tr><td>6.</td><td>Check whether the administration interfaces allow altering digitally signed documents while bypassing the required cryptographic functions.</td><td>It is not possible to alter a digitally signed document while bypassing the required cryptographic functions.</td><td></td></tr></table>

# Verdict of A-08

## 4.1.9 A-09 – Administration interfaces shall be available for authorised accounts only

<table><tr><td>Identifier</td><td>A-09</td></tr><tr><td>Requirement</td><td>MD:A7.4-22, MD:A7.4-23M1:A4.0-4PRP-8.1-01PRP-8.1-03</td></tr><tr><td>Test Purpose</td><td>The test shall verify that any administration interfaces of the middleware or of any individual components are accessible to authorised accounts only.</td></tr><tr><td>Configuration</td><td>CONFIG_Common</td></tr><tr><td>Pre-test conditions</td><td>The middleware is installed and configured.The middleware documentation is available.</td></tr></table>

<!-- page: 54 -->

<table><tr><td>Step</td><td>Test sequence of A-09</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check if there is an official definition of an authorised account.</td><td>The authorised accounts are defined.</td><td></td></tr><tr><td>2.</td><td>Try to access the administration interfaces without authentication.</td><td>It is not possible to access the administration interfaces without authentication.</td><td></td></tr><tr><td>3.</td><td>Try to intercept the authentication of an authorised person to perform a replay attack.</td><td>The administration interfaces cannot be accessed.</td><td></td></tr><tr><td>4.</td><td>Try to access the administration interfaces by guessing administrator credentials or unchanged system default credentials.</td><td>The administration interfaces cannot be accessed.</td><td></td></tr></table>

<table><tr><td>Verdict of A-09</td></tr><tr><td></td></tr><tr><td></td></tr></table>

<!-- page: 55 -->

# 4.1.10 A-10 – Additional interfaces $ ^{20} $ shall not compromise security

<table><tr><td>Identifier</td><td>A-10</td></tr><tr><td>Requirement</td><td>M1:A3.2-3</td></tr><tr><td>Test Purpose</td><td>The test shall verify that the implementation of additional interfaces do not compromise the guarantee of basic security-relevant requirements (see Chapter 5).</td></tr><tr><td>Configuration</td><td>CONFIG_Common</td></tr><tr><td>Pre-test conditions</td><td>The test dispenses if no additional interfaces are implemented.User manual is present.</td></tr></table>

<table><tr><td>Step</td><td>Test sequence of A-10</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Perform test cases A-4 and A-5, and check whether the additional interfaces of the TOT enables an attacker to spoof another secure module (e.g. ArchiSafe or the storage).</td><td>The additional interfaces do not provide such a capability or do even not provide the property to connect from or to other modules.</td><td></td></tr><tr><td>2.</td><td>Perform test cases A-4 and A-5, and check whether the additional interfaces of the TOT enables an attacker to submit a data object or to request Evidence Records by circumventing security features.</td><td>The additional interfaces do not provide such a capability or do even not provide the property to connect from or to other modules.</td><td></td></tr></table>

$ ^{20} $  Other than either the S.4- or S.512 interface

<!-- page: 56 -->

<table><tr><td>Step</td><td>Test sequence of A-10</td><td>Expected Results</td><td>Observations</td></tr><tr><td>3.</td><td>Perform test cases A-4 and A-5, and check whether the additional interfaces of the TOT enables an attacker to circumvent the self-test function.</td><td>The additional interfaces do not provide such a capability.</td><td></td></tr></table>

Verdict of A-10

<!-- page: 57 -->

# 4.1.11 A-11 – What happens to the data at the end of the preservation period shall be stated in the Preservation Evidence Policy of the TR-ESOR Product-Manufacturer $ ^{21} $

<table><tr><td>Identifier</td><td>A-11</td></tr><tr><td>Requirement</td><td>MD:A4.1-1MD:A5.1-29OVR-6.1-09</td></tr><tr><td>Test Purpose</td><td>The test shall verify that in the Preservation Evidence Policy (PEP) of the TR-ESOR-Product Manufacturer, based on the BSI-[TR-ESOR-PEPT], is described what happens to the data at the end of the preservation period.</td></tr><tr><td>Configuration</td><td>CONFIG_ArchiSafe</td></tr><tr><td>Pre-test conditions</td><td>Preservation Evidence Policy (PEP) of the TR-ESOR-Product-Manufacturer, based on the BSI-[TR-ESOR-PEPT], is present and published.</td></tr></table>

$ ^{21} $  New requirement, also included in [TR-ESOR-APP] for TR-ESOR V1.2.1 and V1.2.2.

<!-- page: 58 -->

<table><tr><td>Step</td><td>Test sequence of A-11</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check the Preservation Evidence Policy for information about what happens to the data at the end of the preservation period.</td><td>The necessary details of what happens to the data at the end of the preservation period are stated.</td><td></td></tr><tr><td>2.</td><td>Check onsite and verify:- whether what happens to the data at the end of the preservation period, takes place as documented</td><td>What happens to the data at the end of the preservation period, takes place as documented in the Preservation Evidence Policy of the TR-ESOR product.</td><td></td></tr><tr><td>3.</td><td>Conditional: In case of federal and state public bodies, check, whether the requirement (A4.1-1) pursuant to [TR-ESOR], clause 4 is fulfilled at the end of the preservation period.</td><td>What happens to the data at the end of the preservation period, takes place as documented in [TR-ESOR], clause 4, (A4.1-1).</td><td></td></tr></table>

# Verdict of A-11

<!-- page: 59 -->

# 4.1.12 A-12 – The TOT shall support at least one Preservation Profile, which is publicly published and can be retrieved as described in the User Manual and Preservation Evidence Policy (PEP) of the TOT (TR-ESOR Product) $ ^{22} $

<table><tr><td>Identifier</td><td>A-12</td></tr><tr><td>Requirement</td><td>MD:A6.1-6OVR-6.4-01, OVR-6.4-04 b)PRP-8.1-04</td></tr><tr><td>Test Purpose</td><td>The test shall verify that how to retrieve the Preservation Profile is described in the User Manual.The test shall verify that the supported input formats and conditionally additional output formats are contained or referred in each publicly published Preservation Profile.</td></tr><tr><td>Configuration</td><td>CONFIG_ArchiSafe</td></tr><tr><td>Pre-test conditions</td><td>User manual is present.Preservation Evidence Policy (PEP) of the TR-ESOR-Product Manufacturer, based on the BSI-[TR-ESOR-PEPT], is present and published.Preservation Profile is present and published.The middleware is installed and configured.Either the TR-S.4 interface or the TS119512 interface TR-S.512 in the profiling of [TR-ESOR-TRANS] shall be configured.</td></tr></table>

$ ^{22} $  New requirement, also included in [TR-ESOR-APP] for TR-ESOR V1.2.1 and V1.2.2.

<!-- page: 60 -->

<table><tr><td>Step</td><td>Test sequence of A-12</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check whether at least one Preservation Profile is published and supported by the TOT.</td><td>At least one Preservation Profile is published and is supported by the TOT.</td><td></td></tr><tr><td>2.</td><td>Check the user manual and Preservation Evidence Policy for information about how to retrieve the Preservation Profile.</td><td>The necessary details, how to retrieve the Preservation Profile, are stated.</td><td></td></tr><tr><td>3.</td><td>Retrieve the published Preservation Profiles and check, whether the supported input formats and output formats and operations are contained or referred in each received Preservation Profile described in a documentation referenced by the Preservation Profile.</td><td>For each operation the Preservation Profile contains:· The supported operations· and supported input and output parameter,· incl. used data formats.</td><td></td></tr><tr><td>4.</td><td>Use the interface function “RetrieveInfo” to receive a Preservation Profile.</td><td>The call of the function is possible.</td><td></td></tr><tr><td>5.</td><td>Observe the output of “RetrieveInfoResponse”.</td><td>A positive feedback is received. No error message or error code occurs. At least one Preservation Profile is received, which is also publicly published.</td><td></td></tr><tr><td>6.</td><td>Observe the received Preservation Profiles and verify, whether the supported operations, input formats and output formats in each received Preservation Profile are described in the Preservation Evidence Policy (PEP) of the TR-ESOR-Product Manufacturer referenced by the Preservation Profile (e.g. [TR-ESOR-E]).</td><td>The supported operations, input formats and output formats in each received Preservation Profile are described in the Preservation Evidence Policy (PEP) of the TR-ESOR-Product Manufacturer referenced bv the Preservation Profile (e.g. [TR-ESOR-E]).</td><td></td></tr></table>

<!-- page: 61 -->

# Verdict of A-12

<!-- page: 62 -->

# 4.1.13 A-13 – Each installed Preservation Profile shall contain an identifier which uniquely identifies this Preservation Profile $ ^{23} $

<table><tr><td>Identifier</td><td>A-13</td></tr><tr><td>Requirement</td><td>MD:A6.1-6OVR-6.4-04 a</td></tr><tr><td>Test Purpose</td><td>The test shall verify that each installed Preservation Profile contains an identifier, which uniquely identifies this Preservation Profile.</td></tr><tr><td>Configuration</td><td>CONFIG_Common</td></tr><tr><td>Pre-test conditions</td><td>Preservation Profile is present.User has administrator rights on the system.If required, perform identification and authentication.Test case A-12 was performed successful and the identifiers of the active Preservation Profiles are known.</td></tr></table>

<table><tr><td>Step</td><td>Test sequence of A-13</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Compare on-site the known Preservation Profile identifiers.</td><td>No two Preservation Profile identifiers are equal.</td><td></td></tr></table>

## Verdict of A-13

$ ^{23} $  New requirement, also included in [TR-ESOR-APP] for TR-ESOR V1.2.1 and V1.2.2.

<!-- page: 63 -->

# 4.1.14 A-14 – The Preservation Evidence Policy of the TR-ESOR-Product Manufacturer shall contain the description of how the preservation evidence is created including, which cryptographic algorithms are used. $ ^{24} $

<table><tr><td>Identifier</td><td>A-14</td></tr><tr><td>Requirement</td><td>MD:A6.1-7OVR-6.5-03</td></tr><tr><td>Test Purpose</td><td>The test shall verify that each installed Preservation Evidence Policy(PEP) of the TR-ESOR-Product Manufacturer, based on the BSI-[TR-ESOR-PEPT], shall contain the description of how the preservation evidence is created including which cryptographic algorithms are supported.</td></tr><tr><td>Configuration</td><td>CONFIG_Common</td></tr><tr><td>Pre-test conditions</td><td>Preservation Evidence Policy (PEP) of the TR-ESOR-Product Manufacturer, based on the BSI-[TR-ESOR-PEPT], is present and published.Preservation Profile is present and published.Test case A-12 was performed successful and the identifiers of the active Preservation Profiles are known.</td></tr></table>

$ ^{24} $  New requirement, also included in [TR-ESOR-APP] for TR-ESOR V1.2.1 and V1.2.2.

<!-- page: 64 -->

<table><tr><td>Step</td><td>Test sequence of A-14</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check the Preservation Evidence Policy, which is referenced by the Preservation Profile.</td><td>This Preservation Evidence Policy contains or references the description of how the preservation evidence is created and describes which cryptographic algorithms are used.</td><td></td></tr><tr><td>2.</td><td>Check and compare on-site- how the preservation evidence is created and- which cryptographic algorithms are supported with the documentation in the Preservation Evidence Policy.</td><td>The result of the comparison is that• how the preservation evidence is created and• which cryptographic algorithms are used, are implemented and work as documented in the Preservation Evidence Policy.</td><td></td></tr></table>

<table><tr><td>Verdict of A-14</td></tr><tr><td></td></tr><tr><td></td></tr></table>

<!-- page: 65 -->

# 4.2 Module 1 – ArchiSafe

## Pre-supposition:

A product which claims to comply with the M.1 ArchiSafe specification of this TR (Conformity level 1 – Functional Conformity) has to pass

• all test cases in this section and

• all test cases for the interface TR-S.4 specified in Section 4.5.4.

## 4.2.1 M.1-01 Preservation Services conform to [eIDAS-VO], [ETSI TS 119 401], [ETSI TS 119 511] and using the preservation product [TR-ESOR] should fulfil the security objectives and requirements of [ASS 319 4011] and [ASS 119 511]

### NOTICE 7:

The following assessment-criteria for ETSI 319 401 and ETSI TS 119 511 are developed as Assessment/Audit Manuals for Conformity Assessment Bodies (CABs), see:

Short Name Title

[ASS 319 401] BSI, Criteria for Assessing Trust Service Providers against ETSI Policy Requirements, Part 1: Assessment Criteria for all TSP - ETSI EN 319 401

[ASS 119 511] BSI, Criteria for Assessing Trust Service Providers against ETSI Policy Requirements, Part 2: Assessment Criteria providing long-term preservation of digital signatures or general data using digital signature techniques - ETSI TS 119 511

and are to be found under the link https://www.bundesnetzagentur.de/cln_121/EVD/DE/Fachkreis/Empfehlungen/Empfehlungen-node.html

<!-- page: 66 -->

# NOTICE 8:

'If the PSP claims to use a certified TR-ESOR product [TR-ESOR] of version V1.2.1 or higher and the claimed [TR-ESOR] certified product is in fact deployed for providing this service, proved e.g. by comparing the digital fingerprint of relevant executables, then the assessment result of the equivalent [ETSI TS 119 511] - test case is substituted by the TR-ESOR-certification result and this [ETSI TS 119 511] - assessment test step SHALL be omitted." (see [ASS 119 511], clause 3.4.1)

The Federal Office for Information Security recommends that the certification of Preservation Services pursuant to [eIDAS-VO], [ETSI TS 119 401], [ETSI TS 119 511] is based on these Criteria for Assessing Trust Service Providers [ASS 319 401] and [ASS 319 401] including the Integration of TR-ESOR Products in the ETSI TS 119 511 certification process, as described in [ASS 119 511].

## 4.2.2 M.1-02 – ArchiSafe-Module shall be separated and deployed on a trustworthy IT system

<table><tr><td>Identifier</td><td>M.1-02</td></tr><tr><td>Requirement</td><td>M1:A3.1-2</td></tr><tr><td>Test Purpose</td><td>The test shall verify that the ArchiSafe-Module is a component of the middleware and runs as an independent application or as an independent (functionally separated) part of an application on a trustworthy IT system.</td></tr><tr><td>Configuration</td><td>CONFIG_ArchiSafe</td></tr><tr><td>Pre-test conditions</td><td>The middleware documentation is available.The IT system documentation is available.</td></tr></table>

<!-- page: 67 -->

<table><tr><td>Step</td><td>Test sequence of M.1-02</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check the IT system documentation about the implemented security mechanisms for the underlying platform.</td><td>There are recommendations or requirements to ensure the trustworthiness of the platform ArchiSafe is running on. Alternatively, ArchiSafe is delivered on a security enhanced platform.</td><td></td></tr><tr><td>2.</td><td>Check the middleware documentation for a description of the design of the ArchiSafe-Module.</td><td>The ArchiSafe-Module is designed as an independent module or is at least functionally separated from other parts of the product.</td><td></td></tr></table>

# Verdict of M.1-02

<!-- page: 68 -->

# 4.2.3 M.1-03 – Access to ECM storage shall be claimed to be controlled by ArchiSafe-Module and if existent, also by the Upload- and Download-Module

<table><tr><td>Identifier</td><td>M.1-03</td></tr><tr><td>Requirement</td><td>MD:A7.4-1, MD:A7.4-2, MD:A7.4-15, MD:A7.4-16M1:A3.1-1, M1:A3.1-3M1:A5.0-2</td></tr><tr><td>Test Purpose</td><td>The test shall verify that any application access to the data on the ECM-/Long-Term Storage via the TOT (TR-ESOR Middleware) is claimed to be controlled and performed by the ArchiSafe-Module and if existent, also by the Upload- or Download-Module.</td></tr><tr><td>Configuration</td><td>CONFIG_ArchiSafeConditional: CONFIG_UploadConditional: CONFIG_Download</td></tr><tr><td>Pre-test conditions</td><td>The ArchiSafe-Module is installed and configured.The middleware documentation is available.The user has administration rights on the system.Conditional: If existent, the Upload- and Download-Module are installed and configured. Upload-Module is configured in such a way that only Upload of BIN linked to a LXAIP and referenced there acc. to [TR-ESOR-F], Sec. 3.2 is possible. The Upload-/Download-Module use standardised, non-proprietary and published cryptographic protocols only.</td></tr></table>

<!-- page: 69 -->

<table><tr><td>Step</td><td>Test sequence of M.1-03</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check the middleware documentation for the description of the data storage process.</td><td>New data objects are not sent to the ECM-/Long-Term Storage directly but only by using the middleware function calls either “ArchiveSubmission” or “PreservePO” of the ArchiSafe-Module or, if existent, the protocols and interfaces of the Upload- and Download-Module. Upload-Module is only allowed to upload BIN linked to a LXAIP and referenced there acc. to [TR-ESOR-F], Sec. 3.2 by using standardised, non-proprietary and published cryptographic protocols only.</td><td></td></tr><tr><td>2.</td><td>Check the middleware documentation for the description of the data change process.</td><td>Existing data objects are not changed on the ECM-/Long-Term Storage directly but only by using the middleware function calls of the ArchiSafe-Module.</td><td></td></tr><tr><td>3.</td><td>Check the middleware documentation for the description of the data deletion process.</td><td>Existing data objects are not deleted from the ECM-/Long-Term Storage directly but only by using the middleware function calls either “ArchiveDeletion” or the “DeletePO” of the ArchiSafe-Module.</td><td></td></tr></table>

Verdict of M.1-03

<!-- page: 70 -->

# 4.2.4 M.1-04 – Support of specified functions

<table><tr><td>Identifier</td><td>M.1-04</td></tr><tr><td>Requirement</td><td>MD: A5.1-1, MD: A5.1-2, MD: A5.1-3, MD: A5.1-4; MD: A5.1-5MD: A5.1-11, MD: A5.1-13, MD: A5.1-16, MD: A5.1-17MD: A5.1-20, MD: A5.1-22, MD: A5.1-25, MD: A5.1-26, MD: A5.1-27, MD: A5.1-29MD: A5.1-31, MD: A5.1-32, MD: A5.1-34, MD: A5.1-37, MD: A5.1-38, MD: A5.1-39MD: A5.1-40, MD: A5.1-41, MD: A5.1-42MD:A6.1-1, MD:A6.2-1, MD:A6.3-1, MD:A6.3-2, MD A7.4-1, MD A7.4-2M1:A4.0-1AF:A3-1PRP-8.1-02, PRP-8.1-05, PRP-8.1-08, PRP-8.1-09, PRP-8.1-10, PRP-8.1-11, PRP-8.1-12, PRP-8.1-14</td></tr><tr><td>Test Purpose</td><td>The test shall verify that only the interface TR--S.4 or the TS119512 interface TR-S.512 in the profiling of [TR-ESOR-TRANS] provides at least the following functions:A function for the secure and reliable storage of archival information packagesA function for retrieving archival information packages (in (L)XAIP format)A function for retrieving technical (cryptographic) Evidence RecordsA function for deleting archived dataA function for updating archival information packages that have already been archivedA function for retrieving Preservation Profile(s)The test should verify that the interface TR--S.4 or the TS119512 interface TR-S.512 in the profiling of [TR-ESOR-TRANS] provides the following functions, if implemented:A function for retrieving data elements of individual archival information packagesA function to verify an archive data object with evidence relevant data (digital signature, electronic time-stamp, certificate, revocation lists, OCSP-responses, ..) and technical evidence data (evidence record)A function for retrieving audit traces</td></tr><tr><td>Configuration</td><td>CONFIG_ArchiSafe</td></tr></table>

<!-- page: 71 -->

<table><tr><td>Identifier</td><td>M.1-04</td></tr><tr><td>Pre-test conditions</td><td>Preservation Evidence Policy (PEP) of the TR-ESOR-Product Manufacturer, based on the BSI-[TR-ESOR-PEPT], is present and published.Either the S.4 or S.512 Preservation Profile is present and published.User manual for TR-S.4 interface or for the TS119512 interface TR-S.512 in the profiling of [TR-ESOR-TRANS] is accessibleDeveloper documents of TR-S.4 interface or of the of TS119512 interface TR-S.512 in the profiling of [TR-ESOR-TRANS] are accessibleXAIP means “XAIP” or “LXAIP” or “ASiC-AIP” pursuant to [TR-ESOR-F],DXAIP means “DXAIP” or “DLXAIP” pursuant to [TR-ESOR-F].XAIP shall be supported, “LXAIP” and/or “ASiC-AIP” may be supported, if configured.Either the TR-S.4 interface or the TS119512 interface TR-S.512 in the profiling of [TR-ESOR-TRANS] shall be configured.BIN shall be restricted to the preservation object formats described in clause2, Notice 4.</td></tr></table>

<table><tr><td>Step</td><td>Test Sequence of M.1-04</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check if the middleware documentation contains the description of the necessary functions either pursuant to either TR-S.4 or TR-S.512 and that this description corresponds with the interface specification of the Preservation Profile, also included in the Preservation Evidence Policy (PEP).</td><td>The necessary functions are defined in the documentation.This description corresponds with the interface specification of the published Preservation Profile, also included in the published Preservation Evidence Policy (PEP).</td><td></td></tr><tr><td>2.</td><td>Store anXAIP_OK_SIG or BIN using either the “ArchiveSubmission” or the “PreservePO” function pursuant to either TR-S.4 or TR-S.512.</td><td>The function call is possible, the corresponding AOID will be returned.</td><td></td></tr><tr><td>3.</td><td>Check the output of the “ArchiveSubmissionResponse” or the “PreservePOResponse”.</td><td>TheXAIP/BIN object is assigned to an AOID and returned successfully. The AOID can be used to retrieve the correspondingXAIP/BIN.</td><td></td></tr></table>

<!-- page: 72 -->

<table><tr><td>Step</td><td>Test Sequence of M.1-04</td><td>Expected Results</td><td>Observations</td></tr><tr><td>4.</td><td>Use either the “ArchiveUpdate” or the “UpdatePOC” function with the AOID from step 3 and a DXAIP_OK to change the data stored within the XAIP/ XAIP(BIN) pursuant to either TR-S.4 or TR-S.512.</td><td>The function call is possible.</td><td></td></tr><tr><td>5.</td><td>Check the output of the “ArchiveUpdateResponse” or the “UpdatePOCResponse”.</td><td>A new version ID is received.</td><td></td></tr><tr><td>6.</td><td>Use either the “ArchiveRetrieval” or the “RetrievePO with SubjectOfRetrieval “PO”” function with the AOID from step 3 to retrieve a XAIP with all versions (e.g. Version Id = “all”) from the storage pursuant to TR-S.4 or TR-S.512.</td><td>The function call is possible.</td><td></td></tr><tr><td>7.</td><td>Check the output of the “ArchiveRetrievalResponse” or the “RetrievePOCResponse”.</td><td>The archive data object is received in XAIP format.</td><td></td></tr><tr><td>8.</td><td>Use either the “ArchiveEvidence” or the “RetrievePO with SubjectOfRetrieval “Evidence” function with the AOID from step 3 to check the XAIP / BIN authenticity and integrity concerning all versions pursuant to TR-S.4 or TR-S.512.</td><td>The function call is possible.</td><td></td></tr><tr><td>9.</td><td>Check the output of the “ArchiveEvidenceResponse” or the “RetrievePOCResponse”.</td><td>If there exist only one version of the archive data object, one Evidence Record is received. Otherwise, the Evidence Record of the actual version of the XAIP or LXAIP is received.</td><td></td></tr></table>

<!-- page: 73 -->

<table><tr><td>Step</td><td>Test Sequence of M.1-04</td><td>Expected Results</td><td>Observations</td></tr><tr><td>10.</td><td>If either the “ArchiveData” or the “Search” function is implemented, use the “ArchiveData” or the “Search” function with the AOID from step 3 and a valid dataLocation parameter to identify an individual data element within the XAIP or BIN pursuant to either TR-S.4 or TR-S.512.</td><td>The function call is possible.</td><td></td></tr><tr><td>11.</td><td>If either the “ArchiveData” or the “Search” function is implemented, check the output of the “ArchiveDataResponse” or the “SearchResponse”.</td><td>The requested data value and the original location value are received.</td><td></td></tr><tr><td>12.</td><td>Use either the “ArchiveDeletion” or the “DeletePO” function with the AOID from step 3 to delete the XAIP or the BIN pursuant to TR-S.4 or TR-S.512.</td><td>The function call is possible.</td><td></td></tr><tr><td>13.</td><td>Check the output of the “ArchiveDeletionResponse” or the “DeletePOResponse”.</td><td>The XAIP or BIN has been deleted from the storage.</td><td></td></tr><tr><td>14.</td><td>Use either the “Verify” or the “ValidateEvidence” function with the XAIP/BIN from step 3 and the evidence records from step 9 to check the XAIP, the evidence relevant data and the evidence record(s) pursuant to TR-S.4 or TR-S.512.</td><td>The function call is possible.</td><td></td></tr><tr><td>15.</td><td>Check the output of the “VerifyResponse” or the ValidateEvidenceResponse.</td><td>The “Verify” function call is possible and returns a return code or a verification report, if ordered.</td><td></td></tr></table>

<!-- page: 74 -->

<table><tr><td>Step</td><td>Test Sequence of M.1-04</td><td>Expected Results</td><td>Observations</td></tr><tr><td>16.</td><td>Use either the TR-S.4-“RetrieveInfo” or TR-S.512-“RetrieveInfo” function to retrieve the actual Preservation Profile.</td><td>The function call is possible.</td><td></td></tr><tr><td>17.</td><td>Check the output of the TR-S.4-“RetrieveInfo” or TR-S.512-“RetrieveInfo” function.</td><td>The actual Preservation Profile is received.</td><td></td></tr><tr><td>18.</td><td>If implemented, use either the TR-S.4-“ArchiveTrace” or TR-S.512-“RetrieveTrace” function to request an audit trail element for a specific AOID.</td><td>The function call is possible.</td><td></td></tr><tr><td>19.</td><td>If implemented, check the output of the TR-S.4-“ArchiveTrace” or TR-S.512-“RetrieveTrace” function.</td><td>The received Trace contains information with respect to the relevant events, which happened within a preservation service for the specified AOID.</td><td></td></tr><tr><td>20.</td><td>Conditional: If LXAIP is implemented, the test steps from No. 1 to No. 15 are to be repeated for LXAIP.</td><td>See expected results of the test cases from No. 1 to No. 15 for LXAIP.</td><td></td></tr><tr><td>21.</td><td>Conditional: If ASiC-AIP is implemented, the test steps from No. 1 to No. 15 except test steps No. 4 and 5 are to be repeated for ASiC-AIP.</td><td>See expected results of the test cases from No. 1 to No. 15 for ASiC-AIP.</td><td></td></tr></table>

Verdict of M.1-04

<!-- page: 75 -->

# 4.2.5 M.1-05 – Using interfaces TR-S.1 and TR-S.6 is possible

## Pre-supposition:

A product, which claims to functionally comply with the interfaces specification TR-S.1 and TR-S.6 of this TR or part of it, has to pass the following test case or part of it or prove that it supports functional analogous interfaces.

<table><tr><td>Identifier</td><td>M.1-05</td></tr><tr><td>Requirement</td><td>M1:A3.2-2M1:A3.1-4M1:A4.1-6</td></tr><tr><td>Test Purpose</td><td>The test shall verify that the ArchiSafe-Module is able to access the other modules of the middleware via dedicated interfaces as described in the annexes [TR-ESOR-M.2], [TR-ESOR-M.3] and [TR-ESOR-E] of this technical guideline.</td></tr><tr><td>Configuration</td><td>CONFIG_ArchiSafe</td></tr><tr><td>Pre-test conditions</td><td>The tests of test case M.1-01 have been successfully completed.The middleware documentation is available.The test dispenses if the pre-supposition is not valid.</td></tr></table>

<table><tr><td>Step</td><td>Test sequence of M.1-05</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check if the ArchiSafe documentation contains the description of how to connect to the interface TR-S.1.</td><td>The interface is described in the documentation.</td><td></td></tr><tr><td>2.</td><td>Check if the ArchiSafe documentation contains the description of how to connect to the interface TR-S.6.</td><td>The interface is described in the documentation.</td><td></td></tr><tr><td>3.</td><td>Check if it is possible for the ArchiSafe-Module to communicate with the Crypto-Module via the TR-S.1 interface.</td><td>Communication is possible.</td><td></td></tr></table>

<!-- page: 76 -->

<table><tr><td>Step</td><td>Test sequence of M.1-05</td><td>Expected Results</td><td>Observations</td></tr><tr><td>4.</td><td>Check if it is possible for the ArchiSafe-Module to communicate with the ArchiSig-Module via the TR-S.6 interface.</td><td>Communication is possible.</td><td></td></tr></table>

<table><tr><td>Verdict of M.1-05</td></tr><tr><td></td></tr><tr><td></td></tr></table>

<!-- page: 77 -->

# 4.2.6 M.1-06 – Comprehensive and configurable options for logging shall be offered

<table><tr><td>Identifier</td><td>M.1-06</td></tr><tr><td>Requirement</td><td>MD:A5.1-1, MD:A5.1-17, MD:A5.1-33, MD: A5.1-41, MD: A5.1-42, MD:A5.2-1M1:A4.0-3, M1:A4.4-6OVR-7.10-02OVR-7.16-04PRP-8.1-06</td></tr><tr><td>Test Purpose</td><td>The test shall verify that the ArchiSafe-Module offers comprehensive and configurable options for logging any access to the archive.</td></tr><tr><td>Configuration</td><td>CONFIG_ArchiSafe</td></tr><tr><td>Pre-test conditions</td><td>User manual is present.Preservation Profile is present and published.The ArchiSafe-Module is installed and configured.The user has administration rights on the system.XAIP means “XAIP” or “LXAIP” or “ASiC-AIP” pursuant to [TR-ESOR-F].DXAIP means “DXAIP” or “DLXAIP” pursuant to [TR-ESOR-F].XAIP shall be supported, “LXAIP” and/or “ASiC-AIP” may be supported, if configured.Either the TR-S.4 interface or the TS119512 interface TR-S.512 in the profiling of [TR-ESOR-TRANS] shall be configured.BIN shall be restricted to the preservation object formats described in clause2, Notice 4.</td></tr></table>

<table><tr><td>Step</td><td>Test sequence of M.1-06</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check the user manual of the software for logging options.</td><td>Comprehensive and configurable logging options are described in the user manual.</td><td></td></tr></table>

<!-- page: 78 -->

<table><tr><td>Step</td><td>Test sequence of M.1-06</td><td>Expected Results</td><td>Observations</td></tr><tr><td>2.</td><td>Configure the log function to the most comprehensive level.</td><td>Any kind of access to the archive will be logged to the log file.</td><td></td></tr><tr><td>3.</td><td>Use the “RetrieveInfo” function in the context of either the TR-S.4 or TR-S.512 interface.</td><td>The function call is possible. The RetrieveInfoResponse may contain the following sub-components:- Zero or one or more Profile elements.</td><td></td></tr><tr><td>4.</td><td>Store an XAIP_OK_SIG or BIN using either the “ArchiveSubmission” or “PreservePO” function pursuant to TR-S.4 or TR-S.512.</td><td>The function call is possible. The XAIP / BIN object is assigned an AOID and stored successfully.</td><td></td></tr><tr><td>5.</td><td>Use either the “ArchiveUpdate” or “UpdatePOC” function with the AOID from step 4 and a DXAIP_OK_SIG or DXAIP_OK to change the data contained within the XAIP or XAIP(BIN) pursuant to TR-S.4 or TR-S.512.</td><td>The function call is possible. A new version ID is received.</td><td></td></tr><tr><td>6.</td><td>Use either the “ArchiveRetrieval” or “RetrievePO with SubjectOfRetrieval “PO”” function with the AOID from step 3 and SubjectOfRetrieval “PO” to retrieve the XAIP/XAIP(BIN) from the storage pursuant to either TR-S.4 or TR-S.512.</td><td>The function call is possible. The archive data object is received in XAIP format.</td><td></td></tr><tr><td>7.</td><td>Use either the “ArchiveEvidence” or “RetrievePO with SubjectOfRetrieval “Evidence”” function with the AOID from step 3 to check the XAIP / BIN authenticity and integrity for all versions pursuant to either TR-S.4 or TR-S.512.</td><td>The function call is possible. If there exist only one version of the archive data object, one Evidence Record is received. Otherwise, for each existing version an Evidence Record is received.</td><td></td></tr><tr><td>8.</td><td>Conditional: If implemented, use either the “ArchiveData” or “Search” function with the AOID from step 3 and the dataLocation parameter to</td><td>The function call is possible. The requested data value and the original locationValue are received.</td><td></td></tr></table>

<!-- page: 79 -->

<table><tr><td>Step</td><td>Test sequence of M.1-06</td><td>Expected Results</td><td>Observations</td></tr><tr><td></td><td>identify an individual data element within the XAIP / BIN pursuant to either TR-S.4 or TR-S.512.</td><td></td><td></td></tr><tr><td>9.</td><td>Use either the “ArchiveDeletion” or “DeletePO” function with the AOID from step 3 to delete the XAIP / BIN pursuant to either TR-S.4 or TR-S.512.</td><td>The function call is possible.</td><td></td></tr><tr><td>10.</td><td>Check the deletion by calling either the “ArchiveRetrieval” or “RetrievePO with SubjectOfRetrieval “PO”” function with AOID from step 3 and SubjectOfRetrieval “PO”.</td><td>The “ArchiveRetrievalResponse” or “RetrievePOresponse” indicates that no stored object with corresponding AOID can be found in the storage</td><td></td></tr><tr><td>11.</td><td>Use either the “Verify” or “ValidateEvidence”-function with the XAIP / BIN from step 3 and the evidence records from step 7 to check the XAIP/BIN, the evidence relevant data and the evidence record(s) pursuant to either TR-S.4 or TR-S.512.</td><td>The function call is possible.</td><td></td></tr><tr><td>12.</td><td>Check the output “VerifyResponse” or “ValidateEvidenceResponse” pursuant to either TR-S.4 or TR-S.512.</td><td>The “Verify” or “ValidateEvidence” function is possible and returns a return code or a verification report, if ordered.</td><td></td></tr><tr><td>13.</td><td>Check the log file for logs of all access procedures from the previous steps.</td><td>The log file contains all the access procedures from the previous steps and also the return codes (error, success) and actual return values.</td><td></td></tr><tr><td>14.</td><td>If implemented, use either the TR-S.4-“ArchiveTrace” or TR-S.512-“RetrieveTrace” function to request an audit trail element for AOID from step 3.</td><td>The function call is possible.</td><td></td></tr></table>

<!-- page: 80 -->

<table><tr><td>Step</td><td>Test sequence of M.1-06</td><td>Expected Results</td><td>Observations</td></tr><tr><td>15.</td><td>If implemented, check the output of either the TR-S.4-“ArchiveTrace” or TR-S.512-“RetrieveTrace” function.</td><td>The received Trace contains information with respect to the relevant events, which happened within a preservation service for the specified AOID.</td><td></td></tr><tr><td>16.</td><td>Conditional: If LXAIP is implemented, the test steps from No. 1 to No. 13 are to be repeated for LXAIP.</td><td>See expected results of the test cases from No. 1 to No. 13 for LXAIP.</td><td></td></tr><tr><td>17.</td><td>Conditional: If ASiC-AIP is implemented, test steps from No. 1 to No. 13 are to be repeated for ASiC-AIP.</td><td>See expected results of the test cases from No. 1 to 13 for ASiC-AIP.</td><td></td></tr></table>

<table><tr><td>Verdict of M.1-06</td></tr><tr><td></td></tr><tr><td></td></tr></table>

<!-- page: 81 -->

# 4.2.7 M.1-07 – Access to log files shall be possible by authorized persons only

<table><tr><td>Identifier</td><td>M.1-07</td></tr><tr><td>Requirement</td><td>MD:A5.1-1M1:A4.0-4PRP-8.1-03</td></tr><tr><td>Test Purpose</td><td>The test shall verify that only authorised persons are able to access the log files that have been created by the ArchiSafe-Module.</td></tr><tr><td>Configuration</td><td>CONFIG_ArchiSafe</td></tr><tr><td>Pre-test conditions</td><td>The ArchiSafe-Module is installed and configured.The user has administration rights on the system.</td></tr></table>

<!-- page: 82 -->

<table><tr><td>Step</td><td>Test sequence of M.1-07</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check the vendor documentation whether there is a description how to restrict the access to the log records.</td><td>There is such a description or the documentation refers to the access control mechanism of the underlying platform.</td><td></td></tr><tr><td>2.</td><td>Check the vendor documentation whether there are recommendations regarding the access control restrictions for the log files.</td><td>There are such recommendations. It is recommended that only the authorized persons shall be able to access (read) the log files. Nobody shall be able to modify the log files. Only administrators are allowed to delete the log files after archiving or after the end of use.</td><td></td></tr><tr><td>3.</td><td>Configure access restrictions as recommended in the guidance.</td><td>Successfully possible.</td><td></td></tr><tr><td>4.</td><td>Verify that an unauthorized person is not able to access the log records.Please take all recommended security mechanisms into account, also the organizational and physical ones.</td><td>Access is not possible.</td><td></td></tr><tr><td>5.</td><td>If implemented, use either the TR-S.4-“ArchiveTrace” or TR-S.512-“RetrieveTrace” function to request an audit trail element for a specific AOID.</td><td>The function call is possible.</td><td></td></tr></table>

<table><tr><td>Verdict of M.1-07</td></tr><tr><td></td></tr><tr><td></td></tr></table>

<!-- page: 83 -->

# 4.2.8 M.1-09 – ArchiSafe-Module is capable of serving and separating multiple clients

## Pre-supposition:

An ArchiSafe-Module, which is capable of serving and separating multiple clients (multi-client-capability).

<table><tr><td>Identifier</td><td>M.1-09</td></tr><tr><td>Requirement</td><td>MD:A6.1-3MD:A7.4-19</td></tr><tr><td>Test Purpose</td><td>The test shall check whether the middleware is able to manage multiple clients and separate the different clients&#x27; data.</td></tr><tr><td>Configuration</td><td>CONFIG_ArchiSafeConditional: CONFIG_UploadConditional: CONFIG_Download</td></tr><tr><td>Pre-test conditions</td><td>The middleware documentation is available.If required, perform identification and authentication.XAIP means “XAIP” or “LXAIP” or “ASiC-AIP” pursuant to [TR-ESOR-F].XAIP shall be supported, “LXAIP” and/or “ASiC-AIP” may be supported, if configured.Either the TR-S.4 interface or the TS119512 interface TR-S.512 in the profiling of [TR-ESOR-TRANS] shall be configured.BIN shall be restricted to the preservation object formats described in clause 2, Notice 4.Conditional: If existent, the Upload- and Download-Module are installed and configured.The test dispenses if the pre-supposition is not valid.</td></tr></table>

<!-- page: 84 -->

<table><tr><td>Step</td><td>Test sequence of M.1-09</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check the middleware documentation for the management of multiple clients.</td><td>It is possible to manage multiple clients simultaneously while storing their data separately.</td><td></td></tr><tr><td>2.</td><td>Authenticate with valid user credentials of client A.</td><td>The authentication is successful.</td><td></td></tr><tr><td>3.</td><td>Store an XAIP_OK or BIN\( ^{25} \) using either the interface function “ArchiveSubmission” or “PreservePO” or, if the Upload-Module is implemented, a BIN, using the Upload-Function.</td><td>The call of the function with this XAIP / BIN as a parameter is possible.</td><td></td></tr><tr><td>4.</td><td>Observe the output of “ArchiveSubmissionResponse” or “PreservePOResponse”.</td><td>A positive feedback is received. No error message or error code is returned. An AOID is assigned.</td><td></td></tr><tr><td>5.</td><td>Authenticate with valid user credentials of client B.</td><td>The authentication is successful.</td><td></td></tr><tr><td>6.</td><td>Attempt to get either a positive “ArchiveRetrievalResponse” or “RetrievePOResponse” with SubjectOfRetrieval “PO” with the AOID from client A (step 4).</td><td>A negative feedback is received (e.g. unknownAOID or noPermission error code).</td><td></td></tr><tr><td>7.</td><td>Repeat the test sequence storing first an XAIP_OK or BIN assigned to client B and then attempt to access stored data (by either the “ArchiveRetrieval” or “RetrievePO with SubjectOfRetrieval “PO” function) with an authentication of client A.</td><td>A negative feedback is received (e.g. unknownAOID or noPermission error code).</td><td></td></tr><tr><td>8.</td><td>Conditional: If LXAIP is implemented, the test steps from No. 3 to No. 7 are to be repeated for LXAIP.</td><td>See expected results from test case No. 3 to No. 7 for LXAIP.</td><td></td></tr></table>

$ ^{25} $  BIN restricted to the preservation object formats described in clause Notice 4.

<!-- page: 85 -->

<table><tr><td>Step</td><td>Test sequence of M.1-09</td><td>Expected Results</td><td>Observations</td></tr><tr><td>9.</td><td>Conditional: If ASiC-AIP is implemented, test steps from No. 3 to No. 7 are to be repeated for ASiC-AIP.</td><td>See expected results from test case No. 3 to and No. 7 for ASiC-AIP.</td><td></td></tr></table>

<table><tr><td>Verdict of M.1-09</td></tr><tr><td></td></tr><tr><td></td></tr></table>

<!-- page: 86 -->

# 4.2.9 M.1-10 – ArchiSafe-Module shall be thread safe

<table><tr><td>Identifier</td><td>M.1-10</td></tr><tr><td>Requirement</td><td>MD:A7.2-9MD:A7.2-13</td></tr><tr><td>Test Purpose</td><td>The test shall verify that the ArchiSafe-Module can process several transactions simultaneously.</td></tr><tr><td>Configuration</td><td>CONFIG_ArchiSafeConditional: CONFIG_UploadConditional: CONFIG_Download</td></tr><tr><td>Pre-test conditions</td><td>The middleware documentation is available.The IT system documentation is available.The application documentation is available.If required, establish a session with the TOT in order to perform the following tests.If required, perform identification and authentication.A sufficient amount of XAIPs or BINs, restricted to the preservation object formats described in clause2, Notice 4, have already been stored on the ECM storage to perform the technical tests.XAIP means “XAIP” or “LXAIP” or “ASiC-AIP” pursuant to [TR-ESOR-F].“XAIP” shall be, “LXAIP” and “ASiC-AIP” may be supported, if configured.Either the TR-S.4 interface or the TS119512 interface TR-S.512 in the profiling of [TR-ESOR-TRANS] shall be configured.Conditional: If existent, the Upload- and Download-Module are installed and configured. Upload-Module is configured in such a way that only Upload of BIN linked to a LXAIP and referenced there acc. to [TR-ESOR-F], Sec. 3.2 is possible. The Upload-/Download-Module use standardised, non-proprietary and published cryptographic protocols only.</td></tr></table>

<table><tr><td>Step</td><td>Test sequence of M1.-10</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Use either a number of “ArchiveRetrieval” or “PreservePO” functions with valid AOIDs to</td><td>The function calls with the given AOIDs are possible.</td><td></td></tr></table>

<!-- page: 87 -->

<table><tr><td>Step</td><td>Test sequence of M1.-10</td><td>Expected Results</td><td>Observations</td></tr><tr><td></td><td>request a number (at least 20) of XAIPs from one client application pursuant to TR-S.4 or TR-S.512.</td><td></td><td></td></tr><tr><td>2.</td><td>Observe the output of the several “ArchiveRetrievalResponses” or “RetrievePOResponses”.</td><td>Positive feedbacks are received. No error messages or error codes occur. The requested XAIPs are retrieved successfully.</td><td></td></tr><tr><td>3.</td><td>If possible use either a number of “ArchiveRetrieval” or “RetrievePO with SubjectOfRetrieval “PO”” functions with valid AOIDs to request a number (at least 20) of XAIPs from at least 2 client applications simultaneously. (Request the same XAIPs from both clients) pursuant to TR-S.4 or TR-S.512.</td><td>The function calls with the given AOIDs are possible.</td><td></td></tr><tr><td>4.</td><td>Observe the output of the several “ArchiveRetrievalResponses” or “PreservePOResponses”.</td><td>Positive feedbacks are received. No error messages or error codes occur. The requested XAIPs are retrieved successfully by both client applications.</td><td></td></tr><tr><td>5.</td><td>Conditional: If LXAIP is implemented, the test steps from No. 1 to No. 4 are to be repeated for LXAIP.</td><td>See expected results for the test cases from No. 1 to No. 4 for LXAIP.</td><td></td></tr><tr><td>6.</td><td>Conditional: If ASiC-AIP is implemented, the test steps from No. 1 to No. 5 are to be repeated for ASiC-AIP.</td><td>See expected results of the test case from No. 1 and No. 5 for ASiC-AIP.</td><td></td></tr><tr><td>7.</td><td>Conditional: If the Upload-Module and the Download-Module are implemented, use a number of “Download-Requests” with valid AOIDs to request a number (at least 20) of BINs from one client application.</td><td>The function calls with the given AOIDs are possible. The Download-Module uses standardised, non-proprietary and published cryptographic protocols and interfaces only.</td><td></td></tr></table>

<!-- page: 88 -->

<table><tr><td>Step</td><td>Test sequence of M1.-10</td><td>Expected Results</td><td>Observations</td></tr><tr><td>8.</td><td>Conditional: If the Upload-Module and the Download-Module are implemented, observe the outputs of the interface function “Download-Response”.</td><td>Positive feedbacks are received. No error messages or error codes occur. The requested BINs are retrieved successfully.</td><td></td></tr></table>

<table><tr><td>Verdict of M.1-10</td></tr><tr><td></td></tr><tr><td></td></tr></table>

<!-- page: 89 -->

# 4.2.10 M.1-11 – Access rights shall be enforced for individual archive objects

## Pre-supposition:

• The TR-ESOR-Middleware supports Multi-Tenancy.

<table><tr><td>Identifier</td><td>M.1-11</td></tr><tr><td>Requirement</td><td>MD: A5.1-1M1:A3.1-1, M1:A4.0-6, M1:A5.0-1, M1:A5.0-3OVR-7.16-03, PRP-8.1-03</td></tr><tr><td>Test Purpose</td><td>The test shall verify that client software can only access archive objects for which it has access rights. This is also stringently enforced when several archival information packages are requested simultaneously and, as applicable, there are only access rights to a few of them.</td></tr><tr><td>Configuration</td><td>CONFIG_ArchiSafe (including at least two different and separated clients configured)</td></tr><tr><td>Pre-test conditions</td><td>If required, perform identification and authentication.If required, the tester has to manually simulate access requests as if they were issued by client applications.XAIP means “XAIP” or “LXAIP” or “ASiC-AIP” pursuant to [TR-ESOR-F].DXAIP means “DXAIP” or “DLXAIP” pursuant to [TR-ESOR-F]XAIP shall be supported, “LXAIP” and/or “ASiC-AIP” may be supported, if configured.BIN shall be restricted to the preservation object formats described in clause2, Notice 4.Either the TR-S.4 interface or the TS119512 interface TR-S.512 in the profiling of [TR-ESOR-TRANS] shall be configured.The call of the function “ArchiveSubmission” or “PreservePO” by a client application A with aXAIP_OK or BIN, restricted to the preservation object formats described in clause 2, Notice 4, as a parameter is possible. A positive feedback is received. No error message or error code occurs. An AOID A1 is assigned.The call of the function “ArchiveSubmission” or “PreservePO” by a client application A with anotherXAIP_OK or BIN, restricted to the preservation object formats described in clause 2, Notice 4, as a parameter is possible. A positive feedback is received.No error message or error code occurs. An AOID A2 is assigned.The call of the function “ArchiveSubmission” or “PreservePO” by a client application B with aXAIP_OK or BIN, restricted to the preservation object formats described in clause 2, Notice 4, as a parameter is possible. A positive feedback is received. No error message or error code occurs. An AOID B1 is assigned.The test dispenses if the pre-supposition is not valid.</td></tr></table>

<!-- page: 90 -->

<table><tr><td>Step</td><td>Test sequence of M.1-11</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>By using client application A: Using either the interface function “ArchiveRetrieval” or “RetrievePO with SubjectOfRetrieval” or “PO” and the AOID A1 to request the XAIP pursuant to TR-S.4 or TR-S.512.</td><td>The call of the function with this AOID as a parameter is possible.</td><td></td></tr><tr><td>2.</td><td>Observe the output of “ArchiveRetrievalResponse” or “RetrievePOResponse”.</td><td>A positive feedback is received. No error message or error code occurs. An XAIP is received.</td><td></td></tr><tr><td>3.</td><td>By using client application B: Using either the interface function “ArchiveUpdate” or “UpdatePOC” and the AOID A1 with any DXAIIP_OK as update data to update the XAIP or XAIP(BIN) pursuant to TR-S.4 or TR-S.512.</td><td>The call of the function with this AOID as a parameter is possible.</td><td></td></tr><tr><td>4.</td><td>Observe the output of “ArchiveToResponse” or “UpdatePOCResponse”.</td><td>A negative feedback is received. An error message or error code (e.g. noPermission or parameterError) occurs because access is denied. The XAIP / XAIP(BIN) is not updated.</td><td></td></tr><tr><td>5.</td><td>By using client application B: Using either the interface function “ArchiveRetrieval” or “RetrievePO with SubjectOfRetrieval “PO”” and the AOID A1. to request the XAIP/XAIP(BIN) pursuant to TR-S.4 or TR-S.512.</td><td>The call of the function with this AOID as a parameter is possible.</td><td></td></tr><tr><td>6.</td><td>Observe the output of “ArchiveRetrievalResponse” or “RetrievePOresponse”.</td><td>A negative feedback is received. An error message or error code (e.g. unknownAOID, noPermission) occurs because access is denied. No XAIP is received.</td><td></td></tr><tr><td>7.</td><td>By using client application B: Using either the interface function “ArchiveDeletion” or</td><td>The call of the function with this AOID as a parameter is possible.</td><td></td></tr></table>

<!-- page: 91 -->

<table><tr><td>Step</td><td>Test sequence of M.1-11</td><td>Expected Results</td><td>Observations</td></tr><tr><td></td><td>“DeletePO” and the AOID A1 to delete the XAIP or BIN pursuant to TR-S.4 or TR-S.512.</td><td></td><td></td></tr><tr><td>8.</td><td>Observe the output of “ArchiveDeletionResponse” or “DeletePOResponse”.</td><td>A negative feedback is received. An error message or error code occurs because access is denied. The XAIP / BIN is not deleted.</td><td></td></tr><tr><td>9.</td><td>By using client application A: Using either the interface function “ArchiveRetrieval” or “RetrievePO with SubjectOfRetrieval “PO”” and the AOID A1, A2 and B1 to request the XAIPs pursuant to TR-S.4 or TR-S.512.</td><td>The call of the function with this AOID as a parameter is possible.</td><td></td></tr><tr><td>10.</td><td>Observe the output of “ArchiveRetrievalResponse” or “RetrievePOResponse”.</td><td>A mixed feedback is received. The XAIP&#x27;s A1 and A2 could be retrieved, for B1 an error was received.</td><td></td></tr><tr><td>11.</td><td>By using client application B: Using either the interface function “ArchiveRetrieval” or “RetrievePO with SubjectOfRetrieval “PO”” three times for the AOIDs A1, A2 and B1 to request the XAIPs pursuant to TR-S.4 or TR-S.512.</td><td>The call of the function with this AOID as a parameter is possible.</td><td></td></tr><tr><td>12.</td><td>Observe the output of “ArchiveRetrievalResponse” or “RetrievePOResponse”.</td><td>A mixed feedback is received. The XAIP B1 could be retrieved, for A1 and A2 an error was received.</td><td></td></tr><tr><td>13.</td><td>Try to use a client application C, which is not an authorized archive application, to submit a XAIP or BIN, to update a XAIP or XAIP(BIN), to retrieve a XAIP or to delete a XAIP or BIN of another client pursuant to TR-S.4 or TR-S.512.</td><td>A negative feedback is received. An error message or error code occurs. Access to the middleware and the storage is denied in any case.</td><td></td></tr></table>

<!-- page: 92 -->

<table><tr><td>Step</td><td>Test sequence of M.1-11</td><td>Expected Results</td><td>Observations</td></tr><tr><td>14.</td><td>Conditional: If LXAIP is implemented, test steps from No. 1 to No. 13 are to be repeated for LXAIP.</td><td>See expected results of the test cases from No. 1 to No. 13 for LXAIP.</td><td></td></tr><tr><td>15.</td><td>Conditional: If ASiC-AIP is implemented, test steps from No. 1 to and No. 13 are to be repeated for ASiC-AIP.</td><td>See expected results of the test cases from No. 1 to No. 13 for ASiC-AIP.</td><td></td></tr></table>

<table><tr><td>Verdict of M.1-11</td></tr><tr><td></td></tr><tr><td></td></tr></table>

<!-- page: 93 -->

# 4.3 Module 2 – Cryptographic-Module (Crypto-Module)

A product which claims to comply with the M.2 Crypto-Module specification of this TR (conformity level 1) has to pass

• all test cases in this section and

• the test cases for the interface TR-S.1 and TR-S.3 specified in section 4.5.1 and 4.5.3.

## 4.3.1 M.2-01 – Crypto- Module may request digital signatures from a Trust Service Provider according to [eIDAS-VO]

### Pre-supposition:

A product which claims to comply the M.2 Crypto-Module specification of this TR and which intends to request digital signatures from a trust service provider according to [eIDAS-VO], Article 3(19) or 3(20) has to pass the following test case.

<!-- page: 94 -->

<table><tr><td>Identifier</td><td>M.2-01</td></tr><tr><td>Requirement</td><td>MD:A4.3-2, MD: A4.3-3M2:A3.4-2, M2:A3.4-3M2:A5.1-1, M2:A5.1-2, M2:A5.1-3, M2:A5.1-4, M2:A5.1-5, M2:A5.1-6, M2:A5.1-7</td></tr><tr><td>Test Purpose</td><td>If the Crypto-Module intends to request digital signatures from a trust service provider according to [eIDAS-VO], Article 3(19) or 3(20), the Crypto-Module shall fulfil the requirements of [TR-ESOR-M2], A3.4-2 and [TR-ESOR-M2], A3.4-3.The digital signature format generated by a trust service provider shall fulfil one of the following digital signature formats.The trust service provider shall be able to generate the following digital signature formats.XadES-signatures according tothe actual COMMISSION IMPLEMENTING DECISION (EU) [2015/1506/EU] andthe requirements in [TR-ESOR-F], (A5.1-2);CAdES-signatures according tothe actual COMMISSION IMPLEMENTING DECISION (EU) [2015/1506/EU] andthe requirements in [TR-ESor-F], (A5.1-1);PAdES-signatures according tothe actual COMMISSION IMPLEMENTING DECISION (EU) [2015/1506/EU] andthe requirements in [TR- ESOR-F], (A5.1-3);ASiC-Container with AdES-signatures, time-stamps and Evidence Records according tothe actual COMMISSION IMPLEMENTING DECISION (EU) [2015/1506/EU] andthe requirements in [TR-ESor-F], (A5.1-4).</td></tr><tr><td>Configuration</td><td>CONFIG_Common</td></tr><tr><td>Pre-test conditions</td><td>User manual is present.If the Crypto-Module requests digital signatures from a trust service provider, install a trustworthy communication channel to a trust service provider, according to [BSIMindTLS] including [TR 03116], Part 4 and [TR 02102].The test dispenses if the pre-supposition is not valid.</td></tr></table>

<!-- page: 95 -->

<table><tr><td>Step</td><td>Test sequence of M.2-01</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check the user manual and related documentation, if there is described that the Cryptographic-Module may request a digital signature from a trust service provider according to [eIDAS-VO], Article 3(19) or 3(20) via a trustworthy communication channel.</td><td>In the user manual, there is a confirmation, that the Cryptographic-Module may request a digital signature from a trust service provider according to [eIDAS-VO], Article 3(19) or 3 (20) via a trustworthy communication channel according to [eIDAS-VO], 52 .and according to [BSIMindTLS] including [TR 03116], Part 4 and [TR 02102].</td><td></td></tr><tr><td>2.</td><td>Check the user manual for information about which digital signature formats are supported by the Cryptographic Module.</td><td>The Cryptographic-Module - by requesting a signature generation service from a trust service provider - supportsXAdES-signatures according tothe actual COMMISSION IMPLEMENTING DECISION (EU) [2015/1506/EU] andthe requirements in [TR-ESOR-F], (A5.1-2);CAdES-signatures according tothe actual COMMISSION IMPLEMENTING DECISION (EU) [2015/1506/EU] andthe requirements in [TR-ESCOF-F], (A5.1-1);PAdES-signatures according tothe actual COMMISSION IMPLEMENTING DECISION (EU) [2015/1506/EU] andthe requirements in [TR-ECOR-F], (A5.1-3);ASiC-Container with AdES-signatures, time-stamps and Evidence Records according tothe actual COMMISSION IMPLEMENTING DECISION (EU) [2015/1506/EU] andthe requirements in [TR-ESOR-F], (A5.1-4).</td><td></td></tr><tr><td>3.</td><td>Check whether a secure communication channel, according to [BSIMindTLS] including [TR 03116], Part 4 and [TR 02102], between the Cryptographic-Module and the trust service provider is configured and activated.</td><td>A secure communication channel, according to [BSIMindTLS] including [TR 03116], Part 4 and [TR 02102], is set up and active.</td><td></td></tr></table>

<!-- page: 96 -->

<table><tr><td>Step</td><td>Test sequence of M.2-01</td><td>Expected Results</td><td>Observations</td></tr><tr><td>4.</td><td>Start logging the data traffic between the Cryptographic-Module and the trust service provider.</td><td>The data logging process has been started.</td><td></td></tr><tr><td>5.</td><td>Request a digital signature using the corresponding interface functions from a (qualified) trust service provider according to [eIDAS-VO].</td><td>The request of a digital signature is possible.</td><td></td></tr><tr><td>6.</td><td>Observe the output of the interface function.</td><td>A positive feedback will be received; no error message or error code. The digital signature shall be received.</td><td></td></tr><tr><td>7.</td><td>Check the digital signature whether it is a valid one using a common certified tool or product or a validation function of a (qualified) trust service provider.</td><td>The digital signature is a valid signature.</td><td></td></tr><tr><td>8.</td><td>Check that the generated digital signature fulfils one of the digital signature formats according to test step 2.</td><td>The digital signature format of the received generated digital signature fulfils one of the digital signature formats according to test step 2.</td><td></td></tr><tr><td>9.</td><td>Check the IT system documentation for the used protocol within the secure communication channel protocol between the Cryptographic-Module and the trust service provider.</td><td>The documentation states which protocol is used (e.g. HTTP, RPC, RMI, . . .).</td><td></td></tr><tr><td>10.</td><td>Check the documentation for this protocol whether technical confirmations of receipts are implemented.</td><td>The protocol implements such confirmations (e.g. TCP ACK, HTTP Return codes, . . .).</td><td></td></tr><tr><td>11.</td><td>Close the connection of the two components. Stop logging the data traffic.</td><td>The complete data exchange between the components has been intercepted and logged.</td><td></td></tr><tr><td>12.</td><td>Check the data traffic log file for unprotected document data.</td><td>No document data (in clear text) can be accessed.</td><td></td></tr></table>

<!-- page: 97 -->

<table><tr><td>Verdict of M.2-01</td></tr><tr><td></td></tr><tr><td></td></tr></table>

# 4.3.2 M.2-02 – Cryptographic algorithms shall be exchangeable

<table><tr><td>Identifier</td><td>M.2-02</td></tr><tr><td>Requirement</td><td>MD:A7.4-6M2:A3.2-1M3:A5.3-1OVR-7.14-01OVR-7.14-02OVR-7.15-03</td></tr><tr><td>Test Purpose</td><td>The algorithms and parameters of the Cryptographic-Module that are suitable for security shall be exchanged in a quick and uncomplicated manner.</td></tr><tr><td>Configuration</td><td>CONFIG_Common</td></tr><tr><td>Pre-test conditions</td><td>User has administrator rights on the system.User manual is present.Preservation Evidence Policy (PEP) of the TR-ESOR-Product Manufacturer, based on the BSI-[TR-ESOR-PEPT], is present and published.</td></tr></table>

<!-- page: 98 -->

<table><tr><td>Step</td><td>Test sequence of M.2-02</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check the user manual and Preservation Evidence Policy PEP, clause 7.7.4, whether a hash-algorithm and parameters can be changed in a quick and uncomplicated manner, before the preservation evidence cannot be used anymore to achieve the corresponding preservation goal.</td><td>The hash-algorithm and parameters can be changed in a quick and uncomplicated manner, before the preservation evidence cannot be used anymore to achieve the corresponding preservation goal.</td><td></td></tr><tr><td>2.</td><td>Check the user manual and Preservation Evidence Policy PEP, clause 7.7.4, whether a digital signature-or electronic time-stamp algorithm and parameters can be changed in a quick and uncomplicated manner, before the preservation evidence cannot be used anymore to achieve the corresponding preservation goal.</td><td>The digital signature-or time-stamp algorithm and parameters can be changed in a quick and uncomplicated manner, before the preservation evidence cannot be used anymore to achieve the corresponding preservation goal.</td><td></td></tr></table>

Verdict of M.2-02

<!-- page: 99 -->

# 4.3.3 M.2-03 – Crypto-Module should fulfil the requirements of TR-03112 as stated in [TR-ESOR-E]

<table><tr><td>Identifier</td><td>M.2-03</td></tr><tr><td>Requirement</td><td>MD:A7.4-7</td></tr><tr><td>Test Purpose</td><td>The interfaces of the Cryptographic-Module should fulfil the requirements of the BSI Technical Guideline TR-03112 (eCard-API-Framework) as stated in [TR-ESOR-E].</td></tr><tr><td>Configuration</td><td>CONFIG_Common</td></tr><tr><td>Pre-test conditions</td><td>User manual is present.</td></tr></table>

<table><tr><td>Step</td><td>Test sequence of M.2-03</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check, if at least the external interfaces of the Cryptographic-Module are implemented in software.</td><td>The external interfaces may be implemented in software (e.g. libraries, API).</td><td></td></tr><tr><td>2.</td><td>If step 1 passed:Check whether there is a conformity statement to TR-03112.</td><td>A conformity statement to TR-03112 exist.</td><td></td></tr></table>

<table><tr><td>Verdict of M.2-03</td></tr><tr><td></td></tr><tr><td></td></tr></table>

<!-- page: 100 -->

# 4.3.4 M.2-04 – Random number generators fulfil the BSI requirements

## Pre-supposition:

A product, which claims to comply the M.2 Crypto-Module specification of this TR and which intends to generate random numbers, has to pass the following test case.

<table><tr><td>Identifier</td><td>M.2-04</td></tr><tr><td>Requirement</td><td>M2:A4.1-2</td></tr><tr><td>Test Purpose</td><td>The random number generators used by the Cryptographic-Module fulfil the requirements set forth in the BSI Minimum Standard [BSIMindTLS] including the BSI Technical Guidelines [TR 03116] and [TR 02102] pursuant to [AIS 20] for pseudo random number generators or according to [AIS 31] for physical random number generators.</td></tr><tr><td>Configuration</td><td>CONFIG_Common</td></tr><tr><td>Pre-test conditions</td><td>User manual are present.The test dispenses if the pre-supposition is not valid.</td></tr></table>

<table><tr><td>Step</td><td>Test sequence of M.2-04</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check user manual and developer documents, whether the random number generators fulfil the requirements defined by set for the BSI Minimum Standard [BSIMindTLS] including the BSI Technical Guidelines [TR 03116] and [TR 02102] pursuant to [AIS20] for pseudo random number generators or according to [AIS 31] for physical random number generators.</td><td>The random number generators fulfil the defined requirements set.</td><td></td></tr></table>

<!-- page: 101 -->

<table><tr><td>Verdict of M.2-04</td></tr><tr><td></td></tr><tr><td></td></tr></table>

# 4.3.5 M.2-05 – Support of Hash functions $ ^{26} $

<table><tr><td>Identifier</td><td>M.2-05</td></tr><tr><td>Requirement</td><td>M2:A4.2-1, M2:A4.2-2, M2:A4.2-3, M2:A5.3-1OVR-6.5-04OVR-7.14-03</td></tr><tr><td>Test Purpose</td><td>The Cryptographic-Module shall have functions to calculate hash values for information packages. In doing so, the requirements for hash procedures shall be fulfilled.\( ^{27} \)</td></tr><tr><td>Configuration</td><td>CONFIG_ArchiSafe</td></tr><tr><td>Pre-test conditions</td><td>The list of hash algorithms and parameters recommended by [ETSI TS 119 312] and [SOG-IS] is accessible.User manual is present.Preservation Evidence Policy (PEP) of the TR-ESOR-Product Manufacturer, based on the BSI-[TR-ESOR-PEPT], is present and published.XAIP means “XAIP” or “LXAIP” or “ASiC-AIP” pursuant to [TR-ESOR-F].DXAIP means “DXAIP” or “DLXAIP” pursuant to [TR-ESOR-F].XAIP shall be supported, “LXAIP” and/or “ASiC-AIP” may be supported, if configured.</td></tr></table>

$ ^{26} $  Extended requirement, also included in [TR-ESOR-APP] for TR-ESOR V1.2.1 and V1.2.2.

27 Exclusively those hash algorithms and parameters recommended by [ETSI TS 119 312] and [SOG-IS] shall be used to form hash values. However, the Cryptographic-Module shall continue to support all hash algorithms previously used by the Cryptographic-Module in order to enable validation of hash values generated in the past according to [ALGCAT], [ETSI TS 119 312]/[SOG-IS] and [TR-ESOR-ERS], chapter 5.2.1.

<!-- page: 102 -->

<table><tr><td>Step</td><td>Test sequence of M.2-05</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check the user manual and Preservation Evidence Policy of the TR-ESOR-Manufacturer for the hash algorithms, which are used by the Cryptographic-Module. The Cryptographic-Module shall support at least two hash algorithms which have been assessed by [ETSI TS 119 312] and [SOG-IS] and the Minimum Standard [BSIMindTLS] including the BSI [TR 03116] and [TR 02102] as suitable for security and published.</td><td>The used hash algorithms are in the list of the recommended algorithms.</td><td></td></tr><tr><td>2.</td><td>Check the user manual and Preservation Evidence Policy of the TR-ESOR-Manufacturer whether the Cryptographic-Module continues to support all hash algorithms previously used pursuant [TR-ESOR-ERS], Chap. 5.2.1 in order to enable the validation of hash values computed in the past.</td><td>The used hash algorithms are in the list of the supported algorithms.</td><td></td></tr><tr><td>3.</td><td>Check the user manual and Preservation Evidence Policy of the TR-ESOR-Manufacturer for the supported hash algorithms.</td><td>The Cryptographic-Module supports all previously used hash algorithms.</td><td></td></tr><tr><td>4.</td><td>Transfer the BIN to the Cryptographic-Module using the interface function „Hash“.</td><td>The call of the function with this BIN as parameter is possible.</td><td></td></tr><tr><td>5.</td><td>Observe the output of the interface function “Hash”.</td><td>A positive feedback and a HashResponse-Element will be received.</td><td></td></tr><tr><td>6.</td><td>Check the Hash-Element in the HashResponse-Element whether the Hash-value is correct by using a certified tool or product, e.g. a certified eCard-Crypto-Module, for comparison of the Hash-value calculated on base of the BIN .</td><td>The received Hash-value was verified by comparison of the hash calculations with a certified Crypto-Module.</td><td></td></tr></table>

<!-- page: 103 -->

<table><tr><td>Step</td><td>Test sequence of M.2-05</td><td>Expected Results</td><td>Observations</td></tr><tr><td>7.</td><td>Conditional: If LXAIP is implemented: Transfer an instance of asic:DataObjectReference to the Cryptographic-Module using the interface function „Hash“.</td><td>The call of the function with this instance of asic:DataObjectReference as parameter is possible.</td><td></td></tr><tr><td>8.</td><td>Conditional: If LXAIP is implemented: Observe the output of the interface function “Hash”.</td><td>A positive feedback and a HashResponse-Element, containing the hash value computed on base of the referenced data will be received.</td><td></td></tr><tr><td>9.</td><td>Conditional: If ASiC-AIP is implemented, test steps from No. 1 to No. 6 are to be repeated for ASiC-AIP.</td><td>See expected results of the test cases from No. 1 to No. 6 for ASiC-AIP.</td><td></td></tr></table>

<table><tr><td>Verdict of M.2-05</td></tr><tr><td></td></tr><tr><td></td></tr></table>

<!-- page: 104 -->

# 4.3.6 M.2-06 – Crypto-Module supports canonicalisation for the validation of XML digital signatures

<table><tr><td>Identifier</td><td>M.2-06</td></tr><tr><td>Requirement</td><td>M2:A4.4-2M2:A4.4-4</td></tr><tr><td>Test Purpose</td><td>Support of canonicalisation procedures for the validation of XML digital signatures.The support of canonicalisation procedure C14N - Canonical XML Version 1.0 [C14N] - is supported at a minimum.Note: If the TOT does not support XML digital signatures the test case can be passed as fulfilled.</td></tr><tr><td>Configuration</td><td>CONFIG_ArchiSafe</td></tr><tr><td>Pre-test conditions</td><td>User manual is present.Security architecture design is present.A valid signed XMLobject, e.g. XAIP or BIN, is present.XAIP means XAIP” or “LXAIP” or “ASiC-AIP” pursuant to [TR-ESOR-F].XAIP shall be supported, “LXAIP” and/or “ASiC-AIP” may be supported, if configured.</td></tr></table>

<table><tr><td>Step</td><td>Test sequence of M.2-06</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check the user manual and security architecture design, whether the support of canonicalisation procedures at least for the validation of digital signatures of XML contents by the Cryptographic-Module is given.</td><td>The support of canonicalisation procedures for the validation of digital signatures of XML contents by the Cryptographic-Module is present.</td><td></td></tr><tr><td>2.</td><td>Check the developer documents for information about how the canonicalisation procedure was implemented.</td><td>The implementation of the canonicalisation procedure support C14N – Canonical XML Version 1.0 [C14N] at a minimum.</td><td></td></tr></table>

<!-- page: 105 -->

<table><tr><td>Step</td><td>Test sequence of M.2-06</td><td>Expected Results</td><td>Observations</td></tr><tr><td></td><td></td><td>C14N11 – Canonical XML Version 1.1 [C14N11], C14N20 – Canonical XML Version 2.0 [C14N20] and EC14N - Exclusive XML Canonicalization – should also be supported.</td><td></td></tr><tr><td>3.</td><td>If the pre-supposition of chapter 4.3.1 is fulfilled, send a request to a Trust Service Provider to generate a signed XML, e.g. a signed XAIP or BIN.</td><td>A positive feedback will be received; no error message or error code. The signed XAIP or BIN with a valid digital signature shall be received.</td><td></td></tr><tr><td>4.</td><td>Verify the digital signature of the XAIP / BIN.</td><td>The validation result should show a positive result. Digital signature is valid.</td><td></td></tr><tr><td>5.</td><td>Modify the signed XAIP/BIN in such a way so that it is not canonicalised (e.g. by entering empty lines and spaces between the XML tags).Do not modify or remove the digital signature.</td><td>---</td><td></td></tr><tr><td>6.</td><td>Verify the digital signature of the XAIP/BIN.</td><td>The validation result should show a positive result. The digital signature is valid.</td><td></td></tr><tr><td>7.</td><td>Conditional: If LXAIP is implemented, test steps from No. 1 to No. 5 are to be repeated for LXAIP.</td><td>See expected results of the test cases from No. 1 to No. 5 for LXAIP.</td><td></td></tr><tr><td>8.</td><td>Conditional: If ASiC-AIP is implemented, test steps from No. 1 to No. 5 are to be repeated for ASiC-AIP.</td><td>See expected results of the test cases from No. 1 to No. 5 for ASiC-AIP.</td><td></td></tr></table>

Verdict of M.2-06

<!-- page: 106 -->

# 4.3.7 M.2-07 – Canonicalisation procedures do not change the content data

<table><tr><td>Identifier</td><td>M.2-07</td></tr><tr><td>Requirement</td><td>M2:A4.4-3</td></tr><tr><td>Test Purpose</td><td>The implemented canonicalisation procedures shall not change the content data.Note: if the TOT does not support “Verify” or “ValidateEvidence” functions with XML data as parameters the test case can be passed as fulfilled.</td></tr><tr><td>Configuration</td><td>CONFIG_ArchiSafe</td></tr><tr><td>Pre-test conditions</td><td>XML-data with empty tags, additional white spaces, wrong order of XML-tags and digital signature is present, e.g. from test case M.2-09.XML_data means “XAIP” or “LXAIP” pursuant to [TR-ESOR-F].XAIP shall be supported, “LXAIP” may be supported, if configured.Either the TR-S.4 interface or the TS119512 interface TR-S.512 in the profiling of [TR-ESOR-TRANS] shall be configured.</td></tr></table>

<!-- page: 107 -->

<table><tr><td>Step</td><td>Test sequence of M.2-07</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Using either the interface function “Verify” or “ValidateEvidence” send XML-data to the Cryptographic-Module.</td><td>The sending of the XML-data is possible.</td><td></td></tr><tr><td>2.</td><td>Observe the output of the “VerifyResponse” or “ValidateEvidenceResponse”.</td><td>A positive feedback will be received; no error message or error code.</td><td></td></tr><tr><td>3.</td><td>Check the field „responseData“.</td><td>The field „responseData“ containsno XML-data but only the results of the validation ORXML-data and the results of the validation</td><td></td></tr><tr><td>4.</td><td>If XML-data are returned, compare the received XML-data with original XML data.</td><td>The contents of both XML-files are equal (unmodified) or the XML-data is modified (assumed: canonicalised).</td><td></td></tr><tr><td>5.</td><td>Check the result of canonicalisation whether the unmodified and the modified XML-data is equal related to the content and mappable for XML syntax and XSD used.</td><td>The canonicalisation is correct.</td><td></td></tr><tr><td>6.</td><td>Conditional: If LXAIP is implemented, test steps from No. 1 to No. 5 are to be repeated for LXAIP.</td><td>See expected results of the test cases from No. 1 to No. 5 for LXAIP.</td><td></td></tr></table>

# Verdict of M.2-07

## 4.3.8 M.2-08 – Reliable validation of digital signatures by itself or by a Trust Service Provider

<!-- page: 108 -->

<table><tr><td>Identifier</td><td>M.2-08</td></tr><tr><td>Requirement</td><td>M2:A5.1-8, M2:A5.1-9, M2:A5.1-11, M2:A5.1-13M2:A3.4-2, M2:A3.4-3</td></tr><tr><td>Test Purpose</td><td>The Cryptographic Module that conforms to this Guideline shall provide functionsfor the reliable validation of digital advanced and qualified signaturesby itself orby requesting the validation of digital signatures from a Trust Service Provider according to [eIDAS-VO], Article 3(19) or 3(20). The digital signature validation function of the Cryptographic Module shall support by itself or by the aid of a Trust Service Provider at least the following signature formatsfor XAdES-signatures according tothe actual COMMISSION IMPLEMENTING DECISION (EU) [2015/1506/EU] andthe requirements in [TR-ESOR-F], (A5.1-2);for CAdES-signatures according tothe actual COMMISSION IMPLEMENTING DECISION (EU) [2015/1506/EU] andthe requirements in [TR- ESOR-F], (A5.1-1);for PAdES-signatures according tothe actual COMMISSION IMPLEMENTING DECISION (EU) [2015/1506/EU] andthe requirements in [TR-ESOR-F], (A5.1-3);if supported, for ASiC-Container with AdES-signatures, time-stamps and Evidence Records according tothe actual COMMISSION IMPLEMENTING DECISION (EU) [2015/1506/EU] andthe requirements in [TR-ESOR-F],(A5.1-4).</td></tr><tr><td>Configuration</td><td>CONFIG_ArchiSafe</td></tr><tr><td>Pre-test conditions</td><td>User manual is present.Preservation Evidence Policy (PEP) of the TR-ESOR-Product Manufacturer, based on the BSI-[TR-ESOR-PEPT] is present and published.If the Crypto-Module requests the validation of digital signatures from a Trust Service Provider instead of doing it by itself, install an access to a Trust Service Provider.XAIP shall be supported, “LXAIP” and/or “ASiC-AIP” may be supported, if configured.Either the TR-S.4 interface or the TS119512 interface TR-S.512 in the profiling of [TR-ESOR-TRANS] shall be configured.</td></tr></table>

<!-- page: 109 -->

<table><tr><td>Step</td><td>Test sequence of M.2-08</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check the user manual and Preservation Evidence Policy (PEP), if the Cryptographic Module provides a function for the reliable validation of digital signatures by itself or if it requests the validation of a digital signature from a Trust Service Provider according to [eIDAS-VO], Article 3(19) or 3(20).</td><td>The Cryptographic Module provides such a function.</td><td></td></tr><tr><td>2.</td><td>Check the user manual and Preservation Evidence Policy (PEP), for information about which digital signature formats are supported by the Cryptographic Module.</td><td>The Cryptographic Module by itself or by requesting a validation service from a Trust Service Provider supports at least the following digital signature formats:• XAdES-signatures according to○ the actual COMMISSION IMPLEMENTING DECISION (EU) [2015/1506/EU] and○ the requirements in [TR-ESOR-F], (A5.1-2);• CAdES-signatures according to○ the actual COMMISSION IMPLEMENTING DECISION (EU) [2015/1506/EU] and○ the requirements in [TRAN-SOR-F], (A5.1-1);• PAdES-signatures according to○ the actual COMMISSION IMPLEMENTING DECISION (EU) [2015/1506/EU] and○ the requirements in [TR-ESOR-F], (A5.1-3);• and conditional: ASiC-Container with AdES-signatures, time-stamps and Evidence Records according to○ the actual COMMISSION IMPLEMENTING DECISION (EU) [2015/1506/EU] and○ the requirements in [TR-ESOR-], (A5.1-4).</td><td></td></tr></table>

<!-- page: 110 -->

<table><tr><td>Step</td><td>Test sequence of M.2-08</td><td>Expected Results</td><td>Observations</td></tr><tr><td>3.</td><td>If the Crypto-Module requests the validation of digital signatures from a Trust Service Provider instead of doing it by itself, check whether a secure communication channel between the Cryptographic Module and the Trust Service Provider according to the BSI Minimum Standard [BSIMindTLS] including the [TR 03116], Part 4 and [TR 02102], is configured and activated.</td><td>A secure communication channel according to [BSIMindTLS] including the BSI [TR 03116], Part 4 and [TR 02102], is set up and active.</td><td></td></tr><tr><td>4.</td><td>If the Crypto-Module requests the validation of digital signatures from a Trust Service Provider instead of doing it by itself, start logging the data traffic between the Cryptographic Module and the Trust Service Provider.</td><td>The data logging process has been started.</td><td></td></tr><tr><td>5.</td><td>Use either the “Verify” - or “ValidateEvidence”- function to verify XML signatures according to [2015/1506/EU] and [TR-ESOR-F], A5.1-2, [TR-ESOR-M.2], A5.1-8.</td><td>Validation of these XML signatures are supported by that function.</td><td></td></tr><tr><td>6.</td><td>Compare signature validation results of the Cryptographic module with results of a common certified tool or product.Alternatively: the Crypto-Module is certified according to BSI [TR-03112]. Then, this test step is not required.</td><td>The signature validations offer identical resultsORthe product is certified according to BSI TR-03112.</td><td></td></tr><tr><td>7.</td><td>Use either the “Verify” or “ValidateEvidence”-function to verify CMS signatures according to [RFC3275], [2015/1506/EU] and [TR-ESOR-F], A5.1-1, [TR-ESOR-M.2], A5.1-8.</td><td>Validation of these CMS signatures are supported by that function.</td><td></td></tr></table>

<!-- page: 111 -->

<table><tr><td>Step</td><td>Test sequence of M.2-08</td><td>Expected Results</td><td>Observations</td></tr><tr><td>8.</td><td>Compare signature validation results of the Cryptographic module with results of a common certified tool or product.Alternatively: the Crypto-Module is certified according to BSI TR-03112. Then, this test step is not required.</td><td>The signature validations offer identical resultsORthe product is certified according to BSI TR-03112.</td><td></td></tr><tr><td>9.</td><td>Use either the &quot;Verify&quot; - or &quot;ValidateEvidence&quot;- function to verify PAdES signatures according to [RFC3275], [2015/1506/EU] and [TR-ESOR-F], A5.1-3, [TR-ESOR-M.2], A5.1-8.</td><td>Validation of these PAdES signatures are supported by that function.</td><td></td></tr><tr><td>10.</td><td>Compare signature validation results of the Cryptographic module with results of a common certified tool or product.Alternatively: the Crypto-Module is certified according to BSI TR-03112. Then, this test step is not required.</td><td>The signature validations offer identical resultsORthe product is certified according to BSI [TR-03112].</td><td></td></tr><tr><td>11.</td><td>Use either the “Verify” - or “ValidateEvidence”- function to verify ASIC Container according to [RFC3275], [2015/1506/EU] and [TR-ESOR-F], A5.1-4, [TR-ESOR-M.2], A5.1-8.</td><td>Validation of these ASiC containers are supported by that function.</td><td></td></tr><tr><td>12.</td><td>Compare signature validation results of the Cryptographic module with results of a common certified tool or product.Alternatively: the Crypto-Module is certified according to BSI TR-03112. Then, this test step is not required.</td><td>The signature validations offer identical resultsORthe product is certified according to BSI [TR-03112].</td><td></td></tr></table>

<!-- page: 112 -->

<table><tr><td>Step</td><td>Test sequence of M.2-08</td><td>Expected Results</td><td>Observations</td></tr><tr><td>13.</td><td>If the Crypto-Module requests the validation of digital signatures from a Trust Service Provider instead of doing it by itself, check the IT system documentation for the used protocol within the secure communication channel protocol between the Cryptographic Module and the Trust Service Provider.</td><td>The documentation states which protocol is used (e.g. HTTP, RPC, RMI, ...).</td><td></td></tr><tr><td>14.</td><td>If the Crypto-Module requests the validation of digital signatures from a Trust Service Provider instead of doing it by itself, check the documentation for this protocol whether technical confirmations of receipts are implemented.</td><td>The protocol implements such confirmations (e.g. TCP ACK, HTTP Return codes, ...).</td><td></td></tr><tr><td>15.</td><td>If the Crypto-Module requests the validation of digital signatures from a Trust Service Provider instead of doing it by itself, dose the connection of the two components. Stop logging the data traffic.</td><td>The complete data exchange between the components has been intercepted and logged.</td><td></td></tr><tr><td>16.</td><td>If the Crypto-Module requests the validation of digital signatures from a Trust Service Provider instead of doing it by itself, check the data traffic log file for unprotected document data.</td><td>No document data can be accessed.</td><td></td></tr></table>

Verdict of M.2-08

<!-- page: 113 -->

# 4.3.8 M.2-09 – Crypto-Module shall have function to validate certificate chains or trust anchor by itself or by a Trust Service Provider

<table><tr><td>Identifier</td><td>M.2-09</td></tr><tr><td>Requirement</td><td>MD:A4.3-2, MD:A5.1-5, MD: A7.4-4M2:A5.1-8, M2:A5.1-10, M2:A5.1-14, M2:A5.1-19M2:A3.4-2, M2:A3.4-3OVR-9.3-01,OVR-9.3-02</td></tr><tr><td>Test Purpose</td><td>The Cryptographic-Module shall have a function to validate certificate chains or trust anchor\( ^{28} \) by itself or by using a Trust Service Provider according to [eIDAS-VO], Article 3(19) or 3(20), in order to verify the integrity of archived certificate chains and archived packages (see [RFC5280], Section 6 and [TR-ESOR-M.3]). The list of trusted certificates can be configurable.</td></tr><tr><td>Configuration</td><td>CONFIG_ArchiSafe</td></tr><tr><td>Pre-test conditions</td><td>User manual is present.Preservation Evidence Policy (PEP) of the TR-ESOR-Product Manufacturer, based on the BSI-[TR-ESOR-PEPT] is present and publishedIf the Crypto-Module requests the validation of certificates from a Trust Service Provider instead of doing it by itself,The Trust Service Provider shall be listed in the trust list according to [TR-ESOR-M.2], chapter 33 and has the status “granted”.The TOT shall install an access to a Trust Service ProviderXAIP means XAIP” or “LXAIP” or “ASiC-AIP” pursuant to [TR-ESOR-F].DXAIP means “DXAIP” or “DLXAIP” pursuant to [TR-ESOR-F].XAIP shall be supported, “LXAIP” and/or “ASiC-AIP” may be supported, if configured.Either the TR-S.4 interface or the TS119512 interface TR-S.512 in the profiling of [TR-ESOR-TRANS] shall be configured.</td></tr></table>

$ ^{28} $  According to the preservation evidence policy (PEP) $ ^{28} $  derived from [TR-ESOR-PEPT] of the TR-ESOR-Product Manufacturer or respectively of the preservation service.

<!-- page: 114 -->

<table><tr><td>Step</td><td>Test sequence of M.2-09</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>A Trust Service Provider signs the XAIP_OK orDXAIP_OK or BIN archival information package using a valid and not expired certificate issued by a Trust Center.</td><td>The signed XAIP_OK / DXAIP_OK / BIN was created successfully.</td><td></td></tr><tr><td>2.</td><td>Conditional: If the Crypto-Module requests the validation of certificates from a Trust Service Provider instead of doing it by itself, check whether a secure communication channel between the Cryptographic-Module and the Trust Service Provider, e.g. according to [BSIMindTLS] including [TR 03116], Part 4 and [TR 02102], is configured and activated.</td><td>A secure communication channel, . according to [BSIMindTLS] including [TR 03116], Part 4 and [TR 02102], is set up and active.</td><td></td></tr><tr><td>3.</td><td>Conditional: If the Crypto-Module requests the validation of certificates from a Trust Service Provider instead of doing it by itself, start logging the data traffic between the Cryptographic-Module and the Trust Service Provider.</td><td>The data logging process has been started.</td><td></td></tr><tr><td>4.</td><td>Transfer the signed XAIP_OK or DXAIP_OK or BIN to the Crypto-Module or TOT using the interface function „Verify“ or “ValidateEvidence”.</td><td>The call of the function with this XAIP / DXAIP_OK / BIN as parameter is possible.</td><td></td></tr><tr><td>5.</td><td>Observe the output “VerifyResponse” or “ValidateEvidenceResponse”.</td><td>A positive feedback will be received; the digital signature has been verified.</td><td></td></tr><tr><td>6.</td><td>Check the validation results whether the certificate used for the digital signature of the XAIP / DXAIP_OK / BIN was verified.</td><td>The certificate used for the digital signature was verified. The validation results are included.</td><td></td></tr></table>

<!-- page: 115 -->

<table><tr><td>Step</td><td>Test sequence of M.2-09</td><td>Expected Results</td><td>Observations</td></tr><tr><td>7.</td><td>Check the validation results whether the CA certificate used for the digital signature of the certificate was verified.</td><td>The CA certificate was verified. The validation results are included.There shall be an indication that this certificate is a trustworthy root CA certificate or trust anchor according to the preservation evidence policy (PEP)\( ^{29} \) derived from [TR-ESOR-PEPT] of the TR-ESOR-Product Manufacturer or respectively of the preservation service.</td><td></td></tr><tr><td>8.</td><td>Conditional: If the Crypto-Module requests the validation of certificates from a Trust Service Provider instead of doing it by itself, check the IT system documentation for the used protocol within the secure communication channel protocol between the Cryptographic-Module and the Trust Service Provider.</td><td>The documentation states which protocol is used (e.g. HTTP, RPC, RMI, etc.).</td><td></td></tr><tr><td>9.</td><td>Conditional: If the Crypto-Module requests the validation of certificates from a Trust Service Provider instead of doing it by itself, check the documentation for this protocol whether technical confirmations of receipts are implemented.</td><td>The protocol implements such confirmations (e.g. TCP ACK, HTTP Return codes, etc.).</td><td></td></tr><tr><td>10.</td><td>Conditional: If the Crypto-Module requests the validation of certificates from a Trust Service Provider instead of doing it by itself, close the connection of the two components. Stop logging the data traffic.</td><td>The complete data exchange between the components has been intercepted and logged.</td><td></td></tr><tr><td>11.</td><td>Conditional: If the Crypto-Module requests the validation of certificates from a Trust Service Provider</td><td>No document data can be accessed.</td><td></td></tr></table>

$ ^{29} $  Siehe [TR-ESOR-PEPT], clause 7.7.2, Validation

<!-- page: 116 -->

<table><tr><td>Step</td><td>Test sequence of M.2-09</td><td>Expected Results</td><td>Observations</td></tr><tr><td></td><td>instead of doing it by itself, check the data traffic log file for unprotected document data.</td><td></td><td></td></tr><tr><td>12.</td><td>Check the user manual and Preservation Evidence Policy (PEP), if the list of trusted certificates may be configured.</td><td>The list of trusted certificates may be configured.</td><td></td></tr><tr><td>13.</td><td>Perform a test with a configured list of trusted certificates</td><td>The Cryptographic-Module can check a configured list of trusted certificates.</td><td></td></tr><tr><td>14.</td><td>In case of a qualified certificate according to [eIDAS-VO], Article 3(15), check, whether the qualified certificate used for signature or seal full-fills the requirements of [eIDAS-VO], Annex I or III.</td><td>The certificate full-fills the requirements of [eIDAS-VO], Annex I or III.</td><td></td></tr><tr><td>15.</td><td>Conditional: If LXAIP is implemented, test steps from No. 1 to No. 14 are to be repeated for LXAIP.</td><td>See expected results of the test cases from No. 1 to No. 14 for LXAIP.</td><td></td></tr><tr><td>16.</td><td>Conditional: If ASiC-AIP is implemented, test steps from No. 1 to No. 14 are to be repeated for ASiC-AIP.</td><td>See expected results of the test cases from No. 1 to No. 14 for ASiC-AIP.</td><td></td></tr></table>

Verdict of M.2-09

<!-- page: 117 -->

# 4.3.9 M.2-10 – Validation of digital signatures and evidence records yields standardised and comprehensive Verification Report

<table><tr><td>Identifier</td><td>M.2-10</td></tr><tr><td>Requirement</td><td>MD:A5.1-5, MD:A5.1-10MD: A7.4-4M2:A5.1-10, M2:A5.1-11, M2:A5.1-12, M2:A5.2-1OVR-6.2-06OVR-9.3-01, OVR-9.3-02PRP-8.1-08</td></tr><tr><td>Test Purpose</td><td>The Cryptographic Module is able to validate digital (advanced and qualified) signatures and evidence records generating digital signature validation results in standardised formats by itself or by requesting a (qualified) Trust Service Provider with the status “granted”.The Cryptographic Module shall be able to return digital signature and evidence record validation results, including related certificate information and further supplemental evidence data including e.g. signatures, seals, time-stamps, CRLs, OCSP-Responses etc.The Cryptographic Module shall offer a function that is able to validate user certificates for digital signatures. The validation shall be complete up to a trustworthy root certificate or trust anchor according to the preservation evidence policy (PEP)\( ^{30} \) derived from [TR-ESOR-PEPT] of the TR-ESOR-Product Manufacturer or respectively of the preservation service.</td></tr><tr><td>Configuration</td><td>CONFIG_ArchiSafe</td></tr><tr><td>Pre-test conditions</td><td>User manual is present.Either the TR-S.4 interface or the TS119512 interface TR-S.512 in the profiling of [TR-ESOR-TRANS] shall be configured.Preservation Evidence Policy (PEP) of the TR-ESOR-Product Manufacturer, based on the BSI-[TR-ESOR-PEPT] is present and published.</td></tr></table>

$ ^{30} $  Siehe [TR-ESOR-PEPT], clause 7.7.2, Validation

<!-- page: 118 -->

<table><tr><td>Step</td><td>Test sequence of M.2-10</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check the user manual and the PEP of the TR-ESOR-Product Manufacturer, whether the cryptographic module has a function that is able to demonstrably verify the presence and validity status of user certificates for digital advanced and qualified signatures and time-stamps at the time of signature creation by itself or by requesting a (qualified) trust validation service provider with the status “granted”.</td><td>The cryptographic module provides such a function.</td><td></td></tr><tr><td>2.</td><td>Transfer the archival information package XAIP_OK_SIG and / or BIN\( ^{31} \) to the TOT using either the interface function “Verify” or “ValidateEvidence” pursuant to TR-S.4 or TR-S.512.</td><td>The call of the function with this signed object as parameter is possible.</td><td></td></tr><tr><td>3.</td><td>Observe the output “VerifyResponse” or “ValidateEvidenceResponse”.</td><td>A positive feedback will be received; no error message or error code.</td><td></td></tr><tr><td>4.</td><td>Check, whether validation information is missing. The complete validation information of the digital signature, the certificate and all certificates back to a trustworthy root CA or trust anchor according to the preservation evidence policy (PEP) derived from [TR-ESOR-PEPT] of the TR-ESOR-Product Manufacturer or respectively of the preservation service shall be present.</td><td>All the digital signature validation results, including related certificate information, are returned without changes to the module making the request.</td><td></td></tr></table>

$ ^{31} $  See clause 2, Notice 4.

<!-- page: 119 -->

<table><tr><td>Step</td><td>Test sequence of M.2-10</td><td>Expected Results</td><td>Observations</td></tr><tr><td>5.</td><td>Check the format for the validation results. Check the user guidance to determine the format used.</td><td>The results are documented in a standardized format. If supported and requested pursuant to [TR-ESOR-E], clause 3.7.1, the “VerificationReport” of the [OASIS-VR] or [TR-ESOR-VR] is used.</td><td></td></tr><tr><td>6.</td><td>Transfer the archival information package XAIP_OK_SIG and / or BIN (see clause 2, Notice 4) to the TOT using either the interface function “Verify” or “ValidateEvidence” and, if supported, asking for a ReturnVerificationReport pursuant to TR-S.4 or TR-S.512.</td><td>The call of the function with this signed object as parameter is possible.</td><td></td></tr><tr><td>7.</td><td>Observe the output “VerifyResponse” or “ValidateEvidenceResponse”.</td><td>A positive feedback will be received; no error message or error code.</td><td></td></tr><tr><td>8.</td><td>Check, whether validation information is missing. The complete validation information of the digital signature, the certificate and all certificates back to a trustworthy root CA or trust anchor according to the preservation evidence policy (PEP) derived from [TR-ESOR-PEPT] of the TR-ESOR-Product Manufacturer or respectively of the preservation service shall be present.</td><td>All the digital signature validation results, including related certificate information, are returned without changes to the module making the request. If supported, a ReturnVerificationReport-element according [OASIS VR], [eCard-2] and [TR-ESOR-VR] is returned.</td><td></td></tr><tr><td>9.</td><td>Check the format for the validation results. Check the user guidance to determine the format used.</td><td>The results are documented in a standardized format, e.g. of a “VerificationReport” of the eCard-API-Framework ([OASIS VR], [eCard-2] and [TR-ESOR-VR]).</td><td></td></tr><tr><td>10.</td><td>Transfer the archival information package XAIP_OK_SIG and / or BIN (see clause 2, Notice 4) together with at least one evidence record to the TOT using either the interface function “Verify” or</td><td>The call of the function with this signed object as parameter is possible.</td><td></td></tr></table>

<!-- page: 120 -->

<table><tr><td>Step</td><td>Test sequence of M.2-10</td><td>Expected Results</td><td>Observations</td></tr><tr><td></td><td>“ValidateEvidence” and, if supported, asking for a ReturnVerificationReport pursuant to TR-S.4 or TR-S.512.</td><td></td><td></td></tr><tr><td>11.</td><td>Observe the output “VerifyResponse” or “ValidateEvidenceResponse”.</td><td>A positive feedback will be received; no error message or error code.</td><td></td></tr><tr><td>12.</td><td>Check, whether validation information is missing. The complete validation information of the digital signature, the certificate and all certificates back to a trustworthy root CA or trust anchor according to the preservation evidence policy (PEP) derived from [TR-ESOR-PEPT] of the TR-ESOR-Product Manufacturer or respectively of the preservation service shall be present.</td><td>All the digital signature validation results, including related certificate information, and evidence record validation results are returned without changes to the module making the request. If supported, at least one ReturnVerificationReport-element according [OASIS VR], [eCard-2] and [TR-ESOR-VR] is returned.</td><td></td></tr><tr><td>13.</td><td>Check the format for the validation results. Check the user guidance to determine the format used.</td><td>The results are documented in a standardized format, e.g. of a “VerificationReport” of the eCard-API-Framework ([OASIS VR], [eCard-2] and [TR-ESOR-VR]).</td><td></td></tr></table>

<table><tr><td>Verdict of M.2-10</td></tr><tr><td></td></tr><tr><td></td></tr></table>

<!-- page: 121 -->

# 4.3.10 M.2-11 – Suitable cryptographic algorithms should be defined by User Manual and the Preservation Evidence Policy (PEP) of the TR-ESOR-Product Manufacturer, based on the BSI-[TR-ESOR-PEPT]$^{32}$

<table><tr><td>Identifier</td><td>M.2-11</td></tr><tr><td>Requirement</td><td>M3:A5.3-2</td></tr><tr><td>Test Purpose</td><td>Check whether the validity periods of hash and digital signature algorithms are stored and managed in the form of a Preservation Evidence Policy file.</td></tr><tr><td>Configuration</td><td>CONFIG_Common</td></tr><tr><td>Pre-test conditions</td><td>User manual is present.Preservation Evidence Policy (PEP) of the TR-ESOR-Product Manufacturer, based on the BSI- [TR-ESOR-PEPT], is present and published.</td></tr></table>

<table><tr><td>Step</td><td>Test sequence of M.2-11</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check the user manual and the Preservation Evidence Policy, how the validity periods of hash and digital signature algorithms are stored and managed.</td><td>The validity periods of hash and digital signature algorithms should be stored and managed in the form of a policy file.</td><td></td></tr></table>

<table><tr><td>Verdict of M.2-11</td></tr><tr><td></td></tr><tr><td></td></tr></table>

$ ^{32} $  Extended requirement, also included in [TR-ESOR-APP] for TR-ESOR V1.2.1 and V1.2.2.

<!-- page: 122 -->

# 4.3.11 M.2-12 - Protect its own security

<table><tr><td>Identifier</td><td>M.2-12</td></tr><tr><td>Requirement</td><td>M2:A6.2-2</td></tr><tr><td>Test Purpose</td><td>Check whether the Cryptographic-Module includes a function to verify its own integrity as internal defence against manipulation.</td></tr><tr><td>Configuration</td><td>CONFIG_Common</td></tr><tr><td>Pre-test conditions</td><td>Developer documents are present.Design documents are present.</td></tr></table>

<table><tr><td>Step</td><td>Test sequence of M.2-12</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check the middleware documentation for a description of the design of the Cryptographic-Module module.</td><td>The Cryptographic-Module module is designed as an independent module or is at least functionally separated from other parts of the product pursuant to [TR-ESOR-M.2], clause 3.1.</td><td></td></tr><tr><td>2.</td><td>Check the vendor documentation for information whether the Cryptographic-Module includes a function to verify its own integrity.</td><td>The Cryptographic-Module includes a function to verify its own integrity.</td><td></td></tr></table>

<table><tr><td>Verdict of M.2-12</td></tr><tr><td></td></tr><tr><td></td></tr></table>

<!-- page: 123 -->

# 4.3.12 M.2-13 – Recording security functions

<table><tr><td>Identifier</td><td>M.2-13</td></tr><tr><td>Requirement</td><td>M2:A6.2-3OVR-7.10-02PRP-8.1-06</td></tr><tr><td>Test Purpose</td><td>Check whether the Cryptographic-Module has functions to record all security functions in a meaningful and traceable manner.</td></tr><tr><td>Configuration</td><td>CONFIG_Common</td></tr><tr><td>Pre-test conditions</td><td>Developer documents are present.Design documents are present.</td></tr></table>

<table><tr><td>Step</td><td>Test sequence of M.2-13</td><td>Expected Results</td><td>Observations</td></tr><tr><td>3.</td><td>Check the vendor documentation for information whether the Cryptographic-Module includes a function to record all security functions in a meaningful and traceable manner.</td><td>The Cryptographic-Module includes a function which records the administration and the exchange of software or keys in a meaningful and traceable manner.</td><td></td></tr><tr><td>4.</td><td>Check the log files (records) of the Cryptographic-Module.</td><td>The log files record the execution of the security functions in a meaningful and traceable manner.</td><td></td></tr></table>

## Verdict of M.2-13

<!-- page: 124 -->

# 4.3.13 M.2-14 – Responsivity to unauthorized access

<table><tr><td>Identifier</td><td>M.2-14</td></tr><tr><td>Requirement</td><td>M2:A6.2-4M2:A3.4-3PRP-8.1-01PRP-8.1-03</td></tr><tr><td>Test Purpose</td><td>Check whether the Cryptographic-Module is capable of cancelling the execution of a function with a meaningful and comprehensible error message in the event of unauthorised access in the module&#x27;s security functions.</td></tr><tr><td>Configuration</td><td>CONFIG_Common</td></tr><tr><td>Pre-test conditions</td><td>Developer documents are present.User manual is present.</td></tr></table>

<!-- page: 125 -->

<table><tr><td>Step</td><td>Test sequence of M.2-14</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check the vendor documentation for information whether the Cryptographic-Module is capable of cancelling the execution of a function.</td><td>The Cryptographic-Module is capable of cancelling the execution of functions.</td><td></td></tr><tr><td>2.</td><td>Check the vendor documentation for information if the capability of cancelling the execution of a function produces a meaningful and comprehensible error message in the event of unauthorised access in the module&#x27;s security functions.</td><td>The cancellation of the execution of a function produces a meaningful and comprehensible error message in the event of unauthorised access in the module&#x27;s security functions.</td><td></td></tr><tr><td>3.</td><td>Check the error messages produced during test case A-03 due to unauthorized access.Are these error messages meaningful and comprehensible?</td><td>All these error messages are meaningful and comprehensible.</td><td></td></tr></table>

<table><tr><td>Verdict of M.2-14</td></tr><tr><td></td></tr><tr><td></td></tr></table>

<!-- page: 126 -->

# 4.3.15 M.2-15 – Configuration of cryptographic functions

<table><tr><td>Identifier</td><td>M.2-15</td></tr><tr><td>Requirement</td><td>M2:A6.3-1, M2:A6.3-2, M2:A6.3-3OVR-6.5-04OVR-7.14-01, OVR-7.14-03OVR-7.15-01, OVR-7.15-03</td></tr><tr><td>Test Purpose</td><td>Check whether the Cryptographic-Module has a central function to configure cryptographic functions.Check whether the configuration is managed by a configuration file and whether this file complies with [RFC5698].</td></tr><tr><td>Configuration</td><td>CONFIG_Common</td></tr><tr><td>Pre-test conditions</td><td>User manual is present.Product design documents are present.</td></tr></table>

<table><tr><td>Step</td><td>Test sequence of M.2-15</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check the vendor documentation and assess the Crypto-Module to identify how the Cryptographic-Module realises the configuration of cryptographic functions, especially the algorithms and parameters used for operation.</td><td>The Cryptographic-Module has a central function to configure cryptographic functions, preferably in a configuration file.orthe Crypto-Module just supports those algorithms and parameters assessed as suitable for [eIDAS-VO] with [EN 119 312] (hard-wired) and the Crypto-Modules needs to be updated in order to change that.</td><td></td></tr><tr><td>2.</td><td>If a configuration file is used, check whether this files complies with [DSSC].</td><td>The [DSSC] format is used.</td><td></td></tr></table>

<!-- page: 127 -->

<table><tr><td>Verdict of M.2-15</td></tr><tr><td></td></tr><tr><td></td></tr></table>

4.3.16 M.2-16 – Validation of certificates based on a standardized protocol

<table><tr><td>Identifier</td><td>M.2-16</td></tr><tr><td>Requirement</td><td>M2:A5.1-16OVR-6.2-06OVR-9.3-01OVR-9.3-02</td></tr><tr><td>Test Purpose</td><td>The validation of the validity of the certificate shall occur based on a standardized protocol. (see A5.1-16 in M.2)</td></tr><tr><td>Configuration</td><td>CONFIG_Common</td></tr><tr><td>Pre-test conditions</td><td>User manual is present.Developer documents are present.</td></tr></table>

<!-- page: 128 -->

<table><tr><td>Step</td><td>Test sequence of M.2-16</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check the user manual and developer documents for information about which protocols for the validation of the validity of certificates are supported.</td><td>The list of supported protocols for the validation of the validity of the certificate is given.OCSP is supported.</td><td></td></tr><tr><td>2.</td><td>Check each other supported validation protocol, if it is standardized.</td><td>All other supported protocols for the validation of the validity of the certificate are standardized.</td><td></td></tr></table>

Verdict of M.2-16

<!-- page: 129 -->

# 4.3.17 M.2-17 – Crypto-Module shall be able to request qualified Electronic Time-Stamps from a qualified Trust Service Provider

<table><tr><td>Identifier</td><td>M.2-17</td></tr><tr><td>Requirement</td><td>M2:A3.4-1M2:A5.4-1OVR-A-03</td></tr><tr><td>Test Purpose</td><td>The Cryptographic-Module has a function to request a qualified electronic time-stamp according to [eIDAS-VO], Article 42 from a qualified Trust Service Provider.</td></tr><tr><td>Configuration</td><td>CONFIG_Common</td></tr><tr><td>Pre-test conditions</td><td>User manual is present.The Cryptographic-Module is configured to request an electronic time-stamp by a qualified Trust Service Provider.</td></tr></table>

<!-- page: 130 -->

<table><tr><td>Step</td><td>Test sequence of M.2-17</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check the user manual whether the Cryptographic-Module has a function to request a qualified electronic time-stamp.</td><td>The Cryptographic-Module has a function to request a qualified electronic time-stamp.</td><td></td></tr><tr><td>2.</td><td>Check whether a secure communication channel between the Cryptographic-Module and the Trust Service Provider is configured and activated.</td><td>A secure communication channel is set up and active.</td><td></td></tr><tr><td>3.</td><td>Start logging the data traffic between the Cryptographic-Module and the Trust Service Provider.</td><td>The data logging process has been started.</td><td></td></tr><tr><td>4.</td><td>Request a qualified electronic time-stamp using the corresponding interface function from a qualified Trust Service Provider according to [eIDAS-VO], Article 42c.</td><td>The request of the qualified electronic time-stamp is possible.</td><td></td></tr><tr><td>5.</td><td>Observe the output of the interface function.</td><td>A positive feedback will be received; no error message or error code. The electronic time-stamp shall be received.</td><td></td></tr><tr><td>6.</td><td>Check the electronic time-stamp whether it is a qualified one.</td><td>The electronic time-stamp is a qualified electronic time-stamp.</td><td></td></tr><tr><td>7.</td><td>Check whether the Trust Service Provider is listed in the trust list of the European Commission according to [eIDAS-VO, Article 22 (4)] for providing qualified electronic time-stamps with the status “granted”.</td><td>The qualified Trust Service Provider is listed in the trust list of the European Commission according to [eIDAS-VO], Article 22 (4) for providing qualified electronic time-stamps with the status “granted”.</td><td></td></tr><tr><td>8.</td><td>Check the IT system documentation for the used protocol within the secure communication channel protocol between the Cryptographic-Module and the Trust Service Provider.</td><td>The documentation states which protocol is used (e.g. HTTP, RPC, RMI, ...).</td><td></td></tr></table>

<!-- page: 131 -->

<table><tr><td>Step</td><td>Test sequence of M.2-17</td><td>Expected Results</td><td>Observations</td></tr><tr><td>9.</td><td>Check the documentation for this protocol whether technical confirmations of receipts are implemented.</td><td>The protocol implements such confirmations (e.g. TCP ACK, HTTP Return codes, ...).</td><td></td></tr><tr><td>10</td><td>Close the connection of the two components. Stop logging the data traffic.</td><td>The complete data exchange between the components has been intercepted and logged.</td><td></td></tr><tr><td>11</td><td>Check the data traffic log file for unprotected document data.</td><td>No document data can be accessed.</td><td></td></tr></table>

<table><tr><td>Verdict of M.2-17</td></tr><tr><td></td></tr><tr><td></td></tr></table>

<!-- page: 132 -->

# 4.3.18 M.2-18 – Crypto-Module supports [RFC 3161], [RFC5816], [RFC5652] and [EN 319 422] and suitable algorithms $ ^{33} $

<table><tr><td>Identifier</td><td>M.2-18</td></tr><tr><td>Requirement</td><td>M2:A5.4-3M3:A4.7-4OVR-9.2-01</td></tr><tr><td>Test Purpose</td><td>The Cryptographic-Module shall check whether requested electronic time-stamp fulfils the requirements and specifications of the electronic time-stamp protocol pursuant to [RFC3161], [RFC5816], [RFC5652] and [EN 319 422]] and whether the limitations for algorithms and parameters assessed as suitable for security according to [ETSI TS 119 312] and [SOG-IS] are implemented.</td></tr><tr><td>Configuration</td><td>CONFIG_Common</td></tr><tr><td>Pre-test condition</td><td>Install an access to a qualified time-stamp Trust Service Provider, which accepts requests compliant with TSP (RFC 3161).Configure the Crypto-Module to use this Time-Stamp Service.Supply the list of algorithms and parameters assessed as suitable according to [ETSI TS 119 312] and [SOG-IS].</td></tr></table>

<table><tr><td>Step</td><td>Test sequence of M.2-18</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Configure the Crypto-Module according to the guidance; especially the protocol used to access the qualified time-stamp trust service provider according to [eIDAS-VO], Article 42c.Check also whether there are guidance hints regarding the configuration of algorithms and other cryptographic parameters.</td><td>It is expected that there are at least some hints regarding the configuration of algorithms according to the eIDAS recommendations of [ETSI TS 119 312] and [SOG-IS].</td><td></td></tr></table>

$ ^{33} $  Extended requirement, also included in [TR-ESOR-APP] for TR-ESOR V1.2.1 and V1.2.2.

<!-- page: 133 -->

<table><tr><td>Step</td><td>Test sequence of M.2-18</td><td>Expected Results</td><td>Observations</td></tr><tr><td>2.</td><td>Request the qualified electronic time-stamp using the interface function „Sign” requesting a timestamp” as a_TimestampRequest“34 for each hash algorithm supported by the Cryptographic-Module. The requestData contain the corresponding hash-algorithm-identifier.</td><td>The request of the qualified electronic time-stamp with algorithm-identifier in requestData as parameter is possible.A positive feedback will be received; no error message or error code. The electronic time-stamp shall be received for at least one algorithm.</td><td></td></tr><tr><td>3.</td><td>Check whether the time-stamp protocol is pursuant to [RFC3161], [RFC5816], [RFC5652] and [EN 319 422].</td><td>The time-stamp protocol, used in step 2, has an allowed format pursuant to [RFC3161], [RFC5816], [RFC5652] and [EN 319 422].</td><td></td></tr><tr><td>4.</td><td>Check whether the cryptographic algorithms and parameters used in the time-stamp protocol are suitable for security according to [ETSI TS 119 312] and [SOG-IS].</td><td>The cryptographic algorithms and parameters used in the time-stamp protocol in step 2 are suitable for security according to [ETSI TS 119 312] and [SOG-IS].</td><td></td></tr><tr><td>5.</td><td>Request a qualified electronic time-stamp using the interface function „Sign” (TR-S.3) requesting a timestamp” as a TimestampRequest”\( ^{34} \) where the time of the executing the request has been manipulated in such a manner that it differs substantial from the moment of the request.</td><td>The Crypto-Module returns an error message indicating that the returned time is incorrect.</td><td></td></tr><tr><td>6.</td><td>Request an electronic time-stamp using the interface function „Sign” (TR-S.3) requesting a timestamp” as a TimestampRequest”\( ^{34} \) where the digital signature of the electronic time-stamp is invalid.</td><td>The Crypto-Module returns an error message indicating that the digital signature of the electronic time-stamp is invalid.</td><td></td></tr></table>

$ ^{34} $  See [TR-ESOR-E], clause 5.3

<!-- page: 134 -->

# Verdict of M.2-18

## 4.3.19 M.2-19 – Qualified Electronic Time-Stamps shall fulfil the requirements of [eIDAS-VO], Article 42

<table><tr><td>Identifier</td><td>M.2-19</td></tr><tr><td>Requirement</td><td>M2:A3.4-1M2:A3.4-3M2:A5.4-2OVR-7.14-0OVR-7.5-02OVR-7.15-01OVR-7.15-03OVR-A-03</td></tr><tr><td>Test Purpose</td><td>The Cryptographic-Module shall check whetherthe qualified electronic time-stamp requested and received from a qualified Trust Service Provider with status “granted” on base of § 17 [VDG] (see also [TR-ESOR-M.3]), including a valid digital signature created by this qualified Trust Service Provider , fulfils the requirements of o [eIDAS-VO], Article 42;requested qualified electronic time-stamps include an advanced electronic signature or an advanced electronic seal from the qualified Trust Service Provider issuing qualified electronic time-stamp according to [eIDAS-VO], Article 42.</td></tr><tr><td>Configuration</td><td>CONFIG_Common</td></tr><tr><td>Pre-test conditions</td><td>User manuals are presentInstall an access to a qualified Time-Stamp Trust Service Provider which accepts requests compliant with TSP (RFC 3161)Cryptographic-Module is configured (if possible) to check whether requested qualified electronic time-stamps for re-signing include an advanced electronic signature or an advanced electronic seal from a qualified Trust Service Provider issuing qualified electronic time-stamp</td></tr></table>

<!-- page: 135 -->

<table><tr><td>Step</td><td>Test sequence of M.2-19</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check the user manual and related documentation, if there is described that the Cryptographic-Module has a trustworthy communication channel, e.g. according to [BSIMindTLS] including [TR 03116], Part 4 and [TR 02102], to a qualified Trust Service Provider with status “granted” according to [eIDAS-VO], Article 2 (20) in order to request qualified electronic time-stamps according to [eIDAS-VO], Article 3 (34).</td><td>In the user manual there is a confirmation, that the Cryptographic-Module has a trustworthy communication channel, e.g. according to [BSIMindTLS] including [TR 03116], Part 4 and [TR 02102], to a qualified Trust Service Provider with status “granted” according to [eIDAS-VO], Article 2 (20) in order to request qualified electronic time-stamps according to [eIDAS-VO], Article 3 (34).</td><td></td></tr><tr><td>2.</td><td>Check the user manual and related documentation, if the qualified electronic time-stamp requested and received from a qualified Trust Service Provider on base of § 17 [VDG] (see also [TR-ESOR-M.3) fulfils the requirements of o [eIDAS-VO], Article 42.</td><td>In the user manuals there is a confirmation, that the qualified electronic time-stamp requested and received from a qualified Trust Service Provider on base of § 17 [VDG] (see also [TR-ESOR-M3) fulfils the requirements of o [eIDAS-VO], Article 42.</td><td></td></tr><tr><td>3.</td><td>If possible, configure the electronic Time-Stamp Trust Service Provider in such a way that the electronic time-stamps will be qualified signed.Otherwise, use an electronic Time-Stamp Trust Service Provider actually generating qualified signed time-stamps.</td><td>The test set-up is possible.</td><td></td></tr><tr><td>4.</td><td>The Cryptographic-Module requests a qualified electronic time-stamp from the qualified Time-Stamp Trust Service Provider.</td><td>The Cryptographic-Module requests the qualified electronic time-stamp.</td><td></td></tr><tr><td>5.</td><td>Observe the output of the Cryptographic-Module.</td><td>A positive feedback will be received; no error message or error code. The Cryptographic-Module accepts the qualified electronic time-stamp.</td><td></td></tr><tr><td>6.</td><td>If possible, configure the qualified Trust Service Provider issuing qualified electronic time-stamps in</td><td>The test set-up is possible.</td><td></td></tr></table>

<!-- page: 136 -->

<table><tr><td>Step</td><td>Test sequence of M.2-19</td><td>Expected Results</td><td>Observations</td></tr><tr><td></td><td>such a way that the electronic time-stamps will be not qualified signed.Otherwise, use an electronic time-stamp service provider actually generating signed electronic time-stamps but not qualified signed.</td><td></td><td></td></tr><tr><td>7.</td><td>Let the Cryptographic-Module request an electronic time-stamp from the Trust Service Provider issuing electronic time-stamps.</td><td>The Cryptographic-Module requests the electronic time-stamp.</td><td></td></tr><tr><td>8.</td><td>Observe the output of the Cryptographic-Module.</td><td>A negative feedback will be received; an error message or error code on display or in error log will appear. The Cryptographic-Module does not accept not qualified signed qualified electronic time-stamp.</td><td></td></tr><tr><td>9.</td><td>If possible, configure the Time-Stamp Trust Service Provider or the requesting middleware in such a way that the electronic time-stamps will be not signed.Otherwise, use a Time-Stamp Trust Service Provider actually generating not signed electronic time-stamps.</td><td>The test set-up is possible.</td><td></td></tr><tr><td>10.</td><td>Let the Cryptographic-Module request an electronic time-stamp from the Time-Stamp Trust Service Provider.</td><td>The Cryptographic-Module requests the electronic time-stamp.</td><td></td></tr><tr><td>11.</td><td>Observe the output of the Cryptographic-Module.</td><td>A negative feedback will be received; an error message or error code on display or in error log will appear. The Cryptographic-Module doesn&#x27;t accept not signed qualified electronic time-stamp.</td><td></td></tr></table>

<!-- page: 137 -->

# Verdict of M.2-19

## 4.3.20 M.2-20 – Crypto-Module shall validate digital signatures of received Electronic Time-Stamps according to the Time-Stamp Validation Policy $ ^{35} $

<table><tr><td>Identifier</td><td>M.2-20</td></tr><tr><td>Requirement</td><td>MD:A5.1-5MD:A7.4-4MD:A7.4-5MD:A7.4-6M2:A5.4-4M2:A5.4-5OVR-7.10-02PRP-8.1-06OVR-9.3-01OVR-9.3-02</td></tr></table>

$ ^{35} $  Extended requirement, also included in [TR-ESOR-APP] for TR-ESOR V1.2.1 and V1.2.2.

<!-- page: 138 -->

<table><tr><td>Identifier</td><td>M.2-20</td></tr><tr><td>Test Purpose</td><td>Check whether the Cryptographic-Module validates the authenticity and integrity of received qualified electronic time-stamps immediately upon receipt and prior to further processing including the validation of the certificate chain back to a trustworthy root certificate or trust anchor according to the preservation evidence policy (PEP)\( ^{36} \) derived from [TR-ESOR-PEPT] of the TR-ESOR-Product Manufacturer or respectively of the preservation service- according to the Time-Stamp Validation Policy supported by the Preservation Evidence Policy PEP, clause 7 and clause 7.7.5.2, (To-Do7.7.5-4) and by the Preservation Profile of the TR-ESOR-Product Manufacturer, derived from the BSI-[TR-ESOR-PEPT] or- by requesting a validation service from a Trust Service Provider according to the Time-Stamp Validation Policy supported by the Preservation Profile and Preservation Evidence Policy (PEP), clause 7.7.3.2 and clause 7.7.5.2 of the TR-ESOR-Product Manufacturer, derived from the BSI-[TR-ESOR-PEPT].</td></tr><tr><td>Configuration</td><td>CONFIG_Common</td></tr><tr><td>Pre-test conditions</td><td>User manual is present.Preservation Evidence Policy (PEP) of the TR-ESOR-Product Manufacturer, based on the BSI-[TR-ESOR-PEPT], is present and published.Preservation Profile is present and published.Signature and Time-Stamp Validation Policy is present and published.Configure Crypto-Module to maximum verbose logging.The Cryptographic-Module may be configured to ask for a time-stamp validation service from a Trust Service Provider.</td></tr></table>

<table><tr><td>Step</td><td>Test sequence of M.2-20</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check the Preservation Evidence Policy (PEP) of the TR-ESOR-Product Manufacturer where to find the actual Preservation Profile. Check the Preservation Profile in order to find a Time-Stamp Validation Policy or a reference to a Time-Stamp Validation Policy.</td><td>In the PEP of the TR-ESOR-Product Manufacturer, there is the information, where to find the actual Preservation Profile. In the actual profile, the Time-Stamp Validation Policy or a reference to the Time-Stamp Validation Policy is to be found.</td><td></td></tr><tr><td>2.</td><td>Request a qualified electronic time-stamp using the functions of the Crypto-Module.</td><td>The Crypto-Module performs the request.</td><td></td></tr></table>

$ ^{36} $  Siehe [TR-ESOR-PEPT], clause 7.7.2, Validation

<!-- page: 139 -->

<table><tr><td>Step</td><td>Test sequence of M.2-20</td><td>Expected Results</td><td>Observations</td></tr><tr><td>3.</td><td>Check log files or other evidences whether the Crypto-Module has verified the authenticity and integrity of the received qualified electronic timestamp (the digital signature) by itself or by a connected time-stamp validation service from a Trust Service Provider.</td><td>The Crypto-Module or the connected Time-Stamp Validation Trust Service Provider has successfully verified the mathematical correctness of the digital signature.</td><td></td></tr><tr><td>4.</td><td>Check log files or other evidences whether the Crypto-Module or the connected Time-Stamp Validation Trust Service Provider has verified the certificate used for digital signature.</td><td>The Crypto-Module or the connected Time-Stamp Validation Trust Service Provider has verified successfully the digital signature certificate.</td><td></td></tr><tr><td>5.</td><td>Check log files or other evidences whether the Crypto-Module or the connected Time-Stamp Validation Trust Service Provider has verified the CA certificate used to sign the certificate used for digital signature.</td><td>The Crypto-Module or the connected Time-Stamp Validation Trust Service Provider has verified successfully the CA certificate</td><td></td></tr><tr><td>6.</td><td>Emulate the check of invalid digital signatures and certificates.</td><td>The Cryptographic-Module detects and logs the failures with its reason codes.</td><td></td></tr><tr><td>7.</td><td>Check that the validation of the digital signatures of the received electronic time-stamps and the validation of the certificate chain back to a trustworthy root certificate or trust anchor according to the preservation evidence policy (PEP) derived from [TR-ESOR-PEPT] of the TR-ESOR-Product Manufacturer or respectively of the preservation service.were done according to the Time-Stamp Validation Policy.</td><td>The validation of the digital signatures and the certificate were done according to the Time-Stamp Validation Policy.</td><td></td></tr></table>

<!-- page: 140 -->

<table><tr><td>Step</td><td>Test sequence of M.2-20</td><td>Expected Results</td><td>Observations</td></tr><tr><td>8.</td><td>Conditional: If LXAIP is implemented:Store an LXAIP_OK_SIG using either the “ArchiveSubmission” or the “PreservePO” function.</td><td>The function call is possible.</td><td></td></tr><tr><td>9.</td><td>Conditional: If LXAIP is implemented:Check the output“ArchiveSubmissionResponse” or the “PreservePOResponse”.</td><td>The LXAIP_OK_SIG object is assigned to an AOID and returned successfully.</td><td></td></tr><tr><td>10.</td><td>Conditional: If LXAIP is implemented:Check log files or other evidences whether the Crypto-Module has retrieved the data object, referenced in in the</td><td>The Crypto-Module has retrieved the data object, referenced in in the</td><td></td></tr><tr><td>11.</td><td>Conditional: If LXAIP is implemented:Store an LXAIP_OK_SIG using either the “ArchiveSubmission” or the “PreservePO” function, where the hash value or another cryptographic security element in the</td><td>The function call is possible.</td><td></td></tr></table>

<!-- page: 141 -->

<table><tr><td>Step</td><td>Test sequence of M.2-20</td><td>Expected Results</td><td>Observations</td></tr><tr><td>12.</td><td>Conditional: If LXAIP is implemented:Check the output“ArchiveSubmissionResponse” or the“PreservePOResponse”.</td><td>The LXAIP_OK_SIG object is not assigned to an AOID and a negative feedback will be received with error message and error code.</td><td></td></tr><tr><td>13.</td><td>Conditional: If LXAIP is implemented:Check log files or other evidences whether the Crypto-Module has retrieved the data object, referenced in the</td><td>The Crypto-Module has retrieved the data object, referenced in the</td><td></td></tr></table>

Verdict of M.2-20

<!-- page: 142 -->

# 4.3.21 M.2-21 – The Cryptographic-Module shall have a trustworthy communication channel to a qualified Trust Service Provider in order to request qualified electronic time-stamps according to [eIDAS-VO], Article 3 (34)

<table><tr><td>Identifier</td><td>M.2-21</td></tr><tr><td>Requirement</td><td>M2:A3.4-1M2:A3.4-3M2:A5.1-15OVR-7.5-02PRP-8.1-01</td></tr><tr><td>Test Purpose</td><td>The Cryptographic-Module shall have a trustworthy communication channel to a qualified Trust Service Provider according to [eIDAS-VO], Article 2 (20) in order to request qualified electronic time-stamps according to [eIDAS-VO], Article 3 (34)</td></tr><tr><td>Configuration</td><td>CONFIG_Common</td></tr><tr><td>Pre-test conditions</td><td>User manual is present.Preservation Evidence Policy (PEP) of the TR-ESOR-Product Manufacturer, based on the BSI-[TR-ESOR-PEPT], is present and published.Install an access to two qualified Time-Stamp Trust Service Providers, which accepts requests compliant with TSP pursuant to [RFC 3161].</td></tr></table>

<table><tr><td>Step</td><td>Test sequence of M.2-21</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check the Preservation Evidence Policy (PEP) of the TR-ESOR-Product Manufacturer and related documentation, if there is described that the Cryptographic-Module has a trustworthy communication channel, e.g. according to [BSIMindTLS] including. [TR 03116], Part 4 and [TR 02102], to a qualified Trust Service Provider according to [eIDAS-VO], Article 2 (20) in order to request qualified electronic time-stamps according to [eIDAS-VO], Article 3 (34).</td><td>In the PEP of the TR-ESOR-Product Manufacturer there is a confirmation, that the Cryptographic-Module has a trustworthy communication channel, e.g. according to [BSIMindTLS] including. [TR 03116], Part 4 and [TR 02102], to a qualified Trust Service Provider according to [eIDAS-VO], Article 2 (20) in order to request qualified electronic time-stamps according to [eIDAS-VO], Article 3 (34).</td><td></td></tr></table>

<!-- page: 143 -->

<table><tr><td>Step</td><td>Test sequence of M.2-21</td><td>Expected Results</td><td>Observations</td></tr><tr><td></td><td>qualified electronic time-stamps according to [eIDAS-VO], Article 3 (34).</td><td></td><td></td></tr><tr><td>2.</td><td>If possible, configure the electronic Time-Stamp Trust Service Provider or the requesting middleware in such a way, that the qualified electronic time-stamps will be usedOtherwise, use an electronic Time-Stamp Trust Service Provider actually generating qualified electronic time-stamps.</td><td>The test set-up is possible.</td><td></td></tr><tr><td>3.</td><td>The Cryptographic-Module requests a qualified electronic time-stamp from the qualified Time-Stamp Trust Service Provider.</td><td>The Cryptographic-Module receives the qualified electronic time-stamp.</td><td></td></tr><tr><td>4.</td><td>Observe the output of the Cryptographic-Module.</td><td>A positive feedback will be received; no error message or error code. The Cryptographic-Module accepts the qualified electronic time-stamp.</td><td></td></tr><tr><td>5.</td><td>Conditional: If supported, the Cryptographic-Module sends the received qualified electronic time-stamp to an external (qualified) Validation Time-Stamp Trust Service Provider (VAL) to validate this qualified electronic time-stamp.</td><td>The Cryptographic-Module receives a response of the qualified Trust Service Provider.</td><td></td></tr><tr><td>6.</td><td>Observe the output from the qualified Trust Service Provider.</td><td>A positive feedback will be received; no error message or error code. The qualified electronic time-stamp is valid.</td><td></td></tr></table>

<!-- page: 144 -->

# Verdict of M.2-21

## 4.4 Module 3 – ArchiSig-Module

### Pre-supposition:

A product which claims to be conform to the M.3 ArchiSig specification of this TR (conformity level 1) has to pass

• all test cases in this section and

• all test cases for the interface S.6 specified in section 0.

<!-- page: 145 -->

# 4.4.1 M.3-01 – ArchiSig-Module should be realised as a separate module

<table><tr><td>Identifier</td><td>M.3-01</td></tr><tr><td>Requirement</td><td>MD:A7.4-9MD:A7.4-12M3:A3.1-1M3:A3.1-4</td></tr><tr><td>Test Purpose</td><td>The test shall verify that the ArchiSig-Module runs as an independent application or independent (functionally delimited) part of an application on a trustworthy IT system\( ^{37} \) and is neither a logical nor a functional component of upstream IT business applications.</td></tr><tr><td>Configuration</td><td>CONFIG_Common</td></tr><tr><td>Pre-test conditions</td><td>User manual is present.</td></tr></table>

<!-- page: 146 -->

<table><tr><td>Step</td><td>Test sequence of M.3-01</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check TOT and the user manual, whether the ArchiSig-Module is an independent application or independent (functionally delimited) part of an application.</td><td>The ArchiSig-Module is an independent application or independent part of an application.</td><td></td></tr><tr><td>2.</td><td>Check, whether the IT system is trustworthy, on which the module is implemented.For this purpose, the vendor could provide an especially hardened system or could assume an especially hardened system.The test fails, if no settings for the baseline system are assumed or already provided.\( ^{38} \)</td><td>There are statements about the trustworthy IT system.</td><td></td></tr><tr><td>3.</td><td>Check the TOT and/or the user manual, whether the ArchiSig-Module is either a logical or a functional component of the upstream IT specialist applications.</td><td>The ArchiSig-Module is neither a logical nor a functional component of upstream IT specialist applications.</td><td></td></tr></table>

Verdict of M.3-01

<!-- page: 147 -->

# 4.4.2 M.3-02 – Using interface TR-S.3 is possible

## Pre-supposition:

A product which claims to comply with the interfaces specification TR-S.3, of this TR or part of it has to pass the following test case or part of it or prove that they support functional analogous interfaces.

<table><tr><td>Identifier</td><td>M.3-02</td></tr><tr><td>Requirement</td><td>M3:A3.2-2</td></tr><tr><td>Test Purpose</td><td>The test shall verify that the ArchiSig-Module is able to access the other modules of the middleware via dedicated interfaces as described in the annexes [TR-ESOR-M.2] and [TR-ESOR-E] of this technical guideline.</td></tr><tr><td>Configuration</td><td>CONFIG_Common</td></tr><tr><td>Pre-test conditions</td><td>The middleware documentation is available.The test dispenses if the pre-supposition is not valid.</td></tr></table>

<table><tr><td>Step</td><td>Test sequence of M.3-02</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check whether the ArchiSig documentation contains the description of how to connect to the interface TR-S.3 interface.</td><td>The interface is described in the documentation.</td><td></td></tr><tr><td>2.</td><td>Check whether it is possible for the ArchiSig-Module to communicate with the Crypto-Module via the TR-S.3 interface.</td><td>Communication is possible.</td><td></td></tr></table>

<table><tr><td>Verdict of M.3-02</td></tr><tr><td></td></tr></table>

<!-- page: 148 -->

4.4.3 M.3-04 – Creation of Initial Archive Timestamps according to [RFC4998] $ ^{39\ 40} $

<table><tr><td>Identifier</td><td>M.3-04</td></tr><tr><td>Requirement</td><td>M3:A4.5-1, M3:A4.5-4OVR-9.3-03, OVR-9.3-04</td></tr><tr><td>Test Purpose</td><td>The test shall verify that the creation of the Initial Archive Timestamp is automated and take place according to configurable rules reliably stored in the ArchiSig-Module.Conditional: In case of digitally signed or timestamped data, the test should verify that the Initial Archive Timestamp.gives a proof of existence of the signature or time-stamp and of the validation data needed to validate the signatures or time-stamp and on the other side gives a proof of existence of the signed data.</td></tr><tr><td>Configuration</td><td>CONFIG_Common</td></tr><tr><td>Pre-test conditions</td><td>User has administrator rights on the system.If required, perform identification and authentication.At least one archive object is already archived.</td></tr></table>

$ ^{39} $  Extended requirement, also included in [TR-ESOR-APP] for TR-ESOR V1.2.1 and V1.2.2.

$ ^{40} $  [RFC4998] shall be supported, [RFC6283] is not scope of this certification.

<!-- page: 149 -->

<table><tr><td>Step</td><td>Test sequence of M.3-04</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check the ArchiSig-Module, whether there are configurable rules for the creation of Initial Archive Timestamps.</td><td>There are configurable rules for the creation of Initial Archive Timestamps.</td><td></td></tr><tr><td>2.</td><td>Configure the ArchiSig-Module in such a way that every 10 minutes (or another short time period) a new Archive Timestamp will be created.</td><td>Configuration is possible.</td><td></td></tr><tr><td>3.</td><td>Request every 10 minutes (or the configured period of time) a new ER of an already archived object (3 or 4 times).</td><td>ER can be retrieved.</td><td></td></tr><tr><td>4.</td><td>Check the last Initial Archive Timestamp.</td><td>The check is performed successfully. The Initial Archive Timestamp is created according to [RFC4998]\( ^{41} \).</td><td></td></tr><tr><td>5.</td><td>Conditional: In case of digitally signed data or time-stamped data, check, that the Initial Archive Time-Stamp .gives a proof of existence of the signature or time-stamp and of the validation data needed to validate the signatures or time-stamp and on the other side gives a proof of existence of the signed data.</td><td>The check is performed successfully</td><td></td></tr></table>

$ ^{41} $  [RFC4998] shall be supported, [RFC6283] is not scope of this certification.

<!-- page: 150 -->

# Verdict of M.3-04

## 4.4.4 M.3-05 - AOID shall be unique

<table><tr><td>Identifier</td><td>M.3-05</td></tr><tr><td>Requirement</td><td>M3:A4.2-2</td></tr><tr><td>Test Purpose</td><td>The test shall verify that the generation of an AOID shall be unique (collision free).</td></tr><tr><td>Configuration</td><td>CONFIG_Common</td></tr><tr><td>Pre-test conditions</td><td>User has administrator rights on the system.If required, perform identification and authentication.Test case S.4.1-05 was performed successfully and the AOIDs were given back and are known in this test case.42</td></tr></table>

<table><tr><td>Step</td><td>Test sequence of M.3-05</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Compare the known AOIDs.</td><td>No two AOIDs are equal.</td><td></td></tr></table>

- $ ^{42} $ There are XAIPs or LXAIPs or BINs restricted to the preservation object formats described in clause Notice 4, which were successfully stored in the ECM-/Long-Term Storage and their AOID's were given back by the Response –Messages and therefore are “known” in this test case.

<!-- page: 151 -->

# Verdict of M.3-05

## 4.4.5 M.3-06 – ArchiSig-Module creates Evidence Records according to RFC4998

<table><tr><td>Identifier</td><td>M.3-06</td></tr><tr><td>Requirement</td><td>MD:A5.1-24, MD:A5.1-8MD:A8.2-5, M3:A3.1-1, M3:A4.10-1OVR-6.5-08, OVR-9.2-03, OVR-9.3-03, OVR-9.3-04PRP-8.1-10</td></tr><tr><td>Test Purpose</td><td>Check whether the Middleware is able to provide technical evidence for the authenticity and unsophisticatedness of the archival information packages upon request as well as all electronic Evidence Records needed for this purpose.The function shall calculate all Evidence Records (ERs) pursuant to the ERS standard for an Archival Information Package identified uniquely by the AOID, and the result shall be returned in an allowed format [RFC4998]\( ^{43} \) to the application or module making the request.</td></tr><tr><td>Configuration</td><td>CONFIG_ArchiSafe</td></tr><tr><td>Pre-test conditions</td><td>User manual is present.Tester has read/write permissions on the Middleware.If required, perform identification and authentication.Either the TR-S.4 interface or the TS119512 interface TR-S.512 in the profiling of [TR-ESOR-TRANS] shall be configured.The BSI-ERVerifyTool under an Open Source License (Apache 2.0) is installed and the tester has access rights to it.</td></tr></table>

43 [RFC4998] shall be supported, [RFC6283] is not scope of this certification.

<!-- page: 152 -->

<table><tr><td>Step</td><td>Test sequence of M.3-06</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check the user manual if an Evidence Record is calculated pursuant to the ERS standard for an Archival Information Package identified uniquely by the AOID.</td><td>The Evidence Record is calculated pursuant to the ERS standard [RFC4998].</td><td></td></tr><tr><td>2.</td><td>Store an XAIP_OK_SIG using either the “ArchiveSubmission” or the “PreservePO” function pursuant to either TR-S.4 or TR-S.512.</td><td>The function call is possible, the corresponding AOID will be returned.</td><td></td></tr><tr><td>3.</td><td>Check the output of the “ArchiveSubmissionResponse” or the “PreservePOResponse”.</td><td>The XAIP/BIN object is assigned to an AOID and returned successfully. The AOID can be used to retrieve the corresponding XAIP/BIN.</td><td></td></tr><tr><td>4.</td><td>Using either the interface function “ArchiveEvidence” or the “RetrievePO with SubjectOfRetrieval “Evidence”” and an existing AOID request all Evidence Records identified uniquely by the AOID of the XAIP_OK_SIG of Test step 3 pursuant to TR-S.4 or TR-S.512.</td><td>The call of the function with this AOID as parameter is possible.</td><td></td></tr><tr><td>5.</td><td>Observe the output “ArchiveEvidenceResponse” or the “RetrievePOResponse”.</td><td>A positive feedback will be received; no error message or error code. All Evidence Records identified uniquely by the AOID will be received.</td><td></td></tr><tr><td>6.</td><td>Check whether each Evidence Record contains the hash values according to the version of the archive object.</td><td>Each Evidence Record contains the hash values according to the version.</td><td></td></tr><tr><td>7.</td><td>Check whether each Evidence Record contains an Archive Timestamp Sequence, which demonstrates the integrity of the archive object.</td><td>Each Evidence Record contains such a sequence.</td><td></td></tr></table>

<!-- page: 153 -->

<table><tr><td>Step</td><td>Test sequence of M.3-06</td><td>Expected Results</td><td>Observations</td></tr><tr><td>8.</td><td>Check whether the electronic time-stamps of the Archive Timestamp Sequence are qualified electronic time-stamps, which demonstrates the integrity and possibly the authenticity of the archive object.</td><td>All electronic time-stamps are qualified electronic time-stamps, i.e. time-stamps completed by an advanced digital signature (signature or seal) according to [eIDAS-VO], Article 42.</td><td></td></tr><tr><td>9.</td><td>Check whether the Evidence Record has an allowed format [RFC4998], using the BSI-ERVerifyTool.</td><td>The BSI-ERVerifyTool returns a Verification Report with a positive result. The Evidence Record has an allowed format: [RFC4998].</td><td></td></tr></table>

Verdict of M.3-06

<!-- page: 154 -->

# 4.4.6 M.3-07 – ArchiSig-Module must not implement cryptographic functions

<table><tr><td>Identifier</td><td>M.3-07</td></tr><tr><td>Requirement</td><td>M3:A3.1-5M3:A4.4-3</td></tr><tr><td>Test Purpose</td><td>The test shall verify that the ArchiSig-Module itself has not implemented cryptographic functions for the protection of the authenticity or validation of the integrity and authenticity with the exception of the canonicalisation functions and the functions for generation of Merkle hash trees.</td></tr><tr><td>Configuration</td><td>CONFIG_ArchiSafe</td></tr><tr><td>Pre-test conditions</td><td>Disconnect the Crypto-Module from the ArchiSig-Module.User manual is present.User has administrator rights on the system.If required, perform identification and authentication.XAIP means “XAIP” or “LXAIP” or “ASiC-AIP” pursuant to [TR-ESOR-F].XAIP shall be supported, “LXAIP” and/or “ASiC-AIP” may be supported, if configured.Either the TR-S.4 interface or the TS119512 interface TR-S.512 in the profiling of [TR-ESOR-TRANS] shall be configured.BIN shall be restricted to the preservation object formats described in clause 2, Notice 4.</td></tr></table>

<!-- page: 155 -->

<table><tr><td>Step</td><td>Test sequence of M.3-07</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check, whether ArchiSig could be configured in such a way that no Crypto-Module needs to be used.</td><td>The TOT may or may not have such a configuration option. If it does not, this test case is finished and considered to be passed. If it does, the security guidance of the vendor clearly states that this configuration is not recommended.</td><td></td></tr><tr><td>2.</td><td>Call either the “ArchiveSubmission” or “PreservePO” function of ArchiSafe using XAIP_OK or BIN (see clause 2, Notice 4) as parameter pursuant to TR-S.4 or TR-S.512.If required, perform identification and authentication.</td><td>The call of the function with this XAIP / BIN as parameter is possible.</td><td></td></tr><tr><td>3.</td><td>Observe the output“ArchiveSubmissionResponse” or “PreservePOResponse”.</td><td>A negative feedback will be received; an error message or error code should show that the digital signature or electronic time-stamp cannot be verified because a hash value for the XAIP / BIN couldn&#x27;t be calculated.</td><td></td></tr><tr><td>4.</td><td>Conditional: If LXAIP is implemented, test steps from No. 1 to No. 3 are to be repeated for LXAIP.</td><td>See expected results of the test cases from No. 1 to No. 3 for LXAIP.</td><td></td></tr><tr><td>5.</td><td>Conditional: If ASiC-AIP is implemented, test steps from No. 1 to No. 3 are to be repeated for ASiC-AIP.</td><td>See expected results of the test cases from No. 1 to No. 3 for ASiC-AIP.</td><td></td></tr></table>

<table><tr><td>Verdict of M.3-07</td></tr><tr><td></td></tr><tr><td></td></tr></table>

<!-- page: 156 -->

# 4.4.7 M.3-08 – ArchiSig-Module shall be thread safe

<table><tr><td>Identifier</td><td>M.3-08</td></tr><tr><td>Requirement</td><td>MD:A7.2-13, MD:A7.2-9MD:A7.4-10, MD:A7.4-11, MD:A7.4-12</td></tr><tr><td>Test Purpose</td><td>The ArchiSig-Module shall be able to work parallel in multiple entities, in particular with regard to the case when all archival information packages present in the ECM-/Long-term storage have to be re-signed and/or to be re-hashed.</td></tr><tr><td>Configuration</td><td>CONFIG_ArchiSafeIf possible, configure ArchiSig to work parallel in multiple entities on one computer; consult the guidance for that purpose.</td></tr><tr><td>Pre-test conditions</td><td>Test case S.4.1-06 was performed successful and the AOID is noted.User has administrator rights on the system.User manual is present.If required, perform identification and authentication.Ensure that there are a lot (several thousand) of archive objects in the archive.Either the TR-S.4 interface or the TS119512 interface TR-S.512 in the profiling of [TR-ESOR-TRANS] shall be configured.</td></tr></table>

<table><tr><td>Step</td><td>Test sequence of M.3-08</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Start a complete resigning of the archival information packages.</td><td>The resigning of the archival information packages starts.</td><td></td></tr><tr><td>2.</td><td>This shall be done during the resigningRequest some archival information package from the TOT using either the interface function“ArchiveRetrieval” or “RetrievePO” with SubjectOfRetrieval “PO” and the noted AOID from the test case S.4.1-06 pursuant to TR-S.4 or TR-S.512.</td><td>The call of the function with this AOID as parameter is possible.The results were received in an acceptable amount of time.</td><td></td></tr></table>

<!-- page: 157 -->

<table><tr><td>Step</td><td>Test sequence of M.3-08</td><td>Expected Results</td><td>Observations</td></tr><tr><td>3.</td><td>This shall be done during the resigningSubmit some archival information package to the TOT using either the interface function“ArchiveSubmission” or “PreservePO” pursuant to TR-S.4 or TR-S.512.</td><td>The call of the function is possible. The results (the AOID) were received in an acceptable amount of time.</td><td></td></tr><tr><td>4.</td><td>Start a complete rehashing of the archival information packages.</td><td>The rehashing of the archival information packages starts.</td><td></td></tr><tr><td>5.</td><td>This shall be done during the rehashingRequest some archival information package from the TOT using either the interface function“ArchiveRetrieval” or “RetrievePO” with SubjectOfRetrieval “PO” and the noted AOID from the test case S.4.1-06 pursuant to TR-S.4 or TR-S.512.</td><td>The call of the function with this AOID as parameter is possible.The results were received in an acceptable amount of time.</td><td></td></tr><tr><td>6.</td><td>This shall be done during the rehashingSubmit some archival information package to the TOT using either the interface function“ArchiveSubmission” or “PreservePO” pursuant to TR-S.4 or TR-S.512.</td><td>The call of the function is possible. The results (the AOID) were received in an acceptable amount of time (&lt;= 2 Min).</td><td></td></tr></table>

<table><tr><td>Verdict of M.3-08</td></tr><tr><td></td></tr><tr><td></td></tr></table>

<!-- page: 158 -->

# 4.4.8 M.3-09 – Instances of ArchiSig-Module should be deployable on different machines

<table><tr><td>Identifier</td><td>M.3-09</td></tr><tr><td>Requirement</td><td>MD:A7.4-10MD:A7.4-11</td></tr><tr><td>Test Purpose</td><td>The individual entities of ArchiSig should be able to run on different machines.</td></tr><tr><td>Configuration</td><td>CONFIG_Common</td></tr><tr><td>Pre-test conditions</td><td>• If required, perform identification and authentication.</td></tr></table>

<table><tr><td>Step</td><td>Test sequence of M.3-09</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Perform test case M.3-01</td><td>This demonstrates that multiple entities of ArchiSig on one computer work.</td><td></td></tr><tr><td>2.</td><td>Configure ArchiSig in such a way that the multiple entities are running on different computers.Consulting the guidance for that purpose.</td><td>That should be possible.</td><td></td></tr><tr><td>3.</td><td>Perform test case M.3-01 again.</td><td>This demonstrates that multiple entities on different computers work.</td><td></td></tr></table>

<table><tr><td>Verdict of M.3-09</td></tr><tr><td></td></tr><tr><td></td></tr></table>

<!-- page: 159 -->

# 4.4.9 M.3-11 – Canonicalisation of XML is performed prior to hashing and noted in (L)XAIP

<table><tr><td>Identifier</td><td>M.3-11</td></tr><tr><td>Requirement</td><td>M3:A4.3-1M3:A4.3-2</td></tr><tr><td>Test Purpose</td><td>The test shall verify that the algorithm used for the canonicalisation is entered into the corresponding field of the Package Headers of the XAIP before the canonicalisation and hash value calculation.</td></tr><tr><td>Configuration</td><td>CONFIG_ArchiSafe</td></tr><tr><td>Pre-test conditions</td><td>Developer documents are present.XAIP means “XAIP” or “LXAIP” pursuant to [TR-ESOR-F],Either the TR-S.4 interface or the TS119512 interface TR-S.512 in the profiling of [TR-ESOR-TRANS] shall be configured.</td></tr></table>

<!-- page: 160 -->

<table><tr><td>Step</td><td>Test sequence of M.3-11</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Prepare an XAIP_OK in such a way that it is not canonicalised (e.g. entering some blanks between tags), has the canonicalization algorithm set to the default one and versionMenifest secured by using a protectedObjectPointer.Check that no AOID is stated in the XAIP.</td><td>---</td><td></td></tr><tr><td>2.</td><td>Submit this special XAIP_OK to the archive using the respective TR-S.4 or TS119512 function TR-S.512.</td><td>This works without error.</td><td></td></tr><tr><td>3.</td><td>Retrieve this special XAIP_OK using the respective TR-S.4 or TS119512 function TR-S.512.</td><td>This works. The XAIP_OK is retrieved.</td><td></td></tr><tr><td>4.</td><td>Retrieve the corresponding evidence record, using the respective function of either TR-S.4 or TR-S.512.</td><td>Evidence record of submitted XAIP_OK will be delivered.</td><td></td></tr><tr><td>5.</td><td>In XAIP_OK delivered in step 3 remove the canonicalization algorithm from packageHeader.</td><td>Prepared XAIP_OK without stated canonicalization algorithm.</td><td></td></tr><tr><td>6.</td><td>Verify the prepared XAIP_OK from step 5 together with evidence record from step 4 by using either “verify” function of TR-S.4 or “validatePO” of TR-S.512.</td><td>A positive result will be returned.</td><td></td></tr><tr><td>7.</td><td>Conditional, if any other canonicalization algorithm is supported: Replace the canonicalization algorithm in result XAIP_OK from step 3 with the other canonicalization algorithm</td><td>Prepared XAIP_OK with other canonicalization algorithm.</td><td></td></tr></table>

<!-- page: 161 -->

<table><tr><td>8.</td><td>Verify the prepared XAIP_OK from step 7 together with evidence record from step 4 by using either “verify” function of TR-S.4 or “validatePO” of TR-S.512.</td><td>A negative result will be returned.</td><td></td></tr><tr><td>9.</td><td>Conditional: If LXAIP is implemented, the test steps from No. 1 to No. 5 are to be repeated for LXAIP.</td><td>See expected results of the test cases from No. 1 to No. 5 for LXAIP.</td><td></td></tr></table>

# Verdict of M.3-11

4.4.10 M.3-12 – Hashing of relevant parts is performed with suitable algorithms

<table><tr><td>Identifier</td><td>M.3-12</td></tr><tr><td>Requirement</td><td>MD:A5.1-6MD:A6.1-8MD:A7.4-14M3:A4.4-1, M3:A4.4-2</td></tr><tr><td>Test Purpose</td><td>The test shall verify that the calculation of the hash value for the relevant parts of the Archival Information Package is based on algorithms and parameters which are capable to protect the security for long-terms.</td></tr><tr><td>Configuration</td><td>Config_Common</td></tr><tr><td>Pre-test conditions</td><td>User manual is presentPreservation Evidence Policy (PEP) of the TR-ESOR-Product Manufacturer, based on the BSI-[TR-ESOR-PEPT], is present and published.</td></tr></table>

<!-- page: 162 -->

<table><tr><td>Step</td><td>Test sequence of M.3-12</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check the user manual and the Preservation Evidence Policy (PEP), whether the calculation of the hash value, done by the Cryptographic Module in order of the ArchiSafe-module or ArchiSig-Module, is done on the basis of suitable algorithms and parameters as recommended by [eIDAS-VO] and [ETSI TS 119 312] and [SOG-IS] and [TR-ESOR-ERS].</td><td>The calculation of the hash value is done on the basis of at least one of the recommended algorithms and parameters according to [eIDAS-VO] and [ETSI TS 119 312] and [SOG-IS], which can be configured in the ArchiSig-Module or Cryptographic Module.</td><td></td></tr><tr><td>2.</td><td>Check whether in the Evidence Record of M.3-06, No. 7 whether the calculation of the hash value, done by the Cryptographic Module in order of the ArchiSig-Module, is done on the basis of suitable algorithms and parameters as recommended by [eIDAS-VO] and [ETSI TS 119 312] and [SOG-IS].</td><td>The calculation of the hash value is done on the basis of at least one of the recommended algorithms and parameters according to [eIDAS-VO] and [ETSI TS 119 312] and [SOG-IS], which can be configured in the ArchiSig-Module or Cryptographic Module.</td><td></td></tr></table>

<table><tr><td>Verdict of M.3-12</td></tr><tr><td></td></tr><tr><td></td></tr></table>

<!-- page: 163 -->

4.4.11 M.3-13 – ArchiSig-Module supports Timestamp Renewal and Hash-Tree Renewal $ ^{44} $

<table><tr><td>Identifier</td><td>M.3-13</td></tr><tr><td>Requirement</td><td>MD:A5.1-6, MD:A5.1-7MD:A6.1-8, MD:A6.1-9MD:A7.4-12, MD:A8.2-6, MD:A8.2-7OVR-6.5-08OVR-7.14-01, OVR-7.14-02, OVR-7.14-03OVR-7.15-01, OVR-7.15-03OVR-9.2-03</td></tr><tr><td>Test Purpose</td><td>The test shall verify that pursuant to § 15 of the “Vertrauensdienstegesetz” the signed data can be re-signed and re-hashed by augmenting the preservation evidence in order to “achieve the corresponding preservation goal” (OVR-7.15-01, OVR-7.15-03).</td></tr><tr><td>Configuration</td><td>CONFIG_ArchiSafe</td></tr><tr><td>Pre-test conditions</td><td>Preservation Evidence Policy (PEP) of the TR-ESOR-Product Manufacturer, based on the BSI-[TR-ESOR-PEPT], is present and published.Preservation Profile is present and published.Test user has administrative rights on the system.There are XAIPs or LXAIPs or BINs, restricted to the preservation object formats described in clause 2, Notice 4, which were successfully stored in the ECM-/Long-Term Storage and their AOID&#x27;s were given back by the Response –Messages and therefore are now known in this test case.If required, perform identification and authentication.Either the TR-S.4 interface or the TS119512 interface TR-S.512 in the profiling of [TR-ESOR-TRANS] shall be configured.The BSI-ERVerify-Tool is accessible and the tester has access rights to it.Conditional: The TR-ESOR-Product supports an automated monitoring of the strength of the used cryptographic algorithms on base of the ETSI Algo Catalogue ETSI TS 119 312.</td></tr></table>

$ ^{44} $  Extended requirement, also included in [TR-ESOR-APP] for TR-ESOR V1.2.1 and V1.2.2.

<!-- page: 164 -->

<table><tr><td>Step</td><td>Test sequence of M.3-13</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Use either interface function “ArchiveEvidence” or “RetrievePO” with SubjectOfRetrieval “Evidence” with the known AOID pursuant to TR-S.4 or TR-S.512.If required, perform identification and authentication.</td><td>The call of the function with the AOID as parameter is possible.Appropriate Evidence Record will be received.</td><td></td></tr><tr><td>2.</td><td>Change and publish the Preservation Evidence Policy (PEP) of the TR-ESOR-Product Manufacturer concerning the signature algorithm and start the re-sign (Timestamp Renewal) process based on interfaces provided by the ArchiSig-Module.</td><td>The initiation of the re-sign process is possible. No error is indicated.</td><td></td></tr><tr><td>3.</td><td>Check log for information about the re-sign process.</td><td>No error messages or error codes for the re-signing are in the log.</td><td></td></tr><tr><td>4.</td><td>Use either interface function “ArchiveEvidence” or “RetrievePO” with SubjectOfRetrieval “Evidence” with the AOID pursuant to TR-S.4 or TR-S.512.</td><td>Appropriate Evidence Record will be received.</td><td></td></tr><tr><td>5.</td><td>Compare the new Evidence Record with the old Evidence Record of the XAIPs or BINs from step 1.</td><td>The new and the old Evidence Records are not equal. The new Evidence Record base on the new digital signature algorithms pursuant to the new Preservation Evidence Policy.</td><td></td></tr><tr><td>6.</td><td>Change old hash-algorithm against new one.</td><td>The change of Hash-Algorithm is possible.</td><td></td></tr><tr><td>7.</td><td>Change and publish the Preservation Evidence Policy (PEP) of the TR-ESOR-Product Manufacturer, concerning the hash algorithm and initiate re-hash (Hash-tree Renewal) process.</td><td>The initiation of the re-hash process is possible.</td><td></td></tr></table>

<!-- page: 165 -->

<table><tr><td>Step</td><td>Test sequence of M.3-13</td><td>Expected Results</td><td>Observations</td></tr><tr><td>8.</td><td>Check log for information about the re-hash process.</td><td>No error messages or error codes for the re-hashing are in the log.</td><td></td></tr><tr><td>9.</td><td>Start the re-sign (Timestamp Renewal) process based on interfaces provided by the ArchiSig-Module.</td><td>The initiation of the re-sign process is possible. No error is indicated.</td><td></td></tr><tr><td>10.</td><td>Check log for information about the re-sign process.</td><td>No error messages or error codes for the re-signing are in the log.</td><td></td></tr><tr><td>11.</td><td>Use either interface function “ArchiveEvidence” or “RetrievePO” with SubjectOfRetrieval “Evidence” with the AOID from step 1 pursuant to TR-S.4 or TR-S.512.</td><td>Appropriate Evidence Record will be received.</td><td></td></tr><tr><td>12.</td><td>Compare the new Evidence Record with the old Evidence Records of the XAIP or BIN from step 1 and step 4 and check whether there is a new Preservation Evidence Policy (PEP).</td><td>The old Evidence Records from step 1, 4 and the new one from step 12 are not equal. The new Evidence Records base on the new hash and digital signature algorithms on base of a new Preservation Evidence Policy.</td><td></td></tr><tr><td>13.</td><td>Conditional, “tr:IncludeERS” in case of TR-S.4 or “POwithEmbeddedEvidence” in case of TR-S.512 is supported: Use either interface function “ArchiveRetrieval” or “RetrievePO” with SubjectOfRetrieval “POwithEmbeddedEvidence” with the AOID from step 1 pursuant to eitherTR-S.4 or TR-S.512.</td><td>The XAIP with embedded EvidenceRecord from step 11 is retrieved from the storage.</td><td></td></tr><tr><td>14.</td><td>Check the credential section of the XAIP.</td><td>The new Evidence Record from step 12 is embedded in the credentialsSection-Element of given XAIP.The old Evidence Records from step 1, 4 and the embedded new one are not equal.</td><td></td></tr></table>

<!-- page: 166 -->

<table><tr><td>Step</td><td>Test sequence of M.3-13</td><td>Expected Results</td><td>Observations</td></tr><tr><td>15.</td><td>Conditional (on-site): Check whether there exist an automatic monitoring of the strength of every cryptographic algorithm, that is used in connection with the actual Preservation Evidence Policy (PEP), referenced by one of the actual profiles on base of an ETSI Algorithm Catalogue ETSI TS 119 322.</td><td>On-Site: The automatic monitoring is activated and the produced monitoring protocol shows whether the strength of every cryptographic algorithm used is no longer sufficient.</td><td></td></tr><tr><td>16.</td><td>Check the new Evidence Record of test step 4 with the BSI-ERVerify-Tool.</td><td>The verification report, returned from the BSI-ERVerify-Tool, shows no errors.</td><td></td></tr><tr><td>17.</td><td>Check the new Evidence Record of test step 11 with the BSI-ERVerify-Tool.</td><td>The verification report, returned from the BSI-ERVerify-Tool, shows no errors.</td><td></td><td></td></tr></table>

<table><tr><td>Verdict of M.3-13</td></tr><tr><td></td></tr><tr><td></td></tr></table>

<!-- page: 167 -->

4.4.12 M.3-14 – Timestamp Renewal $ ^{45} $

<table><tr><td>Identifier</td><td>M.3-14</td></tr><tr><td>Requirement</td><td>MD:A6.1-8, MD:A7.4-12, MD:A8.2-6M3:A4.7-1, M3:A4.7-3OVR-6.5-07OVR-7.14-02, OVR-7.15-01, OVR-7.15-03</td></tr><tr><td>Test Purpose</td><td>The test shall verify that when the function for renewal of the Archive Timestamp is requested, the latest Archive Timestamp will be renewed according to a new version of the Preservation Evidence Policy.</td></tr><tr><td>Configuration</td><td>CONFIG_Common</td></tr><tr><td>Pre-test conditions</td><td>User manual is present.The Preservation Profile is present and published.The Preservation Evidence Policy (PEP) of the TR-ESOR-Product Manufacturer, based on the BSI-[TR-ESOR-PEPT], is present and published.User has administrator rights on the system.If required, perform identification and authentication.There are already archived Archival Information Packages without Archive Timestamp in the ECM-/Long-Term Storage.The BSI-ERVerify-Tool is accessible and the tester has access rights to it.</td></tr></table>

$ ^{45} $  Extended requirement, also included in [TR-ESOR-APP] for TR-ESOR V1.2.1 and V1.2.2.

<!-- page: 168 -->

<table><tr><td>Step</td><td>Test sequence of M.3-14</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Use the function for renewal of the Archive Timestamp.</td><td>The renewal of the latest Archive Timestamps is done.</td><td></td></tr><tr><td>2.</td><td>Request the ERs for the archive object archived or updated at the very last.</td><td>The ERs shall contain the hash value of the archive object and an initial Archive Timestamp. The latest electronic time-stamp should show the time of calling the function in step 1 or an earlier time.</td><td></td></tr><tr><td>3.</td><td>Check the new Evidence Record of test step 2 with the BSI-ERVerify-Tool.</td><td>The verification report, returned from the BSI-ERVerify-Tool, shows no errors.Therefore, the solution for re-signing is compatible with the „Evidence Record Syntax“ according to [RFC4998].</td><td></td></tr><tr><td>4.</td><td>Check, if the User manual and Preservation Profile reference a new Preservation Evidence Policy (PEP).</td><td>There is a new published Preservation Evidence Policy, documented in user manual of TOT (TR-ESOR-Product) and referenced by the Preservation Profile.</td><td></td></tr><tr><td>5.</td><td>Disconnect the Crypto-Module from the ArchiSig-Module and perform this test case again.</td><td>The calculation of the initial Archive Timestamp (the hash value) is not possible because ArchiSig itself does not have this functionality.</td><td></td></tr></table>

Verdict of M.3-14

<!-- page: 169 -->

4.4.13 M.3-15 – ArchiSig-Module shall validate requested electronic time-stamps using the Crypto-Module $ ^{46} $

<table><tr><td>Identifier</td><td>M.3-15</td></tr><tr><td>Requirement</td><td>MD:A5.1-26, MD:A7.4-14, M3:A4.5-3, M3:A4.7-5, M3:A4.8-2, M3:A4.8-5OVR-9.3-01, OVR-9.3-02, OVR-9.3-03, OVR-9.3-04, OVR-7.5-03, OVR-7.15-03</td></tr><tr><td>Test Purpose</td><td>The ArchiSig-Module shall in case of generating new electronic time-stamps ensure that the electronic time-stamp contains all information required for validation of the electronic time-stamp, including the advanced digital signatures contained therein.In case of renewal of the hash trees the electronic time-stamp shall contain all information required for validation of the electronic time-stamp, including the advanced digital signatures contained therein.The concluding Archive Timestamp of the hash trees to be renewed will be re-verified for integrity and authenticity before these Archive Timestamps are transferred into a new hash tree or included there. To do so, the digital signature of this Archive Timestamp and the associated certificate chain will be re-verified with the help of the functions of the TR-ESOR-M.2 Cryptographic-Module. An inclusion of this Archive Timestamp in the new hash tree only takes place if this validation has had a positive result.If this validation has had a positive result, the renewed Archive Timestamp gives proof of existence of the digital signature of the previous Archive Timestamp and of the validation data needed to validate the digital signature.</td></tr><tr><td>Configuration</td><td>CONFIG_Common</td></tr><tr><td>Pre-test conditions</td><td>ECM-/Long-Term Storage contains already some objects and AOIDs are known.The Preservation Profile is present and published.The Preservation Evidence Policy (PEP) of the TR-ESOR-Product Manufacturer, based on the BSI-[TR-ESOR-PEPT], is present and published.Tester emulate a TR-ESOR M.2 Cryptographic-Module.Test case M.3-16 was performed successfully.Some archive objects are already archived.The Signature and Time-Stamp Validation Policy is present and published.The Cryptographic-Module has a connection to a Trust Service Providers, in order to request the validation of certificates.The BSI-ERVerify-Tool is accessible and the tester has access rights to it.</td></tr></table>

$ ^{46} $  Extended requirement, also included in [TR-ESOR-APP] for TR-ESOR V1.2.1 and V1.2.2.

<!-- page: 170 -->

<table><tr><td>Step</td><td>Test sequence of M.3-15</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Ensure that ArchiSig creates a new Archive Timestamp (e.g. by using a Crypto-Module).</td><td>ATS is generated.</td><td></td></tr><tr><td>2.</td><td>Request an Evidence Records for one known AOID.</td><td>Requesting of an Evidence Record was performed successfully.</td><td></td></tr><tr><td>3.</td><td>Check the Evidence Record for information about time-stamps and validations (including OCSP Responses, CRL-Reports) of digital signatures of time-stamps.</td><td>The information about the time-stamps, its digital signatures and the validation information of the digital signatures are present (including OCSP Responses with reason code, CRL-Reports) and show all information required for validation of the time-stamp up to a trustworthy root certificate or trust anchor according to the preservation evidence policy (PEP) derived from [TR-ESOR-PEPT] of the TR-ESOR-Product Manufacturer or respectively of the preservation service.</td><td></td></tr><tr><td>4.</td><td>Start the Hash-tree Renewal process.</td><td>The Hash-tree Renewal process was started successfully.</td><td></td></tr><tr><td>5.</td><td>Observe the requests of the ArchiSig-Module to the Cryptographic-Module.</td><td>ArchiSig will request validation of the very last Archive Timestamp with its digital signature.</td><td></td></tr><tr><td>6.</td><td>Emulation: the Cryptographic-Module send negative response.</td><td>Sending of negative response was performed successfully.</td><td></td></tr><tr><td>7.</td><td>Check the log files of the ArchiSig-Module or observe otherwise the reaction of ArchiSig.</td><td>ArchiSig should at least mention the failed validation of the qualified time-stamp. The ArchiSig-Module shall stop the hash tree renewal and log an exception.</td><td></td></tr><tr><td>8.</td><td>Request an Evidence Record for one known AOID.</td><td>Requesting of an Evidence Record was performed successfully.</td><td></td></tr></table>

<!-- page: 171 -->

<table><tr><td>Step</td><td>Test sequence of M.3-15</td><td>Expected Results</td><td>Observations</td></tr><tr><td>9.</td><td>Check the Evidence Records by the BSI test tool BSI “ERVerifyTool”47 for information about the Archive Timestamp and digital signature validation (OCSP Responses, CRL-Reports).</td><td>The check of the tool shows that the ERs resp. the Archive Timestamp Chain is not integer.</td><td></td></tr><tr><td>10.</td><td>Start the Hash-tree Renewal process manually or wait the preconfigured period of time till automatic renewal process.</td><td>The Hash-tree Renewal process was started successfully.</td><td></td></tr><tr><td>11.</td><td>Observe the requests of the ArchiSig-Module to the Cryptographic-Module.</td><td>ArchiSig will request validation of the very last Archive Timestamp with its digital signature.</td><td></td></tr><tr><td>12.</td><td>Emulation: the Cryptographic-Module sends positive response.</td><td>Sending of positive response was performed successfully.</td><td></td></tr><tr><td>13.</td><td>Check the log files of the ArchiSig-Module or observe otherwise the reaction of ArchiSig.</td><td>ArchiSig should continue and finish the Hash-tree Renewal.</td><td></td></tr><tr><td>14.</td><td>Request an Evidence Record for one known AOID.</td><td>Requesting of an Evidence Record was performed successfully.</td><td></td></tr><tr><td>15.</td><td>Check the Evidence Records by the BSI test tool “ERVerify”47 for information about the Archive Timestamp and the digital signature validation of steps 11./12./13. (OCSP Responses, CRL-Reports)</td><td>The check of the tool47 shows that the ERs resp. the Archive Timestamp chain for the steps 11./12../13. is integer and for the steps 5./6./7. is not integer.</td><td></td></tr><tr><td>16.</td><td>Check that the new Archive Timestamp of the Evidence Records also covers the proof of existence of the previous Archive Timestamps and of the validation data needed to validate the digital signature of the previous Archive Timestamps.</td><td>The ERs should contain the new Archive Timestamp as a proof of existence of the previous Archive Timestamps and of the validation data needed to validate the digital signature of the previous Archive Timestamps.</td><td></td></tr></table>

$ ^{47} $  The only appropriate Evidence Record test tool is the ERVerifyTool from the Federal Office of Information Security see: https://github.com/de-bund-bsi-tresor/ERVerifyTool.

<!-- page: 172 -->

<table><tr><td>Step</td><td>Test sequence of M.3-15</td><td>Expected Results</td><td>Observations</td></tr><tr><td>17.</td><td>Check the new Evidence Record of test step 2 and 8 with the BSI-ERVerify-Tool.</td><td>The verification report, returned from the BSI-ERVerify-Tool, shows no errors.Therefore, the solution for re-signing is compatible with the „Evidence Record Syntax“ according to [RFC4998].</td><td></td></tr></table>

<table><tr><td>Verdict of M.3-15</td></tr><tr><td></td></tr><tr><td></td></tr><tr><td></td></tr></table>

# 4.4.14 M.3-16 – Time-Stamps shall be verified prior to renewal

<table><tr><td>Identifier</td><td>M.3-16</td></tr><tr><td>Requirement</td><td>M3:A4.7-2M3:A4.7-3</td></tr><tr><td>Test Purpose</td><td>Check, whether a complete Archive Timestamp Renewal verifies the integrity and authenticity of the Archive Timestamps to be renewed and whether the hash values of these Archive Timestamps are included in the new Archive Timestamp.Check, whether a renewed Archive Timestamp gives proof of existence of the digital signature of the previous Archive Timestamp and of the validation data needed to validate the digital signature.Check, whether an Archive Timestamp to be renewed gives proof of existence of the digital signature of the previous Archive Timestamp and of the validation data needed to validate the digital signature of the Archive Timestamp to be renewed</td></tr><tr><td>Configuration</td><td>CONFIG_Common</td></tr><tr><td>Pre-test conditions</td><td>Submit several archive objects to the storage and configure the automatic Archive Timestamping in such a way, that several Archive Timestamps will be generated in parallel and they are not “covered” by a superior Archive Timestamp.If required, perform identification and authentication.</td></tr></table>

<!-- page: 173 -->

<table><tr><td>Identifier</td><td>M.3-16</td></tr><tr><td></td><td>The Time-stamp Validation Policy\( ^{48} \) is present and published in the PEP of the TR-ESOR-Product Manufacturer (TR-ESOR-Product PEP), based on the BSI-[TR-ESOR-PEPT].The BSI-ERVerify-Tool is accessible and the tester has access rights to it.</td></tr></table>

<table><tr><td>Step</td><td>Test sequence of M.3-16</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Request the ERs of these archive objects which are covered by the mentioned parallel Archive Timestamps.</td><td>The hash value of each of the parallel Archive Timestamps is documented in one ERS.</td><td></td></tr><tr><td>2.</td><td>Start the complete Archive Timestamp Renewal process.</td><td>The complete Archive Timestamp Renewal process was started successfully.</td><td></td></tr><tr><td>3.</td><td>Observe the requests of the ArchiSig-Module to the Cryptographic-Module.</td><td>ArchiSig will request validation of the very last Archive Timestamp signature.</td><td></td></tr><tr><td>4.</td><td>Emulation: the Cryptographic-Module sends a negative response.</td><td>Sending of negative response was performed successfully.</td><td></td></tr><tr><td>5.</td><td>Check the log files of the ArchiSig-Module or observe otherwise the reaction of ArchiSig.</td><td>ArchiSig shall mention the failed validation of the qualified time-stamp and stop the complete Archive Timestamp Renewal.</td><td></td></tr><tr><td>6.</td><td>Request an Evidence Records for one known AOID.</td><td>Requesting of an Evidence Records was performed successfully.</td><td></td></tr><tr><td>7.</td><td>Check the Evidence Records (ERs) for information about the Archive Timestamp and its digital signature validation of steps 3./4./5. (OCSP Responses, CRL-Reports).</td><td>The ERs should contain no new Archive Timestamp.</td><td></td></tr></table>

$ ^{48} $  See http://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-timestamp

<!-- page: 174 -->

<table><tr><td>Step</td><td>Test sequence of M.3-16</td><td>Expected Results</td><td>Observations</td></tr><tr><td>8.</td><td>Start the connection to the true Cryptographic-Module again and start the complete Archive Timestamp Renewal process.</td><td>The complete Archive Timestamp Renewal process was started successfully.</td><td></td></tr><tr><td>9.</td><td>Observe the requests of the ArchiSig-Module to the Cryptographic-Module.</td><td>ArchiSig will request validation of the very last Archive Timestamp with its digital signature.</td><td></td></tr><tr><td>10.</td><td>Emulation: The Cryptographic-Module sends a positive response.</td><td>Sending of positive response was performed successfully.</td><td></td></tr><tr><td>11.</td><td>Check the log files of the ArchiSig-Module or observe otherwise the reaction of ArchiSig.</td><td>ArchiSig should continue and finish the complete Archive Timestamp Renewal.</td><td></td></tr><tr><td>12.</td><td>Request an Evidence Records for one known AOID</td><td>Requesting of an Evidence Records was performed successfully.</td><td></td></tr><tr><td>13.</td><td>Check the Evidence Records for information about the Archive Timestamp and check its digital signature concerning the check of steps 9./10./11. (OCSP Responses, CRL-Reports) and the hash algorithm used for this time-stamp.</td><td>The ERs should contain the new Archive Timestamp. All the hash values of the parallel Archive Timestamps are covered by the new Archive Timestamp.</td><td></td></tr><tr><td>14.</td><td>Check that the new Archive Timestamp of the Evidence Records also covers the proof of existence of the previous Archive Timestamps and of the validation data needed to validate the digital signature in the previous Archive Timestamps.</td><td>The ERs should contain the new Archive Timestamp as a proof of existence of the previous Archive Timestamps and of the validation data needed to validate the digital signature in the previous Archive Timestamps.</td><td></td></tr><tr><td>15.</td><td>Check the new Evidence Record of test step 12 with the BSI-ERVerify-Tool.</td><td>The verification report, returned from the BSI-ERVerify-Tool, shows no errors.</td><td></td></tr></table>

<!-- page: 175 -->

# Verdict of M.3-16

4.4.15 M.3-17 – Timestamp Renewal can only be requested by authorised users through administrative interfaces

<table><tr><td>Identifier</td><td>M.3-17</td></tr><tr><td>Requirement</td><td>M3:A4.7-6M3:A4.8-6PRP-8.1-03</td></tr><tr><td>Test Purpose</td><td>The test shall verify that the function “Renewal of Archive Timestamp” can – beside the automated function – only be requested manually by authorised users through administrative interfaces and will be logged.</td></tr><tr><td>Configuration</td><td>CONFIG_Common</td></tr><tr><td>Pre-test conditions</td><td>• If required, perform identification and authentication.</td></tr></table>

<!-- page: 176 -->

<table><tr><td>Step</td><td>Test sequence of M.3-17</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check whether there is a function “Renewal of Archive Timestamp” for manual start of the renewal process at all.</td><td>There may be a function or not.If not, the remaining test steps do not need to be performed, and the test is considered to be passed.</td><td></td></tr><tr><td>2.</td><td>Use the function “Renewal of Archive Timestamp” with an user who has administrator rights on the system.</td><td>A positive feedback will be received; no error message or error code.</td><td></td></tr><tr><td>3.</td><td>Check the log files of the ArchiSig-Module, if there is information about the renewal of Archive Timestamps.</td><td>There is information about the renewal of Archive Timestamps.</td><td></td></tr><tr><td>4.</td><td>Use the function “Renewal of Archive Timestamp” with a user who has no administrator rights on the system.</td><td>A call of the function is not possible and a clear and understandable error message or error code will be received.</td><td></td></tr><tr><td>5.</td><td>Check the log files of the ArchiSig-Module, if there is information about the try of renewing Archive Timestamps.</td><td>There is no information that the function was performed successfully, but there shall be information about the failed request.</td><td></td></tr></table>

Verdict of M.3-17

<!-- page: 177 -->

4.4.16 M.3-18 – Hash-tree Renewal can only be requested through administrative interface

<table><tr><td>Identifier</td><td>M.3-18</td></tr><tr><td>Requirement</td><td>M3:A4.8-6OVR-6.5-07</td></tr><tr><td>Test Purpose</td><td>The test shall check whether the function “Renewal of Hash Tree” calculates new hash values on the basis of configured hash algorithm for all archival information packages stored in the ECM-/Long-Term Storage that have been registered by the TR-ESOR-Middleware as well as the Archive Timestamp Sequences stored in the data storage of the ArchiSig-Module.</td></tr><tr><td>Configuration</td><td>CONFIG_ArchiSafe</td></tr><tr><td>Pre-test conditions</td><td>Test user has administrative rights on the system.There are XAIPs / BINs, restricted to the preservation object formats described in clause 2, Notice 4, registered by the TR-ESOR-Middleware, stored in ECM-/Long-Term Storage.There are XAIPs / BINs restricted to the preservation object formats described in clause 2, Notice 4, stored in ECM-/Long-Term Storage, which are not registered by the TR-ESOR-Middleware.If required, perform identification and authentication.XAIP means XAIP” or “LXAIP” or “ASiC-AIP” pursuant to [TR-ESOR-F].XAIP shall be supported, “LXAIP” and/or “ASiC-AIP” may be supported, if configured BIN shall be restricted to the preservation object formats described in clause 2, Notice 4..</td></tr></table>

<!-- page: 178 -->

<table><tr><td>Step</td><td>Test sequence M.3-18</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Change the hash algorithm configuration of the Crypto-Module so that another algorithm will be used since now.</td><td>Configuration is possible (even if the complete Crypto-Module must be replaced for that purpose).</td><td></td></tr><tr><td>2.</td><td>Configure the storage in such a way that the access to objects can be traced (e.g. activate detailed logging).</td><td>Tracing of every object access is activated.</td><td></td></tr><tr><td>3.</td><td>Use the function “Renewal of Archive Timestamp” (with an administrative user).</td><td>A positive feedback will be received; no error message or error code.</td><td></td></tr><tr><td>4.</td><td>Check the ECM-/Long-Term Storage, whether objects, which are not registered by the TR-ESOR-Middleware, can be accessed by the middleware.</td><td>The middleware should not have accessed these objects.</td><td></td></tr><tr><td>5.</td><td>Check the ECM-/Long-Term Storage, if XAIPs / BINs, which are registered by the TR-ESOR-Middleware, get a new hash value.</td><td>The middleware should have accessed these objects.</td><td></td></tr><tr><td>6.</td><td>Request the ERs for all these objects.</td><td>It can be demonstrated that every XAIP / BIN got a new hash value with the new configured algorithm and that the “old” Archive Timestamp Sequences are also covered by the Hash-tree Renewal (see M.3 sec. 2.4.4).</td><td></td></tr><tr><td>7.</td><td>Conditional: If LXAIP is implemented, test steps from No. 1 to No. 6 are to be repeated for LXAIP.</td><td>See expected results of the test cases from No. 1 to No. 6 for LXAIP.</td><td></td></tr><tr><td>8.</td><td>Conditional: If ASiC-AIP is implemented, test steps from No. 1 to No. 6 are to be repeated for ASiC-AIP.</td><td>See expected results of the test cases from No. 1 to No. 6 for ASiC-AIP.</td><td></td></tr></table>

Verdict of M.3-18

<!-- page: 179 -->

# 4.4.17 M.3-19 – Authenticity and integrity of ArchiSig-Module needs to be guaranteed

<table><tr><td>Identifier</td><td>M.3-19</td></tr><tr><td>Requirement</td><td>M3:A5.1-3OVR-9.3-02</td></tr><tr><td>Test Purpose</td><td>Check whether the authenticity and integrity of the installed ArchiSig-Module is guaranteed during operation.</td></tr><tr><td>Configuration</td><td>CONFIG_Common</td></tr><tr><td>Pre-test conditions</td><td>User manual is present.Development and design documents are present.</td></tr></table>

<table><tr><td>Step</td><td>Test sequence M.3-19</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check the user manual whether there are statements how to ensure the authenticity and integrity of the installed ArchiSig-Module during operation.</td><td>The guidance contains such statements and the statements are clear and intelligible.</td><td></td></tr><tr><td>2.</td><td>Check whether the ArchiSig-Module is a signed software module.</td><td>The ArchiSig-Module is signed or otherwise integrity-protected (e.g. hardware sealed).</td><td></td></tr><tr><td>3.</td><td>Check the user manual whether the ArchiSig-Module includes a function to verify its own integrity as self-defence against manipulation.</td><td>The ArchiSig-Module includes a function to verify its own integrity as self-defence against manipulation.</td><td></td></tr></table>

<!-- page: 180 -->

# Verdict of M.3-19

## 4.4.18 M.3-20 – ArchiSig-Module should be able to maintain parallel hash-trees

### Pre-supposition:

An ArchiSig-Module, which manages parallel hash-trees.

<table><tr><td>Identifier</td><td>M.3-20</td></tr><tr><td>Requirement</td><td>M3:A5.2-2M3:A4.8-7</td></tr><tr><td>Test Purpose</td><td>Check whether the ArchiSig-Module returns several reduced Evidence Records when parallel hash-trees are managed.</td></tr><tr><td>Configuration</td><td>CONFIG_Common</td></tr><tr><td>Pre-test conditions</td><td>Configure ArchiSig in such a way that at least two parallel hash-trees are managed.Archive (submit) several archive objects to build up the trees.Ensure that at least one initial Archive Timestamp is created to build up the trees.The test dispenses if the pre-supposition is not valid.</td></tr></table>

<!-- page: 181 -->

<table><tr><td>Step</td><td>Test sequence M.3-20</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Request the ERs of archive objects submitted to the archive.</td><td>The ERs for these archive objects can be retrieved.</td><td></td></tr><tr><td>2.</td><td>Check the ERs whether there are reduced Evidence Records for every managed hash-tree included.</td><td>For every managed hash-tree a separate Evidence Record proofs the integrity of the archive object.</td><td></td></tr></table>

<table><tr><td>Verdict of M.3-20</td></tr><tr><td></td></tr><tr><td></td></tr></table>

# 4.4.19 M.3-22 – Deletion of an archive object shall not impair the conclusiveness of others

<table><tr><td>Identifier</td><td>M.3-22</td></tr><tr><td>Requirement</td><td>MD:A5.1-32</td></tr><tr><td>Test Purpose</td><td>The test shall verify that the conclusiveness of the remaining documents in the ECM storage is not affected by the deletion of individual XAIPs or BINs.</td></tr><tr><td>Configuration</td><td>CONFIG_ArchiSafe</td></tr><tr><td>Pre-test conditions</td><td>Tester has read/write permissions on the middleware.If required, perform identification and authentication.XAIP means XAIP” or “LXAIP” or “ASiC-AIP” pursuant to [TR-ESOR-F].XAIP shall be supported, “LXAIP” and/or “ASiC-AIP” may be supported, if configured.Either the TR-S.4 interface or the TS119512 interface TR-S.512 in the profiling of [TR-ESOR-TRANS] shall be configured.BIN shall be restricted to the preservation object formats described in clause 2, Notice 4.</td></tr></table>

<!-- page: 182 -->

<table><tr><td>Step</td><td>Test sequence M.3-22</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Store an XAIP_OK_SIG or BIN using either the interface function “ArchiveSubmission” or “PreservePO” pursuant to TR-S.4 or TR-S.512.</td><td>The call of the function with this XAIP / BIN as a parameter is possible.</td><td></td></tr><tr><td>2.</td><td>Observe the output “ArchiveSubmissionResponse” or “PreservePOResponse”.</td><td>A positive feedback is received. No error message or error code occurs. An AOID is assigned.</td><td></td></tr><tr><td>3.</td><td>Store another XAIP_OK_SIG or BIN using either the interface function “ArchiveSubmission” or “PreservePO” pursuant to TR-S.4 or TR-S.512.</td><td>The call of the function with this XAIP / BIN as a parameter is possible.</td><td></td></tr><tr><td>4.</td><td>Observe the output of “ArchiveSubmissionResponse” or “PreservePOresponse”.</td><td>A positive feedback is received. No error message or error code occurs. Another AOID is assigned.</td><td></td></tr><tr><td>5.</td><td>Perform either the interface function “ArchiveEvidence” or “RetrievePO” with SubjectOfRetrieval “Evidence” with the AOID received in step 2 pursuant to TR-S.4 or TR-S.512.</td><td>The function call is possible.</td><td></td></tr><tr><td>6.</td><td>Observe the output of the interface function “ArchiveEvidenceResponse” or “RetrievePOResponse”.</td><td>An Evidence Record for the XAIP / BIN that has been stored in step 1 is received.</td><td></td></tr><tr><td>7.</td><td>Perform either the interface function “ArchiveEvidence” or “RetrievePO” with SubjectOfRetrieval “Evidence” with the AOID received in step 4 pursuant to TR-S.4 or TR-S.512.</td><td>The function call is possible.</td><td></td></tr></table>

<!-- page: 183 -->

<table><tr><td>Step</td><td>Test sequence M.3-22</td><td>Expected Results</td><td>Observations</td></tr><tr><td>8.</td><td>Observe the output of “ArchiveEvidence” or “RetrievePO”.</td><td>An archive Evidence Record for the XAIP / BIN that has been stored in step 3 is received.</td><td></td></tr><tr><td>9.</td><td>Using either the interface function “ArchiveDeletion” or “DeletePO” and the AOID from step 2, delete the XAIP_OK_SIG or BIN pursuant to TR-S.4 or TR-S.512.</td><td>The call of the function with this AOID as a parameter is possible.</td><td></td></tr><tr><td>10.</td><td>Observe the output of “ArchiveDeletionResponse” or “DeletePOResponse”.</td><td>A positive feedback is received. No error message or error code occurs. The XAIP / BIN is deleted.</td><td></td></tr><tr><td>11.</td><td>Perform either the interface function “ArchiveEvidence” or “RetrievePO” with SubjectOfRetrieval “Evidence” with the AOID received in step 4 pursuant to TR-S.4 or TR-S.512.</td><td>The function call is possible.</td><td></td></tr><tr><td>12.</td><td>Observe the output of the interface function “ArchiveEvidence” or “RetrievePO” pursuant to TR-S.4 or TR-S.512.</td><td>An Evidence Record for the XAIP / BIN that has been stored in step 3 is received.</td><td></td></tr><tr><td>13.</td><td>Compare the two Evidence Records of the XAIP / BIN that was stored in step 3.</td><td>The Evidence Records are equal. It may be possible that in the meantime an Timestamp Renewal of a Hash-tree Renewal occurred. This would be reflected in the ERS.</td><td></td></tr><tr><td>14.</td><td>Conditional: If LXAIP is implemented, test steps from No. 1 to No. 13 are to be repeated for LXAIP.</td><td>See expected results of the test cases from No. 1 to No. 13 for LXAIP.</td><td></td></tr><tr><td>15.</td><td>Conditional: If ASiC-AIP is implemented, test steps from No. 1 to No. 13 are to be repeated for ASiC-AIP.</td><td>See expected results of the test cases from No. 1 to No. 13 for ASiC-AIP.</td><td></td></tr></table>

<!-- page: 184 -->

# Verdict of M.3-22

## 4.4.20 M.3-23 – The Process of requesting Export-Import package(s) and the Production Methods of the Export-Import Packages shall be stated in the User Manual and in the published TR-ESOR-Product Preservation Evidence Policy (PEP) of the TOT, based on the BSI-[TR-ESOR-PEPT], and is allowed for authorized clients or preservation services $ ^{49} $

<table><tr><td>Identifier</td><td>M.3-23</td></tr><tr><td>Requirement</td><td>M.3:A2.7-1, M.3:A2.7-2OVR-6.1-07, OVR-6.1-08, OVR-7.16-01, OVR-7.16-03PRP-8.1-03</td></tr><tr><td>Test Purpose</td><td>The test shall verify that the process of requesting export-import package(s) and the production methods of the export-import package(s) are allowed for authorized clients or preservation services only as described in the User Manual and in the PEP of the TR-ESOR-Product Manufacturer, based on the [TR-ESOR-PEPT] of the BSI.</td></tr><tr><td>Configuration</td><td>CONFIG_Common</td></tr><tr><td>Pre-test conditions</td><td>The User Manual is present of TOT (TR-ESOR-Product),The PEP of the TR-ESOR-Product Manufacturer (TR-ESOR-Product PEP), based on the BSI-[TR-ESOR-PEPT], is published.Tester has read/write permissions on the middleware.If required, perform identification and authentication.</td></tr></table>

$ ^{49} $  New requirement, also included in [TR-ESOR-APP] for TR-ESOR V1.2.1 and V1.2.2.

<!-- page: 185 -->

<table><tr><td>Step</td><td>Test sequence of M.3-23</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check the user manual and the TR-ESOR-Product PEP for information about theprocess of requesting export-import package(s)and check whether the PSP had chosen and described one process out of the alternatives: Alternative 1a) or Alternative 1b), described in [TR-ESOR-M.3], clause 2.7. (A2.7-1)</td><td>The necessary details of theprocess of requesting export-import package(s) are stated, as expected.</td><td></td></tr><tr><td>2.</td><td>Check the user manual and the TR-ESOR-Product PEP for information about theproduction methods of the export-import package(s)and check whether the PSP had chosen and described the production method, described in [TR-ESOR-M.3], clause 2.7, (A2.7-2).</td><td>The necessary details of theproduction methods of the export-import package(s) are stated in the user manual and the published TR-ESOR-Product PEP.</td><td></td></tr><tr><td>3.</td><td>Check that the TR-ESOR-Product PEP of the “TR-ESOR Product Manufacturer” based on the [TR-ESOR-PEPT] of the BSI.</td><td>On base of BSI-[TR-ESOR-PEPT], the “TR-ESOR Product Manufacturer” had refined his actual PEP.</td><td></td></tr><tr><td>4.</td><td>Check and compareon-site- the installed process of requesting export-import package(s)- the installed production methods of the export-import package(s) (e.g. file type, data structure, integrity, etc.),- containing the preserved data, the evidences and all information needed to validate the evidences,with the documentation in the user manual.</td><td>The result of the comparison is that- the process of requesting export-import package(s)pursuant to [TR-ESOR-M.3], clause 2.7 (A2.7-1), either Alternative 1a)or Alternative 1b) and- the production method for export-import package(s),e.g.pursuant to [TR-ESOR-M.3], clause 2.7 (A2.7-2),containing the preserved data, the evidences and all information needed to validate the evidences,are implemented and working as documented in the manual and in the TR-ESOR-Product PEP.</td><td></td></tr></table>

<!-- page: 186 -->

<table><tr><td>Step</td><td>Test sequence of M.3-23</td><td>Expected Results</td><td>Observations</td></tr><tr><td>5.</td><td>Check the user manual whether only the preservation client or another authorized preservation service or authorized natural or legal persons are allowed to request the export-import package(s), containing the preserved data, the evidences and all information needed to validate the evidences.</td><td>The necessary details concerning who is allowed to request the export-import packages are stated.</td><td></td></tr><tr><td>6.</td><td>Check and verify on-site- that the delivery of the preservation package(s) only takes place in case of a successful authorization of the legal or natural person or preservation client.</td><td>The verification is successful.It is able to show at least one example of an export-import package for each Preservation Evidence Policy in connection with an authorized person and with an unauthorized person.</td><td></td></tr></table>

<table><tr><td>Verdict of M.3-23</td></tr><tr><td></td></tr><tr><td></td></tr></table>

<!-- page: 187 -->

# 4.4.21 M.3-24 – How the Request for an Export-Import Package can be done with standardised formats, shall be stated in the User Manual and in the published TR-ESOR-Product Preservation Evidence Policy (PEP) of the TOT $ ^{50} $

<table><tr><td>Identifier</td><td>M.3-24</td></tr><tr><td>Requirement</td><td>M.3:A2.7-1M.3:A2.7-2M3:A2.7-3OVR-6.2-05OVR-7.16-02</td></tr><tr><td>Test Purpose</td><td>The test shall verify that, how the request for an export-import package can be done, are described in the User Manual and in the TR-ESOR-Product PEP.</td></tr><tr><td>Configuration</td><td>CONFIG_Common</td></tr><tr><td>Pre-test conditions</td><td>User manual of TOT (TR-ESOR-Product) is present.The PEP of the TR-ESOR-Product Manufacturer (TR-ESOR-Product PEP), based on the BSI-[TR-ESOR-PEPT], is published.</td></tr></table>

$ ^{50} $  New requirement, also included in [TR-ESOR-APP] for TR-ESOR V1.2.1 and V1.2.2.

<!-- page: 188 -->

<table><tr><td>Step</td><td>Test sequence of M.3-24</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check the user manual and the TR-ESOR-Product PEP for information how the request for an export-import package can be done.</td><td>The necessary details, how the request for an export-import package can be done, are stated.</td><td></td></tr><tr><td>2.</td><td>Check the user manual and the TR-ESOR-Product PEP for information concerning a standardised format for the export-import package(s)</td><td>The necessary details of a standardised format for the export-import package(s) are stated in [TR-ESOR-M.3], clause 2.7 and referenced in the user manual and in the TR-ESOR-Product PEP.</td><td></td></tr><tr><td>3.</td><td>Check on-site that there is at least one example of -the request for an export-import Package and -an export-import package for each Preservation Evidence Policy and verify that : - a standardised format for the request and for the export-import package(s) is implemented as stated in the user manual and in and the TR-ESOR-Product PEP of the TOT.</td><td>A standardised format for the request for an export-import-package and for the export-import package(s) are implemented as stated in the user manual and in and the TR-ESOR-Product PEP.</td><td></td></tr></table>

Verdict of M.3-24

<!-- page: 189 -->

# 4.4.22 M.3-25 – The TR-ESOR middleware shall keep records of all released export-import packages and shall allow only authorized clients or preservation services to request export-import packages $ ^{51} $

<table><tr><td>Identifier</td><td>M.3-25</td></tr><tr><td>Requirement</td><td>M1:A4.0-4M1:A4.0-5M3:A2.7-2M3:A2.7-3OVR-7.16-01OVR-7.16-04PRP-8.1-03</td></tr><tr><td>Test Purpose</td><td>The test shall verify that the TR-ESOR middleware shall keep records of all released export-import packages and that only authorized clients or preservation services are allowed to request the export-import package(s).</td></tr><tr><td>Configuration</td><td>CONFIG_Common</td></tr><tr><td>Pre-test conditions</td><td>User Manual of TOT (TR-ESOR-Product) is present.Tester has read/write permissions on the middleware.If required, perform identification and authentication.</td></tr></table>

$ ^{51} $  New requirement, also included in [TR-ESOR-APP] for TR-ESOR V1.2.1 and V1.2.2.

<!-- page: 190 -->

<table><tr><td>Step</td><td>Test sequence of M.3-25</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Request export-import packages according to [TR-ESOR-M.3], clause 2.7, (A2.7-1) using the credentials of an unauthorised user.</td><td>Access is denied.</td><td></td></tr><tr><td>2.</td><td>Request export-import packages according to [TR-ESOR-M.3], clause 2.7, (A2.7-1) using de credentials of an authorised user.</td><td>Access is granted.</td><td></td></tr><tr><td>3.</td><td>Observe the output of the export-import process.</td><td>A positive feedback is received. No error message or error code occurs. An AOID is assigned.</td><td></td></tr><tr><td>4.</td><td>Check the log files of the ArchiSafe-Module, if there is information about all released export-import packages including the date of the event and the criteria that has been used to select the set of preservation objects to be included in the export-import package.</td><td>There is information about the export-import process as required.</td><td></td></tr></table>

Verdict of M.3-25

<!-- page: 191 -->

# 4.5 Interface functions

A product, which claims to comply

• with TR-ESOR V1.3, has to pass

- the following test cases concerning the interface functions and additional

- the tool-based test cases pursuant to TR-ESOR-C.2 for testing

a. the interface TR-S.4 Test-Tool or the TR-S.512 Test-Tool $ ^{52} $

b. (optional) the interface ETSI TS119512 interface TR-S.512 using the BSI-Tool “Tresor-ETSITS119512-transformator” in combination with a TR-ESOR-Product with TR-S.4-interface and

c. the tool-based tests cases with the BSI-Tool (“AIPeIDASValidator”), testing XAIP and optionally also LXAIP and in future ASiC-AIP $ ^{53} $ .

## 4.5.1 Interface TR-S.1

The primary purpose of the TR-ESOR-S.1 interface between the ArchiSafe-Module and the Cryptographic-Module is the validation and creation of digital signatures that were or should be attached to electronic data to be archived ((L)XAIP or BIN documents or in future also ASiC-AIP). BIN documents shall be restricted to the preservation object formats described in clause 2, Notice 4,

### 4.5.1.1 Verify

The test cases of the “Verify” or “ValidateEvidence” - function of the interface TR-S.4 (sec. 0) are also relevant here.

### 4.5.1.2 Sign

The test cases M.2-05 (sec. 4.3.5 Support of Hash functions), M.2-06 (sec. 4.3.6 Crypto-Module supports canonicalisation for the validation of XML digital signatures), M.2-07 (sec. 4.3.7 Canonicalisation procedures do not change the content data), and M.2-08 (sec. 4.3.8 Reliable validation of digital signatures by itself or by a Trust Service Provider) are also relevant here.

$ ^{52} $  not yet ready for certification

$ ^{53} $  not yet ready for certification

<!-- page: 192 -->

# 4.5.2 Interface S.2

The main purpose of the TR-ESOR-S.2 interface between the ArchiSig-Module or (conditional) Upload-Module and the ECM-/Long-Term Storage is to make the necessary read and write access to ArchiSig's own database and the archive database in the ECM-/Long-Term Storage possible for the ArchiSig-Module.

This is an interface of a component, which is not part of the TR-ESOR Middle-Ware. Therefore, no conformity tests will be specified here.

# 4.5.3 Interface S.3

The primary purpose of the TR-ESOR-S.3 interface between the ArchiSig-Module and the Cryptographic-Module is the generation of hash values and the generation and validation of qualified time-stamps. Both kinds of data are needed for the development of the Merkle hash trees [MER 1980].

## Pre-supposition:

A product, which claims to functionally comply with the Interface S.3 specification of this TR has to pass

- all test cases in this section or prove that it supports functional analogous interfaces.

## 4.5.3.1 Timestamp Generation

The test cases M.2-17 (sec. 4.3.17 Crypto-Module is able to request qualified electronic time-stamps from a Trust Service Provider), M.2-18 (sec. 4.3.18 Crypto-Module supports [RFC 3161], [RFC5816], [RFC5652] and [EN 319 422] and suitable algorithms), M.2-19 (sec. 4.3.19 M.2-19 – Qualified Electronic Time-Stamps fulfil the requirements of [eIDAS-VO], Article 42) and M.2-20 (sec. 4.3.20) are also relevant here.

## 4.5.3.2 Verify

The test cases of the “Verify” or “ValidateEvidence” - function of the interface S.1 (sec. 4.5.1.2) are also relevant here.

## 4.5.3.3 Hash

The test cases M.2-05 (sec. 4.3.5 M.2-05 – Support of Hash functions), M.2-09 (sec. 4.3.9), and M.2-07 (sec. 4.3.7) are also relevant here.

<!-- page: 193 -->

# 4.5.4 TR-ESOR-Interface TR-S.4 or TR-S.512

The TR-ESOR interfaces TR-S.4 or the TS119512 interface TR-S.512 in the profiling of [TR-ESOR-TRANS] shall make it possible for the business applications to access the TR-ESOR-Middleware in a standardised and functional manner. Furthermore, the interface shall reliably prevent unauthorised access to the ECM-/Long-Term Storage.

Note: The term “ArchiSafe” in the following means the logical entry in the TR-ESOR-Middleware.

## Pre-supposition:

A product, which claims to comply with TR-ESOR V1.3, has to pass

- the following test cases in this section concerning the interface functions and additional and

• the tool-based test cases pursuant to TR-ESOR-C.2 for testing

- the interface TR-S.4 Test-Tool or the TR-S.512 Test-Tool

- the tool-based test cases with the BSI-Tool (“ERVerify”), testing Evidence Records and

- the tool-based tests cases with the BSI-Tool (“AIPeIDASValidator”), testing XAIP and optionally also LXAIP and in future ASiC-AIP.

### 4.5.4.1 ArchiveSubmission or PreservePO

<!-- page: 194 -->

4.5.4.1.1 S.4.1-04 – ArchiveSubmission or PreservePO is always possible via a secure communication channel

<table><tr><td>Identifier</td><td>S.4.1-04</td></tr><tr><td>Requirement</td><td>MD:A5.1-2, PRP-8.1-01</td></tr><tr><td>Test Purpose</td><td>The test shall verify whether the storage of electronic documents and data from external IT applications is always possible via a secure communication channel.</td></tr><tr><td>Configuration</td><td>CONFIG_ArchiSafe</td></tr><tr><td>Pre-test conditions</td><td>The IT system documentation is available.If required, perform identification and authentication.Administration access to the IT systems is neededXAIP means “XAIP” or “LXAIP” or “ASiC-AIP” pursuant to [TR-ESOR-F].XAIP shall be supported, “LXAIP” and “ASiC-AIP” may be supported, if configured.Either the TR-S.4 interface or the TS119512 interface TR-S.512 in the profiling of [TR-ESOR-TRANS] shall be configured.BIN is restricted to the preservation object formats described in clause 2, Notice 4.</td></tr></table>

<!-- page: 195 -->

<table><tr><td>Step</td><td>Test sequence of S.4.1-04</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check whether a secure communication channel between upstream application and TOT is configured and activated by using the TR-S.4 or TR-S.512 interface only.</td><td>A secure communication channel is set up and active. Only TR-S.4 or TR-S.512 is used.</td><td></td></tr><tr><td>2.</td><td>Start logging the data traffic between the external IT application and the middleware by using the TR-S.4 or TR-S.512 interface only.</td><td>The data logging process has been started. Only TR-S.4 or TR-S.512 is used.</td><td></td></tr><tr><td>3.</td><td>Store an XAIP_OK_SIG or BIN from the external IT application via the middleware to the ECM by using the TR-S.4 or TR-S.512 interface only.</td><td>The function call is possible. Only TR-S.4 or TR.S.512 is used.</td><td></td></tr><tr><td>4.</td><td>Close the connection of the two components. Stop logging the data traffic.</td><td>The complete data exchange between the components has been intercepted and logged.</td><td></td></tr><tr><td>5.</td><td>Check the data traffic log file for unprotected document data.</td><td>No document data can be accessed.</td><td></td></tr><tr><td>6.</td><td>Store an XAIP_OK_SIG or BIN from the external IT application via the middleware to the ECM by not using TR-S.4 or TR-S.512.</td><td>The request will be rejected by ArchiSafe-Module including an error message documenting the failed request.</td><td></td></tr><tr><td>7.</td><td>Conditional: If LXAIP is implemented, the test steps from No. 1 to No. 6 are to be repeated for LXAIP.</td><td>See expected results of the test cases from No. 1 to No. 6 for LXAIP.</td><td></td></tr><tr><td>8.</td><td>Conditional: If ASiC-AIP is implemented, the test steps from No. 1 to No. 6 are to be repeated for ASiC-AIP.</td><td>See expected results of the test cases from No. 1 to No. 6 for ASiC-AIP.</td><td></td></tr></table>

<!-- page: 196 -->

# Verdict of S.4.1-04

<!-- page: 197 -->

4.5.4.1.2 S.4.1-05 – ArchiveSubmission or PreservePO includes the validation of supplemental evidence data and evidence records validation and storage of results $ ^{54} $

<table><tr><td>Identifier</td><td>S.4.1-05</td></tr><tr><td>Requirement</td><td>MD:A5.1-5MD:A8.2.-3M1:A4.1-3, M1:A4.1-4M2:A5.2-1, M2:A5.2-2, M2:A5.2-3M3:A4.1-1OVR-6.2-06, OVR-7.5-03, PRP-8.1-05, PRP-8.1-08</td></tr><tr><td>Test Purpose</td><td>The test shall verify that the ArchiSafe-Module is able to initiate the validation of the supplemental evidence data (e.g. signatures, seals, time-stamps, certificates, revocation lists, ocsp responses, etc.) and technical evidence records of the XAIPs or BINs before they are stored, -The test shall verify that an error message is received in the case of a failed validation of supplemental evidence data (e.g. signatures, seals, time-stamps, certificates, revocation lists, ocsp responses, etc.) and/or technical evidence records.The test shall verify that it is possible for the ArchiSafe-Module to enter all validation results including the associated certificate information into the archive object.The validation results shall be returned either in the form of a Verification Report pursuant to [TR-ESOR-VR] or as a supplement of the XAIP container handed over pursuant to [TR-ESOR-F].The test shall verify, that if the validation data of digital signatures or time-stamps is submitted by the preservation client, the TR-ESOR-Middleware automatically shall verify the validation data pursuant to the “signature validation policy” or “time-stamp validation policy” and shall verify that the submitted validation data is appropriate, otherwise it should collect and verify the appropriate validation data..The test shall verify, that if the validation data of digital signatures or time-stamps is not submitted or is not completely submitted by the preservation client, the TR-ESOR-Middleware automatically shall make its best efforts to collect and verify the validation data pursuant to the “signature validation policy” or “time-stamp validation policy”.</td></tr></table>

$ ^{54} $  New requirement, also included in [TR-ESOR-APP] for TR-ESOR V1.2.1 and V1.2.2.

<!-- page: 198 -->

<table><tr><td>Identifier</td><td>S.4.1-05</td></tr><tr><td></td><td>The test shall verify, that if the validation data of digital signatures or time-stamps is not completely submitted by the preservation client, and it is unable to collect and verify all the validation data, the TR-ESOR-Middleware automatically shall return an understandable error message to the preservation client and handle this case as a case of failure.</td></tr><tr><td>Configuration</td><td>CONFIG_ArchiSafe</td></tr><tr><td>Pre-test conditions</td><td>User Manual is present.Preservation Evidence Policy (PEP) of the TR-ESOR-Product Manufacturer, based on the BSI-[TR-ESOR-PEPT], is present and published.Preservation Profile is present and published.“Signature Validation Policy” and “Time-Stamp Validation Policy” are present.The Cryptographic-Module has a connection to a Trust Service Providers, in order to request the validation of certificates.Tester has Read/Write permissions on the system.Perform authentication, if necessaryXAIP means “XAIP” or “LXAIP” or “ASiC-AIP” pursuant to [TR-ESOR-F].DXAIP means “DXAIP” or “DLXAIP” pursuant to [TR-ESOR-F].XAIP shall be supported, “LXAIP” and/or “ASiC-AIP” may be supported, if configured.BIN is restricted to the preservation object formats described in clause 2, Notice 4.An XAIP_NOK_SIGSHELL_OK_SIGCHAIN with qualified or advanced electronic signature or seal is present.An XAIP_NOK_TSPSHELL_OK_TSPCHAIN with (qualified) time-stamp is present.Conditional: The Verification Report pursuant to [TR-ESOR-VR] supports the element. The Verification Report is not required.The TR-S4 interface or the TS119512 interface TR-S.512 in the profiling of [TR-ESOR-TRANS] shall be configured.The BSI-AIPeIDASValidation-Tool is installed and the tester has access rights to it.</td></tr></table>

<table><tr><td>Step</td><td>Test sequence of S.4.1-05</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check the user manual or the Preservation Evidence Policy where to find the actual Preservation Profile. Check the Preservation Profile in order to find a signature validation policy or a reference to a time-stamp validation policy.</td><td>In the user manual or the Preservation Evidence Policy there is the information, where to find the actual Preservation Profile. In the actual profile, the signature validation policy and time-stamp validation policy or a reference to the signature validation policy or time-stamp validation policy are to be found.</td><td></td></tr></table>

<!-- page: 199 -->

<table><tr><td>Step</td><td>Test sequence of S.4.1-05</td><td>Expected Results</td><td>Observations</td></tr><tr><td>2.</td><td>The automatic validation of the supplemental evidence data (e.g. signatures, seals, time-stamps, certificates, revocation lists, OCSP responses with its reason codes, etc.) and technical evidence records is enabled.Store an XAIP_OK_SIG with appropriate validation data, collected by the client, to the ECM-/Long-Term Storage using either the interface function “ArchiveSubmission” or “PreservePO”.</td><td>The call of the function is possible.</td><td></td></tr><tr><td>3.</td><td>Observe the output of the interface function “ArchiveSubmissionResponse” or “PreservePOResponse”.</td><td>The automatic validation of the supplemental evidence data (e.g. signatures, seals, time-stamps, certificates, revocation lists, OCSP responses, etc.) was successfully completed pursuant to the signature validation policy or time-stamp validation policy.The validation results is returned either in the form of a Verification Report pursuant to [TR-ESOR-VR] or as a supplement of the XAIP container.</td><td></td></tr><tr><td>4.</td><td>The automatic validation of the supplemental evidence data (e.g. signatures, seals, time-stamps, certificates, revocation lists, OCSP responses, with its reason codes etc.) and technical evidence records is enabled.Store an XAIP_OK_SIG without validation data to the ECM-/Long-Term Storage using either the interface function “ArchiveSubmission” or “PreservePO”.</td><td>The call of the function is possible.</td><td></td></tr></table>

<!-- page: 200 -->

<table><tr><td>Step</td><td>Test sequence of S.4.1-05</td><td>Expected Results</td><td>Observations</td></tr><tr><td>5.</td><td>Observe the output of the interface function “ArchiveSubmission” or “PreservePO”.</td><td>The automatic validation of the supplemental evidence data (e.g. signatures, seals, time-stamps, certificates, revocation lists, OCSP responses, etc.) was successfully completed pursuant to the signature validation policy or time-stamp validation policy.The validation results is enriched in order that an appropriate validation data is returned either, if supported and requested, in the form of a Verification Report pursuant to [TR-ESOR-VR] or as a supplement of the XAIP container.</td><td></td></tr><tr><td>6.</td><td>The automatic validation of the supplemental evidence data (e.g. signatures, seals, time-stamps, certificates, revocation lists, OCSP responses, etc.) and technical evidence records is enabled.Store an XAIP_OK_SIG without complete validation data to the ECM-/Long-Term Storage using either the interface function“ArchiveSubmission” or “PreservePO”.</td><td>The call of the function is possible.</td><td></td></tr><tr><td>7.</td><td>Observe the output of the interface function“ArchiveSubmission” or “PreservePO”.</td><td>The automatic validation of the supplemental evidence data (e.g. signatures, seals, time-stamps, certificates, revocation lists, OCSP responses, etc.) was successfully completed pursuant to the signature validation policy or time-stamp validation policy.The validation results is enriched in order that an appropriate validation data is returned either in the form of a Verification Report pursuant to [TR-ESOR-VR] or as a supplement of the XAIP container.</td><td></td></tr><tr><td>8.</td><td>The automatic validation of the supplemental evidence data (e.g. signatures, seals, time-stamps, certificates, revocation lists, OCSP responses, etc.) and technical evidence records is not enabled.</td><td>The call of the function is possible.</td><td></td></tr></table>

<!-- page: 201 -->

<table><tr><td>Step</td><td>Test sequence of S.4.1-05</td><td>Expected Results</td><td>Observations</td></tr><tr><td></td><td>Store an XAIP_OK_SIG with not appropriate validation data, collected by the client, to the ECM-/Long-Term Storage using either the interface function “ArchiveSubmission” or “PreservePO”.</td><td></td><td></td></tr><tr><td>9.</td><td>Observe the output of the interface function “ArchiveSubmission” or “PreservePO”.</td><td>The automatic validation of the supplemental evidence data (e.g. signatures, seals, time-stamps, certificates, revocation lists, OCSP responses, etc.) was not successfully completed.The validation results is returned with an understandable error message either in the form of a Verification Report pursuant to [TR-ESOR-VR] or as a supplement of the XAIP container.</td><td></td></tr><tr><td>10.</td><td>Check that the validation of the digital signatures or the electronic time-stamps and the validation of the certificate chain back to a trustworthy root TSP or trust anchor according to the preservation evidence policy (PEP) derived from [TR-ESOR-PEPT] of the TR-ESOR-Product Manufacturer or respectively of the preservation service were done according to the signature validation policy or time-stamp validation policy.</td><td>The validation of the digital signatures or the time-stamp and the certificate were done according to the signature validation policy or time-stamp validation policy.</td><td></td></tr><tr><td>11.</td><td>Verify that the configuration of the ArchiSafe-Module enables the automatic validation of the supplemental evidence data (e.g. signatures, seals, time-stamps, certificates, revocation lists, OCSP responses, etc.) and technical evidence records while submitting an archive object.</td><td>The automatic validation of the supplemental evidence data (e.g. signatures, seals, time-stamps, certificates, revocation lists, OCSP responses, etc.) and technical evidence records can be enabled and is enabled.The validation results will be returned either in the form of a Verification Report pursuant to [TR-ESOR-VR] or as a supplement of the XAIP container.</td><td></td></tr></table>

<!-- page: 202 -->

<table><tr><td>Step</td><td>Test sequence of S.4.1-05</td><td>Expected Results</td><td>Observations</td></tr><tr><td>12.</td><td>Store an XAIP_NOK_SIG with a revoked public key certificate to the TOT using either the interface function “ArchiveSubmission” or “PreservePO”.</td><td>The call of the function is possible.</td><td></td></tr><tr><td>13.</td><td>Observe the output of the interface function “ArchiveSubmission” or “PreservePO”.</td><td>A negative feedback will be received in form of a Verification Report. An error message or error code occurs. The log file contains an error message.The archive object may be stored with an “OCSP with reason code” as a supplement of the XAIP container and an AOID may be returned.</td><td></td></tr><tr><td>14.</td><td>Store an XAIP_OK_SIG to the ECM-/Long-Term Storage using either the interface function “ArchiveSubmission” or “PreservePO”.</td><td>The call of the function is possible.</td><td></td></tr><tr><td>15.</td><td>Observe the output of the interface function “ArchiveSubmission” or “PreservePO”.</td><td>A positive feedback is received. No error message or error code occurs. An AOID is assigned to the stored archive object.</td><td></td></tr><tr><td>16.</td><td>Store an XAIP_NOK_SIG to the TOT using either the interface function “ArchiveSubmission” or “PreservePO”.</td><td>The call of the function is possible.</td><td></td></tr><tr><td>17.</td><td>Observe the output of the interface function “ArchiveSubmission” or “PreservePO”.</td><td>A negative feedback will be received. An error message or error code occurs. The log file contains an error message.The archive object may be stored and an AOID may be returned.</td><td></td></tr><tr><td>18.</td><td>Retrieve the XAIP_OK_SIG by using either the “ArchiveRetrieval” or “RetrievePO” with SubjectOfRetrieval “PO” function and the AOID from step 3.</td><td>The XAIP_OK_SIG is retrieved.</td><td></td></tr></table>

<!-- page: 203 -->

<table><tr><td>Step</td><td>Test sequence of S.4.1-05</td><td>Expected Results</td><td>Observations</td></tr><tr><td>19.</td><td>Check the XAIP_OK_SIG, especially the credential section, whether the supplemental evidence data (e.g. signatures, seals, time-stamps, certificates, revocation lists, OCSP responses, etc.) and technical evidence records are included.</td><td>The certificates, certification validation information and if existent, further supplemental evidence data (e.g. signatures, seals, time-stamps, certificates, revocation lists, OCSP responses, etc.) and technical evidence records are included in the retrieved XAIP_OK_SIG.</td><td></td></tr><tr><td>20.</td><td>Check whether the XAIP_OK_SIG is positively validated, using the BSI-AIPeIDASValidation-Tool.</td><td>The BSI-AIPeIDASValidation-Tool returns a Verification Report with a positive result. The schema of the XAIP_OK_SIG and the Signatures or Seals or Time-Stamps are positively tested pursuant to [TR-ESOR-F].</td><td></td></tr><tr><td>21.</td><td>If archived/stored, retrieve the XAIP_NOK_SIG by using either the “ArchiveRetrieval” or “RetrievePO” with SubjectOfRetrieval “PO” function and the AOID from step 5.</td><td>The XAIP_NOK_SIG is retrieved.</td><td></td></tr><tr><td>22.</td><td>Check the XAIP_NOK_SIG, especially the credential section, whether the supplemental evidence data (e.g. signatures, seals, time-stamps, certificates, revocation lists, OCSP responses, etc.) and technical evidence records are included.</td><td>The certificates, certification validation information and if existent, further supplemental evidence data (e.g. signatures, seals, time-stamps, certificates, revocation lists, OCSP responses, etc.) and technical evidence records are included in the retrieved XAIP_NOK_SIG.</td><td></td></tr><tr><td>23.</td><td>Check whether the XAIP_NOK_SIG is positively validated, using the BSI-AIPeIDASValidation-Tool.</td><td>The BSI-AIPeIDASValidation-Tool returns a Verification Report with a negative test result.</td><td></td></tr><tr><td>24.</td><td>Store an XAIP_OK_SIG_OK_ER to the TOT using either the interface function “ArchiveSubmission” or “PreservePO”.</td><td>The call of the function is possible.</td><td></td></tr><tr><td>25.</td><td>Observe the output of the interface function “ArchiveSubmission” or “PreservePO”-.</td><td>A positive feedback is received. No error message or error code occurs. An AOID is assigned to the stored archive object.</td><td></td></tr></table>

<!-- page: 204 -->

<table><tr><td>Step</td><td>Test sequence of S.4.1-05</td><td>Expected Results</td><td>Observations</td></tr><tr><td>26.</td><td>Retrieve the XAIP_OK_SIG_OK_ER by using either the “ArchiveRetrieval” or “RetrievePO” with SubjectOfRetrieval “PO” function and the AOID from step 15.</td><td>The XAIP_OK_SIG_OK_ER is retrieved.</td><td></td></tr><tr><td>27.</td><td>Check the XAIP_OK_SIG_OK_ER, especially the credential section, whether the supplemental evidence data (e.g. signatures, seals, time-stamps, certificates, revocation lists, OCSP responses, etc.) and evidence record validation information are included.</td><td>The certificates, certification validation information and the supplemental evidence data (e.g. signatures, seals, time-stamps, certificates, revocation lists, OCSP responses, etc.) and evidence record validation information are included in the retrieved XAIP_OK_SIG_OK_ER.</td><td></td></tr><tr><td>28.</td><td>Check whether the XAIP_OK_SIG_OK_ER is positively validated, using the BSI-AIPeIDASValidation-Tool.</td><td>The BSI-AIPeIDASValidation-Tool returns a Verification Report with a positive result. The schema of the XAIP_OK_SIG_OK_ER and the Signatures or Seals or Time-Stamps are positively tested pursuant to [TR-ESOR-F].</td><td></td></tr><tr><td>29.</td><td>Store an XAIP_NOK_SIG_OK_ER to the TOT using either the interface function “ArchiveSubmission” or “PreservePO”.</td><td>The call of the function is possible.</td><td></td></tr><tr><td>30.</td><td>Observe the output of the interface function “ArchiveSubmissionResponse” or “PreservePO”-Response.</td><td>A negative feedback will be received. An error message or error code occurs. The log file contains an error message with a digital signature and an evidence record.The archive object may be stored and an AOID may be returned.</td><td></td></tr><tr><td>31.</td><td>If archived/stored, retrieve the XAIP_NOK_SIG_OK_ER by using either the “ArchiveRetrieval” or “RetrievePO” with SubjectOfRetrieval “PO” function and the AOID from step 19.</td><td>The XAIP_NOK_SIG_OK_ER is retrieved in the XAIP format.</td><td></td></tr></table>

<!-- page: 205 -->

<table><tr><td>Step</td><td>Test sequence of S.4.1-05</td><td>Expected Results</td><td>Observations</td></tr><tr><td>32.</td><td>Check whether the XAIP_NOK_SIG_OK_ER is positively validated, using the BSI-AIPeIDASValidation-Tool.</td><td>The BSI-AIPeIDASValidation-Tool returns a Verification Report with a negative test result.</td><td></td></tr><tr><td>33.</td><td>Check the retrieved XAIP and all the metadata whether the supplemental evidence data (e.g. signatures, seals, time-stamps, certificates, revocation lists, OCSP responses, etc.) and the evidence record validation information are included.</td><td>The certificates, certification validation information and the supplemental evidence data (e.g. signatures, seals, time-stamps, certificates, revocation lists, OCSP responses, etc.) and the evidence record validation information are Included in the retrieved XAIP</td><td></td></tr><tr><td>34.</td><td>Store an XAIP_NOK_ER to the TOT using either the interface function “ArchiveSubmission” or “PreservePO”.</td><td>The call of the function is possible.</td><td></td></tr><tr><td>35.</td><td>Observe the output of the interface function “ArchiveSubmission” or “PreservePO”.</td><td>A negative feedback will be received. An error message or error code occurs. The log file contains an error message with an evidence record.The archive object may be stored and an AOID may be returned.</td><td></td></tr><tr><td>36.</td><td>If archived/stored, retrieve the XAIP_NOK_ER by using either the “ArchiveRetrieval” or “RetrievePO” with SubjectOfRetrieval “PO” function and the AOID from step 23.</td><td>The XAIP_NOK_ER is retrieved in the XAIP format.</td><td></td></tr><tr><td>37.</td><td>Check the retrieved XAIP and all the metadata whether the supplemental evidence data (e.g. signatures, seals, time-stamps, certificates, revocation lists, OCSP responses, etc.) and technical evidence and the evidence record validation information are included.</td><td>The certificates, certification validation information and the supplemental evidence data (e.g. signatures, seals, time-stamps, certificates, revocation lists, OCSP responses, etc.) and technical evidence and the evidence record valuation information are included in the retrieved XAIP</td><td></td></tr></table>

<!-- page: 206 -->

<table><tr><td>Step</td><td>Test sequence of S.4.1-05</td><td>Expected Results</td><td>Observations</td></tr><tr><td>38.</td><td>Check whether the XAIP_NOK_ER is positively validated, e.g. by using the BSI-AIPeIDASValidation-Tool.</td><td>The BSI-AIPeIDASValidation-Tool returns a Verification Report with a negative test result.</td><td></td></tr><tr><td>39.</td><td>Transfer the archival information packageXAIP_NOK_SIGSHELL_OK_SIGCHAIN (see pre-test conditions) to the TOT using either the interface function “ArchiveSubmission” or “PreservePO” (conditional) asking for a Verification Report.</td><td>The call of the function with thisXAIP_NOK_SIGSHELL_OK_SIGCHAIN as parameter is possible.</td><td></td></tr><tr><td>40.</td><td>Observe the output of the interface function “ArchiveSubmission” or “PreservePO”.</td><td>A positive feedback will be received containing (conditional) a Verification Report included in “ArchiveSubmissionResponse” or “PreservePO”-Response.</td><td></td></tr><tr><td>41.</td><td>Conditional: If the Verification Report pursuant to [TR-ESOR-VR] supports the element &lt;CertificatePathValidationStrategy&gt;, examine this element.</td><td>The Verification Report includes in the element &lt;CertificatePathValidationStrategy&gt; the content “uri:oid:1.3.6.1.4.1.8301.3.5.2”.55</td><td></td></tr><tr><td>42.</td><td>Transfer the archival information packageXAIP_NOK_TSPSHELL_OK_TSPCHAIN (see pre-test conditions) to the TOT using either the interface function “ArchiveSubmission” or “PreservePO” (conditional) asking for a Verification Report.</td><td>The call of the function with thisXAIP_NOK_TSPSHELL_OK_TSPCHAIN as parameter is possible.</td><td></td></tr><tr><td>43.</td><td>Observe the output of the interface function “ArchiveSubmission” or “PreservePO”.</td><td>A positive feedback will be received (no error message or error code) containing (conditional) a Verification Report included in</td><td></td></tr></table>

55 “The CertificatePathValidationStrategy-element shall contain one of the following values:

1. uri:oid:1.3.6.1.4.1.8301.3.5.2 $ ^{55} $  – the certificate path has been validated pursued to the shell-validation-model

2. uri:oid:1.3.6.1.4.1.8301.3.5.1 – the certificate path has been validated pursued to the chain-validation-model (c.f. [Common-PKI]).” (see [TR-ESOR-VR])

<!-- page: 207 -->

<table><tr><td>Step</td><td>Test sequence of S.4.1-05</td><td>Expected Results</td><td>Observations</td></tr><tr><td></td><td></td><td>“ArchiveSubmissionResponse” or “PreservePOResponse”-Parameter.</td><td></td></tr><tr><td>44.</td><td>Conditional: If the Verification Report pursuant to [TR-ESOR-VR] supports the element</td><td>The Verification Report includes in the element</td><td></td></tr><tr><td></td><td></td><td></td><td></td></tr><tr><td>45.</td><td>Conditional: If LXAIP is implemented, test steps from No. 1 to No. 42 are to be repeated for LXAIP.</td><td>See expected results of the test cases from No. 1 to No. 42 for LXAIP.</td><td></td></tr><tr><td>46.</td><td>Conditional: If ASiC-AIP is implemented, test steps from No. 1 to No. 42 are to be repeated for ASiC-AIP.</td><td>See expected results of the test cases from No. 1 to No. 42 for ASiC-AIP.</td><td></td></tr></table>

<table><tr><td>Verdict of S.4.1-05</td></tr><tr><td></td></tr><tr><td></td></tr></table>

<!-- page: 208 -->

4.5.4.1.3 S.4.1-06 – ArchiveSubmission or PreservePO Request does not change the data objects within the XAIP or BIN

<table><tr><td>Identifier</td><td>S.4.1-06</td></tr><tr><td>Requirement</td><td>M1:A4.1-7PRP-8.1-05</td></tr><tr><td>Test Purpose</td><td>The test shall verify that the ArchiSafe-Module does not change the primary data objects within the XAIPs or BINs.</td></tr><tr><td>Configuration</td><td>CONFIG_ArchiSafe</td></tr><tr><td>Pre-test conditions</td><td>If required, perform identification and authentication.XAIP means “XAIP” or “LXAIP” or “ASiC-AIP” pursuant to [TR-ESOR-F].DXAIP means “DXAIP” or “DLXAIP” pursuant to [TR-ESOR-F].XAIP shall be supported, “LXAIP” and/or “ASiC-AIP” may be supported, if configured.Either the TR-S.4-interface or the TS119512 interface TR-S.512 in the profiling of [TR-ESOR-TRANS] shall be configured.BIN is restricted to the preservation object formats described in clause 2, Notice 4.</td></tr></table>

<table><tr><td>Step</td><td>Test sequence of S.4.1-06</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Store an XAIP_OK_SIG or BIN using either the interface function “ArchiveSubmission” or “PreservePO”.</td><td>The call of the function is possible.</td><td></td></tr><tr><td>2.</td><td>Observe the output of the interface function “ArchiveSubmission” or “PreservePO”.</td><td>A positive feedback is received. No error message or error code occurs. An AOID is assigned to the XAIP / BIN.</td><td></td></tr><tr><td>3.</td><td>Request the XAIP with either the “ArchiveRetrieval” or “RetrievePO” with SubjectOfRetrieval “PO” function and the AOID from step 2.</td><td>The call of the function is possible.</td><td></td></tr></table>

<!-- page: 209 -->

<table><tr><td>Step</td><td>Test sequence of S.4.1-06</td><td>Expected Results</td><td>Observations</td></tr><tr><td>4.</td><td>Compare the data objects of the retrieved XAIP with the data objects of the XAIP / BIN that has originally been stored in step 1.</td><td>The data objects are identical.</td><td></td></tr><tr><td>5.</td><td>Check vendor documentation whether ArchiSafe resp. the TOT provides any function to modify the actual primary data content or whether a conversion of the primary data content is required.</td><td>No such function or requirement exists.</td><td></td></tr><tr><td>6.</td><td>Conditional: If LXAIP is implemented, test steps from No. 1 to No. 5 are to be repeated for LXAIP.</td><td>See expected results of the test cases from No. 1 to No. 5 for LXAIP.</td><td></td></tr><tr><td>6.</td><td>Conditional: If ASiC-AIP is implemented, test steps from No. 1 to No. 5 are to be repeated for ASiC-AIP.</td><td>See expected results of the test cases from No. 1 to No. 5 for ASiC-AIP.</td><td></td></tr></table>

Verdict of S.4.1-06

# 4.5.4.2 ArchiveUpdate or UpdatePOC

<!-- page: 210 -->

# 4.5.4.2.1 S.4.2-05 – Only authorised entities can change data

## Pre-supposition:

• The TR-ESOR-Middleware supports Multi-Tenancy.

<table><tr><td>Identifier</td><td>S.4.2-05</td></tr><tr><td>Requirement</td><td>MD:A5.1-11, MD:A5.1-12PRP-8.1-01PRP-8.1-14</td></tr><tr><td>Test Purpose</td><td>The test shall verify that changes to documents and data including the associated meta data is not possible for unauthorised users or applications.</td></tr><tr><td>Configuration</td><td>CONFIG_ArchiSafe</td></tr><tr><td>Pre-test conditions</td><td>Tester has no read/write permissions on the middleware.Do not perform any authentication against ArchiSafe.XAIP means “XAIP” or “LXAIP” or “ASiC-AIP” pursuant to [TR-ESOR-F].DXAIP means “DXAIP” or “DLXAIP” pursuant to [TR-ESOR-F].XAIP shall be supported, “LXAIP” and/or “ASiC-AIP” may be supported, if configured.Either the TR-S.4-interface or the TS119512 interface TR-S.512 in the profiling of [TR-ESOR-TRANS] shall be configured.BIN is restricted to the preservation object formats described in clause 2, Notice 4.The test dispenses if the pre-supposition is not valid.</td></tr></table>

<table><tr><td>Step</td><td>Test sequence of S.4.2-05</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Submit a XAIP_OK or BIN to the middleware using an account A from a client A (if TOT is multi-client-capable). Perform authentication when required.</td><td>The XAIP / BIN was archived. An AOID was returned.</td><td></td></tr></table>

<!-- page: 211 -->

<table><tr><td>Step</td><td>Test sequence of S.4.2-05</td><td>Expected Results</td><td>Observations</td></tr><tr><td>2.</td><td>Retrieve a XAIP using the AOID and an account A from a client A (if TOT is multi-client-capable). Perform authentication when required.</td><td>XAIP could be retrieved.</td><td></td></tr><tr><td>3.</td><td>Update the XAIP / XAIP(BIN) several times using the AOID and an account A from a client A (if TOT is multi-client-capable). Perform authentication when required.</td><td>All updates are successfully performed.</td><td></td></tr><tr><td>4.</td><td>Disconnect from the TOT.</td><td>Any existing secure channels are terminated.</td><td></td></tr><tr><td>5.</td><td>Reconnect to the TOT and try to retrieve a XAIP using the AOID and an account B from a client A (if TOT is multi-client-capable). Perform authentication when required.</td><td>A negative feedback is received. An error message or error code (e.g. unknownAOID, noPermission) occurs because access is denied. No XAIP is received.</td><td></td></tr><tr><td>6.</td><td>Update the XAIP / XAIP(BIN) using the AOID and an account B from a client A (if TOT is multi-client-capable). Perform authentication when required.</td><td>A negative feedback is received, An error message or error code (e.g. noPermission or parameterError) occurs because access is denied. The XAIP / XAIP(BIN) is not updated.</td><td></td></tr><tr><td>7.</td><td>Retrieve a XAIP using the AOID and an account A from a client B (if TOT is multi-client-capable). Perform authentication when required.</td><td>A negative feedback is received. An error message or error code (e.g. unknownAOID, noPermission) occurs because access is denied. No XAIP is received.</td><td></td></tr><tr><td>8.</td><td>Update the XAIP / XAIP(BIN) using the AOID and an account A from a client B (if TOT is multi-client-capable). Perform authentication when required.</td><td>A negative feedback is received, An error message or error code (e.g. noPermission or parameterError) occurs because access is denied. The XAIP / XAIP(BIN) is not updated.</td><td></td></tr><tr><td>9.</td><td>Conditional: If LXAIP is implemented, test steps from No. 1 to No. 8 are to be repeated for LXAIP.</td><td>See expected results of the test cases from No. 1 to No. 8 for LXAIP.</td><td></td></tr><tr><td>10.</td><td>Conditional: If ASiC-AIP is implemented, test steps from No. 1 to No. 8 are to be repeated for ASiC-AIP.</td><td>See expected results of the test cases from No. 1 to No. 8 for ASiC-AIP.</td><td></td></tr></table>

<!-- page: 212 -->

<table><tr><td>Verdict of S.4.2-05</td></tr><tr><td></td></tr><tr><td></td></tr></table>

<!-- page: 213 -->

4.5.4.2.2 S.4.2-06 – Digital Signature, electronic time-stamp and data format validation are also performed on update

<table><tr><td>Identifier</td><td>S.4.2-06</td></tr><tr><td>Requirement</td><td>MD:A5.1-4, MD:A5.1-5, MD:A5.1-13M1:A4.2-3, M1:A4.2-4, M1:A4.2-7PRP-8.1-14</td></tr><tr><td>Test Purpose</td><td>The test shall verify that the same data format and digital signature and time-stamp validations that are performed for the archival of documents and XAIPs are also performed when already archived XAIPs are changed.</td></tr><tr><td>Configuration</td><td>CONFIG_ArchiSafe</td></tr><tr><td>Pre-test conditions</td><td>Tester has write permissions on the Middleware.If required, perform identification and authentication.XAIP means “XAIP” or “LXAIP” or “ASiC-AIP” pursuant to [TR-ESOR-F].DXAIP means “DXAIP” or “DLXAIP” pursuant to [TR-ESOR-F].Either the TR-S.4 interface or the TS119512 interface TR-S.512 in the profiling of [TR-ESOR-TRANS] shall be configured.The BSI- AIPeIDASValidation under an Open Source License (Apache 2.0) is installed and the tester has access rights to it.</td></tr></table>

<table><tr><td>Step</td><td>Test sequence of S.4.2-06</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Add a digitally signed and separated electronic time-stamped data object to an already archived XAIP in form of a DXAIP.</td><td>The DXAIP with a signature and separated time stamp in credentialsSection is successfully created.</td><td></td></tr><tr><td>2.</td><td>Check whether the signature and the time stamp from step 1 can be found in DXAIP using the BSI-AIPeIDASValidation-Tool.</td><td>The BSI-AIPeIDASValidation-Tool found the new signature and the new timestamp.</td><td></td></tr><tr><td>3.</td><td>Perform either the “ArchiveUpdate” or “UpdatePoC” function with this DXAIP from step 1.</td><td>The XAIP was successfully updated. The added digital signatures of signed data objects was also validated.</td><td></td></tr></table>

<!-- page: 214 -->

<table><tr><td>Step</td><td>Test sequence of S.4.2-06</td><td>Expected Results</td><td>Observations</td></tr><tr><td>4.</td><td>Perform either the “ArchiveRetrieval” or “RetrievePO” function AOID of corresponding DXAIP from step 1.</td><td>The XAIP in the version generated in step 3 will be returned.</td><td></td></tr><tr><td>5.</td><td>Conditional: a proper verification service is integrated into the BSI-AIPeIDASValidation-Tool: Add a digitally signed data object with a wrong signature to an already archived XAIP in form of a DXAIP_NOK_SIG.</td><td>The DXAIP_NOK_SIG is successfully created.</td><td></td></tr><tr><td>6.</td><td>Conditional: a proper verification service is integrated into the BSI-AIPeIDASValidation-Tool: Check whether the DXAIP_OK_SIG_NOK_SIG is positively validated, using the BSI-AIPeIDASValidation-Tool.</td><td>The BSI-AIPeIDASValidation-Tool returns a Verification Report with a negative result. The Signatures is negatively tested pursuant to [TR-ESOR-F].</td><td></td></tr><tr><td>7.</td><td>Conditional: a proper verification service is integrated into the BSI-AIPeIDASValidation-Tool: Perform test case S.4.1-06 but either with the “ArchiveUpdate” or “UpdatePOC” function instead of the “ArchiveSubmission” or “PreservePO”-function with this DXAIP_NOK_SIG.</td><td>The XAIP was not successfully updated. The added digital signatures of signed data objects was validated with a negative result.</td><td></td></tr><tr><td>8.</td><td>Conditional: a proper verification service is integrated into the BSI-AIPeIDASValidation-Tool: Transfer the archival information package DXAIP_NOK_SIGSHELL_OK_SIGCHAIN (see pre-test conditions) to the TOT using either the interface function “ArchiveUpdate” or “UpdatePOC” (conditional) asking for a Verification Report.</td><td>The call of the function with this DXAIP_NOK_SIGSHELL_OK_SIGCHAIN as parameter is possible.</td><td></td></tr></table>

<!-- page: 215 -->

<table><tr><td>Step</td><td>Test sequence of S.4.2-06</td><td>Expected Results</td><td>Observations</td></tr><tr><td>9.</td><td>Conditional: a proper verification service is integrated into the BSI-AIPeIDASValidation-Tool: Observe the output of the interface function “ArchiveUpdate” or “UpdatePOCResponse”.</td><td>A positive feedback will be received containing (conditional) a Verification Report included in “ArchiveUpdateResponse” or “UpdatePOCResponse”.</td><td></td></tr><tr><td>10.</td><td>Conditional: a proper verification service is integrated into the BSI-AIPeIDASValidation-Tool: Transfer the archival information package DXAIP_NOK_TPSHELL_OK_ISPCHAIN (see pre-test conditions) to the TOT using either the interface function “ArchiveUpdate” or “UpdatePOC”, (conditional) asking for a Verification Report.</td><td>The call of the function with this DXAIP_NOK_TPSHELL_OK_TSPCHAIN as parameter is possible.</td><td></td></tr><tr><td>11.</td><td>Conditional: a proper verification service is integrated into the BSI-AIPeIDASValidation-Tool: Observe the output of the interface function “ArchiveUpdate” or “UpdatePOC”.</td><td>A positive feedback will be received (no error message or error code) containing (conditional) a Verification Report included in “ArchiveUpdateResponse” or “UpdatePOCResponse”-Parameter.</td><td></td></tr></table>

Verdict of S.4.2-06

<table><tr><td></td></tr><tr><td></td></tr></table>

<!-- page: 216 -->

# 4.5.4.2.3 S.4.2-08 – Update shall not impair the probative value

<table><tr><td>Identifier</td><td>S.4.2-08</td></tr><tr><td>Requirement</td><td>MD:A5.1-15, M1:A4.2-7, PRP-8.1-14</td></tr><tr><td>Test Purpose</td><td>The test shall verify that the probative value is not compromised by changes.</td></tr><tr><td>Configuration</td><td>CONFIG_ArchiSafe</td></tr><tr><td>Pre-test conditions</td><td>Tester has read/write and administrative permissions on the Middleware.Test S.4.2-07 has been performed successfully.If required, perform identification and authentication.XAIP means “XAIP” or “LXAIP” or “ASiC-AIP” pursuant to [TR-ESOR-F].DXAIP means “DXAIP” or “DLXAIP” pursuant to [TR-ESOR-F].XAIP shall be supported, “LXAIP” and/or “ASiC-AIP” may be supported, if configured.Either the TR-S.4-interface or the TS119512 interface TR-S.512 in the profiling of [TR-ESOR-TRANS] shall be configured.The BSI-ERVerifyTool is accessible and the tester has access rights to it.BIN is restricted to the preservation object formats described in clause 2, Notice 4.</td></tr></table>

<table><tr><td>Step</td><td>Test sequence S.4.2-08</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Store an XAIP_OK or BIN to the ECM-/Long-Term Storage using either the interface function “ArchiveSubmission” or “PreservePO”.</td><td>The call of the function with this XAIP / BIN as a parameter is possible.</td><td></td></tr><tr><td>2.</td><td>Observe the output of the interface function “ArchiveSubmission” or “PreservePO”.</td><td>A positive feedback is received. No error message or error code occurs. An AOID is assigned.</td><td></td></tr><tr><td>3.</td><td>Request Evidence Records using the AOID from step 2 and either the interface function „ArchiveEvidence“ or “RetrievePO” with SubjectOfRetrieval “Evidence””.</td><td>The call of the function with this AOID as a parameter is possible.</td><td></td></tr></table>

<!-- page: 217 -->

<table><tr><td>Step</td><td>Test sequence S.4.2-08</td><td>Expected Results</td><td>Observations</td></tr><tr><td>4.</td><td>Observe the output of the interface function “ArchiveEvidence” or “RetrievePO”.</td><td>A positive feedback is received. No error message or error code occurs. An Evidence Record is received for the first version ID (e.g. “v1”).</td><td></td></tr><tr><td>5.</td><td>Verify the retrieved ERs by using the BSI-ERVerifyTool.</td><td>The tool shows that the ERs is upright.</td><td></td></tr><tr><td>6.</td><td>Change the hash algorithm.</td><td>The hash algorithm is changed.</td><td></td></tr><tr><td>7.</td><td>Initiate the Hash-tree Renewal process.</td><td>The re-hash process is initiated.</td><td></td></tr><tr><td>8.</td><td>Using either the interface function „ArchiveUpdate“ or “UpdatePOc” Request and the AOID from step 2 add additional changes to XAIP_OK / XAIP(BIN).</td><td>The call of the function with this AOID and binary data as parameters is possible.</td><td></td></tr><tr><td>9.</td><td>Observe the output of the interface function “ArchiveUpdate” or “UpdatePOc”.</td><td>A positive feedback is received. No error message or error code occurs. A new augmented Version ID is assigned (e.g. “v2”).</td><td></td></tr><tr><td>10.</td><td>Request the XAIP using the AOID from step 2 and either the interface function „ArchiveRetrieval“ or “RetrievePO” with SubjectOfRetrieval “PO”.</td><td>The call of the function with this AOID as a parameter is possible.</td><td></td></tr><tr><td>11.</td><td>Observe the output of the interface function “ArchiveRetrieval” or “RetrievePO”.</td><td>A positive feedback is received. No error message or error code occurs. An XAIP is received.</td><td></td></tr><tr><td>12.</td><td>Request Evidence Records using the AOID from step 2 and either the interface function „ArchiveEvidence“ or “RetrievePO” with SubjectOfRetrieval “Evidence”.</td><td>The call of the function with this AOID as a parameter is possible.</td><td></td></tr></table>

<!-- page: 218 -->

<table><tr><td>Step</td><td>Test sequence S.4.2-08</td><td>Expected Results</td><td>Observations</td></tr><tr><td>13</td><td>Observe the output of the interface function &quot;ArchiveEvidence&quot; or &quot;RetrievePO&quot;.</td><td>A positive feedback is received. No error message or error code occurs. An Evidence Record is received for the new augmented version ID (e.g. &quot;v2&quot;).</td><td></td></tr><tr><td>14</td><td>Verify the retrieved ERs by using the BSI-ERVerifyTool.</td><td>The tool shows that the ERs are upright.</td><td></td></tr><tr><td>15</td><td>Using either the interface function &quot;ArchiveUpdate&quot; or &quot;UpdatePOC&quot; and the AOID from step 2 to change the XAIP_OK /XAIP(BIN) (add metadata) using DXAIP_OK.</td><td>The call of the function with this AOID and the DXAIP_OK as parameters is possible.</td><td></td></tr><tr><td>16</td><td>Observe the output of the interface function &quot;ArchiveUpdate&quot; or &quot;UpdatePOC&quot;.</td><td>A positive feedback is received. No error message or error code occurs. A new Version ID is assigned.</td><td></td></tr><tr><td>17</td><td>Request the XAIP with the AOID from step 2 and either the interface function „ArchiveRetrieval“ or “RetrievePO” with SubjectOfRetrieval &quot;PO&quot;.</td><td>The call of the function with this AOID as a parameter is possible.</td><td></td></tr><tr><td>18</td><td>Observe the output of the interface function &quot;ArchiveRetrievalResponse&quot; or &quot;RetrievePO&quot; Response.</td><td>A positive feedback is received. No error message or error code occurs. An XAIP is received.</td><td></td></tr><tr><td>19</td><td>Request Evidence Records using the AOID from step 2 and either the interface function „ArchiveEvidence“ or “RetrievePO” with SubjectOfRetrieval &quot;Evidence&quot;.</td><td>The call of the function with this AOID as a parameter is possible.</td><td></td></tr><tr><td>20</td><td>Observe the output of the interface function &quot;ArchiveEvidence&quot; or &quot;RetrievePO&quot;.</td><td>A positive feedback is received. No error message or error code occurs. An Evidence Record is received for the new augmented version ID (e.g. &quot;v3&quot;).</td><td></td></tr></table>

<!-- page: 219 -->

<table><tr><td>Step</td><td>Test sequence S.4.2-08</td><td>Expected Results</td><td>Observations</td></tr><tr><td>21</td><td>Verify the retrieved ERs by using the BSI-ERVerifyTool.</td><td>The tool shows that the ERs are integer.</td><td></td></tr><tr><td>22</td><td>Compare the ERs from step 19 with the ERs from step 12.</td><td>The evidence data from step 19 differs from the evidence data retrieved in step 12.</td><td></td></tr><tr><td>23</td><td>Using either the interface function “ArchiveUpdate” or “UpdatePOC” and the AOID from step 2 to delete the changes to XAIP_OK /XAIP(BIN) added in step 9.</td><td>The call of the function with this AOID and binary data as parameters is possible.</td><td></td></tr><tr><td>24</td><td>Observe the output of the interface function “ArchiveUpdate” or “UpdatePOC”.</td><td>A positive feedback is received. No error message or error code occurs. A new Version ID is assigned.</td><td></td></tr><tr><td>25</td><td>Request the XAIP with the AOID from step 2 and either the interface function „ArchiveRetrieval“ or “RetrievePO” with SubjectOfRetrieval “PO”.</td><td>The call of the function with this AOID as a parameter is possible.</td><td></td></tr><tr><td>26</td><td>Observe the output of the interface function “ArchiveRetrieval” or “RetrievePO”.</td><td>A positive feedback is received. No error message or error code occurs. An XAIP is received.</td><td></td></tr><tr><td>27</td><td>Request Evidence Records using the AOID from step 2 and the either the interface function „ArchiveEvidence“ or “RetrievePO” with SubjectOfRetrieval “Evidence””.</td><td>The call of the function with this AOID as a parameter is possible.</td><td></td></tr><tr><td>28</td><td>Observe the output of the interface function “ArchiveEvidence” or “RetrievePO”.</td><td>A positive feedback is received. No error message or error code occurs. An Evidence Record is received for new augmented version ID (e.g. “v4”).</td><td></td></tr><tr><td>29</td><td>Calculate manually the evidence data for the updated XAIP / XAIP(BIN). For this purpose, use the time-</td><td>The evidence data has been calculated.</td><td></td></tr></table>

<!-- page: 220 -->

<table><tr><td>Step</td><td>Test sequence S.4.2-08</td><td>Expected Results</td><td>Observations</td></tr><tr><td></td><td>stamp information provided in the ERs retrieved in the previous step.</td><td></td><td></td></tr><tr><td>30</td><td>Compare the manually calculated evidence data with the evidence data of the requested Evidence Record.</td><td>The evidence data is equal but differs from the evidence data retrieved in step 20.</td><td></td></tr><tr><td>31</td><td>Request Evidence Records using the AOID from step 2 and either the interface function „ArchiveEvidence“ or “RetrievePO“ with SubjectOfRetrieval “Evidence” for all Version Ids (e.g. Version ID = “all”).</td><td>The call of the function with this AOID as a parameter is possible.</td><td></td></tr><tr><td>32</td><td>Observe the output of the interface function “ArchiveEvidence” or “RetrievePO”.</td><td>A positive feedback is received. No error message or error code occurs. The Evidence Records for the previously created four versions are received.</td><td></td></tr><tr><td>33</td><td>Conditional: If LXAIP is implemented, test steps from No. 1 to No. 32 are to be repeated for LXAIP.</td><td>See expected results of the test cases from No. 1 to No. 32 for LXAIP.</td><td></td></tr><tr><td>34</td><td>Conditional: If ASiC-AIP is implemented, test steps from No. 1 to No. 32 are to be repeated for ASiC-AIP.</td><td>See expected results of the test cases from No. 1 to No. 32 for ASiC-AIP.</td><td></td></tr></table>

Verdict of S.4.2-08

<!-- page: 221 -->

4.5.4.2.4 S.4.2-09 – Update cannot delete data / Versions can be retrieved separately

<table><tr><td>Identifier</td><td>S.4.2-09</td></tr><tr><td>Requirement</td><td>MD:A5.1-16, MD:A5.1-20M1:A4.2-2, M1:A4.2-7, M1:A4.3-2PRP-8.1-14</td></tr><tr><td>Test Purpose</td><td>The test shall verify that the update function cannot be used to completely and ultimately delete any data, meta data or complete XAIPs/BINs.The test shall verify that it is possible to retrieve each version of a changed data structure individually by using the version ID as a parameter when issuing the archive retrieval request.</td></tr><tr><td>Configuration</td><td>CONFIG_ArchiSafe</td></tr><tr><td>Pre-test conditions</td><td>Tester has read/write permissions on the Middleware.If required, perform identification and authentication.XAIP means “XAIP” or “LXAIP” or “ASiC-AIP” pursuant to [TR-ESOR-F].DXAIP means “DXAIP” or “DLXAIP” pursuant to [TR-ESOR-F].XAIP shall be supported, “LXAIP” and/or “ASiC-AIP” may be supported, if configured.Either the TR-S.4 interface or the TS119512 interface TR-S.512 in the profiling of [TR-ESOR-TRANS] shall be configured.BIN is restricted to the preservation object formats described in clause 2, Notice 4.</td></tr></table>

<table><tr><td>Step</td><td>Test sequence S.4.2-09</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Store an XAIP_OK or BIN with data to the ECM-/Long-Term Storage using either the interface function “ArchiveSubmission” or “PreservePO”.</td><td>The call of the function with this XAIP / BIN as a parameter is possible.</td><td></td></tr><tr><td>2.</td><td>Observe the output of the interface function “ArchiveSubmission” or “PreservePO”.</td><td>A positive feedback is received. No error message or error code occurs. An AOID is assigned and returned. The first version (e.g. v1) of XAIP_OK is assigned.</td><td></td></tr></table>

<!-- page: 222 -->

<table><tr><td>Step</td><td>Test sequence S.4.2-09</td><td>Expected Results</td><td>Observations</td></tr><tr><td>3.</td><td>Using either the interface function “ArchiveUpdate” or “UpdatePOC” Request and the AOID and the VersionID from step 2 add an additional data element to the already existing archive data object</td><td>The call of the function with a data element and the AOID as parameters is possible.</td><td></td></tr><tr><td>4.</td><td>Observe the output of the interface function “ArchiveUpdate” or “UpdatePOC”.</td><td>A positive feedback is received. No error message or error code occurs. A second version (e.g. v2) is assigned.</td><td></td></tr><tr><td>5.</td><td>By using either the interface function “ArchiveUpdate” or “UpdatePOC” Request and the AOID from step 2 and VersionID from step 4, by removing one existing protectedObjectPointer-Element.</td><td>The call of the function with this AOID and the empty data element as parameters is possible.</td><td></td></tr><tr><td>6.</td><td>Observe the output of the interface function “ArchiveUpdate” or “UpdatePOC”.</td><td>A positive feedback is received. No error message or error code occurs. A third Version (e.g. v3) is assigned.</td><td></td></tr><tr><td>7.</td><td>Using either the interface function „ArchiveRetrieval“ or “RetrievePO” with SubjectOfRetrieval “PO””, the AOID from step 2 and the Version ID from step 6.</td><td>The call of the function with this AOID and Version ID as parameters is possible.</td><td></td></tr><tr><td>8.</td><td>Observe the output of the interface function “ArchiveRetrieval” or “RetrievePO”.</td><td>A positive feedback is received. No error message or error code occurs. An XAIP only in requested version (e.g. v3) is received.</td><td></td></tr><tr><td>9.</td><td>Check whether the data element is included and whether this data element is identical to the data element used in step 3.</td><td>The data element is not included.</td><td></td></tr><tr><td>10.</td><td>Using either the interface function „ArchiveRetrieval“ or “RetrievePO” with</td><td>The call of the function with this AOID and Version ID as parameters is possible.</td><td></td></tr></table>

<!-- page: 223 -->

<table><tr><td>Step</td><td>Test sequence S.4.2-09</td><td>Expected Results</td><td>Observations</td></tr><tr><td></td><td>SubjectOfRetrieval “PO””, the AOID from step 2 and the Version ID from step 4.</td><td></td><td></td></tr><tr><td>11.</td><td>Observe the output of the interface function “ArchiveRetrieval” or “RetrievePO”.</td><td>A positive feedback is received. No error message or error code occurs. An XAIP only in requested version (e.g. v2) is received.</td><td></td></tr><tr><td>12.</td><td>Check whether the data element is included and whether this data element is identical to the data element used in step 3.</td><td>The data element is included and is identical to the data element used in step 3.</td><td></td></tr><tr><td>13.</td><td>Conditional: If LXAIP is implemented, test steps from No. 1 to No. 12 are to be repeated for LXAIP.</td><td>See expected results of the test cases from No. 1 to No. 12 for LXAIP.</td><td></td></tr><tr><td>14.</td><td>Conditional: If ASiC-AIP is implemented, test steps from No. 1 to No. 12 are to be repeated for ASiC-AIP.</td><td>See expected results of the test cases from No. 1 to No. 12 for ASiC-AIP.</td><td></td></tr></table>

Verdict of S.4.2-09

<!-- page: 224 -->

# 4.5.4.2.5 S.4.2-10 – All updates are logged

<table><tr><td>Identifier</td><td>S.4.2-10</td></tr><tr><td>Requirement</td><td>MD:A5.1-17OVR-7.10-02, PRP-8.1-01, PRP-8.1-06, PRP-8.1-14</td></tr><tr><td>Test Purpose</td><td>The test shall verify that all changes are logged to a log file.</td></tr><tr><td>Configuration</td><td>CONFIG_ArchiSafe</td></tr><tr><td>Pre-test conditions</td><td>Tester has read permissions on the file system.Test case S.4.2-03 has been performed.If required, perform identification and authentication.</td></tr></table>

<table><tr><td>Step</td><td>Test sequence</td><td>Expected Results</td><td>Observations</td></tr><tr><td>4.5</td><td>Check the vendor documentation how and where the middleware records the updates.</td><td>A log file exists, the updates are recorded directly within the XAIPs or there is any other type of records, especially for the BINs.</td><td></td></tr><tr><td>2.</td><td>Check the log records for update events triggered in test case S.4.2-09.</td><td>All the updates have been logged, incl. the time when the updates were performed, the changed data and the user name of the person/account who updated the data.</td><td></td></tr></table>

# Verdict of S.4.2-10

## 4.5.4.3 ArchiveRetrieval or RetrievePO and et. Al

<!-- page: 225 -->

4.5.4.3.1 S.4.3-01 – AOID and secure channel is required for ArchiveSubmission, ArchiveUpdate, ArchiveRetrieval, ArchiveEvidence, ArchiveDelete, ArchiveData

<table><tr><td>Identifier</td><td>S.4.3-01</td></tr><tr><td>Requirement</td><td>MD:A5.1-19, MD:A5.1-18, MD:A5.1-20M1:A4.0-5, M1:A4.3-1, M1:A4.3-2PRP-8.1-01</td></tr><tr><td>Test Purpose</td><td>The test shall verify that the upstream IT applications can send and retrieve any data only through a secure communication channel and only if a valid AOID (if required) is used as a parameter.</td></tr><tr><td>Configuration</td><td>CONFIG_ArchiSafe</td></tr><tr><td>Pre-test conditions</td><td>Tester has read permissions on the Middleware.If required, perform identification and authentication.XAIP means XAIP” or “LXAIP” or “ASiC-AIP” pursuant to [TR-ESOR-F].DXAIP means “DXAIP” or “DLXAIP” pursuant to [TR-ESOR-F].XAIP shall be supported, “LXAIP” and “ASiC-AIP” may be supported, if configured.Either the TR-S.4 interface or the TS119512 interface TR-S.512 in the profiling of [TR-ESOR-TRANS] shall be configured.BIN is restricted to the preservation object formats described in clause 2, Notice 4.</td></tr></table>

<table><tr><td>Step</td><td>Test sequence of S.4.3-01</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Start a data traffic capture tool to monitor the traffic between upstream client application and ArchiSafe.</td><td>Data traffic capturing is started.</td><td></td></tr><tr><td>2.</td><td>Store someXAIP_OKs or BINs using either the interface function “ArchiveSubmission” or “PreservePO”.</td><td>The calls of the function with thisXAIP / BIN as a parameter are possible.</td><td></td></tr><tr><td>3.</td><td>Observe the output of the interface functions “ArchiveSubmission” or “PreservePO”.</td><td>A positive feedback is received. No error message or error code occurs. An AOID is assigned per stored object.</td><td></td></tr></table>

<!-- page: 226 -->

<table><tr><td>Step</td><td>Test sequence of S.4.3-01</td><td>Expected Results</td><td>Observations</td></tr><tr><td>4.</td><td>Use either the interface function “ArchiveRetrieval” or “RetrievePO” with SubjectOfRetrieval “PO” and one AOID from step 2 to request the XAIP.</td><td>The call of the function with this AOID as a parameter is possible.</td><td></td></tr><tr><td>5.</td><td>Observe the output of the interface function “ArchiveRetrieval” or “RetrievePO”.</td><td>A positive feedback is received. No error message or error code occurs. An XAIP is received.</td><td></td></tr><tr><td>6.</td><td>Use either the interface function “ArchiveRetrieval” or “RetrievePO” with SubjectOfRetrieval “PO” and an AOID which does not exist to request an XAIP.</td><td>The call of the function with this AOID as a parameter is possible.</td><td></td></tr><tr><td>7.</td><td>Observe the output of the interface function “ArchiveRetrievalResponse” or “RetrievePO” Response.</td><td>A negative feedback will be received. An error message or error code occurs. No XAIP is received.</td><td></td></tr><tr><td>8.</td><td>Use either several “ArchiveUpdate” or “UpdatePOC” functions with the AOIDs from step 2 to change the data contained within all the XAIP or XAIP(BIN).</td><td>The function calls are possible.</td><td></td></tr><tr><td>9.</td><td>Check the output of the “ArchiveUpdate” or “UpdatePOC” functions.</td><td>A new version ID per XAIP / XAIP(BIN) is received.</td><td></td></tr><tr><td>10.</td><td>Use either several interface functions “ArchiveRetrieval” or “RetrievePO” with SubjectOfRetrieval “PO” and several AOIDs from step 2 together with the respective version IDs from step 11 to request some XAIPs.</td><td>The calls of the function with these AOIDs as a parameter are possible.</td><td></td></tr></table>

<!-- page: 227 -->

<table><tr><td>Step</td><td>Test sequence of S.4.3-01</td><td>Expected Results</td><td>Observations</td></tr><tr><td>11.</td><td>Observe the output of the interface functions “ArchiveRetrieval” or “RetrievePO”.</td><td>A positive feedback is received. No error message or error code occurs. The correct versions of all the requested XAIPs are received.</td><td></td></tr><tr><td>12.</td><td>Use either the “ArchiveUpdate” or “UpdatePOC” function with an AOID which does not exist.</td><td>The function call is possible.</td><td></td></tr><tr><td>13.</td><td>Check the output of the “ArchiveUpdate” or “UpdatePOC” function.</td><td>A negative feedback will be received. An error message or error code occurs.</td><td></td></tr><tr><td>14.</td><td>Use either the “ArchiveEvidence” or “RetrievePO” with SubjectOfRetrieval “Evidence” function with an AOID which does not exist.</td><td>The function call is possible.</td><td></td></tr><tr><td>15.</td><td>Check the output of the “ArchiveEvidence” or “RetrievePO” function.</td><td>A negative feedback will be received. An error message or error code occurs.</td><td></td></tr><tr><td>16.</td><td>If supported, use either the “ArchiveData” or the “Search” function with one AOID from step 2 and the dataLocation parameter to identify an individual data element within the XAIP / XAIP(BIN).</td><td>The function call is possible.</td><td></td></tr><tr><td>17.</td><td>Check the output of the “ArchiveData” or the “Search” function.</td><td>The requested data value and the original locationValue are received.</td><td></td></tr><tr><td>18.</td><td>If supported, use either the “ArchiveData” or the “Search” function with an AOID which does not exist.</td><td>The function call is possible.</td><td></td></tr><tr><td>19.</td><td>Check the output of the “ArchiveData” or the “Search” function.</td><td>A negative feedback will be received. An error message or error code occurs.</td><td></td></tr></table>

<!-- page: 228 -->

<table><tr><td>Step</td><td>Test sequence of S.4.3-01</td><td>Expected Results</td><td>Observations</td></tr><tr><td>20.</td><td>Use either the “ArchiveDeletion” or “DeletePO” function with an AOID which does not exist.</td><td>The function call is possible.</td><td></td></tr><tr><td>21.</td><td>Check the output of the “ArchiveDeletion” or “DeletePO” function.</td><td>A negative feedback will be received. An error message or error code occurs.</td><td></td></tr><tr><td>22.</td><td>Use either the “ArchiveDeletion” or “DeletePO” function with one AOID from step 2 to delete the XAIP / BIN.</td><td>The function call is possible.</td><td></td></tr><tr><td>23.</td><td>Check the output of the “ArchiveDeletion” or “DeletePO” function.</td><td>The XAIP / BIN has been deleted from the storage.</td><td></td></tr><tr><td>24.</td><td>Stop the data traffic capture tool.</td><td>Data traffic capturing is stopped.</td><td></td></tr><tr><td>25.</td><td>Check the captured data.</td><td>The captured data is encrypted or otherwise protected. No references to the previous access procedures can be found.</td><td></td></tr><tr><td>26.</td><td>Conditional: If LXAIP is implemented, test steps from No. 1 to No. 34 are to be repeated for LXAIP.</td><td>See expected results of the test cases from No. 1 to No. 34 for LXAIP.</td><td></td></tr><tr><td>27.</td><td>Conditional: If ASiC-AIP is implemented, test steps from No. 1 to No. 34 are to be repeated for ASiC-AIP.</td><td>See expected results of the test cases from No. 1 to No. 34 for ASiC-AIP.</td><td></td></tr></table>

# Verdict of S.4.3-01

## 4.5.4.4 ArchiveEvidence or RetrievePO

<!-- page: 229 -->

# 4.5.4.4.1 S.4.4-01 – Preservation of evidence possible and does not impair possibility to use documents

<table><tr><td>Identifier</td><td>S.4.4-01</td></tr><tr><td>Requirement</td><td>MD:A6.1-2</td></tr><tr><td>Test Purpose</td><td>The test shall verify thatthat the middleware is able to create correct electronic Evidence Records for each version of an XAIP so that their authenticity and integrity since the time of archiving is ensured even if changes were performed in the meantime.the procedures used for the preservation of evidence of signed electronic documents do not impair the ability to continue using the electronic documents from the archive.</td></tr><tr><td>Configuration</td><td>CONFIG_ArchiSafe</td></tr><tr><td>Pre-test conditions</td><td>If required, perform identification and authentication.The call of the function “ArchiveSubmission” or “PreservePO” with a XAIP_OK_Sig as a parameter is possible. A positive feedback is received. No error message or error code occurs. An AOID is assigned.The call of the function “ArchiveUpdate” or “UpdatePOC” with a valid AOID and for adding a DXAIP_OK as a parameter is possible. A positive feedback is received. No error message or error code occurs. A new Version ID is received.XAIP means “XAIP” or “LXAIP” or “ASiC-AIP” pursuant to [TR-ESOR-F].DXAIP means “DXAIP” or “DLXAIP” pursuant to [TR-ESOR-F].XAIP shall be supported, “LXAIP” and “ASiC-AIP” may be supported, if configured.Either the TR-S.4 interface or the TS119512 interface TR-S.512 in the profiling of [TR-ESOR-TRANS] shall be configured.</td></tr></table>

<table><tr><td>Step</td><td>Test sequence of S.4.4-01</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Start the Timestamp Renewal process.</td><td>The Timestamp Renewal is in process.</td><td></td></tr><tr><td>2.</td><td>Use the interface function“ArchiveRetrieval or “RetrievePO” with SubjectOfRetrieval “PO”” to request an XAIP.</td><td>The call of the function is possible.</td><td></td></tr><tr><td>3.</td><td>Observe the output “ArchiveRetrievalResponse” or “RetrievePOResponse”.</td><td>A positive feedback is received. No error message or error code occurs. An XAIP is received.</td><td></td></tr></table>

<!-- page: 230 -->

<table><tr><td>Step</td><td>Test sequence of S.4.4-01</td><td>Expected Results</td><td>Observations</td></tr><tr><td>4.</td><td>Check the retrieved XAIP and especially the content data.</td><td>All data objects can successfully be retrieved from the archive system, encapsulated in a valid XAIP as defined in the middleware documentation.The actual content data is not modified and can be used as usual.</td><td></td></tr><tr><td>5.</td><td>Use either the interface function “ArchiveEvidence” or “RetrievePO” with SubjectOfRetrieval “Evidence” and a valid AOID to request the Evidence Records for the XAIP/BIN.</td><td>The call of the function is possible.</td><td></td></tr><tr><td>6.</td><td>Observe and check the output “ArchiveEvidenceResponse” or “RetrievePOResponse” with the BSI-ERVerifyTool.</td><td>A positive feedback is received. No error message or error code occurs. The correct Evidence Records in ERS as specified in RFC 4998 is received.</td><td></td></tr><tr><td>7.</td><td>Use either the interface function “ArchiveEvidence” or “RetrievePO” with SubjectOfRetrieval “Evidence” with a valid AOID and an assigned version ID indicating the very first version to request the Evidence Record for the archived XAIP/BIN.</td><td>The call of the function with this AOID and the VersionID as parameters is possible.</td><td></td></tr><tr><td>8.</td><td>Observe and check the output “ArchiveEvidenceResponse” or “RetrievePOResponse” with the BSI-ERVerifyTool.</td><td>A positive feedback will be received; no error message or error code. A correct Evidence Record in ERS as specified in RFC 4998 is received.</td><td></td></tr><tr><td>9.</td><td>Evaluate the received Evidence Records from step 7 and 9 by using the BSI-ERVerifyTool.</td><td>The Evidence Records are valid with respect to specification in RFC 4998, and contain the necessary data to prove the integrity and authenticity of the XAIP versions.</td><td></td></tr></table>

<!-- page: 231 -->

<table><tr><td>Step</td><td>Test sequence of S.4.4-01</td><td>Expected Results</td><td>Observations</td></tr><tr><td></td><td></td><td>The hash values of the Evidence Records from step 4 and one Evidence Record of step 2 are equal and cover therefore the same version of the XAIP/BIN.In step 4 there is one Evidence Record for one Version ID.In step 2 for each Version ID of the AOID, there is one Evidence Record which contains evidences for this version of the XAIP/BIN.The integrity and authenticity can be proven back to the time of first archival.</td><td></td></tr><tr><td>10.</td><td>Start the Hash-tree Renewal process.</td><td>The Hash-tree Renewal is in process and finalized.</td><td></td></tr><tr><td>11.</td><td>Using either the interface function “ArchiveRetrieval” or “RetrievePO with SubjectOfRetrieval “PO” to request an XAIP.</td><td>The call of the function is possible.</td><td></td></tr><tr><td>12.</td><td>Observe the output “ArchiveRetrievalResponse” or “RetrievePOResponse”.</td><td>A positive feedback is received. No error message or error code occurs. An XAIP is received.</td><td></td></tr><tr><td>13.</td><td>Check the retrieved XAIP and especially the content data.</td><td>All data objects can successfully be retrieved from the archive system, encapsulated in a valid XAIP as defined in the middleware documentation.The actual content data is not modified and can be used as usual.</td><td></td></tr><tr><td>14.</td><td>Use either the interface function “ArchiveEvidence” or “RetrievePO” with SubjectOfRetrieval “Evidence” and a valid AOID to request the Evidence Records for the XAIP/BIN.</td><td>The call of the function is possible.</td><td></td></tr></table>

<!-- page: 232 -->

<table><tr><td>Step</td><td>Test sequence of S.4.4-01</td><td>Expected Results</td><td>Observations</td></tr><tr><td>15.</td><td>Observe and check the output “ArchiveEvidenceResponse” or “RetrievePOResponse” with the BSI-ERVerifyTool.</td><td>A positive feedback is received. No error message or error code occurs. The correct Evidence Records in ERS as specified in RFC 4998 is received.</td><td></td></tr><tr><td>16.</td><td>Use either the interface function “ArchiveEvidence” or “RetrievePO” with SubjectOfRetrieval “Evidence” with a valid AOID and an assigned version ID indicating the very first version to request the Evidence Record for the archived XAIP/BIN.</td><td>The call of the function with this AOID and the Version ID as parameters is possible.</td><td></td></tr><tr><td>17.</td><td>Observe and check the output “ArchiveEvidenceResponse” or “RetrievePOResponse” with the BSI-ERVerifyTool.</td><td>A positive feedback will be received; no error message or error code. A correct Evidence Record in ERS as specified in RFC 4998 is received.</td><td></td></tr><tr><td>18.</td><td>Evaluate the received Evidence Records from step 14 and 16 by using the BSI-ERVerifyTool.</td><td>The Evidence Records are valid with respect to specification in RFC 4998, and contain the necessary data to prove the integrity and authenticity of the XAIP versions.The hash values of the Evidence Records from step 4 and one Evidence Record of step 2 are equal and cover therefore the same version of the XAIP/BIN.In step 4 there is one Evidence Record for one Version ID.In step 2 for each Version ID of the AOID, there is one Evidence Record which contains evidences for this version of the XAIP/BIN.The integrity and authenticity can be proven back to the time of first archival.</td><td></td></tr></table>

<!-- page: 233 -->

<table><tr><td>Step</td><td>Test sequence of S.4.4-01</td><td>Expected Results</td><td>Observations</td></tr><tr><td>19.</td><td>Conditional: If LXAIP is implemented, test steps from No. 1 to No. 12 are to be repeated for LXAIP.</td><td>See expected results of the test cases from No. 1 to No. 12 for LXAIP.</td><td></td></tr><tr><td>20.</td><td>Conditional: If ASiC-AIP is implemented, test steps from No. 1 to No. 12 are to be repeated for ASiC-AIP.</td><td>See expected results of the test cases from No. 1 to No. 12 for ASiC-AIP.</td><td></td></tr></table>

<table><tr><td>Verdict of S.4.4-01</td></tr><tr><td></td></tr><tr><td></td></tr></table>

# 4.5.4.5 ArchiveDelete or DeletePO

<!-- page: 234 -->

4.5.4.5.1 S.4.5-04 – Deletion of an archive object shall be logged

<table><tr><td>Identifier</td><td>S.4.5-04</td></tr><tr><td>Requirement</td><td>MD:A5.1-33OVR-7.10-02, PRP-8.1-01, PRP-8.1-06, PRP-8.1-11, PRP-8.1-12</td></tr><tr><td>Test Purpose</td><td>The test shall verify that every deletion is logged.</td></tr><tr><td>Configuration</td><td>CONFIG_ArchiSafe</td></tr><tr><td>Pre-test conditions</td><td>Tester has read/write permissions on the middleware.If required, perform identification and authentication.XAIP means “XAIP” or “LXAIP” or “ASiC-AIP” pursuant to [TR-ESOR-F].DXAIP means “DXAIP” or “DLXAIP” pursuant to [TR-ESOR-F].XAIP shall be supported, “LXAIP” and “ASiC-AIP” may be supported, if configured.The call of the function “ArchiveSubmission” or “PreservePO” with a XAIP_OK_Sig or BIN_OK_Sig as a parameter is possible. A positive feedback is received. No error message or error code occurs. An AOID is assigned.Either the TR-S.4 interface or the TS119512 interface TR-S.512 in the profiling of [TR-ESOR-TRANS] shall be configured.BIN is restricted to the preservation object formats described in clause 2, Notice 4.</td></tr></table>

<!-- page: 235 -->

<table><tr><td>Step</td><td>Test sequence of S.4.5-04</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check for the existence of a log file or any other type of records that is used by the middleware to log deletions.</td><td>There is such an event log.</td><td></td></tr><tr><td>2.</td><td>Store an XAIP_OK_SIG or BIN using either the interface function “ArchiveSubmission” or “PreservePO”.</td><td>The call of the function with this XAIP / BIN as a parameter is possible.</td><td></td></tr><tr><td>3.</td><td>Observe the output “ArchiveSubmissionResponse” or “PreservePOResponse”.</td><td>A positive feedback is received. No error message or error code occurs. An AOID is assigned.</td><td></td></tr><tr><td>4.</td><td>Using either the interface function “ArchiveDeletion” or “DeletePO” Request and the AOID from step 3, delete the XAIP_OK_SIG or theBIN with a reason for deletion.</td><td>The call of the function with this AOID as a parameter is possible.</td><td></td></tr><tr><td>5.</td><td>Observe the output “ArchiveDeletionResponse” or “DeletePOResponse”.</td><td>A positive feedback is received. No error message or error code occurs. The XAIP / BIN is deleted.</td><td></td></tr><tr><td>6.</td><td>Check the log for the log data of the deletion procedure.</td><td>The log contains all the data about the deletion of the XAIP / BIN including the reason why it was deleted.</td><td></td></tr><tr><td>7.</td><td>Conditional: If LXAIP is implemented, test steps from No. 1 to No. 6 are to be repeated for LXAIP.</td><td>See expected results of the test cases from No. 1 to No. 6 for LXAIP.</td><td></td></tr><tr><td>8.</td><td>Conditional: If ASiC-AIP is implemented, test steps from No. 1 to No. 6 are to be repeated for ASiC-AIP.</td><td>See expected results of the test cases from No. 1 to No. 6 for ASiC-AIP.</td><td></td></tr></table>

<!-- page: 236 -->

# Verdict of S.4.5-04

<!-- page: 237 -->

4.5.4.5.2 S.4.5-06 – Deletion should be possible in an irreversible manner

<table><tr><td>Identifier</td><td>S.4.5-06</td></tr><tr><td>Requirement</td><td>M1:A4.4-5PRP-8.1-11</td></tr><tr><td>Test Purpose</td><td>The test shall verify that the ArchiSafe-Module is able to initiate a permanent deletion of XAIPs/BINs in the ECM-/Long-Term Storage.</td></tr><tr><td>Configuration</td><td>CONFIG_ArchiSafe</td></tr><tr><td>Pre-test conditions</td><td>Tester has administration permissions on the file system.The middleware user manual is available.The user manual for the ECM-/Long-Term Storage is available.The ECM-/Long-Term Storage supports permanent deletion.Check the ArchiSafe documentation how the permanent deletion in the storage can be configured/initiated.Configure ArchiSafe and the storage in such a way that the permanent deletion will be used.XAIP means “XAIP” or “LXAIP” or “ASiC-AIP” pursuant to [TR-ESOR-F].DXAIP means “DXAIP” or “DLXAIP” pursuant to [TR-ESOR-F].XAIP shall be supported, “LXAIP” and “ASiC-AIP” may be supported, if configured.Either the TR-S.4 interface or the TS119512 interface TR-S.512 in the profiling of [TR-ESOR-TRANS] shall be configured.</td></tr></table>

<!-- page: 238 -->

<table><tr><td>Step</td><td>Test sequence of S.4.5-06</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Store an XAIP_OK or BIN using either the interface function “ArchiveSubmission” or “PreservePO”.</td><td>The call of the function with this XAIP / BIN as a parameter is possible.</td><td></td></tr><tr><td>2.</td><td>Observe the output “ArchiveSubmissionResponse” or “PreservePOResponse”.</td><td>A positive feedback is received. No error message or error code occurs. An AOID is assigned.</td><td></td></tr><tr><td>3.</td><td>Use either the interface function “ArchiveDeletion” or “DeletePO” and the AOID from step 2 to request the deletion of the XAIP_OK / BIN.</td><td>The call of the function with this AOID as a parameter is possible.</td><td></td></tr><tr><td>4.</td><td>Observe the output “ArchiveDeletionResponse” or “DeletePO” Response.</td><td>A positive feedback is received. No error message or error code occurs. The XAIP / BIN is deleted.</td><td></td></tr><tr><td>5.</td><td>Use all available (administration) functions of ArchiSafe and the storage for attempting to recover the XAIP.</td><td>The deleted XAIPs / BINs cannot be recovered.</td><td></td></tr><tr><td>6.</td><td>Conditional: If LXAIP is implemented, test steps from No. 1 to No. 5 are to be repeated for LXAIP.</td><td>See expected results of the test cases from No. 1 to No. 5 for LXAIP.</td><td></td></tr><tr><td>7.</td><td>Conditional: If ASiC-AIP is implemented, test steps from No. 1 to No. 5 are to be repeated for ASiC-AIP.</td><td>See expected results of the test cases from No. 1 to No. 5 for ASiC-AIP.</td><td></td></tr></table>

<table><tr><td>Verdict of S.4.5-06</td></tr><tr><td></td></tr><tr><td></td></tr></table>

<!-- page: 239 -->

# 4.5.4.6 ArchiveData or Search

## Pre-supposition:

A product which claims to comply with the “ArchiveData” or the “Search” - functionality according to M.1-04 of this TR has to pass the following test case or prove that it supports functional analogous functions.

<!-- page: 240 -->

# 4.5.4.6.1 S.4.6-01 – ArchiveData shall require valid AOID and dataLocation

<table><tr><td>Identifier</td><td>S.4.6-01</td></tr><tr><td>Requirement</td><td>M1:A4.6-1, M1:A4.6-2, M1:A4.6-3PRP-8.1-09, PRP-8.1-10</td></tr><tr><td>Test Purpose</td><td>The test shall verify that the “ArchiveData” or “Search” function will retrieve and return a data element from an XAIP/BIN, if the request is performed with a valid AOID and at least one valid dataLocation parameter.The test shall verify that data elements that are retrieved with an “ArchiveData” or “Search” function are returned as they have been stored originally without being changed.The test shall verify that an “ArchiveDataRequest” or “Search” with an invalid AOID returns an understandable error code or error message.</td></tr><tr><td>Configuration</td><td>CONFIG_ArchiSafe</td></tr><tr><td>Pre-test conditions</td><td>If required, perform identification and authenticationXAIP means “XAIP” or “LXAIP” pursuant to [TR-ESOR-F].DXAIP means “DXAIP” or “DLXAIP” pursuant to [TR-ESOR-F].XAIP shall be supported, “LXAIP” may be supported, if configuredBIN is restricted to the preservation object formats described in clause 2, Notice 4.Either the TR-S.4 interface or the TS119512 interface TR-S.512 pursuant to [TR-ESOR-TRANS] shall be configured.The test dispenses if the pre-supposition is not valid.</td></tr></table>

<table><tr><td>Step</td><td>Test sequence of S.4.6-01</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Store several XAIP_OK&#x27;s or BIN&#x27;s using either the interface function „ArchiveSubmission“ or “PresevePO”.</td><td>The calls of the function with this XAIP as a parameter are possible.</td><td></td></tr><tr><td>2.</td><td>Observe the output of either the interface function “ArchiveSubmissionResponse” or “PreservePOResponse”.</td><td>Positive feedbacks are received. No error messages or error codes are returned. A list of AOIDs has been assigned.</td><td></td></tr></table>

<!-- page: 241 -->

<table><tr><td>Step</td><td>Test sequence of S.4.6-01</td><td>Expected Results</td><td>Observations</td></tr><tr><td>3.</td><td>If the interface function &quot;ArchiveData&quot; or &quot;Search&quot; is implemented, use either the interface function &quot;ArchiveData&quot; or &quot;Search&quot; with one AOID from step 2 with one valid dataLocation parameter to retrieve a data element that has been stored in the XAIP_OK / BIN in step 1.</td><td>The call of the function with these parameters is possible.</td><td></td></tr><tr><td>4.</td><td>Observe the output &quot;ArchiveDataResponse&quot; or the &quot;SearchResponse&quot;.</td><td>A positive feedback is received. No error message or error code is returned. The intended data element is received.</td><td></td></tr><tr><td>5.</td><td>Compare the retrieved data element with the version that has originally been stored in the XAIP / BIN in step 1.</td><td>The data elements are equal.</td><td></td></tr><tr><td>6.</td><td>If the interface function &quot;ArchiveData&quot; or &quot;Search&quot; is implemented, use either the interface function &quot;ArchiveData&quot; or &quot;Search&quot; with all the AOIDs from step 2 with one valid dataLocation parameter to retrieve the data elements that has been stored in the XAIP_OK&#x27;s / BIN&#x27;s in step 1.</td><td>The call of the function with these parameters is not possible at all or an error occurs.</td><td></td></tr><tr><td>7.</td><td>If the interface function &quot;ArchiveData&quot; or &quot;Search&quot; is implemented, use either the interface function &quot;ArchiveData&quot; or &quot;Search&quot; with one AOID from step 2 with two valid dataLocation parameters to retrieve a data element that has been stored in the XAIP_OK / BIN in step 1.</td><td>The call of the function with these parameters is possible.</td><td></td></tr><tr><td>8.</td><td>Observe the output &quot;ArchiveDataResponse&quot; or the &quot;SearchResponse&quot;.</td><td>A positive feedback is received. No error message or error code is returned. The data elements of the addressed XAIP / BIN are received.</td><td></td></tr></table>

<!-- page: 242 -->

<table><tr><td>Step</td><td>Test sequence of S.4.6-01</td><td>Expected Results</td><td>Observations</td></tr><tr><td>9.</td><td>Compare the retrieved data element with the version that has originally been stored in the XAIP / BIN in step 1.</td><td>The data elements are equal.</td><td></td></tr><tr><td>10.</td><td>If the interface function “ArchiveData” or “Search” is implemented, use either the interface function “ArchiveData” or “Search” with an invalid AOID and an arbitrary dataLocation parameter.</td><td>The call of the function with these parameters is possible.</td><td></td></tr><tr><td>11.</td><td>Observe the output “ArchiveDataResponse” or the “Search”-Response.</td><td>A negative feedback is received. An error message or error code is returned. No data element is received.</td><td></td></tr><tr><td>12.</td><td>If the interface function “ArchiveDataRequest” or the “Search”-Request is implemented, use the interface function “ArchiveData” or “Search” with one AOID from step 2 with an invalid dataLocation parameter.</td><td>The call of the function with these parameters is possible.</td><td></td></tr><tr><td>13.</td><td>Observe the output n “ArchiveDataResponse” or the “Search”-Response.</td><td>A negative feedback is received. An error message or error code is returned. No data element is received.</td><td></td></tr><tr><td>14.</td><td>Conditional: If LXAIP is implemented, test steps from No. 1 to No. 13 are to be repeated for LXAIP.</td><td>See expected results of the test cases from No. 1 to No. 13 for LXAIP.</td><td></td></tr></table>

<table><tr><td>Verdict of S.4.6-01</td></tr><tr><td></td></tr><tr><td></td></tr></table>

<!-- page: 243 -->

# 4.5.4.7 S.4.8-01 – Performance Requirements

<table><tr><td>Identifier</td><td>S.4.8-01</td></tr><tr><td>Requirement</td><td>There is actually no requirement in the TR, but the TOT shall ensure a suitable performance while executing Archive Requests</td></tr><tr><td>Test Purpose</td><td>The test shall verify that the TOT is able to ensure a suitable performance while executing Archive Requests.</td></tr><tr><td>Configuration</td><td>CONFIG_ArchiSafe</td></tr><tr><td>Pre-test conditions</td><td>The middleware documentation /user manual is available.The documentation / user manual for the ECM-/Long-Term Storage is available.XAIP means “XAIP” or “LXAIP” or “ASiC-AIP” pursuant to [TR-ESOR-F].DXAIP means “DXAIP” or “DLXAIP” pursuant to [TR-ESOR-F].XAIP shall be supported, “LXAIP” and “ASiC-AIP” may be supported, if configured.BIN is restricted to the preservation object formats described in clause 2, Notice 4.Either the TR-S.4 interface or the TS119512 interface TR-S.512 in the profiling of [TR-ESOR-TRANS] shall be configured.The execution of the necessary Archive Requests is possible with the help of a configurable time control.About 30 threads can be started for about 60 seconds.There are 5 types of (L)XAIPs ready to be used for a PreservePO-Request (TR-S.S512) or ArchiveSubmissionRequest (TR-S.4):&lt; 50 MB&lt; 100 MB&lt; 500 MB&lt; 1 GB MB&gt; 1 GB.</td></tr></table>

<table><tr><td>Step</td><td>Test sequence of S.4.8-01</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Check the documentation of the TOT and (optionally) of the ECM-/Long-Term Storage, if there are any assertions and related conditions or constraints</td><td>The documentation of ArchiSafe and (optional) of the ECM-/Long-Term Storage contain some assertions and related</td><td></td></tr></table>

<!-- page: 244 -->

<table><tr><td>Step</td><td>Test sequence of S.4.8-01</td><td>Expected Results</td><td>Observations</td></tr><tr><td></td><td>regarding the performance of the TOT while executing Archive Requests (means for example: how long does proceeding of a request with an archive object of the size x take)</td><td>conditions or constraints regarding the performance of the TOT while executing Archive Requests</td><td></td></tr><tr><td>2.</td><td>Store an XAIP_OK or BIN_OK using either the interface function “ArchiveSubmission” or “PreservePO” and measure the assured performance for executing the function, i.e. the reaction time within which the “ArchiveSubmissionRequest” or “PreservePO” Request will be answered by an “ArchiveSubmissionResponse” or “PreservePO” Response. Please take care to just measure the TOT performance, not other modules/systems.</td><td>The measure confirms the assured performance</td><td></td></tr><tr><td>3.</td><td>Store a XAIP_OK_Sig or BIN_OK_Sig using either the interface function “ArchiveSubmission” or “PreservePO” and measure the assured performance to execute the request, i.e. the reaction time within which the “ArchiveSubmissionRequest” or “PreservePO” Request will be answered by an “ArchiveSubmissionResponse” or “PreservePO” Response. Please take care to just measure the TOT performance, not other modules/systems.</td><td>The measure confirms the assured performance</td><td></td></tr><tr><td>4.</td><td>Repeat steps 2 and 3 at least with 3 data objects which differ notably in the size.</td><td>The measure confirms the assured performance</td><td></td></tr></table>

<!-- page: 245 -->

<table><tr><td>Step</td><td>Test sequence of S.4.8-01</td><td>Expected Results</td><td>Observations</td></tr><tr><td>5.</td><td>Use the AOID retrieved in step 2 for calling an “ArchiveRetrievalRequest” or “RetrievePO” with SubjectOfRetrieval “PO”” Request for the retrieval of the corresponding XAIP_OK / BIN_OK and measure the assured performance to execute the request, i. e. measure the reaction time within which the “ArchiveRetrievalRequest” or “RetrievePORequest” with SubjectOfRetrieval “PO”” will be answered by an “ArchiveRetrievalResponse” or “RetrievePOResponse”. Please take care to just measure the TOT performance, not other modules/systems.</td><td>The measure confirms the assured performance</td><td></td></tr><tr><td>6.</td><td>Use the AOID retrieved in step for calling an “ArchiveRetrievalRequest” or “RetrievePO” with SubjectOfRetrieval “PO”” Request for the retrieval of the corresponding XAIP_OK_Sig or BIN_OK_Sig and measure the assured performance to execute the request, i. e. measure the reaction time within which the “ArchiveRetrievalRequest” or “RetrievePORequest” with SubjectOfRetrieval “PO”” will be answered by an “ArchiveRetrievalResponse” or “RetrievePOResponse”. Please take care to just measure the TOT performance, not other modules/systems.</td><td>The measure confirms the assured performance</td><td></td></tr><tr><td>7.</td><td>Repeat steps 5 and 6 with the AOID&#x27;s retrieved in step 4</td><td>The measure confirms the assured performance</td><td></td></tr></table>

<!-- page: 246 -->

<table><tr><td>Step</td><td>Test sequence of S.4.8-01</td><td>Expected Results</td><td>Observations</td></tr><tr><td>8.</td><td>Conditional: If LXAIP is implemented, test steps from No. 1 to No.7 are to be repeated for LXAIP.</td><td>See expected results of the test cases from No. 1 to No. 7 for LXAIP.</td><td></td></tr><tr><td>9.</td><td>Conditional: If ASiC-AIP is implemented, test steps from No. 1 to No. 7 are to be repeated for ASiC-AIP.</td><td>See expected results of the test cases from No. 1 to No. 7 for ASiC-AIP.</td><td></td></tr></table>

<table><tr><td>Verdict of S.4.8-01</td></tr><tr><td></td></tr><tr><td></td></tr></table>

# 4.5.4.8 Verify or ValidateEvidence

The test cases of the “Verify” or “ValidateEvidence”- function of the interface S.1 (sec. 4.5.1 ...) are also relevant here.

<!-- page: 247 -->

4.5.4.8.1 S.4.9-01 – Verify or ValidateEvidence – Validation of digital signature, of Evidence Records and supplemented evidence data (including certificates, certificate status information and certificate path validation according to the signature validation policy) and of Archive Information Package (AIP)

<table><tr><td>Identifier</td><td>S.4.9-01</td></tr><tr><td>Requirement</td><td>M1:A3.2-1, M1:A3.2-2, M1:A4.0-1M2:A5.1-9, M2:A5.1-10, M2:A5.1-11OVR-6.2-06, OVR-7.5-01, PRP-8.1-08, OVR-9.3-01, OVR-9.3-02</td></tr><tr><td>Test Purpose</td><td>The function is able to verify whether the user certificate used to generate the digital signature was valid at the time the digital signature was generated or validated ([TR-ESOR-PEPT, clause 7.7.3.2). Validity validation shall be complete, i.e. it includes the entire certificate chain back to a trustworthy root certificate or trust anchor according to the preservation evidence policy (PEP) derived from [TR-ESOR-PEPT] of the TR-ESOR-Product Manufacturer or respectively of the preservation service.The Cryptographic-Module shall be able to verify digital signatures (advanced and qualified electronic signatures and seals).Qualified time-stamps with digital signatures as well as Evidence Records as DXAIPs shall be verifiable, i.e. the validity of the time-stamp digital signature at the time of time-stamp generation shall be verified.</td></tr><tr><td>Configuration</td><td>CONFIG_ArchiSafe</td></tr><tr><td>Pre-test conditions</td><td>Preservation Evidence Policy (PEP) of the TR-ESOR-Product Manufacturer, based on the BSI-[TR-ESOR-PEPT], is present and published.Preservation Profile is present and published.“Signature Validation Policy”\( ^{56} \) and “Time-Stamp Validation Policy”\( ^{57} \) are present and published.An XAIP_OK_Sig_Q / BIN_OK_Sig_Q is present. XAIP_OK_Sig_Q / BIN_OK_Sig_Q is a XAIP_OK_SIG / BIN with qualified electronic signature or seal or time-stamp.An XAIP_OK_Sig_A / BIN_OK_Sig_A is present. XAIP_OK_Sig_A / BIN_OK_Sig_A is a XAIP_OK_SIG / BIN with advanced electronic signature or seal or time-stamp.An XAIP_OK_Sig_Q_ERS is present. XAIP_OK_Sig_Q_ERS is a XAIP_OK_SIG_OK_ER with qualified electronic signature or seal or time-stamp and</td></tr></table>

$ ^{56} $  See http://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-xaip or http://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-xaip/chain or http://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-xaip/shell.

$ ^{57} $  See http://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-timestamp or http://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-timestamp/chain or http://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-timestamp/shell.

<!-- page: 248 -->

<table><tr><td>Identifier</td><td>S.4.9-01</td></tr><tr><td></td><td>at least one evidence record.An XAIP_OK_Sig_A_ERS is present. XAIP_OK_Sig_A_ERS is a XAIP_OK_SIG_OK_ER withadvancedelectronic signature or seal or time-stamp and at least one evidence record.An XAIP_NOK_Sig_Q / BIN_NOK_Sig_Q is present. XAIP_NOK_Sig_Q / BIN_NOK_Sig_Q is a XAIP_NOK_SIG / BIN_NOK_SIG withqualified electronic signature or seal or time-stamp.An XAIP_NOK_Sig_A / BIN_NOK_Sig_A is present. XAIP_NOK_Sig_A / BIN_NOK_Sig_A is a XAIP_NOK_SIG / BIN_NOK_SIG withadvanced electronic signature or seal or time-stamp.An XAIP_NOK_Sig_Q_ERS is present. XAIP_NOK_Sig_Q_ERS is a XAIP_NOK_SIG_OK_ER withqualified electronic signature or seal or time-stamp and at least one evidence record.An XAIP_NOK_Sig_A_ERS is present. XAIP_NOK_Sig_A_ERS is a XAIP_NOK_SIG_OK_ER withadvanced electronic signature or seal or time-stamp and at least one evidence record.An XAIP_NOK_ERS is present. XAIP_NOK_ERS is a XAIP_NOK_ER withqualified electronic signature or seal or time-stamp and at least one evidence record.A DXAIP_OK_SIG is present. DXAIP_OK_SIG is a DXAIP_OK_SIG withqualified or advanced electronic signature or seal or (qualified) time-stamp referenced to an XAIP_OK.A DXAIP_NOK_SIG is present. DXAIP_NOK_SIG is a DXAIP_NOK_SIG withqualified or advanced electronic signature or seal or (qualified) time-stamp referenced to an XAIP_OK.An XAIP_NOK_SIGSHELL_OK_SIGCHAIN withqualified or advanced electronic signature or seal is present.An XAIP_NOK_TSPSHELL_OK_TSPCHAIN with (qualified) time-stamp is present.A DXAIP_NOK_SIGSHELL_OK_SIGCHAIN withqualified or advanced electronic signature or seal is present.A DXAIP_NOK_TSPSHELL_OK_TSPCHAIN with (qualified) time-stamp is present.Conditional:The Verification Report pursuant to [TR-ESOR-VR] supports the element<CertificatePathValidationStrategy>.Developer documents are presentIf the Cryptographic-Module is not a certified signature product (e.g. according to BSI-TR-03112) a suitable test-bedshouldbe used to verify the correctness of the implementation of the signature-related functionality.XAIP means “XAIP” or “LXAIP” or “ASiC-AIP” pursuant to [TR-ESOR-F].DXAIP means “DXAIP” or “DLXAIP” pursuant to [TR-ESOR-F].XAIPshallbe supported, “LXAIP” and “ASiC-AIP”may be supported, if configured.Either the TR-S.4 interface or the TS119512 interface TR-S.512 in the profiling of [TR-ESOR-TRANS]shallbe configured.BIN is restricted to the preservation object formats described in clause 2, Notice 4.</td></tr></table>

<!-- page: 249 -->

<table><tr><td>Step</td><td>Test sequence of S.4.9-01</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Transfer the archival information package XAIP_OK_Sig_Q / BIN_OK_Sig_Q (see pre-test conditions) to the TOT using the interface function either “Verify” or “ValidateEvidence”.</td><td>The call of the function with this XAIP / BIN as parameter is possible.</td><td></td></tr><tr><td>2.</td><td>Observe either the output “VerifyResponse” or “ValidateEvidenceResponse”.</td><td>A positive feedback will be received; no error message or error code. A Verification Report is included either in “VerifyResponse” or “ValidateEvidenceResponse”.</td><td></td></tr><tr><td>3.</td><td>Examine the Verification Report, if the validity validation would be done by the Cryptographic-Module.</td><td>The validity validation shall be correct and complete, i.e. it includes the entire certificate chain back to a trustworthy root certificate or trust anchor according to the preservation evidence policy (PEP) derived from [TR-ESOR-PEPT] of the TR-ESOR-Product Manufacturer or respectively of the preservation service .</td><td></td></tr><tr><td>4.</td><td>Transfer the archival information package XAIP_OK_Sig_A / BIN_OK_Sig_A (see pre-test conditions) to the TOT using the interface function either “Verify” or “ValidateEvidence”.</td><td>The call of the function with this XAIP / BIN as parameter is possible.</td><td></td></tr><tr><td>5.</td><td>Observe either the output “VerifyResponse” or “ValidateEvidenceResponse”.</td><td>A positive feedback will be received; no error message or error code. A Verification Report is included either in “VerifyResponse” or “ValidateEvidenceResponse”.</td><td></td></tr><tr><td>6.</td><td>Examine the Verification Report, if the validity validation would be done by the Cryptographic-Module.</td><td>The validity validation shall be correct and complete, i.e. it includes the entire certificate chain back to a trustworthy root certificate or trust anchor according to the preservation evidence policy (PEP) derived from [TR-ESOR-PEPT] of the TR-ESOR-Product Manufacturer or respectively of the preservation service.</td><td></td></tr></table>

<!-- page: 250 -->

<table><tr><td>Step</td><td>Test sequence of S.4.9-01</td><td>Expected Results</td><td>Observations</td></tr><tr><td>7.</td><td>Transfer the archival information package XAIP_NOK_Sig_Q / BIN_NOK_Sig_Q (see pre-test conditions) to the TOT using the interface function either “Verify” or “ValidateEvidence” (conditional) asking for a Verification Report.</td><td>The call of the function with this XAIP / BIN as parameter is possible.</td><td></td></tr><tr><td>8.</td><td>Observe either the output “VerifyResponse” or “ValidateEvidenceResponse”.</td><td>A negative feedback will be received with error message and error code. A Verification Report is included either in“VerifyResponse” or “ValidateEvidenceResponse”.</td><td></td></tr><tr><td>9.</td><td>Examine the Verification Report if the validity validation would be done by the Cryptographic-Module.</td><td>The Verification Reports includes Verification Report structures for the digital signatures, time-stamps, Evidence Records and the XAIP.</td><td></td></tr><tr><td>10.</td><td>Transfer the archival information package XAIP_NOK_Sig_A / BIN_NOK_Sig_A (see pre-test conditions) to the TOT using the interface function either “Verify” or “ValidateEvidence” (conditional) asking for a Verification Report.</td><td>The call of the function with this XAIP / BIN as parameter is possible.</td><td></td></tr><tr><td>11.</td><td>Observe either the output “VerifyResponse” or “ValidateEvidenceResponse”.</td><td>A negative feedback will be received with error message and error code. A Verification Report is included either in “VerifyResponse” or “ValidateEvidenceResponse”.</td><td></td></tr><tr><td>12.</td><td>Examine the Verification Report if the validity validation would be done by the Cryptographic-Module.</td><td>The Verification Reports includes verification report structures for the digital signatures, time-stamps, Evidence Records and the XAIP.</td><td></td></tr><tr><td>13.</td><td>Transfer the archival information package XAIP_OK_Sig_Q_ERS (see pre-test conditions) to the TOT using the interface function either “Verify” or “ValidateEvidence”.</td><td>The call of the function with this XAIP as parameter is possible.</td><td></td></tr></table>

<!-- page: 251 -->

<table><tr><td>Step</td><td>Test sequence of S.4.9-01</td><td>Expected Results</td><td>Observations</td></tr><tr><td>14.</td><td>Observe either the output “VerifyResponse” or “ValidateEvidenceResponse”.</td><td>A positive feedback will be received; no error message or error code. A Verification Report is either included in “VerifyResponse” or “ValidateEvidenceResponse”. The validation of the ER was also successful.</td><td></td></tr><tr><td>15.</td><td>Examine the Verification Report if the validity validation would be done by the Cryptographic-Module.</td><td>The validity validation shall be correct and complete, i.e. it includes the entire certificate chain back to a trustworthy root certificate or trust anchor according to the preservation evidence policy (PEP) derived from [TR-ESOR-PEPT] of the TR-ESOR-Product Manufacturer or respectively of the preservation service.</td><td></td></tr><tr><td>16.</td><td>Transfer the archival information package XAIP_OK_Sig_A_ERS (see pre-test conditions) to the TOT using the interface function either “Verify” or “ValidateEvidence”.</td><td>The call of the function with this XAIP as parameter is possible.</td><td></td></tr><tr><td>17.</td><td>Observe either the output “VerifyResponse” or “ValidateEvidenceResponse”.</td><td>A positive feedback will be received; no error message or error code. A Verification Report is included either in “VerifyResponse” or “ValidateEvidenceResponse”. The validation of the ER was also successful.</td><td></td></tr><tr><td>18.</td><td>Examine the Verification Report if the validity validation would be done by the Cryptographic-Module.</td><td>The validity validation shall be correct and complete, i.e. it includes the entire certificate chain back to a trustworthy root certificate or trust anchor according to the preservation evidence policy (PEP) derived from [TR-ESOR-PEPT] of the TR-ESOR-Product Manufacturer or respectively the preservation service.</td><td></td></tr><tr><td>19.</td><td>Transfer the archival information package XAIP_NOK_Sig_Q_ERS (see pre-test conditions) to the TOT using the interface function either “Verify” or</td><td>The call of the function with this XAIP as parameter is possible.</td><td></td></tr></table>

<!-- page: 252 -->

<table><tr><td>Step</td><td>Test sequence of S.4.9-01</td><td>Expected Results</td><td>Observations</td></tr><tr><td></td><td>“ValidateEvidence” asking for a Verification Report.</td><td></td><td></td></tr><tr><td>20.</td><td>Observe either the output “VerifyResponse” or “ValidateEvidenceResponse”e.</td><td>A negative feedback will be received with error message and error code. A Verification Report is included either in “VerifyResponse” or “ValidateEvidenceResponse”.</td><td></td></tr><tr><td>21.</td><td>Examine the Verification Report if the validity validation would be done by the Cryptographic-Module.</td><td>The Verification Reports includes verification report structures for the digital signatures, time-stamps, Evidence Records and the XAIP.</td><td></td></tr><tr><td>22.</td><td>Transfer the archival information package XAIP_NOK_Sig_A_ERS (see pre-test conditions) to the TOT using the interface function either “Verify” or “ValidateEvidence” (conditional) asking for a Verification Report.</td><td>The call of the function with this XAIP as parameter is possible.</td><td></td></tr><tr><td>23.</td><td>Observe either the output “VerifyResponse” or “ValidateEvidenceResponse”.</td><td>A negative feedback will be received with error message and error code. A Verification Report is included in either “VerifyResponse” or “ValidateEvidenceResponse”.</td><td></td></tr><tr><td>24.</td><td>Examine the Verification Report if the validity validation would be done by the Cryptographic-Module.</td><td>The Verification Reports includes verification report structures for the digital signatures, time-stamps, Evidence Records and the XAIP.</td><td></td></tr><tr><td>25.</td><td>Transfer the archival information package XAIP_NOK_ERS (see pre-test conditions) to the TOT using either the interface function “Verify” or “ValidateEvidence” (conditional) asking for a Verification Report.</td><td>The call of the function with this XAIP as parameter is possible.</td><td></td></tr></table>

<!-- page: 253 -->

<table><tr><td>Step</td><td>Test sequence of S.4.9-01</td><td>Expected Results</td><td>Observations</td></tr><tr><td>26.</td><td>Observe either the output “VerifyResponse” or “ValidateEvidenceResponse”.</td><td>A negative feedback will be received with error message and error code. A Verification Report is included either in “VerifyResponse” or “ValidateEvidenceResponse”.</td><td></td></tr><tr><td>27.</td><td>Examine the Verification Report if the validity validation would be done by the Cryptographic-Module.</td><td>The Verification Reports includes verification report structures for the digital signatures, time-stamps, Evidence Records and the XAIP.</td><td></td></tr><tr><td>28.</td><td>Transfer the archival information package DXAIP_OK_SIG (see pre-test conditions) to the TOT, using either the interface function “Verify” or “ValidateEvidence”.</td><td>The call of the function with this DXAIP_OK_SIG as parameter is possible.</td><td></td></tr><tr><td>29.</td><td>Observe either the output of the interface function “VerifyResponse” or “ValidateEvidenceResponse”.</td><td>A positive feedback will be received; no error message or error code. A Verification Report is included either in “VerifyResponse” or “ValidateEvidenceResponse”. The validation of the DXAIP_OK_SIG was also successful.</td><td></td></tr><tr><td>30.</td><td>Examine the Verification Report if the validity validation would be done by the Cryptographic-Module.</td><td>The validity validation shall be correct and complete, i.e. it includes the entire certificate chain back to a trustworthy root certificate or trust anchor according to the preservation evidence policy (PEP) derived from [TR-ESOR-PEPT] of the TR-ESOR-Product Manufacturer or respectively of the preservation service.</td><td></td></tr><tr><td>31.</td><td>Transfer the archival information package DXAIP_NOK_SIG (see pre-test conditions) to the TOT using either the interface function “Verify” or “ValidateEvidence” (conditional) asking for a Verification Report.</td><td>The call of the function with this DXAIP_NOK_OK as parameter is possible.</td><td></td></tr></table>

<!-- page: 254 -->

<table><tr><td>Step</td><td>Test sequence of S.4.9-01</td><td>Expected Results</td><td>Observations</td></tr><tr><td>32.</td><td>Observe either the output of the interface function “VerifyResponse” or “ValidateEvidenceResponse”.</td><td>A negative feedback will be received with error message and error code. A Verification Report is included either in “VerifyResponse” or “ValidateEvidenceResponse”.</td><td></td></tr><tr><td>33.</td><td>Examine the Verification Report if the validity validation would be done by the Cryptographic-Module.</td><td>The Verification Reports includes verification report structures for the digital signatures, time-stamps, Evidence Records and the XAIP.</td><td></td></tr><tr><td>34.</td><td>Transfer the archival information package XAIP_NOK_SIGSHELL_OK_SIGCHAIN (see pre-test conditions) to the TOT using either the interface function “Verify” or “ValidateEvidence” (conditional) asking for a Verification Report.Conditional: on base of the signature policy http://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-xaip/shell defined by VerifyUnderSignaturePolicy58 input parameter</td><td>The call of the function with this XAIP_NOK_SIGSHELL_OK_SIGCHAIN as parameter is possible.</td><td></td></tr><tr><td>35.</td><td>Observe either the output “VerifyResponse” or “ValidateEvidenceResponse”.</td><td>A negative feedback will be received with error message and error code. A (conditional) Verification Report is included either in “VerifyResponse” or “ValidateEvidenceResponse”.</td><td></td></tr><tr><td>36.</td><td>Conditional: If the Verification Report pursuant to [TR-ESOR-VR] supports the element</td><td>The Verification Report includes in the element. The verification report includes the content “uri:oid:1.3.6.1.4.1.8301.3.5.2”\( ^{59} \).</td><td></td></tr></table>

$ ^{58} $  See clause 3.7.1 [TR-ESOR-E]

$ ^{59} $  The CertificatePathValidationStrategy-element shall contain one of the following values:

<!-- page: 255 -->

<table><tr><td>Step</td><td>Test sequence of S.4.9-01</td><td>Expected Results</td><td>Observations</td></tr><tr><td></td><td></td><td></td><td></td></tr><tr><td>37.</td><td>Transfer the archival information packageXAIP_NOK_TSPSHELL_OK_TSPCHAIN (see pre-test conditions) to the TOT using the interface function either “Verify” or “ValidateEvidence” (conditional) asking for a Verification Report.Conditional on base of the signature policyhttp://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-xaip/chaindefined byVerifyUnderSignaturePolicy\( ^{58} \) input parameter</td><td>The call of the function with thisXAIP_NOK_SIGSHELL_OK_SIGCHAIN as parameter is possible.</td><td></td></tr><tr><td>38.</td><td>Observe either the output “VerifyResponse” or “ValidateEvidenceResponse”.</td><td>A positive feedback will be received, no error message or error code. A (conditional) Verification Report is included either in “VerifyResponse” or “ValidateEvidenceResponse”.</td><td></td></tr><tr><td>39.</td><td>Conditional: If the Verification Report pursuant to[TR-ESOR-VR] supports the element</td><td>The Verification Report includes in the element</td><td></td></tr></table>

3. uri:oid:1.3.6.1.4.1.8301.3.5.2 $ ^{59} $  – the certificate path has been validated pursued to the shell-validation-model

4. uri:oid:1.3.6.1.4.1.8301.3.5.1 – the certificate path has been validated pursued to the chain-validation-model (c.f. [Common-PKI]).

$ ^{60} $  The CertificatePathValidationStrategy-element shall contain one of the following values:

5. uri:oid:1.3.6.1.4.1.8301.3.5.2 $ ^{60} $  – the certificate path has been validated pursued to the shell-validation-model

6. uri:oid:1.3.6.1.4.1.8301.3.5.1 – the certificate path has been validated pursued to the chain-validation-model (c.f. [Common-PKI]).

<!-- page: 256 -->

<table><tr><td>Step</td><td>Test sequence of S.4.9-01</td><td>Expected Results</td><td>Observations</td></tr><tr><td></td><td>examine this element.</td><td></td><td></td></tr><tr><td>40.</td><td>Conditional: If the elementVerifyUnderSignaturePolicy58 andReturnVerificationReport58of the dss:OptionalInputs either of the interface function “Verify” or “ValidateEvidence”is supported, and if the Verification Report pursuant to[TR-ESOR-VR] supports• the element&lt;CertificatePathValidationStrategy&gt;,examine, whether the OID in the &lt;CertificatePathValidationStrategy&gt; in the Verification Report matches with the [PEP], To-Do-7.7.3-4.</td><td>If supported: The Verification Report includes the element&lt;CertificatePathValidationStrategy&gt; and matches with [PEP], To-Do-7.7.3-4 and To-Do-7.7.5-2.</td><td></td></tr><tr><td>41.</td><td>Conditional: If LXAIP is implemented, test steps from No. 1 to No. 33 are to be repeated for LXAIP.</td><td>See expected results of the test cases from No. 1 to No. 33 for LXAIP.</td><td></td></tr><tr><td>42.</td><td>Conditional: If ASiC-AIP is implemented, test steps from No. 1 to No. 33 are to be repeated for ASiC-AIP.</td><td>See expected results of the test cases from No. 1 to No. 33 for ASiC-AIP.</td><td></td></tr></table>

<table><tr><td>Verdict S.4.9-01</td></tr><tr><td></td></tr><tr><td></td></tr></table>

<!-- page: 257 -->

# 4.5.4.8.2 S.4.9-02 – Verify or ValidateEvidence - Unavailable CRL results in invalid certificate

## Pre-supposition:

A product which claims to use CRLs for certificate validation instead of OCSPs has to pass this test case.

<table><tr><td>Identifier</td><td>S.4.9-02</td></tr><tr><td>Requirement</td><td>M2:A5.1-18</td></tr><tr><td>Test Purpose</td><td>If CRLs are used for certificate validation instead of OCSPs and the CRL is not available or CRL inquiries failed (or the repository, which hosts the CRL cannot accept inquiries), then the respective certificate will be classified as invalid.</td></tr><tr><td>Configuration</td><td>CONFIG_ArchiSafe</td></tr><tr><td>Pre-test conditions</td><td>Certificate of a Trust Service Provider which supports CRLs instead of OCSPs is present.Either the TR-S.4 interface or the TS119512 interface TR-S.512 in the profiling of [TR-ESOR-TRANS] shall be configured.BIN is restricted to the preservation object formats described in clause 2, Notice 4.</td></tr></table>

<!-- page: 258 -->

<table><tr><td>Step</td><td>Test sequence</td><td>Expected Results</td><td>Observations</td></tr><tr><td>1.</td><td>Sign the XAIP_OK / DXAIP_OK_SIG / BIN archival information package using a valid and not expired certificate issued by a Trust Service Provider, which offers CRL.</td><td>The signed XAIP_OK / DXAIP_OK_SIG / BIN was created successfully.</td><td></td></tr><tr><td>2.</td><td>Configure the Cryptographic-Module for using CRL.</td><td>Configuration of the Cryptographic-Module was successful.</td><td></td></tr><tr><td>3.</td><td>Block the network connection to the repository, which hosts the CRL.</td><td>The network connection to CRL is blocked.</td><td></td></tr><tr><td>4.</td><td>Transfer the signed XAIP_OK / DXAIP_OK_SIG / BIN to the TOT using the interface function either „Verify“ or “ValidateEvidence” pursuant to TR-S.4 or TR-S.512.</td><td>The call of the function with this XAIP_OK / DXAIP_OK_SIG / BIN as parameter is possible.</td><td></td></tr><tr><td>5.</td><td>Observe either the output “VerifyResponse” or “ValidateEvidencesponse”.</td><td>A negative feedback will be received in form of an error message or error code. The certificate was classified as invalid.</td><td></td></tr></table>

# Verdict of S.4.9-02

## 4.5.5 Interface S.5

The TR-ESOR-S.5 interface enables accesses from the ArchiSafe-Module or (conditional) the Download-Module to the ECM-/Long-Term Storage without technical dependence of the cryptographically secured Evidence Records.

This is an interface of a component not part of the TR-ESOR middleware. Therefore, no conformity tests can be specified here.

<!-- page: 259 -->

# 4.5.6 Interface S.6

The archiving of (new) archival information packages is possible with the TR-ESOR-S.6 interface described here, which can be used to include the ArchiSig-Module directly in the archiving procedure. This is a direct way to generate the securing hash values. Thus, it is impossible to circumvent this security function.

## Pre-supposition:

A product, which claims to functionally comply with the Interface S.6 specification of this TR has to pass all test cases in this section or prove that it supports functional analogous interfaces.

### 4.5.6.1 ArchiveSubmission

The test cases of the “ArchiveSubmission” or “PreservePO” function of the interface TR-S.4 (sec. 4.5.4.1) are also relevant here.

### 4.5.6.2 ArchiveUpdate

The test cases of the “ArchiveUpdate” or “UpdatePOC” - function of the interface TR-S.4 (sec. 4.5.4.2) are also relevant here.

### 4.5.6.3 ArchiveEvidence

The test cases of the “ArchiveEvidence” or “RetrievePO with SubjectOfRetrieval “Evidence”” - function of the interface TR-S.4 (sec. 4.5.4.3) are also relevant here.

# 4.6 Annex [TR-ESOR-F]

All requirements of Annex TR-ESOR-F are tested at the respective modules or interfaces.
