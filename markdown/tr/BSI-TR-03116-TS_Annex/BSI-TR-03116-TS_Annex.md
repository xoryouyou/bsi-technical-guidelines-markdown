---
source: "tr/BSI-TR-03116-TS_Annex.pdf"
doc: "BSI-TR-03116-TS_Annex"
pages: 18
sha256: "2e5b050b7e171f3179d70a0c2e97658e4bb028800f72962a4a1937abda1d44ae"
converter: "baidu/Unlimited-OCR-2 (transformers 4.57.1, revision 5632329a32e1)"
figures: 1
converted: 2026-12-06
---

## Inhaltsverzeichnis

- [Mapping of application-specific requirements](#mapping-of-application-specific-requirements)
- [Important Notice:](#important-notice)
- [2.1 TLS Clients according to TR-03116-4](#2-1-tls-clients-according-to-tr-03116-4)
- [2.2.1 Application Specific Inspection Instructions](#2-2-1-application-specific-inspection-instructions)
- [2.2.2 Profiles](#2-2-2-profiles)
- [2.3.1 Application Specific Inspection Instructions](#2-3-1-application-specific-inspection-instructions)
- [2.3.2 Profiles](#2-3-2-profiles)
- [2.3.3 ICS](#2-3-3-ics)
- [2.4.1 Application Specific Inspection Instructions](#2-4-1-application-specific-inspection-instructions)
- [2.4.2 Profiles](#2-4-2-profiles)
- [2.6.1 Application Specific Inspection Instructions](#2-6-1-application-specific-inspection-instructions)
- [2.6.2 Profiles](#2-6-2-profiles)
- [2.6.3 ICS](#2-6-3-ics)

<!-- page: 0 -->

# Annex to BSI TR-03116-TS

## Mapping of application-specific requirements

Version 1.1

15. May 2023

![Figure](images/image_000000_c3018be33584c6c7.png)

<!-- page: 1 -->

Federal Office for Information Security

Post Box 20 03 63

D-53133 Bonn

Phone: +49 22899 9582-0

E-Mail: eid@bsi.bund.de

Internet: https://www.bsi.bund.de

© Federal Office for Information Security 2023

<!-- page: 2 -->

# Table of Contents

1 Introduction......5

2 Example Applications....6

Important Notice: 6

2.1 TLS Clients according to TR-03116-4....6

2.1.1 Application Specific Inspection Instructions....6

2.1.2 Profiles....6

2.1.3 ICS....7

2.2 TLS Servers according to TR-03116-4....7

2.2.1 Application Specific Inspection Instructions....7

2.2.2 Profiles....7

2.2.3 ICS....8

2.3 eID-Client....8

2.3.1 Application Specific Inspection Instructions....8

2.3.2 Profiles....9

2.3.3 ICS....9

2.4 eID-Server....10

2.4.1 Application Specific Inspection Instructions....10

2.4.2 Profiles....10

2.4.3 ICS....12

2.5 TLS according to TR-03116-3 (Smart Metering)....13

2.5.1 Application Specific Inspection Instructions....13

2.5.2 Profiles....14

2.5.3 ICS....16

2.6 E-Mail-Trsp....17

2.6.1 Application Specific Inspection Instructions....17

2.6.2 Profiles....17

2.6.3 ICS....17

References....19

# Tables

Table 1: General TLS client profiles....7

Table 2: General TLS server profiles....7

Table 3: eID-Client Profiles for the TLS-1-2 interface....9

Table 4: eID-Client Profiles for the TLS-2 interface....9

Table 5: ICS data for eID-Clients....9

Table 6: eID-Server Profiles for the eID-Interface....10

Table 7: eID-Server Profiles for the SAML interface....11

Table 8: eID-Server Profiles for the eCard-API interface (PSK based)....11

Table 9: eID-Server Profiles for the eCard-API interface (non-PSK based)....11

Table 10: eID-Server Profiles for the eIDAS-MW interface....11

Table 11: ICS data for eID-Servers....12

Table 12: TLS server profiles for the HAN interface according to TR-03116-3....13

Table 13: TLS server profiles for the LMN interface according to TR-03116-3....13

Table 14: TLS client profiles for the WAN interface according to TR-03116-3....14

Table 15: TLS client profiles for the HAN interface according to TR-03116-3....14

Table 16: TLS client profiles for the LMN interface according to TR-03116-3....14

Table 17: ICS data for Smart Metering....15

<!-- page: 3 -->

Table 18: E-Mail-Trsp TLS server profiles....16

Table 19: E-Mail-Trsp TLS client profiles....16

Table 20: ICS data for E-Mail-Trsp....17

<!-- page: 4 -->

# 1 Introduction

[TR-03116-TS] provides test cases to assess the conformity of a TLS implementation. These test cases that can be used by applications in order to test the TLS configuration according to application-specific requirements based on [TR-03116]. This allows application-specific conformity tests to concentrate on the application specific functionality and skip the definition of TLS tests.

If the TLS capability of an application is to be tested, the existing test cases from [TR-03116-TS] can be referenced. In other words, the test specification for a particular application can be designed as follows:

1. Identify the different application specific inspection instructions.

2. Identify the relevant test profiles and refer to the relevant test cases from [TR-03116-TS], instead of specifying new test cases from scratch.

This document covers the second point. For that purpose, it provides an explanation of how the identification of the relevant test profiles can be conducted and lists some examples, currently for the following applications:

• TLS clients and servers according to part 4 of [TR-03116],

• eID clients according to [TR-03124-1],

• eID servers according to [TR-03130-1],

• Smart Metering applications according part 3 of [TR-03116] and

• E-Mail-Trsp according to [TR-03108-1].

Please note that this document is not meant to modify any application-specific requirements, e.g. as defined by other Technical Guidelines. The given approach may only be applied in a particular application, if this is specified by the relevant application-specific requirements.

Given this, the decision on the applicability of a particular TLS test case is made based on the specific application at hand. E.g. if the application acts as a TLS client, the client specific profiles must be selected, activating the respective test cases. The same applies to the TLS servers. Some applications even act as both, TLS client and TLS server at the same time which means both these profiles must be activated.

To the contrary, if some test cases should not be applied (e.g. TLS server test cases must not be applied to a TLS client), the affected profile is deactivated. The tests for other TLS capabilities are activated or deactivated in the same way through profiles.

Therefore, in order to execute the TLS test cases, each application (e.g. eID-Client, eID-Server, Smart Metering, E-Mail-Trsp, etc.) must specify which profiles are applicable for it. Additionally, the respective ICS data necessary for the tests must be provided.

<!-- page: 5 -->

# 2 Example Applications

This chapter identifies necessary profiles and ICS data for selected example applications. Hereby, it helps to prepare the necessary test cases to be applied.

Please note that there are specific applications mentioned here as well as general TLS client and server. The latter do not regard some application specific requirements, but rather describe generic requirements for further scenarios not explicitly listed here. Therefore please always use the specific applications when possible. If none are given, please fall back to general TLS client and server sections accordingly.

Please note that the descriptions do not mean to modify application-specific (test-)requirements. However, the given approach could be applied if specified by the relevant application-specific requirements.

## Important Notice:

When evaluating a device under test (DUT) whose type of application comes with application specific inspection instructions, following these instructions is mandatory while testing. Test cases classified as ‘PASSED’ while only assessing them according to the generic test case description have to be classified as ‘FAILED’ if the additional requirements posed by the inspection instructions are not met. A test laboratory should flag those tests as ‘FAILED WITH COMMENTS’ or another status indicating failure caused by additional requirements.

While evaluating a DUT, it is of utmost importance that the test laboratory assures all application specific inspection instructions are taken into account.

## 2.1 TLS Clients according to TR-03116-4

This section describes a common TLS client according to part 4 of [TR-03116] which does not necessarily adhere to any additional application specific requirements.

### 2.1.1 Application Specific Inspection Instructions

By definition, for general TLS client applications, no deviations from part 4 of [TR-03116] apply.

### 2.1.2 Profiles

The following profiles are applicable for general TLS clients according to part 4 of [TR-03116](see Table 1).

<!-- page: 6 -->

<table><tr><td>Mandatory Profiles</td><td>Recommended/Additional Profiles</td></tr><tr><td>DURATION</td><td>CERTIFIED_CA</td></tr><tr><td>TLS_1.2</td><td>CHECK_CERTS</td></tr><tr><td>TLS_CLIENT</td><td>CLIENT_CERT</td></tr><tr><td></td><td>ENC_THEN_MAC</td></tr><tr><td></td><td>NO_CLIENT_CERT</td></tr><tr><td></td><td>NO_COMPRESSION</td></tr><tr><td></td><td>NO_HEARTBEAT</td></tr><tr><td></td><td>NO_TRUNC_HMAC</td></tr><tr><td></td><td>OCSP_STAPLING</td></tr><tr><td></td><td>PFS</td></tr><tr><td></td><td>SESSION_ID</td></tr><tr><td></td><td>SESSION_TICKET</td></tr><tr><td></td><td>SUPP_GROUPS</td></tr><tr><td></td><td>TLS_1.3</td></tr></table>

Table 1: General TLS client profiles

# 2.1.3 ICS

In order to conduct the TLS tests, the vendor must provide the following ICS data from [TR-03116-TS].

Mandatory ICS data:

• Section 3.1 Application under Test

• Section 3.2 Profiles

• Section 3.3 Supported Cryptography

• Section 3.6 Connection Timeout

Additional ICS data:

• Section 3.4 Information on [TR-03145] Certification

• Section 3.7 0-RTT Data

• Section 3.8 TLS Certificates

# 2.2 TLS Servers according to TR-03116-4

This section describes a common TLS server according to part 4 of [TR-03116] which does not adhere to any additional application specific requirements.

## 2.2.1 Application Specific Inspection Instructions

By definition, for general TLS server applications, no deviations from part 4 of [TR-03116] apply.

## 2.2.2 Profiles

The following profiles are applicable for general TLS servers (see Table 2).

<table><tr><td>Mandatory Profiles</td><td>Recommended/Additional Profiles</td></tr><tr><td>CHECK_CERTS DURATION</td><td>CERTIFIED_CA CLIENT_CERT</td></tr></table>

<!-- page: 7 -->

<table><tr><td>ECC</td><td>NO_CLIENT_CERT</td></tr><tr><td>ENC_THEN_MAC</td><td>NO_COMPRESSION</td></tr><tr><td>INTERIM_SUITES_SRV</td><td>NO_HEARTBEAT</td></tr><tr><td>OCSP_STAPLING</td><td>NO_RENEGOTIATION</td></tr><tr><td>SERVER_CERT</td><td>NO_TRUNC_HMAC</td></tr><tr><td>SUPP_GROUPS</td><td>PFS</td></tr><tr><td>TLS_1.2</td><td>SESSION_ID</td></tr><tr><td>TLS_SERVER</td><td>SESSION_TICKET</td></tr><tr><td></td><td>TLS_1.3</td></tr></table>

Table 2: General TLS server profiles

# 2.2.3 ICS

In order to conduct the TLS tests, the vendor must provide the following ICS data from[TR-03116-TS].

Mandatory ICS data:

• Section 3.1 Application under Test

• Section 3.2 Profiles

• Section 3.3 Supported Cryptography

• Section 3.6 Connection Timeout

• Section 3.8 TLS Certificates

Additional ICS data:

• Section 3.4 Information on [TR-03145] Certification

• Section 3.7 0-RTT Data

# 2.3 eID-Client

## 2.3.1 Application Specific Inspection Instructions

The eID-Client application is defined in [TR-03124-1]. For the TLS part it relies on the definitions from part 4 of [TR-03116]. However, it specifies the following deviation from these requirements:

- The cipher suite TLS_RSA_PSK_WITH_AES_256_CBC_SHA MUST be supported for TLS-2 in the generic communication model.

- In case of TLS errors on the TLS-1-2 interface, the eID-Client running as a web server is expected to present an HTTP error code "404 Not Found" to the browser. This must be verified as an integral part of the test case. I.e. the test case fails if this error message is not presented.

Further, if the eID-Client profile HTTP_MESSAGES is selected, the eID-Client must include a meaningful human-readable error messages/descriptions into the body of the response.

- In case of TLS errors on the TLS-2 interface, the eID-Client is expected to redirect the browser to the RefreshAddress from the TC Token with the respective URL-Parameter. This must be verified as an integral part of the test case. I.e. the test case fails if no redirect occurred or the URL parameters were missing.

The expected parameters are described in [TR-03124-1] Section 2.5.4.2 “Redirecting the Caller to the eService”.

<!-- page: 8 -->

- The [TR-03124-1] requires several TLS channels to be established in specific order. For example the PSK channel can only be established after a previous non-PSK channel or even after a complete Online-Authentication. Therefore, direct testing of some channels might not be possible. In this case all preconditioned channels should be established first. The test suite MUST support this.

- The [TR-03124-1] further requires the hash values of the TLS certificates to be stored in the Certificate Description of the authentication terminal certificate. This requirement must be fulfilled in order to be able to perform the TLS test cases.

## 2.3.2 Profiles

The following profiles are applicable for eID-Clients for the TLS-1-2 interface (see Table 3).

<table><tr><td>Mandatory Profiles</td><td>Recommended/Additional Profiles</td></tr><tr><td>DURATION</td><td>SESSION_ID</td></tr><tr><td>NO_CLIENT_CERT</td><td>SESSION_TICKET</td></tr><tr><td>NO_SAN</td><td>TLS_1.3</td></tr><tr><td>PFS</td><td></td></tr><tr><td>SERVER_CERT</td><td></td></tr><tr><td>SKIP_CHAIN_VALIDN</td><td></td></tr><tr><td>STOP_RESUMPTION</td><td></td></tr><tr><td>TLS_1.2</td><td></td></tr><tr><td>TLS_CLIENT</td><td></td></tr></table>

Table 3: eID-Client Profiles for the TLS-1-2 interface

The following profiles are applicable for eID-Clients for the TLS-2 interface (see Table 4).

<table><tr><td>Mandatory Profiles</td><td>Recommended/Additional Profiles</td></tr><tr><td>DURATION</td><td>SESSION_ID</td></tr><tr><td>NO_CLIENT_CERT</td><td>SESSION_TICKET</td></tr><tr><td>NO_SAN</td><td></td></tr><tr><td>PSK</td><td></td></tr><tr><td>SERVER_CERT</td><td></td></tr><tr><td>SKIP_CHAIN_VALIDN</td><td></td></tr><tr><td>STOP_RESUMPTION</td><td></td></tr><tr><td>TLS_1.2</td><td></td></tr><tr><td>TLS_CLIENT</td><td></td></tr></table>

Table 4: eID-Client Profiles for the TLS-2 interface

## 2.3.3 ICS

In general, an eID-Client must be able to establish different TLS channels to its communication partners. According to [TR-03124-1], the channels TLS-1-2 or TLS-2 are possible. These might support different TLS parameters. Therefore, the [TR-03116-TS] ICS must be provided for each applicable channel separately according to Table 5.

Independent from the interfaces, the ICS Section 3.1 Application under Test must be provided for the application as a whole.

<table><tr><td>Communication Interface</td><td>Mandatory ICS Data</td><td>Additional ICS Data</td></tr><tr><td>TLS-1-2</td><td>Section 3.2 ProfilesSection 3.3 Supported</td><td>Section 3.7 0-RTT Data</td></tr></table>

<!-- page: 9 -->

<table><tr><td></td><td>CryptographySection 3.6 ConnectionTimeout</td><td></td></tr><tr><td>TLS-2</td><td>Section 3.2 ProfilesSection 3.3 SupportedCryptographySection 3.5 TLS with PSKCipher SuitesSection 3.6 ConnectionTimeout</td><td></td></tr></table>

Table 5: ICS data for eID-Clients

# 2.4 eID-Server

## 2.4.1 Application Specific Inspection Instructions

The eID-Server application is defined in [TR-03130-1]. For the TLS part it relies on the definitions from part 4 of [TR-03116]. However, it does not specify any deviations from those requirements for TLS.

From the practical perspective an eID-Server might require a correct Authentication Terminal certificate to be installed in order to offer its services. In this case, the default [CERT_ECARD_CV_TERM_1_A] and its certificate chain from [CERT_SET_1] should installed on the eID-Server. Please note that this certificate usually won't be used since Online Authentication is out of scope of the TLS test cases.

The successful connection establishment may additionally be tested by submitting the application message appropriate for the underlying interface (e.g. GET TC Token or POST AuthnRequest). The response MUST conform to [TR-03130-1], e.g. a TC Token in attached mode MUST NOT contain a PSK.

In case of a PSK based eCard-API interface communication, a valid Online-Authentication request must have been send to the eID-Server in order to activate the channel. The eID-Server has respectively responded either with a TC Token or with a useIDResponse, both including a SID and PSK.

## 2.4.2 Profiles

An eID-Server in general may be capable of serving multiple interfaces for different protocols (eID-Interface, SAML Interface or eIDAS Interface). Each interface may support its own specific TLS parameters. Therefore the profiles provided here are also interface specific.

For the eID-Interface profiles from Table 6 are to be used. They are applicable if the eID-Server profile SOAP_TLS is met.

<table><tr><td>Mandatory Profiles</td><td>Recommended/Additional Profiles</td></tr><tr><td>CHECK_CERTS</td><td>ECC</td></tr><tr><td>CLIENT_CERT</td><td>ENC_THEN_MAC</td></tr><tr><td>DURATION</td><td>SESSION_ID</td></tr><tr><td>INTERIM_SUITES_SRV</td><td>SESSION_TICKET</td></tr><tr><td>PFS</td><td>TLS_1.3</td></tr><tr><td>TLS_1.2</td><td></td></tr><tr><td>TLS_SERVER</td><td></td></tr></table>

Table 6: eID-Server Profiles for the eID-Interface

For the SAML interface profiles from Table 7 are to be used. They are applicable if the eID-Server profile SAML is met.

<!-- page: 10 -->

<table><tr><td>Mandatory Profiles</td><td>Recommended/Additional Profiles</td></tr><tr><td>CHECK_CERTS</td><td>ECC</td></tr><tr><td>DURATION</td><td>ENC_THEN_MAC</td></tr><tr><td>INTERIM_SUITES_SRV</td><td>SESSION_ID</td></tr><tr><td>NO_CLIENT_CERT</td><td>SESSION_TICKET</td></tr><tr><td>PFS</td><td>TLS_1.3</td></tr><tr><td>TLS_1.2</td><td></td></tr><tr><td>TLS_SERVER</td><td></td></tr></table>

Table 7: eID-Server Profiles for the SAML interface

The following profiles are applicable for the eCard-API interface for communication between an eID-Server and an eID-Client. The TLS channel used here can be PKS based or non-PSK based (Attached eID-Server), depending on the eID-Server profiles ESER_ATTACHED or EIDAS_MW.

The profiles in Table 8 are applicable for the PKS based eCard-API interface.

<table><tr><td>Mandatory Profiles</td><td>Recommended/Additional Profiles</td></tr><tr><td>CHECK_CERTS</td><td>ENC_THEN_MAC</td></tr><tr><td>DURATION</td><td>SESSION_ID</td></tr><tr><td>INTERIM_SUITES_SRV</td><td>SESSION_TICKET</td></tr><tr><td>NO_CLIENT_CERT</td><td></td></tr><tr><td>PSK</td><td></td></tr><tr><td>TLS_1.2</td><td></td></tr><tr><td>TLS_SERVER</td><td></td></tr></table>

Table 8: eID-Server Profiles for the eCard-API interface (PSK based)

The profiles in Table 9 are applicable for the non-PSK based eCard-API interface.

<table><tr><td>Mandatory Profiles</td><td>Recommended/Additional Profiles</td></tr><tr><td>CHECK_CERTS</td><td>ECC</td></tr><tr><td>DURATION</td><td>ENC_THEN_MAC</td></tr><tr><td>INTERIM_SUITES_SRV</td><td>SESSION_ID</td></tr><tr><td>NO_CLIENT_CERT</td><td>SESSION_TICKET</td></tr><tr><td>PFS</td><td>TLS_1.3</td></tr><tr><td>TLS_1.2</td><td></td></tr><tr><td>TLS_SERVER</td><td></td></tr></table>

Table 9: eID-Server Profiles for the eCard-API interface (non-PSK based)

If the eID-Server is working as eIDAS Middleware, then profile EIDAS_MW is met. In this case profiles from Table 10 are be used.

<table><tr><td>Mandatory Profiles</td><td>Recommended/Additional Profiles</td></tr><tr><td>CHECK_CERTS</td><td>ECC</td></tr><tr><td>DURATION</td><td>ENC_THEN_MAC</td></tr><tr><td>INTERIM_SUITES_SRV</td><td>SESSION_ID</td></tr><tr><td>NO_CLIENT_CERT</td><td>SESSION_TICKET</td></tr><tr><td>PFS</td><td>TLS_1.3</td></tr><tr><td>TLS_1.2</td><td></td></tr><tr><td>TLS_SERVER</td><td></td></tr></table>

Table 10: eID-Server Profiles for the eIDAS-MW interface

<!-- page: 11 -->

# 2.4.3 ICS

In general, an eID-Server can maintain multiple network interfaces. According to [TR-03130-1], the channels for eCard-API, SOAP interface and SAML interface are possible. These might support different TLS parameters. Therefore the [TR-03116-TS] ICS must be provided for each applicable channel separately according to Table 11.

Independent from the interfaces, the ICS Section 3.1 Application under Test must be provided for the application as a whole.

<table><tr><td>Communication Interface</td><td>Mandatory ICS Data</td><td>Additional ICS Data</td></tr><tr><td>eCard-API (PSK based)</td><td>Section 3.2 ProfilesSection 3.3 Supported CryptographySection 3.5 TLS with PSK Cipher SuitesSection 3.6 Connection TimeoutSection 3.8 TLS Certificates</td><td>Section 3.4 Information on [TR-03145] Certification</td></tr><tr><td>eCard-API (non-PSK based)</td><td>Section 3.2 ProfilesSection 3.3 Supported CryptographySection 3.6 Connection TimeoutSection 3.8 TLS Certificates</td><td>Section 3.4 Information on [TR-03145] CertificationSection 3.7 0-RTT Data</td></tr><tr><td>eID-Interface</td><td>Section 3.2 ProfilesSection 3.3 Supported CryptographySection 3.6 Connection TimeoutSection 3.8 TLS Certificates</td><td> Section 3.4 Information on [TR-03145] CertificationSection 3.7 0-RTT Data</td></tr><tr><td>SAML</td><td>Section 3.2 ProfilesSection 3.3 Supported CryptographySection 3.6 Connection TimeoutSection 3.8 TLS Certificates</td><td>Section 3.4 Information on [TR-03145] CertificationSection 3.7 0-RTT Data</td></tr><tr><td>eIDAS-MW</td><td>Section 3.2 ProfilesSection 3.3 Supported CryptographySection 3.6 Connection TimeoutSection 3.8 TLS Certificates</td><td> Section 3.4 Information on [TR-03145] CertificationSection 3.7 0-RTT Data</td></tr></table>

Table 11: ICS data for eID-Servers

# 2.5 TLS according to TR-03116-3 (Smart Metering)

Within the Smart Metering infrastructure, the communication infrastructure distinguishes between different interfaces. Depending on the particular interface, smartmeter gateways and communication partners act as TLS server or as TLS client.

<!-- page: 12 -->

# 2.5.1 Application Specific Inspection Instructions

The application specific crypto requirements are defined in part 3 of [TR-03116]. This also includes the definitions for TLS. The following parts are relevant for each interface:

- The WAN interface is described in Chapter 4 “TLS-Kommunikation im WAN”

- The HAN interface is described in Chapter 5 “TLS-Kommunikation im HAN”

- The LMN interface is described in Chapter 6 “TLS-Kommunikation im LMN”

For the further discussion on the interfaces, see [TR-03109-1].

# 2.5.2 Profiles

Since the test object can act as TLS server and TLS client, different profiles are applicable to these scenarios. Further, multiple network interfaces are defined for the Smart Metering application: WAN, HAN and LMN. Respectively, different profiles may apply to different interfaces. Consequently, profiles are also specified for each interface separately,

Tables 12-13 provide profiles for the TLS server part of each interface.

<table><tr><td>Mandatory Profiles</td><td>Recommended/Additional Profiles</td></tr><tr><td>CHECK_CERTS</td><td>ENC_THEN_MAC</td></tr><tr><td>CLIENT_CERT</td><td>EXT_MASTER_SECRET</td></tr><tr><td>DURATION</td><td>SESSION_ID</td></tr><tr><td>ECC</td><td>SESSION_TICKET</td></tr><tr><td>NO_COMPRESSION</td><td>TLS_1.3</td></tr><tr><td>NO_RENEGOTIATION</td><td></td></tr><tr><td>NO_TRUNC_HMAC</td><td></td></tr><tr><td>PFS</td><td></td></tr><tr><td>SERVER_CERT</td><td></td></tr><tr><td>TLS_1.2</td><td></td></tr><tr><td>TLS_SERVER</td><td></td></tr></table>

Table 12: TLS server profiles for the HAN interface according to TR-03116-3

<table><tr><td>Mandatory Profiles</td><td>Recommended/Additional Profiles</td></tr><tr><td>CHECK_CERTS</td><td>ENC_THEN_MAC</td></tr><tr><td>CLIENT_CERT</td><td>EXT_MASTER_SECRET</td></tr><tr><td>DURATION</td><td>SESSION_ID</td></tr><tr><td>ECC</td><td>SESSION_TICKET</td></tr><tr><td>NO_COMPRESSION</td><td>TLS_1.3</td></tr><tr><td>NO_RENEGOTIATION</td><td></td></tr><tr><td>NO_TRUNC_HMAC</td><td></td></tr><tr><td>PFS</td><td></td></tr><tr><td>SERVER_CERT</td><td></td></tr><tr><td>TLS_1.2</td><td></td></tr><tr><td>TLS_SERVER</td><td></td></tr></table>

Table 13: TLS server profiles for the LMN interface according to TR-03116-3

Respective TLS client profiles can be found in Table 14 - 16.

<!-- page: 13 -->

<table><tr><td>Mandatory Profiles</td><td>Recommended/Additional Profiles</td></tr><tr><td>CHECK_CERTS</td><td>ENC_THEN_MAC</td></tr><tr><td>CLIENT_CERT</td><td>EXT_MASTER_SECRET</td></tr><tr><td>DURATION</td><td>SESSION_ID</td></tr><tr><td>NO_COMPRESSION</td><td>SESSION_TICKET</td></tr><tr><td>NO_TRUNC_HMAC</td><td>TLS_1.3</td></tr><tr><td>PFS</td><td></td></tr><tr><td>RANDOM_TIME</td><td></td></tr><tr><td>SERVER_CERT</td><td></td></tr><tr><td>TLS_1.2</td><td></td></tr><tr><td>TLS_CLIENT</td><td></td></tr></table>

Table 14: TLS client profiles for the WAN interface according to TR-03116-3

<table><tr><td>Mandatory Profiles</td><td>Recommended/Additional Profiles</td></tr><tr><td>CHECK_CERTS</td><td>ENC_THEN_MAC</td></tr><tr><td>CLIENT_CERT</td><td>EXT_MASTER_SECRET</td></tr><tr><td>DURATION</td><td>SESSION_ID</td></tr><tr><td>NO_COMPRESSION</td><td>SESSION_TICKET</td></tr><tr><td>NO_TRUNC_HMAC</td><td>TLS_1.3</td></tr><tr><td>PFS</td><td></td></tr><tr><td>RANDOM_TIME</td><td></td></tr><tr><td>SERVER_CERT</td><td></td></tr><tr><td>TLS_1.2</td><td></td></tr><tr><td>TLS_CLIENT</td><td></td></tr></table>

Table 15: TLS client profiles for the HAN interface according to TR-03116-3

<table><tr><td>Mandatory Profiles</td><td>Recommended/Additional Profiles</td></tr><tr><td>CHECK_CERTS</td><td>ENC_THEN_MAC</td></tr><tr><td>CLIENT_CERT</td><td>EXT_MASTER_SECRET</td></tr><tr><td>DURATION</td><td>SESSION_ID</td></tr><tr><td>NO_COMPRESSION</td><td>SESSION_TICKET</td></tr><tr><td>NO_TRUNC_HMAC</td><td>TLS_1.3</td></tr><tr><td>PFS</td><td></td></tr><tr><td>RANDOM_TIME</td><td></td></tr><tr><td>SERVER_CERT</td><td></td></tr><tr><td>TLS_1.2</td><td></td></tr><tr><td>TLS_CLIENT</td><td></td></tr></table>

Table 16: TLS client profiles for the LMN interface according to TR-03116-3

# 2.5.3 ICS

The necessary parts of the [TR-03116-TS] ICS are described in Table 17. These must be provided for each supported interface separately.

Independent from the interfaces, the ICS Section 3.1 Application under Test must be provided for the application as a whole.

<!-- page: 14 -->

<table><tr><td>Communication Interface</td><td>Mandatory ICS Data</td><td>Additional ICS Data</td></tr><tr><td>WAN (Testobject is a TLS client)</td><td>Section 3.2 ProfilesSection 3.3 Supported CryptographySection 3.6 Connection TimeoutSection 3.8 TLS Certificates</td><td>Section 3.7 0-RTT Data</td></tr><tr><td>HAN (Testobject is a TLS server)</td><td>Section 3.2 ProfilesSection 3.3 Supported CryptographySection 3.6 Connection TimeoutSection 3.8 TLS Certificates</td><td rowspan="2">Section 3.7 0-RTT Data</td></tr><tr><td>HAN (Testobject is a TLS client)</td><td>Section 3.2 ProfilesSection 3.3 Supported CryptographySection 3.6 Connection TimeoutSection 3.8 TLS Certificates</td></tr><tr><td>LMN (Testobject is a TLS server)</td><td>Section 3.2 ProfilesSection 3.3 Supported CryptographySection 3.6 Connection TimeoutSection 3.8 TLS Certificates</td><td>Section 3.7 0-RTT Data</td></tr><tr><td>LMN (Testobject is a TLS client)</td><td>Section 3.2 ProfilesSection 3.3 Supported CryptographySection 3.6 Connection TimeoutSection 3.8 TLS Certificates</td><td rowspan="2">Section 3.7 0-RTT Data</td></tr><tr><td>LMN (Testobject is a TLS client)</td><td>Section 3.2 ProfilesSection 2.3 Supported CryptographySection 3.6 Connection TimeoutSection 3.8 TLS Certificates</td></tr></table>

Table 17: ICS data for Smart Metering

# 2.6 E-Mail-Trsp

In the context of an E-Mail-Trsp, a test object can act as both, TLS server and client on multiple interfaces towards different communication partners. Therefore different TLS configurations can be possible for each interface.

## 2.6.1 Application Specific Inspection Instructions

The E-Mail-Trsp application is defined in [TR-03108-1]. For the TLS part it relies on the definitions from part 4 of [TR-03116]. The Technical Guideline regarding E-Mail-Trsp defines one deviation from the recommendation of [TR-03116] regarding the maximum lifespan of sessions. In accordance with this deviation it is recommended to not perform tests concerning the lifespan of sessions. In particular, the test case TLS_ICS_11 of [TR-03116-TS] may be omitted.

The E-Mail-Trsp application is defined in [TR-03108-1]. For the TLS part it relies on the definitions from part 4 of [TR-03116]. However, the [TR-03108-1] also specifies deviations to part 4 of [TR-03116] which must be taken into account. For E-Mail-Trsp applications, the test object communicates with a CETI (Conformity E-

<!-- page: 15 -->

mail Test Infrastructure) in some communication interfaces. The CETI presents the infrastructure and all components required to interact with the DUT. Therefore, the infrastructure and all components necessary to set up the corresponding TLS channel must be provided.

## 2.6.2 Profiles

Since the test object can act as TLS server and TLS client, different profiles are applicable to these scenarios.

Table 18 provides profiles for TLS server part. These may be further refined depending on the particular network interfaces under test.

<table><tr><td>Mandatory Profiles</td><td>Recommended/Additional Profiles</td></tr><tr><td>CHECK_CERTS</td><td>CERTIFIED_CA</td></tr><tr><td>INTERIM_SUITES_SRV</td><td>DURATION</td></tr><tr><td>NO_CLIENT_CERT</td><td>ECC</td></tr><tr><td>NO_TRUNC_HMAC</td><td>ENC_THEN_MAC</td></tr><tr><td>SERVER_CERT</td><td>EXT_MASTER_SECRET</td></tr><tr><td>TLS_1.2</td><td>SUPP_GROUPS</td></tr><tr><td>TLS_SERVER</td><td>TLS_1.3</td></tr></table>

Table 18: E-Mail-Trsp TLS server profiles

Respective TLS client profiles can be found in Table 19.

<table><tr><td>Mandatory Profiles</td><td>Recommended/Additional Profiles</td></tr><tr><td>DURATION</td><td>ENC THEN MAC</td></tr><tr><td>NO_CLIENT_CERT</td><td>EXT_MASTER_SECRET</td></tr><tr><td>NO_TRUNC_HMAC</td><td>SUPP_GROUPS</td></tr><tr><td>TLS_1.2</td><td>TLS_1.3</td></tr><tr><td>TLS_CLIENT</td><td></td></tr></table>

Table 19: E-Mail-Trsp TLS client profiles

## 2.6.3 ICS

The necessary parts of the [TR-03116-TS] ICS are described in Table 20. These must be provided for each interface separately.

Independent from the interfaces, the ICS Section 3.1 Application under Test must be provided for the application as a whole.

<table><tr><td>Communication Interface</td><td>Mandatory ICS Data</td><td>Additional ICS Data</td></tr><tr><td>Browser -&gt; Test Object</td><td>Section 3.2 ProfilesSection 3.3 Supported CryptographySection 3.6 Connection TimeoutSection 3.8 TLS Certificates</td><td>Section 3.4 Information on [TR-03145] CertificationSection 3.7 0-RTT Data</td></tr><tr><td>User MUA -&gt; Test Object (SMTP)</td><td>Section 3.2 ProfilesSection 3.3 Supported CryptographySection 3.6 Connection TimeoutSection 3.8 TLS Certificates</td><td></td></tr></table>

<!-- page: 16 -->

<table><tr><td>Communication Interface</td><td>Mandatory ICS Data</td><td>Additional ICS Data</td></tr><tr><td>User MUA -&gt; Test Object (IMAP)</td><td>Section 3.2 ProfilesSection 3.3 Supported CryptographySection 3.8 TLS Certificates</td><td>Section 3.4 Information on [TR-03145] CertificationSection 3.7 0-RTT Data</td></tr><tr><td>User MUA -&gt; Test Object (POP3)</td><td>Section 3.2 ProfilesSection 3.3 Supported CryptographySection 3.6 Connection TimeoutSection 3.8 TLS Certificates</td><td>Section 3.4 Information on [TR-03145] CertificationSection 3.7 0-RTT Data.</td></tr><tr><td>CETI -&gt; Test Object</td><td>Section 3.2 ProfilesSection 3.3 Supported CryptographySection 3.6 Connection TimeoutSection 3.8 TLS Certificates</td><td></td></tr><tr><td>Test Object -&gt; CETI (without DANE)</td><td>Section 3.2 ProfilesSection 3.3 Supported CryptographySection 3.6 Connection TimeoutSection 3.8 TLS Certificates</td><td>Section 3.4 Information on [TR-03145] CertificationSection 3.7 0-RTT Data</td></tr><tr><td>Test Object -&gt; CETI (with DANE)</td><td>Section 3.2 ProfilesSection 3.3 Supported CryptographySection 3.6 Connection TimeoutSection 3.8 TLS Certificates</td><td></td></tr></table>

Table 20: ICS data for E-Mail-Trsp

<!-- page: 17 -->

# References

[TR-03116-TS] BSI, Technical Guideline TR-03116-TS TLS Test-Specification

[TR-03116] BSI, Technische Richtlinie TR-03116 Kryptographische Vorgaben für Projekte der Bundesregierung

[TR-03124-1] BSI, Technical Guideline TR-03124-1: eID-Client - Part 1: Specifications

[TR-03130-1] BSI, Technical Guideline TR-03130-1: eID-Server - Part 1: Functional Specification

[TR-03108-1] BSI, BSI TR-03108-1: Secure E-Mail Transport: Requirements for E-Mail Service Providers (EMSP) regarding a secure Transport of E-Mails

[TR-03109-1] BSI, Technische Richtlinie BSI TR-03109-1: Anforderungen an die Interoperabilität der Kommunikationseinheit eines intelligenten Messsystems
