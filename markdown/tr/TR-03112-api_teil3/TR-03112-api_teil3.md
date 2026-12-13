---
source: "tr/TR-03112-api_teil3.pdf"
doc: "TR-03112-api_teil3"
pages: 72
sha256: "10a37ba309155f7fd4ad9131ba77008301cdb73dbd1a591e962a365faf65c9f8"
converter: "baidu/Unlimited-OCR-2 (transformers 4.57.1, revision 5632329a32e1)"
figures: 8
converted: 2026-12-06
---

## Inhaltsverzeichnis

- [1.1 Key Words](#1-1-key-words)
- [2.1 Objective](#2-1-objective)
- [2.2 Functions](#2-2-functions)
- [2.2.2 Card management](#2-2-2-card-management)
- [2.2.3 Card terminal management](#2-2-3-card-terminal-management)
- [2.2.4 Trusted viewer management](#2-2-4-trusted-viewer-management)
- [2.2.5 Identity management](#2-2-5-identity-management)
- [2.2.6 Service management](#2-2-6-service-management)
- [3.1 Management of the eCard-API-Framework](#3-1-management-of-the-ecard-api-framework)
- [3.2.1 GetCardInfoList](#3-2-1-getcardinfolist)
- [3.3.1 RegisterIFD](#3-3-1-registerifd)
- [3.4.1 GetTrustedViewerList](#3-4-1-gettrustedviewerlist)
- [3.5.1 GetTrustedIdentities](#3-5-1-gettrustedidentities)
- [3.6.1 GetOCSPServices](#3-6-1-getocspservices)

<!-- page: 0 -->

Technical Guideline TR-03112-3

eCard-API-Framework – Management-Interface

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

# Contents

1 Overview of the eCard-API-Framework....5

1.1 Key Words....5

1.2 XML-Schema....6

2 Overview of the Management-Interface....7

2.1 Objective....7

2.2 Functions....7

2.2.1 Management of the eCard-API-Framework....7

2.2.2 Card management....8

2.2.3 Card terminal management....8

2.2.4 Trusted viewer management....8

2.2.5 Identity management....8

2.2.6 Service management....9

3 Specification of the eCard Management-Interface....10

3.1 Management of the eCard-API-Framework....10

3.1.1 InitializeFramework....10

3.1.2 TerminateFramework....11

3.1.3 APIACLList....12

3.1.4 APIACLModify....16

3.1.5 FrameworkUpdate....18

3.1.6 GetDefaultParameters....19

3.1.7 SetDefaultParameters....26

3.2 Card management....28

3.2.1 GetCardInfoList....28

3.2.2 SetCardInfoList....29

3.2.3 AddCardInfoFiles....31

3.2.4 DeleteCardInfoFiles....33

3.3 Card terminal management....34

3.3.1 RegisterIFD....34

3.3.2 UnregisterIFD....37

3.4 Trusted viewer management....39

3.4.1 GetTrustedViewerList....39

3.4.2 GetTrustedViewerConfiguration....40

3.4.3 SetTrustedViewerConfiguration....42

3.4.4 AddTrustedViewer....44

3.4.5 DeleteTrustedViewer....45

3.5 Identity management....46

3.5.1 GetTrustedIdentities....46

3.5.2 AddTrustedCertificate....49

3.5.3 AddCertificate....50

3.5.4 ExportCertificate....54

3.5.5 DeleteCertificate....55

3.5.6 AddTSL....56

3.5.7 ExportTSL....59

3.5.8 DeleteTSL....60

3.6 Service management....62

3.6.1 GetOCSPServices....62

3.6.2 SetOCSPServices....64

<!-- page: 3 -->

3.6.3 GetDirectoryServices....65

3.6.4 SetDirectoryServices....66

3.6.5 GetTSServices....68

3.6.6 SetTSServices....70

# Table of Figures

<!-- page: 4 -->

# 1 Overview of the eCard-API-Framework

The objective of the eCard-API-Framework is the provision of a simple and homogeneous interface to enable standardised use of the various smart cards (eCards) for different applications.

The eCard-API-Framework is sub-divided into the following layers:

- Application-Layer

- Identity-Layer

• Service-Access-Layer

- Terminal-Layer

The Application-Layer contains the various applications which use the eCard-API-Framework to access the eCards and their associated functions. Application-specific "convenience interfaces", in which the recurring invocation sequences may be encapsulated in application-specific calls, may also exist in this layer. However, these interfaces are currently not within the scope of the e-Card-API-framework.

The Identity-Layer comprises the eCard-Interface and the Management interface, and therefore functions for the use and management of electronic identities as well as for management of the eCard-API-Framework.

The eCard-Interface (refer to [TR-03112-2]) allows to request certificates as well as the encryption, signature and time-stamping of documents.

In the Management-Interface (refer to [TR-03112-3]), functions for updating the framework and the management of trusted identities, smart cards, card terminals, and default behaviour are available.

The Service-Access-Layer provides, in particular, functions for cryptographic primitives and biometric mechanisms in connection with cryptographic tokens, and comprises the ISO24727-3-Interface and the Support-Interface.

The ISO24727-3-Interface defined in the present document is a webservice-based implementation of the standard of the same name [ISO24727-3]. This interface contains functions to establish (cryptographically protected) connections to smart cards, to manage card applications, to read or write data, to perform cryptographic operations and to manage the respective key material (in the form of so-called "differential identities"). In the process, all functions which use or manage "differential identities" are parameterised by means of protocol-specific object identifiers so that the different protocols which are defined in the present document MAY be used with a standardised interface (refer to [TR-03112-7]).

The Support-Interface (refer to [TR-03112-5]) contains a range of supporting functions.

The Terminal-Layer primarily contains the IFD-Interface (refer to [TR-03112-6]). This layer takes over the generalisation of specific card terminal types and various interfaces as well as communication with the smart card. For the user it is unimportant whether the card is addressed by PC/SC, a SICCT terminal or a proprietary interface, or whether it has contacts or is contact-less.

## 1.1 Key Words

The key words “MUST”, “MUST NOT”, “REQUIRED”, “SHALL”, “SHALL NOT”, “SHOULD”, “SHOULD NOT”, “RECOMMENDED”, “MAY”, and “OPTIONAL” in this document are to be interpreted as described in [RFC2119]. The key word “CONDITIONAL” is to be interpreted as follows:

CONDITIONAL: The usage of an item is dependent on the usage of other items. It is therefore further qualified under which conditions the item is REQUIRED or RECOMMENDED.

<!-- page: 5 -->

# 1.2 XML-Schema

A XML-Schema is provided together with this Technical Guideline. In case of incongruencies, the specifications in this text take precedence. The graphical representations of the XML-Schema illustrate the schema. Note that the text of this Guideline might further restrict the presence or multiplicity of elements as compared to the schema definition.

<!-- page: 6 -->

# 2 Overview of the Management-Interface

## 2.1 Objective

The Management-Interface provides important administration functions for the eCard-API-Framework.

## 2.2 Functions

The Management-Interface provides the following function groups:

• Management of the eCard-API-Framework

- Card management

• Card terminal management

• Trusted viewer management

• Identity management

• Service management

### 2.2.1 Management of the eCard-API-Framework

This function group includes functions for the management of the eCard-API framework itself:

• The InitializeFramework function initialises the eCard-API-Framework.

- The TerminateFramework function terminates all sessions and services of the eCard-API-Framework.

- The APIACLList function is OPTIONAL and MAY provide the currently defined access control regulations for access to the individual functions of the eCard-API-Framework. If this function is supported it MAY ONLY be made available to an administrator who is authenticated in accordance with the applicable security policies for the operation of the eCard-API-Framework.

- The ACLModify function is OPTIONAL and MAY be used to modify the access control rules which govern the access to the functions of the eCard-API-Framework. Via this access control mechanism it is possible, for example, to grant or refuse access of an application to the Transmit function in the IFD-Interface (also refer to [TR-03112-6]) for the implementation of a "transparent channel" to a card. As a consequence, it is also possible to define whether and under which circumstances remote eCard-API-Frameworks are allowed to access a local eCard-API-Framework. If this function is supported it MAY ONLY be made available to an administrator who is authenticated in accordance with the applicable security policies applicable for operation of the eCard-API-Framework.

- The FrameworkUpdate function checks whether an update is available for the eCard-API-Framework and performs such an update if necessary. The detailed processes during execution of this function are protocol-specific (refer to [TR-03112-7]).

- GetDefaultParameters: Default behaviour can be specified for the eCard-API-Framework to also permit the easiest possible invocations by the client application for potentially complex operations (e.g. for creating and verifying electronic signatures, refer to [TR-03112-2], Section

<!-- page: 7 -->

3.2.1 - 3.2.2). The currently specified default parameters MAY be read out with the GetDefaultParameters function.

- The SetDefaultParameters function is used to write the default parameters, which then determine the standard behaviour of the eCard-API-Framework.

## 2.2.2 Card management

- The GetCardInfoList function supplies the list of card types which are known from the CardInfo files.

- The SetCardInfoList function saves an ordered list of card types in form of URIs, which determine the steps during the card recognition procedure.

- With the AddCardInfoFiles function it is possible to add a series of CardInfo files.

• The DeleteCardInfoFiles function deletes a series of CardInfo files.

## 2.2.3 Card terminal management

- With the RegisterIFD function it is possible to add a card terminal with all configuration information.

• The UnregisterIFD function deletes a card terminal.

## 2.2.4 Trusted viewer management

- The GetTrustedViewerList function provides a list of available trustworthy display components (trusted viewer).

- The GetTrustedViewerConfiguration function reads the configuration information for a specific trusted viewer which is stored in the eCard-API-Framework.

- The SetTrustedViewerConfiguration function writes the configuration information for a specific trusted viewer.

- With the AddTrustedViewer function, a trusted viewer can be added with all configuration information.

• The DeleteTrustedViewer function deletes a trusted viewer.

## 2.2.5 Identity management

- The GetTrustedIdentities function provides a list of the trustworthy identities in form of Trust-Service status lists (TSL) and trustworthy certificates.

- With the AddTrustedCertificate function, a certificate can be added to the list of trusted certificates.

- With the AddCertificate function, a non-trustworthy certificate which can be used for signature verification or encryption can be added to the certificate database.

- With the ExportCertificate function, a (trustworthy or non-trustworthy) certificate can be exported.

<!-- page: 8 -->

- The DeleteCertificate function deletes an existing (trustworthy or non-trustworthy) certificate from the certificate database.

- With the AddTSL function, a Trust-Service status list can be added to the eCard-API-Framework.

- With the ExportTSL function, a Trust-Service status list can be exported.

- With the DeleteTSL function, a Trust-Service status list can be deleted from the list of trustworthy identities.

## 2.2.6 Service management

- The GetOCSPServices function reads the list of available OCSP responders together with the corresponding configuration information.

- The SetOCSPServices function writes the list of available OCSP responders together with the corresponding configuration information.

- The GetDirectoryServices function reads the list of the directory services accessible via LDAP or HTTP with all corresponding configuration information.

- The SetDirectoryServices function writes a list of the directory services accessible via LDAP or HTTP with all corresponding configuration information.

- The GetTSServices function reads the list of time stamping services with all corresponding configuration information.

- The SetTSServices function writes a list of time stamping services together with all corresponding configuration information.

<!-- page: 9 -->

# 3 Specification of the eCard Management-Interface

## 3.1 Management of the eCard-API-Framework

### 3.1.1 InitializeFramework

<table><tr><td>Name</td><td colspan="2">InitializeFramework</td></tr><tr><td>Description</td><td colspan="2">The InitializeFramework function initialises the eCard-API-Framework and can be used to query the version of the framework implementation.</td></tr><tr><td rowspan="3">Invocation parameters</td><td colspan="2"></td></tr><tr><td colspan="2">Invocation of the InitializeFramework function.</td></tr><tr><td colspan="2">No invocation parameters</td></tr><tr><td rowspan="5">Return</td><td colspan="2"></td></tr><tr><td colspan="2">Return of the InitializeFramework function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>dss:Result</td><td>Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr><tr><td>Version</td><td>States the version of the eCard-API-Framework started with this function and comprises up to three integers Major, Minor (optional) and SubMinor (optional). Compliance to this version of the eCard-API-Framework SHALL be indicated by (Major.Minor.Subminor) = (1.1.5).</td></tr></table>

<!-- page: 10 -->

<table><tr><td rowspan="5"></td><td colspan="2">Status information and errors in InitializeFramework (also refer to [TR-03112-1] Sections 4.1 and 4.2).</td></tr><tr><td>Name</td><td>Error codes</td></tr><tr><td>ResultMajor</td><td>• /resultmajor#ok• /resultmajor#error</td></tr><tr><td>ResultMinor</td><td>• /resultminor/al/common#internalError• /resultminor/al/common#parameterError</td></tr><tr><td>ResultMessage</td><td>MAY contain more detailed information on the error which occurred if required.</td></tr><tr><td>Precondition</td><td colspan="2">The service required for initialisation of the eCard-API-Framework with InitializeFramework is started by mechanisms of the operating system.</td></tr><tr><td>Postcondition</td><td colspan="2">The eCard-API-Framework is initialised, and the functions available according to the APIACL (also refer to 3.1.3) can then be invoked by the client application.</td></tr><tr><td>Note</td><td colspan="2">For initialisation of the eCard-API-Framework, the function Initialize (also refer to [ISO24727-3]) is primarily invoked, and a context with the IFD layer is established with the function EstablishContext (also refer to [ISO24727-4]).As there is no error, if this function is called and the framework already has been initialized, this function MAY be used at any time to query its version.</td></tr></table>

# 3.1.2 TerminateFramework

<table><tr><td>Name</td><td colspan="2">TerminateFramework</td></tr><tr><td>Description</td><td colspan="2">The TerminateFramework function terminates the eCard-API-Framework, closes any open connections and executes any necessary updates (also refer to [TR-03112-7]).</td></tr><tr><td rowspan="3">Invocation parameters</td><td colspan="2"></td></tr><tr><td colspan="2">Invocation of the TerminateFramework function.</td></tr><tr><td colspan="2">No invocation parameters</td></tr><tr><td rowspan="4">Return</td><td colspan="2"></td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>dss:Result</td><td>Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr></table>

<!-- page: 11 -->

<table><tr><td rowspan="5"></td><td colspan="2">Status information and errors in Terminate (also refer to [TR-03112-1] Sections 4.1 and 4.2).</td></tr><tr><td>Name</td><td>Error codes</td></tr><tr><td>ResultMajor</td><td>/resultmajor#ok/resultmajor#error/resultmajor#warning</td></tr><tr><td>ResultMinor</td><td>/resultminor/al/common#internalError/resultminor/al/common#parameterError/resultminor/al/common#sessionTerminatedWarning/resultminor/al/common#notInitialized</td></tr><tr><td>ResultMessage</td><td>MAY contain more detailed information on the error which occurred if required.</td></tr><tr><td>Precondition</td><td colspan="2">The eCard-API-Framework was initialised.</td></tr><tr><td>Postcondition</td><td colspan="2">The eCard-API-Framework was terminated so that only the InitializeFramework function can be invoked.</td></tr><tr><td>Note</td><td colspan="2">This function terminates all open card connections using CardApplicationDisconnect (also refer to [TR-03112-4]) and Disconnect (also refer to [TR-03112-6]) and then finally invokes Terminate (also refer to [TR-03112-4]), ReleaseContext (also refer to [TR-03112-6]) and TC_API_Close (also refer to [TR-03112-2]). In addition, any necessary updates are performed as a final action (also refer to [TR-03112-7]); these updates apply the next time the system is started.</td></tr></table>

# 3.1.3 APIACLList

<table><tr><td>Name</td><td colspan="2">APIACLList</td></tr><tr><td>Description</td><td colspan="2">The APIACLList function is OPTIONAL and returns the access control list for the stated APICall(s).If this function is supported it MAY ONLY be made available to an administrator who is authenticated in accordance with the applicable security policy for operation of the eCard-API-Framework.</td></tr><tr><td rowspan="2">Invocation parameters</td><td colspan="2"></td></tr><tr><td>Name</td><td>Description</td></tr></table>

<!-- page: 12 -->

<table><tr><td></td><td>APICall</td><td colspan="2">MAY occur several times and contains the name of the APICall of the eCard-API framework for which the access control information is to be determined.In this context access control information for all functions defined in the framework of the eCard-API-Framework MUST be supported.In addition, access control information for functions MAY be managed in additional &quot;convenience layers&quot;.</td></tr><tr><td rowspan="9">Return parameters</td><td colspan="3"></td></tr><tr><td colspan="3">Return of the APIACLList function.</td></tr><tr><td>Name</td><td colspan="2">Description</td></tr><tr><td>dss:Result</td><td colspan="2">Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr><tr><td>APIAccessControlList</td><td colspan="2">Contains the access control information for all stated APICalls of the eCard-API-Framework (see below for details).</td></tr><tr><td colspan="3"></td></tr><tr><td colspan="3">The APIAccessControlList element comprises a series of APIAccessControlRule elements which each defines an access control rule for access to the APICalls (see below for details).</td></tr><tr><td>Name</td><td colspan="2">Description</td></tr><tr><td>APIAccessRule</td><td colspan="2">Contains an access control rule for an APICall (see below for details).In this context, the principle that an access which is not explicitly permitted is forbidden applies.</td></tr></table>

<!-- page: 13 -->

![Figure](images/image_000000_dfe29d1632f23fe5.png)

The APIAccessControlRule element is part of the APIAccessControlList element above and contains the access control information for an API function.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>APICall</td><td>Contains the name of the API function. An overview of the eCard-API-Framework is provided in [TR-03112-1]. In addition, it MUST be possible to manage access control information for functions in &quot;convenience layers&quot; so that in certain application scenarios — and if necessary for certain smart card types (e.g. electronic health card) - only access to well-defined and especially verified special applications is possible.</td></tr><tr><td>Address</td><td>MAY specify permissible IP addresses and ports in the format Address:Port (d.h. aaa.bbb.ccc.ddd:Port) to which the respective access control rule refers.In this context, the wildcard &quot;*&quot; MAY also be used (e.g. &quot;77.87.*.*.*&quot;).If this element is missing, the access control rule refers to local access to the eCard-API-Framework via the C- or Java-interface (also refer to [TR-03112-1]).</td></tr><tr><td>TC_Protocol</td><td>MAY specify to which trusted channel protocol (also refer to CardApplicationPath in [TR-03112-4]) the access control rule refers.If this element is missing, no trusted channel protocol is assumed for the respective access control rule.</td></tr></table>

<!-- page: 14 -->

<table><tr><td rowspan="3"></td><td>APISecurityCondition</td><td>Contains the security condition for this access control rule. See below for details.</td></tr><tr><td colspan="2"></td></tr><tr><td colspan="2">APISecurityConditionis part of APIAccessControlRule (see above). With this structure any Boolean expression can be stated from elementary authentication conditions in a manner similar to the SecurityCondition for AccessRules in accordance with [ISO24727-3] (also refer to [TR-03112-4]).Such an APIAuthenticationState is defined as follows:</td></tr><tr><td rowspan="3"></td><td colspan="2"></td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>DIDName</td><td>Specifies the name of a DID in a security module which is permanently assigned to the eCard-API-Framework.</td></tr><tr><td>DIDScope</td><td colspan="2">Is an optional parameter which resolves any ambivalence between local and global DIDs with the same name. If the DID is already uniquely specified by the stated DIDName, this element MAY be omitted.</td></tr></table>

<!-- page: 15 -->

<table><tr><td rowspan="8"></td><td colspan="2">DIDStateQualifier</td><td>MAY be used for certificate-based authentication processes on cards (also refer to [TR-03112-7]).</td></tr><tr><td colspan="2">Certificate</td><td>Specifies the certificate stored in the certificate database which serves as trust anchor in the event of a non-card based authentication (e.g. by means of TLS, also refer to CardApplicationPath in [TR-03112-4] and TC_API_Open in [TR-03112-7].).</td></tr><tr><td colspan="2">AuthenticationState</td><td>States whether the respective authentication condition must be set or not (also refer to [ISO24727-3] and [TR-03112-4]).</td></tr><tr><td colspan="3">Status information and errors in APIACLList (also refer to [TR-03112-1] Sections 4.1 and 4.2).</td></tr><tr><td>Name</td><td colspan="2">Error codes</td></tr><tr><td>ResultMajor</td><td colspan="2">/resultmajor#ok/resultmajor#error/resultmajor#warning</td></tr><tr><td>ResultMinor</td><td colspan="2">/resultminor/al/common#internalError/resultminor/al/common#parameterError/resultminor/al#unknownAPIFunction/resultminor/dp#unknownChannelHandle/resultminor/sal#securityConditionsNotSatisfied</td></tr><tr><td>ResultMessage</td><td colspan="2">MAY contain more detailed information on the error which occurred if required.</td></tr><tr><td>Precondition</td><td colspan="3">For access to this function the administrator MUST be authenticated in accordance with the applicable security policies for the operation of the eCard-API-Framework.</td></tr><tr><td>Postcondition</td><td colspan="3"></td></tr><tr><td>Note</td><td colspan="3">Also refer to CardApplicationACL in [TR-03112-4].For successful access to card application services (also refer to [TR-03112-4], Section 3.1.3 ff), the access control conditions for the APICalls AND the specific card access control conditions MUST be met.For this reason access to these [ISO24727-3] functions SHOULD be permitted without restriction in general cases.</td></tr></table>

# 3.1.4 APIACLModify

<table><tr><td>Name</td><td>APIACLModify</td></tr><tr><td>Description</td><td>With the aid of the OPTIONAL APIACLModify function an access rule</td></tr></table>

<!-- page: 16 -->

<table><tr><td></td><td colspan="2">MAY be modified for a specific API function.If this function is supported it MAY ONLY be made available to an administrator who is authenticated in accordance with the applicable security policy for the operation of the eCard-API-Framework.Regardless of the support of this function it MUST be ensured that the applicable access control policy for API-calls is enforced.</td></tr><tr><td rowspan="3">Invocation parameters</td><td colspan="2"></td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>APIAccessControlList</td><td>Contains the modified access control list for APIcalls, which is activated at the latest the next time the eCard-API-Framework is started. Details on the APIAccessControlListType are given on page 13.</td></tr><tr><td rowspan="7">Return parameters</td><td colspan="2">ResponseType</td></tr><tr><td colspan="2">Return of the APIACLModify function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>dss:Result</td><td>Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr><tr><td colspan="2">Status information and errors in APIACLModify (also refer to [TR-03112-1] Sections 4.1 and 4.2).</td></tr><tr><td>Name</td><td>Error codes</td></tr><tr><td>ResultMajor</td><td>• /resultmajor#ok• /resultmajor#error• /resultmajor#warning</td></tr></table>

<!-- page: 17 -->

<table><tr><td rowspan="2"></td><td>ResultMinor</td><td>/resultminor/al/common#internalError/resultminor/al/common#parameterError/resultminor/al#unknownAPIFunction/resultminor/dp#unknownChannelHandle/resultminor/sal#invalidAccessControlInformation/resultminor/sal#securityConditionsNotSatisfied</td></tr><tr><td>ResultMessage</td><td>MAY contain more detailed information on the error which occurred if required.</td></tr><tr><td>Precondition</td><td colspan="2">For access to this function the administrator MUST be authenticated in accordance with the definitive security policies applicable for operation of the eCard framework.</td></tr><tr><td>Postcondition</td><td colspan="2">The modified access control information becomes effective when the eCard-API-Framework is started the next time at the latest.</td></tr><tr><td>Note</td><td colspan="2">Also refer to CardApplicationACL in [TR-03112-4].For successful access to card application services (also refer to [TR-03112-4], Section 3.1.3 ff), the access control conditions for the APICalls AND the specific card access control conditions MUST be met. For this reason access to these [ISO24727-3] functions SHOULD be permitted without restriction as a rule.</td></tr></table>

# 3.1.5 FrameworkUpdate

<table><tr><td>Name</td><td colspan="2">FrameworkUpdate</td></tr><tr><td>Description</td><td colspan="2">An installation of the eCard-API-Framework can be updated with the FrameworkUpdate function. As a result of calling FrameworkUpdate the eCard-API-Framework performs the “Basic Update Protocol” as specified in [TR-03112-7] with the update server defined by the UpdateService-element of the default parameters (cf. page 21).</td></tr><tr><td>Invocation parameters</td><td colspan="2"></td></tr><tr><td rowspan="3">Return</td><td colspan="2">Invocation of the FrameworkUpdate function is performed without parameters.</td></tr><tr><td colspan="2"></td></tr><tr><td>Return of the FrameworkUpdate function.</td><td>Description</td></tr><tr><td>Name</td><td colspan="2">Description</td></tr></table>

<!-- page: 18 -->

<table><tr><td rowspan="8"></td><td colspan="2">dss:Result</td><td>Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr><tr><td colspan="3">Status information and errors with FrameworkUpdate (also refer to [TR-03112-1] Sections 4.1 and 4.2).</td></tr><tr><td>Name</td><td colspan="2">Error codes</td></tr><tr><td>ResultMajor</td><td colspan="2">• /resultmajor#ok• /resultmajor#error• /resultmajor#warning</td></tr><tr><td>ResultMinor</td><td colspan="2">• /resultminor/al/common#noPermission• /resultminor/al/common#internalError• /resultminor/al/common#parameterError• /resultminor/dp#unknownChannelHandle• /resultminor/dp#communicationError• /resultminor/dp#trustedChannelEstablishmentFailed• /resultminor/dp#unknownProtocol• /resultminor/dp#unknownWebserviceBinding• /resultminor/al/FrameworkUpdate#serviceNotAvailable• /resultminor/al/FrameworkUpdate#unknownModule• /resultminor/al/FrameworkUpdate#invalidVersionNumber• /resultminor/al/FrameworkUpdate#operationSystemNotSupported• /resultminor/al/FrameworkUpdate#noSpaceAvailable• /resultminor/al/FrameworkUpdate#securityConditionsNotSatisfied• /resultminor/sal#digitalSignatureNotCorrect• /resultminor/il/signature#invalidSignatureFormat</td></tr><tr><td>ResultMessage</td><td colspan="2">MAY contain more detailed information on the error which occurred if required.</td></tr><tr><td>Precondition</td><td colspan="2"></td></tr><tr><td>Postcondition</td><td colspan="2"></td></tr><tr><td>Note</td><td colspan="2"></td></tr></table>

# 3.1.6 GetDefaultParameters

<table><tr><td>Name</td><td>GetDefaultParameters</td></tr></table>

<!-- page: 19 -->

<table><tr><td>Description</td><td colspan="2">The default parameters of the eCard-API-Framework are read out with the aid of the GetDefaultParameters function.</td></tr><tr><td rowspan="3">Invocation parameters</td><td colspan="2"></td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>ChannelHandle</td><td>Optional parameter with which a remote system can be addressed (also refer to CardApplicationPath in [TR-03112-4]). If the local system is to be addressed, this parameter is omitted.</td></tr><tr><td rowspan="5">Return parameters</td><td colspan="2"></td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>dss:Result</td><td>Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr><tr><td>DefaultParameters</td><td>Contains the configured default parameters of the eCard-API-Framework (see below for details).</td></tr></table>

<!-- page: 20 -->

![Figure](images/image_000001_447bfd0d2c84798a.png)

The DefaultParameters element contains standard parameters and is part of GetDefaultParametersResponse (see above).

<table><tr><td>Name</td><td>Description</td></tr><tr><td>DefaultFrameworkBehaviour</td><td>Specifies the general behaviour of the eCard-API-Framework (see below for details).</td></tr><tr><td>DefaultSignOptions</td><td>Specifies the default signature options. The configured default content is automatically added to the dss:OptionalInputs-element in SignRequest (refer to [TR-03112-2], Section 3.2.1) as it would be provided by the client application. The default values MAY be overridden by explicitly providing an element of the same name in dss:OptionalInputs.</td></tr></table>

<!-- page: 21 -->

<table><tr><td rowspan="5"></td><td>DefaultVerifyOptions</td><td>Specifies the default verification options. The configured default content is automatically added to the dss:OptionalInputs-element in VerifyRequest (refer to [TR-03112-2], Section 3.2.2) as it would be provided by the client application. The default values MAY be overridden by explicitly providing an element of the same name in dss:OptionalInputs.</td></tr><tr><td>DefaultEncryptOptions</td><td>Specifies the default encryption options. The configured default content is automatically added to the dss:OptionalInputs-element in EncryptRequest (refer to [TR-03112-2], Section 3.2.1) as it would be provided by the client application. The default values MAY be overridden by explicitly providing an element of the same name in dss:OptionalInputs</td></tr><tr><td>DefaultDecryptOptions</td><td>Specifies the default decryption options. The configured default content is automatically added to the dss:OptionalInputs-element in DecryptRequest (refer to [TR-03112-2], Section 3.2.1) as it would be provided by the client application. The default values may be overridden by explicitly providing an element of the same name in dss:OptionalInputs.</td></tr><tr><td>DefaultHashAlgorithm</td><td>Defines the standard hash algorithm (also refer to [TR-03112-4], Annex A.3).</td></tr><tr><td>DefaultCipherSuite</td><td>Defines the standard cipher suite which is to be used in the framework of TC_API_Open (also refer to [TR-03112-2]).</td></tr></table>

<!-- page: 22 -->

<table><tr><td rowspan="7"></td><td>DefaultTSA</td><td>Defines the standard time stamping services (also refer to Sections 3.6.5 and 3.6.6).If several time stamping services are configured for a corresponding time stamp type, the first suitable service in the list is addressed.If a time stamp service is referred to with the address 127.0.1.0, the eCard-API-Framework is instructed to generate the time stamp itself.</td></tr><tr><td>DefaultMessages</td><td>Defines the standard messages for recording and modifying PINs on a card terminal (see below for details).</td></tr><tr><td>UpdateService</td><td>Contains information on the update service to be used (see below for details).</td></tr><tr><td>DefaultCardInfoRepository</td><td>MAY specify the address of the standard CardInfo repository server (also refer to GetCardInfoOr ACD in [TR-03112-5]).</td></tr><tr><td>OtherParameters</td><td>MAY contain other (manufacturer-specific) parameters.</td></tr><tr><td colspan="2">DefaultFrameworkBehaviour is part of DefaultParameters (see above).</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>VerbosityLevel</td><td>Specifies in how much detail the framework reports on detailed processes. The following values are provided:0: No information is returned on the individual steps&gt;0: Information is returned on the individual stepsAn additional differentiation of the positive values for VerbosityLevel MAY be defined by the manufacturer.</td></tr></table>

<!-- page: 23 -->

<table><tr><td rowspan="8"></td><td>VerifyAddedIdentity</td><td>A digital identity (certificate or TSL) MAY ONLY be added to the certificate data base, if its digital signature is mathematically correct. Furthermore there MAY be additional verification steps required before an identity is added. The VerifyAddedIdentity-element states which additional verification steps MUST be performed before a digital identity is added (see below for details).</td></tr><tr><td rowspan="2">VerifyAddedIdentity type = &lt;anonymous&gt;</td><td>AddTrustedIdentityCheckAlgorithm type = boolean</td></tr><tr><td>AddCertificate type = ec:AddCertificateOptionsType</td></tr><tr><td colspan="2">VerifyAddedIdentity is part of DefaultFrameworkBehaviour (see above).</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>AddTrustedIdentity CheckAlgorithm</td><td>States whether the suitability of the employed signature and hash algorithm MUST be verified when adding a root certificate, which is to be regarded as trustworthy.</td></tr><tr><td>AddCertificate</td><td>Specifies which verifications MUST be performed when a certificate is added (also refer to Section 3.5.3).</td></tr><tr><td>DefaultMessages type = &lt;anonymous&gt;</td><td>LocalizedMessages type = ec:LocalizedMessagesType 1..*DefaultMessages is part of DefaultParameters (refer to page 21).</td></tr><tr><td rowspan="2"></td><td>Name</td><td>Description</td></tr><tr><td>LocalizedMessages</td><td>Contains a set of standard messages for each supported language which is stated by the mandatory xml:lang attribute (see below for details).</td></tr></table>

<!-- page: 24 -->

<table><tr><td></td><td>LocalizedMessagesType</td></tr><tr><td>LocalizedMessages type = ec:LocalizedMessagesType 1..*</td><td>DefaultVUMessages type = iso:AltVUMessagesTypeDefaultMVDMessages type = iso:AltMVDMessagesType</td></tr></table>

LocalizedMessages is part of DefaultMessages and contains standard messages for a specific language.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>DefaultVUMessages</td><td>Defines the standard messages which are used for user verifications (also refer to VerifyUser in [TR-03112-6]).</td></tr><tr><td>DefaultMVDMessages</td><td>Defines the standard messages which are used for modification of identification data (also refer to ModifyVerificationData in [TR-03112-6]).</td></tr></table>

![Figure](images/image_000002_c50f8c9341cc3c5f.png)

The UpdateService element is part of the DefaultParameters element (refer to page 21) and contains information for the update service which is to be used with the “Basic Update Protocol” specified in [TR-03112-7].

<table><tr><td>Name</td><td>Description</td></tr><tr><td>Address</td><td>Specifies the address of the update service, the applicable binding and the required security parameters if applicable. Note however that this MAY be a local address so that an update is also possible without network access.</td></tr></table>

<!-- page: 25 -->

<table><tr><td rowspan="8"></td><td colspan="2">UpdateFrequency</td><td>Specifies the time interval after which an enquiry request is to be automatically sent to the update service.If this element is missing, no automatic enquiry is sent to the update service.</td></tr><tr><td colspan="2">AutomaticInstallation</td><td>MAY specify which class of updates (also refer to the UpdatePriority element in [TR-03112-7]) should be automatically loaded (when the eCard-API-Framework is terminated with TerminateFramework, also refer to Section 3.1.2).If this element is missing, no updates are automatically installed.</td></tr><tr><td colspan="2">Other</td><td>MAY contain other parameters.</td></tr><tr><td colspan="3">Status information and errors in GetDefaultParameters (also refer to [TR-03112-1] Sections 4.1 and 4.2).</td></tr><tr><td>Name</td><td colspan="2">Error codes</td></tr><tr><td>ResultMajor</td><td colspan="2">/resultmajor#ok/resultmajor#error</td></tr><tr><td>ResultMinor</td><td colspan="2">/resultminor/al/common#noPermission/resultminor/al/common#internalError/resultminor/al/common#parameterError/resultminor/dp#unknownChannelHandleIn addition, other protocol specific error messages MAY exist.</td></tr><tr><td>ResultMessage</td><td colspan="2">MAY contain more detailed information on the error which occurred if required.</td></tr><tr><td>Precondition</td><td colspan="3"></td></tr><tr><td>Postcondition</td><td colspan="3"></td></tr><tr><td>Note</td><td colspan="3"></td></tr></table>

# 3.1.7 SetDefaultParameters

<table><tr><td>Name</td><td>SetDefaultParameters</td></tr><tr><td>Description</td><td>The default parameters of the eCard-API-Framework are stored with the aid of the SetDefaultParameters function.</td></tr></table>

<!-- page: 26 -->

<table><tr><td rowspan="5">Invocation parameters</td><td colspan="2"></td></tr><tr><td colspan="2"></td></tr><tr><td colspan="2">Invocation of the SetDefaultParameters function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>ChannelHandle</td><td>Optional parameter with which a remote system can be addressed (also refer to CardApplicationPath in [TR-03112-4]). If the local system is to be addressed, this parameter is omitted.</td></tr><tr><td rowspan="5">Return parameters</td><td>DefaultParameters</td><td>Contains the configured default parameters of the eCard-API-Framework (refer to page 21 for details).</td></tr><tr><td colspan="2"></td></tr><tr><td colspan="2">Return of the SetDefaultParameters function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>dss:Result</td><td>Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr><tr><td colspan="3">Status information and errors in SetDefaultParameters (also refer to [TR-03112-1] Sections 4.1 and 4.2).</td></tr><tr><td>Name</td><td colspan="2">Error codes</td></tr><tr><td>ResultMajor</td><td colspan="2">• /resultmajor#ok• /resultmajor#error</td></tr></table>

<!-- page: 27 -->

<table><tr><td rowspan="2"></td><td>ResultMinor</td><td>/resultminor/al/common#noPermission/resultminor/al/common#internalError/resultminor/al/common#parameterError/resultminor/al/TrustedViewer#invalidID/resultminor/dp#unknownChannelHandle/resultminor/il/algorithm#hashAlgorithmNotSupported/resultminor/il/encryption#encryptionFormatNotSupported/resultminor/il/key#encryptionAlgorithmNotSupported/resultminor/il/signature#signatureFormatNotSupported/resultminor/il/signature#certificateFormatNotCorrect</td></tr><tr><td>ResultMessage</td><td>MAY contain more detailed information on the error which occurred if required.</td></tr><tr><td>Precondition</td><td colspan="2"></td></tr><tr><td>Postcondition</td><td colspan="2">The modified default parameters become effective the next time the framework is started at the latest.</td></tr><tr><td>Note</td><td colspan="2"></td></tr></table>

# 3.2 Card management

## 3.2.1 GetCardInfoList

<table><tr><td>Name</td><td colspan="2">GetCardInfoList</td></tr><tr><td>Description</td><td colspan="2">The GetCardInfoList function supplies a list of known card types in the form of CardInfo-files (also refer to [TR-03112-4], Annex A).</td></tr><tr><td rowspan="2">Invocation parameters</td><td colspan="2"></td></tr><tr><td>Invocation of the GetCardInfoList function.</td><td></td></tr><tr><td></td><td>Name</td><td>Description</td></tr></table>

<!-- page: 28 -->

<table><tr><td></td><td colspan="2">ChannelHandle</td><td>Optional parameter with which a remote system can be addressed (also refer to CardApplicationPath in [TR-03112-4]). If the local system is to be addressed, this parameter is omitted.</td></tr><tr><td rowspan="12">Return</td><td colspan="3"></td></tr><tr><td colspan="3">Return of the GetCardInfoList function.</td></tr><tr><td>Name</td><td colspan="2">Description</td></tr><tr><td>CardInfo</td><td colspan="2">Contains the CardInfo structure which is used for mapping of generic SAL-calls to card-specific APDUs. Details on this topic are contained in [TR-03112-4] (Annex A).</td></tr><tr><td>dss:Result</td><td colspan="2">Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr><tr><td colspan="3">Status information and errors in GetCardInfoList (also refer to [TR-03112-1] Sections 4.1 and 4.2).</td></tr><tr><td>Name</td><td colspan="2">Error codes</td></tr><tr><td>ResultMajor</td><td colspan="2">• /resultmajor#ok• /resultmajor#error</td></tr><tr><td>ResultMinor</td><td colspan="2">• /resultminor/al/common#noPermission• /resultminor/al/common#internalError• /resultminor/al/common#parameterError• /resultminor/dp#unknownChannelHandle</td></tr><tr><td>ResultMessage</td><td colspan="2">MAY contain more detailed information on the error which occurred if required.</td></tr><tr><td>Precondition</td><td colspan="3"></td></tr><tr><td>Postcondition</td><td colspan="3"></td></tr><tr><td>Note</td><td colspan="3"></td></tr></table>

# 3.2.2 SetCardInfoList

<table><tr><td>Name</td><td>SetCardInfoList</td></tr><tr><td>Description</td><td>The SetCardInfoList function stores a list of CardInfo structures which</td></tr></table>

<!-- page: 29 -->

<table><tr><td></td><td colspan="2">sequence may influence the sequence of steps and the performance of the card recognition procedure (also refer to [TR-03112-4], Annex A).</td></tr><tr><td rowspan="4">Invocation parameters</td><td colspan="2"></td></tr><tr><td colspan="2">Invocation of the SetCardInfoList function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>ChannelHandle</td><td>Optional parameter with which a remote system can be addressed (also refer to CardApplicationPath in [TR-03112-4]). If the local system is to be addressed, this parameter is omitted.</td></tr><tr><td>CardInfo</td><td colspan="2">Contains the CardInfo structure which is used for the mapping of generic ISO24727-3 calls to card-specific APDUs. Details on this topic are contained in [TR-03112-4] (Annex A).It must be noted that the sequence of the CardInfo structures transmitted here MAY have a significant influence on the sequence of steps in the card recognition process.</td></tr><tr><td rowspan="4">Return</td><td colspan="2"></td></tr><tr><td colspan="2">Return of the SetCardInfoList function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>dss:Result</td><td>Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr></table>

<!-- page: 30 -->

<table><tr><td rowspan="5"></td><td colspan="2">Status information and errors in SetCardInfoList (also refer to [TR-03112-1] Sections 4.1 and 4.2).</td></tr><tr><td>Name</td><td>Error codes</td></tr><tr><td>ResultMajor</td><td>/resultmajor#ok/resultmajor#error</td></tr><tr><td>ResultMinor</td><td>/resultminor/al/CardInfo#incorrectFile/resultminor/al/common#noPermission/resultminor/al/common#internalError/resultminor/al/common#parameterError/resultminor/dp#unknownChannelHandle</td></tr><tr><td>ResultMessage</td><td>MAY contain more detailed information on the error which occurred if required.</td></tr><tr><td>Precondition</td><td colspan="2"></td></tr><tr><td>Postcondition</td><td colspan="2"></td></tr><tr><td>Note</td><td colspan="2">The sequence of the transmitted CardInfo structures MAY have a significant influence on the sequence of steps and the performance of the card recognition process.</td></tr></table>

# 3.2.3 AddCardInfoFiles

<table><tr><td>Name</td><td>AddCardInfoFiles</td></tr><tr><td>Description</td><td>The AddCardInfoFiles function provides a sequence of additional CardInfo structures to the eCard-API-Framework. The new CardInfo structures are added to the end of the existing list. During import of the CardInfo files, a series of semantic verifications must be performed which ensure that the CardInfo files can be used safely. The following tests MUST be performed in particular (also refer to [TR-03112-4], Annex A.7):Test for content-related consistency (e.g. that URIs for protocols and algorithms are known)Verification of any signaturesVerification that protected key references are not referenced from unsigned parts of a CardInfo file.</td></tr></table>

<!-- page: 31 -->

<table><tr><td rowspan="4">Invocation parameters</td><td colspan="2"></td></tr><tr><td colspan="2"></td></tr><tr><td colspan="2">Invocation of the AddCardInfoFiles function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td rowspan="2"></td><td>ChannelHandle</td><td>Optional parameter with which a remote system can be addressed (also refer to CardApplicationPath in [TR-03112-4]). If the local system is to be addressed, this parameter is omitted.</td></tr><tr><td>CardInfo</td><td>Contains the CardInfo structure which is used for the mapping of generic ISO24727-3 invocations to card-specific APDUs. Details on this topic are contained in [TR-03112-4] (Annex A).The new CardInfo structures are added to the end of the existing list. CardInfo structures which are already on this list are ignored, whereby a warning (error code /resultminor/al/CardInfo#alreadyExisting) is returned in this case.</td></tr><tr><td rowspan="3">Return</td><td colspan="2"></td></tr><tr><td colspan="2">Return of the AddCardInfoFiles function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td></td><td>dss:Result</td><td>Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr></table>

<!-- page: 32 -->

<table><tr><td rowspan="5"></td><td colspan="2">Status information and errors in AddCardInfoFiles (also refer to [TR-03112-1] Sections 4.1 and 4.2).</td></tr><tr><td>Name</td><td>Error codes</td></tr><tr><td>ResultMajor</td><td>/resultmajor#ok/resultmajor#error</td></tr><tr><td>ResultMinor</td><td>/resultminor/al/CardInfo#addNotPossible/resultminor/al/CardInfo#alreadyExisting/resultminor/al/CardInfo#incorrectFile/resultminor/al/common#noPermission/resultminor/al/common#internalError/resultminor/al/common#parameterError/resultminor/dp#unknownChannelHandle</td></tr><tr><td>ResultMessage</td><td>MAY contain more detailed information on the error which occurred if required.</td></tr><tr><td>Precondition</td><td colspan="2"></td></tr><tr><td>Postcondition</td><td colspan="2"></td></tr><tr><td>Note</td><td colspan="2"></td></tr></table>

# 3.2.4 DeleteCardInfoFiles

<table><tr><td>Name</td><td colspan="2">DeleteCardInfoFiles</td></tr><tr><td>Description</td><td colspan="2">The DeleteCardInfoFiles function deletes a series of CardInfo files.</td></tr><tr><td rowspan="4">Invocation parameters</td><td colspan="2"></td></tr><tr><td colspan="2">Invocation of the DeleteCardInfoFiles function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>ChannelHandle</td><td>Optional parameter with which a remote system can be addressed (also refer to CardApplicationPath in [TR-03112-4]). If the local system is to be addressed, this parameter is omitted.</td></tr><tr><td>CardTypeIdentifier</td><td colspan="2">Contains a series of unique identifiers of the CardInfo structures which are to be deleted (also refer to [TR-03112-4], Annex A.3)</td></tr></table>

<!-- page: 33 -->

<table><tr><td rowspan="9">Return</td><td colspan="2">DeleteCardInfoFilesResponse @type = iso:ResponseType</td><td>ResponseType</td></tr><tr><td colspan="2">Return of the DeleteCardInfoFiles function.</td><td></td></tr><tr><td colspan="2">Name</td><td>Description</td></tr><tr><td colspan="2">dss:Result</td><td>Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr><tr><td colspan="3">Status information and errors in DeleteCardInfoFiles (also refer to [TR-03112-1] Sections 4.1 and 4.2).</td></tr><tr><td>Name</td><td colspan="2">Error codes</td></tr><tr><td>ResultMajor</td><td colspan="2">• /resultmajor#ok• /resultmajor#error</td></tr><tr><td>ResultMinor</td><td colspan="2">• /resultminor/al/CardInfo#notExisting• /resultminor/al/CardInfo#deleteNotPossible• /resultminor/al/common#noPermission• /resultminor/al/common#internalError• /resultminor/al/common#parameterError• /resultminor/dp#unknownChannelHandle</td></tr><tr><td>ResultMessage</td><td colspan="2">MAY contain more detailed information on the error which occurred if required.</td></tr><tr><td>Precondition</td><td colspan="3"></td></tr><tr><td>Postcondition</td><td colspan="3"></td></tr><tr><td>Note</td><td colspan="3"></td></tr></table>

# 3.3 Card terminal management

## 3.3.1 RegisterIFD

<table><tr><td>Name</td><td>RegisterIFD</td></tr><tr><td>Description</td><td>With the RegisterIFD function it is possible to add a card terminal with all configuration information. Furthermore this function may be used to reactivate one or all suspended card terminals.</td></tr></table>

<!-- page: 34 -->

<table><tr><td rowspan="3">Invocation parameters</td><td colspan="2"></td></tr><tr><td>RegisterIFD type = &lt;anonymous&gt;</td><td>ChannelHandle type = iso:ChannelHandleType 0..1IFDName type = string 0..1IFDConfiguration type = ec:IFDConfigurationType 0..1</td></tr><tr><td colspan="2">Invocation of the RegisterIFD function.</td></tr><tr><td colspan="2">Name</td><td>Description</td></tr><tr><td colspan="2">ChannelHandle</td><td>Optional parameter with which a remote system can be addressed (also refer to CardApplicationPath in [TR-03112-4]). If the local system is to be addressed, this parameter is omitted.</td></tr><tr><td colspan="2">IFDName</td><td>If the IFDName-parameter is present the referenced IFD isadded to the registry, if it has not been present yet orreactivated, if it is present and suspended.If the IFDName-parameter is missing, all registered IFDs, including the ones which have previously been suspended, will be reactivated.</td></tr></table>

<!-- page: 35 -->

<table><tr><td></td><td>IFDConfiguration</td><td>Optionally contains the configuration information for the card terminal addressed with IFDName. The detailed specification of these configuration parameters depends on the card terminal type and is therefore dependent on the manufacturer.The IFDConfigurationType is defined as follows:</td></tr><tr><td></td><td></td><td></td></tr><tr><td rowspan="2">Return</td><td></td><td>ResponseType</td></tr><tr><td></td><td></td></tr><tr><td colspan="3">Return of the RegisterIFD function.</td></tr><tr><td>Name</td><td colspan="2">Description</td></tr><tr><td>dss:Result</td><td colspan="2">Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr><tr><td colspan="3">Status information and errors in RegisterIFD (also refer to [TR-03112-1] Sections 4.1 and 4.2).</td></tr><tr><td>Name</td><td colspan="2">Error codes</td></tr><tr><td>ResultMajor</td><td colspan="2">/resultmajor#ok /resultmajor#error</td></tr></table>

<!-- page: 36 -->

<table><tr><td rowspan="2"></td><td>ResultMinor</td><td>/resultminor/al/common#noPermission/resultminor/al/common#internalError/resultminor/al/common#parameterError/resultminor/al/IFD#writeConfigurationNotPossible/resultminor/al/IFD#couldNotAdd/resultminor/al/IFD#addNotPossible/resultminor/dp#unknownChannelHandle/resultminor/ifdl/terminal#accessError</td></tr><tr><td>ResultMessage</td><td>MAY contain more detailed information on the error which occurred if required.</td></tr><tr><td>Precondition</td><td colspan="2"></td></tr><tr><td>Postcondition</td><td colspan="2">In case of a new IFD the IFDName and, if applicable, the configuration parameters are added to the card terminal management of the eCard-API-Framework. If the IFD addressed by the given IFDName has already been registered and suspended it is reactivated. If no IFDName has been provided all previously registered and possibly suspended IFDs are activated.</td></tr><tr><td>Note</td><td colspan="2"></td></tr></table>

# 3.3.2 UnregisterIFD

<table><tr><td>Name</td><td colspan="2">UnregisterIFD</td></tr><tr><td>Description</td><td colspan="2">The UnregisterIFD function temporarily or permanently removes a card terminal from the card terminal management of the eCard-API-Framework.</td></tr><tr><td rowspan="4">Invocation parameters</td><td colspan="2"></td></tr><tr><td colspan="2">Invocation of the UnregisterIFD function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>ChannelHandle</td><td>Optional parameter with which a remote system can be addressed (also refer to CardApplicationPath in [TR-03112-4]). If the local system is to be addressed, this parameter is omitted.</td></tr><tr><td>IFDName</td><td colspan="2">The name of the card terminal which is to be suspended or deleted.</td></tr></table>

<!-- page: 37 -->

<table><tr><td></td><td>Mode</td><td colspan="2">The Mode parameter specifies, whether the IFD is temporarily or permanently deactivated. It is of type UnregisterIFDModeType, which is defined as follows: &lt;simpleType name=&quot;UnregisterIFDModeType&quot;&gt; &lt;restriction base=&quot;string&quot;&gt; &lt;enumeration value=&quot;temporary&quot; /&gt; &lt;enumeration value=&quot;permanent&quot; /&gt; &lt;/restriction&gt; &lt;/simpleType&gt;</td></tr><tr><td rowspan="9">Return</td><td colspan="2">ResponseType</td></tr><tr><td>UnregisterIFDResponse 8 type = iso:ResponseType</td><td>dss:Result type = &lt;anonymous&gt;</td></tr><tr><td colspan="2">Return of the UnregisterIFD function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>dss:Result</td><td>Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr><tr><td colspan="2">Status information and errors in UnregisterIFD (also refer to [TR-03112-1] Sections 4.1 and 4.2).</td></tr><tr><td>Name</td><td>Error codes</td></tr><tr><td>ResultMajor</td><td>• /resultmajor#ok • /resultmajor#error</td></tr><tr><td>ResultMinor</td><td>• /resultminor/al/common#noPermission • /resultminor/al/common#internalError • /resultminor/al/common#parameterError • /resultminor/al/IFD#deleteNotPossible • /resultminor/dp#unknownChannelHandle • /resultminor/ifdl/terminal#unknownIFD • /resultminor/ifdl/terminal#accessError</td></tr><tr><td>ResultMessage</td><td>MAY contain more detailed information on the error which occurred if required.</td></tr><tr><td>Precondition</td><td colspan="2"></td></tr><tr><td>Postcondition</td><td colspan="2">The card terminal addressed with IFDName was removed from card terminal management of the eCard-API-Framework.</td></tr><tr><td>Note</td><td colspan="2"></td></tr></table>

<!-- page: 38 -->

# 3.4 Trusted viewer management

## 3.4.1 GetTrustedViewerList

<table><tr><td>Name</td><td colspan="2">GetTrustedViewerList</td></tr><tr><td>Description</td><td colspan="2">The GetTrustedViewerList function provides a list of available trustworthy display components (trusted viewer).</td></tr><tr><td rowspan="3">Invocation parameters</td><td colspan="2"></td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>ChannelHandle</td><td>Optional parameter with which a remote system can be addressed (also refer to CardApplicationPath in [TR-03112-4]). If the local system is to be addressed, this parameter is omitted.</td></tr><tr><td rowspan="5">Return</td><td colspan="2"></td></tr><tr><td>Return of the GetTrustedViewerList function.</td><td></td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>dss:Result</td><td>Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr><tr><td>TrustedViewerId</td><td>Contains the ID of the trusted viewer. The TrustedViewerId is defined as follows:</td></tr></table>

<!-- page: 39 -->

<table><tr><td rowspan="5"></td><td colspan="2">Status information and errors in GetTrustedViewerList (also refer to [TR-03112-1] Sections 4.1 and 4.2).</td></tr><tr><td>Name</td><td>Error codes</td></tr><tr><td>ResultMajor</td><td>• /resultmajor#ok• /resultmajor#error</td></tr><tr><td>ResultMinor</td><td>• /resultminor/al/common#noPermission• /resultminor/al/common#internalError• /resultminor/al/common#parameterError• /resultminor/dp#unknownChannelHandle</td></tr><tr><td>ResultMessage</td><td>MAY contain more detailed information on the error which occurred if required.</td></tr><tr><td>Precondition</td><td colspan="2"></td></tr><tr><td>Postcondition</td><td colspan="2"></td></tr><tr><td>Note</td><td colspan="2"></td></tr></table>

# 3.4.2 GetTrustedViewerConfiguration

<table><tr><td>Name</td><td colspan="2">GetTrustedViewerConfiguration</td></tr><tr><td>Description</td><td colspan="2">The GetTrustedViewerConfiguration function reads the configuration information which is saved in the eCard-API-Framework for a specific trusted viewer.</td></tr><tr><td rowspan="5">Invocation parameters</td><td colspan="2"></td></tr><tr><td colspan="2">Invocation of the GetTrustedViewerConfiguration function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>ChannelHandle</td><td>Optional parameter with which a remote system can be addressed (also refer to CardApplicationPath in [TR-03112-4]). If the local system is to be addressed, this parameter is omitted.</td></tr><tr><td>TrustedViewerId</td><td>Contains the ID of the trusted viewer for which the configuration data are to be returned.</td></tr></table>

<!-- page: 40 -->

<table><tr><td rowspan="13">Return</td><td colspan="2"></td></tr><tr><td colspan="2">Return of the GetTrustedViewerConfiguration function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>dss:Result</td><td>Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr><tr><td>ViewerConfiguration</td><td>Contains the configuration data of the trusted viewer (see below for details).</td></tr><tr><td colspan="2"></td></tr><tr><td colspan="2">The ViewerConfiguration element is part of GetTrustedViewerConfigurationResponse (see above).</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>SupportedDocumentTypes</td><td>Contains information on those document types which are supported by the trusted viewer (see below for details).</td></tr><tr><td>IFDName</td><td>MAY contain a reference to a card terminal which logically links to the trusted viewer.</td></tr><tr><td colspan="2"></td></tr><tr><td colspan="2">The SupportedDocumentTypes is part of ViewerConfiguration (see above).</td></tr><tr><td>Name</td><td>Description</td></tr></table>

<!-- page: 41 -->

<table><tr><td rowspan="8"></td><td>MimeType</td><td>States the supported document type in accordance with [MIME].</td></tr><tr><td>Application</td><td>MAY associate an application with this Mime type.</td></tr><tr><td>StyleSheet</td><td>MAY contain a number of style sheets which are used for depiction of specific XML-based data.</td></tr><tr><td colspan="2">Status information and errors in GetTrustedViewerConfiguration (also refer to [TR-03112-1] Sections 4.1 and 4.2).</td></tr><tr><td>Name</td><td>Error codes</td></tr><tr><td>ResultMajor</td><td>• /resultmajor#ok• /resultmajor#error</td></tr><tr><td>ResultMinor</td><td>• /resultminor/al/common#noPermission• /resultminor/al/common#internalError• /resultminor/al/common#parameterError• /resultminor/al/TrustedViewer#invalidID• /resultminor/dp#unknownChannelHandle</td></tr><tr><td>ResultMessage</td><td>MAY contain more detailed information on the error which occurred if required.</td></tr><tr><td>Precondition</td><td colspan="2"></td></tr><tr><td>Postcondition</td><td colspan="2"></td></tr><tr><td>Note</td><td colspan="2"></td></tr></table>

# 3.4.3 SetTrustedViewerConfiguration

<table><tr><td>Name</td><td colspan="2">SetTrustedViewerConfiguration</td></tr><tr><td>Description</td><td colspan="2">The SetTrustedViewerConfiguration function stores the configuration information for a specific trusted viewer.</td></tr><tr><td>Invocation parameters</td><td colspan="2"></td></tr><tr><td></td><td>Invocation of the SetTrustedViewerConfiguration function.</td><td></td></tr><tr><td></td><td>Name</td><td>Description</td></tr></table>

<!-- page: 42 -->

<table><tr><td rowspan="3"></td><td colspan="2">ChannelHandle</td><td>Optional parameter with which a remote system can be addressed (also refer to CardApplicationPath in [TR-03112-4]). If the local system is to be addressed, this parameter is omitted.</td></tr><tr><td colspan="2">TrustedViewerId</td><td>Contains the ID of the trusted viewer for which the configuration data are stored.</td></tr><tr><td colspan="2">ViewerConfiguration</td><td>Contains the configuration information for the stated trusted viewer (for details refer to page 41).</td></tr><tr><td rowspan="10">Return</td><td colspan="3"></td></tr><tr><td colspan="3">Return of the SetTrustedViewerConfiguration function.</td></tr><tr><td colspan="2">Name</td><td>Description</td></tr><tr><td colspan="2">dss:Result</td><td>Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr><tr><td colspan="3">Status information and errors in SetTrustedViewerConfiguration (also refer to [TR-03112-1] Sections 4.1 and 4.2).</td></tr><tr><td>Name</td><td colspan="2">Error codes</td></tr><tr><td>ResultMajor</td><td colspan="2">• /resultmajor#ok• /resultmajor#error</td></tr><tr><td>ResultMinor</td><td colspan="2">• /resultminor/al/common#noPermission• /resultminor/al/common#internalError• /resultminor/al/common#parameterError• /resultminor/al/TrustedViewer#invalidID• /resultminor/al/TrustedViewer#invalidConfiguration• /resultminor/dp#unknownChannelHandle• /resultminor/ifdl/terminal#unknownIFD</td></tr><tr><td>ResultMessage</td><td colspan="2">MAY contain more detailed information on the error which occurred if required.</td></tr><tr><td>Precondition</td><td colspan="3"></td></tr><tr><td>Postcondition</td><td colspan="3"></td></tr><tr><td>Note</td><td colspan="3"></td></tr></table>

<!-- page: 43 -->

# 3.4.4 AddTrustedViewer

<table><tr><td>Name</td><td colspan="2">AddTrustedViewer</td></tr><tr><td>Description</td><td colspan="2">With the AddTrustedViewer function, a trusted viewer can be added with all configuration information.</td></tr><tr><td rowspan="6">Invocation parameters</td><td colspan="2"></td></tr><tr><td>AddTrustedViewer 3type = &lt;anonymous&gt;</td><td>ChannelHandletype = iso:ChannelHandleType0..1TrustedViewerIdtype = ec:TrustedViewerIdTypeViewerConfigurationtype = ec:ViewerConfigurationType0..1</td></tr><tr><td colspan="2">Invocation of the AddTrustedViewer function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>ChannelHandle</td><td>Optional parameter with which a remote system can be addressed (also refer to CardApplicationPath in [TR-03112-4]). If the local system is to be addressed, this parameter is omitted.</td></tr><tr><td>TrustedViewerId</td><td>Contains the unique identifier of the trusted viewer which is to be added to the eCard-API-Framework.</td></tr><tr><td></td><td>ViewerConfiguration</td><td>MAY contain the configurations of the trusted viewer (for details refer to page 41).</td></tr><tr><td rowspan="4">Return</td><td colspan="2">ResponseType</td></tr><tr><td>AddTrustedViewerResponse 3type = iso:ResponseType</td><td>dss:Resulttype = &lt;anonymous&gt;</td></tr><tr><td colspan="2">Return of the AddTrustedViewer function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td></td><td>dss:Result</td><td>Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr></table>

<!-- page: 44 -->

<table><tr><td rowspan="5"></td><td colspan="2">Status information and errors in AddTrustedViewer (also refer to [TR-03112-1] Sections 4.1 and 4.2).</td></tr><tr><td>Name</td><td>Error codes</td></tr><tr><td>ResultMajor</td><td>• /resultmajor#ok• /resultmajor#error</td></tr><tr><td>ResultMinor</td><td>• /resultminor/al/common#noPermission• /resultminor/al/common#internalError• /resultminor/al/common#parameterError• /resultminor/al/TrustedViewer#invalidConfiguration• /resultminor/al/TrustedViewer#alreadyExisting• /resultminor/dp#unknownChannelHandle• /resultminor/ifdl/terminal#unknownIFD</td></tr><tr><td>ResultMessage</td><td>MAY contain more detailed information on the error which occurred if required.</td></tr><tr><td>Precondition</td><td colspan="2"></td></tr><tr><td>Postcondition</td><td colspan="2"></td></tr><tr><td>Note</td><td colspan="2"></td></tr></table>

# 3.4.5 DeleteTrustedViewer

<table><tr><td>Name</td><td colspan="2">DeleteTrustedViewer</td></tr><tr><td>Description</td><td colspan="2">The DeleteTrustedViewer function removes a trusted viewer.</td></tr><tr><td rowspan="4">Invocation parameters</td><td colspan="2"></td></tr><tr><td colspan="2"></td></tr><tr><td colspan="2">Invocation of the DeleteTrustedViewer function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>ChannelHandle</td><td colspan="2">Optional parameter with which a remote system can be addressed (also refer to CardApplicationPath in [TR-03112-4]). If the local system is to be addressed, this parameter is omitted.</td></tr><tr><td>TrustedViewerId</td><td colspan="2">Contains the ID of the trusted viewer which is to be removed.</td></tr></table>

<!-- page: 45 -->

<table><tr><td rowspan="8">Return</td><td colspan="2">DeleteTrustedViewerResponse @type = iso:ResponseType</td><td>ResponseType</td></tr><tr><td colspan="2">Return of the DeleteTrustedViewer function.</td><td></td></tr><tr><td>Name</td><td colspan="2">Description</td></tr><tr><td>dss:Result</td><td colspan="2">Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr><tr><td colspan="3">Status information and errors in DeleteTrustedViewer (also refer to [TR-03112-1] Sections 4.1 and 4.2).</td></tr><tr><td>Name</td><td colspan="2">Error codes</td></tr><tr><td>ResultMajor</td><td colspan="2">• /resultmajor#ok• /resultmajor#error</td></tr><tr><td>ResultMinor</td><td colspan="2">• /resultminor/al/common#noPermission• /resultminor/al/common#internalError• /resultminor/al/common#parameterError• /resultminor/al/TrustedViewer#deleteNotPossible• /resultminor/al/TrustedViewer#invalidID• /resultminor/dp#unknownChannelHandle</td></tr><tr><td>ResultMessage</td><td colspan="3">MAY contain more detailed information on the error which occurred if required.</td></tr><tr><td>Precondition</td><td colspan="4"></td></tr><tr><td>Postcondition</td><td colspan="4"></td></tr><tr><td>Note</td><td colspan="4"></td></tr></table>

# 3.5 Identity management

## 3.5.1 GetTrustedIdentities

<table><tr><td>Name</td><td>GetTrustedIdentities</td></tr><tr><td>Description</td><td>The GetTrustedIdentities function creates a list of all trusted identities in the form of Trust-Service status lists (TSL) and certificates.</td></tr></table>

<!-- page: 46 -->

<table><tr><td rowspan="3">Invocation parameters</td><td colspan="2"></td></tr><tr><td colspan="2"></td></tr><tr><td colspan="2">Invocation of the GetTrustedIdentities function.</td></tr><tr><td rowspan="2"></td><td>Name</td><td>Description</td></tr><tr><td>ChannelHandle</td><td>Optional parameter with which a remote system can be addressed (also refer to CardApplicationPath in [TR-03112-4]). If the local system is to be addressed, this parameter is omitted.</td></tr><tr><td rowspan="5">Return</td><td colspan="2"></td></tr><tr><td colspan="2">Return of the GetTrustedIdentities function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>dss:Result</td><td>Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr><tr><td>TSL</td><td>MAY contain a series of Trust-Service Status Lists . See below for details concerning the structure of the TSLType.</td></tr></table>

<!-- page: 47 -->

<table><tr><td rowspan="4"></td><td>Certificate</td><td>MAY contain a series of trusted certificates.The ec:Certificate element is defined as follows:</td></tr><tr><td></td><td>&lt;element name=&quot;Certificate&quot;&gt;&lt;complexType&gt;&lt;simpleContent&gt;&lt;extensionbase=&quot;base64Binary&quot;&gt;&lt;attribute name=&quot;Type&quot;type=&quot;anyURI&quot; use=&quot;optional&quot;default=&quot;urn:ietf:rfc:3280&quot;&gt;&lt;/attribute&gt;&lt;/extension&gt;&lt;/simpleContent&gt;&lt;/complexType&gt;&lt;/element&gt;Here the type of the certificate MAY be specified in the Type attribute (also refer to CertificateType in [TR-03112-7]).</td></tr><tr><td colspan="2">The TSLType is used in the definition of GetTrustedIdentities-Response (see above), AddTSL (see Section 3.5.6).</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>TSLv3.1.2</td><td>This element contains a TSL according to [TS102231] Version 3.1.2 as it is used by Bundesnetzagentur and other European accreditation and supervision bodies for qualified electronic signatures.</td></tr><tr><td>Other</td><td>This element can be used to handle all other TSL-types.</td></tr><tr><td colspan="2">Status information and errors in GetTrustedIdentities (also refer to [TR-03112-1] Sections 4.1 and 4.2).</td></tr><tr><td>Name</td><td>Error codes</td></tr><tr><td>ResultMajor</td><td>• /resultmajor#ok• /resultmajor#error</td></tr><tr><td>ResultMinor</td><td>• /resultminor/al/common#noPermission• /resultminor/al/common#internalError• /resultminor/al/common#parameterError• /resultminor/dp#unknownChannelHandleIn addition, other specific protocol error messages can exist.</td></tr><tr><td>ResultMessage</td><td>MAY contain more detailed information on the error which occurred if required.</td></tr><tr><td>Precondition</td><td></td></tr><tr><td>Postcondition</td><td></td></tr><tr><td>Note</td><td></td></tr></table>

<!-- page: 48 -->

# 3.5.2 AddTrustedCertificate

<table><tr><td>Name</td><td colspan="2">AddTrustedCertificate</td></tr><tr><td>Description</td><td colspan="2">With the AddTrustedCertificate function, a certificate can be added to the list of trusted identities.</td></tr><tr><td>Invocation parameters</td><td colspan="2"></td></tr><tr><td rowspan="5"></td><td colspan="2">Invocation of the AddTrustedCertificate function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>ChannelHandle</td><td>Optional parameter with which a remote system can be addressed (also refer to CardApplicationPath in [TR-03112-4]). If the local system is to be addressed, this parameter is omitted.</td></tr><tr><td>ec:Certificate</td><td>Contains the trustworthy certificate which should be added to the certificate database (also refer to page 48).</td></tr><tr><td>CheckAlgorithms</td><td>Contains information on whether the current suitability of the algorithms used in the certificate should be verified.If an error occurs during this verification, the certificate is not added.If this element is missing, the configured DefaultParameters (refer to page 21) are used.</td></tr><tr><td rowspan="4">Return</td><td colspan="2"></td></tr><tr><td>Name</td><td>ResponseType</td></tr><tr><td>dss:Result</td><td>Dss:Resulttype = &lt;anonymous&gt;</td></tr><tr><td colspan="2">Return of the AddTrustedCertificate function.</td></tr><tr><td rowspan="2"></td><td>Name</td><td>Description</td></tr><tr><td>dss:Result</td><td>Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr></table>

<!-- page: 49 -->

<table><tr><td rowspan="4"></td><td colspan="2">Status information and errors in AddTrustedCertificate (also refer to [TR-03112-1] Sections 4.1 and 4.2).</td></tr><tr><td>Name</td><td>Error codes</td></tr><tr><td>ResultMajor</td><td>/resultmajor#ok/resultmajor#error</td></tr><tr><td>ResultMinor</td><td>/resultminor/al/common#noPermission/resultminor/al/common#internalError/resultminor/al/common#parameterError/resultminor/dp#unknownChannelHandle/resultminor/il/algorithm#hashAlgorithmNotSupported/resultminor/il/algorithm#signatureAlgorithmNotSupported/resultminor/il/signature#certificateFormatNotCorrect/resultminor/il/signature#signatureAlgorithmNotSuitable/resultminor/il/signature#hashAlgorithmNotSuitable/resultminor/il/signature#invalidCertificateExtension/resultminor/sal#digitalSignatureNotCorrect</td></tr><tr><td>ResultMessage</td><td>MAY contain more detailed information on the error which occurred if required.</td></tr><tr><td>Precondition</td><td colspan="2"></td></tr><tr><td>Postcondition</td><td colspan="2"></td></tr><tr><td>Note</td><td colspan="2">Before the certificate is added to the list of trustworthy certificates, the digital signature on the certificate is verified to ensure its mathematical validity and the current suitability of the algorithms is checked if necessary.</td></tr></table>

# 3.5.3 AddCertificate

<table><tr><td>Name</td><td>AddCertificate</td></tr><tr><td>Description</td><td>With the AddCertificate function, a sequence of non-trusted certificates can be added to the certificate database. These certificates MAY be used for encryption or to support the signature verification.</td></tr></table>

<!-- page: 50 -->

![Figure](images/image_000003_6c8f794a762d0ca4.png)

<!-- page: 51 -->

<table><tr><td rowspan="2"></td><td colspan="2">CheckCertificatePath</td><td>This option stipulates that the certificate path should be verified before the certificate is added to the certificate database.If an error occurs during this verification, the certificate is not added.If this element is missing, the configured DefaultParameters (refer to page 21) are used.</td></tr><tr><td colspan="2">CheckCertificateStatus</td><td>This option stipulates that the status of a certificate should be verified before it is added to the certificate database. If the address of an OCSP responder is included in a certificate, it SHOULD be used for the verification. Alternatively, a corresponding CRL MAY be evaluated.If an error occurs during this verification, the certificate is not added.If this element is missing, the configured DefaultParameters (refer to page 21) are used.</td></tr><tr><td rowspan="7">Return</td><td colspan="3">ResponseType</td></tr><tr><td colspan="3">AddCertificateResponse type = iso:ResponseType</td></tr><tr><td colspan="3">Return of the AddCertificate function.</td></tr><tr><td>Name</td><td colspan="2">Description</td></tr><tr><td>dss:Result</td><td colspan="2">Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr><tr><td colspan="3">Status information and errors in AddCertificate (also refer to [TR-03112-1] Sections 4.1 and 4.2).</td></tr><tr><td>Name</td><td colspan="2">Error codes</td></tr><tr><td>ResultMajor</td><td colspan="3">• /resultmajor#ok• /resultmajor#error• /resultmajor#warning</td></tr></table>

<!-- page: 52 -->

<table><tr><td rowspan="2"></td><td>ResultMinor</td><td>· /resultminor/al/common#noPermission· /resultminor/al/common#internalError· /resultminor/al/common#parameterError· /resultminor/dp#unknownChannelHandle· /resultminor/il/algorithm#hashAlgorithmNotSupported· /resultminor/il/algorithm#signatureAlgorithmNotSupported· /resultminor/il/service#ocspResponderUnreachable· /resultminor/il/service#directoryServiceUnreachable· /resultminor/il/signature#certificateNotFound· /resultminor/il/signature#certificateFormatNotCorrect· /resultminor/il/signature#invalidCertificateReference· /resultminor/il/signature#certificateChainInterrupted· /resultminor/il/signature#improperRevocationInformation· /resultminor/il/signature#signatureAlgorithmNotSuitable· /resultminor/il/signature#hashAlgorithmNotSuitable· /resultminor/il/signature#invalidCertificatePath· /resultminor/il/signature#certificateRevoked· /resultminor/il/signature#referenceTimeNotWithinCertificateValidityPeriod· /resultminor/il/signature#invalidCertificateExtension· /resultminor/sal#digitalSignatureNotCorrect· /resultminor/il/signature#certificatePathNotValidatedWarning· /resultminor/il/signature#certificateStatusNotCheckedWarning· /resultminor/il/signature#suiteabilityOfAlgorithmsNotCheckedWarning.</td></tr><tr><td>ResultMessage</td><td>MAY contain more detailed information on the error which occurred if required.</td></tr><tr><td>Precondition</td><td colspan="2"></td></tr><tr><td>Postcondition</td><td colspan="2"></td></tr><tr><td>Note</td><td colspan="2"></td></tr></table>

<!-- page: 53 -->

# 3.5.4 ExportCertificate

<table><tr><td>Name</td><td colspan="2">ExportCertificate</td></tr><tr><td>Description</td><td colspan="2">A certificate may be exported with the ExportCertificate function.</td></tr><tr><td rowspan="4">Invocation parameters</td><td colspan="2"></td></tr><tr><td colspan="2"></td></tr><tr><td colspan="2">Invocation of the ExportCertificate function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td rowspan="2">ChannelHandle</td><td colspan="2">Optional parameter with which a remote system can be addressed (also refer to CardApplicationPath in [TR-03112-4]). If the local system is to be addressed, this parameter is omitted.</td></tr><tr><td>Certificate</td><td>Specifies which certificates should be exported from the database. The X509IssuerSerialType is defined in [RFC3275].</td></tr><tr><td rowspan="5">Return</td><td colspan="2"></td></tr><tr><td colspan="2">Return of the ExportCertificate function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>dss:Result</td><td>Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr><tr><td>ec:Certificate</td><td>MAY occur several times and contains the requested certificate (also refer to page 48).</td></tr></table>

<!-- page: 54 -->

<table><tr><td rowspan="5"></td><td colspan="2">Status information and errors in ExportCertificate (also refer to [TR-03112-1] Sections 4.1 and 4.2).</td></tr><tr><td>Name</td><td>Error codes</td></tr><tr><td>ResultMajor</td><td>/resultmajor#ok/resultmajor#error</td></tr><tr><td>ResultMinor</td><td>/resultminor/al/common#noPermission/resultminor/al/common#internalError/resultminor/al/common#parameterError/resultminor/dp#unknownChannelHandle/resultminor/il/signature#certificateNotFound/resultminor/il/signature#invalidCertificateReference</td></tr><tr><td>ResultMessage</td><td>MAY contain more detailed information on the error which occurred if required.</td></tr><tr><td>Precondition</td><td colspan="2"></td></tr><tr><td>Postcondition</td><td colspan="2"></td></tr><tr><td>Note</td><td colspan="2"></td></tr></table>

# 3.5.5 DeleteCertificate

<table><tr><td>Name</td><td colspan="2">DeleteCertificate</td></tr><tr><td>Description</td><td colspan="2">The DeleteCertificate function deletes an existing (trustworthy or non-trustworthy) certificate from the certificate database.</td></tr><tr><td rowspan="4">Invocation parameters</td><td colspan="2"></td></tr><tr><td colspan="2">Invocation of the DeleteCertificate function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>ChannelHandle</td><td>Optional parameter with which a remote system can be addressed (also refer to CardApplicationPath in [TR-03112-4]). If the local system is to be addressed, this parameter is omitted.</td></tr><tr><td></td><td>Certificate</td><td>Specifies which certificate is to be deleted from the database. The X509IssuerSerialType is defined in [RFC3275].</td></tr></table>

<!-- page: 55 -->

<table><tr><td rowspan="9">Return</td><td colspan="2"></td></tr><tr><td colspan="2">Return of the DeleteCertificate function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>dss:Result</td><td>Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr><tr><td colspan="2">Status information and errors in DeleteCertificate (also refer to [TR-03112-1] Sections 4.1 and 4.2).</td></tr><tr><td>Name</td><td>Error codes</td></tr><tr><td>ResultMajor</td><td>• /resultmajor#ok• /resultmajor#error</td></tr><tr><td>ResultMinor</td><td>• /resultminor/al/common#noPermission• /resultminor/al/common#internalError• /resultminor/al/common#parameterError• /resultminor/dp#unknownChannelHandle• /resultminor/il/signature#invalidCertificateReference</td></tr><tr><td>ResultMessage</td><td>MAY contain more detailed information on the error which occurred if required.</td></tr><tr><td>Precondition</td><td colspan="2"></td></tr><tr><td>Postcondition</td><td colspan="2"></td></tr><tr><td>Note</td><td colspan="2"></td></tr></table>

# 3.5.6 AddTSL

<table><tr><td>Name</td><td>AddTSL</td></tr><tr><td>Description</td><td>A series of Trust-Service status lists according to [TS102231] can be added with the AddTSL function.</td></tr></table>

<!-- page: 56 -->

<table><tr><td rowspan="4">Invocation parameters</td><td colspan="2"></td></tr><tr><td colspan="2">Invocation of the AddTSL function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>ChannelHandle</td><td>Optional parameter with which a remote system can be addressed (also refer to CardApplicationPath in [TR-03112-4]). If the local system is to be addressed, this parameter is omitted.</td></tr><tr><td rowspan="2">Return</td><td colspan="2"></td></tr><tr><td colspan="2">Return of the AddTSL function.</td></tr><tr><td rowspan="6"></td><td>Name</td><td>Description</td></tr><tr><td>dss:Result</td><td>Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr><tr><td colspan="2">Status information and errors in AddTSL (also refer to [TR-03112-1] Sections 4.1 and 4.2).</td></tr><tr><td>Name</td><td>Error codes</td></tr><tr><td>ResultMajor</td><td>• /resultmajor#ok• /resultmajor#error• /resultmajor#warning</td></tr></table>

<!-- page: 57 -->

<table><tr><td rowspan="2"></td><td>ResultMinor</td><td>/resultminor/al/common#noPermission/resultminor/al/common#internalError/resultminor/al/common#parameterError/resultminor/dp#unknownChannelHandle/resultminor/il/algorithm#hashAlgorithmNotSupported/resultminor/il/algorithm#signatureAlgorithmNotSupported/resultminor/il/service#ocspResponderUnreachable/resultminor/il/service#directoryServiceUnreachable/resultminor/il/service#timeStampServiceUnreachable/resultminor/il/signature#certificateNotFoundException/resultminor/il/signature#certificateFormatNotCorrect/resultminor/il/signature#invalidCertificateReference/resultminor/il/signature#certificateChainInterrupted/resultminor/il/signature#resolutionOfObjectReferenceImpossible/resultminor/il/signature#transformationAlgorithmNotSupported/resultminor/il/signature#unknownViewer/resultminor/il/signature#certificatePathNotValidated/resultminor/il/signature#certificateStatusNotCheckedWarning/resultminor/il/signature#suitabilityOfAlgorithmsNotCheckedWarning/resultminor/il/signature#improperRevocationInformation/resultminor/sal#securityConditionsNotSatisfied</td></tr><tr><td>ResultMessage</td><td>MAY contain more detailed information on the error which occurred if required.</td></tr><tr><td>Precondition</td><td colspan="2"></td></tr><tr><td>Postcondition</td><td colspan="2"></td></tr><tr><td>Note</td><td colspan="2"></td></tr></table>

<!-- page: 58 -->

# 3.5.7 ExportTSL

<table><tr><td>Name</td><td colspan="2">ExportTSL</td></tr><tr><td>Description</td><td colspan="2">With the ExportTSL function, a Trust-Service status list can be exported in accordance with [TS102231].</td></tr><tr><td rowspan="3">Invocation parameters</td><td colspan="2"></td></tr><tr><td colspan="2"></td></tr><tr><td colspan="2">Invocation of the ExportTSL function.</td></tr><tr><td>Name</td><td colspan="2">Description</td></tr><tr><td>ChannelHandle</td><td colspan="2">Optional parameter with which a remote system can be addressed (also refer to CardApplicationPath in [TR-03112-4]). If the local system is to be addressed, this parameter is omitted.</td></tr><tr><td>SchemeName</td><td colspan="2">MAY contain the name of a specific TSL scheme (also refer to [TS102231]) in order to specify what TSLs are to be exported.</td></tr><tr><td>TSLSequenceNumber</td><td colspan="2">MAY contain the serial number of the requested TSL, if the SchemeName is specified. If the TSLSequenceNumber is present, but the SchemeName is not specified, the TSLSequenceNumber element will be ignored and there will be a corresponding warning (resultminor/al/TSL#TSLSequence NumberIgnoredWarning)If this element is missing, all available TSLs (of the specified TSL scheme) are exported.</td></tr></table>

<!-- page: 59 -->

<table><tr><td rowspan="9">Return</td><td colspan="2"></td></tr><tr><td colspan="2">Return of the ExportTSL function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>dss:Result</td><td>Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr><tr><td>TrustStatusList</td><td>MAY occur several times and contain a Trust-Service Status List according to [TS102231]. See page 48 for more information on the TSLType.</td></tr><tr><td colspan="2">Status information and errors in ExportTSL (also refer to [TR-03112-1] Sections 4.1 and 4.2).</td></tr><tr><td>Name</td><td>Error codes</td></tr><tr><td>ResultMajor</td><td>resulmtajor#okresulmtajor#errorresulmtajor#warning</td></tr><tr><td>ResultMinor</td><td>resulminor/al/common#noPermissionresulminor/al/common#internalErrorresulminor/al/common#parameterErrorresulminor/al/TSL#TSLSequenceNumberIgnoredWarningresulminor/dp#unknownChannelHandle</td></tr><tr><td>ResultMessage</td><td colspan="2">MAY contain more detailed information on the error which occurred if required.</td></tr><tr><td>Precondition</td><td colspan="2"></td></tr><tr><td>Postcondition</td><td colspan="2"></td></tr><tr><td>Note</td><td colspan="2"></td></tr></table>

# 3.5.8 DeleteTSL

<table><tr><td>Name</td><td>DeleteTSL</td></tr><tr><td>Description</td><td>With the DeleteTSL function, a sequence of Trust-Service status lists can be deleted from the list of trusted identities.</td></tr></table>

<!-- page: 60 -->

<table><tr><td rowspan="4">Invocation parameters</td><td colspan="2"></td></tr><tr><td colspan="2"></td></tr><tr><td colspan="2">Invocation of the DeleteTSL function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>ChannelHandle</td><td colspan="2">Optional parameter with which a remote system can be addressed (also refer to CardApplicationPath in [TR-03112-4]). If the local system is to be addressed, this parameter is omitted.</td></tr><tr><td>SchemeName</td><td colspan="2">MAY contain the name of a specific TSL scheme (also refer to [TS102231]) in order to specify what TSLs are to be exported.</td></tr><tr><td>TSLSequenceNumber</td><td colspan="2">MAY contain the serial number of the requested TSL, if the SchemeName is specified. If the TSLSequenceNumber is present, but the SchemeName is not specified, the TSLSequenceNumber will be ignored and there will be a corresponding warning (/resultminor/al/TSL #TSLSequenceNumberIgnoredWarning).If this element is missing, all available TSLs (of the specified TSL scheme) are exported.</td></tr><tr><td rowspan="4">Return</td><td colspan="2"></td></tr><tr><td>DeleteTSLResponse type = iso:ResponseType</td><td></td></tr><tr><td colspan="2">Return of the DeleteTSL function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>dss:Result</td><td colspan="2">Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr></table>

<!-- page: 61 -->

<table><tr><td rowspan="6"></td><td colspan="2">Status information and errors in DeleteTSL (also refer to [TR-03112-1] Sections 4.1 and 4.2).</td></tr><tr><td>Name</td><td>Error codes</td></tr><tr><td>ResultMajor</td><td>• /resultmajor#ok• /resultmajor#error• /resultmajor#warning</td></tr><tr><td>ResultMinor</td><td>• /resultminor/al/common#noPermission• /resultminor/al/common#internalError• /resultminor/al/common#parameterError• /resultminor/al/TSL#TSLSequenceNumberIgnoredWarning• /resultminor/dp#unknownChannelHandle</td></tr><tr><td>ResultMessage</td><td>MAY contain more detailed information on the error which occurred if required.</td></tr><tr><td>Precondition</td><td colspan="2"></td></tr><tr><td>Postcondition</td><td colspan="2"></td></tr><tr><td>Note</td><td colspan="2"></td></tr></table>

# 3.6 Service management

## 3.6.1 GetOCSPServices

<table><tr><td>Name</td><td colspan="2">GetOCSPServices</td></tr><tr><td>Description</td><td colspan="2">The GetOCSPServices function reads the list of known OCSP responders.</td></tr><tr><td rowspan="3">Invocation parameters</td><td></td><td></td></tr><tr><td></td><td></td></tr><tr><td colspan="2">Invocation of the GetOCSPServices function.</td></tr><tr><td>Name</td><td colspan="2">Description</td></tr><tr><td>ChannelHandle</td><td colspan="2">Optional parameter with which a remote system can be addressed (also refer to CardApplicationPath in [TR-03112-4]). If the local system is to be addressed, this parameter is omitted.</td></tr></table>

<!-- page: 62 -->

# Return

![Figure](images/image_000004_873d2e833097033f.png)

![Figure](images/image_000005_ba480af54da35895.png)

Return of the GetOCSPServices function.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>dss:Result</td><td>Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr><tr><td>OCSPService</td><td>Contains information on the available OCSP responders which MAY be used if a certificate which is to be verified does not contain the address of the OCSP responder in the authority information access extension (also refer to [RFC3280], Section 4.2.2.1). Details on the ServiceType are given below.</td></tr></table>

![Figure](images/image_000006_4abdc55d1229d275.png)

An element of ServiceType is part of GetOCSPServicesResponse, SetOCSPServices, GetDirectoryServicesResponse and SetDirectoryServices.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>Name</td><td>MAY contain the name of the service.</td></tr><tr><td>Address</td><td>Contains the address of the service.</td></tr></table>

<!-- page: 63 -->

<table><tr><td rowspan="5"></td><td colspan="2">Status information and errors in GetOCSPServices (also refer to [TR-03112-1] Sections 4.1 and 4.2).</td></tr><tr><td>Name</td><td>Error codes</td></tr><tr><td>ResultMajor</td><td>• /resultmajor#ok• /resultmajor#error</td></tr><tr><td>ResultMinor</td><td>• /resultminor/al/common#noPermission• /resultminor/al/common#internalError• /resultminor/al/common#parameterError• /resultminor/dp#unknownChannelHandle</td></tr><tr><td>ResultMessage</td><td>MAY contain more detailed information on the error which occurred if required.</td></tr><tr><td>Precondition</td><td colspan="2"></td></tr><tr><td>Postcondition</td><td colspan="2"></td></tr><tr><td>Note</td><td colspan="2"></td></tr></table>

# 3.6.2 SetOCSPServices

<table><tr><td>Name</td><td colspan="2">SetOCSPServices</td></tr><tr><td>Description</td><td colspan="2">The SetOCSPServices function writes the list of available OCSP responders.</td></tr><tr><td rowspan="5">Invocation parameters</td><td colspan="2"></td></tr><tr><td colspan="2"></td></tr><tr><td colspan="2"></td></tr><tr><td colspan="2"></td></tr><tr><td colspan="2"></td></tr><tr><td colspan=3">Invocation of the SetOCSPServices function.</td></tr><tr><td>Name</td><td colspan="2">Description</td></tr><tr><td>ChannelHandle</td><td colspan="2">Optional parameter with which a remote system can be addressed (also refer to CardApplicationPath in [TR-03112-4]). If the local system is to be addressed, this parameter is omitted.</td></tr><tr><td>OCSPService</td><td colspan="2">Contains information on the available OCSP responders which MAY be used if a certificate which is to be verified does not contain the address of the OCSP responder in the authority information access extension (also refer to [RFC3280], Section 4.2.2.1). Details on the ServiceType are given on page 63.When the list is written, the availability of the configured OCSP responders is checked.</td></tr></table>

<!-- page: 64 -->

<table><tr><td rowspan="9">Return</td><td colspan="2">ResponseType</td></tr><tr><td>SetOCSPServicesResponse @type = iso:ResponseType</td><td>dss:Resulttype = &lt;anonymous&gt;</td></tr><tr><td colspan="2">Return of the SetOCSPServices function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>dss:Result</td><td>Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr><tr><td colspan="2">Status information and errors in SetOCSPServices (also refer to [TR-03112-1] Sections 4.1 and 4.2).</td></tr><tr><td>Name</td><td>Error codes</td></tr><tr><td>ResultMajor</td><td>/resultmajor#ok/resultmajor#error</td></tr><tr><td>ResultMinor</td><td>/resultminor/al/common#noPermission/resultminor/al/common#internalError/resultminor/al/common#parameterError/resultminor/dp#unknownChannelHandle/resultminor/il/service#ocspResponderUnreachable</td></tr><tr><td>ResultMessage</td><td colspan="2">MAY contain more detailed information on the error which occurred if required.</td></tr><tr><td>Precondition</td><td colspan="2"></td></tr><tr><td>Postcondition</td><td colspan="2"></td></tr><tr><td>Note</td><td colspan="2"></td></tr></table>

# 3.6.3 GetDirectoryServices

<table><tr><td>Name</td><td colspan="2">GetDirectoryServices</td></tr><tr><td>Description</td><td colspan="2">The GetDirectoryServices function reads the list of the directory services accessible via LDAP or http.</td></tr><tr><td>Invocation parameters</td><td colspan="2"></td></tr><tr><td></td><td>Name</td><td>Description</td></tr></table>

<!-- page: 65 -->

<table><tr><td></td><td>ChannelHandle</td><td>Optional parameter with which a remote system can be addressed (also refer to CardApplicationPath in [TR-03112-4]). If the local system is to be addressed, this parameter is omitted.</td></tr><tr><td rowspan="9">Return</td><td colspan="2"></td></tr><tr><td colspan="2">Return of the GetDirectoryServices function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>dss:Result</td><td>Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr><tr><td>DirectoryService</td><td>Contains information on the available directory services which can be used for retrieval of certificates or blacklists (details on the ServiceType can be found on page 63).</td></tr><tr><td colspan="2">Status information and errors in GetDirectoryServices (also refer to [TR-03112-1] Sections 4.1 and 4.2).</td></tr><tr><td>Name</td><td>Error codes</td></tr><tr><td>ResultMajor</td><td>/resultmajor#ok/resultmajor#error</td></tr><tr><td>ResultMinor</td><td>/resultminor/al/common#noPermission/resultminor/al/common#internalError/resultminor/al/common#parameterError/resultminor/dp#unknownChannelHandle</td></tr><tr><td>ResultMessage</td><td>MAY contain more detailed information on the error which occurred if required.</td></tr><tr><td>Precondition</td><td colspan="2"></td></tr><tr><td>Postcondition</td><td colspan="2"></td></tr><tr><td>Note</td><td colspan="2"></td></tr></table>

# 3.6.4 SetDirectoryServices

<table><tr><td>Name</td><td>SetDirectoryServices</td></tr><tr><td>Description</td><td>The SetDirectoryServices function writes the list of available directory services.</td></tr></table>

<!-- page: 66 -->

<table><tr><td rowspan="4">Invocation parameters</td><td colspan="2"></td></tr><tr><td colspan="2"></td></tr><tr><td colspan="2">Invocation of the SetDirectoryServices function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td rowspan="2"></td><td>ChannelHandle</td><td>Optional parameter with which a remote system can be addressed (also refer to CardApplicationPath in [TR-03112-4]). If the local system is to be addressed, this parameter is omitted.</td></tr><tr><td>DirectoryService</td><td>Contains information on the available directory services (details on the ServiceType are given on page 63).When the list is written, the availability of the configured directory services is checked.</td></tr><tr><td rowspan="7">Return</td><td colspan="2"></td></tr><tr><td colspan="2">Return of the SetDirectoryServices function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>dss:Result</td><td>Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr><tr><td colspan="2">Status information and errors in SetDirectoryServices (also refer to [TR-03112-1] Sections 4.1 and 4.2).</td></tr><tr><td>Name</td><td>Error codes</td></tr><tr><td>ResultMajor</td><td>• /resultmajor#ok• /resultmajor#error</td></tr><tr><td>ResultMinor</td><td>• /resultminor/al/common#noPermission• /resultminor/al/common#internalError• /resultminor/al/common#parameterError• /resultminor/dp#unknownChannelHandle• /resultminor/il/service#directoryServiceUnreachable</td></tr></table>

<!-- page: 67 -->

<table><tr><td></td><td>ResultMessage</td><td>MAY contain more detailed information on the error which occurred if required.</td></tr><tr><td>Precondition</td><td colspan="2"></td></tr><tr><td>Postcondition</td><td colspan="2"></td></tr><tr><td>Note</td><td colspan="2"></td></tr></table>

# 3.6.5 GetTSServices

<table><tr><td>Name</td><td colspan="2">GetTSService</td></tr><tr><td>Description</td><td colspan="2">The GetTSServices function reads the list of time stamping services with the corresponding configuration information.</td></tr><tr><td rowspan="3">Invocation parameters</td><td colspan="2"></td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>ChannelHandle</td><td>Optional parameter with which a remote system can be addressed (also refer to CardApplicationPath in [TR-03112-4]). If the local system is to be addressed, this parameter is omitted.</td></tr><tr><td rowspan="5">Return</td><td colspan="2"></td></tr><tr><td>Return of the GetTSServices function.</td><td></td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>dss:Result</td><td>Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr><tr><td>TimeStampingService</td><td>MAY occur more than once and contains information in each case about one time stamp service (see below for details).</td></tr></table>

<!-- page: 68 -->

![Figure](images/image_000007_0a27cabeda453976.png)

The TimeStampingService element in GetTSServicesResponse and SetTSServices is of the TSServiceType, which extends the ServiceType (also refer to page 63) by the elements described below.

A unique name MUST be given here if the time stamp service is to be used as one of the configured default time stamping services (also refer to Section 3.1.6).

<table><tr><td>Name</td><td>Description</td></tr><tr><td>TimeStampType</td><td>MAY contain the time stamp type (also refer to SignOptions in [TR-03112-2]), which can be requested from this time stamping service.If TimeStampToken according to [RFC3161] are issued this element MAY be omitted.</td></tr><tr><td>dss:KeySelector</td><td>The presence of this optional element indicates, that the time stamp request MUST be signed with the specified key (refer to [DSS] and [TR-03112-2], Section 3.2.1). If the element is missing, the time stamp request is not signed.</td></tr><tr><td>PathSecurity</td><td>MAY state how the channel to the time stamp service should be protected (also refer to CardApplicationPath in [TR-03112-4]).</td></tr></table>

<!-- page: 69 -->

<table><tr><td rowspan="5"></td><td colspan="2">Status information and errors in GetTSService (also refer to [TR-03112-1] Sections 4.1 and 4.2).</td></tr><tr><td>Name</td><td>Error codes</td></tr><tr><td>ResultMajor</td><td>• /resultmajor#ok• /resultmajor#error</td></tr><tr><td>ResultMinor</td><td>• /resultminor/al/common#noPermission• /resultminor/al/common#internalError• /resultminor/al/common#parameterError• /resultminor/dp#unknownChannelHandle• /resultminor/dp#unknownCipherSuite• /resultminor/il/service#timeStampServiceUnreachable• /resultminor/il/signature#signatureFormatNotSupported• /resultminor/sal#nameAlreadyExisting• /resultminor/sal#unknownProtocol• /resultminor/sal#unknownCardType• /resultminor/sal#unknownDIDName• /resultminor/sal#fileNotFound</td></tr><tr><td>ResultMessage</td><td>MAY contain more detailed information on the error which occurred if required.</td></tr><tr><td>Precondition</td><td colspan="2"></td></tr><tr><td>Postcondition</td><td colspan="2"></td></tr><tr><td>Note</td><td colspan="2"></td></tr></table>

# 3.6.6 SetTSServices

<table><tr><td>Name</td><td colspan="2">SetTSServices</td></tr><tr><td>Description</td><td colspan="2">The SetTSServices function writes a list of the time stamping services together with all corresponding configuration information.</td></tr><tr><td rowspan="2">Invocation parameters</td><td colspan="2"></td></tr><tr><td colspan="2">Invocation of the SetTSServices function.</td></tr><tr><td></td><td>Name</td><td>Description</td></tr></table>

<!-- page: 70 -->

<table><tr><td rowspan="2"></td><td colspan="2">ChannelHandle</td><td>Optional parameter with which a remote system can be addressed (also refer to CardApplicationPath in [TR-03112-4]). If the local system is to be addressed, this parameter is omitted.</td></tr><tr><td colspan="2">TimeStampingService</td><td>MAY occur several times and contains information on a time stamping service (for details on the TSServiceType refer to page 69).</td></tr><tr><td rowspan="12">Return</td><td colspan="3">ResponseType</td></tr><tr><td colspan="3">SetTSServicesResponse @ type = iso:ResponseType → dss:Result type = &lt;anonymous&gt;</td></tr><tr><td colspan="3">Return of the SetTSServices function.</td></tr><tr><td>Name</td><td colspan="2">Description</td></tr><tr><td>dss:Result</td><td colspan="2">Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr><tr><td colspan="3">Status information and errors in SetTSServices (also refer to [TR-03112-1] Sections 4.1 and 4.2).</td></tr><tr><td>Name</td><td colspan="2">Error codes</td></tr><tr><td>ResultMajor</td><td colspan="2">• /resultmajor#ok• /resultmajor#error</td></tr><tr><td>ResultMinor</td><td colspan="2">• /resultminor/al/common#noPermission• /resultminor/al/common#internalError• /resultminor/al/common#parameterError• /resultminor/dp#unknownChannelHandle• /resultminor/dp#unknownCipherSuite• /resultminor/il/service#timeStampServiceUnreachable• /resultminor/il/signature#signatureFormatNotSupported• /resultminor/sal#nameAlreadyExisting• /resultminor/sal#unknownProtocol• /resultminor/sal#unknownCardType• /resultminor/sal#unknownDIDName• /resultminor/sal#fileNotFound</td></tr><tr><td>ResultMessage</td><td colspan="2">MAY contain more detailed information on the error which occurred if required.</td></tr><tr><td>Precondition</td><td colspan="3"></td></tr><tr><td>Postcondition</td><td colspan="3"></td></tr><tr><td>Note</td><td colspan="3">When new time stamping services are added, their availability SHOULD be checked.</td></tr></table>

<!-- page: 71 -->

References

<table><tr><td>[TR-03112-1]</td><td>BSI: TR-03112-1: eCard-API-Framework – Part 1: Overview and Generic Mechanisms</td></tr><tr><td>[TR-03112-2]</td><td>BSI: TR-03112-2: eCard-API-Framework – Part 2: eCard-Interface</td></tr><tr><td>[TR-03112-3]</td><td>BSI: TR-03112-3: eCard-API-Framework – Part 3: Management-Interface</td></tr><tr><td>[TR-03112-4]</td><td>BSI: TR-03112-4: eCard-API-Framework – Part 4: ISO24727-3-Interface</td></tr><tr><td>[TR-03112-5]</td><td>BSI: TR-03112-5: eCard-API Framework – Part 5: Suppor- Interface</td></tr><tr><td>[TR-03112-6]</td><td>BSI: TR-03112-6: eCard-API-Framework – Part 6: IFD-Interface</td></tr><tr><td>[TR-03112-7]</td><td>BSI: TR-03112-7: eCard-API-Framework – Part 7: Protocols</td></tr><tr><td>[TS102231]</td><td>ETSI: TS 102 231: Provision of harmonized Trust Service Provider (TSP) status information, Technical Specification</td></tr><tr><td>[MIME]</td><td>IANA: MIME Media Types</td></tr><tr><td>[RFC2119]</td><td>IETF: RFC 2119: S. Bradner: Key words for use in RFCs to Indicate Requirement Levels</td></tr><tr><td>[RFC3161]</td><td>IETF: RFC 3161: C. Adams, P. Cain, D. Pinkas, R. Zuccherato: Internet X.509 Public Key Infrastructure Time-Stamp Protocol (TSP)</td></tr><tr><td>[RFC3275]</td><td>IETF: RFC 3275: D. Eastlage, J. Reagle, D. Solo: (Extensible Markup Language) XMLSignature Syntax and Processing</td></tr><tr><td>[RFC3280]</td><td>IETF: RFC 3280: R. Housley, W. Polk, W. Ford, D. Solo: Internet X.509 Public Key Infrastructure, Certificate and Certificate Revocation List (CRL) Profile</td></tr><tr><td>[ISO24727-3]</td><td>ISO: ISO/IEC 24727-3: Identification Cards — Integrated Circuit Cards Programming Interfaces — Part 3: Application Interface</td></tr><tr><td>[ISO24727-4]</td><td>ISO: ISO/IEC 24727-4: Identification Cards — Integrated Circuit Cards Programming Interfaces — Part 4: Application programming interface (API) administration</td></tr><tr><td>[DSS]</td><td>OASIS: Digital Signature Service Core Protocols, Elements, and Bindings</td></tr></table>
