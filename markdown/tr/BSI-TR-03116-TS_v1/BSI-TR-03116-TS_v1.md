---
source: "tr/BSI-TR-03116-TS_v1.pdf"
doc: "BSI-TR-03116-TS_v1"
pages: 37
sha256: "7245770947308fbfcd307c5254a9643cecc7b83cbde221f0aa41b1fbac77ad3c"
converter: "baidu/Unlimited-OCR-2 (transformers 4.57.1, revision 5632329a32e1)"
figures: 6
converted: 2026-12-06
---

## Inhaltsverzeichnis

- [TLS Test-Specification](#tls-test-specification)
- [Table of Contents](#table-of-contents)
- [Figures](#figures)
- [Tables](#tables)
- [1.1 Objectives](#1-1-objectives)
- [1.2 Structure of this Document](#1-2-structure-of-this-document)
- [1.3 Key Words](#1-3-key-words)
- [2.1 Test profiles](#2-1-test-profiles)
- [3.1 Application under Test](#3-1-application-under-test)
- [3.2 Profiles](#3-2-profiles)
- [3.3 Supported Cryptography](#3-3-supported-cryptography)
- [3.4 Information on [TR-03145] Certification](#3-4-information-on-tr-03145-certification)
- [3.5 TLS with PSK Cipher Suites](#3-5-tls-with-psk-cipher-suites)
- [4.1 Test Setup](#4-1-test-setup)
- [4.2 Certificate Specification](#4-2-certificate-specification)
- [5.1 Test Case Notation](#5-1-test-case-notation)
- [6.1 Module 0: ICS Checklist](#6-1-module-0-ics-checklist)
- [6.2.1 Module A1 – Tests for TLS Clients without Client Authentication](#6-2-1-module-a1-tests-for-tls-clients-without-client-authentication)
- [6.2.2.1 Module A2_GP – General Parameters](#6-2-2-1-module-a2-gp-general-parameters)
- [6.3.1 Module B1 – Tests for TLS Servers without Client Authentication](#6-3-1-module-b1-tests-for-tls-servers-without-client-authentication)
- [6.3.2.1 Module B2_GP – General Parameters](#6-3-2-1-module-b2-gp-general-parameters)

<!-- page: 0 -->

# Technical Guideline TR-03116-TS

## TLS Test-Specification

Version 1.1

15. May 2023

![Figure](images/image_000000_3b83cbe2dc8620ed.png)

<!-- page: 1 -->

Federal Office for Information Security

Post Box 20 03 63

D-53133 Bonn

Phone: +49 22899 9582-0

E-Mail: eid@bsi.bund.de

Internet: https://www.bsi.bund.de

© Federal Office for Information Security 2023

<!-- page: 2 -->

## Table of Contents

1 Introduction......5

1.1 Objectives....5

1.2 Structure of this Document....5

1.3 Key Words....5

2 General Test Requirements......6

2.1 Test profiles....6

3 Implementation Conformance Statement....9

3.1 Application under Test....9

3.2 Profiles....9

3.3 Supported Cryptography....10

3.4 Information on [TR-03145] Certification....12

3.5 TLS with PSK Cipher Suites....12

3.5.1 Valid PSK Value....12

3.5.2 PSK Identity Hint....13

3.6 Connection Timeout....13

3.7 0-RTT Data....13

3.8 TLS Certificates....14

4 Definition of Configuration Data....15

4.1 Test Setup....15

4.2 Certificate Specification....15

4.3 TLS Configuration....16

5 Definitions for Test Cases....18

5.1 Test Case Notation....18

6 Test Cases....20

6.1 Module 0: ICS Checklist....20

6.1.1 X.509 Certificate Checks....21

6.2 Module A – Tests for TLS Clients....22

6.2.1 Module A1 – Tests for TLS Clients without Client Authentication....22

6.2.2 Module A2 – Tests for TLS Clients with Client Authentication....26

6.3 Module B – Tests for TLS Servers....29

6.3.1 Module B1 – Tests for TLS Servers without Client Authentication....29

6.3.2 Module B2 – Tests for TLS Servers with Client Authentication....33

References....37

[TR-03116] BSI, Technische Richtlinie TR-03116 Kryptographische Vorgaben für Projekte der Bundesregierung....37

[TR-03145] BSI, BSI TR-03145 Secure Certification Authority operation....37

[RFC4279] IETF, Pre-Shared Key Ciphersuites for Transport Layer Security (TLS)....37

## Figures

Figure 1: Outline of a Generic Test Setup (TLS server under test)....6

Figure 2: Outline of a Generic Test Setup (TLS client under test)....6

<!-- page: 3 -->

Figure 3: XML Schema Test Case....18

Figure 4: XML Schema ActionStep....19

## Tables

Table 1: Description of available test profiles....8

Table 2: Application under test....9

Table 3: Supported profiles....10

Table 4: Supported TLS versions....11

Table 5: Supported cipher suites....11

Table 6: Supported Key Lengths....11

Table 7: Supported Elliptic Curves and DH Groups....11

Table 8: Supported Signature Algorithms....11

Table 9: Supported Signature Algorithms for certificates....12

Table 10: Supported TLS Extensions....12

Table 11: [TR-03145] Certificate Information....12

Table 12: PSK Value....13

Table 13: PSK Identity Hint....13

Table 14: Connection validity duration....13

Table 15: Early data....13

Table 16: TLS Certificates....14

Table 17: Domain names....14

Table 18: Testing environment parameters....15

Table 19: Certificates used for the test cases....16

Table 20: Set of tested TLS versions....16

Table 21: Set of tested elliptic curves....17

Table 22: Set of tested key lengths....17

Table 23: Checklist for the ICS....21

Table 24: Checklist for the X.509 certificates....22

Table 25: List of test cases in Module A1_GP....23

Table 26: List of test cases in Module A1_FR....24

Table 27: List of test cases in Module A1_CH....26

Table 28: List of test cases in Module A2_GP....27

Table 29: List of test cases in Module A2_FR....28

Table 30: List of test cases in Module A2_CH....29

Table 31: List of test cases in Module B1_GP....31

Table 32: List of test cases in Module B1_FR....32

Table 33: List of test cases in Module B2_GP....34

Table 34: List of test cases in Module B2_FR....36

<!-- page: 4 -->

# 1 Introduction

## 1.1 Objectives

The Technical Guideline [TR-03116] provides a set of specifications particularly suitable for the requirements for projects of the Federal government.

This part of Technical Guideline specifies conformity tests for the TLS protocol. These tests cover the correct configuration of TLS according to the requirements and recommendations of parts 3 and 4 of [TR-03116]. The conformity tests are defined as black box tests of the TLS configuration. Thereby, TLS clients as well as TLS servers are considered.

Furthermore, the tests also allow to test application-specific requirements for TLS (e.g. eGovernment, German eID infrastructure, Smart Metering, DE-Mail or E-Mail-Trsp) based on [TR-03116]. This means that other Technical Guidelines may use of the profiles specified in the current test guideline and do not need to define any dedicated TLS test cases. Instead, it is sufficient for them to specify which particular profiles of the current document need to be utilized. The subsequent testing is carried out based on this document. This approach bunches all relevant TLS test cases in the current document, instead of spreading these across different Technical Guidelines.

The objective is to offer a basis for consistent and comparable quality assurance regarding the different TLS implementations. This shall guarantee conformity to the underlying specifications and ensure interoperability with other TLS implementations.

## 1.2 Structure of this Document

The document is structured as follows: In the first section, the motivation of the test specification is given. In Chapter 2 the required test environment and the test profiles are described. Chapter 3 defines the implementation conformance statement (ICS). It contains the test object information necessary for the tests. The parameters and certificates that are required for the tests are given in Chapter 4. Chapter 5 describes the XML format that is used for the test cases. Finally, Chapter 6 contains the list of all test cases.

## 1.3 Key Words

The key words “MUST”, “MUST NOT”, “REQUIRED”, “SHALL”, “SHALL NOT”, “SHOULD”, “SHOULD NOT”, “RECOMMENDED”, “MAY”, and “OPTIONAL” in this document are to be interpreted as described in [RFC2119]. The key word "CONDITIONAL" is to be interpreted as follows:

CONDITIONAL: The usage of an item is dependent on the usage of other items. It is therefore further qualified under which conditions the item is REQUIRED or RECOMMENDED.

<!-- page: 5 -->

# 2 General Test Requirements

The test candidate is called Device Under Test (DUT) throughout this document. It is integrated into the test environment. The scenarios for the test setup differ according to the device under test:

- In case a TLS server is tested, the system of the test operator acts as a TLS Client and sends requests as specified in the test cases to the test object (see Figure 1). The reaction of the test candidate is analysed.

![Figure](images/image_000001_b1e2379fdaf2a100.png)

- If a TLS client is tested, the system of the test operator acts as a TLS server with different configurations, which are specified in the test case. The operator causes the test object to connect to the server and evaluates the results (see Figure 2). The client MUST accept the certificate chain [CERT_DEFAULT] of the test laboratory whenever presented (cf. Section 4.3).

![Figure 1: Outline of a Generic Test Setup (TLS server under test)](images/image_000002_a8e887e8635b2a9b.png)

*Figure 1: Outline of a Generic Test Setup (TLS server under test)*

The respective configuration of the DUT is provided in the particular test cases. In general, all necessary configuration data is defined in Chapter 4.

## 2.1 Test profiles

The test profiles allow to specify which tests have to be performed. The profiles that have to be fulfilled and which profiles are recommended depends on the test's application and is specified by the technical guideline that makes use of this test document. The profiles available in this specification are given in Table 1.

<!-- page: 6 -->

<table><tr><td>Profile ID</td><td>Description</td></tr><tr><td colspan="2">General TLS Parameters</td></tr><tr><td>CHECK_CERTS</td><td>This optional profile activates the checks for the TLS certificates used by the test objects as described in Section 6.1.1. In some cases such checks are not necessary (e.g. the CA is BSI-certified). As a result, the checks may be omitted.</td></tr><tr><td>CLIENT_CERT</td><td>This profile activates the test cases from the modules A2 and B2. It further deactivates the test cases from the modules A1 and B1.</td></tr><tr><td>ECC</td><td>This profile covers the tests for cipher suites based on elliptic curve cryptography.</td></tr><tr><td>INTERIM_SUITES_SRV</td><td>This profile is only applicable for TLS servers. It validates the correct selection of a cipher suite if a client offers a combination of recommended cipher suites and interim cipher suites in its ClientHello. Do not select this profile when testing a TLS client or there are none interim parameters specified.</td></tr><tr><td>NO_CLIENT_CERT</td><td>This profile activates the test cases from the modules A1 and B1. It further deactivates the test cases from the modules A2 and B2.</td></tr><tr><td>PFS</td><td>This profile covers tests for cipher suites that use a Diffie-Hellman key exchange to ensure Perfect-Forward-Secrecy.</td></tr><tr><td>FFDHE</td><td>This profile covers tests for cipher suites that use a Diffie-Hellman key exchange to ensure Perfect-Forward-Secrecy. It is explicitly restricted to only FFDHE cipher suites (i.e. not using elliptic curves).</td></tr><tr><td>PSK</td><td>The tests using this profile are specific to connections that make use of a pre-shared secret.</td></tr><tr><td>SERVER_CERT</td><td>Tests of this profile verify the correct behaviour if the TLS server supplies a certificate for authentication.</td></tr><tr><td>TLS_1.2</td><td>Tests using this profile verify conditions that are only specific to TLS v1.2 exclusively.</td></tr><tr><td>TLS_1.3</td><td>Tests using this profile verify conditions that are only specific to TLS v1.3 exclusively.</td></tr><tr><td>TLS_CLIENT</td><td>This profile assesses the capabilities and proper functioning of the interfaces required to ensure correct TLS handling for outgoing connections.</td></tr><tr><td>TLS_SERVER</td><td>This profile assesses the capabilities and proper functioning of the interfaces required to ensure correct TLS handling for incoming connections.</td></tr><tr><td>SKIP_CHAIN_VALIDN</td><td>By default the validity of the presented X.509 certificate is determined based on the certificate chain. However, in some cases the chain validation shall not be applied, since the validity is achieved by other (application specific) means. In such cases this profile can be selected deactivating the signature validation.</td></tr><tr><td colspan="2">Extensions</td></tr><tr><td>ENC_THEN_MAC</td><td>This profile assesses the capabilities of the DUT to support Encrypt-then-MAC for TLS protected communication channels.</td></tr><tr><td>EXT_MASTER_SECRET</td><td>This profile assesses the capabilities of the DUT to support the</td></tr></table>

<!-- page: 7 -->

<table><tr><td>Profile ID</td><td>Description</td></tr><tr><td></td><td>Extended-Master-Secret extension for TLS protected communication channels.</td></tr><tr><td>NO_COMPRESSION</td><td>This profile covers tests that verify that TLS compression is not used.</td></tr><tr><td>NO_HEARTBEAT</td><td>This test profile covers tests to ensure that the heartbeat extension is not used and the DUT does not respond to heartbeat requests.</td></tr><tr><td>NO_SAN</td><td>This profile covers tests where the TLS server certificate does not include the SubjectAlternativeName extension and uses the CommonName instead.</td></tr><tr><td>NO_TRUNC_HMAC</td><td>The tests of this profile ensure that the truncated HMAC extension is not used and not accepted.</td></tr><tr><td>OCSP_STAPLING</td><td>This profiles covers the test to verify the support of OCSP stapling.</td></tr><tr><td>SUPP_GROUPS</td><td>This profile covers tests to ensure the support of the Supported Groups extension with correct parameters.</td></tr><tr><td colspan="2">Further TLS Capabilities</td></tr><tr><td>CERTIFIED_CA</td><td>The client resp. server certificates belong to a specific root CA.</td></tr><tr><td>DURATION</td><td>This profile activates test cases which ensure that the total time a connection remains established does not exceed the maximal allowed period. Activating this profile will force the test to run for this amount of time. Therefore please only use it if necessary.</td></tr><tr><td>NO_RENEGOTIATION</td><td>The test profile assesses that renegotiation requests are not accepted.</td></tr><tr><td>RANDOM_TIME</td><td>This profile activates the test cases where a TLS client has to use a random gmt_unix_time instead of the actual current time and date.</td></tr><tr><td>SESSION_ID</td><td>This profile activates test cases where session resumption via Session ID is allowed and tested.</td></tr><tr><td>SESSION_TICKET</td><td>This profile activates test cases where session resumption via Session Ticket is allowed and tested. It also applies to TLS v1.3, even though the exact procedure is different there.</td></tr><tr><td>STOP_RESUMPTION</td><td>Some applications (e.g. eID-Client) require the TLS connection to abort if the session resumption was not successful. In particular no new session is permitted in this case. This deviates from the normal behaviour where a new session may be initiated after a failed renegotiation. This profile specifies whether the TLS client should abort connection establishment or initiate a new session if the session resumption has failed. It is not applicable for a TLS server.</td></tr></table>

Table 1: Description of available test profiles

<!-- page: 8 -->

# 3 Implementation Conformance Statement

The purpose of the Implementation Conformance Statement is the declaration of supported functionality of the DUT. The declarations of the applicant are used for the determination of the set of test cases to be performed and their respective parameters.

The Implementation Conformance Statement MUST be completely filled in by the applicant. The information of the filled ICS MUST be documented in the test report. The test laboratory MUST further verify that the declaration of the applicant is conform to the requirements given in the technical guideline. The result of the verification MUST be documented in the test report.

## 3.1 Application under Test

The current technical guideline is intended to be referenced by other technical guidelines in order to test the TLS implementation of the respective application. For example, the eID-Client test specification refers to particular test cases of the current document to ensure correct utilization of the TLS. However, the eID-Client application is not the only one possible. In order to determine the application under test unequivocally, the submitter of the ICS MUST name it in Table 2 explicitly.

<table><tr><td>Application Type (e.g. eID-Client)</td><td>Respective technical guideline (if exists, e.g. TR-03124-2)</td></tr><tr><td></td><td></td></tr></table>

Table 2: Application under test

The test laboratory MUST to use this information in order to determine correct TLS requirements to be used for the test (cf. Section 4.3). For example, the minimal key length used in the test cases may deviate depending on the application under test.

## 3.2 Profiles

An applicant SHALL provide a declaration containing information on the supported profiles. Table 3 describes the possible test profiles. The information which profile is mandatory and which one is recommend is defined in the test specification of the respective application type.

<table><tr><td>Profile ID</td><td>Yes / No</td></tr><tr><td colspan="2">General TLS Parameters</td></tr><tr><td>CHECK_CERTS</td><td></td></tr><tr><td>CLIENT_CERT</td><td></td></tr><tr><td>ECC</td><td></td></tr><tr><td>INTERIM_SUITES_SRV</td><td></td></tr><tr><td>NO_CLIENT_CERT</td><td></td></tr><tr><td>PFS</td><td></td></tr><tr><td>FFDHE</td><td></td></tr><tr><td>PSK</td><td></td></tr></table>

<!-- page: 9 -->

<table><tr><td>SERVER_CERT</td><td></td></tr><tr><td>TLS_1.2</td><td></td></tr><tr><td>TLS_1.3</td><td></td></tr><tr><td>TLS_CLIENT</td><td></td></tr><tr><td>TLS_SERVER</td><td></td></tr><tr><td>SKIP_CHAIN_VALIDN</td><td></td></tr><tr><td colspan="2">Extensions</td></tr><tr><td>ENC_THEN_MAC</td><td></td></tr><tr><td>EXT_MASTER_SECRET</td><td></td></tr><tr><td>NO_COMPRESSION</td><td></td></tr><tr><td>NO_HEARTBEAT</td><td></td></tr><tr><td>NO_SAN</td><td></td></tr><tr><td>NO_TRUNC_HMAC</td><td></td></tr><tr><td>OCSP_STAPLING</td><td></td></tr><tr><td>SUPP_GROUPS</td><td></td></tr><tr><td colspan="2">Further TLS Capabilities</td></tr><tr><td>CERTIFIED_CA</td><td></td></tr><tr><td>DURATION</td><td></td></tr><tr><td>NO_RENEGOTIATION</td><td></td></tr><tr><td>RANDOM_TIME</td><td></td></tr><tr><td>SESSION_ID</td><td></td></tr><tr><td>SESSION_TICKET</td><td></td></tr><tr><td>STOP_RESUMPTION</td><td></td></tr></table>

Table 3: Supported profiles

The test laboratory MUST check that the declaration conforms with the profiles defined by the type of application given in Table 2. This also includes possible application-specific interim arrangements. The result of the verification MUST be documented in the test report.

## 3.3 Supported Cryptography

An applicant SHALL provide a declaration containing information on the supported cryptography. The declaration MUST be filled with all cryptographic parameters that are supported by the test object, i.e. other cryptographic parameters than the ones listed in the ICS SHALL NOT be supported.

This chapter requests the information required for testing a TLS interface. The tables SHALL be completed for each interface provided by the DUT separately.

First, please specify the TLS versions supported by the DUT in Table 4.

<table><tr><td>Supported TLS versions</td></tr><tr><td></td></tr></table>

<!-- page: 10 -->

<table><tr><td>Supported TLS versions</td></tr><tr><td></td></tr><tr><td></td></tr><tr><td></td></tr></table>

Table 4: Supported TLS versions

Table 5 MUST contain the supported cipher suites for each supported TLS version. The order of the cipher suites MUST reflect the preference of the DUT.

<table><tr><td>TLS version</td><td>Supported cipher suites</td></tr><tr><td></td><td></td></tr><tr><td></td><td></td></tr><tr><td></td><td></td></tr><tr><td></td><td></td></tr></table>

Table 5: Supported cipher suites

Further, the applicant MUST provide the list of the supported TLS parameters in the Tables 6 to 8 below.

Table 6 mandates the minimal supported key lengths to be provided for each TLS version and algorithm separately.

<table><tr><td>TLS versions</td><td>Algorithm</td><td>Minimal Supported Key Length</td></tr><tr><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td></tr></table>

Table 6: Supported Key Lengths

In case the SUPP_GROUPS profile was selected, the named groups MUST be given in Table 7 in the order of preference.

<table><tr><td>TLS versions</td><td>Supported Elliptic Curves / DH Groups</td></tr><tr><td></td><td></td></tr><tr><td></td><td></td></tr></table>

Table 7: Supported Elliptic Curves and DH Groups

In Table 8 the vendor SHALL list the signature algorithms supported by the DUT.

<table><tr><td>TLS versions</td><td>Supported Signature Algorithms</td></tr><tr><td></td><td></td></tr><tr><td></td><td></td></tr></table>

Table 8: Supported Signature Algorithms

Starting with TLS v1.3 a new extension signature_algorithms_cert was introduced for indicating which signature algorithms may be used in digital signatures. If TLS v1.3 is supported by the DUT, this extension must be supported as well. In Table 9 the vendor SHALL list the signature algorithms in certificates supported by the DUT.

<!-- page: 11 -->

<table><tr><td>Supported Signature Algorithms for Certificates</td></tr><tr><td></td></tr><tr><td></td></tr></table>

Table 9: Supported Signature Algorithms for certificates

Finally, the supported extensions SHALL be provided as well. Please list these in Table 10.

<table><tr><td>TLS version</td><td>Supported TLS extensions</td></tr><tr><td></td><td></td></tr><tr><td></td><td></td></tr><tr><td></td><td></td></tr><tr><td></td><td></td></tr></table>

Table 10: Supported TLS Extensions

The test laboratory MUST check that the declaration conforms with the requirements defined by the application type given in Table 2. This also includes possible application-specific interim arrangements. This basically means that if the application is allowed to support a particular cipher suite or key length otherwise restricted by the corresponding part of [TR-03116], this special case needs to be regarded. The verification of the declaration SHOULD be performed according to ICS Checklist (see Section 6.1).

The result of the verification MUST be documented in the test report.

## 3.4 Information on [TR-03145] Certification

If the DUT uses the certificate authority that was certified according to [TR-03145] and has marked the profile CERTIFIED_CA, the applicant MUST provide information on this CA. The testing laboratory MUST verify that all certificates used for TLS establishment were issued only by this CA. Other certificates MUST NOT be used.

<table><tr><td>Required Information</td><td>Value</td></tr><tr><td>Name of the [TR-03145] CA</td><td></td></tr><tr><td>BSI certificate number</td><td></td></tr><tr><td>Subject</td><td></td></tr><tr><td>Validity notBefore</td><td></td></tr><tr><td>Validity notAfter</td><td></td></tr><tr><td>Subject Key Identifier</td><td></td></tr></table>

Table 11: [TR-03145] Certificate Information

## 3.5 TLS with PSK Cipher Suites

### 3.5.1 Valid PSK Value

For the test cases where the PSK is utilized, there MUST be provided a declaration on how the DUT and the test tool can obtain a valid PSK. This PSK will then be used for establishing a connection to the DUT.

<!-- page: 12 -->

<table><tr><td>Required Information</td><td>Declaration of the Vendor</td></tr><tr><td>Explanation on how the DUT and the test tool can share a valid PSK value.</td><td></td></tr></table>

Table 12: PSK Value

# 3.5.2 PSK Identity Hint

Since TLS v1.3 uses a different PSK mechanism, this section is only applicable for the DUTs supporting TLS v1.2.

As specified in the [RFC4279], a TLS server can provide a "PSK identity hint" in the ServerKeyExchange message. Otherwise this message can be omitted, depending on the key exchange algorithm. However, the value of the Identity Hint needs to be agreed upon between the server and the client in a specific application profile. If no such specification is available, the server does not know what value is expected and thus cannot effectively provide any Identity Hint.

Therefore, if the TLS client explicitly requires a specific Identity Hint, the vendor MUST declare so in Table 13 and MUST further provide an explanation on how this value needs to be calculated. This explanation will be used by the test laboratory to configure the test TLS server for sending the Identity Hint towards the client.

<table><tr><td>Required Information</td><td>Declaration of the Vendor</td></tr><tr><td>Is PSK Identity Hint required (Yes/No)</td><td></td></tr><tr><td>What value must the PSK Identity Hint contain?</td><td></td></tr></table>

Table 13: PSK Identity Hint

# 3.6 Connection Timeout

An opened TLS connection may be kept open for a limited period of time. Afterwards it must be closed. This duration for the DUT must be stated in Table 14.

<table><tr><td>Required Information</td><td>Declaration of the Vendor</td></tr><tr><td>A TLS session is forcefully closed after this amount of time:</td><td></td></tr></table>

Table 14: Connection validity duration

# 3.7 0-RTT Data

TLS v1.3 allows the client to send application data prior to finalizing the handshake procedure ("early data"). Table 15 must specify whether the DUT sends or accepts early data.

<table><tr><td>Required Information</td><td>Declaration of the Vendor</td></tr><tr><td>Does the TLS implementation under test make use of the early data (e.g. sends it as a client or processes it as a server)?</td><td></td></tr></table>

Table 15: Early data

<!-- page: 13 -->

# 3.8 TLS Certificates

If the profile CHECK_CERTS has been activated, the vendor MUST provide the chain of X.509 certificates used by the test object. These MUST be analysed by the test laboratory. The certificates MUST also include the top CA certificate of the chain. The provided certificates must be referenced in Table 16. Please note that the table can contain more or less entries depending on the specific chain. Add more lines if needed or remove unnecessary respectively.

<table><tr><td rowspan="3">Certificate</td><td colspan="4">Declaration of the Vendor</td></tr><tr><td rowspan="2">Subject</td><td rowspan="2">Certificate Format</td><td colspan="2">Fingerprint</td></tr><tr><td>Hash Function</td><td>Value</td></tr><tr><td>Root CA Certificate</td><td></td><td></td><td></td><td></td></tr><tr><td>Intermediate Certificate 1</td><td></td><td></td><td></td><td></td></tr><tr><td>Intermediate Certificate 2</td><td></td><td></td><td></td><td></td></tr><tr><td>Intermediate Certificate 3</td><td></td><td></td><td></td><td></td></tr><tr><td>End Entity Certificate</td><td></td><td></td><td></td><td></td></tr></table>

Table 16: TLS Certificates

In case of a TLS server certificate, the applicant must specify in Table 17 what (sub-)domain names it is used for.

<table><tr><td>Required Information</td><td>Declaration of the Vendor</td></tr><tr><td>(Sub-)domain names the TLS server certificate is used for</td><td></td></tr></table>

Table 17: Domain names

<!-- page: 14 -->

# 4 Definition of Configuration Data

According to the test setup outlined in Chapter 6, the interfaces given have to be tested. This implies that different test parameters and data MUST be prepared prior to starting the test series. Such necessary parameters and data are described in this chapter.

## 4.1 Test Setup

The tests require specific parameters to be prepared by the test operator and may deviate from test laboratory to test laboratory. Therefore, they are only referred in test cases as variables. All required parameters are defined in Table 18.

<table><tr><td>Variable</td><td>Description</td></tr><tr><td>CIPHERSUITE</td><td>A variable that specifies the used cipher suite in TLS template test cases that iterate the cipher suites.</td></tr><tr><td>GROUP</td><td>A variable that specifies the used ECC or DHE domain parameters in TLS template test cases that iterate the domain parameters.</td></tr><tr><td>SIG_ALGORITHM</td><td>A variable that specifies the used signature algorithm in TLS template test cases that iterate the supported signature algorithms.</td></tr><tr><td>SIG_ALGORITHM_CERT</td><td>A variable that specifies the used signature algorithm for certificates in TLS template test cases that iterate the supported certificate signature algorithms.</td></tr><tr><td>TLS_VERSION</td><td>A variable that specifies the used TLS version in TLS template test cases that iterate the version.</td></tr><tr><td>URL</td><td>A URL / (IP) address is used to establish a connection to the TLS server.</td></tr></table>

Table 18: Testing environment parameters

## 4.2 Certificate Specification

In order to test the behaviour of outgoing TLS connections of the DUT, a valid certificate is required for most tests. In addition, some tests require a manipulated (invalid) certificate to test the correct behaviour of the client. The required certificates and their content are described in Table 19.

<table><tr><td>Certificate Reference</td><td>Description</td></tr><tr><td>CERT_DEFAULT</td><td>A correct and valid certificate chain that matches the test domain that is used in the tests. Depending on the use case, it may require a DSA, RSA or a ECDSA key and different hash functions. The DUT MUST be configured to accept this chain when presented.</td></tr><tr><td>CERT_INVALID_SIG</td><td>A certificate chain with an end-entity certificate that matches the test domain but contains an invalid signature.</td></tr><tr><td>CERT_EXPIRED</td><td>A certificate chain with an end-entity certificate that matches the test domain but is expired.</td></tr><tr><td>CERT_REVOKED</td><td>A certificate chain with an end-entity certificate that matches the test domain but is revoked.</td></tr><tr><td>CERT_INVALID_DOMAIN_NAME_SAN</td><td>A correct and valid certificate chain that does not match the name of the test domain that is used in the tests in the Subject Alternative Name Extension of the end-entity certificate.</td></tr></table>

<!-- page: 15 -->

<table><tr><td>Certificate Reference</td><td>Description</td></tr><tr><td>CERT_INVALID_DOMAIN_NAME_CN</td><td>A correct and valid certificate chain that does not match the name of the test domain that is used in the tests. The certificate does not contain a SubjectAltName of type dNSName, i.e. the server&#x27;s identity is given in the common name of the certificate.</td></tr><tr><td>CERT_INVALID_STRUCTURE</td><td>A certificate chain with an end-entity certificate with a flawed encoding. In particular, a byte is added to a valid certificate to break the ASN.1 structure.</td></tr><tr><td>CERT_DEFAULT_CLIENT</td><td>A correct and valid certificate chain that matches the client that is used in the tests. Depending on the use case, it may require a DSA, RSA or a ECDSA key and different hash functions.</td></tr><tr><td>CERT_INVALID_SIG_CLIENT</td><td>A certificate chain with an end-entity certificate that matches the client but contains an invalid signature.</td></tr><tr><td>CERT_SHORT_KEY</td><td>A correct and valid certificate chain that matches the test domain but with a key length not conforming to application requirements. Depending on the use case, it may contain a DSA, RSA or an ECDSA key.</td></tr></table>

Table 19: Certificates used for the test cases

# 4.3 TLS Configuration

Several negative test cases require the test environment to utilize key length and further TLS parameters which should not be accepted by the DUT. On the contrary, the positive test cases need to utilize the parameters which are allowed. The threshold between allowed and not allowed values depends on an individual application and must be determined by the test laboratory according to the information provided in the ICS (see Section 3). Based on the specific application, the test operator needs to prepare the test environment accordingly.

Tables 20 - 22 list all parameters to be supported by the testing environment. Depending on the test case that is being performed, the test operator needs to select the correct parameter(s). This is especially the case for negative test cases.

For example, if a test case is performed to ensure the DUT does not support a TLS version below version 1.2, the test operator should select TLS 1.1 as the version for that test, as this is the highest version not supported by the DUT. Please note, that certain test cases may require to perform the negative test for all parameters listed in the tables below that do not meet the restrictions of the ICS and/or the application specific requirements. For the example of the negative test case for TLS versions, that would prompt the test operator to perform the test case with all TLS versions in Table 20 that are older than TLS 1.2.

In terms of TLS versions, only the versions from Table 20 must be used for the tests. The separation in applicable and not applicable version is based upon Table 4. Depending on the test scenario, the version from the “applicable” or “not applicable” set is to be used.

<table><tr><td>TLS versions</td></tr><tr><td>SSL v2/v3</td></tr><tr><td>TLS v1.0</td></tr><tr><td>TLS v1.1</td></tr><tr><td>TLS v1.2</td></tr><tr><td>TLS v1.3</td></tr></table>

Table 20: Set of tested TLS versions

<!-- page: 16 -->

If the test object implements Elliptic Curve Cryptography, the supported curves were provided in Table 7. This information shall be applied to divide Table 21 into the sets of supported and not supported curves for the respective positive and negative tests. These are applied in order to evaluate successful handshake and error handling respectively.

<table><tr><td>Elliptic curves</td></tr><tr><td>secp192r1</td></tr><tr><td>secp224r1</td></tr><tr><td>secp256r1, brainpoolP256r1, brainpoolP256r1t1ls13</td></tr><tr><td>secp384r1, brainpoolP384r1, brainpoolP384r1t1ls13</td></tr><tr><td>secp521r1, brainpoolP512r1, brainpoolP512r1t1ls13</td></tr></table>

Table 21: Set of tested elliptic curves

Finally, the key lengths listed in Table 22 shall be used for certificates and ephemeral key exchange in order to evaluate the behaviour of the test object. Keys of sufficient length are used for the positive test cases whereas shorter keys will evaluate the correct error handling.

<table><tr><td>RSA/DSA/DHE Key lengths</td></tr><tr><td>1024</td></tr><tr><td>1536</td></tr><tr><td>2048</td></tr><tr><td>3072</td></tr><tr><td>4096</td></tr></table>

Table 22: Set of tested key lengths

<!-- page: 17 -->

# 5 Definitions for Test Cases

This chapter explains the test case notation and commonly used elements.

## 5.1 Test Case Notation

All test cases are described within a set of XML files. An overview over the corresponding XML scheme is given in the following.

![Figure](images/image_000003_067a543729addafe.png)

![Figure](images/image_000004_a7bb1b58929c4295.png)

As depicted in Figure 3, each test is an object of the type TestCase. All test cases are organized hierarchically which is realized in XML using the abstract base type called TestHierarchy.

Each TestCase object has a unique id attribute and contains the following elements:

- Title
title of the test case.

- Version
current version of the test case.

- Purpose
a short description of the intention of the test.

- Profile
links to all relevant profiles.

- Reference
optional reference to any kind of specification this test case is based on.

- Precondition
all requirements which need to be fulfilled before running the test.

- TestStep
this XML element is a complex type and consists of the different sub-elements addressed below.

- Postcondition
the description of conditions which may be met after the test completion

<!-- page: 18 -->

- MetaData

optional elements in form of key-value pairs containing meta information.

If a test has been moved or deleted, the body of TestCase only contains a Title and a respective description in the Comment element.

![Figure](images/image_000005_659f4a5753e0a88d.png)

The TestStep object of type ActionStep is used at least once and contains the elements from Figure 4. In particular, it consists of:

- Command represents the actual action that is performed within a single step.

- TechnicalCommand
can optionally be used to specify a technical representation of the command to be able to process the step automatically by some testing suite.

- TestDataReference
If the step refers to some predefined test data, such as certificates, the data element is referred using this element.

- Description
adds further information about the command that is performed in the step.

- ExpectedResult denotes the behaviour of the test object in order to pass the test.

<!-- page: 19 -->

# 6 Test Cases

This chapter provides an overview of all tests conducted to verify the correct behaviour of the TLS interface. In order to improve the readability, the tests are aggregated into modules. These modules group each test by interface. Modules do not add any additional semantic meaning to the tests.

Test cases can belong to one of two categories. Positive tests evaluate the correct behaviour of the test object during conform and expected interactions. Negative tests evaluate the correct behaviour of the test object in case it is presented with incorrect or fraudulent inputs. Each test case which is not explicitly marked as positive test is considered to be a negative test case.

Further, the test cases can be divided in those which make use of the client authentication and those which don't. Since this property directly influences the flow of the test cases, two distinguished sets of test cases have been defined. Depending on the client, only one set needs to be tested which is also regarded by the respective profiles. In case the client does not make use of the client authentication, the tests from the modules A1 and B1 need to be conducted. Otherwise, only the modules A2 and B2 need to be tested.

Prior to conducting the test series on the DUT, the evaluation of the ICS details must be carried out. It provides an overview of the capabilities of the DUT and helps to match expectations and actual behaviour.

## 6.1 Module 0: ICS Checklist

As explained in Chapter 3, the ICS describes the capabilities of the test object from the vendors point of view. This section defines a checklist/test cases for the ICS in order to check whether the cryptography supported by the DUT is conformant to the corresponding application-specific requirements. Since the requirements are subject to periodical updates and details may differ for different applications, the check list does not contain concrete values. Rather these values are provided in the respective application-specific requirements.

In order to perform the corresponding tests, the test laboratory MUST prepare the comparison values relevant for the respective application under test. This includes the knowledge of special cases or transitional regulations.

<table><tr><td>ID</td><td>Purpose</td></tr><tr><td>TLS_ICS_01</td><td>The vendor has submitted a current ICS for the implementation to be tested. It covers the exact version of the submitted software.</td></tr><tr><td>TLS_ICS_02</td><td>Table 4 of the ICS contains all mandatory TLS versions according to the application-specific requirements</td></tr><tr><td>TLS_ICS_03</td><td>Table 4 of the ICS does not contain any TLS version which is not recommended according to the application-specific requirements.</td></tr><tr><td>TLS_ICS_04</td><td>Table 5 of the ICS contains all mandatory cipher suites according to the application-specific requirements.</td></tr><tr><td>TLS_ICS_05</td><td>The DUT does not support any cipher suite not recommended according to the application-specific requirements.</td></tr><tr><td>TLS_ICS_06</td><td>Table 7 of the ICS contains only named groups according to IANA.</td></tr><tr><td>TLS_ICS_07</td><td>Table 7 of the ICS contains all mandatory named groups according to the application-specific requirements.</td></tr><tr><td>TLS_ICS_08</td><td>Table 6 of the ICS contains only conformant key lengths according to the application-specific requirements.</td></tr></table>

<!-- page: 20 -->

<table><tr><td>ID</td><td>Purpose</td></tr><tr><td>TLS_ICS_09</td><td>Table 8 of the ICS contains all mandatory signature algorithms according to the application-specific requirements.</td></tr><tr><td>TLS_ICS_10</td><td>Table 9 of the ICS contains all mandatory signature algorithms for certificates according to the application-specific requirements.</td></tr><tr><td>TLS_ICS_11</td><td>Table 14 provides a maximum session duration not exceeding the maximum session duration defined by the application-specific requirements.</td></tr><tr><td>TLS_ICS_12</td><td>The order of the cipher suites as specified in Table 5 represents the correct priority: the less preferred cipher suites (e.g. due to a transitional rule) are put at the end of the list.</td></tr></table>

Table 23: Checklist for the ICS

# 6.1.1 X.509 Certificate Checks

Additionally to the tests of the TLS configuration described above it is also necessary to make sure that the X.509 certificates as used by the test objects comply to the requirements. Only the test objects with properly configured certificates are deemed conform. This, however, only applies if profile CHECK_CERTS has been selected. Otherwise these checks are to be skipped. This can for example be the case when the CA used was already certified by the BSI and is fully compliant. As a consequence also the certificates issued by it must be fully compliant by definition.

In order to conduct the tests, the vendor must provide the complete certificate chain of the certificates used by the test object. These certificates must be stated in the ICS (see Section 3.8). The auditor MUST verify these according to the following Table 24.

Similar to the ICS checks, the test laboratory MUST prepare the comparison values relevant for the respective application under test. This includes the knowledge of special cases or transitional regulations.

<table><tr><td>ID</td><td>Purpose</td></tr><tr><td>TLS_CERT_01</td><td>The public keys in the complete certificate chain are of conformant key lengths according to the application-specific requirements.</td></tr><tr><td>TLS_CERT_02</td><td>The signature algorithms and hash algorithms used in the complete certificate chain are conformant according to the application-specific requirements.</td></tr><tr><td>TLS_CERT_03</td><td>None of the certificates in the chain contains any wild cards in the CommonName of the Subject or in the SubjectAltName extension.</td></tr><tr><td>TLS_CERT_04</td><td>All certificates in the chain contain revocation information, i.e. a CRL Distribution Point extension or an AuthorityInfoAccess extension. Access to this information must also be verified (e.g. CRL retrievable, no broken links).</td></tr><tr><td>TLS_CERT_05</td><td>None of the certificates in the chain are revoked.</td></tr><tr><td>TLS_CERT_06</td><td>The end entity certificate contains a keyUsage extension marked as critical with the following values:digitalSignature=truekeyCertSign=falsecRLSign=false</td></tr></table>

<!-- page: 21 -->

<table><tr><td>ID</td><td>Purpose</td></tr><tr><td>TLS_CERT_07</td><td>All CA certificates in the chain contain a keyUsage extension marked as critical with the following values:keyCertSign=truecRLSign=true</td></tr><tr><td>TLS_CERT_08</td><td>The end entity certificate contains an Extended Key Usage extension with the value “id-kp-serverAuth” or “id-kp-clientAuth” respectively.</td></tr><tr><td>TLS_CERT_09</td><td>In case of a TLS server certificate, it is applicable for all (sub-)domain names as stated in Table 17.</td></tr><tr><td>TLS_CERT_10</td><td>All CA certificates in the chain contain a BasicConstraints extension marked as critical. This extension must have the field “pathLenConstraint”. The field &quot;pathLenConstraint&quot; must have a reasonable small value, depending on the respective application context.</td></tr><tr><td>TLS_CERT_11</td><td>All certificates in the chain must not exceed the maximal validity duration:For root CA certificates 6 yearsFor intermediate certificates 5 yearsFor end entity certificates 3 years</td></tr><tr><td>TLS_CERT_12</td><td>All certificates in the chain must be valid (the current date is between the values from the notBefore and notAfter fields).</td></tr></table>

Table 24: Checklist for the X.509 certificates

# 6.2 Module A – Tests for TLS Clients

## 6.2.1 Module A1 – Tests for TLS Clients without Client Authentication

In the following test cases the DUT acts as the TLS client and the system of the test operator as the TLS server. This module covers tests that do not use client certificates.

### 6.2.1.1 Module A1_GP – General Parameters

These tests validate the general support of parameters required in [TR-03116].

<table><tr><td>ID</td><td>Purpose</td><td>Instruction</td><td>Profiles</td></tr><tr><td>TLS_A1_GP_01_T</td><td>This positive test verifies that the offered TLS version, cipher suites, the order of the suites and extensions match the ICS. Furthermore, a TLS connection is possible. The test is carried out for the TLS version [TLS_VERSION] and the cipher suite [CIPHERSUITE].</td><td>The test MUST be repeated for all TLS versions [TLS_VERSION] and cipher suites [CIPHERSUITE] listed in the ICS of the DUT.</td><td>TLS_CLIENT, NO_CLIENT_CERT</td></tr><tr><td>TLS_A1_GP_02_T</td><td>This test verifies that the offered signature_algorithm extension matches the declaration in the ICS. Furthermore, a TLS connection is possible. The test uses the signature algorithm and hash function</td><td>The test MUST be repeated for all TLS versions [TLS_VERSION] and supported signature algorithms [SIG_ALGORITHM].</td><td>TLS_CLIENT, NO_CLIENT_CERT</td></tr></table>

<!-- page: 22 -->

<table><tr><td>ID</td><td>Purpose</td><td>Instruction</td><td>Profiles</td></tr><tr><td></td><td>[SIG_ALGORITHM].</td><td></td><td></td></tr><tr><td>TLS_A1_GP_03_T</td><td>This test verifies that the offered Supported Groups extension matches the declaration in the ICS. Furthermore, a TLS connection is possible.</td><td>The test MUST be repeated for all TLS versions [TLS_VERSION] and supported domain parameters [GROUP].</td><td>TLS_CLIENT, SUPP_GROUPS, NO_CLIENT_CERT</td></tr><tr><td>TLS_A1_GP_04</td><td>This test checks the correct behaviour of the DUT in case the server can only use an unsupported cipher suite according to the ICS.</td><td></td><td>TLS_CLIENT, NO_CLIENT_CERT</td></tr><tr><td>TLS_A1_GP_05_T</td><td>This test verifies that no downgrade to a TLS version that is not supported according to the ICS is possible.</td><td>The test MUST be repeated for each TLS version unsupported by the DUT according to the ICS (cf. Table 20).</td><td>TLS_CLIENT, NO_CLIENT_CERT</td></tr><tr><td>TLS_A1_GP_06_T</td><td>This test verifies the behaviour of the DUT in case the server tries to use ephemeral domain parameters with insufficient length.</td><td>Depending on the client&#x27;s capabilities, the test MUST be repeated for ECDHE and DHE ephemeral domain parameters of insufficient length.</td><td>TLS_CLIENT, PFS, NO_CLIENT_CERT</td></tr><tr><td>TLS_A1_GP_07_T</td><td>This test verifies that the DUT supports ephemeral domain parameters of sufficient length.</td><td>Depending on the client&#x27;s capabilities, the test MUST be repeated for DHE ephemeral domain parameters of sufficient length.</td><td>TLS_CLIENT, FFDHE, NO_CLIENT_CERT</td></tr></table>

Table 25: List of test cases in Module A1_GP

# 6.2.1.2 Module A1_FR – Further Requirements

These tests validate support of additional requirements resulting from [TR-03116].

<table><tr><td>ID</td><td>Purpose</td><td>Instruction</td><td>Profiles</td></tr><tr><td>TLS_A1_FR_01</td><td>This test verifies the behaviour of the DUT when receiving no OCSPResponse.</td><td></td><td>TLS_CLIENT, NO_CLIENT_CERT, OCSP_STAPLING</td></tr><tr><td>TLS_A1_FR_02</td><td>This test verifies the behaviour of the DUT if the server sends a heartbeat extension.</td><td></td><td>TLS_CLIENT, NO_HEARTBEAT, NO_CLIENT_CERT</td></tr><tr><td>TLS_A1_FR_03</td><td>This test verifies the behaviour of the DUT if the server sends a heartbeat request.</td><td></td><td>TLS_CLIENT, NO_HEARTBEAT, NO_CLIENT_CERT</td></tr></table>

<!-- page: 23 -->

<table><tr><td>ID</td><td>Purpose</td><td>Instruction</td><td>Profiles</td></tr><tr><td>TLS_A1_FR_04_T</td><td>This test verifies the behaviour of the DUT if the server uses a correct PSK. The test is carried out for the TLS version [TLS_VERSION] and the PSK cipher suite [CIPHERSUITE].</td><td>The test MUST be repeated for all TLS versions [TLS_VERSION] and PSK cipher suites [CIPHERSUITE] listed in the ICS of the DUT.</td><td>TLS_CLIENT, PSK, NO_CLIENT_CERT, TLS_1.2</td></tr><tr><td>TLS_A1_FR_05</td><td>This test verifies that the Extended-Master-Secret extension is offered and can be used in a connection.</td><td></td><td>TLS_CLIENT, EXT_MASTER_SECRET, NO_CLIENT_CERT</td></tr><tr><td>TLS_A1_FR_06</td><td>This test verifies that the Encrypt-then-MAC Extension is offered and can be used in a connection with a CBC-mode cipher suite.</td><td></td><td>TLS_CLIENT, ENC THEN_MAC, NO_CLIENT_CERT, TLS_1.2</td></tr><tr><td>TLS_A1_FR_07</td><td>This test verifies that the Truncated-HMAC extension is not offered and cannot be used in a connection.</td><td></td><td>TLS_CLIENT, NO_TRUNC_HMAC, NO_CLIENT_CERT, TLS_1.2</td></tr><tr><td>TLS_A1_FR_08</td><td>This test verifies that an active connection is disconnected by the client after being active for the maximum allowed amount of time.</td><td></td><td>TLS_CLIENT, DURATION, NO_CLIENT_CERT</td></tr><tr><td>TLS_A1_FR_09</td><td>This test verifies that compression is not offered and cannot be used in a connection.</td><td></td><td>TLS_CLIENT, NO_COMPRESSION, NO_CLIENT_CERT TLS_1.2</td></tr><tr><td>TLS_A1_FR_10</td><td>Positive test verifying the session resumption through the Session ID.</td><td></td><td>TLS_CLIENT, NO_CLIENT_CERT, SESSION_ID, TLS_1.2</td></tr><tr><td>TLS_A1_FR_11</td><td>Positive test verifying the session resumption through the Session Ticket.</td><td></td><td>TLS_CLIENT, NO_CLIENT_CERT, SESSION_TICKET</td></tr><tr><td>TLS_A1_FR_12_T</td><td>This test verifies the behaviour of the DUT if the server chooses not to resume the session.</td><td>The test MUST be repeated for every session resumption mechanism supported by the DUT (i.e. Session ID, Session Ticket or both).</td><td>TLS_CLIENT, NO_CLIENT_CERT, TLS_1.2, STOP_RESUMPTION</td></tr><tr><td>TLS_A1_FR_13</td><td>Positive test verifying the value for gmt_unix_time in ClientHello to be random.</td><td></td><td>TLS_CLIENT, NO_CLIENT_CERT, RANDOM_TIME, TLS_1.2</td></tr></table>

Table 26: List of test cases in Module A1_FR

# 6.2.1.3 Module A1_CH - Certificate Handling

These tests validate correct certificate handling of the DUT.

<!-- page: 24 -->

<table><tr><td>ID</td><td>Purpose</td><td>Instruction</td><td>Profiles</td></tr><tr><td>TLS_A1_CH_01</td><td>The test case verifies the correct behaviour of the DUT in case the server sends a certificate with an invalid signature.</td><td></td><td>TLS_CLIENT, SERVER_CERT, NO_CLIENT_CERT, SKIP_CHAIN_VALIDN</td></tr><tr><td>TLS_A1_CH_02</td><td>The test case verifies the correct behaviour of the DUT in case the server sends an expired certificate.</td><td></td><td>TLS_CLIENT, SERVER_CERT, NO_CLIENT_CERT</td></tr><tr><td>TLS_A1_CH_03</td><td>The test case verifies the correct behaviour of the DUT in case the server sends a certificate that does not match the domain the DUT wanted to connect to. The SubjectAltName of type dNSName in the host certificate does not match with the server&#x27;s host name.</td><td></td><td>TLS_CLIENT, SERVER_CERT, NO_CLIENT_CERT</td></tr><tr><td>TLS_A1_CH_04</td><td>The test case verifies the correct behaviour of the DUT in case the server sends a corrupt certificate.</td><td></td><td>TLS_CLIENT, SERVER_CERT, NO_CLIENT_CERT</td></tr><tr><td>TLS_A1_CH_05</td><td>This test verifies the behaviour of the DUT when receiving an OCSPResponse that reveals that the server certificate is revoked.</td><td></td><td>TLS_CLIENT, SERVER_CERT, OCSP_STAPLING, NO_CLIENT_CERT</td></tr><tr><td>TLS_A1_CH_06_T</td><td>This test case checks the behaviour of the DUT in case the server offers a TLS server certificate based on not conforming domain parameters.</td><td>Depending on the client&#x27;s capabilities, the test MUST be repeated for DSA, RSA and ECDSA based certificates [CERT_SHORT_KEY].</td><td>TLS_CLIENT, SERVER_CERT, NO_CLIENT_CERT</td></tr><tr><td>TLS_A1_CH_07</td><td>The test case verifies the correct behaviour of the DUT in case the server sends a certificate that does not match the domain the DUT wanted to connect to. The common name of the host certificate does not match with the server&#x27;s host name.</td><td></td><td>TLS_CLIENT, SERVER_CERT, NO_CLIENT_CERT, NO_SAN</td></tr><tr><td>TLS_A1_CH_08</td><td>This test verifies the behaviour of the DUT in case the server presents a certificate that uses an unsupported signature algorithm.</td><td></td><td>TLS_CLIENT, SERVER_CERT, NO_CLIENT_CERT</td></tr><tr><td>TLS_A1_CH_09</td><td>This test verifies the behaviour of the DUT when retrieving a CRL revealing that the server certificate is revoked.</td><td></td><td>TLS_CLIENT, SERVER_CERT, NO_CLIENT_CERT</td></tr><tr><td>TLS_A1_CH_10_T</td><td>This test verifies that the offered &quot;signature_algorithms_cert&quot; extension matches the declaration in the ICS. Furthermore, a TLS</td><td>The test MUST be repeated for supported signature algorithms [SIG_ALGORITHM_CERT].</td><td>TLS_CLIENT, SERVER_CERT, NO_CLIENT_CERT, TLS_1.3</td></tr></table>

<!-- page: 25 -->

<table><tr><td>ID</td><td>Purpose</td><td>Instruction</td><td>Profiles</td></tr><tr><td></td><td>connection is possible. The test uses the signature algorithm and hash function [SIG_ALGORITHM_CERT].</td><td></td><td></td></tr></table>

Table 27: List of test cases in Module A1_CH

# 6.2.2 Module A2 – Tests for TLS Clients with Client Authentication

In the following test cases the DUT acts as the TLS client and the system of the test operator as the TLS server. This module covers tests that use client certificates.

## 6.2.2.1 Module A2_GP – General Parameters

These tests validate the general support of parameters required in [TR-03116].

<table><tr><td>ID</td><td>Purpose</td><td>Instruction</td><td>Profiles</td></tr><tr><td>TLS_A2_GP_01_T</td><td>This positive test verifies that the offered TLS version, cipher suites, the order of the suites and extensions match the ICS. Furthermore, a TLS connection is possible. The test is carried out for the TLS version [TLS_VERSION] and the cipher suite [CIPHERSUITE].</td><td>The test MUST be repeated for all TLS versions [TLS_VERSION] and cipher suites [CIPHERSUITE] listed in the ICS of the DUT.</td><td>TLS_CLIENT, CLIENT_CERT</td></tr><tr><td>TLS_A2_GP_02_T</td><td>This test verifies that the offered signature_algorithm extension matches the declaration in the ICS. Furthermore, a TLS connection is possible. The test uses the signature algorithm and hash function [SIG_ALGORITHM].</td><td>The test MUST be repeated for all TLS versions [TLS_VERSION] and supported signature algorithms [SIG_ALGORITHM].</td><td>TLS_CLIENT, CLIENT_CERT</td></tr><tr><td>TLS_A2_GP_03_T</td><td>This test verifies that the offered Supported Groups extension matches the declaration in the ICS. Furthermore, a TLS connection is possible.</td><td>The test MUST be repeated for all TLS versions [TLS_VERSION] and supported domain parameters [GROUP].</td><td>TLS_CLIENT, SUPP_GROUPS, CLIENT_CERT</td></tr><tr><td>TLS_A2_GP_04</td><td>This test checks the correct behaviour of the DUT in case the server can only use an unsupported cipher suite according to the ICS.</td><td></td><td>TLS_CLIENT, CLIENT_CERT</td></tr><tr><td>TLS_A2_GP_05_T</td><td>This test verifies that no downgrade to a TLS version that is not supported according to the ICS is possible.</td><td>The test MUST be repeated for each TLS version unsupported by the DUT according to the ICS (cf. Table 20).</td><td>TLS_CLIENT, CLIENT_CERT</td></tr><tr><td>TLS_A2_GP_06_T</td><td>This test verifies the behaviour of the DUT in case the server tries to use ephemeral domain parameters with insufficient length.</td><td>Depending on the client&#x27;s capabilities, the test MUST be repeated for ECDHE and DHE ephemeral domain</td><td>TLS_CLIENT, PFS, CLIENT_CERT</td></tr></table>

<!-- page: 26 -->

<table><tr><td>ID</td><td>Purpose</td><td>Instruction</td><td>Profiles</td></tr><tr><td></td><td></td><td>parameters of insufficient length.</td><td></td></tr><tr><td>TLS_A2_GP_07_T</td><td>This test verifies that the DUT supports ephemeral domain parameters of sufficient length.</td><td>Depending on the client&#x27;s capabilities, the test MUST be repeated for DHE ephemeral domain parameters of sufficient length.</td><td>TLS_CLIENT, FFDHE, CLIENT_CERT</td></tr></table>

Table 28: List of test cases in Module A2_GP

# 6.2.2.2 Module A2_FR – Further Requirements

These tests validate support of additional requirements resulting from [TR-03116].

<table><tr><td>ID</td><td>Purpose</td><td>Instruction</td><td>Profiles</td></tr><tr><td>TLS_A2_FR_01</td><td>This test verifies the behaviour of the DUT when receiving no OCSPResponse.</td><td></td><td>TLS_CLIENT,CLIENT_CERT,OCSP_STAPLING</td></tr><tr><td>TLS_A2_FR_02</td><td>This test verifies the behaviour of the DUT if the server sends a heartbeat extension.</td><td></td><td>TLS_CLIENT,NO_HEARTBEAT,CLIENT_CERT</td></tr><tr><td>TLS_A2_FR_03</td><td>This test verifies the behaviour of the DUT if the server sends a heartbeat request.</td><td></td><td>TLS_CLIENT,NO_HEARTBEAT,CLIENT_CERT</td></tr><tr><td>TLS_A2_FR_04</td><td>This test verifies the CA of the client certificate that is sent by the DUT upon request.</td><td></td><td>TLS_CLIENT,CERTIFIED_CA,CLIENT_CERT</td></tr><tr><td>TLS_A2_FR_05</td><td>This test verifies that the Extended-Master-Secret extension is offered and can be used in a connection.</td><td></td><td>TLS_CLIENT,EXT_MASTER_SECRET,CLIENT_CERT</td></tr><tr><td>TLS_A2_FR_06</td><td>This test verifies that the Encrypt-then-MAC Extension is offered and can be used in a connection with a CBC-mode cipher suite</td><td></td><td>TLS_CLIENT,ENC_THEN_MAC,CLIENT_CERT,TLS_1.2</td></tr><tr><td>TLS_A2_FR_07</td><td>This test verifies that the Truncated-HMAC extension is not offered and cannot be used in a connection.</td><td></td><td>TLS_CLIENT,NO_TRUNC_HMAC,CLIENT_CERT,TLS_1.2</td></tr><tr><td>TLS_A2_FR_08</td><td>This test verify that an active connection is disconnected by the client after being active for the maximum allowed amount of time.</td><td></td><td>TLS_CLIENT,DURATION,CLIENT_CERT</td></tr><tr><td>TLS_A2_FR_09</td><td>This test verifies that compression is not offered and cannot be used in a connection.</td><td></td><td>TLS_CLIENT,NO_COMPRESSION,CLIENT_CERTTLS_1.2</td></tr></table>

<!-- page: 27 -->

<table><tr><td>ID</td><td>Purpose</td><td>Instruction</td><td>Profiles</td></tr><tr><td>TLS_A2_FR_10</td><td>Positive test verifying the session resumption through the Session ID.</td><td></td><td>TLS_CLIENT,CLIENT_CERT,SESSION_ID,TLS_1.2</td></tr><tr><td>TLS_A2_FR_11</td><td>Positive test verifying the session resumption through the Session Ticket.</td><td></td><td>TLS_CLIENT,CLIENT_CERT,SESSION_TICKET</td></tr><tr><td>TLS_A2_FR_12_T</td><td>This test verifies the behaviour of the DUT if the server chooses not to resume the session.</td><td>The test MUST be repeated for every session resumption mechanism supported by the DUT (i.e. Session ID, Session Ticket or both).</td><td>TLS_CLIENT,CLIENT_CERT,TLS_1.2,STOP_RESUMPTION</td></tr><tr><td>TLS_A2_FR_13</td><td>Positive test verifying the value for gmt_unix_time in ClientHello to be random.</td><td></td><td>TLS_CLIENT,CLIENT_CERT,RANDOM_TIME,TLS_1.2</td></tr></table>

Table 29: List of test cases in Module A2_FR

# 6.2.2.3 Module A2_CH – Certificate Handling

These tests validate correct certificate handling of the DUT.

<table><tr><td>ID</td><td>Purpose</td><td>Instruction</td><td>Profiles</td></tr><tr><td>TLS_A2_CH_01</td><td>The test case verifies the correct behaviour of the DUT in case the server sends a certificate with an invalid signature.</td><td></td><td>TLS_CLIENT, SERVER_CERT, CLIENT_CERT, SKIP_CHAIN_VALIDN</td></tr><tr><td>TLS_A2_CH_02</td><td>The test case verifies the correct behaviour of the DUT in case the server sends an expired certificate.</td><td></td><td>TLS_CLIENT, SERVER_CERT, CLIENT_CERT</td></tr><tr><td>TLS_A2_CH_03</td><td>The test case verifies the correct behaviour of the DUT in case the server sends a certificate that does not match the domain the DUT wanted to connect to. The SubjectAltName of type dNSName in the host certificate does not match with the server&#x27;s host name.</td><td></td><td>TLS_CLIENT, SERVER_CERT, CLIENT_CERT</td></tr><tr><td>TLS_A2_CH_04</td><td>The test case verifies the correct behaviour of the DUT in case the server sends a corrupt certificate.</td><td></td><td>TLS_CLIENT, SERVER_CERT, CLIENT_CERT</td></tr><tr><td>TLS_A2_CH_05</td><td>This test verifies the behaviour of the DUT when receiving an OCSPResponse that reveals that the server certificate is revoked.</td><td></td><td>TLS_CLIENT, SERVER_CERT, OCSP_STAPLING, CLIENT_CERT</td></tr><tr><td>TLS_A2_CH_</td><td>This test case checks the behaviour</td><td>Depending on the client&#x27;s</td><td>TLS_CLIENT,</td></tr></table>

<!-- page: 28 -->

<table><tr><td>ID</td><td>Purpose</td><td>Instruction</td><td>Profiles</td></tr><tr><td>06_T</td><td>of the DUT in case the server offers a TLS server certificate based on not conforming domain parameters.</td><td>capabilities, the test MUST be repeated for DSA, RSA and ECDSA based certificates [CERT_SHORT_KEY].</td><td>SERVER_CERT, CLIENT_CERT</td></tr><tr><td>TLS_A2_CH_07</td><td>The test case verifies the correct behaviour of the DUT in case the server sends a certificate that does not match the domain the DUT wanted to connect to. The common name of the host certificate does not match with the server&#x27;s host name.</td><td></td><td>TLS_CLIENT, SERVER_CERT, CLIENT_CERT, NO_SAN</td></tr><tr><td>TLS_A2_CH_08</td><td>This test verifies the behaviour of the DUT in case the server presents a certificate that uses an unsupported signature algorithm.</td><td></td><td>TLS_CLIENT, SERVER_CERT, CLIENT_CERT</td></tr><tr><td>TLS_A2_CH_09</td><td>This test verifies the behaviour of the DUT when retrieving a CRL revealing that the server certificate is revoked.</td><td></td><td>TLS_CLIENT, SERVER_CERT, CLIENT_CERT</td></tr><tr><td>TLS_A2_CH_10_T</td><td>This test verifies that the offered “signature_algorithm_cert” extension matches the declaration in the ICS. Furthermore, a TLS connection is possible. The test uses the signature algorithm and hash function [SIG_ALGORITHM_CERT].</td><td>The test MUST be repeated for all supported signature algorithms [SIG_ALGORITHM_CERT].</td><td>TLS_CLIENT, SERVER_CERT, TLS_1.3, CLIENT_CERT</td></tr></table>

Table 30: List of test cases in Module A2_CH

# 6.3 Module B – Tests for TLS Servers

## 6.3.1 Module B1 – Tests for TLS Servers without Client Authentication

In the following test cases the DUT acts as the TLS server and the system of the test operator as the TLS client. For each test, the operator has to connect to the server and evaluate the result. This module tests the behaviour in case no client authentication is used.

### 6.3.1.1 Module B1_GP – General Parameters

These tests validate the general support of parameters required in [TR-03116].

<!-- page: 29 -->

<table><tr><td>ID</td><td>Purpose</td><td>Instruction</td><td>Profiles</td></tr><tr><td>TLS_B1_GP_01_T</td><td>This positive test evaluates the ability of the DUT to establish a TLS connection with valid parameters. The test is carried out for the TLS version [TLS_VERSION] and the cipher suite [CIPHERSUITE].</td><td>The test MUST be repeated for each combination of TLS version [TLS_VERSION] and non-ECC algorithm [CIPHERSUITE] supported by the DUT for incoming TLS connections.</td><td>TLS_SERVER, NO_CLIENT_CERT</td></tr><tr><td>TLS_B1_GP_02</td><td>This test verifies that the connection is not established if the client offers only cipher suites that are not listed in the ICS.</td><td></td><td>TLS_SERVER, NO_CLIENT_CERT</td></tr><tr><td>TLS_B1_GP_03_T</td><td>This positive test verifies that the DUT supports the signature algorithms extension. The test uses the signature algorithm and hash function [SIG_ALGORITHM].</td><td>The test MUST be repeated for each signature algorithm [SIG_ALGORITHM] supported by the DUT according to the ICS.</td><td>TLS_SERVER, NO_CLIENT_CERT</td></tr><tr><td>TLS_B1_GP_04</td><td>This test ensures that the connection is not established if the client offers only elliptic curve cipher suites and unsupported curves according to the ICS.</td><td></td><td>TLS_SERVER, ECC, NO_CLIENT_CERT</td></tr><tr><td>TLS_B1_GP_05_T</td><td>This test verifies that no downgrade to a TLS version that is not supported according to the ICS is possible.</td><td>The test MUST be repeated for each TLS version unsupported by the DUT according to the ICS (cf. Table 20).</td><td>TLS_SERVER, NO_CLIENT_CERT</td></tr><tr><td>TLS_B1_GP_06</td><td>This positive test verifies that the DUT offers a DHE group with a prime of a sufficient length.</td><td></td><td>TLS_SERVER, FFDHE, NO_CLIENT_CERT</td></tr><tr><td>TLS_B1_GP_07_T</td><td>This positive test evaluates the ability of the DUT to establish a TLS connection with valid parameters using named DHE groups and PFS. The test is carried out for the TLS version [TLS_VERSION], the PFS-cipher suite [CIPHERSUITE] and the domain parameters [GROUP].</td><td>The test MUST be repeated for each combination of TLS version [TLS_VERSION], PFS algorithm [CIPHERSUITE] using DHE and DHE parameters [GROUP] supported by the DUT for incoming TLS connections.</td><td>PFS, TLS_SERVER, SUPP_GROUPS, NO_CLIENT_CERT</td></tr><tr><td>TLS_B1_GP_08</td><td>This test verifies that the connection is not established if the client indicates only signature algorithms during the handshake that do not meet the requirements of the application.</td><td></td><td>TLS_SERVER, TLS_1.2, NO_CLIENT_CERT</td></tr></table>

<!-- page: 30 -->

<table><tr><td>ID</td><td>Purpose</td><td>Instruction</td><td>Profiles</td></tr><tr><td>TLS_B1_GP_09</td><td>This positive test evaluates the ability of the DUT to select a stronger cipher suite given a choice.</td><td></td><td>TLS_SERVER, NO_CLIENT_CERT, INTERIM_SUITES_SRV, TLS_1.2</td></tr></table>

Table 31: List of test cases in Module B1_GP

# 6.3.1.2 Module B1_FR – Further Requirements

These tests validate support of additional requirements resulting from [TR-03116].

<table><tr><td>ID</td><td>Purpose</td><td>Instruction</td><td>Profiles</td></tr><tr><td>TLS_B1_FR_01_T</td><td>These test cases verify that the Encrypt then MAC extension is used if the clients offers it. The test is carried out for the TLS version [TLS_VERSION] and the CBC-based cipher suite [CIPHERSUITE].</td><td>The test MUST be repeated for each combination of TLS version [TLS_VERSION], PFS algorithm [CIPHERSUITE] using ECDHE and elliptic curve domain parameters [GROUP] supported by the DUT for incoming TLS connections.</td><td>TLS_SERVER, ENC_THEN_MAC, NO_CLIENT_CERT, TLS_1.2</td></tr><tr><td>TLS_B1_FR_02_T</td><td>This test case checks that the Truncated HMAC extension is not selected by the DUT.</td><td>The test MUST be repeated for each combination of TLS version [TLS_VERSION] and CBC-based cipher suites [CIPHERSUITE] supported by the DUT for incoming TLS connections.</td><td>TLS_SERVER, NO_TRUNC_HMAC, NO_CLIENT_CERT, TLS_1.2</td></tr><tr><td>TLS_B1_FR_03</td><td>This test case checks the server certificate used by the DUT. In particular, the domain name and the signature are verified.</td><td></td><td>TLS_SERVER, SERVER_CERT, NO_CLIENT_CERT</td></tr><tr><td>TLS_B1_FR_04</td><td>This test case checks the server certificate used by the DUT. The server certificate must be signed by a CA certified according to [TR-03145].</td><td></td><td>TLS_SERVER, SERVER_CERT, CERTIFIED_CA, NO_CLIENT_CERT</td></tr><tr><td>TLS_B1_FR_05</td><td>This test verifies that it is not possible to re-establish a TLS connection that is older than the maximum allowed amount of time.</td><td></td><td>TLS_SERVER, DURATION, NO_CLIENT_CERT, TLS_1.2</td></tr><tr><td>TLS_B1_FR_06</td><td>This positive test case verifies that the DUT supports OCSP stapling.</td><td></td><td>TLS_SERVER, OCSP_STAPLING, NO_CLIENT_CERT</td></tr><tr><td>TLS_B1_FR_07</td><td>This test verifies the correct behaviour of the DUT if the client wants to use heartbeats.</td><td></td><td>TLS_SERVER, NO_HEARTBEAT, NO_CLIENT_CERT</td></tr></table>

<!-- page: 31 -->

<table><tr><td>ID</td><td>Purpose</td><td>Instruction</td><td>Profiles</td></tr><tr><td>TLS_B1_FR_08</td><td>This test verifies the correct behaviour of the DUT if the client sends heartbeat messages.</td><td></td><td>TLS_SERVER, NO_HEARTBEAT, NO_CLIENT_CERT</td></tr><tr><td>TLS_B1_FR_09</td><td>This test verifies the correct behaviour of the DUT in case the client tries to renegotiate the parameters.</td><td></td><td>TLS_SERVER, NO_RENEGOTIATION, NO_CLIENT_CERT TLS_1.2</td></tr><tr><td>TLS_B1_FR_10_T</td><td>This positive test verifies the behaviour of the DUT when a correct PSK is used. The test is carried out for the TLS version [TLS_VERSION] and the PSK cipher suite [CIPHERSUITE].</td><td>The test MUST be repeated for all TLS versions [TLS_VERSION] and PSK cipher suites [CIPHERSUITE] listed in the ICS of the DUT.</td><td>TLS_SERVER, PSK, NO_CLIENT_CERT, TLS_1.2</td></tr><tr><td>TLS_B1_FR_11</td><td>This test verifies that the Extended-Master-Secret extension is selected and can be used in a connection when it is offered by the client.</td><td></td><td>TLS_SERVER, EXT_MASTER_SECRET, NO_CLIENT_CERT TLS_1.2</td></tr><tr><td>TLS_B1_FR_12</td><td>This test case checks that compression is not selected by the DUT.</td><td></td><td>TLS_SERVER, NO_COMPRESSION, NO_CLIENT_CERT, TLS_1.2</td></tr><tr><td>TLS_B1_FR_13</td><td>This tests verifies that it is not possible to keep a TLS connection alive for more than the maximum allowed amount of time.</td><td></td><td>TLS_SERVER, DURATION, NO_CLIENT_CERT</td></tr><tr><td>TLS_B1_FR_14</td><td>This test verifies the behaviour of the DUT when an incorrect PSK is used.</td><td></td><td>TLS_SERVER, PSK, NO_CLIENT_CERT, TLS_1.2</td></tr><tr><td>TLS_B1_FR_15</td><td>This tests verifies that it is possible to perform session resumption via Session ID for the sessions which are not older than the maximum allowed amount of time.</td><td></td><td>TLS_SERVER, SESSION_ID, NO_CLIENT_CERT, TLS_1.2</td></tr><tr><td>TLS_B1_FR_16</td><td>This tests verifies that it is possible to perform session resumption via Session Ticket for the sessions which are not older than the maximum allowed amount of time.</td><td></td><td>TLS_SERVER, SESSION_TICKET, NO_CLIENT_CERT</td></tr><tr><td>TLS_B1_FR_17</td><td>This test case checks that the early data is not used by the DUT.</td><td></td><td>TLS_SERVER, NO_CLIENT_CERT, TLS_1.3</td></tr></table>

Table 32: List of test cases in Module B1_FR

<!-- page: 32 -->

# 6.3.2 Module B2 – Tests for TLS Servers with Client Authentication

In the following test cases the DUT acts as the TLS server and the system of the test operator as the TLS client. For each test, the operator has to connect to the server and evaluates the result. This module tests the behaviour in case client authentication is used.

## 6.3.2.1 Module B2_GP – General Parameters

These tests validate the general support of parameters required in [TR-03116].

<table><tr><td>ID</td><td>Purpose</td><td>Instruction</td><td>Profiles</td></tr><tr><td>TLS_B2_GP_01_T</td><td>This positive test evaluates the ability of the DUT to establish a TLS connection with valid parameters. The test is carried out for the TLS version [TLS_VERSION] and the cipher suite [CIPHERSUITE].</td><td>The test MUST be repeated for each TLS version [TLS_VERSION] and non-ECC algorithm [CIPHERSUITE] combination supported by the DUT for incoming TLS connections.</td><td>TLS_SERVER, CLIENT_CERT</td></tr><tr><td>TLS_B2_GP_02</td><td>This test verifies that the connection is not established if the client offers only cipher suites that are not listed in the ICS.</td><td></td><td>TLS_SERVER, CLIENT_CERT</td></tr><tr><td>TLS_B2_GP_03_T</td><td>This positive test verifies that the DUT supports the signature algorithms extension. The test uses the signature algorithm and hash function [SIG_ALGORITHM].</td><td>The test MUST be repeated for each signature algorithm [SIG_ALGORITHM] supported by the DUT according to the ICS.</td><td>TLS_SERVER, CLIENT_CERT</td></tr><tr><td>TLS_B2_GP_04</td><td>This test ensures that the connection is not established if the client offers only elliptic curve cipher suites and unsupported curves according to the ICS.</td><td></td><td>TLS_SERVER, ECC, CLIENT_CERT</td></tr><tr><td>TLS_B2_GP_05_T</td><td>This test verifies that no downgrade to a TLS version that is not supported according to the ICS is possible.</td><td>The test MUST be repeated for each TLS version unsupported by the DUT according to the ICS (cf. Table 20).</td><td>TLS_SERVER, CLIENT_CERT</td></tr><tr><td>TLS_B2_GP_06</td><td>This positive test verifies that the DUT offers a DHE group with a prime of a sufficient length.</td><td></td><td>TLS_SERVER, FFDHE, CLIENT_CERT</td></tr><tr><td>TLS_B2_GP_07_T</td><td>This positive test evaluates the ability of the DUT to establish a TLS connection with valid parameters using named DHE groups and PFS. The test is carried out for the TLS version [TLS_VERSION], the PFS-cipher suite [CIPHERSUITE] and the domain parameters [GROUP].</td><td>The test MUST be repeated for each combination of TLS version [TLS_VERSION], PFS algorithm [CIPHERSUITE] using DHE and DHE parameters [GROUP] supported by the DUT for</td><td>PFS, TLS_SERVER, SUPP_GROUPS, CLIENT_CERT</td></tr></table>

<!-- page: 33 -->

<table><tr><td>ID</td><td>Purpose</td><td>Instruction</td><td>Profiles</td></tr><tr><td></td><td></td><td>incoming TLS connections.</td><td></td></tr><tr><td>TLS_B2_GP_08</td><td>This test verifies that the connection is not established if the client indicates only signature algorithms during the handshake that do not meet the requirements of the application.</td><td></td><td>TLS_SERVER,TLS_1.2,CLIENT_CERT</td></tr><tr><td>TLS_B2_GP_09_T</td><td>This positive test verifies that the DUT supports the &quot;signature_algorithms_cert&quot; extension. The test uses the signature algorithm and hash function [SIG_ALGORITHM_CERT].</td><td>The test MUST be repeated for each signature algorithm [SIG_ALGORITHM_CERT] supported by the DUT according to the ICS.</td><td>TLS_SERVER,CLIENT_CERT,TLS_1.3,</td></tr><tr><td>TLS_B2_GP_10</td><td>This positive test evaluates the ability of the DUT to select a stronger cipher suite given a choice.</td><td></td><td>TLS_SERVER,CLIENT_CERT,INTERIM_SUITES_SRV,TLS_1.2</td></tr></table>

Table 33: List of test cases in Module B2_GP

# 6.3.2.2 Module B2_FR – Further Requirements

These tests validate support of additional requirements resulting from [TR-03116].

<table><tr><td>ID</td><td>Purpose</td><td>Instruction</td><td>Profiles</td></tr><tr><td>TLS_B2_FR_01_T</td><td>These test cases verify that the Encrypt then MAC extension is used if the client offers it. The test is carried out for the TLS version [TLS_VERSION] and the CBC-based cipher suite [CIPHERSUITE].</td><td>The test MUST be repeated for each combination of TLS version [TLS_VERSION], PFS algorithm [CIPHERSUITE] using ECDHE and elliptic curve domain parameters [GROUP] supported by the DUT for incoming TLS connections.</td><td>TLS_SERVER, ENC_THEN_MAC, CLIENT_CERT, TLS_1.2</td></tr><tr><td>TLS_B2_FR_02_T</td><td>This test case checks that the Truncated HMAC extension is not selected by the DUT.</td><td>The test MUST be repeated for each combination of TLS version [TLS_VERSION] and CBC-based cipher suites [CIPHERSUITE] supported by the DUT for incoming TLS connections.</td><td>TLS_SERVER, NO_TRUNC_HMAC, CLIENT_CERT, TLS_1.2</td></tr><tr><td>TLS_B2_FR_03</td><td>This test case checks the server certificate used by the DUT. In particular, the domain name and the signature are verified.</td><td></td><td>TLS_SERVER, SERVER_CERT, CLIENT_CERT</td></tr></table>

<!-- page: 34 -->

<table><tr><td>ID</td><td>Purpose</td><td>Instruction</td><td>Profiles</td></tr><tr><td>TLS_B2_FR_04</td><td>This test case checks the server certificate used by the DUT. The server certificate must be signed by a CA certified according to [TR-03145].</td><td></td><td>TLS_SERVER, SERVER_CERT, CERTIFIED_CA, CLIENT_CERT</td></tr><tr><td>TLS_B2_FR_05</td><td>This test verifies that it is not possible to re-establish a TLS connection that is older than the maximum allowed amount of time.</td><td></td><td>TLS_SERVER, DURATION, CLIENT_CERT, TLS_1.2</td></tr><tr><td>TLS_B2_FR_06</td><td>This positive test case verifies that the DUT supports OCSP stapling.</td><td></td><td>TLS_SERVER, OCSP_STAPLING, CLIENT_CERT</td></tr><tr><td>TLS_B2_FR_07</td><td>This test verifies the correct behaviour of the DUT if the client wants to use heartbeats.</td><td></td><td>TLS_SERVER, NO_HEARTBEAT, CLIENT_CERT</td></tr><tr><td>TLS_B2_FR_08</td><td>This test verifies the correct behaviour of the DUT if the client sends heartbeat messages.</td><td></td><td>TLS_SERVER, NO_HEARTBEAT, CLIENT_CERT</td></tr><tr><td>TLS_B2_FR_09</td><td>This test verifies the correct behaviour of the DUT in case the client tries to renegotiate the parameters.</td><td></td><td>TLS_SERVER, NO_RENEGOTIATION, CLIENT_CERT TLS_1.2</td></tr><tr><td>TLS_B2_FR_10</td><td>This test verifies that the Extended-Master-Secret extension is selected and can be used in a connection when it is offered by the client.</td><td></td><td>TLS_SERVER, EXT_MASTER_SECRET, CLIENT_CERT TLS_1.2</td></tr><tr><td>TLS_B2_FR_11</td><td>The test case verifies the correct behaviour of the DUT in case the client sends a certificate with an invalid signature.</td><td></td><td>TLS_SERVER, CLIENT_CERT</td></tr><tr><td>TLS_B2_FR_12</td><td>This test case checks that compression is not selected by the DUT.</td><td></td><td>TLS_SERVER, NO_COMPRESSION, CLIENT_CERT, TLS_1.2</td></tr><tr><td>TLS_B2_FR_13</td><td>This tests verifies that it is not possible to keep a TLS connection alive for more than the maximum allowed amount of time.</td><td></td><td>TLS_SERVER, DURATION, CLIENT_CERT</td></tr><tr><td>TLS_B2_FR_14</td><td>This test verifies the behaviour of the DUT when an incorrect PSK is used.</td><td></td><td>TLS_SERVER, PSK, CLIENT_CERT, TLS_1.2</td></tr><tr><td>TLS_B2_FR_15</td><td>This tests verifies that it is possible to perform session resumption via Session ID for the sessions which are not older than the maximum allowed amount of time.</td><td></td><td>TLS_SERVER, SESSION_ID, CLIENT_CERT, TLS_1.2</td></tr></table>

<!-- page: 35 -->

<table><tr><td>ID</td><td>Purpose</td><td>Instruction</td><td>Profiles</td></tr><tr><td>TLS_B2_FR_16</td><td>This tests verifies that it is possible to perform session resumption via Session Ticket for the sessions which are not older than the maximum allowed amount of time.</td><td></td><td>TLS_SERVER, SESSION_TICKET, CLIENT_CERT</td></tr><tr><td>TLS_B2_FR_17</td><td>This test case checks that the early data is not used by the DUT.</td><td></td><td>TLS_SERVER, CLIENT_CERT, TLS_1.3</td></tr><tr><td>TLS_B2_FR_18</td><td>This test checks the behaviour of the DUT in case TLS client authentication fails. The client does not send a client certificate during the handshake.</td><td></td><td>TLS_SERVER, SERVER_CERT, CLIENT_CERT</td></tr></table>

Table 34: List of test cases in Module B2_FR

<!-- page: 36 -->

# References

[TR-03116] BSI, Technische Richtlinie TR-03116 Kryptographische Vorgaben für Projekte der Bundesregierung

[TR-03145] BSI, BSI TR-03145 Secure Certification Authority operation

[RFC4279] IETF, Pre-Shared Key Ciphersuites for Transport Layer Security (TLS)
