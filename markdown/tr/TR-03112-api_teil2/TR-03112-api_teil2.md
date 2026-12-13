---
source: "tr/TR-03112-api_teil2.pdf"
doc: "TR-03112-api_teil2"
pages: 48
sha256: "3e6729a5f46e9d06cdb10556460fb99a0075c434759b447082c962b247cd2527"
converter: "baidu/Unlimited-OCR-2 (transformers 4.57.1, revision 5632329a32e1)"
figures: 31
converted: 2026-12-06
---

## Inhaltsverzeichnis

- [1.1 Key Words](#1-1-key-words)
- [2.1 Objective](#2-1-objective)
- [2.2 Functions](#2-2-functions)
- [3.1 Functions for identity management](#3-1-functions-for-identity-management)
- [3.2.1 SignRequest](#3-2-1-signrequest)
- [1. Signature types](#1-signature-types)
- [2. Time stamp types](#2-time-stamp-types)
- [3.3.1 EncryptRequest](#3-3-1-encryptrequest)

<!-- page: 0 -->

Technical Guideline TR-03112-2

eCard-API-Framework – eCard-Interface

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

1 Overview of the eCard-API-Framework....4

1.1 Key Words....4

1.2 XML-Schema....5

2 Overview of the eCard-Interface....6

2.1 Objective....6

2.2 Functions....6

2.2.1 Functions for identity management....6

2.2.2 Signature functions....6

2.2.3 Encryption functions....7

3 Specification of the eCard-Interface....8

3.1 Functions for identity management....8

3.1.1 GetCertificate....8

3.2 Signature functions....9

3.2.1 SignRequest....9

3.2.2 VerifyRequest....22

3.2.3 ShowViewer....32

3.3 Encryption functions....35

3.3.1 EncryptRequest....35

3.3.2 DecryptRequest....43

# Table of Figures

<!-- page: 3 -->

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

<!-- page: 4 -->

# 1.2 XML-Schema

A XML-Schema is provided together with this Technical Guideline. In case of incongruencies, the specifications in this text take precedence. The graphical representations of the XML-Schema illustrate the schema. Note that the text of this Guideline might further restrict the presence or multiplicity of elements as compared to the schema definition.

<!-- page: 5 -->

# 2 Overview of the eCard-Interface

## 2.1 Objective

The eCard-Interface encapsulates important document related functions of the eCard-API-Framework in an application-orientated manner.

## 2.2 Functions

The eCard-Interface encapsulates the main functions of the eCard-API-Framework in an application-orientated manner. For this purpose the eCard-Interface provides the following function groups:

• Functions for identity management

• Signature functions

• Encryption functions

With the GetCertificate function, certificate applications can be transferred to a certification authority, from where they obtain their certificates.

In addition, the invocations specified by [DSS] can be used for the creation and verification of (qualified) electronic signatures in the formats according to [RFC3275] and [RFC3369], as well as the corresponding extensions from ETSI. This functional group also contains an interface to a trustworthy display component which can be used in particular for the displaying the data and test results requiring a signature.

Finally, with the encryption functions documents can be easily encrypted and decrypted in accordance with [RFC3369] and [XMLEnc] by simple function invocations.

### 2.2.1 Functions for identity management

- With the GetCertificate function, certificate applications can be transferred to a certification authority, from which certificates are obtained.

### 2.2.2 Signature functions

- The SignRequest function conforms with [DSS], and related profiles and permits the creation of (qualified) electronic signatures in popular high-level formats such as XML-DSig in accordance with [RFC3275], or cryptographic message syntax in accordance with [RFC3369]. These signatures may also contain time stamps, which can also be requested separately with this function.

- The VerifyRequest function conforms with [DSS] and related profiles and enables verification of signed objects (e.g. signatures, time stamps, certificates, blacklists).

- Th ShowViewer function enables display of documents in a trustworthy manner, which can be used for the creation and verification of signatures.

<!-- page: 6 -->

# 2.2.3 Encryption functions

- The EncryptRequest function enables encryption of data in accordance with [XMLEnc] or [RFC3369].

- The DecryptRequest function enables decryption of data encrypted in accordance with [XMLEnc] or [RFC3369].

<!-- page: 7 -->

# 3 Specification of the eCard-Interface

## 3.1 Functions for identity management

### 3.1.1 GetCertificate

<table><tr><td>Name</td><td colspan="2">GetCertificate</td></tr><tr><td>Description</td><td colspan="2">The GetCertificate function is used to request and obtain certificates. A wide range of protocols can be used for this purpose. Please refer to [TR-03112-7] for protocol specifications.</td></tr><tr><td rowspan="4">Invocation parameters</td><td colspan="2"></td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>Input</td><td>Contains the protocol&#x27;s input parameters and is of the abstract ProtocolDataType, which is defined as follows: &lt;complexType name=&quot;ProtocolDataType&quot; abstract=&quot;true&quot;&gt; &lt;complexContent&gt; &lt;extension base=&quot;anyType&quot;&gt; &lt;attribute name=&quot;Protocol&quot; type=&quot;anyURI&quot; use=&quot;required&quot; /&gt; &lt;/extension&gt; &lt;/complexContent&gt; &lt;/complexType&gt; The input format depends on the protocol used for certificate enquiries (also refer to [TR-03112-7]).</td></tr><tr><td rowspan="3">Return</td><td></td><td></td></tr><tr><td>Return of the CardUpdate function.</td><td></td></tr><tr><td>Name</td><td>Description</td></tr><tr><td></td><td>dss:Result</td><td>Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr></table>

<!-- page: 8 -->

<table><tr><td rowspan="5"></td><td colspan="2">Output</td><td>Contains the protocol&#x27;s output parameters and is of the abstract ProtocolDataType (see above).The output format depends on the protocol used for certificate enquiries (also refer to [TR-03112-7]).</td></tr><tr><td colspan="3">Status information and errors with GetCertificate (also refer to [TR-03112-1] Sections 4.1 and 4.2).</td></tr><tr><td>Name</td><td colspan="2">Error codes</td></tr><tr><td>ResultMajor</td><td colspan="2">• /resultmajor#ok• /resultmajor#error• /resultmajor#warning</td></tr><tr><td>ResultMinor</td><td colspan="2">• /resultminor/al/common#noPermission• /resultminor/al/common#internalError• /resultminor/al/common#parameterErrorIn addition, other specific protocol error messages MAY exist.</td></tr><tr><td></td><td>ResultMessage</td><td colspan="2">MAY contain more detailed information on the occurred error if required.</td></tr><tr><td>Precondition</td><td colspan="3"></td></tr><tr><td>Postcondition</td><td colspan="3"></td></tr><tr><td>Note</td><td colspan="3"></td></tr></table>

# 3.2 Signature functions

## 3.2.1 SignRequest

<table><tr><td>Name</td><td>SignRequest</td></tr><tr><td>Description</td><td>The SignRequest function conforms largely&#x27; with [DSS], [AdES], [SigGer] and [SigPol] and serves to create (qualified) electronic signatures or time stamps for transmitted documents.</td></tr></table>

1 Deviations are due to the resolution of restrictions which seem to be unnecessary. For example, according to [DSS] (refer to section 3.2) only one dss:SignatureObject may be returned and the return of dss:Timestamp elements is not permitted in accordance with [AdES] (refer to section 3.4.1.2). The necessity of these restrictions is currently being discussed in the OASIS DSS-X working group.

<!-- page: 9 -->

<table><tr><td rowspan="3">Description</td><td colspan="2">RequestBaseType</td></tr><tr><td colspan="2"></td></tr><tr><td colspan="2">Invocation of the SignRequest function</td></tr><tr><td>Name</td><td colspan="2">Description</td></tr><tr><td>dss:Optional Inputs</td><td colspan="2">MAY contain any or all of the following elements, for which detailed information is provided below:ConnectionHandleKeySelectorGenerateUnderSignaturePolicyReturnSupportedSignaturePoliciesSignatureFormSignatureTypePropertiesIncludeEContentIncludeObjectSignaturePlacementSchemasTrustedViewerInfo</td></tr><tr><td>dss:Input Documents</td><td colspan="2">If a signature is to be generated this element MUST contain one or more dss:Document elements (refer to [DSS], Section 2.4.2).Note that according to [SigGer] one MAY NOT use elements of type dss:DocumentHash if (qualified) electronic signatures are to be generated. Therefore, no signature is generated in this case, and instead the error message/resultminor/il/signature#documentHashForSignature is returned.The dss:DocumentHash option MAY therefore ONLY be used for requesting time stamps.</td></tr></table>

<!-- page: 10 -->

![Figure](images/image_000000_43544da862929241.png)

![Figure](images/image_000001_55e7279c3af9aa0e.png)

![Figure](images/image_000002_d70c0cd01321f93c.png)

![Figure](images/image_000003_f8d9e1c33ec099cc.png)

![Figure](images/image_000004_6aaddd3695c6aa63.png)

![Figure](images/image_000005_761f3c9cc27d5117.png)

![Figure](images/image_000006_1f251d10dab1666f.png)

![Figure](images/image_000007_f976c28ecfce8a4b.png)

![Figure](images/image_000008_36c599a8620c944f.png)

![Figure](images/image_000009_e187c249f39cdeb7.png)

The ConnectionHandle-element MAY appear in dss:OptionalInputs. It contains a handle with which the connection to a card application can be addressed. If it is up to the eCard-API-Framework to choose an appropriate card application this element MAY be omitted. The ConnectionHandleType is defined and explained in [TR-03112-4].

<!-- page: 11 -->

![Figure](images/image_000010_6c9095dd84dde115.png)

The KeySelector-element MAY appear in dss:OptionalInputs. Addresses the key used for generating the signature. If it is up to the eCard-API-Framework to choose an appropriate key this element MAY be omitted. The KeySelector-element is defined and explained in [DSS] (Section 3.5.4).

In order to address a Differential Identity (DID) in a connected card application (cf. [ISO24727-3] and [TR-03112-4]) specified by the ConnectionHandle-element above the following two elements appear as child-element of Other:

- DIDName - Contains the name of the DID which is to be used for generating the signature.

- DIDScope - MAY be used to resolve any ambiguity between local and global DIDs with the same name.

![Figure](images/image_000011_03dc7d00daaaff7e.png)

The GenerateUnderSignaturePolicy-element MAY appear in dss:OptionalInputs and is defined and explained in [SigPol]. As explained in [SigPol] this element specifies the signature policy under which the signature is to be generated.

While the eCard-API-Framework SHOULD be implemented in a way such that the set of supported signature policies can be easily extended, at least the signature policies defined in [gemKon] Annex A MUST be supported.

![Figure](images/image_000012_a22ec88faefdd927.png)

The ReturnSupportedSignaturePolicies-element MAY appear in dss:OptionalInputs and is defined and explained in [SigPol]. As explained in [SigPol] this element is used to ask for the set of supported signature policies.

<!-- page: 12 -->

<table><tr><td></td><td>SignatureForm  type = anyURI</td></tr><tr><td></td><td>The SignatureForm-element MAY appear in dss:OptionalInputs and is defined and explained in [AdES].If the SignatureType-element defined below is urn:ietf:rfc:3275 or urn:ietf:rfc:3369 the SignatureForm-element, can be used to specify more precisely which form of the advanced electronic signature is to be generated according to [XAdES] or [TS101733] for XML and CMS signatures. With other SignatureTypes a warning /resultminor/il/signature#signatureTypeDoesNotSupportSignatureFormClarificationWarning is returned.The URI specified in Section 7.1 of [AdES] MUST be used for specification of the SignatureForm. Other URIs produce an error message /resultminor/il/signature#unknownSignatureForm.</td></tr></table>

<!-- page: 13 -->

# SignatureType

type = xs:anyURI

The SignatureType-element MAY appear in dss:OptionalInputs and is defined in [DSS].

As explained in [DSS] (Section 3.5.1) it is used to specify the type of signature or time stamp, which is to be created. The following types of signatures and time stamps are supported:

## 1. Signature types

- XML signature. If the URI urn:ietf:rfc:3275 is transmitted, the generation of an XML signature is initiated in accordance with [RFC3275] (or in connection with the SignatureForm described above in accordance with [XAdES]). Such a signature is returned as a ds:Signature element.

- CMS signature. If the URI urn:ietf:rfc:3369 is transmitted, a CMS signature according to [RFC3369] (or in connection with the SignatureForm described above in accordance with [TS101733]) is requested, whereby the signature is returned as a dss:Base64Signature with the URI stated above as Type.

- PDF signature. If the URI http://ns.adobe.com/pdf is transmitted, an integrated PDF signature is initiated in accordance with [PDF], whereby the signature is returned as dss:Base64Signature with the URI stated above as Type. If the transmitted document is not a Base64Data element with MIME type "application/pdf", an error /resultminor/il/signature#PDFSignatureForNonPDFDocument is returned.

## 2. Time stamp types

All time stamps are returned as a dss:Timestamp element in accordance with [DSS] Section 5.1, whereby the eCard-API-Framework creates the requested time stamp itself or MAY use an external time stamping service depending on the default configuration (also refer to [TR-03112-3]). In this context, it is necessary to distinguish between the following cases:

- RFC3161 time stamp. If the URI urn:ietf:rfc:3161 is transmitted, the creation of a time stamp for each transmitted document is initiated in accordance with [RFC3161] and returned in the child element RFC3161TimeStampToken of Timestamp.

- XML time stamp. If the URI urn:oasis:names:tc:dss:1.0:core:schema:XMLTimeStampToken is transmitted, the creation of an XML-based time stamp according to [DSS] Section 5.1.1 is initiated and the time stamp is returned as a ds:Signature element.

<!-- page: 14 -->

- RFC4998 archive time stamp. If the URI urn:ietf:rfc:4998 is transmitted, a single ArchiveTimeStamp is created from the transmitted documents or hash values in accordance with [RFC4998] and saved in a child element RFC4998ArchiveTimeStamp of Other type base64Binary with MIME type "application/ers".

Other SignatureType information results in an error message /resultminor/il/signature#signatureFormatNotSupported.

If the element is missing, the default behaviour is implemented (also refer to [TR-03112-3]).

![Figure](images/image_000013_b6911bcbdb6ff648.png)

The Properties-element MAY appear in dss:OptionalInputs and is defined in [DSS].

As explained in [DSS] (Section 3.5.5) it may contain instructions for inserting signed and non-signed attributes (refer to [DSS], Section 3.5.5).

In addition to the cases described in [AdES] Section 3.3.1.1.2.3, the URI http://www.bsi.bund.de/ecard/api/1.1/properties/previousTimeStampHash MUST be supported for the insertion of a hash value of a previously generated time stamp into a signed attribute. For this purpose the element PreviousTimeStampHash

![Figure](images/image_000014_5e2ab377edaf9246.png)

of type XAdES:DigestAlgAndValueType defined in [XAdES] is inserted, whereby the hash value is created over the TimeStampToken or the Signature element. Note that in the latter case the canonicalization algorithm, which is used for creating the signature MUST be applied before the hash calculation takes place.

As a result it can be proven that the signature was created after the time stated in the time stamp.

The time stamp to be included in the signature MAY be transmitted in the form of a dss:Timestamp element in accordance with [DSS] Section 5.1 or provided by the eCard-API-Framework itself.

<!-- page: 15 -->

<table><tr><td></td><td>IncludeEContent@type = &lt;anonymous&gt;The IncludeEContent-element MAY appear in dss:OptionalInputs and is defined in [DSS].As explained in [DSS] (Section 3.5.7) it states that the document shall be inserted into the CMS-signature. With time stamps (according to [RFC3161] or [DSS] Section 5.1), XML signatures or PDF signatures, this element is ignored and a warning /resultminor/il/signature#unableToIncludeEContentWarning is returned.</td></tr><tr><td></td><td>IncludeObject@type = &lt;anonymous&gt;The IncludeObject-element MAY appear multiple times in dss:OptionalInputs if an XML-signature according to [RFC3275] is requested (cf. SignatureType-element above). This element is defined and explained in [DSS] (Section 3.5.6).This element points to an object, which is transmitted in the InputDocuments element and shall be included in the signature.If the element is provided and a different signature type requested, this element is ignored and a warning/resultminor/il/signature#includeObjectOnlyForXMLSignatureAllowedWarning is returned.</td></tr><tr><td></td><td>The SignaturePlacement-element MAY appear in dss:OptionalInputs and is defined in [DSS] (Section 3.5.8).With this optional element, positioning of the signature in the document MAY be specified for XML based signatures in accordance with [RFC3275] and XML time stamps in accordance with [DSS] Section 5.1 (for details refer to [DSS] Section 3.5.8). With other signature types the element is ignored and a warning /resultminor/il/signature#ignoredSignaturePlacementFlagWarning is returned.If the element is missing, the signature is inserted as an additional node at the end of the document (directly in front of the document&#x27;s end tag).</td></tr></table>

<!-- page: 16 -->

![Figure](images/image_000015_00c3a3cc8bf35ad3.png)

The Schemas-element MAY appear in dss:OptionalInputs and is defined in [DSS] (Section 2.8.5).

It contains a number of XML schemata which can be used for validation of the transmitted XML documents (for details refer to [DSS], Section 2.8.5). If this element is missing, the configured default schemata are used for validation (also refer to [TR-03112-3]).

![Figure](images/image_000016_9d41d4ff658914af.png)

The TrustedViewerInfo-element MAY appear in dss:OptionalInputs and is described below.

If this element is present the document(s) transmitted in the InputDocuments-element MUST be displayed in a trusted viewer before signing. If this element is missing, no trusted viewer is invoked.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>TrustedViewerId</td><td>States which trusted viewer is to be used for displaying the documents, which are to be signed.If the element is missing, the viewer configured in DefaultSignOptions is used (also refer to [TR-03112-3]).</td></tr><tr><td>StyleSheet</td><td>Contains a stylesheet which is to be used for visualisation of XML documents.</td></tr></table>

<!-- page: 17 -->

<table><tr><td></td><td>IncludeViewerManifest</td><td>In the case of an XML signature and visualisation of the document to be signed in a stylesheet as described in [gemKon] (Section 5.4.6.3.1 and Annex A) in more detail, this states whether a reference to this stylesheet shall be inserted into the signature as a signature manifest. If the element is missing, or if it has the value TRUE, the style sheet reference is inserted as a signature manifest.If the element is FALSE or if a CMS based signature should be generated, no reference to the trusted viewer or any used style sheet is included in the signature.</td></tr><tr><td rowspan="3">Return</td><td colspan="2"></td></tr><tr><td colspan="2">SignResponse is the response to the SignRequest invocation</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td rowspan="2"></td><td>dss:Result</td><td>Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr><tr><td>dss:OptionalOutputs</td><td>MAY contain optional output elements. Depending on the dss:OptionalInputs element (see page 10) the following optional output elements MAY appear:DocumentWithSignatureUsedSignaturePolicySupportedSignaturePolicies</td></tr></table>

<!-- page: 18 -->

<table><tr><td rowspan="2"></td><td>dss:SignatureObject</td><td>In case of success this element contains the generated signatures or time stamps in the form of one or moredss:SignatureObject elements (refer to [DSS] Section 3.2 for details). Unlike in [DSS] this element MAY appear multiple times such that it is possible to implement batch signature scenarios as specified in [TR-03114].</td></tr><tr><td colspan="2"></td></tr><tr><td rowspan="2"></td><td colspan="2">The DocumentWithSignature-element MAY appear multiple times in dss:OptionalOutputs if the generation of enveloped XML signatures or PDF signatures was requested. This element is defined and explained in [DSS] (Section 3.5.8).In this case the dss:SignaturePtr alternative in dss:SignatureObject (also refer to [DSS] Section 2.5) MUST be used to provide a reference to the signatures contained in the documents.</td></tr><tr><td colspan="2"></td></tr><tr><td rowspan="2"></td><td colspan="2">The UsedSignaturePolicy-element appears in dss:OptionalOutputs if the GenerateUnderSignaturePolicy-element (see page 12) was provided in dss:OptionalInputs. Please refer to [SigPol] for more details.</td></tr><tr><td colspan="2"></td></tr><tr><td colspan="3">The SupportedSignaturePolicies-element appears in dss:OptionalOutputs if the ReturnSupportedSignaturePolicies-element (see page 12) was provided in dss:OptionalInputs. Please refer to [SigPol] for more details.</td></tr></table>

<!-- page: 19 -->

<table><tr><td rowspan="3"></td><td colspan="2">Status information and errors with SignResponse (also refer to [TR-03112-1] Sections 4.1 and 4.2).</td></tr><tr><td>Name</td><td>Error code</td></tr><tr><td>ResultMajor</td><td>/resultmajor#ok/resultmajor#error/resultmajor#warning</td></tr></table>

<!-- page: 20 -->

<table><tr><td></td><td>ResultMinor</td><td>/resultminor/al/common#noPermission/resultminor/al/common#internalError/resultminor/al/common#parameterError/resultminor/dp#unknownChannelHandle/resultminor/dp#communicationError/resultminor/dp#trustedChannelEstablishmentFailed/resultminor/dp#unknownProtocol/resultminor/dp#unknownWebserviceBinding/resultminor/sal#unknownDIDName/resultminor/sal#unknownDataSetName/resultminor/sal#unknownDSIName/resultminor/il/signature#signatureFormatNotSupported/resultminor/il/signature#PDFSignatureForNonPDFDocument/resultminor/il/signature#unableToIncludeEContent/resultminor/il/signature#ignoredSignaturePlacementFlag/resultminor/il/signature#certificateNotFound/resultminor/il/service#timeStampServiceUnreachable/resultminor/il/signature#resolutionOfObjectReferenceImpossible/resultminor/il/signature#transformationAlgorithmNotSupported/resultminor/il/signature#unknownViewer/resultminor/il/signature#signatureTypeDoesNotSupportSignatureFormClarificationWarning/resultminor/il/signature#unknownSignatureForm/resultminor/il/signature#includeObjectOnlyForXMLSignatureAllowedWarning/resultminor/il/algorithm#hashAlgorithmNotSupported/resultminor/il/signature#hashAlgorithmNotSuitable/resultminor/il/algorithm#signatureAlgorithmNotSupported/resultminor/il/signature#signatureAlgorithmNotSuitable</td></tr><tr><td>Bundesamt für Sicherheit in der Informationstechnik</td><td></td><td>21</td></tr></table>

<!-- page: 21 -->

<table><tr><td></td><td>ResultMessage</td><td>MAY contain more detailed information on the error that occurred if required.</td></tr><tr><td>Precondition</td><td colspan="2">The ConnectionHandle MAY address a linked card application or a signature service. In the first case, the respective DID and a corresponding authorisation for use of the key MUST be provided or be obtainable by implicitly initiated authentication steps with DIDAuthenticate (also refer to [TR-03112-4]).</td></tr><tr><td>Postcondition</td><td colspan="2">Signatures or time stamps are created for the transmitted documents in accordance with the transmitted child elements of dss:OptionalInputs and returned in dss:SignatureObject or dss:DocumentWithSignature elements.</td></tr><tr><td>Note</td><td colspan="2">The SignRequest function invokes the functions Sign, Hash and, if applicable (for reading the certificates to be included in the signatures) DataSetSelect and DSIRead (also refer to [ISO24727-3] and [TR-03112-4]) and, if required, the ShowViewer function (refer to Section 3.2.3).Note that the eCard-API-Framework MUST return a warning message (... {hash/signature}AlgorithmNotSuitable), if the applied algorithms do not fulfil the requirements for qualified electronic signatures as defined by the BSI (Federal Office for Information Security) and the Bundesnetzagentur (Federal Network Agency).</td></tr></table>

# 3.2.2 VerifyRequest

<table><tr><td>Name</td><td>VerifyRequest</td></tr><tr><td>Description</td><td>The VerifyRequest function is used to verify signed objects (signatures, time stamps, certificates, etc.). In some circumstances, a number of different verification operations must be performed. Depending on the transmitted dss:OptionalInputs or the configured default VerifyOptions (refer to [TR-03112-3]) the results of these individual verification steps MAY be returned.</td></tr></table>

<!-- page: 22 -->

![Figure](images/image_000017_2b1b375ea219feb2.png)

<!-- page: 23 -->

<table><tr><td></td><td>dss:InputDocuments</td><td>MAY contain the documents required for verification of the signatures or time stamps if the respective documents are not part of the signatures transmitted in dss:SignatureObject.This element MAY also contain XML-signatures according to [RFC3275] wrapped in a dss:Document-element with a child element dss:Base64XML- or dss:EscapedXML.In this case there MUST be a corresponding dss:SignaturePtr-element which indicates the presence of such an XML-signature. This option is necessary to avoid verification failures due to namespace rewriting (please refer to the note on page 39 of [DSS]).Details on the dss:InputDocuments-element can be found in Section 2.4 of [DSS].</td></tr></table>

<!-- page: 24 -->

<table><tr><td></td><td>dss:SignatureObject2</td><td>Contains the signed object which is to be verified. The following signed objects MUST be supported:XML-based signatures according to [RFC3275] (and possibly [XAdES]) indicated by a dss:SignaturePointer-element, which points to a ds:Signature-element wrapped in a dss:Base64XML- or dss:EscapedXML-element inside the dss:InputDocuments-element specified above,a time stamp according to [RFC3161] or [DSS] (Section 5.1.1) in a single dss:Timestamp-element,CMS-based signatures according to [RFC3369] (and possibly [TS101733]) in the dss:Base64Signature-element,Certificates (e.g. according to [RFC3280] or [RFC3281]) in a child-element CertificateValues (cf. [XAdES]) of the Other-element,OCSP-Responses according to [RFC2560] and CRLs according to [RFC3280] in a child-element RevocationValues (cf. [XAdES]) of the Other-element,an Evidence Record according to [RFC4998] or [RFC6283] in a child-element EvidenceRecord (see below) of the Other-element, which protects the content of all dss:Document-elements provided in the dss:InputDocuments-element above.</td></tr></table>

2 Note that unlike in the VerifyRequest specified in [DSS] the dss:SignatureObject-element MAY in case of non-detached signatures, certificates or OCSP-responses appear multiple times here such that it is possible to verify a batch of signed objects with a single request. For the verification of a detached signature, a time-stamp or an evidence record there MUST exactly be one dss:SignatureObject or an error (/resultminor/al/common#parameterError) is returned.

<!-- page: 25 -->

<table><tr><td></td><td>EvidenceRecordType</td></tr><tr><td>EvidenceRecordtype = ec:EvidenceRecordType</td><td>xmlEvidenceRecord@type = ers:EvidenceRecordTypeasn1EvidenceRecord@type = base64Binary</td></tr></table>

The EvidenceRecord-element MAY appear as child-element of the Other-element within dss:SignatureObject and contains an evidence record according to [RFC4998] and [RFC6283].

<table><tr><td>Name</td><td>Description</td></tr><tr><td>xmlEvidenceRecord</td><td>Is an evidence record according to [RFC6283].</td></tr><tr><td>asn1EvidenceRecord</td><td>Is an evidence record according to [RFC4998].</td></tr></table>

![Figure](images/image_000018_9d98ea924c682ac7.png)

The VerifyManifests-element MAY appear in dss:OptionalInputs and is defined in [DSS] (Section 4.5.1). The presence of this element instructs the eCard-API-Framework to validate manifests in an XML signature.

![Figure](images/image_000019_1803f65fad1d189e.png)

The UseVerificationTime-element MAY appear in dss:OptionalInputs and is defined in [DSS] (Section 4.5.2). The presence of this element instructs the eCard-API-Framework to use the specified time to verify the signature.

If this element is missing, the verification time is either determined from an existing time stamp or another trustworthy time after the creation date (so-called assumed creation time). If such information is missing, the current time MUST be taken as the verification time. In this case, however, the verification data must be supplemented with trustworthy time information (time stamp or statement of time) on which subsequent verification can be based, and which then provides the same verification result.

<!-- page: 26 -->

![Figure](images/image_000020_2bb0ba46450c349e.png)

The AdditionalKeyInfo-element MAY appear in dss:OptionalInputs and is defined in [DSS] (Section 4.5.4).

This element provides the eCard-API-Framework with additional data (such as certificates and CRLs) which it can use to validate the signature.

![Figure](images/image_000021_317bd3f84d9f45ec.png)

The ReturnUpdatedSignature-element MAY appear in dss:OptionalInputs and is defined in [DSS] (Section 4.5.8).

Using the optional Type-attribute in this element with the values defined in [AdES] (Section 7.1, Table 1) it is possible to update a basic XML- or CMS-based signature during verification such that the result is an advanced electronic signature according to [XAdES] or [TS101733].

![Figure](images/image_000022_34a56e46cf04efe5.png)

The VerifyUnderSignaturePolicy-element MAY appear in dss:OptionalInputs and is defined in [SigPol].

The eCard-API-Framework MUST fulfil the requirements for Conformance Level 1 defined in Section 3.1 of [SigPol] and SHOULD implement the additional requirements of Conformance Level 2.

<!-- page: 27 -->

<table><tr><td></td><td colspan="2"></td></tr><tr><td rowspan="2">Return</td><td colspan="2">The ReturnVerificationReport-element MAY appear in dss:OptionalInputs and is defined in [SigVer].The eCard-API-Framework MUST fulfil the requirements for Conformance Level 2 (“Comprehensive”) defined in [SigVer] and SHOULD implement the additional requirements of Conformance Level 3 (“Convenient”).</td></tr><tr><td colspan="2">Return of the VerifyRequest function</td></tr><tr><td rowspan="2"></td><td>Name</td><td>Description</td></tr><tr><td>dss:Result</td><td>Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr></table>

<!-- page: 28 -->

<table><tr><td rowspan="2"></td><td>dss:Optional Outputs</td><td>MAY contain optional output elements. Depending on the dss:OptionalInputs element (see page 23) the following optional output elements MAY appear:VerifyManifestResultsDocumentWithSignatureUpdatedSignatureVerifiedUnderSignaturePolicyVerificationReport</td></tr><tr><td colspan="2"></td></tr><tr><td colspan="3">The VerifyManifestResults-element appears in dss:OptionalOutputs if the VerifyManifest-element (see page 26) was provided in dss:OptionalInputs. Please refer to [DSS] Section 4.5.1 for more details.</td></tr><tr><td colspan="3"></td></tr><tr><td colspan="3">The DocumentWithSignature-element appears in dss:OptionalOutputs if the ReturnUpdatedSignature-element (see page 27) was provided in dss:OptionalInputs in case an enveloped signature was verified. Please refer to [DSS] Section 4.5.8 for more details.</td></tr><tr><td colspan="3"></td></tr><tr><td colspan="3">The UpdatedSignature-element appears in dss:OptionalOutputs if the ReturnUpdatedSignature-element (see page 27) was provided in dss:OptionalInputs in case an envelopes or detached signature was verified. Please refer to [DSS] Section 4.5.8 for more details.</td></tr></table>

<!-- page: 29 -->

<table><tr><td></td><td colspan="2">The VerifiedUnderSignaturePolicy-element appears in dss:OptionalOutputs if the VerifyUnderSignaturePolicy-element (see page 27) was provided in dss:OptionalInputs. Please refer to [SigPol] for more details.</td></tr><tr><td rowspan="2"></td><td colspan="2">The VerificationReportType</td></tr><tr><td colspan="2">The VerificationReport-element appears in dss:OptionalOutputs if the ReturnVerificationReport-element (see page 28) was provided in dss:OptionalInputs. Please refer to [SigVer] for more details.</td></tr><tr><td>Name</td><td colspan="2">Error codes</td></tr><tr><td>ResultMajor</td><td colspan="2">• /resultmajor#ok• /resultmajor#error• /resultmajor#warning</td></tr></table>

<!-- page: 30 -->

<table><tr><td></td><td>ResultMinor</td><td>/resultminor/al/common#noPermission/resultminor/al/common#internalError/resultminor/al/common#parameterError/resultminor/dp#communicationError/resultminor/il/signature#certificateNotFoundException/resultminor/il/signature#certificateFormatNotCorrect/resultminor/il/signature#invalidCertificateReference/resultminor/il/signature#certificateChainInterrupted/resultminor/il/signature#resolutionOfObjectReferenceImpossible/resultminor/il/signature#transformationAlgorithmNotSupported/resultminor/il/signature#unknownViewer/resultminor/il/signature#certificatePathNotValidated/resultminor/il/signature#certificateStatusNotChecked/resultminor/il/signature#signatureManifestNotCheckedWarning/resultminor/il/signature#suitabilityOfAlgorithmsNotChecked/resultminor/il/signature#detachedSignatureWithoutEContent/resultminor/il/signature#improperRevocationInformation/resultminor/il/signature#SignatureManifestNotCorrect/resultminor/il/algorithm#hashAlgorithmNotSupported/resultminor/il/algorithm#signatureAlgorithmNotSupported/resultminor/il/signature#signatureAlgorithmNotSuitable/resultminor/il/signature#hashAlgorithmNotSuitable/resultminor/il/signature#wrongMessageDigest/resultminor/sal#invalidSignature</td></tr></table>

<!-- page: 31 -->

<table><tr><td></td><td>ResultMessage</td><td>MAY contain more detailed information on the occurred error if required.</td></tr><tr><td>Precondition</td><td colspan="2"></td></tr><tr><td>Postcondition</td><td colspan="2">The signed objects transmitted in VerifyRequest are verified in accordance to the provided dss:OptionalInputs-element.</td></tr><tr><td>Note</td><td colspan="2">Note that the eCard-API-Framework MUST return a warning message (... {hash/signature}AlgorithmNotSuitable), if the algorithms used in the signature do not fulfil the requirements for qualified electronic signatures as defined by the BSI (Federal Office for Information Security) and the Bundesnetzagentur (Federal Network Agency).</td></tr></table>

# 3.2.3 ShowViewer

<table><tr><td>Name</td><td colspan="2">ShowViewer</td></tr><tr><td>Description</td><td colspan="2">With the ShowViewer function, documents (refer to [DSS], Section 2.4.2), signed objects (refer to dss:SignatureObject on page 25) or corresponding verification results in form of a VerificationReport element according to [SigVer] MAY be displayed in a trustworthy manner. This functionality MAY, for example, be used in SignRequest (for displaying the signed data) or in the VerifyRequest function (for displaying signed objects and verification results).</td></tr><tr><td rowspan="2">Invocation parameters</td><td colspan="2"></td></tr><tr><td colspan="2">Invocation of the ShowViewer function.</td></tr><tr><td></td><td>Name</td><td>Description</td></tr></table>

<!-- page: 32 -->

<table><tr><td>ChannelHandle</td><td>Optional parameter with which a remote system can be addressed (also refer to CardApplicationPath in [TR-03112-4]). If the local system is to be addressed, the parameter is omitted.</td></tr><tr><td>TrustedViewerId</td><td>Contains the unique ID of the trusted viewer used for display purposes. If this element is missing, the configured default viewer is used (also refer to [TR-03112-3]).</td></tr><tr><td>Document</td><td>The Document element, which MAY occur several times, contains a document for display (for details refer to [DSS], Section 2.4.2). If this is permitted by the applicable security policy, equivalent documents MAY be shown in an overview list (also refer to [gemKon]) or only a certain random sample of the transmitted documents can be fully displayed.</td></tr><tr><td>StyleSheetContent</td><td>An XSL stylesheet MAY be transmitted in this element which MAY be used to display XML documents. If the transmitted stylesheet is not suitable for displaying the transmitted documents, a corresponding error message /resultminor/il/viewer#unsuiteableStylesheetForDocument is returned.</td></tr><tr><td>ViewerMessage</td><td>MAY contain additional, short messages which the trusted viewer displays in addition to the used data (see below for details). If a transmitted message is too long to be displayed by the viewer (e.g. at the top of the window), this produces the error message /resultminor/il/viewer#viewerMessageTooLong. If this element is missing, corresponding standard messages are used by the trusted viewer.</td></tr><tr><td>Timeout</td><td>States whether the display on the viewer should be switched off automatically after a specific time (in seconds) in the event of no user interaction. If this element is missing, the display SHOULD be cancelled after 30 seconds.</td></tr><tr><td colspan="2"></td></tr></table>

<!-- page: 33 -->

<table><tr><td></td><td>BodyMessage</td><td colspan="2">MAY contain a text which is displayed in the body of a window.</td></tr><tr><td rowspan="9">Return</td><td colspan="3"></td></tr><tr><td colspan="3">Return of the ShowViewer function.</td></tr><tr><td>Name</td><td colspan="2">Description</td></tr><tr><td>dss:Result</td><td colspan="2">Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr><tr><td colspan="3">Status information and errors with ShowViewerResponse (also refer to [TR-03112-1] Sections 4.1 and 4.2).</td></tr><tr><td>Name</td><td colspan="2">Error code</td></tr><tr><td>ResultMajor</td><td colspan="2">• /resultmajor#ok• /resultmajor#error• /resultmajor#warning</td></tr><tr><td>ResultMinor</td><td colspan="2">• /resultminor/al/common#noPermission• /resultminor/al/common#internalError• /resultminor/al/common#parameterError• /resultminor/dp#unknownChannelHandle• /resultminor/dp#communicationError• /resultminor/dp#trustedChannelEstablishmentFailed• /resultminor/dp#unknownProtocol• /resultminor/dp#unknownWebserviceBinding• /resultminor/il/viewer#timeout• /resultminor/il/viewer#cancelationByUser• /resultminor/il/signature#unknownViewer• /resultminor/il/viewer#unsuiteableSylesheetForDocument• /resultminor/il/viewer#viewerMessageTooLong</td></tr><tr><td>ResultMessage</td><td colspan="2">MAY contain more detailed information on the error that occurred if required.</td></tr><tr><td>Precondition</td><td colspan="3"></td></tr><tr><td>Postcondition</td><td colspan="3"></td></tr><tr><td>Note</td><td colspan="3">For security reasons this function SHOULD NOT be made available to the Client application, but only be invoked in a precisely defined context within the functions SignRequest and VerifyRequest.</td></tr></table>

<!-- page: 34 -->

<table><tr><td></td><td>Note that the user interface of the eCard-API-Framework in the ShowViewer-function MUST provide an appropriate warning message to the user, if the algorithms related to a qualified electronic signature do not fulfil the requirements defined by the BSI (Federal Office for Information Security) and the Bundesnetzagentur (Federal Network Agency).</td></tr></table>

# 3.3 Encryption functions

## 3.3.1 EncryptRequest

<table><tr><td>Name</td><td colspan="2">EncryptRequest</td></tr><tr><td>Description</td><td colspan="2">Transmitted documents are encrypted with the EncryptDocument function.</td></tr><tr><td rowspan="4">Invocation parameters</td><td colspan="2">RequestBaseType</td></tr><tr><td>EncryptRequest type = dss:RequestBaseType</td><td>dss:OptionalInputs type = dss:AnyType0..1dss:InputDocuments type = &lt;anonymous&gt;0..1</td></tr><tr><td colspan="2">Invocation of the EncryptRequest function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td rowspan="2"></td><td>dss:OptionalInputs</td><td>MAY contain any or all of the following elements, for which detailed information is provided below:ConnectionHandleEncryptionKeyContentEncryptionMethodEncryptionContent</td></tr><tr><td>dss:InputDocuments</td><td>Contains a series of dss:Document elements, which are to be (partly) encrypted (refer to [DSS], Section 2.4.2).</td></tr></table>

<!-- page: 35 -->

![Figure](images/image_000023_ed94b4cb433759e1.png)

The ConnectionHandle-element MAY appear in dss:OptionalInputs. It contains a handle with which the connection to a card application is addressed. If the encryption is not performed by a smart card this element is to be omitted. The ConnectionHandleType is defined and explained in [TR-03112-4].

![Figure](images/image_000024_196fbbd1c78aead1.png)

For each pair of document and recipient the EncryptionKey-element (refer to [SigEnc]) is included in dss:OptionalInputs.

<table><tr><td>Name</td><td>Description</td></tr></table>

<!-- page: 36 -->

<table><tr><td rowspan="3"></td><td>ds:KeyInfo</td><td>Specifies the key of the recipient. Refer to [RFC3275] for details concerning the structure of this element. Among the various possibilities at least the following two options MUST be supported:ds:KeyValue contains a symmetric key, which serves as content encryption key used for ciphering the data and MUST be suitable for the applied ContentEncryptionMethod (see below).ds:X509Data/ds:X509Certificate contains an X.509-certificate, which is used for encrypting the content encryption key, which is either provided in the ds:KeyValue-element mentioned above or generated at random.</td></tr><tr><td>Other</td><td>Specifies the key of the recipient using some other means. This document specifies two possibilities:In order to address a Differential Identity (DID) in a connected card application (cf. [ISO24727-3] and [TR-03112-4]) specified by the ConnectionHandle-element above the following two elements appear as child-element of Other:DIDName - Contains the name of the DID which is to be used for generating the signature.DIDScope - MAY be used to resolve any ambiguity between local and global DIDs with the same name.In order to address a certificate stored on a connected card application the CertificateRef-element appears as child-element of Other. Please refer to [TR-03112-7] for details with respect to the CertificateRef-element.</td></tr><tr><td>KeyEncryptionMethod</td><td>This element is optional and MAY be used to specify how the content encryption key is to be enciphered.</td></tr></table>

<!-- page: 37 -->

![Figure](images/image_000025_b9bbcefff58fe1cb.png)

The element ContentEncryptionMethod MAY be included in dss:OptionalInputs to specify which content encryption algorithm is to be used in this request. If the element is missing, the configured DefaultContentEncryptionMethod is used (see [TR-03112-3]). Please refer to [XMLEnc] for details of the EncryptionMethodType.

![Figure](images/image_000026_34b30753bc339c5c.png)

The element EncryptionContent MAY be used to specify details of the encryption process. Using the EncryptionSyntax-Attribute it is possible to specify whether a given (XML-) document is to be encrypted with [XMLEnc] or [RFC3369] for example. Please refer to [SigEnc] for more details.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>DetachEncryptedKeys</td><td>MAY be used to specify where the encrypted keys shall be inserted into an encrypted XML-document.If this element is missing, the xenc:EncryptedKey elements will be added directly to xenc:EncryptedData (under ds:KeyInfo).If a document is to be encrypted with CMS [RFC3369] for example, this element is ignored.</td></tr></table>

<!-- page: 38 -->

<table><tr><td rowspan="3"></td><td>xenc:Encryption Properties</td><td>MAY be used to provide more information on the generation of the xenc:EncryptedData or xenc:EncryptedKey-elements. Please refer to [XMLEnc] Section 3.7 for details.</td></tr><tr><td>EncryptAndReplace Data</td><td>States which parts of a transmitted XML document should be encrypted. Details on the dss:SelectorType can be found in [SigEnc].If a document is to be encrypted with CMS [RFC3369] for example, this element is ignored.</td></tr><tr><td>InsertEncryptedData</td><td>References an input content to be encrypted and specifies where to insert the resulting xenc:EncryptedData within the dss:EncryptedDocument, which is to be returned. Details on the dss:InsertEncryptedDataType can be found in [SigEnc].If a document is to be encrypted with CMS [RFC3369] for example, this element is ignored.</td></tr><tr><td rowspan="4">Return</td><td colspan="2"></td></tr><tr><td colspan="2">The EncryptResponse element is the return of the function EncryptRequest.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>dss:Result</td><td>Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr><tr><td></td><td>dss:OptionalOutputs</td><td>The optional elementdss:OptionalOutputs contains the results of the encryption process in form of EncryptedDocument-elements.</td></tr></table>

<!-- page: 39 -->

![Figure](images/image_000027_b5c94d432ec163bc.png)

![Figure](images/image_000028_07608f585025f310.png)

For each encrypted document an EncryptedDocument-element is returned in dss:OptionalOutputs. The EncryptedDocumentType is an extension of the dss:DocumentType (refer to [DSS], Section 2.4.2) by the two optional elements EncryptedKeyParentSelector and EncryptedDataSelector explained below. The chosen alternative for the document-format (InlineXML, Base64XML etc.) MUST be identical to the alternative provided in dss:InputDocuments (refer to page 35).

<table><tr><td>Name</td><td>Description</td></tr><tr><td>EncryptedKeyParent Selector</td><td>This optional element MAY be used to provide an XPath expression which points to the parent of the encrypted content keys (xenc:EncryptedKey-elements)..</td></tr><tr><td>EncryptedData Selector</td><td>This optional element MAY be used to provide XPath expressions which point to the encrypted data (xenc:EncryptedData) elements.</td></tr></table>

<!-- page: 40 -->

<table><tr><td rowspan="3"></td><td colspan="2">Status information and errors with EncryptResponse (also refer to [TR-03112-1] Sections 4.1 and 4.2).</td></tr><tr><td>Name</td><td>Error codes</td></tr><tr><td>ResultMajor</td><td>• /resultmajor#ok• /resultmajor#error• /resultmajor#warning</td></tr></table>

<!-- page: 41 -->

<table><tr><td></td><td>ResultMinor</td><td>· /resultminor/al/common#noPermission· /resultminor/al/common#internalError· /resultminor/al/common#parameterError· /resultminor/dp#unknownChannelHandle· /resultminor/dp#communicationError· /resultminor/dp#trustedChannelEstablishmentFailed· /resultminor/dp#unknownProtocol· /resultminor/dp#unknownWebserviceBinding· /resultminor/sal#unknownDataSetName· /resultminor/sal#unknownDSIName· /resultminor/il/signature#certificateNotFoundException· /resultminor/il/signature#certificateFormatNotCorrect· /resultminor/il/signature#invalidCertificateReference· /resultminor/il/signature#certificateChainInterrupted· /resultminor/il/service#ocspResponderUnreachable· /resultminor/il/service#directoryServiceUnreachable· /resultminor/il/signature#certificatePathNotValidated· /resultminor/il/signature#certificateStatusNotChecked· /resultminor/sal#digitalSignatureNotCorrect· /resultminor/il/signature#signatureAlgorithmNotSuitable· /resultminor/il/signature#invalidCertificatePath· /resultminor/il/signature#certificateRevoked· /resultminor/il/signature#referenceTimeNotWithinCertificateValidityPeriod· /resultminor/il/encryption#encryptionOfCertainNodesOnlyForXMLDocuments· /resultminor/il/encryption#encryptionFormatNotSupported· /resultminor/il/encryption#invalidCertificate· /resultminor/il/key#KeyGenerationNotPossible· /resultminor/il/key#encryptionAlgorithmNotSupported</td></tr><tr><td>42</td><td></td><td>Bundesamt für Sicherheit in der Informationstechnik</td></tr></table>

<!-- page: 42 -->

<table><tr><td></td><td>ResultMessage</td><td>MAY contain more detailed information on the error that occurred if required.</td></tr><tr><td>Precondition</td><td colspan="2">If the encryption is to be performed for or with a connected card, a corresponding, valid ConnectionHandle MUST exist.</td></tr><tr><td>Postcondition</td><td colspan="2">The encrypted documents are returned in form of EncryptedDocument elements.</td></tr><tr><td>Note</td><td colspan="2">This function MAY use the [ISO24727-3] functions Encipher, DIDGet, DataSetSelect, DSIRead and, for generation of message keys, GetRandom (also refer to [TR-03112-4]).Also refer to the EncryptDocument function in [gemKon].</td></tr></table>

# 3.3.2 DecryptRequest

<table><tr><td>Name</td><td colspan="2">DecryptRequest</td></tr><tr><td>Description</td><td colspan="2">Encrypted documents are decrypted with the DecryptDocument function.</td></tr><tr><td rowspan="4">Invocation parameters</td><td colspan="2">DecryptRequestType</td></tr><tr><td>DecryptRequest type = dsse:DecryptRequestType</td><td></td></tr><tr><td colspan="2">Invocation of the DecryptRequest function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td rowspan="2"></td><td>dss:OptionalInputs</td><td>MAY contain any or all of the following elements, for which detailed information is provided below:ConnectionHandleKeySelectorIf these elements are missing, the eCard-API-Framework MUST try to determine suitable keys in the connected card applications for decrypting the data. If this fails, a corresponding error /resultminor/sal#decryptionNotPossible is returned.</td></tr><tr><td>dss:InputDocuments</td><td>Contains a sequence of dss:Document elements, which are to be decrypted (refer to [DSS], Section 2.4.2).</td></tr></table>

<!-- page: 43 -->

![Figure](images/image_000029_6ea48908509757f2.png)

The ConnectionHandle-element MAY appear in dss:OptionalInputs. It contains a handle with which the connection to a card application is addressed. The ConnectionHandleType is defined and explained in [TR-03112-4].

![Figure](images/image_000030_d6c38f596c66cb07.png)

The KeySelector-element MAY appear in dss:OptionalInputs and addresses the key used for decrypting. If it is up to the eCard-API-Framework to choose an appropriate key this element MAY be omitted. The KeySelector-element is defined and explained in [DSS] (Section 3.5.4).

In order to address a Differential Identity (DID) in a connected card application (cf. [ISO24727-3] and [TR-03112-4]) specified by the ConnectionHandle-element above the following two elements appear as child-element of Other:

- DIDName - Contains the name of the DID which is to be used for decryption.

- DIDScope - MAY be used to resolve any ambiguity between local and global DIDs with the same name.

<!-- page: 44 -->

<table><tr><td rowspan="12">Return</td><td colspan="2"></td></tr><tr><td colspan="2">Return of the DecryptResponse function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>dss:Result</td><td>Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr><tr><td>dss:OptionalOutputs</td><td>The element dss:OptionalOutputs contains the decrypted documents in form of dss:Document-elements (refer to [DSS], Section 2.4.2).</td></tr><tr><td colspan="2">Status information and errors with DecryptResponse (also refer to [TR-03112-1] Sections 4.1 and 4.2).</td></tr><tr><td>Name</td><td>Error code</td></tr><tr><td>ResultMajor</td><td>/resultmajor#ok/resultmajor#error</td></tr><tr><td>ResultMinor</td><td>/resultminor/al/common#noPermission/resultminor/al/common#internalError/resultminor/al/common#parameterError/resultminor/dp#unknownChannelHandle/resultminor/dp#communicationError/resultminor/dp#trustedChannelEstablishmentFailed/resultminor/dp#unknownProtocol/resultminor/dp#unknownWebserviceBinding/resultminor/sal#namedEntityNotFound/resultminor/il/encryption#encryptionFormatNotSupported/resultminor/sal#decryptionNotPossible/resultminor/sal#securityConditionsNotSatisfied/resultminor/ifdl/terminal#noCard</td></tr><tr><td>ResultMessage</td><td>MAY contain more detailed information on the occurred error if required.</td></tr><tr><td>Precondition</td><td colspan="2">Suitable keys MUST be available to the eCard-API-Framework for decryption of</td></tr></table>

<!-- page: 45 -->

<table><tr><td></td><td>the documents as differential identity on a connected card application.</td></tr><tr><td>Postcondition</td><td>The decrypted documents are returned.</td></tr><tr><td>Note</td><td>This function uses the [ISO24727-3] function Decipher (also refer to [TR-03112-4]).Also refer to the DecryptDocument function in [gemKon].</td></tr></table>

<!-- page: 46 -->

References

<table><tr><td>[SigEnc]</td><td>A-SIT: C. Orthacker: Proposal for an Encryption Profile for OASIS DSS (including schema)</td></tr><tr><td>[PDF]</td><td>Adobe: Portable Document Format Reference Manual</td></tr><tr><td>[TR-03112-1]</td><td>BSI: TR-03112-1: eCard-API-Framework – Part 1: Overview and Generic Mechanisms</td></tr><tr><td>[TR-03112-2]</td><td>BSI: TR-03112-2: eCard-API-Framework – Part 2: eCard-Interface</td></tr><tr><td>[TR-03112-3]</td><td>BSI: TR-03112-3: eCard-API-Framework – Part 3: Management-Interface</td></tr><tr><td>[TR-03112-4]</td><td>BSI: TR-03112-4: eCard-API-Framework – Part 4: ISO24727-3-Interface</td></tr><tr><td>[TR-03112-5]</td><td>BSI: TR-03112-5: eCard-API Framework – Part 5: Suppor- Interface</td></tr><tr><td>[TR-03112-6]</td><td>BSI: TR-03112-6: eCard-API-Framework – Part 6: IFD-Interface</td></tr><tr><td>[TR-03112-7]</td><td>BSI: TR-03112-7: eCard-API-Framework – Part 7: Protocols</td></tr><tr><td>[TR-03114]</td><td>BSI: TR-03114: Stapelsignatur mit dem Heilberufsausweis</td></tr><tr><td>[TS101733]</td><td>ETSI: TS 101 733: Electronic Signature Formats, Electronic Signatures and Infrastructures (ESI) – Technical Specification</td></tr><tr><td>[gemKon]</td><td>gematik: Connector specification</td></tr><tr><td>[RFC2119]</td><td>IETF: RFC 2119: S. Bradner: Key words for use in RFCs to Indicate Requirement Levels</td></tr><tr><td>[RFC2560]</td><td>IETF: RFC 2560: M. Myers, R. Ankney, A. Malpani, S. Galperin, C. Adams: X.509 Internet Public Key Infrastructure - Online Certificate Status Protocol – OCSP</td></tr><tr><td>[RFC3161]</td><td>IETF: RFC 3161: C. Adams, P. Cain, D. Pinkas, R. Zuccherato: Internet X.509 Public Key Infrastructure Time-Stamp Protocol (TSP)</td></tr><tr><td>[RFC3275]</td><td>IETF: RFC 3275: D. Eastlage, J. Reagle, D. Solo: (Extensible Markup Language) XMLSignature Syntax and Processing</td></tr><tr><td>[RFC3280]</td><td>IETF: RFC 3280: R. Housley, W. Polk, W. Ford, D. Solo: Internet X.509 Public Key Infrastructure, Certificate and Certificate Revocation List (CRL) Profile</td></tr><tr><td>[RFC3281]</td><td>IETF: RFC 3281: S. Farrell, R. Housley: An Internet Attribute Certificate Profile for Authorization</td></tr><tr><td>[RFC3369]</td><td>IETF: RFC 3369: R. Housley: Cryptographic Message Syntax (CMS)</td></tr><tr><td>[RFC4998]</td><td>IETF: RFC 4998: T. Gondrom, R. Brandner, U. Pordesch: Evidence Record Syntax (ERS)</td></tr><tr><td>[RFC6283]</td><td>IETF: RFC 6283: A. Jerman Blazic, S. Saljic, T. Gondrom: Extensible Markup Language Evidence Record Syntax</td></tr><tr><td>[ISO24727-3]</td><td>ISO: ISO/IEC 24727-3: Identification Cards — Integrated Circuit Cards Programming Interfaces — Part 3: Application Interface</td></tr><tr><td>[AdES]</td><td>OASIS: Advanced Electronic Signature Profiles of the OASIS Digital Signature Service Version 1.0</td></tr><tr><td>[DSS]</td><td>OASIS: Digital Signature Service Core Protocols, Elements, and Bindings</td></tr><tr><td>[SigGer]</td><td>OASIS: German Signature Law Profile of the OASIS Digital Signature Service</td></tr><tr><td>[SigVer]</td><td>OASIS: Profile for comprehensive multi-signature verification reports for OASIS Digital Signature Services</td></tr></table>

<!-- page: 47 -->

[SigPol] OASIS: Signature Policy Profile of the OASIS Digital Signature Services

[XAdES] W3C: W3C Note: XML Advanced Electronic Signatures (XAdES)

[XMLEnc] W3C: W3C Recommendation: XML Encryption Syntax and Processing
