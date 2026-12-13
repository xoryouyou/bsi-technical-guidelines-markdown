---
source: "tr/TR-03112-api_teil6.pdf"
doc: "TR-03112-api_teil6"
pages: 52
sha256: "3a11e1ea59d28a683df7efa5e025d59a1e67bda1dd6c2ac51a561054728054f1"
converter: "baidu/Unlimited-OCR-2 (transformers 4.57.1, revision 5632329a32e1)"
figures: 13
converted: 2026-12-06
---

## Inhaltsverzeichnis

- [1.1 Key Words](#1-1-key-words)
- [2.1 Objective](#2-1-objective)
- [2.2 Functions](#2-2-functions)
- [3.1 Card terminal functions](#3-1-card-terminal-functions)
- [3.2.1 Connect](#3-2-1-connect)
- [3.3.1 VerifyUser](#3-3-1-verifyuser)
- [3.4.1 SignalEvent](#3-4-1-signalevent)

<!-- page: 0 -->

Technical Guideline TR-03112-6

eCard-API-Framework – IFD-Interface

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

2 Overview of the IFD-Interface....6

2.1 Objective....6

2.2 Functions....6

2.2.1 Card terminal functions....6

2.2.2 Card functions....7

2.2.3 User interaction functions....7

2.2.4 IFD callback interface for card terminal events....7

3 Specification of the IFD-Interface....8

3.1 Card terminal functions....8

3.1.1 EstablishContext....8

3.1.2 ReleaseContext....9

3.1.3 ListIFDs....11

3.1.4 GetIFDCapabilities....12

3.1.5 GetStatus....17

3.1.6 Wait....20

3.1.7 Cancel....23

3.1.8 ControlIFD....25

3.2 Card functions....26

3.2.1 Connect....26

3.2.2 Disconnect....28

3.2.3 BeginTransaction....30

3.2.4 EndTransaction....32

3.2.5 Transmit....33

3.3 User interaction functions....35

3.3.1 VerifyUser....35

3.3.2 ModifyVerificationData....42

3.3.3 Output....47

3.4 IFD-Callback-Interface for card terminal events....50

3.4.1 SignalEvent....50

# Table of Figures

Figure 1: Internal architecture of the IFD-Layer (informative)....52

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

# 2 Overview of the IFD-Interface

## 2.1 Objective

The IFD-Interface generalises the specific card terminal types and various interfaces and communicates with the smart card. For the user it is not relevant whether the card is addressed by PC/SC, CT-API, in a SICCT card terminal or via a proprietary interface, or whether it has contacts or is contactless.

## 2.2 Functions

The IFD-Interface provides the following function groups:

• Card terminal functions

- Card functions

• User interaction functions

In addition, there is an IFD-Callback-Interface for card terminal events and additional functions for the management of card terminals which are specified in the management interface [TR-03112-3]:

- With the RegisterIFD function it is possible to add a card terminal with all configuration information.

• The UnregisterIFD function deletes a card terminal.

### 2.2.1 Card terminal functions

- The EstablishContext function opens a session with the Terminal-Layer and returns a ContextHandle which is used to address this session during subsequent function invocations.

- The ReleaseContext terminates a session with the Terminal-Layer which had been addressed by a ContextHandle.

- With the ListIFDs function a list of available card terminals is returned to the calling layer.

- The GetIFDCapabilities function returns information on a specific card terminal and its functional units to the calling layer.

- The GetStatus function determines the current status of the card terminal.

- With the Wait function the invoking layer can be informed about card terminal events by the return of the wait function or by means of the SignalEvent callback function.

- The Cancel function terminates waiting for card terminal events or attempts to terminate processing of the last command sent via the current handle to a specific card terminal. In this case the success of the operation depends on the type of command and the time at which Cancel was invoked.

- The ControlIFD function sends a (proprietary) command to the card terminal. This serves to permit access to proprietary and application-specific functions for which there is no separate command in the IFD-Interface without changing the interface.

<!-- page: 6 -->

# 2.2.2 Card functions

- The Connect function activates a card captured by the IFD and returns a SlotHandle with which the card can be addressed in the future.

- The Disconnect function invalidates a SlotHandle and optionally performs an additional action (e.g. eCard ejection, if the IFD features the corresponding mechanical functionality).

- The BeginTransaction function starts a transaction within the framework of which several commands can be sent to the eCard. If an error occurs, the transaction is terminated and any modifications are reset.

- The EndTransaction function terminates an existing transaction.

- The Transmit function sends APDUs to an eCard addressed via a SlotHandle.

# 2.2.3 User interaction functions

- The VerifyUser function verifies the user by means of a PIN or a biometric characteristic.

- The ModifyVerificationData modifies the identification data (PIN or biometric characteristic).

- The Output function may be used to control the output units of a card terminal.

# 2.2.4 IFD callback interface for card terminal events

- With the SignalEvent function, layers above the Terminal-Layer can be informed of card terminal events. For this purpose the SignalEvent function must be offered as a webservice by these layers.

<!-- page: 7 -->

# 3 Specification of the IFD-Interface

## 3.1 Card terminal functions

### 3.1.1 EstablishContext

<table><tr><td>Name</td><td colspan="2">EstablishContext</td></tr><tr><td>Description</td><td colspan="2">The EstablishContext function opens a session with the Terminal-Layer and returns a ContextHandle which is used to address this session in further function invocations.</td></tr><tr><td rowspan="3">Invocation parameters</td><td colspan="2"></td></tr><tr><td>Invocation of the EstablishContext function.</td><td></td></tr><tr><td>Name</td><td>Description</td></tr><tr><td></td><td>ChannelHandle</td><td>Optional parameter with which a remote system can be addressed (also refer to CardApplicationPath in [TR-03112-4]). If the local system is to be addressed, this parameter MAY be omitted.</td></tr><tr><td rowspan="5">Return</td><td colspan="2"></td></tr><tr><td>Return of the EstablishContext function.</td><td></td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>dss:Result</td><td>Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr><tr><td>ContextHandle</td><td>The session with the Terminal-Layer is addressed via the returned ContextHandle.</td></tr></table>

<!-- page: 8 -->

<table><tr><td></td><td colspan="2"></td></tr><tr><td colspan="3">Status information and errors in EstablishContext</td></tr><tr><td>Name</td><td colspan="2">Error codes</td></tr><tr><td>ResultMajor</td><td colspan="2">• /resultmajor#ok• /resultmajor#error</td></tr><tr><td>ResultMinor</td><td colspan="2">• /resultminor/ifdl/common#timeoutError• /resultminor/ifdl/common#unknownSessionIdentifier• /resultminor/dp#invalidChannelHandle• /resultminor/al/common#unknownError</td></tr><tr><td>ResultMessage</td><td colspan="2">MAY contain more detailed information on the error which occurred if required.</td></tr><tr><td>Preconditions</td><td colspan="2"></td></tr><tr><td>Postconditions</td><td colspan="2">A context is established with the IFD-Layer via which commands are sent to card terminals and connections to cards can be established.</td></tr><tr><td>Notes</td><td colspan="2">A PC/SC handler in the IFD-Layer (also refer to Annex A) MAY implement this function with the EstablishContext function in the PC/SC resource manager (also refer to [PC/SC], Part 5, Section 3.2.1.2).</td></tr></table>

# 3.1.2 ReleaseContext

<table><tr><td>Name</td><td colspan="2">ReleaseContext</td></tr><tr><td>Description</td><td colspan="2">The ReleaseContext function terminates a session with the Terminal-Layer.</td></tr><tr><td rowspan="2">Invocation parameters</td><td colspan="2"></td></tr><tr><td>Invocation of the ReleaseContext function.</td><td></td></tr><tr><td>Name</td><td colspan="2">Description</td></tr></table>

<!-- page: 9 -->

<table><tr><td></td><td>ContextHandle</td><td>Handle with which the session with the Terminal-Layer can be addressed.</td></tr><tr><td rowspan="6">Return</td><td colspan="2"></td></tr><tr><td colspan="2">Return of the ReleaseContext function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>dss:Result</td><td>Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr><tr><td colspan="2"></td></tr><tr><td colspan="2">Status information and errors in ReleaseContext</td></tr><tr><td>Name</td><td colspan="2">Error codes</td></tr><tr><td>ResultMajor</td><td colspan="2">• /resultmajor#ok• /resultmajor#error</td></tr><tr><td>ResultMinor</td><td colspan="2">• /resultminor/ifdl/common#timeoutError• /resultminor/dp#invalidChannelHandle• /resultminor/al/common#unknownError</td></tr><tr><td>ResultMessage</td><td colspan="2">MAY contain more detailed information on the error which occurred if required.</td></tr><tr><td>Preconditions</td><td colspan="2">A context was established with EstablishContext.</td></tr><tr><td>Postconditions</td><td colspan="2">The ContextHandle loses its validity.</td></tr><tr><td>Notes</td><td colspan="2">A PC/SC handler in the IFD-Layer (also refer to Annex A) MAY implement this function with the ReleaseContext function in the PC/SC resource manager (also refer to [PC/SC], Part 5, Section 3.2.1.2).</td></tr></table>

<!-- page: 10 -->

# 3.1.3 ListIFDs

<table><tr><td>Name</td><td colspan="2">ListIFDs</td></tr><tr><td>Description</td><td colspan="2">Returns the list of the card terminals assigned to the eCard-API-Framework, which at least contains the currently connected IFDs.</td></tr><tr><td rowspan="4">Invocation parameters</td><td colspan="2"></td></tr><tr><td>ListIFDs@type =</td><td></td></tr><tr><td colspan="2">Invocation of the ListIFDs function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>ContextHandle</td><td colspan="2">Handle with which the session with the Terminal-Layer can be addressed.</td></tr><tr><td rowspan="8">Return</td><td colspan="2"></td></tr><tr><td colspan="2">Return of the ListIFDs function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>dss:Result</td><td>Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr><tr><td>IFDName</td><td>Unique name of the card terminal.</td></tr><tr><td colspan="2"></td></tr><tr><td colspan="2">Status information and errors in ListIFDs</td></tr><tr><td>Name</td><td>Error codes</td></tr></table>

<!-- page: 11 -->

<table><tr><td rowspan="3"></td><td>ResultMajor</td><td>/resultmajor#ok/resultmajor#error</td></tr><tr><td>ResultMinor</td><td>/resultminor/ifdl/common#timeoutError/resultminor/dp#invalidChannelHandle/resultminor/al/common#unknownError</td></tr><tr><td>ResultMessage</td><td>MAY contain more detailed information on the error which occurred if required.</td></tr><tr><td>Preconditions</td><td colspan="2">The potentially available card terminals were assigned to the eCard-API-Framework in an administrative operation (also refer to [TR-03112-3]).A context was established with EstablishContext.</td></tr><tr><td>Postconditions</td><td colspan="2">The status of the card terminals remains unchanged.</td></tr><tr><td>Notes</td><td colspan="2">A PC/SC handler in the IFD-Layer (also refer to Annex A) MAY implement this function with the ListReaders function in the PC/SC resource manager (also refer to [PC/SC], Part 5, Section 3.2.3.2).Also refer to GetCardTerminals in [TR-03112-2].</td></tr></table>

# 3.1.4 GetIFDCapabilities

<table><tr><td>Name</td><td colspan="2">GetIFDCapabilities</td></tr><tr><td>Description</td><td colspan="2">Returns information on the capabilities of a specific card terminal and its functional units.</td></tr><tr><td rowspan="5">Invocation parameters</td><td colspan="2"></td></tr><tr><td colspan="2">Invocation of the GetIFDCapabilities function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>ContextHandle</td><td>Handle with which the session with the Terminal-Layer is addressed.</td></tr><tr><td>IFDName</td><td>Unique name of the card terminal.</td></tr></table>

<!-- page: 12 -->

# Return

![Figure](images/image_000000_6ef5fe8ddacacfad.png)

![Figure](images/image_000001_e02f5d7488036195.png)

![Figure](images/image_000002_2490a0d9d9f1b9ba.png)

![Figure](images/image_000003_67d35a7db098402c.png)

Return of the GetIFDCapabilities function.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>dss:Result</td><td>Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr><tr><td>IFDCapabilities</td><td>Contains information on the capabilities of the terminal (see below for details).</td></tr></table>

The IFDCapabilities element contains information on the specified card terminal.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>SlotCapability</td><td>This element is of the SlotCapabilityType and is provided for each slot of the card terminal containing information on the slot. See below for details.</td></tr><tr><td>DisplayCapability</td><td>An entry of the DisplayCapabilityType describing the display capabilities of the terminal is provided for each display on the IFD.</td></tr></table>

<!-- page: 13 -->

<table><tr><td rowspan="7"></td><td>KeyPadCapability</td><td>Such an entry with the capabilities of the keypad exists for each card terminal keypad. The entry is of the KeyPadCapabilityType.</td></tr><tr><td>BioSensorCapability</td><td>Such an entry of the BioSensorCapabilityType with the capabilities of the sensor exists for each biometric sensor on the card terminal.</td></tr><tr><td>OpticalSignalUnit</td><td>Contains information on whether the card terminal has an optical signal unit (e.g. LED).</td></tr><tr><td>AcousticSignalUnit</td><td>Contains information on whether the card terminal has a unit for acoustic signals (e.g. beeping).</td></tr><tr><td colspan="2"></td></tr><tr><td colspan="2">SlotCapability is part of IFDCapabilities.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>Index</td><td colspan="2">Specifies the index of the slot in the range of 0 to the number of slots minus 1.</td></tr><tr><td>Protocol</td><td colspan="2">MAY be present multiple times and indicate the supported transport protocols (see Interface-element in [TR-03112-4]) or the supported DID-protocols (see [TR-03112-7]).Support of the IFD for PACE according to [TR-03119]/[PC/SC], Part 10 AMD1 is indicated by the URI urn:oid:0.4.0.127.0.7.2.2.4:xx, where xx is the decimal representation of the capabilities bitmap returned by GetReader-PACECapabilities as defined in [PC/SC], Part 10 AMD1.</td></tr></table>

<!-- page: 14 -->

![Figure](images/image_000004_57b7bab1550bca92.png)

The DisplayCapabilityType is part of IFDCapabilities.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>Index</td><td>The index of the display in the range of 0 to the number of displays minus 1.</td></tr><tr><td>Lines</td><td>Contains the number of visible lines of the display.</td></tr><tr><td>Columns</td><td>Specifies the number of visible columns of the display.</td></tr><tr><td>VirtualLines</td><td>If applicable, this optional parameter contains the number of lines which are supported by the display including scrolling.</td></tr><tr><td>VirtualColumns</td><td>If applicable, this optional parameter specifies how many columns of the display are supported with panning.</td></tr></table>

![Figure](images/image_000005_72f3163c828fff7a.png)

The KeyPadCapabilityType is part of IFDCapabilities.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>Index</td><td>Specifies the keypad index in the range of 0 to the number of keypads minus 1.</td></tr></table>

<!-- page: 15 -->

<table><tr><td rowspan="4"></td><td colspan="2">Keys</td><td>Contains the number of keys on the keypad.</td></tr><tr><td colspan="3"></td></tr><tr><td colspan="3">The BioSensorCapabilityType is part of IFDCapabilities.</td></tr><tr><td>Name</td><td colspan="2">Description</td></tr><tr><td></td><td>Index</td><td colspan="2">Specifies the biometric sensor index in the range of 0 to the number of biometric sensors minus 1.</td></tr><tr><td></td><td>BiometricType</td><td colspan="2">Describes the type of the biometric characteristic in accordance with Section 7.8 of [ISO19784-1].</td></tr><tr><td></td><td colspan="3"></td></tr><tr><td></td><td colspan="3">Status information and errors in GetIFDCapabilities</td></tr><tr><td></td><td>Name</td><td colspan="2">Error codes</td></tr><tr><td></td><td>ResultMajor</td><td colspan="2">• /resultmajor#ok• /resultmajor#error</td></tr><tr><td></td><td>ResultMinor</td><td colspan="2">• /resultminor/ifdl/common#timeoutError• /resultminor/dp#invalidChannelHandle• /resultminor/ifdl/terminal#unknownIFD• /resultminor/al/common#unknownError</td></tr><tr><td></td><td>ResultMessage</td><td colspan="2">MAY contain more detailed information on the error which occurred if required.</td></tr><tr><td>Preconditions</td><td colspan="3">A context was established with EstablishContext.</td></tr><tr><td>Postconditions</td><td colspan="3">The status of the card terminals remain unchanged.</td></tr><tr><td>Notes</td><td colspan="3">A PC/SC handler in the IFD-Layer (also refer to Annex A) MAY implement this function with the GetReaderCapabilities function in the PC/SC resource</td></tr></table>

<!-- page: 16 -->

<table><tr><td></td><td>manager (also refer to [PC/SC], Part 5, Section 3.2.5.2).</td></tr></table>

# 3.1.5 GetStatus

<table><tr><td>Name</td><td colspan="2">GetStatus</td></tr><tr><td>Description</td><td colspan="2">Determines the current status of one specific or all connected terminals.</td></tr><tr><td rowspan="4">Invocation parameters</td><td colspan="2"></td></tr><tr><td>Invocation of the GetStatus function.</td><td></td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>ContextHandle</td><td>Handle with which the session with the Terminal-Layer is addressed.</td></tr><tr><td></td><td>IFDName</td><td>MAY contain the unique name of the card terminal. If this element is missing, the status of all connected terminals is returned.</td></tr><tr><td rowspan="5">Return</td><td colspan="2"></td></tr><tr><td>GetStatusResponse @type = &lt;anonymous&gt;</td><td></td></tr><tr><td>Return of the GetStatus function.</td><td></td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>dss:Result</td><td>Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr><tr><td></td><td>IFDStatus</td><td>Contains information on the status of the respective terminal.</td></tr></table>

<!-- page: 17 -->

![Figure](images/image_000006_58eb5d5837134a12.png)

The IFDStatus element is part of GetStatusResponse and contains status information on the respective terminal.

<table><tr><td>Name</td><td>Description</td></tr><tr><td>IFDName</td><td>MAY contain the unique name of the card terminal. This element MUST be present, if more than one terminal is present.</td></tr><tr><td>Connected</td><td>Contains information on whether a connection is currently established to the terminal. If the terminal is directly connected to the host (e.g. via RS232, USB, etc.), the parameter MAY be omitted.</td></tr><tr><td>SlotStatus</td><td>Contains status information for a specific slot for smart cards with contacts. The structure of SlotStatusType is defined below.</td></tr><tr><td>ActiveAntenna</td><td>Contains information on whether an existing radio antenna is activated. If no radio antenna is available, this element is omitted.</td></tr><tr><td>DisplayStatus</td><td>Contains status information on the available displays. See below for details. If no display is available, this element is omitted.</td></tr></table>

<!-- page: 18 -->

<table><tr><td rowspan="6"></td><td>KeyPadStatus</td><td>Contains information on whether the existing keypads are currently available for an invoker. See below for details. If no keypad is available, this element is omitted.</td></tr><tr><td>BioSensorStatus</td><td>Contains information on the availability of the biometric sensors. See below for details. If no biometric sensors are available, this element is omitted.</td></tr><tr><td colspan="2"></td></tr><tr><td colspan="2">The SlotStatus element is of the SlotStatusType and is part of IFDStatus.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>Index</td><td>Contains the index of the slot under consideration. The slots contain indexes in the range of 0 to the number of slots minus 1.</td></tr><tr><td rowspan="3"></td><td>CardAvailable</td><td>Contains information on whether a card is currently captured by this slot.</td></tr><tr><td>ATRorATS</td><td>If a card is captured, this element contains the ATR or ATS of the card if available. If no card is captured, this element is omitted.</td></tr><tr><td colspan="2"></td></tr><tr><td rowspan="3"></td><td colspan="2">The DisplayStatus element, the KeyPadStatus element and the BioSensorStatus element are part of IFDStatus and of the SimpleFUSTatusType.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>Index</td><td>Contains the index of the functional unit in the range of 0 to the number of functional units minus 1.</td></tr></table>

<!-- page: 19 -->

<table><tr><td rowspan="6"></td><td>Available</td><td>Specifies whether the functional unit is currently available for the invoker or if it is already being used.</td></tr><tr><td colspan="2"></td></tr><tr><td colspan="2">Status information and errors in GetStatusResponse</td></tr><tr><td>Name</td><td>Error codes</td></tr><tr><td>ResultMajor</td><td>• /resultmajor#ok• /resultmajor#error</td></tr><tr><td>ResultMinor</td><td>• /resultminor/ifdl/common#timeoutError• /resultminor/dp#invalidChannelHandle• /resultminor/ifdl/terminal#unknownIFD• /resultminor/al/common#unknownError</td></tr><tr><td>ResultMessage</td><td colspan="2">MAY contain more detailed information on the error which occurred if required.</td></tr><tr><td>Preconditions</td><td colspan="2">A context was established with EstablishContext.</td></tr><tr><td>Postconditions</td><td colspan="2">The status of the card terminals remains unchanged.</td></tr><tr><td>Notes</td><td colspan="2">A PC/SC handler in the IFD-Layer (also refer to Annex A) MAY implement this function with the Status function in the PC/SC resource manager (also refer to [PC/SC], Part 5, Section 3.2.5.2).</td></tr></table>

# 3.1.6 Wait

<table><tr><td>Name</td><td>Wait</td></tr><tr><td>Description</td><td>The Wait function informs the invoking layer about events on specific card terminals. Information on which events have occurred can be returned by the return of the Wait function or – if a corresponding callback address was transmitted – by the SignalEvent function.</td></tr></table>

<!-- page: 20 -->

<table><tr><td rowspan="4">Invocation parameters</td><td colspan="2"></td></tr><tr><td>Wait</td><td></td></tr><tr><td>type =</td><td></td></tr><tr><td colspan="2">Invocation of the Wait function.</td></tr><tr><td>Name</td><td colspan="2">Description</td></tr><tr><td>ContextHandle</td><td colspan="2">Handle with which the session with the Terminal-Layer is addressed.</td></tr><tr><td>TimeOut</td><td colspan="2">Optional parameter which contains the time until timeout in milliseconds. If the parameter is missing, waiting continues for an infinite period (until invocation of the Cancel or ReleaseContext function or termination of the complete framework with TerminateFramework (also refer to [TR-03112-3])).</td></tr><tr><td>IFDStatus</td><td colspan="2">Such an entry of type IFDStatusType is provided for each card terminal requiring monitoring with the currently assumed status information for this terminal. Information on the IFDStatusType is given on page 18.</td></tr><tr><td>Callback</td><td colspan="2">MAY specify a callback address and other corresponding parameters (also refer to ChannelHandle in [TR-03112-4]) to which a SignalEvent invocation specified in Annex A is sent when a card terminal event occurs.If this element is provided, the function immediately returns with WaitResponse. Otherwise return is delayed until a corresponding event or timeout occurs.</td></tr></table>

<!-- page: 21 -->

![Figure](images/image_000007_cc0f309e0db8a40e.png)

<!-- page: 22 -->

<table><tr><td rowspan="2"></td><td>ResultMinor</td><td>/resultminor/ifdl/common#timeoutError/resultminor/dp#invalidChannelHandle/resultminor/ifdl/terminal#unknownIFD/resultminor/al/common#unknownError</td></tr><tr><td>ResultMessage</td><td>MAY contain more detailed information on the error which occurred if required.</td></tr><tr><td>Preconditions</td><td colspan="2">A context was established with EstablishContext.</td></tr><tr><td>Postconditions</td><td colspan="2"></td></tr><tr><td>Notes</td><td colspan="2">A PC/SC handler in the IFD-Layer (also refer to Annex A) MAY implement this function with the GetStatusChange function in the PC/SC resource manager (also refer to [PC/SC], Part 5, Section 3.2.4.2).</td></tr></table>

# 3.1.7 Cancel

<table><tr><td>Name</td><td colspan="2">Cancel</td></tr><tr><td>Description</td><td colspan="2">Terminates waiting for card terminal events started with Wait, or attempts to cancel processing of the last command sent to a terminal.</td></tr><tr><td rowspan="5">Invocation parameters</td><td colspan="2"></td></tr><tr><td>Cancel</td><td></td></tr><tr><td>type = &lt;anonymous&gt;</td><td></td></tr><tr><td></td><td></td></tr><tr><td>Invocation of the Cancel function.</td><td></td></tr><tr><td>Name</td><td colspan="2">Description</td></tr><tr><td>ContextHandle</td><td colspan="2">Handle with which the session with the Terminal-Layer is addressed.</td></tr><tr><td>IFDName</td><td colspan="2">Unique name of the card terminal at which a command currently being executed should be terminated.</td></tr><tr><td>SessionIdentifier</td><td colspan="2">Specifies which waiting process should be terminated with Wait.</td></tr></table>

<!-- page: 23 -->

<table><tr><td rowspan="8">Return</td><td colspan="2">ResponseType</td></tr><tr><td>CancelResponse type = iso:ResponseType</td><td>dss:Result type = &lt;anonymous&gt;</td></tr><tr><td colspan="2">Return of the Cancel function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>dss:Result</td><td>Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr><tr><td colspan="2"></td></tr><tr><td colspan="2">Status information and errors in Cancel</td></tr><tr><td>Name</td><td>Error codes</td></tr><tr><td>ResultMajor</td><td colspan="2">resultmajor#okresultmajor#errorresultmajor#warning</td></tr><tr><td>ResultMinor</td><td colspan="2">resultminor/ifdl/common#timeoutErrorresultminor/ifdl/IO#cancelNotPossibleresultminor/dp#invalidChannelHandleresultminor/ifdl/terminal#unknownIFDresultminor/al/common#unknownError</td></tr><tr><td>ResultMessage</td><td colspan="2">MAY contain more detailed information on the error which occurred if required.</td></tr><tr><td>Preconditions</td><td colspan="2">A context was established with EstablishContext.</td></tr><tr><td>Postconditions</td><td colspan="2">Depending on the command and time of the request, the command is either terminated or fully executed.</td></tr><tr><td>Notes</td><td colspan="2">A PC/SC handler in the IFD-Layer (also refer to Annex A) MAY implement this function with the Cancel function in the PC/SC resource manager (also refer to [PC/SC], Part 5, Section 3.2.4.2).</td></tr></table>

<!-- page: 24 -->

# 3.1.8 ControlIFD

<table><tr><td>Name</td><td colspan="2">ControlIFD</td></tr><tr><td>Description</td><td colspan="2">Sends any arbitrary command directly to the card terminal and returns the corresponding result.</td></tr><tr><td rowspan="3">Invocation parameters</td><td colspan="2"></td></tr><tr><td>ControlIFD type = &lt;anonymous&gt;</td><td></td></tr><tr><td colspan="2">Invocation of the ControlIFD function.</td></tr><tr><td rowspan="4"></td><td>Name</td><td>Description</td></tr><tr><td>ContextHandle</td><td>Handle with which the session with the Terminal-Layer is addressed.</td></tr><tr><td>IFDName</td><td>Unique name of the card terminal to which a command is to be sent.</td></tr><tr><td>Command</td><td>Command protocol data unit for the card terminal.</td></tr><tr><td rowspan="5">Return</td><td colspan="2"></td></tr><tr><td>ControlIFDResponse type = &lt;anonymous&gt;</td><td></td></tr><tr><td colspan="2">Return of the ControlIFD function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>dss:Result</td><td>Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr><tr><td>Response</td><td></td><td>Response protocol data unit which was returned from the card terminal.</td></tr></table>

<!-- page: 25 -->

<table><tr><td></td><td colspan="2"></td></tr><tr><td colspan="3">Status information and errors in ControlIFD</td></tr><tr><td>Name</td><td colspan="2">Error codes</td></tr><tr><td>ResultMajor</td><td colspan="2">• /resultmajor#ok• /resultmajor#error</td></tr><tr><td>ResultMinor</td><td colspan="2">• /resultminor/ifdl/common#timeoutError• /resultminor/dp#invalidChannelHandle• /resultminor/ifdl/terminal#unknownIFD• /resultminor/al/common#unknownError</td></tr><tr><td>ResultMessage</td><td colspan="2">MAY contain more detailed information on the error which occurred if required.</td></tr><tr><td>Preconditions</td><td colspan="2">A context was established with EstablishContext.</td></tr><tr><td>Postconditions</td><td colspan="2">The command was executed by the card terminal.</td></tr><tr><td>Notes</td><td colspan="2">A PC/SC handler in the IFD-Layer (also refer to Annex A) MAY implement this function using FEATURE_MCT_READERDIRECT (also refer to [PC/SC], Part 10, Section 2.14).</td></tr></table>

# 3.2 Card functions

## 3.2.1 Connect

<table><tr><td>Name</td><td>Connect</td></tr><tr><td>Description</td><td>Establishes a connection to an eCard in a specific card terminal slot and returns a corresponding SlotHandle to the calling layer.</td></tr></table>

<!-- page: 26 -->

<table><tr><td rowspan="8">Invocation parameters</td><td colspan="2"></td></tr><tr><td colspan="2"></td></tr><tr><td colspan="2">Invocation of the Connect function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>ContextHandle</td><td>Handle with which the session with the Terminal-Layer is addressed.</td></tr><tr><td>IFDName</td><td>Unique name of the card terminal.</td></tr><tr><td>Slot</td><td>Addresses the slot (ICC slot or PCD) of an IFD by which a card is detected and with which a connection should be established. Assignment of the slot indexes is explained in the definition of the SlotStatusType (also refer to page 19).</td></tr><tr><td>Exclusive</td><td>Is TRUE if an exclusive connection should be established to the eCard.</td></tr><tr><td rowspan="6">Return</td><td colspan="2"></td></tr><tr><td colspan="2">Return of the Connect function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>dss:Result</td><td>Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr><tr><td>SlotHandle</td><td>If successful, a SlotHandle is returned with which the connection established with Connect to the eCard is addressed in future.</td></tr></table>

<!-- page: 27 -->

<table><tr><td></td><td colspan="2"></td></tr><tr><td rowspan="4"></td><td colspan="2"></td></tr><tr><td>Name</td><td>Error codes</td></tr><tr><td>ResultMajor</td><td>• /resultmajor#ok• /resultmajor#error</td></tr><tr><td>ResultMinor</td><td>• /resultminor/ifdl/common#timeoutError• /resultminor/ifdl/common#invalidContextHandle• /resultminor/ifdl/terminal#unknownIFD• /resultminor/ifdl/terminal#unknownSlot• /resultminor/ifdl/terminal#IFDSharingViolation• /resultminor/ifdl/terminal#noCard• /resultminor/al/common#unknownError</td></tr><tr><td></td><td>ResultMessage</td><td>MAY contain more detailed information on the error which occurred if required.</td></tr><tr><td>Preconditions</td><td colspan="2">A context was established with EstablishContext.</td></tr><tr><td>Postconditions</td><td colspan="2">A logical connection to the card was established. APDUs can then be sent to the card via the returned SlotHandle with the Transmit function. As a result, the path to a card application can also be determined with CardApplicationPath and established by means of CardApplicationConnect (also refer to [TR-03112-4]).</td></tr><tr><td>Notes</td><td colspan="2">A PC/SC handler in the IFD-Layer (also refer to Annex A) MAY implement this function with the Connect function in the PC/SC resource manager (also refer to [PC/SC], Part 5, Section 3.2.5.2).</td></tr></table>

# 3.2.2 Disconnect

<table><tr><td>Name</td><td>Disconnect</td></tr><tr><td>Description</td><td>The Disconnect function terminates the connection to a card and MAY execute an additional action (e.g. ejection of the card), if the corresponding mechanical functionality is supported by the terminal.</td></tr></table>

<!-- page: 28 -->

<table><tr><td rowspan="9">Invocation parameters</td><td colspan="2"></td></tr><tr><td colspan="2">Invocation of the Disconnect function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>SlotHandle</td><td>With the SlotHandle the connection to the eCard established with Connect is addressed.</td></tr><tr><td>Action</td><td>Optional parameter which MAY specify an action which is to be performed additionally. The ActionType is defined as follows:&lt;simpleType name=&quot;ActionType&quot;&gt;&lt;restriction base=&quot;string&quot;&gt;&lt;enumeration value=&quot;Reset&quot; /&gt;&lt;enumeration value=&quot;Unpower&quot; /&gt;&lt;enumeration value=&quot;Eject&quot; /&gt;&lt;enumeration value=&quot;Confiscate&quot; /&gt;&lt;/simpleType&gt;The values have the following meaning:</td></tr><tr><td>Value</td><td>Meaning</td></tr><tr><td>Reset</td><td>Reset of the eCard.</td></tr><tr><td>Unpower</td><td>Interrupts the power supply of the card.</td></tr><tr><td>Eject</td><td>Ejection of the eCard from the card terminal if the mechanical functionality is available.</td></tr><tr><td>Confiscate</td><td>Confiscation of the eCard if the corresponding functionality is available.</td></tr><tr><td>Return</td><td colspan="2">Return of the Disconnect function.</td></tr><tr><td>Name</td><td colspan="2">Description</td></tr><tr><td>dss:Result</td><td colspan="2">Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr></table>

<!-- page: 29 -->

<table><tr><td></td><td colspan="2"></td></tr><tr><td colspan="3">Status information and errors in Disconnect</td></tr><tr><td>Name</td><td colspan="2">Error codes</td></tr><tr><td>ResultMajor</td><td colspan="2">• /resultmajor#ok• /resultmajor#error</td></tr><tr><td>ResultMinor</td><td colspan="2">• /resultminor/ifdl/common#timeoutError• /resultminor/ifdl/common#invalidSlotHandle• /resultminor/ifdl/terminal#unknownAction• /resultminor/al/common#unknownError</td></tr><tr><td>ResultMessage</td><td colspan="2">MAY contain more detailed information on the error which occurred if required.</td></tr><tr><td>Preconditions</td><td colspan="2">A connection to an eCard was established with Connect.</td></tr><tr><td>Postconditions</td><td colspan="2">The SlotHandle loses its validity.</td></tr><tr><td>Notes</td><td colspan="2">A PC/SC handler in the IFD-Layer (also refer to Annex A) MAY implement this function with the Disconnect function in the PC/SC resource manager (also refer to [PC/SC], Part 5, Section 3.2.5.2).</td></tr></table>

# 3.2.3 BeginTransaction

<table><tr><td>Name</td><td>BeginTransaction</td></tr><tr><td>Description</td><td>The BeginTransaction function starts a transaction within which a series of commands can be sent to the eCard without permitting access of another process to the eCard. If a command is not successful in the transaction, the complete transaction is reset.</td></tr><tr><td>Invocation parameters</td><td>Invocation of the BeginTransaction function.</td></tr></table>

<!-- page: 30 -->

<table><tr><td rowspan="2"></td><td>Name</td><td>Description</td></tr><tr><td>SlotHandle</td><td>With the SlotHandle the connection established with Connect to the eCard is addressed.</td></tr><tr><td rowspan="7">Return</td><td colspan="2"></td></tr><tr><td colspan="2">Return of the BeginTransaction function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>dss:Result</td><td>Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr><tr><td colspan="2"></td></tr><tr><td colspan="2">Status information and errors in BeginTransaction</td></tr><tr><td>Name</td><td>Error codes</td></tr><tr><td>ResultMajor</td><td colspan="2">• /resultmajor#ok• /resultmajor#error</td></tr><tr><td>ResultMinor</td><td colspan="2">• /resultminor/ifdl/common#timeoutError• /resultminor/ifdl/common#invalidSlotHandle• /resultminor/al/common#unknownError</td></tr><tr><td>ResultMessage</td><td colspan="2">MAY contain more detailed information on the error which occurred if required.</td></tr><tr><td>Preconditions</td><td colspan="3">A connection to an eCard was established with Connect.</td></tr><tr><td>Postconditions</td><td colspan="3">A transaction is started.</td></tr><tr><td>Notes</td><td colspan="3">A PC/SC handler in the IFD-Layer (also refer to Annex A) MAY implement this function with the BeginTransaction function in the PC/SC resource manager (also refer to [PC/SC], Part 5, Section 3.2.5.2).</td></tr></table>

<!-- page: 31 -->

# 3.2.4 EndTransaction

<table><tr><td>Name</td><td colspan="2">EndTransaction</td></tr><tr><td>Description</td><td colspan="2">The EndTransaction function terminates an existing transaction with a selected eCard.</td></tr><tr><td rowspan="3">Invocation parameters</td><td colspan="2"></td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>SlotHandle</td><td>The SlotHandle addresses the connection to the eCard.</td></tr><tr><td rowspan="8">Return</td><td colspan="2"></td></tr><tr><td>Name</td><td>Description</td></tr><tr><td colspan="2">Return of the EndTransaction function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>dss:Result</td><td>Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr><tr><td colspan="2"></td></tr><tr><td colspan="2">Status information and errors in EndTransaction</td></tr><tr><td>Name</td><td>Error codes</td></tr><tr><td>ResultMajor</td><td colspan="2">• /resultmajor#ok• /resultmajor#error• /resultmajor#warning</td></tr></table>

<!-- page: 32 -->

<table><tr><td rowspan="2"></td><td>ResultMinor</td><td>/resultminor/ifdl/common#timeoutError/resultminor/ifdl/common#invalidSlotHandle/resultminor/ifdl/IO#noTransactionStarted/resultminor/al/common#unknownError</td></tr><tr><td>ResultMessage</td><td>MAY contain more detailed information on the error which occurred if required.</td></tr><tr><td>Preconditions</td><td colspan="2">A connection to an eCard was established with Connect and a transaction started for the thus-connected card with BeginTransaction.</td></tr><tr><td>Postconditions</td><td colspan="2">The transaction is terminated.</td></tr><tr><td>Notes</td><td colspan="2">A PC/SC handler in the IFD-Layer (also refer to Annex A) MAY implement this function with the EndTransaction function in the PC/SC resource manager (also refer to [PC/SC], Part 5, Section 3.2.5.2).</td></tr></table>

# 3.2.5 Transmit

<table><tr><td>Name</td><td colspan="2">Transmit</td></tr><tr><td>Description</td><td colspan="2">The Transmit function sends one or more APDU(s) to a connected eCard. In order to support the batch processing a set of AcceptableStatusCode-elements (9000 etc.) MAY be attached to each InputAPDU. If the eCard returns some not expected status code it is – even in case of secure messaging – clear that there is a serious error and it does not make sense to feed the remaining InputAPDU-elements in the batch to the eCard.</td></tr><tr><td rowspan="4">Invocation parameters</td><td></td><td></td></tr><tr><td></td><td></td></tr><tr><td colspan="2">Invocation of the Transmit function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>SlotHandle</td><td colspan="2">With the SlotHandle the connection established with Connect to the eCard is addressed.</td></tr><tr><td>InputAPDUInfo</td><td colspan="2">MAY be present multiple times and contains the command APDU, which is sent to the eCard and optionally acceptable status codes. It is of type InputAPDUInfoType, which is explained below.</td></tr></table>

<!-- page: 33 -->

<table><tr><td></td><td colspan="2">InputAPDUInfoTypeInputAPDU □type = hexBinaryAcceptableStatusCode □type = hexBinary0..*The InputAPDUInfo contains information about an APDU, which will be sent to the card.</td></tr><tr><td>Name</td><td colspan="2">Description</td></tr><tr><td>InputAPDU</td><td colspan="2">Contains the APDU which is to be sent to the eCard.</td></tr><tr><td>AcceptableStatusCode</td><td colspan="2">MAY be present multiple times per InputAPDU-element in order to specify the set of expected status codes. If the status code which is returned from the eCard is not among the expected values the batch processing SHALL be stopped and the result of the processing returned to the caller as this indicates that there is a serious error condition.If the AcceptableStatusCode-element is omitted, any returned status code is assumed to be acceptable.AcceptableStatusCode-elements containing only one byte match all status codes starting with this byte.</td></tr><tr><td rowspan="4">Return</td><td colspan="2">Return of the Transmit function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>dss:Result</td><td>Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr><tr><td>OutputAPDU</td><td>MAY be present multiple times and contains the APDU returned by the eCard. If the batch processing is stopped because a non-acceptable status word (see above) was returned, all response ADPUs including the one containing the non-acceptable status word SHALL be included. A successful call of the Transmit function MUST contain exactly as many InputAPDU- as OutputAPDU-elements.</td></tr></table>

<!-- page: 34 -->

<table><tr><td rowspan="4"></td><td colspan="2"></td></tr><tr><td colspan="2"></td></tr><tr><td colspan="2">Status information and errors in Transmit</td></tr><tr><td>Name</td><td>Error codes</td></tr><tr><td>ResultMajor</td><td colspan="2">• /resultmajor#ok• /resultmajor#error</td></tr><tr><td>ResultMinor</td><td colspan="2">• /resultminor/ifdl/common#timeoutError• /resultminor/ifdl/common#invalidSlotHandle• /resultminor/al/common#unknownError</td></tr><tr><td>ResultMessage</td><td colspan="2">MAY contain more detailed information on the error which occurred if required.</td></tr><tr><td>Preconditions</td><td colspan="2">A connection to an eCard was established with Connect.</td></tr><tr><td>Postconditions</td><td colspan="2">The commands specified by the batch of APDU are executed by the eCard.</td></tr><tr><td>Notes</td><td colspan="2">A PC/SC handler in the IFD-Layer (also refer to Annex A) MAY implement this function with the Transmit function in the PC/SC resource manager (also refer to [PC/SC], Part 5, Section 3.2.5.2).</td></tr></table>

# 3.3 User interaction functions

## 3.3.1 VerifyUser

<table><tr><td>Name</td><td>VerifyUser</td></tr><tr><td>Description</td><td>The VerifyUser function initiates user verification with a PIN or a biometric characteristic.</td></tr></table>

<!-- page: 35 -->

<table><tr><td rowspan="3">Invocation parameters</td><td colspan="2"></td></tr><tr><td colspan="2"></td></tr><tr><td colspan="2">Invocation of the VerifyUser function.</td></tr><tr><td>Name</td><td colspan="2">Description</td></tr><tr><td>SlotHandle</td><td colspan="2">With the SlotHandle the connection (established with Connect) to the eCard is addressed.</td></tr><tr><td>InputUnit</td><td colspan="2">Specifies the input unit which is to be used for user verification and also contains additional information on possible processing of user verification data. The entry is of the InputUnitType described below.</td></tr><tr><td>DisplayIndex</td><td colspan="2">Specifies the index of the display on which the messages should be shown for user guidance. If no information is to be displayed or if the card terminal does not have a display, this parameter is omitted.</td></tr><tr><td>AltVUMessages</td><td colspan="2">Is an optional parameter which specifies the various messages which should be shown on the display during the verification process (see below for details). If this parameter is missing, standard texts are displayed.</td></tr><tr><td>TimeoutUntilFirst Key</td><td colspan="2">Is an optional parameter which describes the timeout in milliseconds before the first key actuation.</td></tr></table>

<!-- page: 36 -->

<table><tr><td rowspan="9"></td><td>TimeoutAfterFirst Key</td><td>Is an optional parameter which describes the timeout in milliseconds after the first key actuation.</td></tr><tr><td>Template</td><td>If applicable, the acquired verification data are entered into the template before the data are sent to the eCard. The structure of the template corresponds to the structure of an APDU for the VERIFY command in accordance with [ISO7816-4] (Section 7.5.6).</td></tr><tr><td colspan="2">InputUnitType</td></tr><tr><td colspan="2">InputUnittype = iso:InputUnitType BiometricInputtype = iso:BiometricInputType</td></tr><tr><td colspan="2">InputUnit is an invocation parameter of VerifyUser</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>PinInput</td><td>This parameter is used if the user is to be authenticated by means of a PIN. It is of the PinInputType described below.</td></tr><tr><td>BiometricInput</td><td>If the user is authenticated by a biometric characteristic, a parameter of the BiometricInputType (see below for details) must be specified.</td></tr><tr><td colspan="2">The PinInput element is a possible child element of the InputUnit element.</td></tr><tr><td rowspan="3"></td><td>Name</td><td>Description</td></tr><tr><td>Index</td><td>The index of the PIN pad to be used.</td></tr><tr><td>PasswordAttributes</td><td>Contains the password attributes as defined in [ISO7816-15]. Also refer to [TR-03112-4]. See below for details.</td></tr></table>

<!-- page: 37 -->

![Figure](images/image_000008_778e7f8a048e4c28.png)

<!-- page: 38 -->

<table><tr><td rowspan="4"></td><td>pwdFlags</td><td>Contains information on the character of the PIN (also refer to pwdFlags in accordance with [ISO7816-15]). The PasswordFlagsType is defined as follows:</td></tr><tr><td>pwdType</td><td>Contains information on the character of the PIN (also refer to pwdFlags in accordance with [ISO7816-15]). The PasswordFlagsType is defined as as follows:</td></tr><tr><td>pwdType</td><td>Contains information on the character of the PIN (also refer to pwdFlags in accordance with [ISO7816</td></tr></table>

<!-- page: 39 -->

![Figure](images/image_000009_8dc6dd8270255608.png)

![Figure](images/image_000010_b9861bc7af6f2833.png)

BiometricInput is a parameter of the InputUnitType

<table><tr><td>Name</td><td>Description</td></tr><tr><td>Index</td><td>The index of the biometric sensor which is to be used.</td></tr><tr><td>BiometricSubtype</td><td>Specifies the subtype of the biometric characteristic in accordance with Section 7.14 of [ISO19784-1].</td></tr><tr><td></td><td></td></tr></table>

AltVUMessages is part of VerifyUser

<table><tr><td>Name</td><td>Description</td></tr><tr><td>Authentication RequestMessage</td><td>Prompts the user to perform user verification (e.g. by entering a PIN). If this element is missing, the configured default message is used.</td></tr><tr><td>SuccessMessage</td><td>Informs the user that user verification was successful. If this element is missing, the configured default message is used.</td></tr><tr><td>AuthenticationFailedMessage</td><td>Shows the user that the user verification was not successful and that the eCard MAY therefore be blocked. If this element is missing, the configured default message is used.</td></tr></table>

<!-- page: 40 -->

<table><tr><td rowspan="2"></td><td>RequestConfirmationMessage</td><td>Prompts the user to repeat the entry. If this element is missing, the configured default message is used.</td></tr><tr><td>CancelMessage</td><td>Shows the user that the entry was cancelled. If this element is missing, the configured default message is used.</td></tr><tr><td rowspan="9">Return</td><td colspan="2"></td></tr><tr><td colspan="2">Return of the VerifyUser function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>dss:Result</td><td>Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr><tr><td>Response</td><td>The response of the eCard (e.g. 9000 in the event of successful user verification).</td></tr><tr><td colspan="2"></td></tr><tr><td colspan="2">Status information and errors in VerifyUser</td></tr><tr><td>Name</td><td>Error codes</td></tr><tr><td>ResultMajor</td><td>• /resultmajor#ok• /resultmajor#error</td></tr><tr><td>ResultMinor</td><td>• /resultminor/ifdl/common#timeoutError• /resultminor/ifdl/common#invalidSlotHandle• /resultminor/ifdl/IO#unknownInputUnit• /resultminor/ifdl#cancellationByUser• /resultminor/al/common#unknownError• /resultminor/ifdl/IO#unknownPINFormat• /resultminor/ifdl/IO#unknownBiometricSubtype</td></tr></table>

<!-- page: 41 -->

<table><tr><td></td><td>ResultMessage</td><td>MAY contain more detailed information on the error which occurred if required.</td></tr><tr><td>Preconditions</td><td colspan="2">A connection to an eCard was established with Connect.</td></tr><tr><td>Postconditions</td><td colspan="2">The corresponding authentication status on the card was established by invocation of VERIFY in accordance with [ISO7816-4].</td></tr><tr><td>Notes</td><td colspan="2">A PC/SC handler in the IFD-Layer (also refer to Annex A) MAY implement this function with FEATURE_VERIFY_PIN_START specified in [PC/SC], Part 10 (Section 2.9) using the PIN_VERIFY_STRUCTURE defined in [PC/SC], Part 10 (Section 2.5).</td></tr></table>

# 3.3.2 ModifyVerificationData

<table><tr><td>Name</td><td>ModifyVerificationData</td></tr><tr><td>Description</td><td>With this function the data for user authentication (PIN or biometric reference data) on an eCard are changed.</td></tr></table>

<!-- page: 42 -->

![Figure](images/image_000011_c829792c95079bb4.png)

<!-- page: 43 -->

<table><tr><td rowspan="6"></td><td>AltMVDMessages</td><td>Is an optional parameter which specifies the various messages which should be shown on the display if the identification data are modified (see below for details). If this element is missing, standard texts are displayed.</td></tr><tr><td>OldReferenceData</td><td>MAY contain the old reference data so that it is only necessary to enter the new data on the terminal. In this case the data is formatted by the calling layer. If this element is missing, the old reference data are to be entered on the terminal if necessary.</td></tr><tr><td>TimeoutUntilFirstKey</td><td>Is an optional parameter which specifies the timeout in milliseconds before the first key actuation.</td></tr><tr><td>TimeoutAfterFirstKey</td><td>Is an optional parameter which specifies the timeout in milliseconds after the first key actuation.</td></tr><tr><td>RepeatInput</td><td>If this element is TRUE, repeated entry is mandatory. If the element is missing, it is not necessary to repeat the entry.</td></tr><tr><td>Template</td><td>The acquired verification data are entered into the template before the data are sent to the eCard as APDU for the CHANGE REFERENCE DATA command (also refer to [ISO7816-4], Section 7.5.7) or the RESET RETRY COUNTER command (also refer to [ISO7816-4], Section 7.5.10).</td></tr></table>

<!-- page: 44 -->

<table><tr><td rowspan="2"></td><td colspan="2">AltMVDMessagesTypeAuthenticationRequestMessage:type = string0..1SuccessMessage:type = string0..1AuthenticationFailedMessage:type = string0..1EnterNewAuthenticationDataMessage:type = string0..1RepeatInputMessage:type = string0..1ComparisonOfRepeatedDataFailed:type = string0..1RequestConfirmationMessage:type = string0..1CancelMessage:type = string0..1</td></tr><tr><td colspan="2">AltMVDMessages can be used to transfer alternative messages. Part of ModifyVerificationData (see above).</td></tr><tr><td rowspan="6"></td><td>Name</td><td>Description</td></tr><tr><td>AuthenticationRequest Message</td><td>Prompts the user to perform user verification (e.g. by entering a PIN). If this element is missing, the configured default message is used.</td></tr><tr><td>SuccessMessage</td><td>Shows the user that user verification was successful. If this element is missing, the configured default message is used.</td></tr><tr><td>AuthenticationFailed Message</td><td>Shows the user that the user verification was not successful and that the eCard MAY be blocked. If this element is missing, the configured default message is used.</td></tr><tr><td>EnterNewAuthentication DataMessage</td><td>If this element is missing, the configured default message is used.</td></tr><tr><td>RepeatInputMessage</td><td>If this element is missing, the configured default message is used.</td></tr></table>

<!-- page: 45 -->

<table><tr><td rowspan="3"></td><td colspan="2">ComparisonOfRepeatedData Failed</td><td>If this element is missing, the configured default message is used.</td></tr><tr><td colspan="2">RequestConfirmation Message</td><td>Prompts the user to repeat the entry. If this element is missing, the configured default message is used.</td></tr><tr><td colspan="2">CancelMessage</td><td>Shows the user that entry was canceled. If this element is missing, the configured default message is used.</td></tr><tr><td rowspan="7">Return</td><td colspan="3">ModifyVerificationDataResponse 3 type = &lt;anonymous&gt;</td></tr><tr><td colspan="3">Return of the ModifyVerificationData function.</td></tr><tr><td>Name</td><td colspan="2">Description</td></tr><tr><td>dss:Result</td><td colspan="2">Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr><tr><td>Response</td><td colspan="2">The response of the eCard.</td></tr><tr><td colspan="3">Status information and errors in ModifyVerificationData</td></tr><tr><td>Name</td><td colspan="2">Error codes</td></tr><tr><td>ResultMajor</td><td colspan="3">• /resultmajor#ok• /resultmajor#error</td></tr></table>

<!-- page: 46 -->

<table><tr><td rowspan="2"></td><td>ResultMinor</td><td>/resultminor/ifdl/common#timeoutError/resultminor/ifdl/common#invalidSlotHandle/resultminor/ifdl/IO#unknownInputUnit/resultminor/ifdl#cancellationByUser/resultminor/ifdl/IO#repeatedDataMismatch/resultminor/ifdl/IO#unknownPINFormat/resultminor/ifdl/IO#unknownBiometricSubtype/resultminor/al/common#unknownError</td></tr><tr><td>ResultMessage</td><td>MAY contain more detailed information on the error which occurred if required.</td></tr><tr><td>Precondition</td><td colspan="2">A connection to an eCard was established with Connect.</td></tr><tr><td>Postcondition</td><td colspan="2">The corresponding command - CHANGE REFERENCE DATA or RESET RETRY COUNTER in accordance with [ISO7816-4] – was executed on the card.</td></tr><tr><td>Note</td><td colspan="2">A PC/SC handler in the IFD-Layer (also refer to Annex A) MAY implement this function with FEATURE_MODIFY_PIN_START specified in [PC/SC], Part 10 (Section 2.9) using the PIN_MODIFY_STRUCTURE defined in [PC/SC], Part 10 (Section 2.6).</td></tr></table>

# 3.3.3 Output

<table><tr><td>Name</td><td colspan="2">Output</td></tr><tr><td>Description</td><td colspan="2">The command is used to output a message on the display of a card terminal and/or output a visual or acoustic signal on a card terminal.</td></tr><tr><td rowspan="6">Invocation parameters</td><td></td><td></td></tr><tr><td></td><td></td></tr><tr><td></td><td></td></tr><tr><td></td><td></td></tr><tr><td></td><td></td></tr><tr><td></td><td></td></tr><tr><td colspan="3">Invocation of the Output function.</td></tr><tr><td>Name</td><td colspan="2">Description</td></tr><tr><td>ContextHandle</td><td colspan="2">Handle with which the session with the Terminal-Layer is addressed.</td></tr><tr><td>IFDName</td><td colspan="2">Unique name of the card terminal.</td></tr><tr><td>OutputInfo</td><td colspan="2">Provides information about the output. Details are specified below.</td></tr></table>

<!-- page: 47 -->

![Figure](images/image_000012_27059ec37925ff05.png)

The OutputInfoType is used in the specification of the Output function above and is used in addition in CardApplicationConnect (also refer to [TR-03112-4]).

<table><tr><td>Name</td><td>Description</td></tr><tr><td>Timeout</td><td>MAY specify how long the output in milliseconds is maintained. If this element is missing, the output remains until Cancel or ReleaseContext is invoked.</td></tr><tr><td>DisplayIndex</td><td>MAY specify the index of the display on which any existing message should be output. If there is only one display, the parameter MAY be omitted.</td></tr><tr><td>Message</td><td>Optionally contains the message which should be output.</td></tr><tr><td>AcousticalSignal</td><td>This optional parameter specifies whether an acoustic signal should be output. If the card terminal does not feature a suitable device, the parameter is ignored.</td></tr><tr><td>OpticalSignal</td><td>This optional parameter specifies whether a visual signal should be output. If the card terminal does not feature a suitable device, the parameter is ignored.</td></tr></table>

<!-- page: 48 -->

<table><tr><td rowspan="9">Return</td><td colspan="2">ResponseType</td></tr><tr><td>OutputResponse type = iso:ResponseType</td><td>dss:Result type = &lt;anonymous&gt;</td></tr><tr><td colspan="2">Return of the Output function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td>dss:Result</td><td>Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr><tr><td colspan="2"></td></tr><tr><td colspan="2">Status information and errors in Output.</td></tr><tr><td>Name</td><td>Error codes</td></tr><tr><td>ResultMajor</td><td>/resultmajor#ok/resultmajor#error/resultmajor#warning</td></tr><tr><td>ResultMinor</td><td colspan="2">/resultminor/ifdl/common#timeoutError/resultminor/ifdl/common#invalidContextHandle/resultminor/ifdl/terminal#unknownIFD/resultminor/ifdl/IO#unknownDisplayIndex/resultminor/al/common#unknownError/resultminor/ifdl/IO#unknownOutputDevice</td></tr><tr><td>ResultMessage</td><td colspan="2">MAY contain more detailed information on the error which occurred if required.</td></tr><tr><td>Precondition</td><td colspan="2">A context was established with EstablishContext.</td></tr><tr><td>Postcondition</td><td colspan="2">The respective output on the card terminal is completed.</td></tr><tr><td>Note</td><td colspan="2">A PC/SC handler in the IFD-Layer (also refer to Annex A) MAY implement this function with the DisplayMessage function specified in [PC/SC], Part 9 (Section 4.1.8.2).</td></tr></table>

<!-- page: 49 -->

# 3.4 IFD-Callback-Interface for card terminal events

The IFD-Callback-Interface is made available from layers above the Terminal-Layer and contains exactly the function SignalEvent.

## 3.4.1 SignalEvent

<table><tr><td>Name</td><td colspan="2">SignalEvent</td></tr><tr><td>Description</td><td colspan="2">With the SignalEvent function layers above the Terminal-Layer can be informed of card terminal events. The Terminal-Layer was informed with the Wait function of the callback address provided for this invocation and additional necessary parameters.</td></tr><tr><td rowspan="4">Invocation parameters</td><td colspan="2"></td></tr><tr><td></td><td></td></tr><tr><td colspan="2">Invocation of the SignalEvent function.</td></tr><tr><td>Name</td><td>Description</td></tr><tr><td></td><td>ContextHandle</td><td>Handle with which the session with the Terminal-Layer is addressed.</td></tr><tr><td></td><td>SessionIdentifier</td><td>Identifier transmitted during return of the Wait function.</td></tr><tr><td></td><td>IFDEvent</td><td>IFDEvent MAY occur several times and contains information about an event which occurred on a card terminal. The parameter is of the IFDStatusType (refer to page 18), and contains the status information modified by the event.</td></tr><tr><td>Return</td><td colspan="2">Return of the SignalEvent function.</td></tr><tr><td></td><td>Name</td><td>Description</td></tr></table>

<!-- page: 50 -->

<table><tr><td rowspan="4"></td><td>dss:Result</td><td>Contains the status information and the errors of an executed action. This element is described in more detail below.</td></tr><tr><td colspan="2"></td></tr><tr><td colspan="2">Status information and errors in SignalEventResponse</td></tr><tr><td>Name</td><td>Error codes</td></tr><tr><td>ResultMajor</td><td>/resultmajor#ok/resultmajor#error</td><td></td></tr><tr><td>ResultMinor</td><td>/resultminor/ifdl/common#timeoutError/resultminor/ifdl/common#invalidContextHandle/resultminor/ifdl/terminal#unknownIFD/resultminor/al/common#unknownError</td><td></td></tr><tr><td>ResultMessage</td><td>MAY contain more detailed information on the error which occurred if required.</td><td></td></tr><tr><td>Preconditions</td><td colspan="2">Registration for events was performed on specific terminals by means of Wait, whereby the respective callback address was specified.</td></tr><tr><td>Postconditions</td><td colspan="2">When SignalEvent is invoked, waiting for events on the specified card terminals is terminated and as a result the session identifier loses its validity.</td></tr><tr><td>Notes</td><td colspan="2">Also refer to Wait and Cancel.</td></tr></table>

<!-- page: 51 -->

# References

<table><tr><td>[TR-03112-2]</td><td>BSI: TR-03112-2: eCard-API-Framework – Part 2: eCard-Interface</td></tr><tr><td>[TR-03112-3]</td><td>BSI: TR-03112-3: eCard-API-Framework – Part 3: Management-Interface</td></tr><tr><td>[TR-03112-4]</td><td>BSI: TR-03112-4: eCard-API-Framework – Part 4: ISO24727-3-Interface</td></tr><tr><td>[TR-03112-5]</td><td>BSI: TR-03112-5: eCard-API Framework – Part 5: Suppor- Interface</td></tr><tr><td>[TR-03112-6]</td><td>BSI: TR-03112-6: eCard-API-Framework – Part 6: IFD-Interface</td></tr><tr><td>[TR-03112-7]</td><td>BSI: TR-03112-7: eCard-API-Framework – Part 7: Protocols</td></tr><tr><td>[TR-03119]</td><td>BSI: TR-03119: Anforderungen an Chipkartenleser mit ePA-Unterstützung</td></tr><tr><td>[RFC2119]</td><td>IETF: RFC 2119: S. Bradner: Key words for use in RFCs to Indicate Requirement Levels</td></tr><tr><td>[ISO19784-1]</td><td>ISO: ISO/IEC 19784-1: Information technology — Biometric application programming interface — Part 1: BioAPI specification</td></tr><tr><td>[ISO24727-3]</td><td>ISO: ISO/IEC 24727-3: Identification Cards — Integrated Circuit Cards Programming Interfaces — Part 3: Application Interface</td></tr><tr><td>[ISO7816-15]</td><td>ISO: ISO/IEC 7816-15: Identification cards - Integrated circuit(s) cards with contacts — Part 15: Cryptographic information application</td></tr><tr><td>[ISO7816-4]</td><td>ISO: ISO/IEC 7816-4: Identification cards — Integrated circuit cards — Part 4:Organization, security and commands for interchange</td></tr><tr><td>[PC/SC]</td><td>PC/SC Workgroup: PC/SC Workgroup Specifications 1.0/2.0</td></tr></table>
