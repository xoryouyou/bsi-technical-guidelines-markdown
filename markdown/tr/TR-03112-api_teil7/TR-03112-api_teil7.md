---
source: "tr/TR-03112-api_teil7.pdf"
doc: "TR-03112-api_teil7"
pages: 82
sha256: "1e1efd5271736939641555c271050ce5ab3ab6a0cacf99ceee0e4aeef25f91fd"
converter: "baidu/Unlimited-OCR-2 (transformers 4.57.1, revision 5632329a32e1)"
figures: 64
converted: 2026-12-06
---

## Inhaltsverzeichnis

- [Contents](#contents)
- [1.1 Key Words](#1-1-key-words)
- [1.2 XML-Schema](#1-2-xml-schema)
- [2 Connection establishment in distributed systems](#2-connection-establishment-in-distributed-systems)
- [2.1 General security requirements](#2-1-general-security-requirements)
- [2.2 Connection establishment for SOAP binding](#2-2-connection-establishment-for-soap-binding)
- [2.3.3 Session Termination](#2-3-3-session-termination)
- [Input:](#input)
- [Output:](#output)
- [Error codes:](#error-codes)
- [2.4.1 Security mechanisms for the channel established with TC_API_Open](#2-4-1-security-mechanisms-for-the-channel-established-with-tc-api-open)
- [2.4.1.1 TLS](#2-4-1-1-tls)
- [2.4.1.2 TLS with pre-shared keys](#2-4-1-2-tls-with-pre-shared-keys)
- [2.4.1.3 Error codes](#2-4-1-3-error-codes)
- [2.5 TC_API_Close](#2-5-tc-api-close)
- [2.6 StartPAOS](#2-6-startpaos)
- [3.1 PIN Compare](#3-1-pin-compare)
- [3.1.1 Marker](#3-1-1-marker)
- [3.1.6 Non-supported functions](#3-1-6-non-supported-functions)
- [3.2 Mutual authentication](#3-2-mutual-authentication)
- [3.2.6 DIDAuthenticate](#3-2-6-didauthenticate)
- [3.2.6.3 To invoke ExternalAuthenticate](#3-2-6-3-to-invoke-externalauthenticate)
- [3.2.7 Non-supported functions](#3-2-7-non-supported-functions)
- [3.2.8 Minimum requirements in terms of algorithms](#3-2-8-minimum-requirements-in-terms-of-algorithms)
- [3.3 Password Authenticated Connection Establishment](#3-3-password-authenticated-connection-establishment)
- [3.3.2 DIDCreate](#3-3-2-didcreate)
- [3.3.3 DIDUpdate](#3-3-3-didupdate)
- [3.3.4 DIDGet](#3-3-4-didget)
- [3.3.5 DIDAuthenticate](#3-3-5-didauthenticate)
- [3.4.1 Marker](#3-4-1-marker)
- [3.4.6 Non-supported functions](#3-4-6-non-supported-functions)
- [3.5.1 Marker](#3-5-1-marker)
- [3.6.1 EAC protocol specification](#3-6-1-eac-protocol-specification)
- [3.6.4.1 Phase 1 - Extended PACE protocol](#3-6-4-1-phase-1-extended-pace-protocol)
- [3.7.1 Marker](#3-7-1-marker)
- [3.8.1 Marker](#3-8-1-marker)
- [3.8.6 DIDAuthenticate](#3-8-6-didauthenticate)
- [3.8.7 Verification of the certificate path](#3-8-7-verification-of-the-certificate-path)
- [3.9 Generic cryptography](#3-9-generic-cryptography)
- [4.1 GetCertificate by means of Simple Enrollment Protocol](#4-1-getcertificate-by-means-of-simple-enrollment-protocol)

<!-- page: 0 -->

Technical Guideline TR-03112-7

eCard-API-Framework – Protocols

Version 1.1.5

7. April 2015

<!-- page: 1 -->

Bundesamt für Sicherheit in der Informationstechnik

Postfach 20 03 63

53133 Bonn

E-Mail: ecard.api@bsi.bund.de

Internet: https://www.bsi.bund.de

© Bundesamt für Sicherheit in der Informationstechnik 2015

<!-- page: 2 -->

## Contents

1 Overview of the eCard-API-Framework....6

1.1 Key Words....6

1.2 XML-Schema....7

2 Connection establishment in distributed systems....8

2.1 General security requirements....8

2.2 Connection establishment for SOAP binding....8

2.3 Connection Establishment for PAOS binding....9

2.3.1 Setting up a Trusted Channel.... 10

2.3.2 PAOS Communication.... 10

2.3.3 Session Termination.... 11

2.4 TC_API_Open....11

2.4.1 Security mechanisms for the channel established with TC_API_Open....11

2.5 TC_API_Close....13

2.6 StartPAOS....13

3 ISO/IEC 24727 protocols....14

3.1 PIN Compare.... 14

3.1.1 Marker.... 15

3.1.2 DIDCreate.... 23

3.1.3 DIDUpdate.... 24

3.1.4 DIDGet.... 24

3.1.5 DIDAuthenticate.... 24

3.1.6 Non-supported functions.... 25

3.2 Mutual authentication.... 25

3.2.1 Marker.... 26

3.2.2 DIDCreate.... 27

3.2.3 DIDUpdate.... 28

3.2.4 DIDGet.... 28

3.2.5 CardApplicationStartSession.... 28

3.2.6 DIDAauthenticate.... 29

3.2.7 Non-supported functions.... 30

3.2.8 Minimum requirements in terms of algorithms.... 30

3.3 Password Authenticated Connection Establishment....31

3.3.1 Marker.... 31

3.3.2 DIDCreate.... 32

3.3.3 DIDUpdate.... 32

3.3.4 DIDGet.... 32

3.3.5 DIDAuthenticate.... 32

3.3.6 CardApplicationStartSession.... 35

3.3.7 Non-supported functions.... 35

3.4 Chip Authentication.... 35

3.4.1 Marker.... 35

3.4.2 DIDCreate.... 36

3.4.3 DIDUpdate.... 37

3.4.4 DIDGet.... 37

3.4.5 DIDAuthenticate.... 37

<!-- page: 3 -->

3.4.6 Non-supported functions....39

3.5 Terminal Authentication....39

3.5.1 Marker....39

3.5.2 DIDCreate....40

3.5.3 DIDUpdate....40

3.5.4 DIDGet....40

3.5.5 DIDAuthenticate....40

3.5.6 Non-supported functions....43

3.6 Extended Access Control....43

3.6.1 EAC protocol specification....43

3.6.2 Marker....44

3.6.3 Call and return of CardApplicationStartSession....44

3.6.4 Overview of EAC protocol sequence....49

3.6.5 DIDCreate, DIDUpdate and DIDGet....56

3.6.6 Non-supported functions....56

3.7 Restricted Identification....56

3.7.1 Marker....56

3.7.2 DIDCreate....57

3.7.3 DIDUpdate....57

3.7.4 DIDGet....57

3.7.5 DIDAuthenticate....57

3.7.6 Non-supported functions....58

3.8 RSA Authentication....58

3.8.1 Marker....59

3.8.2 DIDCreate....62

3.8.3 DIDUpdate....62

3.8.4 DIDGet....62

3.8.5 CardApplicationStartSession....62

3.8.6 DIDAuthenticate....63

3.8.7 Verification of the certificate path....63

3.8.8 Invocation of INTERNAL AUTHENTICATE....64

3.8.9 Invocation of EXTERNAL AUTHENTICATE....65

3.8.10 VerifyCertificate....65

3.8.11 Non-supported functions....65

3.8.12 Minimum requirements in terms of algorithms....65

3.9 Generic cryptography....66

3.9.1 Marker....67

3.9.2 DIDCreate....71

3.9.3 DIDUpdate....71

3.9.4 DIDGet....71

3.9.5 Encipher....71

3.9.6 Decipher....71

3.9.7 GetRandom....71

3.9.8 Hash....71

3.9.9 Sign....71

3.9.10 VerifySignature....72

3.9.11 VerifyCertificate....72

3.9.12 DIDAauthenticate....72

3.9.13 Non-supported functions....73

<!-- page: 4 -->

4 Protocols for GetCertificate....73

4.1 GetCertificate by means of Simple Enrollment Protocol....73

5 Basic Update Protocol....76

# Table of Figures

Figure 1: Connection establishment for PAOS binding....9

Figure 2: Message Sequence after CardApplicationStartSession(EACSession)....49

Figure 3: Basic Update Protocol....76

<!-- page: 5 -->

# 1 Overview of the eCard-API-Framework

The objective of the eCard-API-Framework is the provision of a simple and homogeneous interface to enable standardised use of the various smart cards (eCards) for different applications.

The eCard-API-Framework is sub-divided into the following layers:

- Application-Layer

- Identity-Layer

• Service-Access-Layer

- Terminal-Layer

The Application-Layer contains the various applications which use the eCard-API-Framework to access the eCards and their associated functions. Application-specific "convenience interfaces", in which the recurring invocation sequences may be encapsulated in application-specific calls, may also exist in this layer. However, these interfaces are currently not within the scope of the e-Card-API-framework.

The Identity-Layer comprises the eCard-Interface and the Management interface, and therefore functions for the use and management of electronic identities as well as for management of the eCard-API-Framework.

The eCard-Interface specified in Part 2 of this Guideline allows to request certificates as well as the encryption, signature and time-stamping of documents.

In the Management-Interface specified in Part 3 of this Guideline, functions for updating the framework and the management of trusted identities, smart cards, card terminals, and default behaviour are available.

The Service-Access-Layer provides, in particular, functions for cryptographic primitives and biometric mechanisms in connection with cryptographic tokens, and comprises the ISO24727-3-Interface and the Support-Interface.

The ISO24727-3-Interface defined in Part 4 of this Guideline is a webservice-based implementation of the standard of the same name [ISO24727-3]. This interface contains functions to establish (cryptographically protected) connections to smart cards, to manage card applications, to read or write data, to perform cryptographic operations and to manage the respective key material (in the form of so-called "differential identities"). In the process, all functions which use or manage "differential identities" are parameterised by means of protocol-specific object identifiers so that the different protocols which are defined in the present document MAY be used with a standardised interface.

The Support-Interface specified in Part 5 of this Guideline contains a range of supporting functions.

The Terminal-Layer primarily contains the IFD-Interface specified in Part 6 of this Guideline. This layer takes over the generalisation of specific card terminal types and various interfaces as well as communication with the smart card. For the user it is unimportant whether the card is addressed by PC/SC, a SICCT terminal or a proprietary interface, or whether it has contacts or is contact-less.

## 1.1 Key Words

The key words “MUST”, “MUST NOT”, “REQUIRED”, “SHALL”, “SHALL NOT”, “SHOULD”, “SHOULD NOT”, “RECOMMENDED”, “MAY”, and “OPTIONAL” in this document are to be interpreted as described in [RFC2119]. The key word “CONDITIONAL” is to be interpreted as follows:

<!-- page: 6 -->

CONDITIONAL: The usage of an item is dependent on the usage of other items. It is therefore further qualified under which conditions the item is REQUIRED or RECOMMENDED.

## 1.2 XML-Schema

A XML-Schema is provided together with this Technical Guideline. In case of incongruencies, the specifications in this text take precedence. The graphical representations of the XML-Schema illustrate the schema. Note that the text of this Guideline might further restrict the presence or multiplicity of elements as compared to the schema definition.

<!-- page: 7 -->

## 2 Connection establishment in distributed systems

Some of the protocols specified here involve two instances of the eCard-API-Framework, which run on different systems (Server and Client, which in general both contain a SAL (Server-SAL/Client-SAL, resp.) and additional program logic) and communicate with each other via potentially insecure networks. Therefore, the relevant aspects of security have to be taken into consideration when setting up the transport channel.

## 2.1 General security requirements

To secure the communication between the different modules and instances of the eCard-API-Framework the TLS protocol is used. The cryptographic algorithms and security parameters MUST meet the requirements set out in [TR-03116], part 4.

For communication between different modules of the eCard-API-Framework X.509 certificates MAY be used, whereby the associated private keys are to be adequately protected. Alternatively, anonymous TLS cipher suites, such as TLS_DH_anon from [RFC4346] or TLS_ECDH_anon from [RFC4492], MAY be used, although in this case appropriate security measures are necessary in the operational environment in order to avert man-in-the-middle attacks while the connection is being established.

In both cases there MUST be an exclusive binding of the communication context at application level to the TLS channel which has been established in this process. This communication context is established on connection to the IFD layer via the function EstablishContext and represented by the ContextHandle (cf. Part 6 of this Guideline, Section 3.1.1). When connecting to the SAL, this communication context corresponds to a connection to the card application established by means of CardApplicationConnect, which is represented by a ConnectionHandle (cf. Part 4 of this Guideline, Section 3.2.1).

As such, one single TLS channel is typically sufficient to establish communication between a SAL and the IFD layer – irrespective of the number of card terminals and cards connected – whereas a separate TLS channel is required for every connection to a card application for communication to take place between the Identity-Layer or the Application-Layer and the SAL.

## 2.2 Connection establishment for SOAP binding

When using the SOAP binding [SOAPv1.1], the connection is established simply by setting up a TLS-protected channel between the user of the web service (service consumer) and the provider of the web service (service provider) via which web service messages MAY henceforth be exchanged. In this case the service consumer and service provider take the roles of TLS/http client and TLS/http server, respectively.

Activation of this protocol is indicated by the URI urn:ietf:rf:5246 for version TLS 1.2 or urn:ietf:rf:4346 for TLS 1.1 in the Protocol-parameter of the PathSecurity element (see also Part 4 of this Guideline and Section 2.4.1).

<!-- page: 8 -->

# 2.3 Connection Establishment for PAOS binding

When using the PAOS binding [PAOSv2.0], however, a more complex process is required to establish the connection as, in this case, the TLS/http server acts as the user of the web service (service consumer), the TLS/http client acts as the provider of the web service (service provider) and the TLS/http client MUST initiate the connection.

The general connection sequence is shown in Figure 1. The procedure which enables the Client to establish a connection with the Server is described in the following sections.

![Figure](images/image_000000_62e22266ac339344.png)

<!-- page: 9 -->

# 2.3.1 Setting up a Trusted Channel

Server and Client share the following parameters necessary to establish a trusted channel:

- SessionIdentifier (REQUIRED)
A unique identifier of the authentication session.

- PSK (CONDITIONAL)
A cryptographically strong pre-shared key if required by the used TLS-Cipher Suite.

The Trusted Channel is established by two calls to TC_API_Open to the Server-SAL and the Client-SAL, respectively:

- The Server sends a TC_API_Open call to the Server-SAL with ChannelHandle parameter set as follows:

- ProtocolTerminationPoint is not present or is set to http://127.0.0.1 for localhost.

- SessionIdentifier SHALL contain a unique identifier of the authentication session generated by the Server.

- Binding is set to urn:liberty:paos:2006-08 and indicates the need to establish a PAOS connection according to [PAOSv2.0].

- PathSecurity specifies security measures required while establishing the PAOS connection (cf. Section 2.4.1). If the Protocol-element is set to urn:ietf:rfc:4279, the Parameters-element SHALL contain the pre-shared key PSK.

- The Client sends a TC_API_Open call to the Client-SAL with the following parameters:

- ServerAddress – is REQUIRED and specifies the address of the Server-SAL.

- SessionIdentifier – is REQUIRED and specifies the unique identifier of the session, which has been generated by the Server.

- Binding – is OPTIONAL and indicates the web service binding, which is to be used for the established communication channel. If this parameter is omitted the default value urn:liberty:paos:2006-08 is assumed and the binding specified in [PAOSv2.0] is used.

- PathSecurity specifies security measures required while establishing the PAOS connection (cf. Section 2.4.1). If the Protocol-element is set to urn:ietf:rfc:4279, the Parameters-element SHALL contain the pre-shared key PSK.

Note: Both calls may be internal calls if Server/Server-SAL and/or Client/Client-SAL are integrated components.

# 2.3.2 PAOS Communication

The PAOS connection from the Client-SAL to the Server-SAL is finally established in this step.

The Request-Response Message Exchange Pattern (cf. Section 4 of [PAOSv2.0]) is used for communication between Client-SAL and Server-SAL. Hence the Client-SAL sends an HTTP POST or GET request with a PAOS-specific HTTP-header (cf. Section 9.3.1 of [PAOSv2.0]) to the Server-SAL. The information contained in the PAOS-specific HTTP-header indicates which PAOS version is supported (e.g. urn:liberty:paos:2003-08 or urn:liberty:paos:2006-08) and which service is to be invoked at the eService indicated by the name space defined in the corresponding WSDL (e.g. urn:iso:std:iso-iec:24727:tech:schema).

Note: If an error occurs at any point in the chain of Request-Response Pattern, including the user aborting the procedure, the error MUST be conveyed to the other communication partner before the connection is closed.

<!-- page: 10 -->

The SessionIdentifier is transmitted as part of a SOAP-enveloped StartPAOS-call (refer to Section 2.6), which SHALL contain information about the card terminals and connected cards available at the client.

## 2.3.3 Session Termination

In order to terminate the PAOS-connection the Server sends TC_API_Close to the Server -SAL, which results in an HTTP POST Response to the Client, which SHALL contain a SOAP-enveloped StartPAOSResponse-element (refer to Section 2.6).

# 2.4 TC_API_Open

The function TC_API_Open can be used to initiate the establishment of a connection with a specific binding (e.g. [PAOSv2.0]) and specific security parameters between two systems. If successful, there will be a communication channel to the specified system which may be used to transmit calls.

## Input:

- ChannelHandle [ChannelHandleType] (REQUIRED) Specifies the system (cf. ProtocolTerminationPoint) with which a connection is to be established or the system (cf. SessionIdentifier) from which a connection is to be accepted. If both elements are omitted, the called SAL will generate a SessionIdentifier and return it in TC_API_OpenResponse. Furthermore the Binding and PathSecurity MAY be specified within the provided ChannelHandle.

The specific characteristics of the ChannelHandle when establishing a secure PAOS-based connection, are detailed in Section 2.4.1.

## Output:

- ChannelHandle [ChannelHandleType] (CONDITIONAL)
The ChannelHandle is returned if its content has changed.

## Error codes:

• /resultminor/al/common#noPermission

• /resultminor/al/common#internalError

• /resultminor/al/common#parameterError

• /resultminor/dp#nodeNotReachable

• /resultminor/dp#timeout

• /resultminor/dp#unknownProtocol

• /resultminor/dp#unknownWebserviceBinding

## 2.4.1 Security mechanisms for the channel established with TC_API_Open

Depending on the specific purpose for which a communication channel is intended, certain fundamental security requirements MUST be met when setting one up with TC_API_Open and appropriate security mechanisms, which are addressed by duly configured PathSecurity elements, MUST be deployed.

<!-- page: 11 -->

Furthermore appropriate security measures MUST be taken on a client system to ensure that a TC_API_open invocation to the Client-SAL MUST NOT be accepted directly from a remote system but only from localhost.

## 2.4.1.1 TLS

The usage of TLS to set up a secure channel is indicated by the URI urn:ietf:rfc:5246 for version TLS 1.2 or urn:ietf:rfc:4346 for TLS 1.1. The supported Cipher Suites, certificate verification and handshake MUST follow the requirements from [TR-03116], part 4.

## 2.4.1.2 TLS with pre-shared keys

This section details a specific form of the PathSecurity element, which is used to establish a PAOS connection protected with "pre-shared keys" via TLS using TC_API_Open.

In this procedure a TLS channel is established between the two SAL instances in accordance with [RFC4279] (or subsequent RFCs specifying PSK cipher suites), whereby a previously exchanged secret – the “pre-shared key” – is incorporated in the session key used.

TLS with pre-shared key is indicated by stating the URI urn:ietf:rfc:4279 in the protocol element within PathSecurity. The SessionIdentifier is used as psk_identity. In this case the (otherwise optional) Parameters element in PathSecurity MUST be of the type TLS_PSK_ParameterType which contains the following elements:

- PSK [hexBinary] (REQUIRED)
Contains the value of the pre-shared key which is incorporated, in the manner specified in [RFC4279], into the session key of the TLS channel being established.

- CipherSuite [string, 0..*] (OPTIONAL)
If present, MUST contain a series of *_PSK_* cipher suites according to [TR-03116], part 4, shown as a string. Implementations MUST support TLS_RSA_PSK_WITH_AES_256_CBC_SHA.Additional PSK cipher suites according to [TR-03116], Part 4, MAY be supported.

## 2.4.1.3 Error codes

The following error messages MAY also occur in addition to the ResultMinor values listed in section 2.4:

- .../dp#trustedChannelEstablishmentFailed

- .../dp#unknownProtocol

- .../dp#unknownCipherSuite

- .../dp#unknownWebserviceBinding

- .../sal#unknownDIDName

- .../sal#securityConditionsNotSatisfied

- .../il/signature#certificateNotFoundException

- .../il/signature#certificateFormatNotCorrectWarning

- .../il/signature#invalidCertificateReference

- .../il/signature#certificatePathNotValidatedWarning

- .../il/signature#certificateStatusNotCheckedWarning

- .../il/signature#improperRevocationInformationWarning

<!-- page: 12 -->

• .../il/signature#invalidCertificatePath

• .../il/signature#certificateRevoked

• .../il/signature#invalidCertificateExtension

## 2.5 TC_API_Close

The function TC_API_Close is used to actively close a previously established connection between two systems. The communication channel may no longer be used; the ChannelHandle looses its validity.

Input:

- ChannelHandle [ChannelHandleType] (REQUIRED)
Specifies the connection which is to be closed down.

This function has no output and uses the following error codes:

• /resultminor/al/common#noPermission

• /resultminor/al/common#internalError

• /resultminor/al/common#parameterError

• /resultminor/dp#communicationError

• /resultminor/dp#unknownChannelHandle

## 2.6 StartPAOS

The function StartPAOS is used for the establishment of a PAOS connection according to [PAOSv2.0]. In order to avoid the additional transmission of the otherwise necessary SAL-calls CardApplicationPath and CardApplicationConnect the Client-SAL SHALL incorporate information about connected card terminals and card applications in form of ConnectionHandle-elements into the StartPAOS-structure.

Input:

- SessionIdentifier [string] (REQUIRED)
Allows to identify the session between the eService-SAL and the Client-SAL.

- ConnectionHandle [ConnectionHandleType, 1..*] (REQUIRED)
SHALL occur for each connected card application and each empty card terminal slot available at the client. If the Client supports only one type of card application, the Client MAY send a dummy ConnectionHandle, containing the CardApplication-element (see Part 4 of this Guideline) identifying the supported card application and containing no further information.

- UserAgent (REQUIRED)
SHALL contain information identifying the used Client. MUST NOT contain any information about the user, the computer of the user or any software installed on the computer of the user apart from the Client.

Name [string] (REQUIRED)
SHALL contain the name of the Client. SHALL NOT contain any version information.

- VersionMajor [integer] (REQUIRED)
SHALL contain the major version of the Client.

<!-- page: 13 -->

° VersionMinor [integer] (REQUIRED)
SHALL contain the minor version of the Client.

° VersionSubminor [integer, 0..1] (OPTIONAL) If present, SHALL contain the subminor version of the Client.

- SupportedAPIVersions [1..*] (REQUIRED)
SHALL contain version numbers of supported versions of the eCard-API-specification.

° Major [integer] (REQUIRED)

° Minor [integer, 0..1] (OPTIONAL) If not present, all minor version corresponding to the given major version are supported.

° Subminor [integer, 0..1] (OPTIONAL) If not present, all subminor version corresponding to the given major/minor version are supported.

Compliance to this version of the eCard-API-Framework SHALL be indicated by (Major.Minor.Subminor) = (1.1.5).

• SupportedDIDProtocols [anyURI, 0..*] (OPTIONAL) If present, SHALL contain a list of supported DIDProtocols.

This function has no output and uses the following error codes:

• /resultminor/al/common#noPermission

• /resultminor/al/common#internalError

• /resultminor/al/common#parameterError

• /resultminor/dp#nodeNotReachable

• /resultminor/dp#timeout

Note: If the Server SAL aborts the process for which the connection was set up (e.g. due to an internal error or unexpected/incorrect messages from the Client SAL), the Server SAL SHALL send a StartPAOSResponse indicating the error before closing the connection.

# 3 ISO/IEC 24727 protocols

This section contains the protocol-specific definitions of the Crypto and Differential Identity Services (cf. Sections 3.5 and 3.6 of Part 4 of this Guideline) for some authentication protocols in accordance with [ISO24727-3], as required for the use of typical signature cards, electronic health insurance cards, healthcare professional ID cards and the planned electronic identity cards.

Note that the protocol identifies the used cryptographic protocol including the used commands as well as the secure messaging to be used after successful completion of the cryptographic protocol.

## 3.1 PIN Compare

Authentication of a user is performed by means of a PIN in this protocol, which is also specified in abridged form in Annex A.9 of [ISO24727-3].

The identifier for this protocol is urn:oid:1.3.162.15480.3.0.9 for iso(1) identified-organization (3) CEN (162) CEN 15480 (15480) part3(3) annex-a(0) pin-compare(9).

<!-- page: 14 -->

The following types are used to specify the generic structures from Part 4 of this Guideline for this protocol in more detail.

## 3.1.1 Marker

![Figure](images/image_000001_b60d742527be3c1e.png)

This type specifies the structure of the DID marker for this authentication protocol.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>PinRef</td><td>Contains the key reference of the PIN. Details on the KeyRefType are provided below.</td></tr><tr><td>PinValue</td><td>MAY contain the value of the PIN. If this value is missing despite being required, it is input at the terminal.The PIN needs to be stated in the following cases:When creating the PIN object with DIDCreate (see Sec tion 3.1.2).When changing the PIN with DIDUpdate (see Section 3.1.3) andCHANGE REFERENCE DATA (i.e. unblockingPassword bit in pwdFlags (cf. Part 6 of this Guideline) is not set)RESET RETRY COUNTER (i.e. the unblockingPassword bit in pwdFlags is set) in the following cases:P1=&#x27;00&#x27; (indicated by the absence of resetRetryCounter1 and resetRetryCounter2 in the PasswordFlags bit string) orP1=&#x27;02&#x27; (indicated by the setting of resetRetryCounter1 and the absence of resetRetryCounter2 in the PasswordFlags bit string)</td></tr><tr><td>Password Attributes</td><td>Is an optional element which MAY contain the PasswordAttributes defined in [ISO7816-15]. For details please refer to Part 6 of this Guideline.</td></tr><tr><td>iso: StateInfo</td><td>MAY contain information about the designated states if more than one possible state is defined for the key object. Details on the iso:StateInfo element are provided below.</td></tr></table>

<!-- page: 15 -->

![Figure](images/image_000002_cf998cb420e8fb6a.png)

The KeyRefType is used for the specification of markers (e.g. in the PinCompareMarkerType, MutualAuthMarkerType, RSAAuthMarkerType and the CryptoMarkerType).

<table><tr><td>Name</td><td>Description</td></tr><tr><td>KeyRef</td><td>Contains the reference to the key object.</td></tr><tr><td>Protected</td><td>Is an optional element with which key objects MAY be marked as particularly sensitive (e.g. private signature key or PIN for qualified electronic signature). If such key objects exist in a CardInfo file, they MUST be covered by a signature issued by a trustworthy organisation, and any attempt to access a key object of this type from an unsigned part of a CardInfo file will result in an error message during import of the CardInfo file (cf. Part 3 of this Guideline).</td></tr></table>

![Figure](images/image_000003_52842895a848b786.png)

The iso:StateInfo-element is of type StateInfoType and is used to specify states of key objects and a procedure which allows to recognize the current state of the key object. A status is uniquely identified by the necessary attribute StateName.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>StateRecognition</td><td>Indicates the sequence of calls to the card through which the current state of the key object can be determined, if the card supports this. The CardCallSequenceType is explained in greater detail below. The commands in the respective StateRecognition elements SHOULD be selected in such a way as to permit the clear identification of the state of the key object.</td></tr><tr><td>State</td><td>This element is present for each state of the key object. More details concerning this element are provided below (see page 21).</td></tr></table>

<!-- page: 16 -->

![Figure](images/image_000004_91ca1306d80e28e9.png)

The CardCallSequenceType contains a sequence of CardCall -elements, which allow to specify a command and a set of possible response pairs for either APDUs or API-calls as defined in [TR-03112-4] or [TR-03112-6] for example.

While the CommandAPDU / ResponseAPDU - alternative may be used to identify the card type (cf. [TR-03112-4]) or send statically defined commands to a smart card, the APICall / APIResponse - alternative is more powerful and allows to invoke arbitrary API-calls, which may also involve the user (see ModifyVerificationData defined in [TR-03112-6] for example).

As a CardCall-element contains a request and a sequence of possible responses it MAY be used to specify a tree structure, which is traversed in order to recognize the state of a key object or a card type (cf. [TR-03112-4], Annex A.3-A.4).

<table><tr><td>Name</td><td>Description</td></tr><tr><td>CardCall</td><td>Defines a call to the smart card which is given by a CommandAPDU/APICall-element and a sequence of possible ResponseAPDU/APIResponse elements.The sequence of the CardCall elements is to be understood as an AND operation when identifying a status or card type.</td></tr><tr><td>Command APDU</td><td>Contains the APDU command which is to be sent to the card (cf. [ISO7816-4], [ISO7816-8] and [ISO7816-9]).For security reasons no APDUs with CLA values &#x27;0x&#x27; or &#x27;1x&#x27; SHOULD be used, where x is any half byte, nor should the INS values &#x27;20&#x27;, &#x27;21&#x27;, &#x27;24&#x27;, &#x27;2C&#x27; and &#x27;22&#x27; be used, as this would correspond to the smart card commands VERIFY, CHANGE REFERENCE DATA, RESET RETRY COUNTER and MANAGE SECURITY ENVIRONMENT (see [ISO7816-4], Sections 7.5.6 - 7.5.11), which an attacker could use to decrement the retry counter in the event of a malicious &quot;card or status detection&quot; and thereby provoke a denial-of-service attack under some circumstances.In each case such APDUs MUST be denied if the CardCall element is not signed by a trustworthy body (cf. Signature element in [TR-03112-4], Annex A.7).</td></tr><tr><td>Response APDU</td><td>Defines a sequence of valid replies from the smart card for the identification of a certain status or smart card type.</td></tr></table>

<!-- page: 17 -->

<table><tr><td></td><td>The sequence of the ResponseAPDU elements allows to traverse a tree structure.The structure of the ResponseAPDUType is explained in detail below.</td></tr><tr><td>APICall</td><td>Contains an arbitrary API-call, as defined in [TR-03112-4] or [TR-03112-6] for example.</td></tr><tr><td>APIResponse</td><td>MAY appear multiple times and contain a corresponding response. Note that the APIResponse -element MAY contain a decision element similar to the iso:Conclusion -element explained below such that it is possible to construct a decision tree using API-calls and responses.</td></tr><tr><td></td><td></td></tr><tr><td colspan="2">The ResponseAPDU element is part of a CardCall element and specifies a possible reply from an eCard when invoking a CommandAPDU. The ResponseAPDU comprises an (optional) Body, a Trailer (if successful equal to &#x27;9000&#x27;) and a iso:Conclusion -element, which is present if and only if the CardCall -element is used to specify a decision tree structure.The structure of the DataMaskType defined below allows any parts to be filtered out of the body element and use this information to check for matching data.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>Body</td><td>MAY contain information indicating which part of the data returned by the smart card is relevant to check for matching data. Further details on the DataMaskType are provided below.</td></tr><tr><td>Trailer</td><td>Contains the expected status of the invocation (if successful &#x27;9000&#x27;).</td></tr><tr><td>iso:Conclusion</td><td>The iso:Conclusion-element represents the leaf of the decision tree and allows to determine a specific state or card type or conclude that another sequence of iso:CardCall-elements is necessary. Further details on this element are provided below.</td></tr></table>

<!-- page: 18 -->

![Figure](images/image_000005_2083aa822b4b797b.png)

The body element is of the type DataMaskType and MAY be part of the ResponseAPDU element and MAY contain a Tag element and either MatchingData or a structured DataObject of the type DataMaskType.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>Tag</td><td>MAY contain the tag under which the expected value (or another structured data object) is filed.</td></tr><tr><td>Matching Data</td><td>Specifies which parts of the returned data are relevant in terms of checking for matching data. The detailed structure of the MatchingData is explained below.</td></tr><tr><td>DataObject</td><td>Is of the type DataMaskType and therefore again contains information on the selective filtering of a complex data object, thus allowing analysis of TLV-encoded structures irrespective of how they are nested.</td></tr></table>

![Figure](images/image_000006_52f094e1cd237326.png)

The MatchingData structure makes it possible to specify which parts of a data object returned in the body are relevant for the comparison.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>Offset</td><td>MAY optionally contain an offset which is taken into account when determining the relevant value. For example, an offset of &#x27;03&#x27; and a mask xy would have the same effect as a mask &#x27;00 00 00 xy&#x27;.</td></tr><tr><td>Length</td><td>MAY contain the length of the value relevant for the comparison.</td></tr></table>

<!-- page: 19 -->

<table><tr><td>MatchingValue</td><td>Contains the value which is either identical to the value returned by the eCard or contained therein.The optional attribute MatchingRule of the type MatchingRuleType in the MatchingDataType determines whether to check if the values are equal or contained. This type is defined as follows:</td></tr><tr><td></td><td>If this attribute is omitted then Equals is the default setting.</td></tr><tr><td>Mask</td><td>The OPTIONAL Mask element, which is linked conjunctively with the MatchingValue element and the data returned by the card, makes it possible to filter out the significant parts of the data.</td></tr><tr><td></td><td></td></tr><tr><td colspan="2">The iso:Conclusion-element is part of the ResponseAPDU-element.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>RecognizedState</td><td>This element is present, if a state of a key object is recognized in an unambiguous manner and hence no further iso:CardCall-elements are necessary.</td></tr><tr><td>RecognizedCardType</td><td>In a similar manner this element is present, if a card type is recognized in an unambiguous manner (cf. [TR-03112-4], Annex A).</td></tr><tr><td>iso:CardCall</td><td>If the decision process is not finished there will be one or more iso:CardCall-elements, which imply a recursion.</td></tr></table>

<!-- page: 20 -->

![Figure](images/image_000007_8a5544395fa1eb7c.png)

The State-element is part of the StateInfo-element (see page 16) and it is present for each state of the key object.

The State-element has a number of important attributes as explained in the following:

• StateName – is a required identifier of the state.

• StateClass – specifies the type of the state, where the following types are possible:

- Operational – means that the key object is usable in this state.

- NotOperational – means that the key object is not usable in this state. If the SAL recognizes that the key object is in such a state it MUST try to determine an appropriate sequence of StateTransition-elements, which lead to an operational state. If there is no path to an operational (or at least indetermined) state, the user MUST be informed accordingly.

- RecognitionNecessary – means that the class of the state is indetermined, which means that it is not clear whether the recognized state is operational or not, and the SAL MUST start the recognition procedure defined by the set of iso:CardCall -elements.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>RetryCounter</td><td>Is an OPTIONAL element which contains the current value of the retry counter for the key object in accordance with [ISO7816-4], Table 34.</td></tr><tr><td>UsageCounter</td><td>Is an OPTIONAL element which contains the current value of the UsageCounter for the key object in accordance with [ISO7816-4], Table 34.</td></tr><tr><td>StateTransition</td><td>Contains information on the various state transitions provided for the key object. Further details on the StateTransition element are provided below.</td></tr></table>

<!-- page: 21 -->

![Figure](images/image_000008_55c2a8dab4a9bffb.png)

Each State-element defined above may contain an arbitrary number of StateTransition elements, which describe the possible transitions to other states. The StateTransition element has a mandatory TargetState attribute, used to refer to the StateName attribute of an existing state (cf. StateType above).

Transitions between states are triggered by events, which are described by a sequence of DIDAuthenticationState,RetryCounter,UsageCounter and FixedProcedure elements and MAY contain additional UpdateCounter -elements to update the values of the RetryCounter and UsageCounter variables, which MUST be maintained by the SAL to support cards, which do not allow to retrieve those values from the card.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>DIDAuthentication State</td><td>Indicates that the transition from one state to another is triggered by using the DID stated in this element. Details on the DIDAuthenticationStateType are provided below.</td></tr><tr><td>RetryCounter</td><td>Indicates that the transition from one state to another is triggered by reaching the value stated for the RetryCounter of the key object.Note that some cards do not allow to retrieve the current value of the RetryCounter of a key object and hence the SAL MUST maintain a corresponding variable and update it according to the UpdateCounter element described below.</td></tr><tr><td>UsageCounter</td><td>Indicates that the transition from one state to another is triggered by reaching the value stated for the UsageCounter of the key object.Note that some cards do not allow to retrieve the current value of the UsageCounter of a key object and hence the SAL MUST maintain a corresponding variable and update it according to the UpdateCounter element described below.</td></tr><tr><td>FixedProcedure</td><td>Indicates that the transition from one state to another is triggered by executing a fixed sequence of smart card commands. Details on the CardCallSequenceType are provided on page 17.</td></tr></table>

<!-- page: 22 -->

<table><tr><td>UpdateCounter</td><td>The UpdateCounter -element is used to manage the RetryCounter and/or UsageCounter variables, which MUST be maintained by the SAL to support cards, which do not allow to retrieve those values from the card.The UpdateCounterType is an extension of the builtin integer type with two mandatory attributes:operation either has the value set or add to indicate, whether the provided value is to be set or added to the current valuevariable either has the value RetryCounter or UsageCounter to indicate which variable is to be updated</td></tr><tr><td colspan="2"></td></tr><tr><td colspan="2">The DIDAuthenticationStateType is used in the specification of access rights (cf. SecurityCondition in [TR-03112-4]) and in the specification of state transitions (cf. StateTransition above).</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>DIDName</td><td>Specifies the name of the DID required for authentication on transition from one state to another.</td></tr><tr><td>DIDScope</td><td>MAY, if required, resolve ambiguities between local and global DIDs.</td></tr><tr><td>DIDState</td><td>Specifies the required authentication status and MUST be allocated with the value True when specifying state transitions.</td></tr><tr><td>DIDStateQualifier</td><td>MAY contain further information which is evaluated when using certificate-based authentication procedures.</td></tr></table>

# 3.1.2 DIDCreate

With DIDCreate use is made of DIDCreationData of the type PinCompareMarkerType.

<!-- page: 23 -->

# 3.1.3 DIDUpdate

![Figure](images/image_000009_38a522aadb261d00.png)

This type specifies the structure of the DIDUpdateDataType for the PIN Compare protocol.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>OldPinOrPUK</td><td>MAY contain the old PIN or the Personal Unblocking Key (PUK).If this information is missing despite being required then it is input at the terminal.This information is needed if the settings in the pwdFlags element (cf. [TR-03112-6]) are as follows:The exchangeRefData bit is set but not the unblockingPassword bit (i.e. it is a normal PIN which can only be changed by entering the old PIN (CHANGE REFERENCE DATA with P1=&#x27;00&#x27;, cf. [ISO7816-4], Section 7.5.7)) orThe unblockingPassword bit is set but not the resetRetryCounter1 bit (i.e. it is a PUK which MUST be presented upon the RESET RETRY COUNTER command with P1=&#x27;00&#x27; or P1=&#x27;01&#x27; (cf. [ISO7816-4], Section 7.5.10)).</td></tr><tr><td>Marker</td><td>Contains the new marker for the PinCompare protocol. Details on this element can be found in Section 3.1.1.</td></tr></table>

# 3.1.4 DIDGet

In the case of DIDGet there is a return of DIDDiscoveryData of the type PinCompareMarkerType, although the PinValue element is omitted, and the current reading of any RetryCounter or Usage Counter which may be defined is stated in the first StateInfo element which describes the current status.

# 3.1.5 DIDAuthenticate

The protocol is processed by a single invocation of DIDAuthenticate with the following entry:

![Figure](images/image_000010_30e968adbc84ba9a.png)

This type specifies the structure of the DIDAuthenticationDataType for the PIN Compare protocol

<!-- page: 24 -->

<table><tr><td colspan="2">when DIDAuthenticate is called.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>Pin</td><td>MAY contain the value of the PIN. If this element is missing, it is input at the terminal.</td></tr></table>

The return to DIDAuthenticateResponse is as follows:

![Figure](images/image_000011_d38366d06e8f98bd.png)

This type specifies the structure of the DIDAuthenticationDataType for the PIN Compare protocol when DIDAuthenticate is returned.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>RetryCounter</td><td>If user verification failed, this contains the current value of the RetryCounter.</td></tr></table>

## 3.1.6 Non-supported functions

The following functions are not supported with this protocol and, when called up, relay an error message to this effect /resultminor/sal#inappropriateProtocolForAction:

• CardApplicationStartSession

- Encipher

- Decipher

- GetRandom

- Hash

- Sign

- VerifySignature

- VerifyCertificate

## 3.2 Mutual authentication

This protocol is specified in similar form in Annex A.12 of [ISO24727-3], Section 16.1.1 [eGK-1] and Section 8.8 of [EN14890-1] and provides the framework for mutual authentication with the exchange of keys using symmetric algorithms.

The identifier for this protocol is urn:oid:1.3.162.15480.3.0.12 for iso(1) identified-organization (3) CEN (162) CEN 15480 (15480) part3(3) annex-a(0) client-application-mutual-authentication-wke(12).

The generic structures from [TR-03112-4] are more closely specified for this protocol by the following types.

<!-- page: 25 -->

# 3.2.1 Marker

![Figure](images/image_000012_efd8497695faf361.png)

This type specifies the structure of the DID marker for this authentication protocol.

<!-- page: 26 -->

<table><tr><td>Name</td><td>Description</td></tr><tr><td>EncryptionAlgorithm</td><td>MAY s specify the encryption algorithm to be used for connection establishment.</td></tr><tr><td>MacAlgorithm</td><td>MAY specify the MAC algorithm to be used for connection establishment.</td></tr><tr><td>EncryptionAlgorithmForSessionKey</td><td>MAY specify the encryption algorithm to be used for connection establishment.</td></tr><tr><td>MacAlgorithmForSessionKey</td><td>MAY specify the MAC algorithm to be used for secure messaging.</td></tr><tr><td>DerivationAlgorithmSessionKeysAndCounter</td><td>MAY specify the algorithm required to derive the session key and counters.</td></tr><tr><td>CardAlgId</td><td>MAY specify the algorithms to be used for this protocol by a single card-specific algorithm identifier.</td></tr><tr><td>K_enc</td><td>MAY contain the encryption key to be used for connection establishment.</td></tr><tr><td>K_mac</td><td>MAY contain the MAC key to be used for connection establishment.</td></tr><tr><td>DIV_IFD</td><td>MAY contain an initialisation vector for the employment of the symmetrical algorithms. If there is no entry, a sequence of 0x00 bytes which is suitable for the respective algorithm is used as an initialisation vector.</td></tr><tr><td>KeyEncMacRef</td><td>Contains the key reference to the symmetrical key pair (for encryption and MAC computation). The KeyRefType is described on page 16.</td></tr><tr><td>SecurityEnvironment Identifier</td><td>Is an optional element by means of which a security environment which deviates from the standard MAY be specified.</td></tr><tr><td>ICCSNRef</td><td>MAY contain a reference to the serial number of the card. If this reference is known otherwise, the entry MAY be omitted here.The DataRefType is defined as follows:</td></tr></table>

# 3.2.2 DIDCreate

DIDCreate uses DIDCreationData of type MutualAuthMarkerType.

<!-- page: 27 -->

# 3.2.3 DIDUpdate

DIDUpdate uses DIDUpdateData of type MutualAuthMarkerType.

# 3.2.4 DIDGet

DIDGet uses DIDDiscoveryData of type MutualAuthMarkerType.

# 3.2.5 CardApplicationStartSession

A session to the ICC is established when CardApplicationStartSession is invoked with the optional parameter of the StartSessionInputType, which MAY be subsequently used with the ConnectionHandle returned in the StartSessionOutputType.

![Figure](images/image_000013_3d61dde128b462e3.png)

This type specifies the structure of the DIDAuthenticationDataType when CardApplicationStartSession is called up.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>SharedSecurityState</td><td>If this flag is set to True, any channel which may have been established between the client application (or a SAM assigned to it) and the ICC is also used with the returned ConnectionHandle. If no such channel exists then one is established. If this element is missing or if it is False, a new logical channel is always established to the ICC. If the card does not support any logical channels, an error /resultminor/sal#functionNotSupported is returned.</td></tr><tr><td>DisableImplicitAuth</td><td>If authentication is necessary for access to the specified DIDs, this MAY be implicitly initiated by default (if this element is missing or is False). If this flag is set to True, the necessary authentication is not implicitly initiated and hence the error /resultminor/sal#securityConditionsNotSatisfied MAY occur.</td></tr></table>

![Figure](images/image_000014_c210ce21a1c2711b.png)

<!-- page: 28 -->

<table><tr><td colspan="2">This type specifies the structure of the DIDAuthenticationDataType in CardApplicationStartSessionResponse.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>ConnectionHandle</td><td>Enables use of the session opened within CardApplicationStartSession in future function calls. If the call does not create a new logical channel to the ICC (cf. SharedSecurityState above) this element MAY be omitted.</td></tr></table>

The procedure for setting up a session is approximately as follows:

1. Identify DID information for ICC by means of DIDGet and read out ICCSN by means of DataSetSelect and DSIRead.

2. Request a random number from ICC, form the challenge from the random number and ICCSN and invoke DIDAuthenticate for InternalAuthenticate on SAM.

3. Invocation of DIDAuthenticate for MutualAuthenticate on ICC with result from step 2.

4. Invocation of DIDAuthenticate for ExternalAuthenticate on SAM with result from Step 3.

## 3.2.6 DIDAuthenticate

DIDAuthenticate is used in this protocol for the following purposes:

• To invoke InternalAuthenticate

• To invoke MutualAuthenticate

• To invoke ExternalAuthenticate

### 3.2.6.1 To invoke InternalAuthenticate

![Figure](images/image_000015_a1de6b3b6465a55d.png)

This type specifies the structure of the DIDAuthenticationDataType for the Mutual Authentication protocol when DIDAuthenticate is invoked to request INTERNAL AUTHENTICATE.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>Challenge</td><td>Contains the challenge of the communication partner which is to be encrypted and assigned a MAC when INTERNAL AUTHENTICATE is requested.</td></tr></table>

### 3.2.6.2 To invoke MutualAuthenticate

The return to DIDAuthenticateResponse after INTERNALAUTHENTICATE, which also serves as the input for the next step (DIDAuthenticate for MUTUAL AUTHENTICATE), is as follows in this case:

<!-- page: 29 -->

![Figure](images/image_000016_142ade9885d651c0.png)

This type specifies the structure of the DIDAuthenticationDataType for the Mutual Authentication protocol when DIDAuthenticate is returned after INTERNAL AUTHENTICATE or before MUTUAL AUTHENTICATE.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>InternalCryptogram</td><td>Contains the cryptogram generated in the previous step.</td></tr></table>

## 3.2.6.3 To invoke ExternalAuthenticate

The return to DIDAuthenticateResponse after MUTUAL AUTHENTICATE, which also serves as the input for the next step (DIDAuthenticate for EXTERNAL AUTHENTICATE), is as follows in this case:

![Figure](images/image_000017_5e4616c69ae62841.png)

This type specifies the structure of the DIDAuthenticationDataType for the Mutual Authentication protocol when DIDAuthenticate is invoked to request EXTERNAL AUTHENTICATE.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>MutualCryptogram</td><td>Contains the cryptogram generated in the previous step.</td></tr></table>

## 3.2.7 Non-supported functions

The following functions are not supported with this protocol and return a corresponding error message /resultminor/sal#inappropriateProtocolForAction when called up:

- Encipher

- Decipher

- Hash

- Sign

- VerifySignature

- VerifyCertificate

## 3.2.8 Minimum requirements in terms of algorithms

This authentication protocol MAY be used with various cryptographic algorithms, but the following algorithms MUST be supported as a minimum in accordance with [eGK-1]:

<!-- page: 30 -->

- EncryptionAlgorithm
urn:oid:1.2.840.113549.3.7 for des-EDE3-CBC ::= { iso(1) member-body(2) us(840) rsadsi(113549) encryptionAlgorithm(3) des-ede3-cbc(7)}

- MacAlgorithm
urn:oid:1.2.840.113549.3.7 for des-EDE3-CBC ::= { iso(1) member-body(2) us(840) rsadsi(113549) encryptionAlgorithm(3) des-ede3-cbc(7)}

- DerivationAlgorithmSessionKeysAndCounter
urn:oid:1.2.840.63.0 for x9-63-scheme ::= { iso(1) member-body(2) US(840) ansi-x9-63(63) schemes(0) }

- MacAlgorithmForSessionKey
urn:oid:1.2.840.113549.3.7 for des-EDE3-CBC ::= { iso(1) member-body(2) us(840) rsadsi(113549) encryptionAlgorithm(3) des-ede3-cbc(7)}

- EncryptionAlgorithmForSessionKey
urn:oid:1.2.840.113549.3.7 for des-EDE3-CBC ::= { iso(11) member-body(2) us(840) rsadsi(113549) encryptionAlgorithm(3) des-ede3-cbc(7)}

## 3.3 Password Authenticated Connection Establishment

This protocol, defined in [TR-03110], provides a secure connection establishment between terminal and chip card based on weak passwords, e.g. PIN.

This protocol is identified by the URI urn:oid:0.4.0.127.0.7.2.2.4.

### 3.3.1 Marker

![Figure](images/image_000018_1a49c3e001433955.png)

This type specifies the structure of the DID marker for the PACE protocol.

<!-- page: 31 -->

<table><tr><td>Name</td><td>Description</td></tr><tr><td>PasswordRef</td><td>Contains the key reference of the PACE password.</td></tr><tr><td>PasswordValue</td><td>MAY contain the value of the password. If this element is missing, it is captured at the terminal.</td></tr><tr><td>minLength</td><td>MAY contain the minimum length of the password.</td></tr><tr><td>maxLength</td><td>MAY contain the maximum length of the password.</td></tr><tr><td>iso:StateInfo</td><td>MAY contain information on the designated states if more than one state is defined for the password object. Further details on the iso:StateInfo element are provided on page 16.</td></tr></table>

The DIDStateQualifier (see [TR-03112-4]) contains the Certificate Holder Authorization Template as defined in [TR-03110], i.e. including tag and length coding.

## 3.3.2 DIDCreate

DIDCreate uses DIDCreationData of type PACEMarkerType. If the password is missing, it is captured at the terminal or SAL.

## 3.3.3 DIDUpdate

The DIDUpdate function for the PACE protocol uses DIDUpdateData of the PACEMarkerType and is used to change the status of the password object (e.g. to reset the retry counter) or to change a PACE password.

If the current state is not operational it is necessary to initiate appropriate operations (cf. StateTransition) to move to an operational state. Once an operational state has been reached, the password MAY be changed. If the PasswordValue element is missing it is captured at an appropriate terminal.

## 3.3.4 DIDGet

In the case of DIDGet the DIDDiscoveryData of type PACEMarkerType are returned. Here the PasswordValue element is omitted, and the current value of a RetryCounter or UsageCounter is provided in the first State element.

## 3.3.5 DIDAuthenticate

The protocol is processed by a single invocation of DIDAuthenticate with the following entry:

<!-- page: 32 -->

![Figure](images/image_000019_bbc5a656a3f60959.png)

The PACEDIDAuthenticateInputType specifies the structure of the DIDAuthenticationDataType for the PACE protocol when DIDAuthenticate is invoked.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>Password</td><td>MAY contain the value of the password. If this element is missing, it is captured at the terminal or SAL. In the case of a remote terminal any password transmitted in this element is ignored and a warning (.../sal/PACE#PasswordIgnoredWarning) is returned.If the password entry fails, this MUST be duly displayed to the user on the client system so that the user MAY re-enter the password and, if necessary, reset the retry counter (cf. [TR-03110], Part 2) or cancel the entry.In the process the user SHOULD also be informed of the remaining number of attempts allowed to enter the password and, where applicable, be given the opportunity to reset the operating error counter. If the password entry process is cancelled after an incorrect entry and the number of remaining attempts to enter the password correctly is therefore known in the PICC SAL, this MUST be returned in the RetryCounter element.</td></tr><tr><td>Certificate</td><td>MAY contain the certificate of the terminal if a Terminal Authentication is to follow PACE. The relevant contents of the certificate (at least the Certification Authority Reference, Certificate Holder Reference, Certificate Holder Authorization Template (CHAT) including user-friendly display of rights, Certificate Effective Date, Certificate Expiration Date and, where present, Certificate Extensions) MUST be duly displayed to the user before the password is entered. The user MUST also be given the opportunity at this point to impose further restrictions on the CHAT and therefore on the effective access rights to the terminal or to cancel the operation without entering a password. The eCard-API-Framework MUST provide an appropriate user interface for these purposes.</td></tr><tr><td>Certificate</td><td>MAY contain a series of descriptors of the certificate</td></tr></table>

<!-- page: 33 -->

<table><tr><td>Description</td><td>(CertificateDescription, cf. [TR-03110], Part 3), the hash value of which is contained in the certificate as an extension.</td></tr><tr><td>RequestedCHAT</td><td>If the full rights specified in the certificate should not be used, a CHAT already restricted by the eService MAY be transferred to the user. It SHOULD be possible, applying the principle of data economy, to configure which CHAT is to be transferred with which certificates and in which cases.</td></tr><tr><td>ReturnEF CardAccess</td><td>MAY be used to request the return of the ASN.1-encoded SecurityInfos from the EF.CardAccess file (cf. [TR-03110], Part 3).If this element is absent or FALSE, no SecurityInfos are returned. If this element is set but no EF.CardAccess file is available on the card, a warning is returned (../sal/PACE#EFCardAccessNotFoundExceptionWarning).</td></tr></table>

The return in DIDAuthenticateResponse is of the PACEDIDAuthenticateOutputType and is as follows:

![Figure](images/image_000020_b80421f095488319.png)

This type specifies the structure of the DIDAuthenticationDataType for the PACE protocol when DIDAuthenticate is returned.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>RetryCounter</td><td>If the user verification process failed, this contains the current value of the RetryCounter.</td></tr><tr><td>CertificateHolder Authorization Template</td><td>If the user has imposed further restrictions on the CHAT transmitted by the eService, such that the actual access rights do not correspond with the access rights which might potentially ensue from the certificate, the eService SAL SHOULD be informed of the CHAT restricted by the user in this manner.</td></tr><tr><td>Certification Authority Reference</td><td>Contains up to two references to the certification authority, which MAY be used in the context of the Terminal Authentication to verify the terminal certificate. If two references are returned, the first reference is the more current of the two.</td></tr><tr><td>EFCardAccess</td><td>MAY contain the ASN.1-encoded SecurityInfos from the</td></tr></table>

<!-- page: 34 -->

# 3.3.6 CardApplicationStartSession

The execution of the PACE protocol MAY also be initiated by invoking
<MERGE>

CardApplicationStartSession. In this case the AuthenticationProtocolData elements are of the PACEDIDAuthenticateInputType described above on invocation and of the PACEDIDAuthenticateOutputType on their return.

# 3.3.7 Non-supported functions

The following functions are not supported with this protocol and return a corresponding error message /resultminor/sal#inappropriateProtocolForAction when invoked:

- Encipher

- Decipher

- GetRandom

- Hash

- Sign

- VerifySignature

- VerifyCertificate

# 3.4 Chip Authentication

Chip Authentication is defined in [TR-03110]. Two versions of this protocol must be distinguished:

- The Chip Authentication in Version 2 MUST be preceded Terminal Authentication, and therefore the fresh key pair does not have to be generated during Chip Authentication.

- For the generation of secure messaging keys, $ K_{Enc} $ and $ K_{MAC} $, a random value $ r_{PICC,CA} $ selected by the PICC is included.

- In Version 2 an explicit authentication process occurs, whereas authentication in Version 1 is implicit.

This protocol is identified by the URI urn:oid:0.4.0.127.0.7.2.2.3.

## 3.4.1 Marker

![Figure](images/image_000021_5f228e4b9517c9ba.png)

<!-- page: 35 -->

<table><tr><td colspan="2">This type specifies the structure of the DID marker for the Chip Authentication protocol.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>KeyId</td><td>MAY contain the local key identifier, if the PICC provides multiple public keys for Chip Authentication..</td></tr></table>

# 3.4.2 DIDCreate

![Figure](images/image_000022_0cb5609e2f3aecc0.png)

This type specifies the structure of the DIDUpdateDataType for the Chip Authentication protocol.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>KeyInfo</td><td>Contains information on the private key for the Chip Authentication protocol (details on CAKeyInfoType are given below).</td></tr><tr><td>Marker</td><td>Contains the marker for the Chip Authentication protocol (see Section 3.4.1). If the generateFlag alternative is selected in the KeyInfo element described below, and if the CAPublicKey element is also contained in the Marker (see above), this is ignored and a corresponding warning is returned (.../sal/ChipAuth#PublicKeyIgnoredWarning).</td></tr></table>

![Figure](images/image_000023_d705e00738e97b11.png)

The CAKeyInfoType is used for the definition of DIDUpdateDataType.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>PrivateKey Value</td><td>The private key for the Chip Authentication protocol MAY be imported by means of this element. Details on the KeyValueType are provided below.</td></tr><tr><td>generateFlag</td><td>This element MAY be used to initiate random generation of the private key in the card.</td></tr></table>

<!-- page: 36 -->

![Figure](images/image_000024_22e53066509468a6.png)

The KeyValueType contains key information and an optional format specification.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>KeyValue</td><td>Contains the value of the key (in the specified format).</td></tr><tr><td>Format</td><td>MAY contain the URI of the format employed.</td></tr></table>

# 3.4.3 DIDUpdate

In the case of DIDUpdate the DIDUpdateData are of Type CAUpdateDataType defined above.

# 3.4.4 DIDGet

In the case of DIDGet there is a return of DIDStructure containing data of the type CAMarkerType.

# 3.4.5 DIDAuthenticate

The Chip Authentication protocol is implemented by the following request sequence:

1. DIDGet MAY be used to obtain the Marker (cf. Section 3.4.1) of the card which especially contains the domain parameters and the public key.

2. An ephemeral key pair is then generated in Version 1 of the protocol using the domain parameters. In Version 2 of the protocol the key pair was previously generated in the scope of Terminal Authentication. In each case DIDAuthenticate is now invoked on the PICC SAL by the eService SAL, whereby the AuthenticationProtocolData element is of the CAInputType (see below) and contains the public key of the terminal.

3. The card and the terminal are now able to calculate the key that was jointly agreed on. The card also calculates the hash value of the public key of the terminal and, if Version 2 of the Chip Authentication protocol is running, compares this with the key received from the terminal during Terminal Authentication. In this case (Version 2), in response to the DIDAuthenticate request, a AuthenticationProtocolData element of type CAAuthenticationTokenType, which is explained below, is sent by the card in step 2. Otherwise (Version 1) the returned AuthenticationProtocolData is empty.

4. Apart from this, Passive Authentication MUST be performed directly after (Version 1) or before (Version 2) the execution of the Chip Authentication protocol to ensure the authenticity of the card's public key. The SAL (of the eService) is responsible for checking the signature stored in EF.CardSecurity and, where applicable, for checking corresponding certificates up to a trustworthy root.

<!-- page: 37 -->

![Figure](images/image_000025_e7f032406613092d.png)

This type specifies the structure of the CAInputType used in step 2.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>PublicKey</td><td>Contains the public key of the terminal. The structure of the SubjectPublicKeyInfoType is explained below.</td></tr><tr><td colspan="2"></td></tr></table>

The PublicKey element above and the RootKey element in the TADIDUpdateDataType (cf. page 40) is of the SubjectPublicKeyInfoType.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>Algorithm</td><td>Specifies the algorithm used. The structure of the AlgorithmIdentifierType is described below.</td></tr><tr><td>SubjectPublicKey</td><td>Contains the public key.</td></tr></table>

![Figure](images/image_000026_04be1f75a8b25eb6.png)

The AlgorithmIdentifierType is used for the definition of the SubjectPublicKeyInfoType above.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>Algorithm</td><td>Contains the URI of the algorithm.</td></tr><tr><td>Parameters</td><td>Contains the parameters required for the respective algorithm.</td></tr></table>

<!-- page: 38 -->

![Figure](images/image_000027_4d2857ac51aa6d2d.png)

This type specifies the structure of the CAAuthenticationTokenType used in step 3.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>AuthenticationToken</td><td>Contains the authentication token (\( T_{PICC} \)).</td></tr><tr><td>Nonce</td><td>Contains the random number (\( r_{PICC,CA} \)).</td></tr></table>

## 3.4.6 Non-supported functions

The following functions are not supported with this protocol and return a corresponding error message /resultminor/sal#inappropriateProtocolForAction when called:

- CardApplicationStartSession

- Encipher

- Decipher

- GetRandom

- Hash

- Sign

- VerifySignature

- VerifyCertificate

# 3.5 Terminal Authentication

Terminal Authentication is defined in [TR-03110]. Two versions of this protocol must be distinguished:

- In Version 2 of Terminal Authentication a key pair is generated and committed to for use in a subsequent Chip Authentication Version 2.

This protocol is identified by the URI urn:oid:0.4.0.127.0.7.2.2.2.

## 3.5.1 Marker

There is only an empty DID marker for the Terminal Authentication protocol, because the necessary information is entirely contained in the standardized EF.CardAccess and EF.CardSecurity files.

The DIDStateQualifier (see [TR-03112-4]) MUST contain the Certificate Holder Authorization Template as defined in [TR-03110], i.e. including tag and length coding.

<!-- page: 39 -->

# 3.5.2 DIDCreate

![Figure](images/image_000028_8de3bb7caaab589c.png)

This type specifies the structure of the DIDUpdateDataType for the Terminal Authentication protocol.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>RootKey</td><td>Contains the trusted root key. The structure of the SubjectPublicKeyInfoType is explained on page 38.</td></tr></table>

# 3.5.3 DIDUpdate

DIDUpdate uses the DIDUpdateDataType defined above.

# 3.5.4 DIDGet

In the case of DIDGet there is a return of DIDStructure containing data of the type TAMarkerType.

# 3.5.5 DIDAuthenticate

The protocol is implemented by the following requests of DIDAuthenticate from the terminal to the card:

1. When DIDAuthenticate is first invoked with AuthenticationProtocolData of the TADIDAuthInputType, the certificate chain is transmitted along with the hash value (in Version 2) of the newly generated public key as well as any other auxiliary data which may require authentication (e.g. for age verification).

2. The returned AuthenticationProtocolData are of type TADIDAuthOutputType and contain the "card identity" ID $ _{PICC} $ (IDPICC) and the random number r$ _{PICCTA} $ (Challenge).

3. When DIDAauthenticate is invoked for the second time with AuthenticationProtocolData of the TADIDAuthExternalAuthType, the signature generated by the terminal is ultimately transmitted to the card for verification.

<!-- page: 40 -->

![Figure](images/image_000029_8cd550a6d3159891.png)

The type specifies the structure of the TADIDAuthInputType used in the first step.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>Certificate</td><td>Contains a certificate.</td></tr><tr><td>CertificateType</td><td>MAY specify the type of certificate (cf. VerifyCertificate in [TR-03112-4]).</td></tr><tr><td>Authenticated AuxiliaryData</td><td>MAY contain additional data which are used to check the validity of the card or for age verification. These data MUST be provided in the form specified in [TR-03110], Part 3. For each piece of data transmitted for additional verification after successful Terminal Authentication, a Verify command is requested (e.g. with OID 0.4.0.127.0.7.3.1.4.1 (id-auxiliaryData-1) for age verification, with 0.4.0.127.0.7.3.1.4.2 (id-auxiliaryData-2) for the document validity verification or with 0.4.0.127.0.7.3.1.4.3 (id-auxiliaryData-3) to verify municipality citizenship, cf. also [TR-03110], Part 3). The corresponding result of these verification steps is returned in the Result element of the response of the second DIDAuthenticate request (cf. also TADIDAuthExternalAuthType , page 42).If the specified DID only supports Version 1 of the Terminal Authentication protocol, the warning .../sal/FunctionalityByCurrentProtocolVersionNotSupportedWarning is returned.</td></tr><tr><td>Compressed Ephemeral PublicKey</td><td>MAY contain the compressed public key of the key pair which has been newly generated by the terminal. In accordance with [TR-03110], Part 3, this MAY either be the SHA-1 hash value (Diffie-Hellman) or the x -coordinate of the group element (Elliptic Curve Diffie-Hellman).If the specified DID only supports Version 1 of the Terminal Authentication protocol, the warning .../sal/FunctionalityByCurrentProtocolVersionNotSupportedWarning is returned.</td></tr></table>

<!-- page: 41 -->

![Figure](images/image_000030_5109ff7930fd9cea.png)

This type specifies the structure of the TADIDAuthOutputType returned by the card in step 2.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>Challenge</td><td>Contains the random number generated by the card \( r_{PICC,TA} \).</td></tr><tr><td>IDPICC</td><td>MAY contain the “card identity” ID \( _{PICC} \). As stipulated in [TR-03110], Section 4.4, this involves the Doc# from the MRZ in case of BAC or the compressed ephemeral public keys of the PICC in case of PACE. In the case of a loyal-stack configuration, where the card identity is already known to the terminal, this element MAY be omitted.</td></tr></table>

![Figure](images/image_000031_514a5700f6acfcf1.png)

This type specifies the structure of the TADIDAuthExternalAuthType sent in step 3, which is verified by the card.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>Signature</td><td>Is the signature of the terminal which has to be verified by the card in the scope of Terminal Authentication.The results of the verification of this signature and, where applicable, of the additional verification steps (cf. Authenticated AuxiliaryData, page 41) are returned following this invocation of DIDAuthenticate. If these additional verification steps fail, the following warnings.../sal/EAC#AgeVerificationFailedWarning.../sal/EAC#DocumentValidityVerificationFailedWarning.../sal/EAC#CommunityVerificationFailedWarningare returned.</td></tr></table>

In addition, the VERIFY commands which may be required to check the additional data for the PICC validity check or for the age verification by means of APDUs protected by secure messaging and the Transmit function are sent to the card (cf. [TR-03110], Part 3).

<!-- page: 42 -->

# 3.5.6 Non-supported functions

The following functions are not supported with this protocol and return a corresponding error message /resultminor/sal#inappropriateProtocolForAction when invoked:

• CardApplicationStartSession

- Encipher

- Decipher

- GetRandom

- Hash

- Sign

- VerifySignature

# 3.6 Extended Access Control

This protocol specified in [TR-03110] forms the framework for mutual authentication with keys exchanged using the Extended Access Control protocol.

The identifier for this protocol is urn:oid:1.3.162.15480.3.0.14 for iso(1) identified-organization (3) CEN (162) CEN 15480 (15480) part3(3) annex-a(0) extended-access-control-protocol(14)

The following protocol variant is available for this purpose:

- urn:oid:1.3.162.15480.3.0.14.2 for EAC Version 2 in accordance with [TR-03110], which comprises the following sub-protocols:

- Password Authenticated Connection Establishment (PACE) in accordance with [TR-03110]

- Chip Authentication version 2 (CA) in accordance with [TR-03110]

- Terminal Authentication version 2 (TA) in accordance with [TR-03110]

- Restricted Identification (RI) in accordance with [TR-03110]

## 3.6.1 EAC protocol specification

The Extended Access Control (EAC) protocol is specified in the following sections:

- Marker

- Call and return of CardApplicationStartSession

• Overview of EAC protocol sequence

• Phase 1 - Extended PACE protocol

• Phase 2 - Combination of Terminal and Chip Authentication

• Phase 2b - Optional additional message with signature forwarded separately

• Secure messaging with APDU batches

<!-- page: 43 -->

# 3.6.2 Marker

A DID for the EAC protocol has the following marker structure, making reference only to existing DIDs for the PACE, Chip Authentication, Terminal Authentication and, where applicable, the Restricted Identification protocol.

![Figure](images/image_000032_c2f9db6f4d499b03.png)

This type specifies the structure of the DID marker for the EAC protocol.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>PACEDID</td><td>Contains a reference to a DID for the PACE protocol in Version 2 (details on such DIDs are given in Section 3.3).</td></tr><tr><td>CADID</td><td>Contains a reference to a DID for the Chip Authentication protocol (details on such DIDs are given in Section 3.4).</td></tr><tr><td>TADID</td><td>Contains a reference to a DID for the Terminal Authentication protocol (details on such DIDs are given in Section 3.5).</td></tr><tr><td>RIDID</td><td>MAY contain a reference to a DID for the Restricted Identification protocol (details on such DIDs are given in Section 3.7).</td></tr></table>

The DIDStateQualifier (see [TR-03112-4]) MUST contain the Certificate Holder Authorization Template as defined in [TR-03110], i.e. including tag and length coding.

# 3.6.3 Call and return of CardApplicationStartSession

The protected channel to the card by means of EAC is established by requesting CardApplicationStartSession with a corresponding DID for the EAC protocol. In this context the DIDName refers to the DID on the PICC with the marker structure defined in Section 3.6.2. The AuthenticationProtocolData are of type EACSessionInputType explained in more detail below, through which the optional test sequences for age verification, document validity and municipality citizenship MAY be specified and / or the generation of a sector-specific pseudonym MAY be requested.

If required, a differentiation MAY also be made between different eService keys (with different certificates and authorisations) using the SAMConnectionHandle. Handles for the keys/certificates, which are currently available to the eService SAL are returned without additional parameters when CardApplicationPath is called.

<!-- page: 44 -->

![Figure](images/image_000033_78f2e0727dad4e87.png)

This type specifies the structure of the AuthenticationProtocolData when CardApplicationStartSession is called up with the EAC protocol.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>RequiredAge</td><td>MAY be used for age verification with a specific minimum age. If this element is missing, the age is not verified. This element is converted by the eService SAL into the format required for the PICC (cf.AuthenticatedAuxiliaryData in TADIDAuthInputType in Section 3.5.5 and [TR-03110], Part 3).If the age verification process fails, a warning is returned in the AgeVerification element explained below (.../sal/mEAC#AgeVerificationFailedWarning).</td></tr><tr><td>RequiredCommunity</td><td>MAY be used to check whether the citizen is affiliated with a certain municipality.If the community affiliation process fails, a warning is returned in the CommunityVerification element explained below (.../sal/mEAC#CommunityVerificationFailedWarning).</td></tr></table>

<!-- page: 45 -->

<table><tr><td></td><td>If this element is missing, the citizenship is not checked.</td></tr><tr><td>VerifyDocument Validity</td><td>MAY specify whether the current document validity will be checked. If this element is missing or FALSE, the document validity is not checked. This element is converted by the eService SAL into the format required for the PICC (cf. Authenticated-AuxiliaryData in TADIDAuthInputType in Section 3.5.5 and [TR-03110], Part 3).If the document validity check fails, the warning (.../sal/mEAC#DocumentValidityVerificationFailed) is returned.</td></tr><tr><td>PerformRestricted Identification</td><td>MAY specify whether the sector-specific pseudonym is to be calculated once the trustworthy channel has been established between the eService and PICC with the Restricted Identification protocol.</td></tr><tr><td>RequiredCHAT</td><td>If the eService does not want to use the full access rights provided by the CHAT of the addressed certificate or leave it up to the configuration of the eService-SAL, it MAY explicitly specify the required CHAT here.</td></tr><tr><td>OptionalCHAT</td><td>In a similar manner the eService MAY specify optional access rights.</td></tr><tr><td>DataSetToBeRead</td><td>In order to minimise the number of messages which have to be sent via the network, it is possible to send the necessary APDUs for the Restricted Identification protocol together with the APDUs for the data readout in one single Transmit request (cf. [TR-03112-6]). To allow this, the data groups which are to be read out must be specified when invoking CardApplicationStartSession, with one DataSetToBeRead element available for each data set to be read out.</td></tr><tr><td>TransactionInfo</td><td>This element MAY contain transaction-related information, which MUST be displayed in the eID-PIN dialogue before the PACE-protocol is performed.</td></tr></table>

In response to the CardApplicationStartSession request, a

CardApplicationStartSessionResponse is returned with AuthenticationProtocolData of the EACSessionOutputType.

<!-- page: 46 -->

![Figure](images/image_000034_1a7702a404c1654b.png)

This type specifies the structure of the AuthenticationProtocolData in CardApplicationStartSessionResponse with the EAC protocol.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>AgeVerification</td><td>If a RequiredAge element was transferred on invocation, the result of the age verification is returned in this element. If the check was successful, the returned URI is .../resultmajor#ok, whereas the error code returned if the age verification failed is .../sal/EAC#AgeVerificationFailedWarning.</td></tr><tr><td>Community Verification</td><td>If a RequiredCommunity element was transferred on invocation, the result of the citizenship check is returned in this element. If the check was successful, the returned URI is .../resultmajor#ok, whereas the error code returned if the citizenship check failed is .../sal/EAC#CommunityVerific ationFailedWarning.</td></tr><tr><td>DocumentValidity Verification</td><td>If the document validity check was requested with the VerifyDocumentValidity element, which is assigned the status True, the result of this check is returned in this element. If the check is successful, the returned URI is .../resultmajor#ok, whereas the error code .../sal/EAC#DocumentValidityVerificationFailed is re turned if the document validity check fails.</td></tr><tr><td>SectorSpecific Identifier</td><td>If the PerformRestrictedIdentification element was used to request the calculation of the sector-specific pseudonym, this is returned here.</td></tr><tr><td>DataSet</td><td>In response to each DataSet request either its content or an error message, indicating that readout was unsuccessful is returned. The precise structure of this element is explained in detail below.</td></tr></table>

<!-- page: 47 -->

![Figure](images/image_000035_59809be8d1a12cc9.png)

For each DataSetToBeRead element in the request, a corresponding DataSet element is returned.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>DataSetName</td><td>Contains the name of the DataSet.</td></tr><tr><td>dss:Result</td><td>Contains the result of the request. If the DataSet readout was successful, the URI returned in the ResultMajor element is .../resultmajor#ok.If the process fails, the URI returned in the ResultMajor element is .../resultmajor#error and, in addition, further details are returned in the ResultMinor element as to the cause of the error, distinguishing between the following cases: /resultminor/sal#unknownDataSetName /resultminor/sal#securityConditionsNotSatisfied /resultminor/sal#prerequisitesNotSatisfied</td></tr><tr><td>DSI</td><td>Is available once for each Data Structure for Interoperability contained in the DataSet. See below for details.</td></tr><tr><td></td><td></td></tr><tr><td colspan="2">The DSI element is part of DataSet.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>DSIName</td><td>Contains the name of the Data Structure for Interoperability (DSI).</td></tr><tr><td>dss:Result</td><td>Contains the result of the request. If the DSI readout was successful, the message returned in the ResultMajor element is .../resultmajor#ok.If the process fails, the message returned in the ResultMajor element is .../resultmajor#error and, in addition, further details are returned in the ResultMinor element as to the cause of the error, distinguishing between the</td></tr></table>

<!-- page: 48 -->

<table><tr><td></td><td>following cases: /resultminor/sal#unknownDSIName /resultminor/sal#prerequisitesNotSatisfied /resultminor/sal#securityConditionsNotSatisfied</td></tr><tr><td>DSIContent</td><td>The content of the DSI is returned here if the process is successful.</td></tr></table>

# 3.6.4 Overview of EAC protocol sequence

The sequence between both SAL instances after invocation of CardApplicationStartSession on the eService SAL is shown in Figure 2.

## 3.6.4.1 Phase 1 - Extended PACE protocol

The eService-SAL invokes DIDAuthenticate with the DIDName provided for PACE (cf. PACEDID element in Section 3.6.2) and AuthenticationProtocolData of the EAC1InputType explained in more detail below.

The eService certificate, the corresponding DV certificate and additional link certificates are transferred in this process and MAY be verified by the client SAL. If the verification fails, the user MUST be informed accordingly and the authentication protocol MUST be aborted.

![Figure](images/image_000036_9c13ff96a3df43a7.png)

<!-- page: 49 -->

The DIDAuthenticate-message also contains corresponding certificate descriptions (see specification of the ASN.1-based CertificateDescription structure in [TR-03110], Part 3), information about the required and optional Card Holder Authorization Template (CHAT) (RequiredCHAT and OptionalCHAT), the AuthenticatedAuxiliaryData prepared for the chip and additional TransactionInfo, if required.

The file EF.CardAccess is read out and, following the PACE protocol process, the challenge for the Terminal Authentication is requested from the chip.

The data described are returned in the AuthenticationProtocolData of type EAC1OutputType, which is explained in more detail below. If this process is successful the ASN.1-encoded SecurityInfo structure from EF.CardAccess and the “card identity” ID PICC (see [TR-03110], Part 2) is returned.

If the CertificateHolderAuthorizationTemplate(CHAT) has been further restricted by the user it will be returned. If the client SAL has not been able to build a PICC-verifiable certificate chain there will be up to two CertificationAuthorityReference elements, which specify the root keys that are available for the certificate verification on the PICC. The SecurityInfos structure from the EF.CardAccess file contains the domain parameters which are used in the next step to generate a fresh key pair.

![Figure](images/image_000037_7d7fde310fa76c4e.png)

The EAC1InputType specifies the structure of the DIDAuthenticationDataType for the "Extended PACE protocol" on invoking DIDAuthenticate within the EAC protocol (EAC).

<table><tr><td>Name</td><td>Description</td></tr><tr><td>Certificate</td><td>MUST contain exactly one eService certificate and the corresponding DV certificate. Additional link-certificates MAY be included. The eService SAL SHOULD include all link-certificates known to the eService.The client SAL MAY pre-verify the eService certificate according to [TR-03110], Part 3, before display. In this case the client SAL MUST maintain trust point(s)</td></tr></table>

<!-- page: 50 -->

<table><tr><td></td><td>according to [TR-03110], Part 3 (the role of MRTD chip must be performed by the client SAL). This includes secure storage of the trust point(s) and update of trust point(s) according to the rules in [TR-03110], Part 3. If the verification fails, the user MUST be informed accordingly and the authentication protocol MUST be aborted.</td></tr><tr><td>Certificate Description</td><td>The client SAL MUST check that exactly one CertificateDescription-element is present and MUST display the content of this element in a suitable manner before capturing the PIN and performing the PACE-protocol.</td></tr><tr><td></td><td></td></tr><tr><td>RequiredCHAT</td><td>Specifies the data, which are required by the eService.If the full rights specified in the certificate are not supposed to be used, a CHAT already restricted by the eService MAY be transferred to the client SAL. It SHOULD be possible, applying the principle of data-minimization, to configure the eService SAL to dictate which CHAT is transferred with which certificates and in which cases.</td></tr><tr><td>OptionalCHAT</td><td>Specifies the data, which are requested by the eService, but which transmission may be suppressed by the user.</td></tr><tr><td>Authenticated AuxiliaryData</td><td>MAY contain additional data which are used to check the validity of the card, verify the age or check municipality citizenship.These data MUST be relayed in the form specified in [TR-03110], Part 3. For each piece of data transmitted for additional verification after successful Terminal Authentication, a Verify command is requested (e.g. with OID 0.4.0.127.0.7.3.1.4.1 (id-auxiliaryData-1) for age verification, with 0.4.0.127.0.7.3.1.4.2 (id-auxiliaryData-2) for the document validity check or with 0.4.0.127.0.7.3.1.4.3 (id-auxiliaryData-3) to check municipality citizenship, cf. also [TR-03110], Part 3.</td></tr><tr><td>TransactionInfo</td><td>This element MAY contain transaction-related information, which MUST be displayed in the eID-PIN dialogue before the PACE-protocol is performed.</td></tr></table>

A DIDAuthenticateResponse element with AuthenticationProtocolData of type EAC1OutputType is returned in response to this request:

<!-- page: 51 -->

![Figure](images/image_000038_f42b629c5d792fea.png)

This type specifies the structure of the DIDAuthenticationDataType for the PACE protocol when DIDAuthentication is returned.

<table><tr><td>Name</td><td>Description</td></tr><tr><td></td><td></td></tr><tr><td>CertificateHolder Authorization Template</td><td>If the user has imposed further restrictions on the CHAT transmitted by the eService, such that the actual access rights do not correspond with the access rights which might potentially ensue from the certificate, the eService SAL MUST be informed of the CHAT restricted by the user in this manner.</td></tr><tr><td>Certification AuthorityReference</td><td>As part of the Terminal Authentication the client SAL SHALL build a PICC-verifiable certificate chain from the certificates provided by the eService. The client SAL MAY also use certificates known to the client from other sources (e.g. internal certificate stores) to build a chain.This element MUST be present if the client SAL is not able to build a PICC-verifiable certificate chain. In that case the element contains up to two references to the certification authority, which are provided by the chip (see [TR-03110], Part 3). If two references are returned, the first reference is the more current of the two.</td></tr><tr><td>EFCardAccess</td><td>MUST contain the ASN.1-coded SecurityInfos from the EF.CardAccess file (cf. [TR-03110], Table A.1).</td></tr><tr><td>IDPICC</td><td>MUST contain the “card identity” \( ID_{PICC} \). As stipulated in [TR-03110], Part 2, this involves the compressed ephemeral public key of the PICC in case of PACE. The eService SAL MUST check that this element occurs exactly once.</td></tr><tr><td>Challenge</td><td>MUST contain the random number generated by the PICC, \( r_{PICC,TA} \), which is signed by the eService SAL during the Terminal Authentication. The eService SAL MUST check that this element occurs exactly once.</td></tr></table>

<!-- page: 52 -->

# 3.6.4.2 Phase 2 - Combination of Terminal and Chip Authentication

Using the Chip Authentication domain parameters (see SecurityInfo structure above), the eService SAL generates a fresh key pair in the next step, forms an appropriate chain of additionally required certificates and finally, where required, signs the Challenge which has been transmitted.

The eService SAL then invokes DIDAuthenticate for the CADID (cf. Section 3.6.2) and relays AuthenticationProtocolData of type EAC2InputType, which is described in more detail below, to the client SAL. In addition to the certificate chain applicable to the PICC, this element contains the newly generated public key EphemeralPublicKey. The certificate chain is verified by the PICC.

The signature generated by the terminal (Signature) is checked by means of EXTERNAL AUTHENTICATE. The file EF.CardSecurity is read out and Chip Authentication is executed by invoking MSE:SET AT and GENERAL AUTHENTICATE. The results of these actions (EF.CardSecurity, authentication token and nonce) are returned to the eService SAL in AuthenticationProtocolData of type EAC2OutputType, which is explained in more detail below.

Note: Non-conforming eService SALs might omit the signature in EAC2InputType. In this case, the Client SAL SHALL return the Challenge again in EAC2OutputType.

![Figure](images/image_000039_d5ccd475e9c1a8b8.png)

This type specifies the structure of the EAC2InputType which is used in the EAC protocol on the second request of DIDAuthenticate.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>Certificate</td><td>The Certificate element MAY occur any number of times and contains a certificate in each case so that, together with the eService certificate already transmitted, the resulting overall chain is one which is verifiable by the PICC.The sender MUST NOT include an eService certificate. The receiver MUST ignore eService certificates contained in this element.The receiver MAY additionally use certificates known to the receiver to build a complete certificate chain.This element MUST be provided if the element CertificationAuthorityReference in EAC1OutputType is</td></tr></table>

<!-- page: 53 -->

<table><tr><td></td><td>present. If the element CertificationAuthorityReference is not present, the client SAL SHALL build a chain from the certificates transmitted in Phase 1 which is verifiable by the PICC.</td></tr><tr><td>EphemeralPublicKey</td><td>MUST contain the public key of the key pair newly generated by the eService SAL. The key SHALL be encoded as unsigned integer (DH keys) or elliptic curve point (ECDH keys) according to [TR-03110], Part 3, Appendix D. In case of ECDH keys this implies the uncompressed encoding according to [TR-03111], i.e. including encoding indicator 0x04.The client SAL MUST check that this element occurs exactly once.</td></tr><tr><td>Signature</td><td>MUST contain the signature generated by the eService SAL during Terminal Authentication.</td></tr></table>

AuthenticationProtocolData of type EAC2OutputType are returned in the subsequent DIDAuthenticateResponse.

![Figure](images/image_000040_badf183c1e2f0870.png)

This type specifies the structure of the EAC2OutputType which is used in the EAC protocol on the second request of DIDAuthenticate. If the Challenge has already been returned in the previous message (cf. EAC1OutputType), the elements EFCardSecurity, AuthenticationToken and Nonce are returned. Otherwise the Challenge element is returned at this point.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>EFCardSecurity</td><td>Contains a SignedData structure in accordance with [RFC3852] which contains the full SecurityInfo structure in the content data (EncapsulatedContentInfo). This signature is checked by the eService SAL during Passive Authentication.The eService SAL MUST check that this element occurs exactly once.</td></tr><tr><td>AuthenticationToken</td><td>Contains the authentication token (\( T_{PICC} \)).The eService SAL MUST check that this element occurs exactly once.</td></tr><tr><td>Nonce</td><td>Contains the random number (\( r_{PICC,CA} \)).</td></tr></table>

<!-- page: 54 -->

<table><tr><td></td><td>The eService SAL MUST check that this element occurs exactly once.</td></tr><tr><td>Challenge</td><td>SHALL contain the Challenge from the PICC if no signature was sent to the client SAL in EAC2InputType.If a Challenge is included in this message although a signature was sent to the client SAL in EAC2InputType, the eService SAL MUST abort the authentication procedure.</td></tr></table>

# 3.6.4.3 Phase 2b - Conditional additional message with signature

If the signature has not already been transmitted with EAC2InputType, an additional invocation of DIDAuthenticate with AuthenticationProtocolData of type EACAdditionalMessageType is required to transmit the terminal signature to the PICC where it is checked by invoking EXTERNAL AUTHENTICATE.

The file EF.CardSecurity is read out and Chip Authentication is executed by invoking MSE:SET AT and GENERAL AUTHENTICATE. The result of these actions is then returned to the eService SAL in AuthenticationProtocolData of type EAC2OutputType, as detailed above.

![Figure](images/image_000041_a10176e97f2e279f.png)

This type specifies the structure of the EACAdditionalInputType which is used in the optional additional message that is required if the Challenge was not included in the first phase.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>Signature</td><td>SHALL contain the signature generated by the eService SAL during Terminal Authentication.</td></tr></table>

AuthenticationProtocolData of type EAC2OutputType (cf. Section 3.6.4.2) are returned in the subsequent DIDAuthenticateResponse and in this case the elements EFCardSecurity, AuthenticationToken and Nonce MUST be included.

# 3.6.4.4 Secure messaging with APDU batches

If the signature extracted from EFCardSecurity (Passive Authentication) and the authentication token generated in the Chip Authentication process are verified, the eService SAL MAY then communicate with the PICC via APDUs protected by secure messaging in order to – according to the information requested by means of CardApplicationStartSession – request the generation of the sector-specific pseudonym, perform additional checks or read out certain data stored on the PICC. The APDUs required for this MAY be calculated in advance by the eService SAL and transferred as a batch using the Transmit function from Part 6 of this Guideline via the network to the IFD-Layer on the side of the PICC. The IFD-Layer on the side of the PICC in turn sends the APDUs prepared by the eService SAL to the PICC in sequence and logs the respective response APDUs, which are ultimately sent back to the eService SAL as a collective batch in the TransmitResponse.

<!-- page: 55 -->

# 3.6.5 DIDCreate, DIDUpdate and DIDGet

The requests of DIDCreate, DIDUpdate and DIDGet each use an element of the EACMarkerType as the input parameter (with DIDCreate and DIDUpdate) or the output parameter (with DIDGet), respectively.

# 3.6.6 Non-supported functions

The following functions are not supported with this protocol and return a corresponding error message /resultminor/sal#inappropriateProtocolForAction when invoked:

• DIDAuthenticate

- Encipher

- Decipher

- GetRandom

- Hash

- Sign

- VerifySignature

- VerifyCertificate

# 3.7 Restricted Identification

The Restricted Identification protocol is used to generate a sector-specific pseudonym and is defined in [TR-03110].

## 3.7.1 Marker

![Figure](images/image_000042_5dcdb7d9a9722663.png)

This type specifies the structure of the DID marker for the Restricted Identification protocol.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>KeyId</td><td>MAY contain the local key identifier, if the PICC provides multiple keys for Restricted Identification.</td></tr></table>

<!-- page: 56 -->

# 3.7.2 DIDCreate

![Figure](images/image_000043_333375441c05c441.png)

This type specifies the structure of the DIDUpdateDataType for the Restricted Identification protocol.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>KeyInfo</td><td>Contains information on the key material for the DID. Details on the CAKeyInfoType are given on page 36.</td></tr><tr><td>Marker</td><td>Contains additional information on the DID. Details on the RIMarkerType are given in Section 3.7.1.</td></tr></table>

# 3.7.3 DIDUpdate

DIDUpdate uses the RIDIDUpdateDataType defined above.

# 3.7.4 DIDGet

DIDGet returns a DIDStructure, which contains a marker of type RIMarkerType.

# 3.7.5 DIDAuthenticate

For cards, which do not require secure messaging for performing the Restricted Identification protocol, this protocol is implemented by taking the following steps:

- The sector-specific public key of the terminal for Restricted Identification including the domain parameters is transmitted to the card in a DIDAuthenticate request, whereby the AuthenticationProtocolData is of type RIDIDAuthInputType.

- The card calculates the sector-specific pseudonym and returns it in DIDAuthenticateResponse, which contains AuthenticationProtocolData of type RIDIDAuthOutputType.

![Figure](images/image_000044_0ce06c31b2beec60.png)

The type specifies the structure of the RIDIDAuthInputType used in step 1.

<table><tr><td>Name</td><td>Description</td></tr></table>

<!-- page: 57 -->

<table><tr><td>SectorPublicKey</td><td>Contains the sector-specific public key including the domain parameters, as specified in [TR-03110], Part 3.</td></tr></table>

![Figure](images/image_000045_1db48f91eaa2c0ff.png)

The type specifies the structure of the RIDIDAuthOutputType used in step 2.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>SectorSpecificIdentifier</td><td>Contains the sector-specific pseudonym.</td></tr></table>

# 3.7.6 Non-supported functions

The following functions are not supported with this protocol and return a corresponding error message /resultminor/sal#inappropriateProtocolForAction when called:

• CardApplicationStartSession

- Encipher

- Decipher

- GetRandom

- Hash

- Sign

- VerifySignature

# 3.8 RSA Authentication

This protocol is specified in a similar form in Annex A.15 of [ISO24727-3], Section 16 of [eGK-1] and Section 8.4 of [EN14890-1] and provides the framework for mutual authentication with an optional exchange of keys using the RSA algorithm.

The identifier for this protocol is urn:oid:1.3.162.15480.3.0.15 for iso(1) identified-organization (3) CEN (162) CEN 15480 (15480) part3(3) annex-a(0) key-transport-with-mutual-authentication(15).

The generic structures from [TR-03112-4] section 3.5 are complemented by the specification of the following types.

<!-- page: 58 -->

## 3.8.1 Marker

![Figure](images/image_000046_5d049a081b9d65d6.png)

<!-- page: 59 -->

![Figure](images/image_000047_00a27cceef2a7a02.png)

This type specifies the structure of the DID marker for this authentication protocol.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>EncryptionAlgorithm</td><td>MAY contain a URI for the encryption algorithm to be used in the scope of the optional key exchange. Alternatively it is possible to specify the CardAlgId below, which implies which encryption algorithm is to be used by the card.</td></tr><tr><td>SignatureAlgorithm</td><td>Specifies the signature algorithm to be used for mutual authentication. Alternatively it is possible to specify the CardAlgId below, which implies which signature algorithm is to be used by the card.</td></tr><tr><td>DerivationAlgorithm SessionKeysAndCounter</td><td>MAY s pecify the algorithm required to derive the session key and counters. Alternatively it is possible to specify the CardAlgId below, which implies which derivation algorithm is to be used by the card.</td></tr><tr><td>MacAlgorithm ForSessionKey</td><td>MAY s pecify the MAC algorithm to be used for secure messaging. Alternatively it is possible to specify the CardAlgId below, which implies which MAC algorithm is to be used for secure messaging by the card.</td></tr><tr><td>EncryptionAlgorithm ForSessionKey</td><td>MAY s pecify the encryption algorithm to be used for secure messaging. Alternatively it is possible to specify the CardAlgId below, which implies which encryption algorithm is to be used for secure messaging by the card.</td></tr><tr><td>CardAlgId</td><td>MAY contain a card-specific algorithm identifier, which implies what</td></tr></table>

<!-- page: 60 -->

<table><tr><td></td><td>kind of algorithms are to be used by the card for asymmetric encryption, signature generation, session key derivation, MAC-calculation and message encryption. Please refer to [eGK-1], Table 168 for the possible algorithm identifiers supported by the German eHealth-card.If this parameter is present, the other algorithm-parameters SHOULD be omitted.</td></tr><tr><td>KeySize</td><td>MAY contain the bit length of the RSA modulus.</td></tr><tr><td>PrivateKeyValue</td><td>MAY contain the private key. The structure of the KeyValueType is explained on page 37.</td></tr><tr><td>PublicKeyValue</td><td>MAY contain the public key of the DID, if the generateFlag alternative has not been selected. The structure of the KeyValueType is explained on page 37.</td></tr><tr><td>generateFlag</td><td>MAY s pecify that the key pair belonging to the DID is to be generated on the card.</td></tr><tr><td>NonceSize</td><td>MAY contain the byte length of the challenges to be used in this authentication protocol.</td></tr><tr><td>KeyRef</td><td>MUST contain the reference of the private key of the DID.</td></tr><tr><td>RootRef</td><td>MAY contain the reference of the trustworthy root key of the DID. If this element is omitted, the reference to the root key MUST be provided by the certificate requiring verification.</td></tr><tr><td>SecurityEnvironment Identifier</td><td>Is an OPTIONAL element by means of which a security environment which deviates from the standard environment MAY be specified.</td></tr><tr><td>CertificateRef</td><td>MAY contain a sequence of references to certificates which are stored on the card. If these are card-verifiable certificates which are to be used to verify the certificate path with the VERIFY CERTIFICATE command from [ISO7816-8] (Section 11.11), they SHOULD be specified in the sequence required to verify the certificate path, i.e. starting from a trustworthy root. Further details on the CertificateRefType MAY be found below.</td></tr><tr><td>ICCSNRef</td><td>MAY contain a reference to the serial number of the card. The DataRefType is explained on page 27. If this reference is known otherwise, e.g. by a CardInfo file (cf. [TR-03112-4], Annex A), the element MAY be omitted here.</td></tr><tr><td>LegacyKeyName</td><td>MAY contain a name which can be used to address the DID in a legacy application, e.g. a Microsoft Cryptographic API provider.</td></tr></table>

<!-- page: 61 -->

![Figure](images/image_000048_3ed4cf5b686164d3.png)

CertificateRef is part of the RSAAuthQualifierType and contains a reference to a certificate stored on the card. This type extends the DataRefType by adding the CertificateType element.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>CertificateType</td><td>MAY specify the type of certificate. The following certificate types are defined here:urn:ietf:rfc:3280 - for X.509 public key certificates in accordance with [RFC3280]urn:ietf:rfc:3281 - for X.509-based attribute certificates in accordance with [RFC3281]urn:iso:std:iso-iec:7816:-8:tech:certificate:</td></tr></table>

# 3.8.2 DIDCreate

With DIDCreate use is made of DIDCreationData of the RSAAuthMarkerType.

# 3.8.3 DIDUpdate

With DIDUpdate use is made of DIDUpdateData of the RSAAuthMarkerType.

# 3.8.4 DIDGet

With DIDGet use is made of DIDDiscoveryData of the RSAAuthMarkerType.

# 3.8.5 CardApplicationStartSession

The optional parameters on request and return of CardApplicationStartSession are explained in Section 3.2.5.

<!-- page: 62 -->

The procedure for setting up a session is approximately defined as follows (refer to [eGK-1] for details):

1. Determine DID information for ICC by means of DIDGet and read out corresponding certificates using DataSetSelect and DSIRead.

2. Invoke DIDAuthenticate to verify certificate path on SAM by successive invocations of VerifyCertificate with the certificates determined in step 1.

3. Determine DID information for SAM by means of DIDGet and read out corresponding certificates using DataSetSelect and DSIRead.

4. Invoke DIDAuthenticate to verify certificate path on ICC by successive invocations of VerifyCertificate with the certificates determined in step 3.

5. Request a Challenge from SAM and invoke DIDAuthenticate for INTERNAL AUTHENTICATE on ICC.

6. Invoke DIDAuthenticate for EXTERNAL AUTHENTICATE on SAM with result from step 5.

7. Request a Challenge from ICC and invoke DIDAuthenticate for INTERNAL AUTHENTICATE on SAM.

8. Invoke DIDAuthenticate for EXTERNAL AUTHENTICATE on ICC with result from step 7.

If the ICC under considerations requires that the establishment of a secure session is to be logged in a certain file on the card, this task MUST be performed within the call of the CardApplicationStartSession -function. Note that this requirement especially exists for the German eHealth-card (refer to [eGK-1] and [eGK-2]) and hence the establishment of a secure session with CardApplicationStartSession MUST be logged in the elementary file EF.Logging (refer to Section 6.3.4 of [eGK-2]).

## 3.8.6 DIDAuthenticate

DIDAuthenticate is used in this protocol for the following purposes:

• To verify the certificate path

• To invoke INTERNAL AUTHENTICATE

• To invoke EXTERNAL AUTHENTICATE

## 3.8.7 Verification of the certificate path

![Figure](images/image_000049_21acbe2ab0d3fd28.png)

This type specifies the structure of the DIDAuthenticationDataType for the RSA Key Transport protocol on invocation of DIDAuthenticate for verification of the certificate path and contains a sequence of certificates which are used in the specified sequence to verify the certificate path — starting from a common root.

<!-- page: 63 -->

<table><tr><td>Name</td><td>Description</td></tr><tr><td>Certificate</td><td>Contains a certificate.</td></tr><tr><td>CertificateType</td><td>MAY specify which type of certificate is involved (cf. VerifyCertificate in [TR-03112-4]).</td></tr></table>

# 3.8.8 Invocation of INTERNAL AUTHENTICATE

![Figure](images/image_000050_d0ed80a4e7165321.png)

This type specifies the structure of the DIDAuthenticationDataType for the RSA Authentication protocol when DIDAuthenticate is invoked to invoke INTERNAL AUTHENTICATE.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>ExternalPublicKeyRef</td><td>Contains the key reference of the public key of the message recipient.In the case of the electronic health insurance card (cf. [eGK-2]), for example, this key reference consists of two zero bytes and the counterpart ICCSN which is stored in EFGDO.</td></tr><tr><td>Challenge</td><td>Contains the challenge of the communication partner which is to be signed by invoking INTERNAL AUTHENTICATE.</td></tr></table>

In this case the return to DIDAuthenticateResponse is as follows:

![Figure](images/image_000051_13ff0a8b49782b29.png)

This type specifies the structure of the DIDAuthenticationDataType for the RSA Authentication protocol when DIDAuthenticate is returned after INTERNAL AUTHENTICATE.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>Signature</td><td>Contains the signature generated during this request.</td></tr></table>

<!-- page: 64 -->

# 3.8.9 Invocation of EXTERNAL AUTHENTICATE

![Figure](images/image_000052_301e306c6b592097.png)

This type specifies the structure of the DIDAuthenticationDataType for the RSA Authentication protocol when DIDAuthenticate is invoked to invoke EXTERNAL AUTHENTICATE.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>MutualCryptogram</td><td>Contains the signature to be verified by means of EXTERNAL AUTHENTICATE.</td></tr></table>

# 3.8.10 VerifyCertificate

The certificate which has been transmitted is checked against the public key of the trustworthy root referenced in RootCert.

# 3.8.11 Non-supported functions

The following functions are not supported with this protocol and return a corresponding error message /resultminor/sal#inappropriateProtocolForAction when called:

- Encipher

- Decipher

- Hash

- Sign

- VerifySignature

# 3.8.12 Minimum requirements in terms of algorithms

This authentication protocol MAY basically be used with various cryptographic algorithms but the following algorithms MUST be supported as a minimum in accordance with [eGK-1]:

- EncryptionAlgorithm
urn:oid:1.2.840.113549.1.1.1 for RSA encryption ::= {iso(1) member-body(2) us(840) rsadsi(113549) pkcs(1) pkcs-1(1) rsa-encryption(1)}

- SignatureAlgorithm
urn:oid:1.3.36.3.4.3.2.1 for sigS-ISO9796-2rndWithsha1 ::= {iso(1) identified-organization(3) teletrust(36) algorithm(3) signatureScheme(4) sigS-ISO9796-2rnd(3) sigS-ISO9796-2rndWithrsha(2) sigS-ISO9796-2rndWithsha1(1)}
urn:oid:1.3.36.3.4.3.2.4 for sigS-ISO9796-2rndWithsha256 ::= {iso(1) identified-organization(3) teletrust(36) algorithm(3) signatureScheme(4) sigS-ISO9796-2rnd(3) sigS-ISO9796-2rndWithrsha(2) sigS-ISO9796-2rndWithsha256(4)}

<!-- page: 65 -->

- DerivationAlgorithmSessionKeysAndCounter
urn:oid :1.3.162.14890.1.1.1 for CEN14890-KDF-Simple ::= { iso(1) identified-organization (3) CEN (162) CEN 14890 (15480) part-1 (1) key-derivation (1) simple-scheme (1)} in accordance with Section 8.4.2 from [EN14890-1]

- MacAlgorithmForSessionKey
urn:oid:1.2.840.113549.3.7 for des-EDE3-CBC ::= { iso(1) member-body(2) us(840) rsadsi(113549) encryptionAlgorithm(3) des-ede3-cbc(7)}

- EncryptionAlgorithmForSessionKey
urn:oid:1.2.840.113549.3.7 for des-EDE3-CBC ::= { iso(0) member-body(0) us(840) rsadsi(113549) encryptionAlgorithm(3) des-ede3-cbc(7)}

## 3.9 Generic cryptography

Cryptographic operations can be used independently from specific authentication procedures under this generic protocol.

The identifier for this protocol is urn:oid:1.3.162.15480.3.0.25 for iso(1) identified-organization (3) CEN (162) CEN 15480 (15480) part3(3 annex-a(0) generic-cryptography (25).

The generic structures from [TR-03112-4] are complemented by the definition of the following types.

1 Note that this URI is not yet formally assigned.

<!-- page: 66 -->

# 3.9.1 Marker

![Figure](images/image_000053_f9ae2cd8be379f67.png)

This type specifies the structure of the DID marker for this generic protocol.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>AlgorithmInfo</td><td>Contains information about the cryptographic algorithms supported by the DID. See below for details.</td></tr><tr><td>KeyInfo</td><td>MAY contain information on the DID key material. See below for details.</td></tr><tr><td>SignatureGeneration Info</td><td>MAY contain information about the sequence of the smart card commands required for the DID to generate signatures, if the DID corresponds to a signature key. The SignatureGenerationType is defined as follows:</td></tr><tr><td></td><td>&lt;simpleType name = &quot;SignatureGenerationType&quot;&gt;</td></tr><tr><td></td><td>&lt;list&gt;</td></tr><tr><td></td><td>&lt;simpleType&gt;</td></tr><tr><td></td><td>&lt;restriction base = &quot;token&quot;&gt;</td></tr><tr><td></td><td>&lt;enumeration value = &quot;MSE_RESTORE&quot; /&gt;</td></tr><tr><td></td><td>&lt;enumeration value = &quot;MSE_HASH&quot; /&gt;</td></tr><tr><td></td><td>&lt;enumeration value = &quot;PSO_HASH&quot; /&gt;</td></tr><tr><td></td><td>&lt;enumeration value = &quot;MSE_KEY&quot; /&gt;</td></tr><tr><td></td><td>&lt;enumeration value = &quot;MSE_DS&quot; /&gt;</td></tr><tr><td></td><td>&lt;enumeration value = &quot;MSE_KEY_DS&quot; /&gt;</td></tr><tr><td></td><td>&lt;enumeration value = &quot;PSO_CDS&quot; /&gt;</td></tr></table>

<!-- page: 67 -->

<table><tr><td></td><td></td></tr><tr><td></td><td>The definition of this type allows to specify an ordered list of smart card commands, which are necessary to generate a signature with the specific DID.</td></tr><tr><td>HashGenerationInfo</td><td>MAY contain information about the details required for the DID to calculate hash values, if the DID is meant to calculate hash values. The HashGenerationInfoType is defined as follows:</td></tr><tr><td>CertificateRef</td><td>MAY contain a sequence of references to certificates which are stored on the card. Further details about the CertificateRefType are provided on page 62.</td></tr><tr><td>LegacyKeyName</td><td>MAY contain a name which can be used to address the DID in a legacy application, e.g. a Microsoft Cryptographic API provider.</td></tr><tr><td>iso:StateInfo</td><td>MAY contain information about the designated states of the key object, if more than one state is defined.More details about the iso:StateInfo-element are provided on page 16.</td></tr><tr><td></td><td></td></tr></table>

<!-- page: 68 -->

<table><tr><td colspan="2">The AlgorithmInfo element is part of the CryptoMarkerType and contains information about the cryptographic algorithm supported by the DID. The AlgorithmInfoType is based on the AlgorithmInfo structure from [ISO7816-15].</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>Algorithm</td><td>MAY contain a textual descriptor for the algorithm.</td></tr><tr><td>AlgorithmIdentifier</td><td>MAY contain the unambiguous descriptor for the cryptographic algorithm in the form of a URI and, if required, further parameters for the algorithm. Further information on the AlgorithmIdentifierType is given on page 38.</td></tr><tr><td>SupportedOperations</td><td>Specifies the cryptographic operations for which the DID MAY be used. The SupportedOperationsType is defined as follows (cf. [ISO7816-15]):&lt;simpleType name = &quot;SupportedOperationsType&quot;&gt;&lt;union memberTypes = &quot;iso:BitString&quot;&gt;&lt;simpleType&gt;&lt;list&gt;&lt;simpleType&gt;&lt;restriction base = &quot;token&quot;&gt;&lt;enumeration value = &quot;Compute-checksum&quot; /&gt;&lt;enumeration value = &quot;Compute-signature&quot; /&gt;&lt;enumeration value = &quot;Verify-checksum&quot; /&gt;&lt;enumeration value = &quot;Verify-signature&quot; /&gt;&lt;enumeration value = &quot;Encipher&quot; /&gt;&lt;enumeration value = &quot;Decipher&quot; /&gt;&lt;enumeration value = &quot;Hash&quot; /&gt;&lt;enumeration value = &quot;Derive-key&quot; /&gt;&lt;/restriction&gt;&lt;/simpleType&gt;&lt;/list&gt;&lt;/simpleType&gt;&lt;/union&gt;&lt;/simpleType&gt;</td></tr><tr><td>CardAlgRef</td><td>MAY contain the card-specific cryptographic mechanism reference according to [ISO7816-4] (Table 33) and hence the content of the CardAlgRef -element MUST be used in an MSE-command with Tag &#x27;80&#x27;.</td></tr><tr><td>HashAlgRef</td><td>MAY contain the card-specific reference for a hash algorithm, if the present AlgorithmInfo -element refers to a signature algorithm and CardAlgRef does not implicitly specify the hash algorithm, which is to be used for the signature generation.</td></tr></table>

<!-- page: 69 -->

![Figure](images/image_000054_fad37373111741c7.png)

The KeyInfo element is part of the CryptoMarkerType and contains information about the DID key material.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>KeyRef</td><td>MAY contain the key reference of the DID on the card. Details on the KeyRefType are given on page 16.</td></tr><tr><td>KeySize</td><td>MAY contain the relevant bit length of the cryptographic key.</td></tr><tr><td>NonceSize</td><td>MAY contain the length of the random numbers in bytes which can be requested via GetRandom.</td></tr><tr><td>SecretKeyValue</td><td>Contains the value of a secret key. The structure of the KeyValueType is explained on page 37.</td></tr><tr><td>PrivateKeyValue</td><td>MAY contain the private key. The structure of the KeyValueType is explained on page 37.</td></tr><tr><td>PublicKeyValue</td><td>Contains the public key of the DID if the generateFlag alternative has not been selected. The structure of the KeyValueType is explained on page 37.</td></tr><tr><td>generateFlag</td><td>Specifies that the key material belonging to the DID is to be generated on the card. If this alternative is not selected, either the SecretKeyValue element is present or at least the PublicKeyValue element and, where applicable, (if the DID is to be used for signature generation or decryption) the PrivateKeyValue element as well.</td></tr></table>

<!-- page: 70 -->

# 3.9.2 DIDCreate

DIDCreate uses DIDCreationData of type CryptoMarkerType.

# 3.9.3 DIDUpdate

DIDUpdate uses DIDUpdateData of type CryptoMarkerType.

# 3.9.4 DIDGet

DIDGet uses DIDDiscoveryData of type CryptoMarkerType.

# 3.9.5 Encipher

If this operation is supported by the DID (cf. SupportedOperations element, page 69) the plain text is encrypted with the public or secret key assigned to the DID.

# 3.9.6 Decipher

If this operation is supported by the DID (cf. SupportedOperations element, page 69) the cipher text is decrypted with the private or secret key assigned to the DID.

# 3.9.7 GetRandom

Generates a random number of the required length (NonceSize bytes) and returns it:

random = RNG (NonceSize)

# 3.9.8 Hash

If this operation is supported by the DID (cf. SupportedOperations element, page 69) a hash value is generated from the message using the relevant algorithm. For this purpose the calculation is either performed entirely on the card, partly on the card or not on the card (cf. HashGenerationInfo on page 68).

Note that h ash values for data streams MAY be calculated using DIDAuthenticate (cf. Section 3.9.12).

# 3.9.9 Sign

If this operation is supported by the DID (cf. SupportedOperations element, page 69) a signature is generated for the provided message using the specified DID. For this purpose the series of smart card commands specified in the SignatureGenerationInfo element (see page 67) is transmitted to the smart card.

<!-- page: 71 -->

# 3.9.10 VerifySignature

The provided signature is verified using the public key referenced with DIDName.

# 3.9.11 VerifyCertificate

The certificate which has been transmitted is checked against the public key of the trustworthy root key referenced in RootCert.

# 3.9.12 DIDAuthenticate

The DIDAuthenticate function of the Generic Crypto protocol MAY be used in an iterative manner to calculate hash values of data streams or large volumes of data.

![Figure](images/image_000055_001c56649ee89c1a.png)

This type specifies the structure of the HashInputTypes which is used when invoking DIDAuthenticate.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>Data</td><td>Contains the data which are used for the calculation of the hash value.</td></tr><tr><td>HashHandle</td><td>Is an optional element, which is used to be able to link several requests of DIDAuthenticate. This might be needed, for example, to calculate hash values for large volumes of data or data streams with several requests from DIDAuthenticate. It is necessary to differentiate between the following four cases:No HashHandle and More=FALSE (or not available) – the HashValue calculated from the data is the only output parameter.No HashHandle and More=TRUE – a new HashHandle is returned.HashHandle exists and More=FALSE (or not available) – the data transmitted are also included in the calculation of the hash value and the completely calculated HashValue is returned.HashHandle exists and More=TRUE – the data transmitted are also included in the calculation of the hash value and the trans mitted HashHandle is returned.</td></tr></table>

<!-- page: 72 -->

<table><tr><td>More</td><td>More=TRUE specifies that the hash value is not yet to be returned, because further calls of DIDAuthenticate are expected and therefore a HashHandle is returned.If this element is missing, this is equivalent to the default value More=FALSE and, as a result, any existing HashHandle will lose its validity and a HashValue will be returned.</td></tr></table>

The DIDAuthenticateResponse returns data of the HashSetType in the AuthenticationProtocolData element:

![Figure](images/image_000056_c522055e113986fc.png)

This type specifies the structure of the HashSetType, which is returned in the AuthenticationProtocolData element of the DIDAuthenticateResponse.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>HashValue</td><td>Is the calculated hash value.</td></tr><tr><td>HashHandle</td><td>Is a handle which MAY be transmitted with the next invocation of DIDAuthenticate so that the hash value MAY be calculated iteratively.</td></tr></table>

# 3.9.13 Non-supported functions

The following functions are not supported with this protocol and return a corresponding error message /resultminor/sal#inappropriateProtocolForAction when invoked:

• CardApplicationStartSession

# 4 Protocols for GetCertificate

## 4.1 GetCertificate by means of Simple Enrollment Protocol

In the scope of this protocol, a key pair is generated on the card and used with other information about the subsequent certificate holder to generate a self-signed certificate request in accordance with [RFC2314] (PKCS #10), which is sent by means of the Simple Enrollment Protocol specified in [ISIS-MTT-2] to a specific URL of the certification authority.

If the process is successful, the expected response from the certification authority, in addition to the status message, is a certificate chain in a CMS container [RFC3369] with MIME type application/pkcs7-mime.

<!-- page: 73 -->

This protocol has the following URI:

http://www.bsi.bund.de/ecard/api/1.0/protocols/GetCertificate#SimpleEnrollmentProtocol

The function GetCertificate is invoked with an element of the SimpleEnrollmentInputType.

![Figure](images/image_000057_d7a1e596b0e0e619.png)

This type specifies the structure of the ProtocolDataType when GetCertificate is invoked for this protocol.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>ConnectionHandle</td><td>Contains a handle that is used to address the connection which has been established to a card application.</td></tr><tr><td>DIDName</td><td>In general addresses a certain differential identity (DID) in the card application or the alpha card application specified via the ConnectionHandle. In this case it MUST be a DID for a public key protocol (cf. Section 3.8 and 3.9). Otherwise an error message is returned /resultminor/sal#inappropriateProtocolForAction.</td></tr><tr><td>DIDScope</td><td>Is an optional parameter which resolves any ambiguity between local and global DIDs with the same name. If the DID is already unambiguously specified by the DIDName, this element MAY be omitted.</td></tr><tr><td>DIDUpdateData</td><td>MAY contain information which is required for the implicit generation of the corresponding differential identity with DIDCreate. If the only requirement is to create a new certificate for an existing DID then this element is omitted. See DIDCreate in [TR-03112-4] and the relevant detailed specifications in section 3.8.2 and 3.9.2.</td></tr></table>

<!-- page: 74 -->

<table><tr><td>RegistrationData</td><td>MAY contain additional data which are to be included in the certificate. See below for details.</td></tr><tr><td>CertificationAuthority</td><td>Contains the address of the certification authority (cf. CardApplicationPath in [TR-03112-4]).</td></tr><tr><td>TransactionIdentifier</td><td>MAY contain a &quot;ticket&quot;, which establishes the logical connection to a previous (unsuccessful) request of GetCertificate.</td></tr><tr><td colspan="2"></td></tr><tr><td colspan="2">RegistrationData is part of the SimpleEnrollmentInputType and contains data which are to be included in the certificate.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>Subject</td><td>MAY contain the name of the certificate holder. If this element is missing, a corresponding error message or warning /resultminor/il/certificateRequest#subjectMissing MAY be returned and/or a random pseudonym MAY be selected for this purpose.</td></tr><tr><td>Attribute</td><td>MAY contain any sequence of attributes, which are represented by a pair consisting of Type and Value. The attributes defined in [ISIS-MTT-2] SHOULD be supported.</td></tr></table>

The GetCertificate function returns an element of the SimpleEnrollmentOutputType.

![Figure](images/image_000058_a60c1335950ce1dc.png)

This type specifies the structure of the ProtocolDataType when GetCertificate is returned for this protocol.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>TransactionIdentifier</td><td>If the required certificate can not be returned immediately this element MAY be used in subsequent requests.</td></tr><tr><td>dss:Base64Data</td><td>In case of success this element contains the certificates generated by the certification authority. These certificates MUST be returned as a CMS Container [RFC3369] with MIME type application/pkcs7-mime.</td></tr></table>

<!-- page: 75 -->

Furthermore the returned certificates SHOULD be stored in the DataSets on the card, if applicable, or the certificate database of the eCard-API-Framework (cf. AddCertificate in [TR-03112-3]).

When GetCertificate is called with an element of the SimpleCertificateEnrollmentType, the following errors and warnings MAY occur in addition to the errors which MAY occur due to the DIDCreate, DIDUpdate, DataSetSelect, DSIWrite and AddCertificate functions:

- /resultminor/il/certificateRequest#unknownAttribute

- /resultminor/il/certificateRequest#creationOfCertificateRequestFailed

- /resultminor/il/certificateRequest#submissionFailed

- /resultminor/il/certificateRequest#unknownTransactionID

- /resultminor/il/certificateRequest#certificateDownloadFailed

- /resultminor/il/certificateRequest#subjectMissing

# 5 Basic Update Protocol

When FrameworkUpdate (cf. [TR-03112-3]) is invoked, the “Basic Update Protocol” is performed with the update server specified in the default configuration. As shown in Figure 3, this protocol MAY use a trusted channel in order to invoke the function CheckFrameworkUpdate on the update server, whereby the information described in more detail below is transferred to the modules currently installed (InstalledModule elements). In response the update server sends the information set out in greater

![Figure](images/image_000059_0406c0502be42813.png)

<!-- page: 76 -->

detail below to the new modules available which are finally returned in response to FrameworkUpdate to the client application (NewModule elements).

Next the eCard-API-Framework downloads the files required for the update, verifies the authenticity and integrity of the update files and finally runs the update installer. In the last step, the results of the update procedure are returned to the client application.

The input and output parameters of the CheckFrameworkUpdate -function are specified on the basis of the ModuleInfoType given as follows:

![Figure](images/image_000060_b881a097f5ccd886.png)

The ModulInfoType acts as a basic type for the messages exchanged within the Basic Update Protocol.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>ModuleName</td><td>Contains the name of the module.</td></tr><tr><td>MajorVersion</td><td>Contains the main version number of the module.</td></tr><tr><td>MinorVersion</td><td>Contains the secondary version number of the module.</td></tr><tr><td>SubminorVersion</td><td>Contains the lower-level secondary version number of the module.</td></tr></table>

<table><tr><td>Name</td><td colspan="2">CheckFrameworkUpdate</td></tr><tr><td>Description</td><td colspan="2">The CheckFrameworkUpdate function is used to determine which updates are available for the existing installation of the eCard-API-Framework.</td></tr><tr><td rowspan="4">Invocation parameters</td><td colspan="2"></td></tr><tr><td>CheckFrameworkUpdate type =</td><td>InstalledModule type = ec:InstalledModuleInfoType 1..*</td></tr><tr><td colspan="2">Request of the GetFrameworkUpdate function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td></td><td>InstalledModule</td><td>Is available for each module currently installed and provides a more detailed description (see below for details).</td></tr></table>

<!-- page: 77 -->

<table><tr><td rowspan="2"></td><td colspan="2">InstalledModuleInfoType</td></tr><tr><td colspan="2"></td></tr><tr><td rowspan="2">Return</td><td colspan="2"></td></tr><tr><td>Name</td><td>Description</td></tr><tr><td rowspan="4"></td><td>OSVersion</td><td>Specifies the version of the operating system used to run the respective module of the eCard-API-Framework.</td></tr><tr><td colspan="2">Return of the GetFrameworkUpdateResponse function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>dss:Result</td><td>Contains the status information and the errors relating to an executed action. This element is described in more detail below.</td></tr><tr><td></td><td>UpdateModule</td><td>Contains information on the available update modules (see below for details).</td></tr></table>

<!-- page: 78 -->

![Figure](images/image_000061_edc29954fd13ad5e.png)

The UpdateModule element is of the UpdateModuleInfoType, which extends the ModuleInfoType explained above by adding the following element:

<table><tr><td>Name</td><td>Description</td></tr><tr><td>Description</td><td>MAY contain a description of the module requiring updating.</td></tr><tr><td>UpdatePriority</td><td>Specifies how urgent the update is. The UpdatePriorityType is defined as follows:&lt;simpleType name = &quot;UpdatePriorityType&quot;&gt; &lt;restriction base = &quot;string&quot;&gt; &lt;enumeration value=&quot;Mandatory&quot; /&gt; &lt;enumeration value=&quot;Recommended&quot; /&gt; &lt;enumeration value=&quot;Optional&quot; /&gt; &lt;/restriction&gt; &lt;/simpleType&gt;</td></tr><tr><td>File</td><td>Contains information on the individual files which are required for the first installation or the update of this module (see below for details).</td></tr></table>

<!-- page: 79 -->

![Figure](images/image_000062_dcf1e592adbf8b2b.png)

The File element is part of the UpdateModuleInfoType.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>SourceURL</td><td>Specifies the URL of the update file under consideration. Note that it MAY be a local address and hence it would be possible to run an update of the framework with the mechanism presented here without any network connection.</td></tr><tr><td>UpdateAction</td><td>Specifies what will happen with this file. The UpdateActionType is specified as follows:</td></tr><tr><td>DestinationURL</td><td>Specifies the target address, if the file is to be copied.</td></tr></table>

![Figure](images/image_000063_6f1d2d7f4fb936cf.png)

Status information and errors in connection with CheckFrameworkUpdate (cf. [TR-03112-1] sections 3.1 and 3.2).

<table><tr><td>Name</td><td>Error code</td></tr><tr><td>ResultMajor</td><td>/resultmajor#ok/resultmajor#error/resultmajor#warning</td></tr></table>

<!-- page: 80 -->

<table><tr><td rowspan="2"></td><td>ResultMinor</td><td>/resultminor/al/common#noPermission/resultminor/al/common#internalError/resultminor/al/common#parameterError/resultminor/dp#unknownChannelHandle/resultminor/dp#communicationError/resultminor/dp#trustedChannelEstablishmentFailed/resultminor/dp#unknownProtocol/resultminor/dp#unknownWebserviceBinding/resultminor/al/FrameworkUpdate#serviceNotAvailable/resultminor/al/FrameworkUpdate#unknownModule/resultminor/al/FrameworkUpdate#invalidVersionNumber/resultminor/al/FrameworkUpdate#operationSystemNotSupported</td></tr><tr><td>ResultMessage</td><td>MAY, if required, contain more detailed information on the error which has occurred.</td></tr><tr><td>Precondition</td><td colspan="2"></td></tr><tr><td>Postcondition</td><td colspan="2"></td></tr><tr><td>Note</td><td colspan="2">The address to be used to invoke CheckFrameworkUpdate, the web service binding and corresponding PathSecurity- parameters are specified by the configuration of the default parameters (cf. GetDefaultParameters in [TR-03112-3]).</td></tr></table>

<!-- page: 81 -->

References

<table><tr><td>[TR-03110]</td><td>BSI: Technische Richtlinie TR-03110: Advanced Security Mechanisms for Machine Readable Travel Documents</td></tr><tr><td>[TR-03111]</td><td>BSI: Technische Richtlinie TR-03111, Elliptic Curve Cryptography (ECC)</td></tr><tr><td>[TR-03112-4]</td><td>BSI: Technische Richtlinie TR-03112-4: eCard-API-Framework – Part 4: ISO24727-3-Interface</td></tr><tr><td>[TR-03116]</td><td>BSI: Technische Richtlinie TR-03116: Kryptographische Vorgaben für eCard-Projekte der Bundesregierung</td></tr><tr><td>[TR-03112-1]</td><td>BSI: TR-03112-1: eCard-API-Framework – Part 1: Overview and Generic Mechanisms</td></tr><tr><td>[TR-03112-3]</td><td>BSI: TR-03112-3: eCard-API-Framework – Part 3: Management-Interface</td></tr><tr><td>[TR-03112-6]</td><td>BSI: TR-03112-6: eCard-API-Framework – Part 6: IFD-Interface</td></tr><tr><td>[EN14890-1]</td><td>CEN: EN14890-1: Application Interface for smart cards used as secure signature creation devices – Part 1: Basic services</td></tr><tr><td>[eGK-1]</td><td>gematik: Specification of the electronic health insurance card – Part 1: Commands, algorithms and functions of the operating system platform, Version 2.2.2</td></tr><tr><td>[eGK-2]</td><td>gematik: Specification of the electronic health insurance card – Part 2: Applications and application-specific structures, Version 2.2.1</td></tr><tr><td>[RFC2119]</td><td>IETF: RFC 2119: S. Bradner: Key words for use in RFCs to Indicate Requirement Levels</td></tr><tr><td>[RFC2314]</td><td>IETF: RFC 2314: B. Kaliski: PKCS#10: Certification Request Syntax</td></tr><tr><td>[RFC3280]</td><td>IETF: RFC 3280: R. Housley, W. Polk, W. Ford, D. Solo: Internet X.509 Public Key Infrastructure, Certificate and Certificate Revocation List (CRL) Profile</td></tr><tr><td>[RFC3281]</td><td>IETF: RFC 3281: S. Farrell, R. Housley: An Internet Attribute Certificate Profile for Authorization</td></tr><tr><td>[RFC3369]</td><td>IETF: RFC 3369: R. Housley: Cryptographic Message Syntax (CMS)</td></tr><tr><td>[RFC3852]</td><td>IETF: RFC 3852: R. Housley: Cryptographic message syntax (CMS)</td></tr><tr><td>[RFC4279]</td><td>IETF: RFC 4279: P. Eronen, H. Tschofenig: Pre-Shared Key Ciphersuites for Transport Layer Security (TLS)</td></tr><tr><td>[RFC4346]</td><td>IETF: RFC 4346: T. Dierks, E. Rescorla: The Transport Layer Security (TLS) Protocol, Version 1.1</td></tr><tr><td>[RFC4492]</td><td>IETF: RFC 4492: S. Blake-Wilson, N. Bolyard, V. Guptam, C. Hawk, und B. Moeller: Elliptic Curve Cryptography (ECC) Cipher Suites for Transport Layer Security (TLS)</td></tr><tr><td>[ISO24727-3]</td><td>ISO: ISO/IEC 24727-3: Identification Cards – Integrated Circuit Cards Programming Interfaces – Part 3: Application Interface</td></tr><tr><td>[ISO7816-15]</td><td>ISO: ISO/IEC 7816-15: Identification cards - Integrated circuit(s) cards with contacts – Part 15: Cryptographic information application</td></tr><tr><td>[ISO7816-4]</td><td>ISO: ISO/IEC 7816-4: Identification cards – Integrated circuit cards – Part 4:Organization, security and commands for interchange</td></tr><tr><td>[ISO7816-8]</td><td>ISO: ISO/IEC 7816-8: Identification cards – Integrated circuit cards – Part 8: Security related interindustry commands</td></tr><tr><td>[ISO7816-9]</td><td>ISO: ISO/IEC 7816-9: Identification cards - Integrated circuit cards - Part 9: Commands for card management</td></tr><tr><td>[PAOSv2.0]</td><td>Liberty Alliance Project: Liberty Reverse HTTP Binding for SOAP Specification, Version v2.0</td></tr><tr><td>[ISIS-MTT-2]</td><td>TeLeTrust: ISIS-MTT Specification - Part 2: PKI Management, Version 1.1</td></tr><tr><td>[SOAPv1.1]</td><td>W3C: W3C Note: Simple Object Access Protocol (SOAP) 1.1</td></tr></table>
