---
source: "tr/BSI_TR_03125_Anlage_PEPT_V1_2_1_higher.pdf"
doc: "BSI_TR_03125_Anlage_PEPT_V1_2_1_higher"
pages: 60
sha256: "f1052e10ccf410b6d2969b97d79cfd803a78f4dea39d71ed5669cf71de2db0b6"
converter: "baidu/Unlimited-OCR-2 (transformers 4.57.1, revision 5632329a32e1)"
figures: 4
converted: 2026-12-06
---

## Inhaltsverzeichnis

- [1 Introduction......7](#1-introduction-7)
- [2 Publication and Repository Responsibilities....16](#2-publication-and-repository-responsibilities-16)
- [3 Identification and Authentication....17](#3-identification-and-authentication-17)
- [4 Preservation Service Life-Cycle Operational Requirements ....18](#4-preservation-service-life-cycle-operational-requirements-18)
- [5 Facility, Management and Operational Controls....21](#5-facility-management-and-operational-controls-21)
- [6 Technical Security Controls 22](#6-technical-security-controls-22)
- [7 Formats and Profiles....24](#7-formats-and-profiles-24)
- [8 Compliance Audit and other Assessments....58](#8-compliance-audit-and-other-assessments-58)
- [9 Other Business and legal Matters....59](#9-other-business-and-legal-matters-59)
- [Figures](#figures)
- [Tables](#tables)
- [1.1 Overview](#1-1-overview)
- [1.1.2 Scope of the document](#1-1-2-scope-of-the-document)
- [1.2 Document Name and Identification](#1-2-document-name-and-identification)
- [1.3 Preservation Service Participants](#1-3-preservation-service-participants)
- [1.4 Preservation Usage](#1-4-preservation-usage)
- [1.5 Policy administration](#1-5-policy-administration)
- [1.6 Definitions and acronyms](#1-6-definitions-and-acronyms)
- [2.1 Repositories](#2-1-repositories)
- [2.2 Storage of preservation evidences or publication of the preservation evidence policy template](#2-2-storage-of-preservation-evidences-or-publication-of-the-preservation-evidence-policy-template)
- [2.3 Time or frequency of publication](#2-3-time-or-frequency-of-publication)
- [3.1 Naming](#3-1-naming)
- [3.2 Initial identity validation](#3-2-initial-identity-validation)
- [3.3 Identification and Authentication for modification requests](#3-3-identification-and-authentication-for-modification-requests)
- [3.4 Identification and Authentication for deleting requests](#3-4-identification-and-authentication-for-deleting-requests)
- [4.1 Preservation Service Application](#4-1-preservation-service-application)
- [4.2 Preservation Service application processing](#4-2-preservation-service-application-processing)
- [4.3 Preservation Evidence Record issuance](#4-3-preservation-evidence-record-issuance)
- [4.4 Preservation Evidence Record acceptance](#4-4-preservation-evidence-record-acceptance)
- [4.5 Preservation Object modification](#4-5-preservation-object-modification)
- [4.6 Preservation Evidence Record usage](#4-6-preservation-evidence-record-usage)
- [5.1 Physical controls](#5-1-physical-controls)
- [5.2 Procedural controls](#5-2-procedural-controls)
- [5.3 Personnel controls](#5-3-personnel-controls)
- [5.4 Audit logging procedures](#5-4-audit-logging-procedures)
- [5.5 Records archival](#5-5-records-archival)
- [5.6 Algorithm changeover](#5-6-algorithm-changeover)
- [5.7 Compromise and disaster recovery](#5-7-compromise-and-disaster-recovery)
- [5.8 Preservation Service termination](#5-8-preservation-service-termination)
- [5.9 End of the Preservation Period](#5-9-end-of-the-preservation-period)
- [6.1 TR-ESOR Modules](#6-1-tr-esor-modules)
- [6.2 Private Key Protection and Cryptographic Module Engineering Controls](#6-2-private-key-protection-and-cryptographic-module-engineering-controls)
- [6.3 Other aspects of key pair management](#6-3-other-aspects-of-key-pair-management)
- [6.4 Activation data](#6-4-activation-data)
- [6.5 Computer security controls](#6-5-computer-security-controls)
- [6.6 Life cycle technical controls](#6-6-life-cycle-technical-controls)
- [6.7 Network security controls](#6-7-network-security-controls)
- [7.1 Algorithm change](#7-1-algorithm-change)
- [7.2 Preservation Profile](#7-2-preservation-profile)
- [7.2.1 Profile identifier http://www.bsi.bund.de/tr-esor/V1.2.1/profile/S.4/v1.0](#7-2-1-profile-identifier-http-www-bsi-bund-de-tr-esor-v1-2-1-profile-s-4-v1-0)
- [7.2.2 Profile identifier http://www.bsi.bund.de/tr-esor/V1.2.2/profile/S.4/v1.0](#7-2-2-profile-identifier-http-www-bsi-bund-de-tr-esor-v1-2-2-profile-s-4-v1-0)
- [7.2.3 Profile identifier http://www.bsi.bund.de/tr-esor/V1.3/profile/S.4/v1.0_MAX](#7-2-3-profile-identifier-http-www-bsi-bund-de-tr-esor-v1-3-profile-s-4-v1-0-max)
- [This is the Preservation Profile of](#this-is-the-preservation-profile-of)
- [7.2.5 Profile ID http://www.bsi.bund.de/tr-esor/V1.2.2/profile/preservation-api/v1.1.2](#7-2-5-profile-id-http-www-bsi-bund-de-tr-esor-v1-2-2-profile-preservation-api-v1-1-2)
- [7.4.1 Archival Information Package (Container) Formats](#7-4-1-archival-information-package-container-formats)
- [7.4.2 XAIP](#7-4-2-xaip)
- [7.4.3 LXAIP](#7-4-3-lxaip)
- [7.4.4 ASiC-AIP](#7-4-4-asic-aip)
- [7.7.1 Generation](#7-7-1-generation)
- [7.7.2 Validation](#7-7-2-validation)
- [7.7.3.1 Time Stamping Authority issuing qualified timestamps](#7-7-3-1-time-stamping-authority-issuing-qualified-timestamps)
- [7.7.3.2 Validation Service for (qualified) electronic signatures, seals or timestamps by an external Validation Service](#7-7-3-2-validation-service-for-qualified-electronic-signatures-seals-or-timestamps-by-an-external-validation-service)
- [7.7.4 Augmentation of Evidence Record](#7-7-4-augmentation-of-evidence-record)
- [7.7.5 Validation of Digital Signatures](#7-7-5-validation-of-digital-signatures)
- [7.7.5.3 Unsigned Data and Documents](#7-7-5-3-unsigned-data-and-documents)
- [7.7.6 Process of Export and Import of Export-Import-Packages](#7-7-6-process-of-export-and-import-of-export-import-packages)
- [9.1 Fees](#9-1-fees)
- [9.2 Financial responsibility](#9-2-financial-responsibility)
- [9.3 Confidentiality of business information](#9-3-confidentiality-of-business-information)
- [9.4 Privacy of personal information](#9-4-privacy-of-personal-information)
- [9.5 Intellectual property rights](#9-5-intellectual-property-rights)
- [9.6 Representations and warranties](#9-6-representations-and-warranties)
- [9.7 Disclaimers of warranties](#9-7-disclaimers-of-warranties)
- [9.8 Limitations of liability](#9-8-limitations-of-liability)
- [9.9 Indemnities](#9-9-indemnities)
- [9.10 Term and termination](#9-10-term-and-termination)
- [9.11 Individual notices and communications with participants](#9-11-individual-notices-and-communications-with-participants)
- [9.12 Amendments](#9-12-amendments)
- [9.13 Dispute resolution provisions](#9-13-dispute-resolution-provisions)

<!-- page: 0 -->

# BSI Technical Guideline 03125 Preservation of Evidence of Cryptographically Signed Documents

Annex TR-ESOR-PEPT: Preservation Evidence Policy Template

Designation Preservation Evidence Policy Template

Abbreviation BSI TR-ESOR-PEPT

Version 1.3 (on base of the eIDAS-Regulation and ETSI Preservation Standards with a new certification scheme)

Date 31.03.2022

![Figure](images/image_000000_e2c22784bce138c0.png)

<!-- page: 1 -->

Document history

<table><tr><td>Version</td><td>Date</td><td>Editor</td><td>Description</td></tr><tr><td>1.3</td><td>31.03.2022</td><td>BSI</td><td>TR-ESOR-PEPT</td></tr><tr><td></td><td></td><td></td><td></td></tr></table>

Table 1: Document history

Federal Office for Information Security

P.O. Box 20 03 63

53133 Bonn

Phone: +49 229 99 9582-0

E-Mail: tresor@bsi.bund.de

Internet: https://www.bsi.bund.de

© Federal Office for Information Security 2022

<!-- page: 2 -->

# Content

## 1 Introduction......7

1.1 Overview....7

1.1.1 Purpose....7

1.1.2 Scope of the document....8

1.2 Document Name and Identification....12

1.3 Preservation Service Participants....12

1.4 Preservation Usage 12

1.5 Policy administration....13

1.6 Definitions and acronyms....13

## 2 Publication and Repository Responsibilities....16

2.1 Repositories 16

2.2 Storage of preservation evidences or publication of the preservation evidence policy template ....16

2.3 Time or frequency of publication....16

## 3 Identification and Authentication....17

3.1 Naming....17

3.2 Initial identity validation....17

3.3 Identification and Authentication for modification requests....17

3.4 Identification and Authentication for deleting requests....17

## 4 Preservation Service Life-Cycle Operational Requirements ....18

4.1 Preservation Service Application ....18

4.2 Preservation Service application processing....18

4.3 Preservation Evidence Record issuance....18

4.4 Preservation Evidence Record acceptance....18

4.5 Preservation Object modification....18

4.6 Preservation Evidence Record usage ....18

4.7 Preservation Evidence Record renewal ....19

4.8 Preservation Export-Import....19

4.9 Certificate re-key....19

4.10 Preservation Data Deletion....19

4.11 Preservation Status Services....20

4.12 Key escrow and recovery 20

4.13 End of subscription....20

## 5 Facility, Management and Operational Controls....21

5.1 Physical controls....21

5.2 Procedural controls....21

5.3 Personnel controls....21

<!-- page: 3 -->

5.4 Audit logging procedures....21

5.5 Records archival....21

5.6 Algorithm changeover 21

5.7 Compromise and disaster recovery....21

5.8 Preservation Service termination....21

5.9 End of the Preservation Period....21

## 6 Technical Security Controls 22

6.1 TR-ESOR Modules 22

6.2 Private Key Protection and Cryptographic Module Engineering Controls....22

6.2.1 Private Key Protection....22

6.2.2 Protection of the Cryptographic Module....22

6.2.3 Configuration of the Cryptographic Module 22

6.3 Other aspects of key pair management 22

6.4 Activation data....22

6.5 Computer security controls....22

6.6 Life cycle technical controls 22

6.7 Network security controls....22

6.8 Time stamping....23

## 7 Formats and Profiles....24

7.1 Algorithm change....24

7.2 Preservation Profile....24

7.2.1 Profile identifier http://www.bsi.bund.de/tr-esor/V1.2.1/profile/S.4/v1.0 25

7.2.2 Profile identifier http://www.bsi.bund.de/tr-esor/V1.2.2/profile/S.4/v1.0 27

7.2.3 Profile identifier http://www.bsi.bund.de/tr-esor/V1.3/profile/S.4/v1.0_MAX 29

7.2.4 Profile ID http://www.bsi.bund.de/tr-esor/V1.2.1/profile/preservation-api/v1.1.2....35

7.2.5 Profile ID http://www.bsi.bund.de/tr-esor/V1.2.2/profile/preservation-api/v1.1.2....37

7.2.6 Profile ID http://www.bsi.bund.de/tr-esor/V1.3/profile/preservation-api/v1.1.2....40

7.3 XML Scheme....44

7.4 Archival Information Package (Container) 44

7.4.1 Archival Information Package (Container) Formats 44

7.4.2 XAIP 45

7.4.3 LXAIP 45

7.4.4 ASiC-AIP 45

7.4.5 Validation of Archival Information Package (Container) 46

7.5 Payload Data Formats 46

7.6 Cryptographic Data Formats....46

7.7 Evidence Record Format....46

7.7.1 Generation 46

<!-- page: 4 -->

7.7.2 Validation 47

7.7.3 Applicable Trust Service Provider ((Q)TSP)......48

7.7.4 Augmentation of Evidence Record....51

7.7.5 Validation of Digital Signatures....52

7.7.6 Process of Export and Import of Export-Import-Packages....56

## 8 Compliance Audit and other Assessments....58

8.1 Frequency or circumstances of assessment ....58

8.2 Identity/qualifications of assessor ....58

8.3 Assessor's relationship to assessed entity....58

8.4 Topics covered by assessment....58

8.5 Actions taken as a result of deficiency....58

8.6 Communication of results....58

## 9 Other Business and legal Matters....59

9.1 Fees....59

9.2 Financial responsibility ....59

9.3 Confidentiality of business information ....59

9.4 Privacy of personal information....59

9.5 Intellectual property rights....59

9.6 Representations and warranties....59

9.7 Disclaimers of warranties ....59

9.8 Limitations of liability....59

9.9 Indemnities....59

9.10 Term and termination....59

9.11 Individual notices and communications with participants....59

9.12 Amendments....59

9.13 Dispute resolution provisions....59

9.14 Governing law....60

9.15 Compliance with applicable law....60

9.16 Miscellaneous provisions....60

9.17 Other provisions....60

## Figures

Figure 1: Overview – Positioning of the TR-ESOR-Middleware with TR-S.4-interface....9

Figure 2: Positioning of the TR-ESOR-Middleware with TR-512-interface ....10

Figure 3: Components of TR-ESOR....11

## Tables

Table 1: Document history ....2

Table 2: Keywords and Abbreviations....13

<!-- page: 5 -->

Table 3: Currently usable Archival Information Package and ArchiveData-Element Type(s)......45

Table 4: Actual used Preservation Evidence Record Type....46

Table 5: Actual Algorithms in Use for the generation of timestamp token....46

Table 6: Actual Algorithms in Use for the verification of timestamp token....47

Table 7: Root-CA or Trust Anchor and Subordinate CA of the external Timestamp Trust Service Provider...48

Table 8: Trust Anchor of the external Validation Trust Service Provider....49

Table 9: Supported Validation Model (Shell or Chain) of an external Validation Service....50

Table 10 : Root Certificate or Trust Anchor of the external Certificate Status Authority....50

Table 11: Supported Validation Model (Shell or Chain) of the external Certificate Status Authority......50

Table 12: Actual Algorithms in Use for the time-stamp renewal and hash-tree renewal....51

Table 13: Self-Declaration of the PSP concerning the Augmentation of Evidence Records....51

Table 14: Self-Declaration of the PSP concerning the „signature validation policy“ or „timestamp validation policy“....53

Table 15: Details of Export and Import of Export-Import-Packages....56

<!-- page: 6 -->

# 1 Introduction

## 1.1 Overview

### 1.1.1 Purpose

Trust services, as specified in Regulation (EU) No 910/2014 [eIDAS-VO] (short: eIDAS-VO), shall give participants of electronic commerce confidence in the security of these trust services. This confidence is expected to result from a set of procedures, processes and security measures, the Trust Service Provider (TSP) has established in order to minimize the operational and financial threats and risks associated.

eIDAS-VO distinguishes two trust levels with respect to trust services and providers of trust services:

• normal trust services and trust service providers (TSP) and

- qualified trust services and trust service providers (QTSPs) that need to fulfil additional legal requirements and are subject to periodical independent third party conformity assessments by accredited conformity assessment bodies (CAB).

(Q)TSP means TSP or QTSP.

Especially qualified trust services and QTSPs will fulfil such high expectations of participants. The following (qualified) trust services are defined in [eIDAS-VO]:

- creation of (qualified) certificates for signatures, seals and website authentication,

- creation of (qualified) electronic timestamps,

- validation of (qualified) electronic signatures and seals,

• preservation of (qualified) electronic signatures and seals, and

• (qualified) electronic registered delivery service.

To support the eIDAS-VO-conformant implementation of (qualified) trust services, ETSI has issued a series of standards with policy requirements that a (qualified) trust service provider may implement to achieve conformance to [eIDAS-VO].

[ETSI TS 119 511] defines policy and security requirements for operation and management practices of a (Q)TSP, which provides long-term preservation of digital signatures or general data using digital signature techniques, called Preservation Service Provider (PSP).

According to section 6.5 of [ETSI TS 119 511], PSP shall have a Preservation Evidence Policy (PEP) in place, which consists of a set of rules that specify the requirements and the internal processes to generate or to validate a preservation evidence.

To-Do-1.1.1-1) In case the PSP uses a TR-ESOR [TR-ESOR] certified product for generation and validation of preservation evidences, the following three-tiered process of generation of a PEP and a PSPS (1. BSI-PEPT, then 2. PEP of the TR-ESOR-Product Manufacturer, then 3. PSPS of the PSP) shall be fulfilled:

1) BSI published this BSI Preservation Evidence Policy Template (PEPT);

2) The TR-ESOR-Product Manufacturer shall

• copy this PEPT in his PEP,

- precise his new PEP in all cases, where there were still alternatives mentioned in the PEPT,

- fulfil all the tables, where there is written “<Must be filled in by the TR-ESOR-Product Manufacturer>”,

<!-- page: 7 -->

• publish his currently created PEP;

3) The Preservation Service Provider (PSP) shall

- fulfil in the PEP of his TR-ESOR-Product Manufacturer all the tables, where there is written “<Must be filled in by the PSP>” or there is written “<Must be filled in by the TR-ESOR-Product Manufacturer or PSP>” and the TR-ESOR-Product Manufacturer did not fill this table,

- include the supplemented PEP of his TR-ESOR-Product Manufacturer in his Preservation Service Practice Statement,

- publish his currently created PSPS and the supplemented PEP, originally provided by this TR-ESOR-Product Manufacturer, as his PEP.

The chapters 1, 2, 4.3, 4.4, 4.6, 4.7, 5.4 and 7 in their PEP(s) must then be taken into account and supplemented or adapted by the TR-ESOR-Product Manufacturer and PSP, if necessary.

This PEPT and the PEPs of the TR-ESOR-Product Manufacturer are structured according to [RFC3647], although chapters 3 to 6 (except chapter 4.3, 4.4, 4.6, 4.7, 5.4) and 8 to 9 of RFC 3647 are not applicable and do not need to be filled by the TR-ESOR-Product Manufacturer.

When the PSP supplements the PEP of the TR-ESOR-Product Manufacturer and includes it in his (published) PSPS), then the chapters 3 to 6 and 8 to 9 have to be considered by the PSP too.

Whenever an adjustment has to be made, this is highlighted in the following text under "To-Do".

A TR-ESOR-Product Manufacturer using PEP(s) on base of PEPT, as described before, and a PSP using

a) TR-ESOR certified product(s) and

b) PEP(s) and PSPS(s), created on the base of the PEPT, as described before,

fulfil the requirements of section 6.5 of [ETSI TS 119 511].

## 1.1.2 Scope of the document

The document describes a Preservation Evidence Policy Template (PEPT), that is supplemented and included in the PEP of the TR-ESOR-Product Manufacturer and this PEP of the TR-ESOR-Product Manufacturer, is then supplemented and included in the PSPS of the PSP using a TR-ESOR-Product pursuant to clause 1.1.1. To better assign the scope, TR-ESOR and its components are briefly described here (extracted from [TR-ESOR]):

An overall system for the storage and preservation of cryptographically signed documents therefore includes elements (components) and processes, which are used for

1) “The preservation over long periods of time, using digital signature techniques, of the ability to validate a digital signature, of the ability to maintain its validity status and of the ability to get a proof of existence of the associated signed data as they were at the time of the submission to the Preservation Service even if later the signing key becomes compromised, the certificate expires, or cryptographic attacks become feasible on the signature algorithm or the hash algorithm used in the submitted signature.

NOTE 1: A qualified Preservation Service for qualified electronic signatures or seals as per Regulation (EU) No 910/2014 [i.2] for which the status of technical validity needs to be preserved, is covered in this case.

<!-- page: 8 -->

NOTE 2: The validity status of a signature means the status of the signature that will not change over time. Such a status may be valid (TOTAL_PASSED according to [ETSI EN 319 102-1], [i.6]) or invalid (TOTAL_FAILED and certain cases for INDETERMINATE according to [ETSI EN 319 102-1], [i.6]).

NOTE 3: “Digital signature techniques” designates techniques based on digital signatures, time-stamps or evidence records.

2) The provision of a proof of existence of digital objects, whether they are signed or not, using digital signature techniques (digital signatures, timestamp tokens, evidence records, etc.)"[ETSI TS 119 511], clause 1

over long periods of time, in spite of obsolescence of cryptographic technology such as crypto algorithms, key sizes or hash functions, key compromises or of the loss of the ability to check the validity status of public key certificates" pursuant to [ETSI TS 119 512], even if these elements (components) and processes are not described in this PEP.

Within the following figure is an overview of the typical elements (components) with the positioning of the TR-ESOR-Product and Preservation Service:

![Figure](images/image_000001_5acb9d33020ccaa8.png)

<!-- page: 9 -->

![Figure](images/image_000002_a8edc99be575a520.png)

At this point, important to know is the positioning of the TR-ESOR-Middleware. The TR-ESOR-Middleware is limited to the functions, interfaces and components necessary for the preservation of evidence. Functions, interfaces and components going beyond this are permissible, provided they do not restrict the functions for preserving the value of evidence or endanger their security.

The TR-ESOR-Middleware includes neither the custom applications nor the actual storage or archiving systems, but rather bundles the necessary functions for the cryptographic preservation of evidence. A TR-ESOR-Middleware that complies with this Technical Guideline is capable of maintaining the probative value of signed and unsigned electronic data or documents for the entire duration of the retention period and provides the functions to preserve the evidence of cryptographically signed documents.

Therefore, securing the availability and readability of electronic documents cannot be guaranteed by the TR-ESOR-Middleware at the centre of this PEPT, but must be supported by suitable technical and organisational measures in the upstream IT applications or in the ECM-/long-term storage systems used. The participants of a Preservation Service are two parties:

- Party of the Preservation Middleware, e.g. TR-ESOR-Product Manufacturer,

• Party of the Trust Service Provider (TSP),

• the Preservation Trust Service Provider itself,

• external Trust Service Providers

- Validation Service

• Time Stamping Authority

• Certificate Status Authority.

<!-- page: 10 -->

Party of the Application Layer is the user of the Preservation Service. The Preservation Service uses the long-term storage.

In Figure 3 the main components of the TR-ESOR-Middleware and its connections to the other participants are outlined:

![Figure](images/image_000003_092814af54a9feaf.png)

Figure 3 shows technical components (e.g. ArchiSafe) of the TR-ESOR-Middleware. However, following the scope of this PEPT the details (description of components and related functions) of the technical components will be found in the separated documentations published on the website of the BSI $ ^{1} $ .

The "TR-S.4" (short: S.4) and "TR-S.512" (short: S.512) circled within TR-ESOR are interfaces according to a corresponding standard. Here, "TR-S.4" is defined according to [TR-ESOR-E]. "TR-S.512" is defined according to [ETSI TS 119 512] and profiled in [TR-ESOR-TRANS]. The interface profiles are considered in chapter 7.2.

The TR-ESOR-Middleware supports the preservation of cryptographically signed or unsigned documents. To do so, the following minimal functional requirements are fulfilled:

- the storage of cryptographically unsigned and cryptographically signed data, possibly including already existing Evidence Records pursuant to [RFC4998] or [RFC6283],

- the retrieval of Archival Information Package (AIP), also called preservation object container,

- the retrieval of suitable Evidence Records of the authenticity and integrity of the stored data,

- the deletion of data as Archival Information Package,

- Only TR-ESOR-V1.2.2 or higher: the traceable update of already archived metadata and payload data and credentials $ ^{2} $ , which also includes the addition of further metadata and payload data to already archived data structures,

$ ^{1} $  See the TR-ESOR short link for DE:https://www.bsi.bund.de/tr-esor and EN: https://www.bsi.bund.de/EN/tr-esor.

$ ^{2} $  E.g. supplemental evidence data and technical evidence records are credentials.

<!-- page: 11 -->

- Only TR-ESOR V1.3 and higher: Verifying the Archival Information Package including the supplemental evidence data and technical evidence records (Evidence Records) that are contained therein or were additionally transferred

- Only TR-ESOR V1.3 and higher: The retrieval of Preservation Profiles according to [ETSI TS 119 512], RetrieveInfo.

Furthermore, the following functions are possible options:

- Targeted retrieval of individual data elements from an individual archive data object (group) without having to return the respective entire archive data object (group) to the IT application.$ ^{3} $

- Only TR-ESOR V1.2.1: the traceable update of already archived metadata and payload data, which also includes the addition of further metadata and payload data to already archived data structures.

- Only TR-ESOR V1.2.1 and V1.2.2 Verifying the Archival Information Package including the supplemental evidence data and technical evidence records (Evidence Records) that are contained therein or were additionally transferred.

- Only TR-ESOR V1.3 and higher: The retrieval of data and event logs according to [ETSI TS 119 512], RetrieveTrace.

## 1.2 Document Name and Identification

This PEP is named with “Preservation Evidence Policy Template for TR-ESOR” (PEPT).

This PEPT is identified with the following URL:

http://www.bsi.bund.de/DE/tr-esor/prespolicy/default/1.0

To-Do-1.2-1 : The TR-ESOR-Product Manufacturer shall determine a unique OID of his supplemented PEP, based on the PEPT and publish this supplemented PEP with this OID.

To-Do-1.2-2 : The PSP shall also determine a unique OID of his completed PEP and publish this completed PEP with this OID.

This PEPT and the PEPs, derived from the PEPT are structured according to [RFC3647].

## 1.3 Preservation Service Participants

Beside the Preservation Client and the Preservation Service, the following external (Q)TSPs are used for the TR-ESOR-Middleware:

• Time Stamping Authority issuing qualified timestamps,

- Validation Service to validate (qualified) electronic signatures, seals or timestamps,

• Certificate Status Authority to validate certificates.

More information are to be found in clause 7.7.3.

## 1.4 Preservation Usage

This PEPT is reduced to the case “Preservation service with storage [WST]” pursuant to [ETSI TS 119 511], clause 4.1.2.

$ ^{3} $  This function can be used, for example, to create search indices, determine the object owner, determine the minimum retention period, or retrieve electronic signatures.

<!-- page: 12 -->

The Preservation Service is used to fulfil the following goals:

- "http://uri.etsi.org/19512/goal/pgd

The preservation goal "Preservation of General Data" (PGD) provides a proof of existence over long periods of time of the submission data object (SubDO) submitted to the Preservation Service.

NOTE 1: The PGD goal does not distinguish between signed and unsigned data.

- http://uri.etsi.org/19512/goal/pds

The preservation goal "Preservation of Digital Signatures" (PDS) extends over long periods of time the ability to validate a digital signature, to maintain its validity status and to get a proof of existence of the associated signed data.

- http://uri.etsi.org/19512/goal/aug

The preservation goal "Augmentation" (AUG) indicates that the Preservation Service supports the augmentation of submitted preservation evidences."4

## 1.5 Policy administration

This PEPT is subject to continuous further improvement and adaptation to new requirements. The continuation must be orderly, i.e. agreed versions of the PEPT must be released in a formal act. Formally released versions or patches are published on the BSI website. The publication is regulated.

The Federal Office for Information Security (BSI) is technically responsible for the formulation and supervision of these PEPTs.

Address: Bundesamt für Sicherheit in der Informationstechnik (BSI)

Post Office Box 20 03 63

53133 Bonn

Tel.: +49 228 99 9582-0

E-Mail: tresor@bsi.bund.de

Internet: https://www.bsi.bund.de

## 1.6 Definitions and acronyms

Table 2: Keywords and Abbreviations

<table><tr><td>Abbreviation</td><td>Keyword</td></tr><tr><td>[ABC]</td><td>for: document ABC</td></tr><tr><td>AOID</td><td>Archive Data Object Identifier</td></tr><tr><td>ASiC-AIP</td><td>Associated Signature Container (ASiC)-Archival Information Package</td></tr><tr><td>ATS</td><td>ArchiveTimeStamp</td></tr><tr><td>AUG</td><td>Augmentation</td></tr><tr><td>CA</td><td>Certification Authority</td></tr><tr><td>CAB</td><td>Conformity Assessment Body</td></tr><tr><td>CRL</td><td>Certificate Revocation List</td></tr><tr><td>DMS</td><td>Data Management System</td></tr><tr><td>eIDAS-VO</td><td>REGULATION (EU) No 910/2014 OF THE EUROPEAN PARLIAMENT AND OF THE COUNCIL of 23 July 2014 on electronic identification and trust service for electronic</td></tr></table>

$ ^{4} $  See [ETSI TS 119 512, clause 4.2].

<!-- page: 13 -->

<table><tr><td>Abbreviation</td><td>Keyword</td></tr><tr><td></td><td>transactions in the internal market and repealing Directive 1999/93/EC</td></tr><tr><td>et. seq.</td><td>et sequence</td></tr><tr><td>ECM</td><td>Enterprise Content Management</td></tr><tr><td>EU</td><td>European Union</td></tr><tr><td>EUMS</td><td>European Union Member State</td></tr><tr><td>GDPR</td><td>General Data Protection Regulation</td></tr><tr><td>IS-Policy</td><td>Information Security Policy (see e.g. [EN 319 401], chapter 6.3.)</td></tr><tr><td>IT</td><td>Information Technology</td></tr><tr><td>LXAIP</td><td>Logically XML formatted Archival Information Package</td></tr><tr><td>NC</td><td>Non-Conformity</td></tr><tr><td>OCSP</td><td>Online Certificate Status Protocol</td></tr><tr><td>OID</td><td>Object Identifier</td></tr><tr><td>OVR</td><td>Overall</td></tr><tr><td>PDS</td><td>Preservation of Digital Signature</td></tr><tr><td>PEP</td><td>Preservation Evidence Policy</td></tr><tr><td>PEPT</td><td>Preservation Evidence Policy Template</td></tr><tr><td>PGD</td><td>Preservation of General Data</td></tr><tr><td>PI</td><td>Potential for Improvement</td></tr><tr><td>PO</td><td>Preservation Object</td></tr><tr><td>POC</td><td>Preservation Object Container</td></tr><tr><td>PP</td><td>Preservation Profiles</td></tr><tr><td>PRP</td><td>Preservation Service Protocol</td></tr><tr><td>PS</td><td>Preservation Service</td></tr><tr><td>PSP</td><td>Preservation Service Provider</td></tr><tr><td>PSPS</td><td>Preservation Service Practice Statement</td></tr><tr><td>QES</td><td>Qualified Electronic Signature or qualified electronic seal</td></tr><tr><td>QTSP</td><td>Qualified Trust Service Provider</td></tr><tr><td>(Q)TPS</td><td>TSP or QTSP</td></tr><tr><td>QPSP</td><td>Qualified Preservation Service Provider</td></tr><tr><td>(Q)PSP</td><td>PSP or QPSP</td></tr><tr><td>R</td><td>Recommendation</td></tr><tr><td>SA</td><td>Subscriber Agreement</td></tr><tr><td>SSL</td><td>Secure Sockets Layer</td></tr><tr><td>SubDO</td><td>Submission Data Object</td></tr><tr><td>SVP</td><td>Signature Validation Policy</td></tr><tr><td>T&amp;C</td><td>Terms and Conditions</td></tr><tr><td>TL</td><td>Trusted List</td></tr><tr><td>TR-ESOR</td><td>DE: Technische Richtlinie zur Beweiserhaltung kryptographisch signierter DokumenteEN: Technical Guideline for Preservation of Evidence of Cryptographically Signed Documents</td></tr><tr><td>TSA</td><td>Time-Stamping Authority</td></tr><tr><td>TSP</td><td>Trust Service Provider</td></tr><tr><td>TS-Policy</td><td>Trust Service Policy</td></tr></table>

<!-- page: 14 -->

<table><tr><td>Abbreviation</td><td>Keyword</td></tr><tr><td>TSPS</td><td>Trust Service Practice Statement (see e.g. [EN 319 401], chapter 6.1.)</td></tr><tr><td>UTC</td><td>Coordinated Universal Time</td></tr><tr><td>WOS</td><td>Without Storage</td></tr><tr><td>WST</td><td>With Storage</td></tr><tr><td>WTS</td><td>With Temporary Storage</td></tr><tr><td>XAIP</td><td>XML formatted Archival Information Package</td></tr><tr><td>XML</td><td>Extensible Markup Language</td></tr></table>

<!-- page: 15 -->

# 2 Publication and Repository Responsibilities

## 2.1 Repositories

The valid versions of this PEP Template, module descriptions of ArchiSafe, ArchiSig and Krypto and other relevant documents are available for download on the TR-ESOR websites of BSI:

English at http://www.bsi.bund.de/EN/tr-esor, in German at http://www.bsi.bund.de/DE/tr-esor.

The versions are listed with a description of the extension or change and the date in a list of changes available on the TR-ESOR web pages of BSI.

## 2.2 Storage of preservation evidences or publication of the preservation evidence policy template

TR-ESOR as middleware of the Preservation Service is responsible for preservation of evidences of cryptographically signed and unsigned documents based on Evidence Records based on Merkle-Hash-treed defined in [RFC4998] or [RFC6283] (see [TR-ESOR-M.3], clause 3 4).

To-Do-2.2-1 The ArchiSig-Module shall have a secure data storage, that is part of or allocated to the ArchiSig-Module, to store the ArchiveTimeStamp and the archive data object ID (see [TR-ESOR-M.3], Chapter 3.1, (A3.1-6)) in such a way, that concerning the hash trees a hash value corresponding to an AOID and, if applicable, VersionID can be identified with absolute certainty at any time".

To-Do-2.2-2 The BSI PEP template PEPT shall be published on the German BSI web site https://www.bsi.bund.de/DE/tr-esor and on the English web site https://www.bsi.bund.de/EN/tr-esor.

## 2.3 Time or frequency of publication

As described in chapter 1.5 this PEP template administration follows a standardised and regular process. The PEP template and other documents, mentioned in chapter 2.1, can only be edited and published from authorized personnel of the BSI.

A change/update of the actual PEP template version will take place, if at least a new version of [TR-ESOR] is published.

To-Do-2.3-1) If the used cryptographic algorithm(s) and its parameter(s) have to be changed, e.g. on base of [ETSI TS 119 511] and [SOG_IS], the PEP of the TR-ESOR-Product Manufacturer shall be changed.

To-Do-2.3-2) Then the PSP shall supplement this new PEP of his TR-ESOR-Product Manufacturer and include it in his PSPS as soon as the cryptographic algorithm(s) in his Preservation Service in production is(are) changed (see (OVR-6.4-13, OVR-6.4-14)) and publish his newly completed PSPS and PEP.

See also:

"If one of the algorithms or parameters which were used in a preservation evidence, is thought to become less secure or the validity of a relevant certificate is going to expire, the preservation evidence shall be augmented by the preservation service according to a new version of the preservation evidence policy during the preservation period" ([ETSI TS 119 511], OVR-7.14-02).

To-Do-2.3-3) In addition, if one or more external trust service providers are to be changed, the PSPS and PEP of the PSP shall be changed.

<!-- page: 16 -->

# 3 Identification and Authentication

Not applicable for Preservation Evidence Policy.

## 3.1 Naming

Not applicable for Preservation Evidence Policy.

## 3.2 Initial identity validation

Not applicable for Preservation Evidence Policy.

## 3.3 Identification and Authentication for modification requests

Not applicable for Preservation Evidence Policy.

## 3.4 Identification and Authentication for deleting requests

Not applicable for Preservation Evidence Policy.

<!-- page: 17 -->

# 4 Preservation Service Life-Cycle Operational Requirements

## 4.1 Preservation Service Application

Not applicable for Preservation Evidence Policy.

## 4.2 Preservation Service application processing

Not applicable for Preservation Evidence Policy.

## 4.3 Preservation Evidence Record issuance

The TR-ESOR-Middleware of the PSP may create Preservation Evidence Records pursuant to ([RFC4998] clause 4.2 or [RFC6283] clause 3.2), ([TR-ESOR-M.3]) and ([TR-ESOR-ERS]).

The TR-ESOR-Product Manufacturer shall precise in his PEP in chapter 7.7.1, whether his Preservation Product supports [RFC4998] or [RFC6283] or both Evidence Record formats.

The algorithm is chosen on base of [ETSI TS 119 312] pursuant to ([TR-ESOR-M.2], clause 4, (A4.0-1)).

To-Do-4.3-1) The TR-ESOR-Product Manufacturer shall precise in his PEP in clause 7.7.1, which algorithms currently are used by his Preservation Product.

To-Do-4.3-2) The PSP shall complete the supplemented PEP of the TR-ESOR-Product Manufacturer, include the completed PEP in his PSPS and then publish his completed PEP and his completed PSPS.

More details are to be found in clause 7.7.1.

NOTE 1: Therefore, ([ETSI TS 119 511], OVR-6.5-03 and OVR-6.5-04) are fulfilled by this PEPT, supplemented by the TR-ESOR-Product Manufacturer and PSP later on.

## 4.4 Preservation Evidence Record acceptance

The TR-ESOR-Middleware of the PSP validates Preservation Evidence Records pursuant to ([RFC4998] clause 4.3/5.3 or [RFC4283] clause 3.3) and [TR-ESOR-ERS], clause 3.6, clause 5.2).

NOTE 1: Whether [RFC4998] or [RFC6283] or both Evidence Record formats are supported by the Preservation Product, is to be stated by the TR-ESOR-Product Manufacturer or PSP in chapter 7.7.1, Table 4 in their PEP.

More details are to be found in clause 7.7.2

NOTE 2: Therefore, [ETSI TS 119 511], OVR-6.5-06 is fulfilled by this PEPT and the supplemented PEP of the TR-ESOR-Product Manufacturer and the completed PEP of the PSP.

## 4.5 Preservation Object modification

Not applicable for Preservation Evidence Policy.

## 4.6 Preservation Evidence Record usage

Not applicable for Preservation Evidence Policy.

<!-- page: 18 -->

# 4.7 Preservation Evidence Record renewal

The TR-ESOR-Middleware of the PSP augments Preservation Evidence Records pursuant to ([RFC4998] or [RFC6283] and [TR-ESOR-M.3] and [TR-ESOR-ERS]) by time-stamp renewal and hash-tree renewal.

How the time-stamp renewal and hash-tree renewal are performed is specified in clause 4.2.1 and 4.2.2 of [RFC6283] and clause 5 of [RFC4998].

The algorithm is chosen on base of [ETSI TS 119 312] pursuant to ([TR-ESOR-M.2], clause 4, (A4.0-1)). More details are to be found in clause 7.7.4.

NOTE 1: The decision, whether [RFC4998] or [RFC6283] or both Evidence Record formats are supported by the TR-ESOR-Product Manufacturer and PSP, is to be found in chapter 7.7.1, Table 4 in the supplemented PEP of the TR-ESOR-Product Manufacturer.

To-Do-4.6-1) The TR-ESOR-Product Manufacturer shall precise in clause 7.7.4, Table 12, which algorithms currently are used by this Preservation Product.

To-Do-4.6-2) The PSP shall complete the supplemented PEP of the TR-ESOR-Product Manufacturer, include the completed PEP in his PSPS and then publish his completed PEP and his completed PSPS.

Therefore, it is clearly specified, which algorithms currently are used by this Preservation Product of the TR-ESOR-Product Manufacturer and this Preservation Service of the PSP.

NOTE 2: Therefore, this PEPT and the supplemented PEP of the TR-ESOR-Product Manufacturer and the completed PEP of the PSP fulfil ([ETSI TS 119 511], OVR-6.5-03, OVR-6.5-04 and OVR-6.5-07).

# 4.8 Preservation Export-Import

[TR-ESOR-M.3], clause 2.7 describes different methods with different Export-Import data formats with different interfaces for exporting and importing export-import package(s) pursuant to [TR-ESOR-M.3], clause 2.7.

NOTE 1: The decision, which of the alternatives pursuant to [TR-ESOR-M.3], clause 2.7, are supported by the TR-ESOR-Product Manufacturer or PSP, is to be found in chapter 7.7.6, Table 15, added by the TR-ESOR-Product Manufacturer.

To-Do-4.7-1) The PSP shall complete the supplemented PEP of the TR-ESOR-Product Manufacturer, include the completed PEP in his PSPS and then publish his completed PEP and his completed PSPS.

NOTE 2: Therefore, this PEPT and the supplemented PEP of the TR-ESOR-Product Manufacturer and the completed PEP of the PSP, fulfils ([ETSI TS 119 511], OVR-6.1-07, OVR-6.1-08, OVR-6.2-05, OVR-6.5-03, OVR-6.5-08.

# 4.9 Certificate re-key

Not applicable for Preservation Evidence Policy.

# 4.10 Preservation Data Deletion

Not applicable for Preservation Evidence Policy.

<!-- page: 19 -->

# 4.11 Preservation Status Services

Not applicable for Preservation Evidence Policy.

# 4.12 Key escrow and recovery

Not applicable for Preservation Evidence Policy.

# 4.13 End of subscription

Not applicable for Preservation Evidence Policy.

<!-- page: 20 -->

# 5 Facility, Management and Operational Controls

Not applicable for Preservation Evidence Policy.

## 5.1 Physical controls

Not applicable for Preservation Evidence Policy.

## 5.2 Procedural controls

Not applicable for Preservation Evidence Policy.

## 5.3 Personnel controls

Not applicable for Preservation Evidence Policy.

## 5.4 Audit logging procedures

The TR-ESOR-Middleware offers comprehensive and configurable options for logging any access to the preservation system.

See

• [TR-ESOR], clause 5, (A5.1-1), (A5.1-17),

• [TR-ESOR], clause 5 (A5.1-33), (A5.2-1)

• [TR-ESOR-M.1], clause (A4.0-3)

• [TR-ESOR-M.1], clause (A4.4-6)

• [TR-ESOR-M.2], clause (A6.2-3)).

## 5.5 Records archival

Not applicable for Preservation Evidence Policy.

## 5.6 Algorithm changeover

Not applicable for Preservation Evidence Policy.

## 5.7 Compromise and disaster recovery

Not applicable for Preservation Evidence Policy.

## 5.8 Preservation Service termination

Not applicable for Preservation Evidence Policy.

## 5.9 End of the Preservation Period

To-Do-5.9-1) : The TR-ESOR-Product Manufacturer shall precise in this clause in his PEP, what happens to the archived Data Objects at the end of the preservation period.

To-Do-5.9-2) : The PSP shall complete the supplemented PEP of his “TR-ESOR-Product Manufacturer”, especially finalise this clause, then include the completed PEP in his PSPS and publish his completed PEP and his completed PSPS.

<!-- page: 21 -->

# 6 Technical Security Controls

The TR-ESOR Middleware uses cryptographic algorithm as described in [TR-ESOR-M.2].

To-Do-6.0-1) The TR-ESOR-Product Manufacturer and the PSP should also consider the national recommendations of its country.

To-Do-6.0-2) TR-ESOR-Product Manufacturer and the PSPs should consider the recommendations of “Bundesnetzagentur” (BNetzA), if they operate in Germany: https://www.bundesnetzagentur.de/EVD/DE/Fachkreis/Empfehlungen/_function/Empfehlungen-table.html#FAQ961416

## 6.1 TR-ESOR Modules

Not applicable for Preservation Evidence Policy.

## 6.2 Private Key Protection and Cryptographic Module Engineering Controls

Not applicable for Preservation Evidence Policy.

### 6.2.1 Private Key Protection

Not applicable for Preservation Evidence Policy.

### 6.2.2 Protection of the Cryptographic Module

Not applicable for Preservation Evidence Policy.

### 6.2.3 Configuration of the Cryptographic Module

Not applicable for Preservation Evidence Policy.

## 6.3 Other aspects of key pair management

Not applicable for Preservation Evidence Policy.

## 6.4 Activation data

Not applicable for Preservation Evidence Policy.

## 6.5 Computer security controls

Not applicable for Preservation Evidence Policy.

## 6.6 Life cycle technical controls

Not applicable for Preservation Evidence Policy.

## 6.7 Network security controls

Not applicable for Preservation Evidence Policy.

<!-- page: 22 -->

# 6.8 Time stamping

Not applicable for Preservation Evidence Policy.

<!-- page: 23 -->

# 7 Formats and Profiles

## 7.1 Algorithm change

To-Do-7.1-1) The TR-ESOR-Middleware shall react before the expiration of the security suitability of the used algorithms and related parameters. Based on monitoring the suitability of the cryptographic algorithms based on [ETSI TS 119 312] and [SOG_IS], the TR-ESOR-Middleware performs time-stamp-or hash-tree-renewals as specified in [RFC4998] and/or [RFC6283].

See also TR-ESOR V1.2.1/V1.2.2/V1.3:

- [TR-ESOR-M.2], clause 4, (A4.2-1), (A4.2-2)), (A4.2-3), clause 6.3 (A6.3-1) and

TR-ESOR V1.2.1/V1.2.2

• [TR-ESOR-APP], M.2, clause 4, (A4.0-1),

or

TR-ESOR V13:

• [TR-ESOR-M.2], clause 4, (A4.0-1).

The Crypto Module of TR-ESOR supports a fast and easy algorithm and parameter exchange according to [TR-ESOR-M.2], clause (A3.2-1) and clause 6.3 and [TR_03112].

To-Do-7.1-2) The ArchiSig Module of TR-ESOR should have a secondary data basis (see [TR-ESOR-M.3], clause 4.8 (A4.8-7). The secondary data basis of the ArchiSig Module uses other algorithm and parameters as the primary data basis. Nevertheless, a fast and easy algorithm change is guaranteed too.

## 7.2 Preservation Profile

The definition of the Preservation Profile Scheme is to be found in ([ETSI TS 119 512], clause 5.4.7).

In context of BSI TR 03125 TR-ESOR, there exist currently the following four Preservation Profiles:

1 TR-ESOR V1.2.1/V1.2.2 with the TR-S.4-Interface:

a) BSI-TR-ESOR-v1.2.1-S4-Profile.xml with the identifier: http://www.bsi.bund.de/tr-esor/V1.2.1/profile/S.4/v1.0

b) BSI-TR-ESOR-v1.2.2-S4-Profile.xml with the identifier: http://www.bsi.bund.de/tr-esor/V1.2.2/profile/S.4/v1.0

c) BSI-TR-ESOR-v1.3-S4-Profile.xml with the identifier: http://www.bsi.bund.de/tr-esor/V1.3/profile/S.4/v1.0_MAX or http://www.bsi.bund.de/tr-esor/V1.3/profile/S.4/v1.0_MIN

or

<!-- page: 24 -->

2 TR-ESOR V1.2.1/V1.2.2 with the TS 119 512-Interface TR-512 together with or without the “ETSI TS119512 TR-ESOR Transformer” $ ^{5} $ :

a) BSI-TR-ESOR-v1.2.1-ETSI-TS-119512-v1.1.2-Profile.xml with the identifier http://www.bsi.bund.de/tr-esor/V1.2.1/profile/preservation-api/v1.1.2
NOTE1: Only with the “ETSI TS119512 TR-ESOR Transformator”

b) BSI-TR-ESOR-v1.2.2-ETSI-TS-119512-v1.1.2-Profile.xml with the identifier http://www.bsi.bund.de/tr-esor/V1.2.2/profile/preservation-api/v1.1.2.

c) BSI-TR-ESOR-v1.3-ETSI-TS-119512-v1.1.2-Profile_MAX_LOCAL.xml with the identifier http://www.bsi.bund.de/tr-esor/V1.3/profile/preservation-api/v1.1.2_MAX or BSI-TR-ESOR-v1.3-ETSI-TS-119512-v1.1.2-Profile_MIN_LOCAL.xml http://www.bsi.bund.de/tr-esor/V1.3/profile/preservation-api/v1.1.2_MIN

## 7.2.1 Profile identifier http://www.bsi.bund.de/tr-esor/V1.2.1/profile/S.4/v1.0

This is the Preservation Profile for TR-ESOR V1.2.1 with the TR-S.4-Interface.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<pres:Profile xmlns:pres="http://uri.etsi.org/19512/v1.1.1#"
    xmlns:md="http://docs.oasis-open.org/dss-x/ns/metadata"
    xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
    xsi:schemaLocation="https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/tr-esor-schema-standalone-v1_2_1_zip.zip">
    <!-- ===================== -->
    <!-- Profile of BSI-TR-ESOR TR-S.4 V1.2.1-Interface -->
    <!-- ===================== -->
    <!-- Version from 12.11.2020 -->
    <!-- ===================== -->
    <md:ProfileIdentifier>http://www.bsi.bund.de/tr-esor/V1.2.1/profile/S.4/v1.0</md:ProfileIdentifier>
    <md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_E_V1_2_1.pdf</md:Specification>
    <md:Description xml:lang="EN">The present Profile describes the interface of the BSI-TR-ESOR TR-S.4. V1.2.1</md:Description>
    <md:Operation>
    <md:Name>ArchiveSubmissionRequest</md:Name>
    <md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_E_V1_2_1.pdf</md:Specification>
    <md:Description xml:lang="DE">See Clause 3.1.</md:Description>
    </md:Operation>
    <md:Operation>
    <md:Name>ArchiveUpdateRequest</md:Name>
    <md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_E_V1_2_1.pdf</md:Specification>
```

$ ^{5} $  See https://github.com/de-bund-bsi-tr-esor/tresor-ETSITS119512-transformator and https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_TRANS_V1_2_2-Appendix.pdf.

<!-- page: 25 -->

```xml
<md:Description xml:lang="DE">See Clause 3.2.</md:Description>
</md:Operation>
<md:Operation>
    <md:Name>ArchiveRetrievalRequest</md:Name>
    <md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_E_V1_2_1.pdf</md:Specification>>
    <md:Description xml:lang="DE">See Clause 3.3.</md:Description>
</md:Operation>
<md:Operation>
    <md:Name>ArchiveEvidenceRequest</md:Name>
    <md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_E_V1_2_1.pdf</md:Specification>
    <md:Description xml:lang="DE">See Clause 3.4.</md:Description>
</md:Operation>
<md:Operation>
    <md:Name>ArchiveDeletionRequest</md:Name>
    <md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_E_V1_2_1.pdf</md:Specification>
    <md:Description xml:lang="DE">See Clause 3.5.</md:Description>
</md:Operation>
<md:Operation>
    <md:Name>ArchiveDataRequest</md:Name>
    <md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_E_V1_2_1.pdf</md:Specification>
    <md:Description xml:lang="DE">See Clause 3.6.</md:Description>
</md:Operation>
<md:Operation>
    <md:Name>VerifyRequest</md:Name>
    <md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_E_V1_2_1.pdf</md:Specification>
    <md:Description xml:lang="DE">See Clause 3.7.</md:Description>
</md:Operation>
<md:Policy>
    <md:PolicyByRef>
    <md:PolicyID>
    http://www.bsi.bund.de/DE/tr-esor/prespolicy/default/1.0
    </md:PolicyID>
    </md:PolicyByRef>
</md:Policy>
<md:Policy>
    <md:PolicyByRef>
    <md:PolicyID>
    http://www.bsi.bund.de/DE/tt-esor/sigpolicy/verify-xaip
    </md:PolicyID>
</md:PolicyByRef>
</md:Policy>
<md:Policy>
    <md:PolicyByRef>
    <md:PolicyID>
    http://ww.bsi.bund.de/DE/tt-esor/sigpolicy/verify-timestamp
    </md:PolicyID>
</md:PolicyByRef>
</md:Policy>
<pres:SchemeIdentifier>
http://uri.etsi.org/19512/scheme/pds+pgd+aug+wst+ters
</pres:SchemeIdentifier>
<pres:ProfileValidityPeriod>
```

<!-- page: 26 -->

```xml
<pres:ValidFrom>2020-01-01T00:00:00Z</pres:ValidFrom>
</pres:ProfileValidityPeriod>
<pres:PreservationStorageModel>WithStorage</pres:PreservationStorageModel>
<pres:PreservationGoal>http://uri.etsi.org/19512/goal/pds</pres:PreservationGoal>
<pres:PreservationGoal>http://uri.etsi.org/19512/goal/pgd</pres:PreservationGoal>
<pres:PreservationGoal>http://uri.etsi.org/19512/goal/aug</pres:PreservationGoal>
<pres:EvidenceFormat>
    <md:FormatID>urn:ietf:rfc:4998</md:FormatID>
    <md:Specification>https://ietf.org/rfc/rfc4998.txt</md:Specification>
</pres:EvidenceFormat>
<pres:EvidenceFormat>
    <md:FormatID>urn:ietf:rfc:6283</md:FormatID>
    <md:Specification>https://ietf.org/rfc/rfc6283.txt</md:Specification>
</pres:EvidenceFormat>
</pres:Profile>
```

To-Do-7.2.1-1): If the TR-ESOR-Product Manufacturer supports this Preservation Profile, he shall

a) decide, which Evidence Format is used in this Preservation Product,

b) precise the Evidence Format in his PEP, based on this PEPT, here and in chapter 7.7.1,

c) delete the second <pres:EvidenceFormat>, not used, in his Preservation Profile and

d) publish his completed Preservation Profile.

To-Do-7.2.1-2) If the TR-ESOR-Product Manufacturer supports this Preservation Profile, the PSP also shall publish this Preservation Profile, if his TR-ESOR-Product in production supports this Preservation Profile.

## 7.2.2 Profile identifier http://www.bsi.bund.de/tr-esor/V1.2.2/profile/S.4/v1.0

This is the Preservation Profile for TR-ESOR V1.2.2 with TR-S.4 Interface.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<pres:Profile xmlns:pres="http://uri.etsi.org/19512/v1.1.1#"
    xmlns:md="http://docs.oasis-open.org/dss-x/ns/metadata"
    xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
    xsi:schemaLocation="https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/tr-esor-schema-standalone-v1_2_2_zip.zip">
    <!-- ===================== -->
    <!-- Profile of BSI-TR-ESOR TR-S.4 V1.2.2 Interface -->
    <!-- ===================== -->
    <!-- (12.11.2021) -->
    <!-- ===================== -->
    <md:ProfileIdentifier>http://www.bsi.bund.de/tr-esor/V1.2.2/profile/S.4/v1.0</md:ProfileIdentifier>
    <md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_E_V1_2_2.pdf</md:Specification>
    <md:Description xml:lang="EN">The present Profile describes the interface of the BSI-TR-ESOR TR-S.4. V1.2.2</md:Description>
    <md:Operation>
    <md:Name>ArchiveSubmissionRequest</md:Name>
    <md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_E_V1_2_2.pdf</md:Specification>
    <md:Description xml:lang="DE">See Clause 3.1.</md:Description>
```

<!-- page: 27 -->

```xml
</md:Operation>
<md:Operation>
    <md:Name>ArchiveUpdateRequest</md:Name>
    <md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_E_V1_2_2.pdf</md:Specification>
    <md:Description xml:lang="DE">See Clause 3.2.</md:Description>
</md:Operation>
<md:Operation>
    <md:Name>ArchiveRetrievalRequest</md:Name>
    <md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_E_V1_2_2.pdf</md:Specification>
    <md:Description xml:lang="DE">See Clause 3.3.</md:Description>
</md:Operation>
<md:Operation>
    <md:Name>ArchiveEvidenceRequest</md:Name>
    <md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_E_V1_2_2.pdf</md:Specification>
    <md:Description xml:lang="DE">See Clause 3.4.</md:Description>
</md:Operation>
<md:Operation>
    <md:Name>ArchiveDeletionRequest</md:Name>
    <md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_E_V1_2_2.pdf</md:Specification>
    <md:Description xml:lang="DE">See Clause 3.5.</md:Description>
</md:Operation>
<md:Operation>
    <md:Name>ArchiveDataRequest</md:Name>
    <md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_E_V1_2_2.pdf</md:Specification>
    <md:Description xml:lang="DE">See Clause 3.6.</md:Description>
</md:Operation>
<md:Operation>
    <md:Name>VerifyRequest</md:Name>
    <md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_E_V1_2_2.pdf</md:Specification>
    <md:Description xml:lang="DE">See Clause 3.7.</md:Description>
</md:Operation>
<md:Policy>
    <md:PolicyByRef>
    <md:PolicyID>
    http://www.bsi.bund.de/DE/tr-esor/prespolicy/default/1.0
    </md:PolicyID>
    </md:PolicyByRef>
</md:Policy>
<md:Policy>
    <md:PolicyByRef>
    <md:PolicyID>
    http://www.bsi.bund.de/DE/tre-esor/sigpolicy/verify-xaip
    </md:PolicyID>
</md:PolicyByRef>
</md:Policy>
<md:PolicyByRef>
    <md:PolicyID>
    http://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-timestamp
    </md:PolicyID>
```

<!-- page: 28 -->

```xml
</md:PolicyByRef>
</md:Policy>
<pres:SchemeIdentifier>
http://uri.etsi.org/19512/scheme/pds+pgd+aug+wst+ers
</pres:SchemeIdentifier>
<pres:ProfileValidityPeriod>
<pres:ValidFrom>2020-01-01T00:00:00Z</pres:ValidFrom>
</pres:ProfileValidityPeriod>
<pres:PreservationStorageModel>WithStorage</pres:PreservationStorageModel>
<pres:PreservationGoal>http://uri.etsi.org/19512/goal/pds</pres:PreservationGoal>
<pres:PreservationGoal>http://uri.etsi.org/19512/goal/pgd</pres:PreservationGoal>
<pres:PreservationGoal>http://uri.etsi.org/19512/goal/aug</pres:PreservationGoal>
<pres:EvidenceFormat>
    <md:FormatID>urn:ietf:rfc:4998</md:FormatID>
    <md:Specification>https://ietf.org/rfc/rfc4998.txt</md:Specification>
</pres:EvidenceFormat>
<pres:EvidenceFormat>
    <md:FormatID>urn:ietf:rfc:6283</md:FormatID>
    <md:Specification>https://ietf.org/rfc/rfc6283.txt</md:Specification>
</pres:EvidenceFormat>
```

To-Do-7.2.2-1) If the TR-ESOR-Product Manufacturer supports this Preservation Profile, he shall

a) decide which Evidence Format is used in his Preservation Product,

b) precise the Evidence Format in his PEP, based on this PEPT, here and in chapter 7.7.1,

c) delete the second <pres:EvidenceFormat>, not used, in his Preservation Profile, and

d) publish his Preservation Profile.

To-Do-7.2.2-2) The PSP also shall publish this Preservation Profile, if his TR-ESOR-Product in production supports this Preservation Profile.

## 7.2.3 Profile identifier http://www.bsi.bund.de/tr-esor/V1.3/profile/S.4/v1.0_MAX

There are two preservation profiles, a Preservation MAX-Profile with the maximal amount of operations and a Preservation MIN-Profile, with a minimum amount of operations, which shall be realised. The Preservation MIN-Profile is only published on the BSI-Website: https://www.bsi.bund.de/tr-esor (DE) and https://www.bsi.bund.de/EN/tr-esor (EN).

This is the Preservation MAX-Profile of
<MERGE>

TR-ESOR V1.3 with the TR-S.4-interface $ ^{6} $ , ETSI TS119512 TR-ESOR Transformator $ ^{7} $ , created on 10 $ ^{th} $  of February 2022. Updates of this Preservation Profile, created later on, will be published on the BSI-Website: https://www.bsi.bund.de/tr-esor (DE) and https://www.bsi.bund.de/EN/tr-esor (EN).

<?xml version="1.0" encoding="UTF-8"?>
<pres:Profile xmlns:pres="http://uri.etsi.org/19512/v1.1.2#" xmlns:md="http://docs.oasis-open.org/dss-x/ns/metadata" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="http://uri.etsi.org/19512/v1.1.2#" /19512-Preservation-API_V.1.1.2.xsd">
    <!-- =========== -->

$ ^{6} $  See
https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_E_V1_2_2.pdf.
 $ ^{7} $  See https://github.com/de-bund-bsi-tr-esor/tresor-ETSITS119512-transformator.

<!-- page: 29 -->

```xml
<!-- Profile of BSI-TR-ESOR-S.4-V1.3 Interface (MAX) -->
<!-- ===================-->
<!-- 10.02.2022) -->
<!-- ===================-->
<md:ProfileIdentifier>http://www.bsi.bund.de/tr-esor/V1.3/profile/S.4/v1.0_MAX</md:ProfileIdentifier>
<md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_E_V1_3.pdf</md:Specification>
<md:Description xml:lang="DE">The present Profile describes the interface of the BSI-TR-ESOR-S.4. V1.3</md:Description>
<md:Operation>
<md:Name>ArchiveSubmission</md:Name>
<md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_E_V1_3.pdf</md:Specification>
<md:Description xml:lang="EN">See Clause 3.1</md:Description>
<md:Input>
<md:Name>ArchiveSubmissionRequest</md:Name>
<md:Description xml:lang="EN">See Clause 3.1.1</md:Description>
</md:Input>
<md:Output>
<md:Name>ArchiveSubmissionResponse</md:Name>
<md:Description xml:lang="EN">See Clause 3.1.2</md:Description>
</md:Output>
</md:Operation>
<md:Operation>
<md:Name>ArchiveUpdate</md:Name>
<md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_E_V1_3.pdf</md:Specification>
<md:Description xml:lang="DE">See Clause 3.2</md:Description>
<md:Input>
<md:Name>ArchiveUpdateRequest</md:Name>
<md:Description xml:lang="EN">See Clause 3.2.1</md:Description>
</md:Input>
<md:Output>
<md:Name>ArchiveUpdateResponse</md:Name>
<md:Description xml:lang="EN">See Clause 3.2.2</md:Description>
</md:Output>
</md:Operation>
<md:Operation>
<md:Name>ArchiveRetrieval</md:Name>
<md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_E_V1_3.pdf</md:Specification>
<md:Description xml:lang="DE">See Clause 3.3</md:Description>
<md:Input>
<md:Name>ArchiveRetrievalRequest</md:Name>
```

<!-- page: 30 -->

```xml
<md:Description xml:lang="EN">See Clause 3.3.1</md:Description>
</md:Input>
<md:Output>
    <md:Name>ArchiveRetrievalResponse</md:Name>
    <md:Description xml:lang="EN">See Clause 3.3.2</md:Description>
</md:Output>
</md:Operation>
<md:Operation>
    <md:Name>ArchiveEvidence</md:Name>
<md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_E_V1_3.pdf</md:Specification>
    <md:Description xml:lang="DE">See Clause 3.4</md:Description>
    <md:Input>
    <md:Name>ArchiveEvidenceRequest</md:Name>
    <md:Description xml:lang="EN">See Clause 3.4.1</md:Description>
    </md:Input>
    <md:Output>
    <md:Name>ArchiveEvidenceResponse</md:Name>
    <md:Description xml:lang="EN">See Clause 3.4.2</md:Description>
    </md:Output>
    </md:Operation>
    <md:Operation>
    <md:Name>ArchiveDeletion</md:Name>
    <md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_E_V1_3.pdf</md:Specification>
    <md:Description xml:lang="DE">See Clause 3.5</md:Description>
    <md:Input>
    <md:Name>ArchiveDeletionRequest</md:Name>
    <md:Description xml:lang="EN">See Clause 3.5.1</md:Description>
    </md:Input>
    <md:Output>
    <md:Name>ArchiveDeletionResponse</md:Name>
    <md:Description xml:lang="EN">See Clause 3.5.2</md:Description>
    </md:Output>
    </md:Operation>
    <md:Operation>
    <md:Name>Verify</md:Name>
    <md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_E_V1_3.pdf</md:Specification>
    <md:Description xml:lang="DE">See Clause 3.7</md:Description>
    <md:Input>
    <md:Name>VerifyRequest</md:Name>
    <md:Description xml:lang="EN">See Clause 3.7.1</md:Description>
    </md:Input>
```

<!-- page: 31 -->

```xml
<md:Output>
    <md:Name>VerifyResponse</md:Name>
    <md:Description xml:lang="EN">See Clause 3.7.2</md:Description>
</md:Output>
</md:Operation>
<md:Operation>
    <md:Name>RetrieveInfo</md:Name>
<md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_E_V1_3.pdf</md:Specification>
    <md:Description xml:lang="DE">See Clause 3.8</md:Description>
    <md:Input>
    <md:Name>RetrieveInfoRequest</md:Name>
    <md:Description xml:lang="EN">See Clause 3.8.1</md:Description>
    </md:Input>
    <md:Output>
    <md:Name>RetrieveInfoResponse</md:Name>
    <md:Description xml:lang="EN">See Clause 3.8.2</md:Description>
    </md:Output>
</md:Operation>
<!-- The following operations are optional. Please delete the following operations, if not supported. -->
<md:Operation>
    <md:Name>ArchiveData</md:Name>
<md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_E_V1_3.pdf</md:Specification>
    <md:Description xml:lang="DE">See Clause 3.6</md:Description>
    <md:Input>
    <md:Name>ArchiveDataRequest</md:Name>
    <md:Description xml:lang="EN">See Clause 3.6.1</md:Description>
    </md:Input>
    <md:Output>
    <md:Name>ArchiveDataResponse</md:Name>
    <md:Description xml:lang="EN">See Clause 3.6.2</md:Description>
    </md:Output>
</md:Operation>
<md:Operation>
    <md:Name>ArchiveTrace</md:Name>
<md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_E_V1_3.pdf</md:Specification>
    <md:Description xml:lang="DE">See Clause 3.9</md:Description>
    <md:Input>
    <md:Name>ArchiveTraceRequest</md:Name>
    <md:Description xml:lang="EN">See Clause 3.9.1</md:Description>
    </md:Input>
```

<!-- page: 32 -->

```xml
<md:Output>
    <md:Name>ArchiveTraceResponse</md:Name>
    <md:Description xml:lang="EN">See Clause 3.9.2</md:Description>
</md:Output>
</md:Operation>
<md:Policy>
    <md:PolicyByRef>
    <md:PolicyID>
    http://www.bsi.bund.de/DE/tr-esor/prespolicy/default/1.0
    </md:PolicyID>
</md:PolicyByRef>
</md:Policy>
<!--
```

One of the three signature policies listed below shall be chosen by the TR-ESOR-product manufacturer or respectively the trust service provider. -->

```xml
<md:Policy>
    <md:PolicyByRef>
    <md:PolicyID>
    http://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-xaip
    </md:PolicyID>
    </md:PolicyByRef>
</md:Policy>
<md:Policy>
    <md:PolicyByRef>
    <md:PolicyID>
    http://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-xaip/chain
    </md:PolicyID>
</md:PolicyByRef>
</md:Policy>
<md:Policy>
    <md:PolicyByRef>
    <md:PolicyID>
    http://ww.bsi.bund.de/DE/tr-esor/sigpolicy/verify-xaip/shell
    </md:PolicyID>
</md:PolicyByRef>
</md:Policy>
<!--
```

One of the two timestamp policies listed below shall be chosen by the TR-ESOR-product manufacturer or respectively the trust service provider. -->

```xml
<md:Policy>
    <md:PolicyByRef>
    <md:PolicyID>
    http://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-timestamp
    </md:PolicyID>
</md:PolicyByRef>
```

<!-- page: 33 -->

```xml
</md:Policy>
<md:Policy>
    <md:PolicyByRef>
    <md:PolicyID>
    http://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-timestamp/chain
    </md:PolicyID>
    </md:PolicyByRef>
</md:Policy>
<md:Policy>
    <md:PolicyByRef>
    <md:PolicyID>
    http://www.bsi.bund.def/DE/tr-esor/sigpolicy/verify-timestamp/shell
    </md:PolicyID>
    </md:PolicyByRef>
</md:Policy>
<pres:SchemeIdentifier>http://uri.etsi.org/19512/scheme/pds+pgd+aug+wst+ers</pres:SchemeIdentifier>
<pres:ProfileValidityPeriod>
    <pres:ValidFrom>2020-01-01T00:00:00Z</pres:ValidFrom>
</pres:ProfileValidityPeriod>
<pres:PreservationStorageModel>WithStorage</pres:PreservationStorageModel>
<!-- TR-ESOR supports all three Preservation Goals -->
<pres:PreservationGoal>http://uri.etsi.org/19512/goal/pds</pres:PreservationGoal>
<pres:PreservationGoal>http://uri.etsi.org/19512/goal/pgd</pres:PreservationGoal>
<pres:PreservationGoal>http://uri.etsi.org/19512/goal/aug</pres:PreservationGoal>
<pres:EvidenceFormat>
<md:FormatID>urn:ietf:rfc:4998</md:FormatID>
<md:Specification>https://ietf.org/rfc/rfc4998.txt</md:Specification>
</pres:EvidenceFormat>
<pres:EvidenceFormat>
<md:FormatID>urn:ietf:rfc:6283</md:FormatID>
<md:Specification>https://ietf.org/rfc/rfc6283.txt</md:Specification>
</pres:EvidenceFormat>
```

# To-Do-7.2.3-1) If the TR-ESOR-Product Manufacturer supports this Preservation Profile, he shall

a) decide which Evidence Format is used in his Preservation Product,

b) precise the Evidence Format in his PEP, based on this PEPT, here and in chapter 7.7.1,

c) delete the second <pres:EvidenceFormat>, not used, in his Preservation Profile,

d) decide which signature policies concerning “verify-xaip” and “verify-timestamp” are used in his Preservation Product,

e) delete the signature policies, not used, in his Preservation Profile and here in his PEP and

f) publish his Preservation Profile.

To-Do-7.2.3-2) The PSP also shall publish this Preservation Profile, if his TR-ESOR-Product in production supports this Preservation Profile.

<!-- page: 34 -->

# 7.2.4 Profile ID http://www.bsi.bund.de/tr-esor/V1.2.1/profile/preservation-api/v1.1.2

## This is the Preservation Profile of

- TR-ESOR V1.2.1 with the TR-S.4-interface$ ^{8} $ in combination with the

- ETSI TS119512 TR-ESOR Transformator$ ^{9} $.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<pres:Profile xmlns:pres="http://uri.etsi.org/19512/v1.1.2#"
    xmlns:md="http://docs.oasis-open.org/dss-x/ns/metadata"
    xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
    xsi:schemaLocation="http://uri.etsi.org/19512/v1.1.2#
    https://forge.etsi.org/rep/esi/x19_512_preservation_protocol/raw/v1.1.2/19512-Preservation-API.xsd">
    <!-- ===================>
    <!-- Profile of BSI-TS119512 V1.1.2 TR-S.4 V1.2.1_Transformator -->
    <!-- ===================>
    <!-- Version of 04.12.2020 -->
    <!-- ===================>
    <md:ProfileIdentifier>http://www.bsi.bund.de/tr-esor/V1.2.1/profile/preservation-api/V1.1.2</md:ProfileIdentifier>
    <md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_E_V1_2_1.pdf</md:Specification>
    <md:Specification>https://www.etsi.org/deliver/etsi_ts/119500_119599/119512/01.01.01_60/ts_119512v010102p.pdf</md:Specification>
    <md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_E_V1_2_2-Appendix.pdf</md:Specification>
    <md:Description xml:lang="EN">The present Profile describes the interface of the ETSI TS119512 TR-ESOR Transformator.</md:Description>
    <md:Operation>
    <md:Name>RetrieveInfo</md:Name>
    <md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_E_V1_2_2-Appendix.pdf</md:Specification>
    <md:Description xml:lang="DE">See Clause 2.1.</md:Description>
    </md:Operation>
    <md:Operation>
    <md:Name>PreservePO</md:Name>
    <md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_E_V1_2_2-Appendix.pdf</md:Specification>
    <md:Description xml:lang="DE">See Clause 2.2.</md:Description>
    </md:Operation>
    <md:Operation>
    <md:Name>UpdatePO</md:Name>
    <md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_E_V1_2_2-Appendix.pdf</md:Specification>
    <md:Description xml:lang="DE">See Clause 2.3.</md:Description>
```

$ ^{8} $  See

https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_E_V1_2_2.pdf.

$ ^{9} $  See https://github.com/de-bund-bsi-tr-esor/tresor-ETSITS119512-transformator.

<!-- page: 35 -->

```xml
</md:Operation>
<md:Operation>
    <md:Name>RetrievePO</md:Name>
    <md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_E_V1_2_2-Appendix.pdf</md:Specification>
    <md:Description xml:lang="DE">See Clause 2.4.</md:Description>
</md:Operation>
<md:Operation>
    <md:Name>DeletePO</md:Name>
    <md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_E_V1_2_2-Appendix.pdf</md:Specification>
    <md:Description xml:lang="DE">See Clause 2.5.</md:Description>
</md:Operation>
<md:Operation>
    <md:Name>ValidateEvidence</md:Name>
    <md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_E_V1_2_2-Appendix.pdf</md:Specification>
    <md:Description xml:lang="DE">See Clause 2.6.</md:Description>
</md:Operation>
<md:Operation>
    <md:Name>Search</md:Name>
    <md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_E_V1_2_2-Appendix.pdf</md:Specification>
    <md:Description xml:lang="DE">See Clause 2.7.</md:Description>
</md:Operation>
<md:Policy>
    <md:PolicyByRef>
    <md:PolicyID>http://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-easor/prespolicy/default/1.0</md:PolicyID>
    </md:PolicyByRef>
</md:Policy>
<md:Policy>
    <md:PolicyByRef>
    <md:PolicyID>http://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-easor/prespolicy/default/1.0</md:PolicyID>
    </md:PolicyByRef>
</md:Policy>
<pres:SchemeIdentifier>http://uri.etsi.org/19512/scheme/pds+pgd+aug+wst+ers
</pres:SchemeIdentifier>
<pres:ProfileValidityPeriod>
    <pres:ValidFrom>2020-01-01T00:00:00Z</pres:ValidFrom>
</pres:ProfileValidityPeriod>
<pres:PreservationStorageModel>WithStorage</pres:PreservationStorageModel>
<pres:PreservationGoal>http://uri.etsi.org/19512/goal/pds</pres:PreservationGoal>
<pres:PreservationGoal>http://uri.etsi.org/19512/goal/pgd</pres:PreservationGoal>
<pres:PreservationGoal>http://uri.etsi.org/19512/goal/aug</pres:PreservationGoal>
```

<!-- page: 36 -->

```xml
<pres:EvidenceFormat>
    <md:FormatID>urn:ietf:rfc:4998</md:FormatID>
    <md:Specification>https://ietf.org/rfc/rfc4998.txt</md:Specification>
</pres:EvidenceFormat>
<pres:EvidenceFormat>
    <md:FormatID>urn:ietf:rfc:6283</md:FormatID>
    <md:Specification>https://ietf.org/rfc/rfc6283.txt</md:Specification>
</pres:EvidenceFormat>
</pres:Profile>
```

To-Do-7.2.4-1): If the TR-ESOR-Product Manufacturer supports this Preservation Profile, he shall

1) decide, which Evidence Format is used in this Preservation Product,

2) precise the Evidence Format it in his PEP, based on this PEPT, here and in chapter 7.7.1,

3) delete the second <pres:EvidenceFormat>, not used in his Preservation Profile and

4) publish his completed Preservation Profile.

To-Do-7.2.4-2) If the TR-ESOR-Product Manufacturer supports this Preservation Profile, the PSP also shall publish this Preservation Profile, if his TR-ESOR-Product in production supports this Preservation Profile.

## 7.2.5 Profile ID http://www.bsi.bund.de/tr-esor/V1.2.2/profile/preservation-api/v1.1.2

This is the Preservation Profile of

- TR-ESOR V1.2.2 with the TS119512 interface TR-S.512$ ^{10} $ and

- ETSI TS119512 TR-ESOR Transformator$ ^{11} $.

<?xml version="1.0" encoding="UTF-8"?>
<pres:Profile xmlns:pres="http://uri.etsi.org/19512/v1.1.2#"
    xmlns:md="http://docs.oasis-open.org/dss-x/ns/metadata"
    xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
    xsi:schemaLocation="http://uri.etsi.org/19512/v1.1.2#
https://forge.etsi.org/rep/esi/x19_512_preservation_protocol/raw/v1.1.2/19512-Preservation-API.xsd">
    <!-- ===========-->
    <!-- Profile of BSI-TR_03125 TR-ESOR V1.2.2 TS119512 interface TR-S.512-->
    <!-- and -->
    <!-- Profile of BSI-TS119512 V1.1.2 TR-S.4 V1.2.2_Transformer -->
    <!-- ===========-->

$ ^{10} $  See

https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_E_V1_2_2.pdf.

$ ^{11} $  See https://github.com/de-bund-bsi-tr-esor/tresor-ETSITS119512-transformator.

<!-- page: 37 -->

```xml
<!-- Version of 09.09.2020 -->
<!-- ===================>
<md:ProfileIdentifier>http://www.bsi.bund.de/tr-esor/V1.2.2/profile/preservation-api/V1.1.2</md:ProfileIdentifier>
<md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_E_V1_2_2.pdf</md:Specification>
<md:Specification>
https://www.bsi.bund.de/SharedDocs/Downloads/EN/BSI/Publications/TechnGuidelines/TR03125/TR-03125_E_v1_2_2.pdf</md:Specification>
<md:Specification>https://www.etsi.org/deliver/etsi_ts/119500_119599/119512/01.01.01_60/ts_119512v010102p.pdf</md:Specification>
<md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_E_V1_2_2-Appendix.pdf</md:Specification>
<md:Description xml:lang="EN">The present Profile describes the TR-ESOR V1.2.2 TS119512-interface TR-S.512 and the interface of the ETSI TS119512 TR-ESOR Transformator.</md:Description>
<md:Operation>
<md:Name>RetrieveInfo</md:Name>
<md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_E_V1_2_2-Appendix.pdf</md:Specification>
<md:Description xml:lang="DE">See Clause 2.1.</md:Description>
</md:Operation>
<md:Operation>
<md:Name>PreservePO</md:Name>
<md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_E_V1_2_2-Appendix.pdf</md:Specification>
<md:Description xml:lang="DE">See Clause 2.2.</md:Description>
</md:Operation>
<md:Operation>
<md:Name>UpdatePOC</md:Name>
<md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_E_V1_2_2-Appendix.pdf</md:Specification>
<md:Description xml:lang="DE">See Clause 2.3.</md:Description>
</md:Operation>
<md:Operation>
<md:Name>RetrievePO</md:Name>
<md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_E_V1_2_2-Appendix.pdf</md:Specification>
<md:Description xml:lang="DE">See Clause 2.4.</md:Description>
</md:Operation>
<md:Operation>
<md:Name>DeletePO</md:Name>
<md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_E_V1_2_2-Appendix.pdf</md:Specification>
<md:Description xml:lang="DE">See Clause 2.5.</md:Description>
</md:Operation>
<md:Operation>
<md:Name>ValidateEvidence</md:Name>
<md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_E_V1_2_2-Appendix.pdf</md:Specification>
<md:Description xml:lang="DE">See Clause 2.6.</md:Description>
</md:Operation>
<md:Operation>
```

<!-- page: 38 -->

```xml
<md:Name>Search</md:Name>
<md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_E_V1_2_2-
Appendix.pdf</md:Specification>
<md:Description xml:lang="DE">See Clause 2.7.</md:Description>
</md:Operation>
<md:Policy>
    <md:PolicyByRef>
    <md:PolicyID>http://www.bsi.bund.de/DE/tr-esor/prespolicy/default/1.0</md:PolicyID>
    </md:PolicyByRef>
</md:Policy>
<md:Policy>
    <md:PolicyByRef>
    <md:PolicyID>http://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-xaip</md:PolicyID>
    </md:PolicyByRef>
</md:Policy>
<md:Policy>
    <md:PolicyByRef>
    <MD:PolicyID>http://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-timestamp</md:PolicyID>
    </md:PolicyByRef>
</md:Policy>
<pres:SchemeIdentifier>
http://uri.etsi.org/19512/scheme/pds+pgd+aug+wst+ers
</pres:SchemeIdentifier>
<pres:ProfileValidityPeriod>
    <pres:ValidFrom>2020-01-01T00:00:00Z</pres:ValidFrom>
</pres:ProfileValidityPeriod>
<pres:PreservationStorageModel>WithStorage</pres:PreservationStorageModel>
<pres:PreservationGoal>http://uri.etsi.org/19512/goal/pds</pres:PreservationGoal>
<pres:PreservationGoal>http://uri.etsi.org/19512/goal/pgd</pres:PreservationGoal>
<pres:PreservationGoal>http://uri.etsi.org/19512/goal/aug</pres:PreservationGoal>
<pres:EvidenceFormat>
    <md:FormatID>urn:ietf:rfc:4998</md:FormatID>
    <md:Specification>https://ietf.org/rfc/rfc4998.txt</md:Specification>
</pres:EvidenceFormat>
<md:FormatID>urn:ietf:rfc:6283</md:FormatID>
<md:Specification>https://ietf.org/rfc/rfc6283.txt</md:Specification>
</pres:EvidenceFormat>
</pres:Profile>
```

To-Do-7.2.5-1) If the TR-ESOR-Product Manufacturer supports this Preservation Profile, he shall

a) decide which Evidence Format is used in his Preservation Product,

b) publish it in his PEP, based on this PEPT, here and in chapter 7.7.1

c) delete the second <pres:EvidenceFormat>, not used, in his Preservation Profile and

d) publish his Preservation Profile.

To-Do-7.2.5-2) The PSP also shall publish this Preservation Profile, if his TR-ESOR-Product in production supports this Preservation Profile.

<!-- page: 39 -->

# 7.2.6 Profile ID http://www.bsi.bund.de/tr-esor/V1.3/profile/preservation-api/v1.1.2

There are two preservation profiles, a Preservation MAX-Profile with the maximal amount of operations and a Preservation MIN-Profile, with a minimum amount of operations, which shall be realised. The Preservation MIN-Profile is only published on the BSI-Website: https://www.bsi.bund.de/tr-esor (DE) and https://www.bsi.bund.de/EN/tr-esor (EN).

This is the Preservation MAX-Profile of TR-ESOR V1.3 with the

• TS119512 interface TR-S.512 $ ^{12} $ and

• ETSI TS119512 TR-ESOR Transformator $ ^{13} $ ,
<MERGE>

created on 16 $ ^{th} $ of February 2022.

Updates of this Preservation Profile, created later on, will be published only on the BSI-Website https://www.bsi.bund.de/tr-esor (DE) and https://www.bsi.bund.de/EN/tr-esor (EN).

```xml
<?xml version="1.0" encoding="UTF-8"?>
<pres:Profile xmlns:pres="http://uri.etsi.org/19512/v1.1.2#" xmlns:md="http://docs.oasis-open.org/dss-x/ns/metadata" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="http://uri.etsi.org/19512/v1.1.2#" ./19512-Preservation-API_V.1.1.2.xsd">
    <!-- ===================== -->
    <!-- Profile of BSI-TR_03125 TR-ESOR V1.3 TS119512 interface (MAX) -->
    <!-- ===================== -->
    <!-- Version of 16.02.2022 -->
    <!-- ===================== -->
    <md:ProfileIdentifier>http://www.bsi.bund.de/tr-esor/V1.3/profile/preservation-api/V1.1.2_MAX</md:ProfileIdentifier>
    <md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_TRANS_V1_3.pdf</md:Specification>
    <md:Description xml:lang="EN">The present Profile describes the TR-ESOR V1.3 TS119512-interface with maximal functionality</md:Description>
    <md:Operation>
    <md:Name>RetrieveInfo</md:Name>
    <md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_TRANS_V1_3.pdf</md:Specification>
    <md:Description xml:lang="EN">See Clause 3.1</md:Description>
    <md:Input>
    <md:Name>RetrieveInfoRequest</md:Name>
    <md:Description xml:lang="EN">See Clause 3.1.1</md:Description>
    </md:Input>
    <md:Output>
    <md:Name>RetrieveInfoResponse</md:Name>
    <md:Description xml:lang="EN">See Clause 3.1.2</md:Description>
    </md:Output>
    </md:Operation>
    <md:Operation>
    <md:Name>PreservePO</md:Name>
```

$ ^{12} $  See

https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_E_V1_3.pdf.

$ ^{13} $  See https://github.com/de-bund-bsi-tr-esor/tresor-ETSITS119512-transformator.

<!-- page: 40 -->

```xml
<md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_TRANS_V1_3.pdf</md:Specification>
    <md:Description xml:lang="EN">See Clause 3.2</md:Description>
    <md:Input>
    <md:Name>PreservePORequest</md:Name>
    <md:Description xml:lang="EN">See Clause 3.2.1.</md:Description>
    </md:Input>
    <md:Output>
    <md:Name>PreservePOResponse</md:Name>
    <md:Description xml:lang="EN">See Clause 3.2.2</md:Description>
    </md:Output>
    </md:Operation>
    <md:Operation>
    <md:Name>UpdatePOC</md:Name>
    <md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_TRANS_V1_3.pdf</md:Specification>
    <md:Description xml:lang="EN">See Clause 3.3</md:Description>
    <md:Input>
    <md:Name>UpdatePOCRequest</md:Name>
    <md:Description xml:lang="EN">See Clause 3.3.1</md:Description>
    </md:Input>
    <md:Output>
    <md:Name>UpdatePOCResponse</md:Name>
    <md:Description xml:lang="EN">See Clause 3.3.2</md:Description>
    </md:Output>
    </md:Operation>
    <md:Operation>
    <md:Name>RetrievePO</md:Name>
    <md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_TRANS_V1_3.pdf</md:Specification>
    <md:Description xml:lang="EN">See Clause 3.5</md:Description>
    <md:Input>
    <md:Name>RetrievePORequest</md:Name>
    <md:Description xml:lang="EN">See Clause 3.5.1</md:Description>
    </md:Input>
    <md:Output>
    <md:Name>RetrievePOResponse</md:Name>
    <md:Description xml:lang="EN">See Clause 3.5.2</md:Description>
    </md:Output>
    </md:Operation>
    <md:Operation>
    <md:Name>DeletePO</md:Name>
    <md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_TRANS_V1_3.pdf</md:Specification>
    <md:Description xml:lang="EN">See Clause 3.6</md:Description>
    <md:Input>
    <md:Name>DeletePORequest</md:Name>
    <md:Description xml:lang="EN">See Clause 3.6.1</md:Description>
    </md:Input>
    <md:Output>
    <md:Name>DeletePOResponse</md:Name>
    <md:Description xml:lang="EN">See Clause 3.6.2</md:Description>
    </md:Output>
```

<!-- page: 41 -->

```xml
</md:Operation>
<md:Operation>
    <md:Name>ValidateEvidence</md:Name>
<md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_TRANS_V1_3.pdf</md:Specification>
    <md:Description xml:lang="EN">See Clause 3.7</md:Description>
    <md:Input>
    <md:Name>ValidateEvidenceRequest</md:Name>
    <md:Description xml:lang="EN">See Clause 3.7.1</md:Description>
    </md:Input>
    <md:Output>
    <md:Name>ValidateEvidenceResponse</md:Name>
    <md:Description xml:lang="EN">See Clause 3.7.2</md:Description>
    </md:Output>
    </md:Operation>
    <!-- optional operations -->
    <md:Operation>
    <md:Name>Search</md:Name>
    <md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_TRANS_V1_3.pdf</md:Specification>
    <md:Description xml:lang="EN">See Clause 3.8</md:Description>
    <md:Input>
    <md:Name>SearchRequest</md:Name>
    <md:Description xml:lang="EN">See Clause 3.8.1</md:Description>
    </md:Input>
    <md:Output>
    <md:Name>SearchResponse</md:Name>
    <md:Description xml:lang="EN">See Clause 3.8.2</md:Description>
    </md:Output>
    </md:Operation>
    <md:Operation>
    <md:Name>RetrieveTrace</md:Name>
    <md:Specification>https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Publikationen/TechnischeRichtlinien/TR03125/BSI_TR_03125_Anlage_TRANS_V1_3.pdf</md:Specification>
    <md:Description xml:lang="EN">See Clause 3.4</md:Description>
    <md:Input>
    <md:Name>RetrieveTraceRequest</md:Name>
    <md:Description xml:lang="EN">See Clause 3.4.1</md:Description>
    </md:Input>
    <md:Output>
    <md:Name>RetrieveTraceResponse</md:Name>
    <md:Description xml:lang="EN">See Clause 3.4.2</md:Description>
    </md:Output>
    </md:Operation>
    <md:Policy>
    <md:PolicyByRef>
    <md:PolicyID>http://www.bsi.bund.de/DE/tr-esor/prespolicy/default/1.0</md:PolicyID>
    </md:PolicyByRef>
    </md:Policy>
    <!--
    One of the three signature policies listed below shall be chosen by the TR-ESOR-product manufacturer or respectively the trust service provider. -->
    <md:Policy>
```

<!-- page: 42 -->

```xml
<md:PolicyByRef>
    <md:PolicyID>
    http://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-xaip
    </md:PolicyID>
</md:PolicyByRef>
</md:Policy>
<md:Policy>
    <md:PolicyByRef>
    <md:PolicyID>
    http://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-Xaip/chain
    </md:PolicyID>
</md:PolicyByRef>
</md:Policy>
<md:Policy>
    <md:PolicyByRef>
    http://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-Xaip/shell
    </md:PolicyID>
</md:PolicyByRef>
</md:Policy>
<!--
One of the two timestamp policies listed below shall be chosen by the TR-ESOR-product manufacturer or respectively the trust service provider. -->
<md:Policy>
    <md:PolicyByRef>
    <md:PolicyID>
    http://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-timestamp
    </md:PolicyID>
    </md:PolicyByRef>
</md:Policy>
<md:Policy>
    <md:PolicyByRef>
    <md:PolicyID>
    http://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-timestamp/chain
    </md:PolicyID>
    </md:PolicyByRef>
</md:Policy>
<md:Policy>
    <md:PolicyByRef>
        <md:PolicyID>
            http://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-timestamp/shall
    </md:PolicyID>
    </md:PolicyByRef>
</md:Policy>
<!-- ===================== tbd-->
<pres:SchemeIdentifier>http://uri.etsi.org/19512/scheme/pds+pgd+aug+wst+ers</pres:SchemeIdentifier>
<pres:ProfileValidityPeriod>
    <pres:ValidFrom>2020-01-01T00:00:00Z</pres:ValidFrom>
</pres:ProfileValidityPeriod>
<pres:PreservationStorageModel>WithStorage</pres:PreservationStorageModel>
<pres:PreservationGoal>http://uri.etsi.org/19512/goal/pds</pres:PreservationGoal>
<pres:PreservationGoal>http://uri.etsi.org/19512/goal/pgd</pres:PreservationGoal>
```

<!-- page: 43 -->

```xml
<pres:PreservationGoal>http://uri.etsi.org/19512/goal/aug</pres:PreservationGoal>
<pres:EvidenceFormat>
    <md:FormatID>urn:ietf:rfc:4998</md:FormatID>
    <md:Specification>https://ietf.org/rfc/rfc4998.txt</md:Specification>
</pres:EvidenceFormat>
<pres:EvidenceFormat>
    <md:FormatID>urn:ietf:rfc:6283</md:FormatID>
    <md:Specification>https://ietf.org/rfc/rfc6283.txt</md:Specification>
</pres:EvidenceFormat>
</pres:Profile>
```

To-Do-7.2.6-1) If the TR-ESOR-Product Manufacturer supports this Preservation Profile, he shall

a) decide which Evidence Format is used in his Preservation Product,

b) precise the Evidence Format in his PEP, based on this PEPT, here and in chapter 7.7.1,

c) delete the second <pres:EvidenceFormat>, not used, in his Preservation Profile, and

d) decide which signature policies concerning “verify-xaip” and “verify-timestamp” are used in his Preservation Product,

e) delete the signature policies, not used, in his Preservation Profile and here in his PEP and

f) publish his Preservation Profile.

To-Do-7.2.6-2) The PSP also shall publish this Preservation Profile, if his TR-ESOR-Product in production supports this Preservation Profile.

# 7.3 XML Scheme

See attachment of [TR-ESOR-F].

# 7.4 Archival Information Package (Container)

## 7.4.1 Archival Information Package (Container) Formats

The Archival Information Package Container Type “XAIP” pursuant to [TR-ESOR-F], clause 3.1 is supported and optionally in addition, the Archival Information Package Container Type “LXAIP” pursuant to [TR-ESOR-F], clause 3.2 and/or “ASiC-AIP” pursuant to [TR-ESOR-F], clause 3.3 may be supported.

The default Archival Information Package Container type is “XAIP”.

To-Do-7.4.1-1) The TR-ESOR-Product Manufacturer shall precise in their PEP in Table 3, whether the Archival Information Package Container type “XAIP” is supported as the default format and whether the Archival Information Package Container formats “LXAIP” and/or “ASiC-AIP” or the following ArchiveData-Element Types are also supported by this Preservation Product.

Furthermore, the Preservation Product may also support the ArchiveData-Element Types:

a. CAdES pursuant to [ETSI TS 119 512] Annex A.1.1 (http://uri.etsi.org/ades/CAdES). If there is no MIME type filled, then the default application/cms is used;

b. XAdES pursuant to [ETSI TS 119 512] Annex A.1.2 (http://uri.etsi.org/ades/XAdES). If there is no MIME type filled, then the default application/xml is used;

c. PAdES pursuant to [ETSI TS 119 512] Annex A.1.3 (http://uri.etsi.org/ades/PAdES). If there is no MIME Type filled, then the default application/pdf is used;

d. ASiC-E pursuant to [ETSI TS 119 512], Annex A.1.4 (http://uri.etsi.org/ades/ASiC/type/ASiC-E). If there is no MIME Type filled, then the default application/vnd.etsi.asic-e+zip is used;

<!-- page: 44 -->

e. ASiC-S pursuant to [ETSI EN 319 162] (http://uri.etsi.org/ades/ASiC/type/ASiC-S). If there is no MIME Type filled, then the default application/vnd.etsi.asic-s+zip is used;

f. DigestList pursuant to [ETSI TS 119 512] Annex A.1.6 (http://uri.etsi.org/19512/format/DigestList). If there is no MIME Type filled, then the default application/xml is used.

g. In case of Upload- and Download-function the following format is allowed additionally:

Binary Data (BIN) as Octet Stream, which is stored in the ECM-/Long-Term Storage by an “Upload-Request”, – but only,

a) if connected with a corresponding LXAIP and referenced there acc. to [TR-ESOR-F], Sec. 3.2,

b) if appropriate, retrieved by a “Download-Request” – linked to a corresponding LXAIP, that is retrieved by the “ArchiveRetrieval”-Function or embedded in a XAIP and retrieved by an “ArchiveRetrieval-Request”-Function – and

c) no Upload of XAIP, nor LXAIP, nor ASiC-AIP is possible.

Table 3: Currently usable Archival Information Package and ArchiveData-Element Type(s)

<table><tr><td>Optional Archival Information Package and ArchiveData-Element types</td><td>Optional Archival Information Package and ArchiveData-Element types in use by TR-ESOR-Product Manufacturer</td></tr><tr><td>LXAIP</td><td></td></tr><tr><td>ASiC-AIP</td><td></td></tr><tr><td>CAdES</td><td></td></tr><tr><td>XAdES</td><td></td></tr><tr><td>PAdES</td><td></td></tr><tr><td>DigestList</td><td></td></tr><tr><td>ASiC-E</td><td></td></tr><tr><td>ASiC-S</td><td></td></tr><tr><td>Binary Data pursuant to To-Do-7.4.1-1), g.</td><td></td></tr></table>

To-Do-7.4.1-2) The PSP shall complete the supplemented PEP of the TR-ESOR-Product Manufacturer, include the completed PEP in his PSPS and then publish his completed PEP and his completed PSPS.

NOTE 1: See also [ETSI TS 119 511], OVR-6.2-06 and [ETSI TS 119 512], Annex A.

## 7.4.2 XAIP

See chapter 3.1 of [TR-ESOR-F].

## 7.4.3 LXAIP

See chapter 3.2 of [TR-ESOR-F].

## 7.4.4 ASiC-AIP

See chapter 3.3 of [TR-ESOR-F].

<!-- page: 45 -->

# 7.4.5 Validation of Archival Information Package (Container)

See Annex F, [TR-ESOR-F], chapter 3.3/4.3 of [RFC4998] and/or chapter 2.3 of [RFC6283] and [TR-ESOR-ERS], clause 3.6. Which cryptographic algorithms may be used, is described in [TR-ESOR-ERS] clause 5.2 and [TR-ESOR-M.2], clause 4 on base of [ETSI TS 119 312] and [SOG_IS].

To-Do-7.4.5-1) The TR-ESOR-Product Manufacturer shall precise in his PEP in this clause in Table 5, which algorithms currently are used by this Preservation Product for the verification of the timestamp token in the Evidence Record.

To-Do-7.4.5-2) The PSP shall complete the supplemented PEP of the TR-ESOR-Product Manufacturer, include the completed PEP in his PSPS and then publish his completed PEP and his completed PSPS.

# 7.5 Payload Data Formats

See chapter 4 of [TR-ESOR-F].

# 7.6 Cryptographic Data Formats

See chapter 5 of [TR-ESOR-F].

# 7.7 Evidence Record Format

## 7.7.1 Generation

The Evidence Record is generated according to [RFC4998] or [RFC6283] pursuant to [TR-ESOR-ERS], clause 3.3, 3.4, 3.5.

To-Do-7.7.1-1) The TR-ESOR-Product Manufacturer shall precise in his PEP in Table 4, whether [RFC4998] or [RFC6283] or both Evidence Record formats are supported by this Preservation Product.

Table 4: Actual used Preservation Evidence Record Type

<table><tr><td>Evidence Record Type</td><td>Evidence Record Type in use by the TR- -ESOR-Product Manufacture</td></tr><tr><td>[RFC4998]</td><td></td></tr><tr><td>[RFC6283]</td><td></td></tr></table>

Which cryptographic algorithms may be used is described in [TR-ESOR-ERS] clause 5.1 and [TR-ESOR-M.2], clause 4 on base of [ETSI TS 119 312] and [SOG-IS].

To-Do-7.7.1-2) The TR-ESOR-Product Manufacturer shall precise in his PEP in Table 5, which algorithms currently are used by this Preservation Product.

Table 5: Actual Algorithms in Use for the generation of timestamp token

<!-- page: 46 -->

<table><tr><td>Crypto-Function Type</td><td>Actual Algorithms in use by the TR- -ESOR-Product Manufacturer</td></tr><tr><td>Hash function</td><td></td></tr><tr><td>TST signature algorithm</td><td></td></tr></table>

To-Do-7.7.1-3) If the TR-ESOR-Product Manufacturer or the PSP creates parallel hash trees with different algorithms, their PEP shall include here in clause 7.7.1 a second table for the second hash tree.

To-Do-7.7.1-4) The PSP shall complete the supplemented PEP of the TR-ESOR-Product Manufacturer, include the completed PEP in his PSPS and then publish his completed PEP and his completed PSPS.

NOTE 1: See also ([ETSI TS 119 511], clause OVR-6.5-03, OVR-6.5-04 and OVR-6.5-08).

NOTE 2: Therefore, [ETSI TS 119 511], OVR-6.5-03, OVR-6.5-04 and OVR-6.5-08 are fulfilled.

The Evidence Record contains no explicit information of the Preservation Service, this Preservation Evidence Policy or the Preservation Profile.

NOTE 3: Therefore, [ETSI TS 119 511], OVR-6.5-09 is fulfilled.

## 7.7.2 Validation

### 7.7.2.1 Evidence Record

See chapter 3.3/4.3 of [RFC4998] and/or chapter 2.3 of [RFC6283] and [TR-ESOR-ERS], clause 3.6. Which cryptographic algorithms may be used, is described in [TR-ESOR-ERS] clause 5.2 and [TR-ESOR-M.2], clause 4 on base of [ETSI TS 119 312] and [SOG-IS].

To-Do-7.7.2-1) The TR-ESOR-Product Manufacturer shall precise in his PEP in this clause in Table 6, which algorithms currently are used by this Preservation Product for the verification of the timestamp token in the Evidence Record.

Table 6: Actual Algorithms in Use for the verification of timestamp token

<table><tr><td>Crypto-Function Type</td><td>Actual Algorithms in use by the TR--ESOR-Product Manufacturer</td></tr><tr><td>Hash function</td><td></td></tr><tr><td>TST signature algorithm</td><td></td></tr></table>

To-Do-7.7.2-2) If the TR-ESOR-Product Manufacturer or the PSP creates parallel hash trees with different algorithms, their PEP shall include here in clause 7.7.2.1 a second table for the second hash tree.

To-Do-7.7.2-3) The PSP shall complete the supplemented PEP of the TR-ESOR-Product Manufacturer, include the completed PEP in his PSPS and then publish his completed PEP and his completed PSPS.

### 7.7.2.2 ArchiveTimeStamp

See chapter 4.3 of [RFC4998] and [TR-ESOR-ERS], clause 3.4 or chapter 3.3 of [RFC6283] and [TR-ESOR-ERS], clause 6.1.

<!-- page: 47 -->

# 7.7.2.3 ArchiveTimeStampSequence and ArchiveTimeStampChain

See chapter 5.3 of [RFC4998] and [TR-ESOR-ERS], clause 3.3.1 or chapter 4.3 of [RFC6283] and [TR-ESOR-ERS], clause 6.1.

# 7.7.3 Applicable Trust Service Provider ((Q)TSP)

The following external TSP are used by the PSP for the TR-ESOR-Middleware:

• Time Stamping Authority issuing qualified timestamps,

- Validation Service to validate (qualified) electronic signatures, seals or timestamps,

• Certificate Status Authority to validate certificates.

A signature is not created by the TR-ESOR-Middleware, when creating a preservation evidence.

NOTE 1: See also ([ETSI TS 119 511], clause OVR-6.5-05 and OVR-6.5-06).

## 7.7.3.1 Time Stamping Authority issuing qualified timestamps

To-Do-7.7.3-1) The TR-ESOR-Middleware shall request qualified time-stamps from a qualified Trust Service Provider, that follows state-of-the-art practices for policy and security requirements for trust service providers conform to [ETSI EN 319 421] to create or augment an Evidence Record with ArchiveTimeStamps or ArchiveTimeStamp Chains or ArchiveTimeStamp Sequences pursuant to [RFC4998] or [RFC6283].

For this case, the following trustworthy certification path (trust anchors) of the timestamps within the preservation evidence are used:

Table 7: Root-CA or Trust Anchor and Subordinate CA of the external Timestamp Trust Service Provider

<table><tr><td>Certificate Fields</td><td>Certificate Fields of the external Timestamp Trust Service Provider filled in by PSP</td></tr><tr><td></td><td>Root CA or Trust Anchor in Trusted list xyz</td></tr><tr><td>subject</td><td></td></tr><tr><td>issuer</td><td></td></tr><tr><td>serial number (hex)</td><td></td></tr><tr><td>validity</td><td></td></tr><tr><td>public key length</td><td></td></tr><tr><td>signature algorithm</td><td></td></tr><tr><td>SHA-256 fingerprint</td><td></td></tr><tr><td>Link to entry in the TL</td><td></td></tr><tr><td>status “granted”</td><td>Yes</td></tr><tr><td></td><td>Subordinate CA xyz (optional)</td></tr><tr><td>subject</td><td></td></tr><tr><td>issuer</td><td></td></tr><tr><td>serial number (hex)</td><td></td></tr><tr><td>validity</td><td></td></tr><tr><td>public key length</td><td></td></tr></table>

<!-- page: 48 -->

<table><tr><td>Certificate Fields</td><td>Certificate Fields of the external Timestamp Trust Service Provider filled in by PSP</td></tr><tr><td>signature algorithm</td><td></td></tr><tr><td>SHA-256 fingerprint</td><td></td></tr><tr><td>Link to entry in the TL</td><td></td></tr><tr><td>status “granted”</td><td>Yes</td></tr></table>

To-Do-7.7.3-2) The PSP shall complete the supplemented PEP of the TR-ESOR-Product Manufacturer, with these details of Table 7, include his completed PEP in his PSPS and then publish his completed PEP and his completed PSPS.

## 7.7.3.2 Validation Service for (qualified) electronic signatures, seals or timestamps by an external Validation Service

The TR-ESOR-Middleware may request the validation of digital signatures or timestamps upon request from an external Trust Service Provider.

Table 8: Trust Anchor of the external Validation Trust Service Provider

<table><tr><td>Certificate Fields</td><td>Certificate Fields of the external Validation Trust Service Provider filled in by PSP</td></tr><tr><td></td><td>Root CA xyz</td></tr><tr><td>subject</td><td></td></tr><tr><td>issuer</td><td></td></tr><tr><td>serial number (hex)</td><td></td></tr><tr><td>validity</td><td></td></tr><tr><td>public key length</td><td></td></tr><tr><td>signature algorithm</td><td></td></tr><tr><td>SHA-256 fingerprint</td><td></td></tr><tr><td></td><td>Subordinate CA xyz</td></tr><tr><td>subject</td><td></td></tr><tr><td>issuer</td><td></td></tr><tr><td>serial number (hex)</td><td></td></tr><tr><td>validITY</td><td></td></tr><tr><td>public key length</td><td></td></tr><tr><td>signature algorithm</td><td></td></tr><tr><td>SHA-256 fingerprint</td><td></td></tr><tr><td>Link to entry in the TL</td><td></td></tr><tr><td>status “granted”</td><td>Yes or No</td></tr></table>

To-Do-7.7.3-3) If an external Validation Trust Service Provider is used by the PSP, the PSP shall complete the supplemented PEP of the TR-ESOR-Product Manufacturer, with these details of Table 8, include his completed PEP in his PSPS, and then publish his completed PEP and his completed PSPS.

To-Do-7.7.3-4) The PSP shall include in its PEP, Table 9, an information about the supported validation model (shell or chain), and then publish his completed PEP and his completed PSPS.

<!-- page: 49 -->

Table 9: Supported Validation Model (Shell or Chain) of an external Validation Service

<table><tr><td>Validation Model</td><td>Supported Validation Model (Shell or Chain)</td></tr><tr><td>Shell Model</td><td></td></tr><tr><td>Chain Model</td><td></td></tr><tr><td>Both models</td><td></td></tr></table>

# 7.7.3.3 Certificate Status Authority(ies) to validate certificates

The TR-ESOR-Middleware may request the validation of electronic certificates up to a trustworthy root certificate or trustworthy trust anchor (e.g. pursuant to „Trusted List“ [ETSI TS 119 612]) from one or more external Trust Service Providers.

Table 10 : Root Certificate or Trust Anchor of the external Certificate Status Authority

<table><tr><td>Certificate Fields</td><td>Certificate Fields of the external Certificate Status Authority filled in by PSP</td></tr><tr><td></td><td>Root CA xyz</td></tr><tr><td>subject</td><td></td></tr><tr><td>issuer</td><td></td></tr><tr><td>serial number (hex)</td><td></td></tr><tr><td>validity</td><td></td></tr><tr><td>public key length</td><td></td></tr><tr><td>signature algorithm</td><td></td></tr><tr><td>SHA-256 fingerprint</td><td></td></tr><tr><td></td><td>Subordinate CA xyz</td></tr><tr><td>subject</td><td></td></tr><tr><td>issuer</td><td></td></tr><tr><td>serial number (hex)</td><td></td></tr><tr><td>validITY</td><td></td></tr><tr><td>public key length</td><td></td></tr><tr><td>signature algorithm</td><td></td></tr><tr><td>SHA-256 fingerprint</td><td></td></tr><tr><td>Link to entry in the TL</td><td></td></tr><tr><td>status “granted”</td><td>Yes or No</td></tr></table>

To-Do-7.7.3-5) If an external Certificate Status Authority is used by the PSP, the PSP shall complete the supplemented PEP of the TR-ESOR-Product Manufacturer with these details of Table 10, include his completed PEP in his PSPS, and then publish his completed PEP and his completed PSPS.

To-Do-7.7.3-6) The PSP shall include in its PEP, Table 11, an information about the supported validation model (shell or chain), and then publish his completed PEP and his completed PSPS.

Table 11: Supported Validation Model (Shell or Chain) of the external Certificate Status Authority

<table><tr><td>Validation Model</td><td>Supported Validation Model (Shell or Chain)</td></tr><tr><td>Shell Model</td><td></td></tr><tr><td>Chain Model</td><td></td></tr><tr><td>Both Models</td><td></td></tr></table>

<!-- page: 50 -->

NOTE 1: Therefore, ([ETSI TS 119 511], OVR-6.5-05 and OVR-6.5-06) are fulfilled.

## 7.7.4 Augmentation of Evidence Record

The augmentation of Evidence Records is achieved at the latest by time-stamp renewal and hash-tree renewal $ ^{14} $ .

For the data formats and processing Procedures see chapter 5.2 of [RFC4998] and chapter 4.2.1 and/or 4.2.2 of [RFC6283] and [TR-ESOR-M.3], clause 4.7 and clause 4.8 and [TR-ESOR-F], clause 5.5.

To-Do-7.7.4-1) The TR-ESOR-Product Manufacturer shall precise here in his PEP in this clause in Table 12, which algorithms are currently used for the time-stamp renewal and hash-tree renewal in case of the augmentation of Evidence Records.

Table 12: Actual Algorithms in Use for the time-stamp renewal and hash-tree renewal

<table><tr><td>Crypto-Function Type</td><td>Actual Algorithms in use for the time-stamp renewal and hash-tree renewal</td></tr><tr><td>Hash function</td><td></td></tr><tr><td>TST signature algorithm</td><td></td></tr></table>

To-Do-7.7.4-2) If the TR-ESOR-Product Manufacturer or PSP creates parallel hash trees with different algorithms, the TR-ESOR-Product Manufacturer or PSP shall create in their PEP here in clause 7.7.4 a second table for the second hash tree.

To-Do-7.7.4-3) The PSP shall complete the following Table 13.

Table 13: Self-Declaration of the PSP concerning the Augmentation of Evidence Records

<table><tr><td colspan="4">Self-Declaration of the PSP</td></tr><tr><td rowspan="3">For every supported active preservation profile, the PSP declares whether he monitors the strength of every cryptographic algorithm that is used in connection with this profile.</td><td colspan="3">&lt;Must be filled in by the TR-ESOR-Preservation Service Provider (PSP)&gt;:</td></tr><tr><td>choice</td><td>choice</td><td>To be filled</td></tr><tr><td>Yes</td><td>No</td><td>In case of „yes“, please explain this process in more details.</td></tr><tr><td rowspan="3">In case, one of the used algorithms or parameters is thought to become less secure or the validity of a relevant certificate is going to expire, the PSP declares whether he augments the</td><td colspan="3">&lt;Must be filled in by the TR-ESOR-Preservation Service Provider (PSP)&gt;:</td></tr><tr><td>choice</td><td>choice</td><td>To be filled</td></tr><tr><td>Yes</td><td>No</td><td>In case of „yes“, please explain this process in more details.</td></tr></table>

$ ^{14} $  It is recommended to do that directly after the corresponding time-stamp has been received.

<!-- page: 51 -->

<table><tr><td colspan="2">Self-Declaration of the PSP</td></tr><tr><td>Evidence Records and updates the related preservation evidence policy to handle newly submitted POs pursuant to [TR-ESOR-APP], HD, clause 3.6, (A6.1-8), (A6.1-9) or [TR-ESOR], clause 6.1, (A6.1-8), (A6.1-9).</td><td></td></tr></table>

NOTE 1: This fulfils requirement OVR-7.14-01 [ETSI TS 119 511].

To-Do-7.7.4-4) The PSP shall complete the supplemented PEP of the TR-ESOR-Product Manufacturer with these details of Table 12 and Table 13, include his completed PEP in his PSPS and then publish his completed PEP and his completed PSPS.

NOTE 2: Therefore, ([ETSI TS 119 511], OVR-6.5-07 is fulfilled.

## 7.7.5 Validation of Digital Signatures

### 7.7.5.1 Verify or ValidateEvidence:

Concerning validation of digital signatures, see [TR-ESOR, V1.2.2], clause 5.1, requirement (A5.1-5) and [TR-ESOR-M.2], clause 5.1.2 and [ETSI EN 319 102-1], clause 5.6.

To-Do-7.7.5-1) “For further processing it is necessary that at least one of both validation models (shell model or chain model) is successful. If both validation models (shell model and chain model) fail, it should be proceeded as follows eventually on base of configurable options:

a) In case of (L)XAIP or ASiC or ASiC-AIP:

ArchiSafe [TR-ESOR-M.1] returns an understandable error message to the application and rejects the archiving of the object.

b) Interim Solution until the publication of a next TR-ESOR Version::

The appropriate error message is stored in the CredentialsSection and, if applicable, together with all further existing validation information. After that, the object is stored in the ECM-/long-Term Storage. In addition, an error message is returned to the IT application or to the XML-Adapter."15 ([TR-ESOR, V1.2.2], (A5.1-5))

$ ^{15} $  “If at least chain validation or shell validation does not fail, the return code “.../resultmajor#ok” and “.../resultminor/arl/XAIP_OK_SIG” should be returned. In all other cases, the return code shall be “.../resultmajor#error” and „.../resultminor/arl/XAIP_NOK_SIG“.”

<!-- page: 52 -->

On base of configurable data the IT application or the XML-Adapter may delete the LXAIP and the associated data objects in the ECM-/long-Term Storage after the reception of the error message. (see [TR-ESOR, V1.2.2], (A5.1-5))

# 7.7.5.2 Trust Anchor and Signature/Timestamp Validation Policy

To-Do-7.7.5-2) The TR-ESOR-Product Manufacturer shall precise here in his PEP in this clause in Table 14, which „signature validation policy“ or „timestamp validation policy“ are currently used for his validation processes.

Table 14: Self-Declaration of the PSP concerning the „signature validation policy“ or „timestamp validation policy“

<table><tr><td colspan="4">Self-Declaration of the „signature validation policy“ or „timestamp validation policy“ of the TR-ESOR-Product Manufacturer</td></tr><tr><td rowspan="3">http://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-xaip</td><td colspan="3"></td></tr><tr><td>choice</td><td>choice</td><td>To be filled</td></tr><tr><td>Yes</td><td>No</td><td>In case of „yes“, please explain this process in more details.</td></tr><tr><td rowspan="3">http://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-xaip/shell (ONLY in case of TR-ESOR V1.3)</td><td colspan="3"></td></tr><tr><td>choice</td><td>choice</td><td>To be filled</td></tr><tr><td>Yes</td><td>No</td><td>In case of „yes”, please explain this process in more details.</td></tr><tr><td rowspan="3">http://www.bsi.bund.de/tr-esor/sigpolicy/verify-xaip/chain (ONLY in case of TR-ESOR V1.3)</td><td colspan="3"></td></tr><tr><td>choice</td><td>choice</td><td>To be filled V1.2.1 and V1.2.2)</td></tr><tr><td>Yes</td><td>No</td><td>In case of „yes”, please explain this process in more details.</td></tr><tr><td rowspan="3">http://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-timestamp/chain (ONLY in case of TR-ESOR V1.3)</td><td colspan="3"></td></tr><tr><td>choice</td><td>choice</td><td>To be filled</td></tr><tr><td>Yes</td><td>No</td><td>In case of „yes”, please explain this process in more details.</td></tr></table>

<!-- page: 53 -->

<table><tr><td colspan="4">Self-Declaration of the „signature validation policy“ or „timestamp validation policy“ of the TR-ESOR-Product Manufacturer</td></tr><tr><td rowspan="3"></td><td>choice</td><td>choice</td><td>To be filled</td></tr><tr><td>1Yes</td><td>1No</td><td>In case of „yes“, please explain this process in more details.</td></tr><tr><td></td><td></td><td></td></tr><tr><td rowspan="3">http://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-timestamp/shell (ONLY in case of TR-ESOR V1.3)</td><td>choice</td><td>choice</td><td>To be filled</td></tr><tr><td>1Yes</td><td>1No</td><td>In case of „yes“, please explain this process inmore details.</td></tr><tr><td></td><td></td><td></td></tr><tr><td rowspan="3">http://www.bsi.bund.de/DE/tr-esor(sigpolicy/verify-timestamp)</td><td>choice</td><td>choice</td><td>To be filled</td></tr><tr><td>1Yes</td><td>1No</td><td>In case of „yes“, please explain this processinmore details.</td></tr><tr><td></td><td></td><td></td></tr></table>

# To-Do-7.7.5-3) One of the URLs

- http://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-xaip (both shell or chain) or

- http://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-xaip/shell(only in case of TR-ESOR V1.3 and higher) (default) or

- http://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-xaip/chain (only in case of TR-ESOR V1.3 and higher)

shall be included in Table 14 in this PEP and in the Preservation Policy (see clause 7.2) may also be included in the TR-S.4- or TR-S.512-interface using DefaultPolicy/SignaturePolicyIdentifier element within the dss:OptionalInputs-Element of a Verify-request (see also [TR-ESOR-E, clause 3]) or ValidateEvidence-request (see also [TR-ESOR-E, clause 4] and [ETSI TS 119 512] in the profiling of [TR-ESOR-TRANS]), which means that

a) all digital signature related objects (electronic signatures, electronic seals, electronic time-stamps, certificates, revocation lists, OCSP responses, etc.) contained in the XAIP or LXAIP container or ASiC-AIP (see clause 7.4) shall be verified up to a trustworthy root certificate or trust anchor according to the preservation evidence policy (PEP) (see clause 7.7.3), completed by the TR-ESOR-Product Manufacturer or respectively by the preservation service;

b) all verified electronic signatures, seals and time-stamps contained in the XAIP or LXAIP container or ASiC-AIP (see clause 7.4), transmitted, shall be supplemented with all the validation data, obtained in doing the verification, in the manner specified in [TR-ESOR-F]. If possible, the validation data (certificates, certificate revocation lists, OCSP responses) is stored as unsigned attributes or properties in the corresponding digital signatures or time-stamps or in the xaip:certificateValues or xaip:revocationValues subelements of the credential element of the (L)XAIP or an ASiC-AIP with a (L)XAIP pursuant to [TR-ESOR-F, clause 3.1.5, clause 5.1] and linked to the corresponding digital signatures or time-stamps;

<!-- page: 54 -->

# c) if the signature policy

- http://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-xaip or

- http://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-xaip/chain (ONLY in case of TR-ESOR V1.3 and higher) or

- http://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-xaip/shell (ONLY in case of TR-ESOR V1.3 and higher)

is included in Table 14 in this PEP and the Preservation Policy (see clause 7.2) and the element ReturnVerificationReport is submitted in a Verify-request or ValidateEvidence-request, then the created verification report(s) shall be stored in the child-element vr:VerificationReport of the credential- Element of the XAIP or LXAIP or in the ASiC-AIP and linked to the corresponding (L)XAIP version.

# To-Do-7.7.5-4) One of the type-attributes

○ (chain) http://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-timestamp/chain (default), (ONLY in case of TR-ESOR V1.3 and higher)) or

○ (shell) http://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-timestamp/shell (ONLY in case of TR-ESOR V1.3 and higher) or

○ (shell or chain) http://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-timestamp

in case of TR-ESOR V1.3 or the type-attribute

http://www.bsi.bund.de/tr-esor/api/1.2

in case of TR-ESOR V1.2.1 and V1.2.2 shall be included in Table 13 in this PEP and in the Preservation Policy (see clause 7.2)) may also be included in the
<MERGE>

DefaultPolicy/SignaturePolicyIdentifier element within the ReturnUpdateSignature of clause 4.5.8 of [OASIS-DSS] within the dss:OptionalInputs-Element of a Verify-request (see also [TR-ESOR-E, clause 5.3.2]) or ValidateEvidence-request (see also [TR-ESOR-E, clause 4] and [ETSI TS 119 512] in the profiling of [TR-ESOR-TRANS]), which means that

a) all certificates and revocation information of a timestamp validation shall be validated up to a trustworthy root certificate or trust anchor according to the preservation evidence policy (PEP) (see clause 7.7.3) completed by the TR-ESOR-Product Manufacturer or respectively by the preservation service and that verification information obtained in doing so shall be inserted into the timestamp in the manner specified in [TR-ESOR-F];

b) if the type-attribute

- http://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-timestamp/chain (ONLY in case of TR-ESOR V1.3 and higher) or

- http://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-timestamp/shell (ONLY in case of TR-ESOR V1.3 and higher) or

- http://www.bsi.bund.de/DE/tr-esor/sigpolicy/verify-timestamp

in case of TR-ESOR V1.3 or the type-attribute

- http://www.bsi.bund.de/tr-esor/api/1.2

<!-- page: 55 -->

in case of TR-ESOR V1.2.1 and V1.2.2 is included in Table 14 in this PEP and the Preservation Policy (see clause 7.2) and the element ReturnVerificationReport is submitted in a Verify-request or ValidateEvidence-request, then all certificates and revocation information of a timestamp validation up to a trustworthy root certificate or trust anchor $ ^{16} $ are verified and that verification information obtained in doing so and the created verification report(s) shall be inserted in the child-element vr:VerificationReport of the credential-Element of the XAIP or LXAIP or in the ASiC-AIP in the manner specified in [TR-ESOR-F] and linked to the corresponding (L)XAIP version.

NOTE 1: The trust anchors are to be found in PEP, clause 7.7.3 No. 1, 2 and No. 3.

NOTE 2: In Germany, DA:VE provides the possibility for long-term storage of trust anchors in case the Trust Service provider has ceased its operation.

## 7.7.5.3 Unsigned Data and Documents

To-Do-7.7.5-5) The permanent proof of the integrity of cryptographically unsigned data and documents may be ensured additionally by an electronic archive entry hash value and an electronic archive entry signature or seal or an electronic archive timestamp, at least from the time of the transfer into the archive system. The quality required for the archive entry hash value, the archive entry signature or seal or the archive entry timestamp is based on the purpose of proof required or intended.

## 7.7.6 Process of Export and Import of Export-Import-Packages

For the Export-Import- Process of requesting export-import package(s) from the ECM-/long-Term-Storage, the following method is supported:

- Export-Import of (L)XAIPs with the integrated reduced Evidence Records pursuant to ([TR-ESOR-M.3, V1.3], clause 2.7) or [TR-ESOR-APP], clause 5.2 for ([TR-ESOR], V1.2.1 or V1.2.2).

To-Do-7.7.6-1) The TR-ESOR-Product Manufacturer shall specify in his PEP here in this clause 7.7.6 in Table 15,

• which export-import method is used (Table 15, No. 1)

• with which export-import data structure (Table 15, No. 2), and

• how the request for an export-import package can be done (Table 15, No. 3).

Detailed references to the [TR-ESOR]-publication (e.g. which annex, which clause, which requirements) are sufficient.

Table 15: Details of Export and Import of Export-Import-Packages

<table><tr><td colspan="2">Details of Export and Import of Export-Import-Packages</td></tr><tr><td>Choice of export-import method pursuant to [TR-ESOR-M.3], clause 2.7 (A2.7-1)</td><td></td></tr><tr><td>Choice of Export-Import data structure:a set of XAIPs with reduced EvidenceRecords pursuant to [TR-ESOR-F]</td><td></td></tr><tr><td>Choice of how the request for an export-import package can be done.</td><td></td></tr></table>

$ ^{16} $  According to the preservation evidence policy (PEP) (see clause 7.7.3) completed by the TR-ESOR-Product Manufacturer or respectively by the preservation service.

<!-- page: 56 -->

<table><tr><td colspan="2">Details of Export and Import of Export-Import-Packages</td></tr><tr><td>With the conventional operationsArchiveRetrievalRequest for the Export undArchiveSubmissionRequest for the Import pursuant to[TR-ESOR-E], Clause 3, interface TR-S.4 or [TR-ESOR-E], Clause 4, interface TR-S.512</td><td></td></tr></table>

In the other cases

To-Do-7.7.6-2) The PSP shall complete the supplemented PEP of the TR-ESOR-Product Manufacturer with these details of Table 15, include his completed PEP in his PSPS and then publish his completed PEP and his completed PSPS. Furthermore, the PSP shall copy the content of his PEP, clause 7.7.6 in its terms and conditions.

<!-- page: 57 -->

# 8 Compliance Audit and other Assessments

Not applicable for Preservation Evidence Policy.

8.1 Frequency or circumstances of assessment

Not applicable for Preservation Evidence Policy.

8.2 Identity/qualifications of assessor

Not applicable for Preservation Evidence Policy.

8.3 Assessor's relationship to assessed entity

Not applicable for Preservation Evidence Policy.

8.4 Topics covered by assessment

Not applicable for Preservation Evidence Policy.

8.5 Actions taken as a result of deficiency

Not applicable for Preservation Evidence Policy.

8.6 Communication of results

Not applicable for Preservation Evidence Policy.

<!-- page: 58 -->

# 9 Other Business and legal Matters

Not applicable for Preservation Evidence Policy.

## 9.1 Fees

Not applicable for Preservation Evidence Policy.

## 9.2 Financial responsibility

Not applicable for Preservation Evidence Policy.

## 9.3 Confidentiality of business information

Not applicable for Preservation Evidence Policy.

## 9.4 Privacy of personal information

Not applicable for Preservation Evidence Policy.

## 9.5 Intellectual property rights

Not applicable for Preservation Evidence Policy.

## 9.6 Representations and warranties

Not applicable for Preservation Evidence Policy.

## 9.7 Disclaimers of warranties

Not applicable for Preservation Evidence Policy.

## 9.8 Limitations of liability

Not applicable for Preservation Evidence Policy.

## 9.9 Indemnities

Not applicable for Preservation Evidence Policy.

## 9.10 Term and termination

Not applicable for Preservation Evidence Policy.

## 9.11 Individual notices and communications with participants

Not applicable for Preservation Evidence Policy.

## 9.12 Amendments

Not applicable for Preservation Evidence Policy.

## 9.13 Dispute resolution provisions

Not applicable for Preservation Evidence Policy.

<!-- page: 59 -->

# 9.14 Governing law

Not applicable for Preservation Evidence Policy.

# 9.15 Compliance with applicable law

Not applicable for Preservation Evidence Policy.

# 9.16 Miscellaneous provisions

Not applicable for Preservation Evidence Policy.

# 9.17 Other provisions

Not applicable for Preservation Evidence Policy.
