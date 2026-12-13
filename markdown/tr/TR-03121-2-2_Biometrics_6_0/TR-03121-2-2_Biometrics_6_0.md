---
source: "tr/TR-03121-2-2_Biometrics_6_0.pdf"
doc: "TR-03121-2-2_Biometrics_6_0"
pages: 103
sha256: "faf903cc874c7b7d113a84ce5d646d263c6f4c5d21df4fd4863be632b8819513"
converter: "baidu/Unlimited-OCR-2 (transformers 4.57.1, revision 5632329a32e1)"
figures: 5
converted: 2026-12-06
---

## Inhaltsverzeichnis

- [Table of Contents](#table-of-contents)
- [2. Architecture for Biometric Applications](#2-architecture-for-biometric-applications)
- [2.1. Client-Server Architecture](#2-1-client-server-architecture)
- [3.1. Terminology](#3-1-terminology)
- [3.2. Naming Conventions](#3-2-naming-conventions)
- [4.1. High-Level Biometric Services](#4-1-high-level-biometric-services)
- [4.2. Error Handling](#4-2-error-handling)
- [5.1. Namespaces](#5-1-namespaces)
- [5.2. Data Types](#5-2-data-types)
- [5.2.2.1. Values](#5-2-2-1-values)
- [5.2.2.2. WSDL Definition](#5-2-2-2-wsdl-definition)
- [5.2.3.1. Values](#5-2-3-1-values)
- [5.2.4.1. Values](#5-2-4-1-values)
- [5.2.4.2. WSDL Definition](#5-2-4-2-wsdl-definition)
- [5.2.5. Iso19794FingerImpression](#5-2-5-iso19794fingerimpression)
- [5.2.6.1. Format Restrictions](#5-2-6-1-format-restrictions)
- [5.2.7.1. Format Restrictions](#5-2-7-1-format-restrictions)
- [5.2.7.2. WSDL Definition](#5-2-7-2-wsdl-definition)
- [5.2.8.1. Format Restrictions](#5-2-8-1-format-restrictions)
- [5.2.8.2. WSDL Definition](#5-2-8-2-wsdl-definition)
- [5.2.9.1. Format Restrictions](#5-2-9-1-format-restrictions)
- [5.2.10.1. Format Restrictions](#5-2-10-1-format-restrictions)
- [5.2.11.1. Elements](#5-2-11-1-elements)
- [5.2.11.2. WSDL Definition](#5-2-11-2-wsdl-definition)
- [5.2.12.1. Elements](#5-2-12-1-elements)
- [5.2.12.2. WSDL Definition](#5-2-12-2-wsdl-definition)
- [5.2.14.1. Elements](#5-2-14-1-elements)
- [5.2.14.2. WSDL Definition](#5-2-14-2-wsdl-definition)
- [5.2.15.1. Elements](#5-2-15-1-elements)
- [5.2.16.1. Elements](#5-2-16-1-elements)
- [5.2.16.2. WSDL Definition](#5-2-16-2-wsdl-definition)
- [5.2.17.1. Elements](#5-2-17-1-elements)
- [5.2.17.2. WSDL Definition](#5-2-17-2-wsdl-definition)
- [5.2.19.1. Elements](#5-2-19-1-elements)
- [5.2.20.1. Elements](#5-2-20-1-elements)
- [5.2.20.2. WSDL Definition](#5-2-20-2-wsdl-definition)
- [5.2.21. ImageList](#5-2-21-imagelist)
- [5.2.22. Binary](#5-2-22-binary)
- [5.2.23.1. Elements](#5-2-23-1-elements)
- [5.2.24. UserCommand](#5-2-24-usercommand)
- [5.2.25.1. Elements](#5-2-25-1-elements)
- [5.2.25.2. WSDL Definition](#5-2-25-2-wsdl-definition)
- [5.2.26. Results](#5-2-26-results)
- [5.3. Fault Types](#5-3-fault-types)
- [5.3.2.1. Elements](#5-3-2-1-elements)
- [5.3.2.2. WSDL Definition](#5-3-2-2-wsdl-definition)
- [5.3.3.1. Elements](#5-3-3-1-elements)
- [5.3.3.2. WSDL Definition](#5-3-3-2-wsdl-definition)
- [5.3.4.1. Elements](#5-3-4-1-elements)
- [5.3.5.1. Elements](#5-3-5-1-elements)
- [5.3.5.2. WSDL Definition](#5-3-5-2-wsdl-definition)
- [5.3.6.1. Elements](#5-3-6-1-elements)
- [5.3.6.2. WSDL Definition](#5-3-6-2-wsdl-definition)
- [5.3.8.1. Elements](#5-3-8-1-elements)
- [5.3.8.2. WSDL Definition](#5-3-8-2-wsdl-definition)
- [5.3.9.1. Elements](#5-3-9-1-elements)
- [5.3.9.2. WSDL Definition](#5-3-9-2-wsdl-definition)
- [5.3.10.1. Elements](#5-3-10-1-elements)
- [5.3.11.1. Elements](#5-3-11-1-elements)
- [5.3.11.2. WSDL Definition](#5-3-11-2-wsdl-definition)
- [5.3.12.1. Elements](#5-3-12-1-elements)
- [5.3.12.2. WSDL Definition](#5-3-12-2-wsdl-definition)
- [5.4.1. getAllServices](#5-4-1-getallservices)
- [5.4.2.1. Request Elements](#5-4-2-1-request-elements)
- [5.4.2.2. Response Elements](#5-4-2-2-response-elements)
- [5.4.2.3. Faults](#5-4-2-3-faults)
- [5.4.2.4. WSDL Definition](#5-4-2-4-wsdl-definition)
- [5.4.3.1. Request Elements](#5-4-3-1-request-elements)
- [5.4.3.2. Response Elements](#5-4-3-2-response-elements)
- [5.4.3.3. Faults](#5-4-3-3-faults)
- [5.4.3.4. WSDL Definition](#5-4-3-4-wsdl-definition)
- [5.4.4. configureService](#5-4-4-configureservice)
- [5.4.5.1. Request Elements](#5-4-5-1-request-elements)
- [5.4.5.2. Response Elements](#5-4-5-2-response-elements)
- [5.4.5.3. Faults](#5-4-5-3-faults)
- [5.4.5.4. WSDL Definition](#5-4-5-4-wsdl-definition)
- [5.4.6.1. Request Elements](#5-4-6-1-request-elements)
- [5.4.6.2. Response Elements](#5-4-6-2-response-elements)
- [5.4.6.3. Faults](#5-4-6-3-faults)
- [5.4.6.4. WSDL Definition](#5-4-6-4-wsdl-definition)
- [5.4.8.1. Request Elements](#5-4-8-1-request-elements)
- [5.4.9.1. Request Elements](#5-4-9-1-request-elements)
- [5.4.9.2. Response Elements](#5-4-9-2-response-elements)
- [5.4.9.3. Faults](#5-4-9-3-faults)
- [5.4.10.1. Request Elements](#5-4-10-1-request-elements)
- [5.4.10.2. Response Elements](#5-4-10-2-response-elements)
- [5.4.10.3. Faults](#5-4-10-3-faults)
- [5.4.10.4. WSDL Definition](#5-4-10-4-wsdl-definition)
- [5.5.1. Self-Device Description Document](#5-5-1-self-device-description-document)
- [5.5.2. type.service](#5-5-2-type-service)
- [5.5.3.1. Attributes](#5-5-3-1-attributes)
- [5.5.3.2. Elements](#5-5-3-2-elements)
- [5.5.3.3. XSD Definition](#5-5-3-3-xsd-definition)
- [5.5.4.1. Values](#5-5-4-1-values)
- [5.5.4.2. XSD Definition](#5-5-4-2-xsd-definition)
- [5.5.5.1. Attributes](#5-5-5-1-attributes)
- [5.5.5.2. Elements](#5-5-5-2-elements)
- [5.5.6.1. Values](#5-5-6-1-values)
- [5.5.6.2. XSD Definition](#5-5-6-2-xsd-definition)
- [5.5.7.1. Attributes](#5-5-7-1-attributes)
- [5.5.7.2. Elements](#5-5-7-2-elements)
- [5.5.7.3. XSD Definition](#5-5-7-3-xsd-definition)
- [5.5.8.1. Attributes](#5-5-8-1-attributes)
- [5.5.8.2. Elements](#5-5-8-2-elements)
- [5.5.8.3. XSD Definition](#5-5-8-3-xsd-definition)
- [5.5.9.1. Attributes](#5-5-9-1-attributes)
- [5.5.9.2. Elements](#5-5-9-2-elements)
- [5.5.9.3. XSD Definition](#5-5-9-3-xsd-definition)
- [5.5.10. type.device.properties.integer](#5-5-10-type-device-properties-integer)
- [5.5.11. type.device.properties.string](#5-5-11-type-device-properties-string)
- [5.5.12.1. Attributes](#5-5-12-1-attributes)
- [5.5.12.2. Elements](#5-5-12-2-elements)
- [5.5.12.3. XSD Definition](#5-5-12-3-xsd-definition)
- [5.5.13.1. Attributes](#5-5-13-1-attributes)
- [5.5.13.2. Elements](#5-5-13-2-elements)
- [5.5.14.1. Attributes](#5-5-14-1-attributes)
- [5.5.14.2. Elements](#5-5-14-2-elements)
- [5.5.14.3. XSD Definition](#5-5-14-3-xsd-definition)
- [5.5.15. type.configuration.boolean](#5-5-15-type-configuration-boolean)
- [5.5.16. type.configuration.integer](#5-5-16-type-configuration-integer)
- [5.5.17.1. Attributes](#5-5-17-1-attributes)
- [5.5.17.2. Elements](#5-5-17-2-elements)
- [5.5.18.1. Attributes](#5-5-18-1-attributes)
- [5.5.18.2. Elements](#5-5-18-2-elements)
- [5.5.18.3. XSD Definition](#5-5-18-3-xsd-definition)
- [5.5.19.1. Format Restrictions](#5-5-19-1-format-restrictions)
- [5.5.20.1. Format Restrictions](#5-5-20-1-format-restrictions)
- [5.5.20.2. XSD Definition](#5-5-20-2-xsd-definition)
- [5.5.21. type.iso19794FaceImageType](#5-5-21-type-iso19794faceimagetype)
- [5.5.22. type.iso19794IrisCode](#5-5-22-type-iso19794iriscode)
- [5.5.23. type.biometricImpression](#5-5-23-type-biometricimpression)
- [5.5.24.1. Attributes](#5-5-24-1-attributes)
- [5.5.24.2. Elements](#5-5-24-2-elements)
- [5.5.24.3. XSD Definition](#5-5-24-3-xsd-definition)
- [5.5.26.1. Attributes](#5-5-26-1-attributes)
- [5.5.26.2. Elements](#5-5-26-2-elements)
- [5.5.26.3. XSD Definition](#5-5-26-3-xsd-definition)
- [5.5.27.1. Attributes](#5-5-27-1-attributes)
- [5.5.27.2. Elements](#5-5-27-2-elements)
- [5.5.27.3. XSD Definition](#5-5-27-3-xsd-definition)
- [5.5.28.1. Attributes](#5-5-28-1-attributes)
- [5.5.28.2. Elements](#5-5-28-2-elements)
- [5.5.28.3. XSD Definition](#5-5-28-3-xsd-definition)
- [5.5.29.1. Values](#5-5-29-1-values)
- [5.5.29.2. XSD Definition](#5-5-29-2-xsd-definition)
- [5.5.30.1. Attributes](#5-5-30-1-attributes)
- [5.5.30.2. Elements](#5-5-30-2-elements)
- [5.5.30.3. XSD Definition](#5-5-30-3-xsd-definition)
- [5.5.31. type.configuration.binary](#5-5-31-type-configuration-binary)
- [5.5.31.3. XSD Definition](#5-5-31-3-xsd-definition)
- [5.5.32.1. Attributes](#5-5-32-1-attributes)
- [5.5.32.2. Elements](#5-5-32-2-elements)
- [5.5.32.3. XSD Definition](#5-5-32-3-xsd-definition)
- [5.5.33. type.user.command](#5-5-33-type-user-command)
- [5.5.33.1. Attributes](#5-5-33-1-attributes)
- [5.5.34.1. Attributes](#5-5-34-1-attributes)
- [5.5.35.1. Attributes](#5-5-35-1-attributes)
- [5.5.35.2. Elements](#5-5-35-2-elements)
- [5.5.35.3. XSD Definition](#5-5-35-3-xsd-definition)
- [5.5.36.1. Attributes](#5-5-36-1-attributes)
- [5.5.36.2. Elements](#5-5-36-2-elements)
- [5.5.36.3. XSD Definition](#5-5-36-3-xsd-definition)
- [5.5.37.1. Attributes](#5-5-37-1-attributes)
- [5.5.37.2. Elements](#5-5-37-2-elements)
- [5.5.37.3. XSD Definition](#5-5-37-3-xsd-definition)
- [5.5.38. type.feedback.float](#5-5-38-type-feedback-float)
- [5.5.38.1. Attributes](#5-5-38-1-attributes)
- [5.5.38.2. Elements](#5-5-38-2-elements)
- [5.5.38.3. XSD Definition](#5-5-38-3-xsd-definition)
- [5.5.39.1. Attributes](#5-5-39-1-attributes)
- [5.5.39.2. Elements](#5-5-39-2-elements)
- [5.5.39.3. XSD Definition](#5-5-39-3-xsd-definition)
- [5.5.40. type.feedback.biometricCode](#5-5-40-type-feedback-biometriccode)
- [5.5.42.1. Attributes](#5-5-42-1-attributes)
- [5.5.42.2. Elements](#5-5-42-2-elements)
- [5.5.42.3. XSD Definition](#5-5-42-3-xsd-definition)
- [5.5.43.1. Attributes](#5-5-43-1-attributes)
- [5.5.43.2. Elements](#5-5-43-2-elements)
- [5.5.43.3. XSD Definition](#5-5-43-3-xsd-definition)
- [5.5.44.1. Attributes](#5-5-44-1-attributes)
- [5.5.44.2. Elements](#5-5-44-2-elements)
- [5.5.44.3. XSD Definition](#5-5-44-3-xsd-definition)
- [5.5.45.1. Attributes](#5-5-45-1-attributes)
- [5.5.45.2. Elements](#5-5-45-2-elements)
- [5.5.45.3. XSD Definition](#5-5-45-3-xsd-definition)
- [5.5.46.1. Attributes](#5-5-46-1-attributes)
- [5.5.46.2. Elements](#5-5-46-2-elements)
- [5.5.46.3. XSD Definition](#5-5-46-3-xsd-definition)
- [5.5.47. type.feedback.text](#5-5-47-type-feedback-text)
- [5.5.48.1. Attributes](#5-5-48-1-attributes)
- [5.5.48.2. Elements](#5-5-48-2-elements)
- [5.5.48.3. XSD Definition](#5-5-48-3-xsd-definition)
- [5.5.49.1. Attributes](#5-5-49-1-attributes)
- [5.5.49.2. Elements](#5-5-49-2-elements)
- [5.5.49.3. XSD Definition](#5-5-49-3-xsd-definition)
- [6.1. Service-Device Description](#6-1-service-device-description)
- [7.1. Connection via TCP/IP](#7-1-connection-via-tcp-ip)
- [8.1. Service Definition Facial Image Acquisition System](#8-1-service-definition-facial-image-acquisition-system)
- [8.4.1. ServiceInformation](#8-4-1-serviceinformation)
- [8.4.2. Configuration](#8-4-2-configuration)
- [8.5. Service Definition Rolled Fingerprint Acquisition](#8-5-service-definition-rolled-fingerprint-acquisition)
- [8.5.1. ServiceInformation](#8-5-1-serviceinformation)
- [8.5.2. Configuration](#8-5-2-configuration)
- [8.5.3. User Commands](#8-5-3-user-commands)
- [8.6.1. Automated Acquisition of Slap Fingerprints](#8-6-1-automated-acquisition-of-slap-fingerprints)
- [8.6.2.1. ServiceInformation](#8-6-2-1-serviceinformation)
- [8.6.2.2. Configuration](#8-6-2-2-configuration)

<!-- page: 0 -->

BSI Technical Guideline TR-03121-2

# Biometrics for Public Sector Applications

Part 2: Software Architecture

Volume 2: High Level Biometric Services (HLBS)

Version 6.0

![Figure](images/image_000000_15e3bf0b54570fe8.png)

<!-- page: 1 -->

Federal Office for Information Security

P.O. Box 20 03 63

53133 Bonn

E-Mail: trbiometrics@bsi.bund.de

Internet: https://bsi.bund.de

© Federal Office for Information Security 2023

<!-- page: 2 -->

## Table of Contents

1. Volume High Level Biometric Services .... 1

2. Architecture for Biometric Applications ...... 2

2.1. Client-Server Architecture 2

3. Document Overview .... 3

3.1. Terminology 3

3.2. Naming Conventions 3

3.3. Namespaces 4

3.4. XML Schema and Web Service Definition 4

3.5. Interoperability 4

4. Interface Overview 5

4.1. High-Level Biometric Services 5

4.2. Error Handling 5

5. High Level Biometric Services API 6

5.1. Namespaces 6

5.2. Data Types 6

5.3. Fault Types 22

5.4. Operations 26

5.5. Service-Device Description Schema 35

6. Example (Non-Normative) 61

6.1. Service-Device Description 61

7. Client-Server Connection Scenarios 63

7.1. Connection via TCP/IP 63

7.2. Connection via USB 64

8. Service Definitions 66

8.1. Service Definition Facial Image Acquisition System 66

8.2. Service Definition Basic Facial Image Acquisition System 73

8.3. Service Definition Facial Image Delivery System 78

8.4. Service Definition Fingerprint Acquisition 82

8.5. Service Definition Rolled Fingerprint Acquisition 87

8.6. Service Definition for Self-Service System 91

List of Abbreviations 98

Bibliography 99

<!-- page: 3 -->

# List of Figures

2.1. Client-Side Process 2

7.1. HLBS Architecture 63

7.2. Architecture via TCP/IP 64

7.3. Architecture via USB 65

<!-- page: 4 -->

# 1. Volume High Level Biometric Services

This Technical Guideline specifies a web service called High Level Biometric Services (HLBS) that provides a high level interface for executing and visualising biometric services.

The BSI TR-03121-3 defines workflows for some standard scenarios in public sector applications. Due to limitations of Biometric Application Programming Interface (BioAPI) 2.0, the graphical user interfaces (GUIs) for these workflows are usually implemented directly in the Biometric Service Providers (BSPs), which make a seamless integration into the application impossible. BioAPI 2.1 introduces so called BioGUI callbacks, which allow the transfer of process information (e.g. live images, process states, ...) but implementing these callbacks in the application proved to be very tedious.

The goal of this document is to provide a high-level webservice interface that reduces the programming effort to integrate the visualisation of status information and the interaction with biometric workflows into applications. The interface is explicitly designed to be independent of the BioAPI standard in terms of terminology and functionality so that webservice implementations are not bound to the BioAPI standard.

<!-- page: 5 -->

## 2. Architecture for Biometric Applications

## 2.1. Client-Server Architecture

To separate responsibilities and increase flexibility, a client-server approach is introduced in this Technical Guideline. While the server side is responsible for implementing the specific biometric workflow and the communication with biometric devices, the client side is responsible for displaying the workflow feedback and providing possibilities for the user to interact with the service. The client does not need to care about the exact process behind a service, so that there is a clear separation between user interface and workflow. This allows a very flexible and seamless integration of the same biometric process into different applications.

In this Technical Guideline the term "biometric service" refers to the general process to accomplish a certain biometric task. For example one such process for fingerprint enrolment could be to capture the fingerprints, do quality computations and repeat the capturing up to three times if the quality criteria are not met. It is important to note that these processes can greatly be influenced by the available biometric devices. If a 4-finger scanner is available, the process to capture the fingerprints would be a standard 4-4-2 approach. If only a 1-finger scanner is available each finger has to be captured separately. So, although the general process stays the same, details can change depending on the used device. This is why in the following we need to select service-device-combinations instead of only selecting services. Of course, it is possible though that some services do not need devices at all (e.g. a simple face image comparison service), so the device-selection might be optional for some services.

The server provides a list of service-device-descriptions out of which the client can choose the one that is most appropriate for him. Each description is detailed enough to provide enough information for the application programmer in order to design it's user interface without knowing the exact logic behind the process. The description is standardized through an XML schema so that the application can even analyse the description to automatically adjust the user interface.

Each service allows interaction with so called user commands. In the feedback loop the service provides information about which user commands are allowed to be signalled at the moment and which are not. The application can reflect that by enabling/disabling the corresponding buttons for example.

After the service execution has finished, one or more results can be retrieved from the service. The service description lists all generated results so that the application knows beforehand which results can be expected.

![Figure](images/image_000001_873ce1adcd4180af.png)

Figure 2.1 visualises the service execution process from the client side. After a service-device-combination is reserved for use, it can be configured and started. The client processes the service feedback in a loop and updates the user interface accordingly. If a user command should be signalled (e.g. because the user clicked a button), the client sends an appropriate message to the server. After the service execution has finished, the client fetches the results and releases the acquired service-device-combination.

<!-- page: 6 -->

# 3. Document Overview

## 3.1. Terminology

The key words "REQUIRED", "SHALL", "SHALL NOT", "SHOULD", "SHOULD NOT", "RECOMMENDED", "MAY", and "OPTIONAL" in this document are to be interpreted as described in [BIB_RFC2119].

## 3.2. Naming Conventions

### 3.2.1. Multiplicity

Generally, XML elements and attributes listed in this document are required, i.e. the respective parent element SHALL contain exactly one such element. Elements and attributes that deviate from this baseline are denoted in this document by a symbol which is appended to the element/attribute name. The symbols are listed in ▶Table 3.1.

<table><tr><td>Appended Symbol</td><td>Meaning</td></tr><tr><td>?</td><td>Zero or one</td></tr><tr><td>*</td><td>Zero or more</td></tr><tr><td>+</td><td>One or more</td></tr></table>

Table 3.1 Multiplicity Symbols

### 3.2.2. SOAP Interfaces

All operations of this interface follow the request/response model, i.e., communication is initiated by the client by sending a Simple Object Access Protocol (SOAP) message to the server (request). For each request, the server replies with a SOAP message containing the result of the requested operation (response) or, in case of error, a fault.

The body of each SOAP message consists of a single part which is named according to the corresponding operation. For requests, the part name is identical to the name of the operation. For responses, the part name is identical to the name of the operation plus the suffix "Response" (see ▶Table 3.2).

<table><tr><td>Message Type</td><td>Part Name</td></tr><tr><td>Request</td><td></td></tr><tr><td>Response</td><td></td></tr></table>

Table 3.2 Naming Conventions for SOAP Messages

Example: Naming Convention

• Operation: getAllServices

- Request: getAllServices

• Response: getAllServicesResponse

Both request and response elements exclusively contain zero or more child elements according to the detailed description in this guideline. They do not carry any attributes.

<!-- page: 7 -->

# 3.3. Namespaces

<table><tr><td>Prefix</td><td>Description</td><td>URI</td></tr><tr><td>h1bs</td><td>HLBS</td><td>http://trbio.bsi.bund.de/hlbs/1</td></tr><tr><td>xsd</td><td>XML Schema</td><td>http://www.w3.org/2001/XMLSchema</td></tr></table>

Table 3.3 Namespaces

# 3.4. XML Schema and Web Service Definition

The following XML Schema Definition (.xsd) and Web Service Definition (.wsd1) files are provided with this Technical Guideline in the current version 1v1:

<table><tr><td>File</td><td>Description</td></tr><tr><td>HLBS1v1 .wsd1</td><td>HLBS web service definition (▶Chapter 5)</td></tr><tr><td>hlbs_service1v1 .xsd</td><td>XML Schema Definition for service descriptions (▶Section 5.5)</td></tr></table>

Table 3.4 XML Schema and Web Service Definition

Both files can be found in TR-03121 XML Schema.

# 3.5. Interoperability

To ensure trouble-free interoperability between different SOAP implementations, both client and server implementations SHOULD fulfil the WS-I Basic Profile 1.1.

<!-- page: 8 -->

# 4. Interface Overview

## 4.1. High-Level Biometric Services

### 4.1.1. Objective

The HLBS interface provides execution and feedback delivery of biometric services.

### 4.1.2. Service and Device Management

- The function >getAllServices provides a list of all biometric services that are available on the server. For each biometric service there is a list of available devices provided.

- The function >getServiceDescription provides an XML description of a service-device-combination describing the supported configuration, feedback elements, user commands and results. The XML schema is described in Section 5.5.

### 4.1.3. Service Execution

- The function >acquireService reserves a service-device-combination for use. The function returns a session handle which SHALL be used by the client in subsequent calls. The client MAY provide his own session id to the function.

- The service-device-combination MAY be configured by calling >configureService.

- The function >beginServiceExecution starts the service execution and returns the initial feedback which SHOULD be used by the client to initialize the GUI.

- The client SHOULD inform the server that client-side processing has finished by calling >endServiceExecution.

- The client SHALL release the service-device-combination by calling >releaseService.

### 4.1.4. Service Execution Feedback and Results

- The function >getServiceFeedback provides the next available feedback elements

- The client MAY signal user commands by calling the function >signalUserCommand.

- The function >getResults returns the final results generated by the service execution. It SHALL be called after the service execution has been finished or cancelled.

## 4.2. Error Handling

If errors occur during processing of a web service request, a SOAP fault is generated according to the SOAP 1.1 specification. SOAP faults are comparable to exceptions in programming languages such as C++, C# or Java insofar as they allow reporting of errors without the need to account for error codes in function signatures.

SOAP faults are returned in place of the SOAP response. Depending on the type of an error, the fault message MAY contain additional information about the error. The faults that are specific to the web services in this document are specified in the respective chapters and listed with every function that MAY generate them. Faults originating from other causes such as network connection problems or validation errors are beyond the scope of this document as they depend on the specific SOAP implementation.

<!-- page: 9 -->

# 5. High Level Biometric Services API

The HLBS Application Programming Interface (API) contains functions to execute and visualize biometric services. The client defines the User Interface (UI) layout and updates it with the feedback it gets from the server. The server implements the process/workflow and continuously delivers feedback about the process state to the client. User interaction is supported by signalling user commands to the server.

The definitions of the HLBS API are provided in HLBS1v1.wsd1. The schema for the service-device description is provided in hlbs_service1v1.xsd.

A complete example can be found in ▶Section 6.1.

## 5.1. Namespaces

The elements of the server- and client-side APIs and the service-device descriptions are members of the namespace http://trbio.bsi.bund.de/hlbs/1, which is aliased by h1bs.

## 5.2. Data Types

In addition to simple XSD types, the SOAP interface uses custom data types, which are described in the following.

### 5.2.1. ServiceType

Represents the type of task a biometric service provides. Each service is bound to exactly one service type. Derived from xsd:string.

#### 5.2.1.1. Values

<table><tr><td>Value</td><td>Description</td></tr><tr><td>enrolment</td><td>The service is used for enrolment.</td></tr><tr><td>verification</td><td>The service is used for verification.</td></tr><tr><td>identification</td><td>The service is used for identification.</td></tr><tr><td>comparison</td><td>The service is used for comparison of two biometric templates.</td></tr><tr><td>other</td><td>The service is used for another purpose.</td></tr></table>

Table 5.1 ServiceType Values

#### 5.2.1.2. WSDL Definition

```xml
<simpleType name="ServiceType">
    <restriction base="xsd:string">
    <enumeration value="enrolment"/>
    <enumeration value="verification"/>
    <enumeration value="identification"/>
    <enumeration value="comparison"/>
    <enumeration value="other"/>
    </restriction>
</simpleType>
```

<!-- page: 10 -->

# 5.2.2. BiometricType

Represents the type of a biometric modality. Derived from xsd:string.

## 5.2.2.1. Values

<table><tr><td>Value</td><td>Description</td></tr><tr><td>finger</td><td>Fingerprint</td></tr><tr><td>face</td><td>Face</td></tr><tr><td>iris</td><td>Iris</td></tr><tr><td>vein</td><td>Vein</td></tr><tr><td>signature</td><td>Signature</td></tr><tr><td>gait</td><td>Gait</td></tr><tr><td>retina</td><td>Retina Scan</td></tr><tr><td>hand-geom</td><td>Geometry of hand</td></tr><tr><td>voice</td><td>Voice</td></tr><tr><td>palm</td><td>Palm</td></tr><tr><td>other</td><td>Other modality</td></tr></table>

Table 5.2 BiometricType Values

## 5.2.2.2. WSDL Definition

```xml
<simpleType name="BiometricType">
    <restriction base="xsd:string">
    <enumeration value="finger"/>
    <enumeration value="face"/>
    <enumeration value="iris"/>
    <enumeration value="vein"/>
    <enumeration value="signature"/>
    <enumeration value="gait"/>
    <enumeration value="retina"/>
    <enumeration value="hand-geom"/>
    <enumeration value="voice"/>
    <enumeration value="palm"/>
    <enumeration value="other"/>
</restriction>
</simpleType>
```

# 5.2.3. FeedbackStatus

Represents the type of the service execution status. Derived from xsd:string.

## 5.2.3.1. Values

<table><tr><td>Value</td><td>Description</td></tr><tr><td>not-started</td><td>The service has not been started yet.</td></tr><tr><td>running</td><td>The service is running.</td></tr><tr><td>waiting-for-input</td><td>The service is waiting for user input to decide how to continue.</td></tr><tr><td>finished</td><td>The service has finished.</td></tr><tr><td>cancelled</td><td>The service was cancelled.</td></tr></table>

Table 5.3 FeedbackStatus Values

<!-- page: 11 -->

# 5.2.3.2. WSDL Definition

```xml
<simpleType name="FeedbackStatus">
<restriction base="xsd:string">
    <enumeration value="not-started"/>
    <enumeration value="running"/>
    <enumeration value="waiting-for-input"/>
    <enumeration value="finished"/>
    <enumeration value="cancelled"/>
</restriction>
</simpleType>
```

# 5.2.4. UserCommandStatus

Specifies whether a user command is allowed to be signalled at the moment or not. User interfaces SHOULD disable/enable the buttons bound to the corresponding user commands based on this status. Derived from xsd:string.

## 5.2.4.1. Values

<table><tr><td>Value</td><td>Description</td></tr><tr><td>allowed</td><td>The user command is allowed to be fired.</td></tr><tr><td>not-allowed</td><td>The user command is not allowed to be fired.</td></tr></table>

Table 5.4 UserCommandStatus Values

## 5.2.4.2. WSDL Definition

```xml
<simpleType name="UserCommandStatus">
    <restriction base="xsd:string">
    <enumeration value="allowed"/>
    <enumeration value="not-allowed"/>
    </restriction>
</simpleType>
```

## 5.2.5. Iso19794FingerImpression

Represents the impression type as specified in [BIB_ISO_FINGER] (e.g. finger or palm). Derived from xsd:unsignedInt.

### 5.2.5.1. Format Restrictions

The impression type according to [BIB_ISO_FINGER] (e.g. finger or palm) is specified as an unsigned integer where the following values are allowed:

<table><tr><td>Impression Code</td><td>Description</td></tr><tr><td>0</td><td>Live-scan plain</td></tr><tr><td>1</td><td>Live-scan rolled</td></tr><tr><td>2</td><td>Nonlive-scan plain</td></tr><tr><td>3</td><td>Nonlive-scan rolled</td></tr><tr><td>4</td><td>Latent impression</td></tr><tr><td>5</td><td>Latent tracing</td></tr><tr><td>6</td><td>Latent photo</td></tr><tr><td>7</td><td>Latent lift</td></tr><tr><td>8</td><td>Live-scan swipe</td></tr></table>

<!-- page: 12 -->

<table><tr><td>Impression Code</td><td>Description</td></tr><tr><td>9</td><td>Live-scan vertical roll</td></tr><tr><td>10</td><td>Live-scan palm</td></tr><tr><td>11</td><td>Nonlive-scan palm</td></tr><tr><td>12</td><td>Latent palm impression</td></tr><tr><td>13</td><td>Latent palm tracing</td></tr><tr><td>14</td><td>Latent palm photo</td></tr><tr><td>15</td><td>Latent palm lift</td></tr><tr><td>20</td><td>Reserved for future use</td></tr><tr><td>21</td><td>Reserved for future use</td></tr><tr><td>22</td><td>Reserved for future use</td></tr><tr><td>23</td><td>Reserved for future use</td></tr><tr><td>24</td><td>Live-scan optical contactless plain</td></tr><tr><td>25</td><td>Reserved for future use</td></tr><tr><td>26</td><td>Reserved for future use</td></tr><tr><td>27</td><td>Reserved for future use</td></tr><tr><td>28</td><td>Other</td></tr><tr><td>29</td><td>Unknown</td></tr></table>

Table 5.5 Iso19794FingerImpression Format Restrictions

# 5.2.5.2. WSDL Definition

```xml
<simpleType name="Iso19794FingerImpression">
    <restriction base="xsd:unsignedInt">
    <pattern value="[0-9]|1[0-5]|2[0-9]"/>
    </restriction>
</simpleType>
```

# 5.2.6. Iso19794FingerCode

A code as defined in [BIB_ISO_FINGER] (e.g. finger or palm). Derived from xsd:unsignedInt.

## 5.2.6.1. Format Restrictions

The code is specified as an unsigned integer where the following values are allowed according to [BIB_ISO_FINGER]:

<table><tr><td>Finger Code</td><td>Finger/Palm Position</td></tr><tr><td>0</td><td>Unknown</td></tr><tr><td>1</td><td>Right thumb</td></tr><tr><td>2</td><td>Right index finger</td></tr><tr><td>3</td><td>Right middle finger</td></tr><tr><td>4</td><td>Right ring finger</td></tr><tr><td>5</td><td>Right little finger</td></tr><tr><td>6</td><td>Left thumb</td></tr><tr><td>7</td><td>Left index finger</td></tr></table>

<!-- page: 13 -->

<table><tr><td>Finger Code</td><td>Finger/Palm Position</td></tr><tr><td>8</td><td>Left middle finger</td></tr><tr><td>9</td><td>Left ring finger</td></tr><tr><td>10</td><td>Left little finger</td></tr><tr><td>13</td><td>Plain right four fingers</td></tr><tr><td>14</td><td>Plain left four fingers</td></tr><tr><td>15</td><td>Plain thumbs (2)</td></tr><tr><td>20</td><td>Unknown palm</td></tr><tr><td>21</td><td>Right full palm</td></tr><tr><td>22</td><td>Right writer&#x27;s palm</td></tr><tr><td>23</td><td>Left full palm</td></tr><tr><td>24</td><td>Left writer&#x27;s palm</td></tr><tr><td>25</td><td>Right lower palm</td></tr><tr><td>26</td><td>Right upper palm</td></tr><tr><td>27</td><td>Left lower palm</td></tr><tr><td>28</td><td>Left upper palm</td></tr><tr><td>29</td><td>Right other</td></tr><tr><td>30</td><td>Left other</td></tr><tr><td>31</td><td>Right interdigital</td></tr><tr><td>32</td><td>Right thenar</td></tr><tr><td>33</td><td>Right hypothenar</td></tr><tr><td>34</td><td>Left interdigital</td></tr><tr><td>35</td><td>Left hemar</td></tr><tr><td>36</td><td>Left hypothenar</td></tr><tr><td>40</td><td>Right index and middle</td></tr><tr><td>41</td><td>Right middle and ring</td></tr><tr><td>42</td><td>Right ring and little</td></tr><tr><td>43</td><td>Left index and middle</td></tr><tr><td>44</td><td>Left middle and ring</td></tr><tr><td>45</td><td>Left ring and little</td></tr><tr><td>46</td><td>Right index and left index</td></tr><tr><td>47</td><td>Right index and middle and ring</td></tr><tr><td>48</td><td>Right middle and ring and little</td></tr><tr><td>49</td><td>Left index and middle and ring</td></tr><tr><td>50</td><td>Left middle and ring and little</td></tr></table>

Table 5.6 Iso19794FingerCode Format Restrictions

# 5.2.6.2. WSDL Definition

<simpleType name="Iso19794FingerCode">
<restriction base="xsd:unsignedInt">

<!-- page: 14 -->

```xml
<pattern value="[0-9]|10|1[3-5]|2[0-9]|3[0-6]|4[0-9]|50"/>
</restriction>
</simpleType>
```

# 5.2.7. Iso19794FaceImageCode

Represents a face image code in the format specified in [BIB_ISO_FACE]. Derived from xsd:unsignedInt.

## 5.2.7.1. Format Restrictions

The face code is specified as an unsigned integer between 0 and 255 with the following meanings:

<table><tr><td>Face Image Code</td><td>Description</td></tr><tr><td>0</td><td>Basic face image</td></tr><tr><td>1</td><td>Full frontal image</td></tr><tr><td>2</td><td>Token frontal image</td></tr><tr><td>3</td><td>Post-processed frontal image</td></tr><tr><td>4-127</td><td>Reserved by SC 37 for future use</td></tr><tr><td>128</td><td>Basic 3D face image</td></tr><tr><td>129</td><td>Full frontal 3D face image</td></tr><tr><td>130</td><td>Token frontal 3D face image</td></tr><tr><td>131-255</td><td>Reserved by SC 37 for future use</td></tr></table>

Table 5.7 Iso19794FaceImageCode Format Restrictions

## 5.2.7.2. WSDL Definition

```xml
<simpleType name="Iso19794FaceImageCode">
    <restriction base="xsd:unsignedInt">
    <minInclusive value="0"/>
    <maxInclusive value="255"/>
    </restriction>
</simpleType>
```

# 5.2.8. Iso19794IrisImageCode

Represents an iris code in the format specified in [BIB_ISO_IRIS]. Derived from xsd:unsignedInt.

## 5.2.8.1. Format Restrictions

The iris code is specified as an unsigned integer between 0 and 2 with the following meanings:

<table><tr><td>Iris Image Code</td><td>Description</td></tr><tr><td>θ</td><td>Unknown</td></tr><tr><td>1</td><td>Right iris</td></tr><tr><td>2</td><td>Left iris</td></tr></table>

Table 5.8 Iso19794IrisImageCode Format Restrictions

## 5.2.8.2. WSDL Definition

```xml
<simpleType name="Iso19794IrisImageCode">
    <restriction base="xsd:unsignedInt">
    <minInclusive value="0"/>
    <maxInclusive value="2"/>
    </restriction>
```

<!-- page: 15 -->

</simpleType>

# 5.2.9. DataFrame

Represents an identifier for a data format. Derived from xsd:string.

## 5.2.9.1. Format Restrictions

The data format is represented as a non-empty string. The following values SHOULD be supported by the implementation.

<table><tr><td>Data Format String</td><td>Description</td></tr><tr><td>data_format_not_set</td><td>Dataformat was not set</td></tr><tr><td>opaque</td><td>Opaque data format which can be used when the real data format is unknown or unimportant.</td></tr><tr><td>iso19794_2</td><td>Finger minutiae according to [BIB_ISO_MINUTIAE]</td></tr><tr><td>iso19794_4</td><td>Finger image according to [BIB_ISO_FINGER]</td></tr><tr><td>iso19794_5</td><td>Face image according to [BIB_ISO_FACE]</td></tr><tr><td>icao_lds_dg1</td><td>ICAO LDS datagroup 1</td></tr><tr><td>icao_lds_dg2</td><td>ICAO LDS datagroup 2 (face image)</td></tr><tr><td>icao_lds_dg3</td><td>ICAO LDS datagroup 3 (fingerprint images)</td></tr><tr><td>icao_lds_dg4</td><td>ICAO LDS datagroup 4 (iris images)</td></tr><tr><td>icao_lds_dg5</td><td>ICAO LDS datagroup 5</td></tr><tr><td>icao_lds_dg6</td><td>ICAO LDS datagroup 6</td></tr><tr><td>icao_lds_dg7</td><td>ICAO LDS datagroup 7 (signature)</td></tr><tr><td>icao_lds_dg8</td><td>ICAO LDS datagroup 8</td></tr><tr><td>icao_lds_dg9</td><td>ICAO LDS datagroup 9</td></tr><tr><td>icao_lds_dg10</td><td>ICAO LDS datagroup 10</td></tr><tr><td>icao_lds_dg11</td><td>ICAO LDS datagroup 11</td></tr><tr><td>icao_lds_dg12</td><td>ICAO LDS datagroup 12</td></tr><tr><td>icao_lds_dg13</td><td>ICAO LDS datagroup 13</td></tr><tr><td>icao_lds_dg14</td><td>ICAO LDS datagroup 14</td></tr><tr><td>icao_lds_dg15</td><td>ICAO LDS datagroup 15</td></tr><tr><td>icao_lds_dg16</td><td>ICAO LDS datagroup 16</td></tr><tr><td>wsq</td><td>Image in WSQ format</td></tr><tr><td>bmp</td><td>Image in BMP format</td></tr><tr><td>jpeg</td><td>Image in JPEG format</td></tr><tr><td>jpeg2000</td><td>Image in JPEG2000 format</td></tr><tr><td>png</td><td>Image in PNG format</td></tr><tr><td>rgb</td><td>Image in RGB format</td></tr><tr><td>tiff</td><td>Image in TIFF format</td></tr><tr><td>yuv422</td><td>Image in YUV422 format</td></tr><tr><td>bioapi_bir</td><td>BioAPI 2.0 Biometric Information Record</td></tr><tr><td>ansi_nist_itl</td><td>ANSI/NIST ITL container</td></tr></table>

<!-- page: 16 -->

<table><tr><td>Data Format String</td><td>Description</td></tr><tr><td>bit</td><td>CBEFF Biometric Information Template</td></tr></table>

Table 5.9 DataFormat Format Restrictions

# 5.2.9.2. WSDL Definition

```xml
<simpleType name="DataFormat">
    <restriction base="xsd:string">
    <minLength value="1"/>
    <maxLength value="255"/>
    </restriction>
</simpleType>
```

# 5.2.10. ApplicationProfile

Represents an Application Profile of the TR-03121 Part 3. It is hereby defined which requirements (e.g. regarding quality thresholds, data formats, compression or processes) apply to a generalised HLBS service where the Application Profile is configurable. A generalised system using HLBS MAY not support all Application Profiles (e.g. because the system is only used in specific contexts or the system uses a different modality than used within the Application Profile). Derived from xsd:string.

## 5.2.10.1. Format Restrictions

The application profile is represented as a non-empty string. Whether a service definition SHALL support a specific Application Profile, is defined in the respective service definition itself.

<table><tr><td>Data Format String</td><td>Description</td></tr><tr><td>BCL_ManualBorderControl</td><td>Volume BCL, Application Profile Manual Border Control</td></tr><tr><td>BCL_SemiMobileManualBorderControl</td><td>Volume BCL, Application Profile Semi-Mobile Manual Border Control</td></tr><tr><td>BCL_SelfServiceSystem</td><td>Volume BCL, Application Profile Self-Service System</td></tr><tr><td>GID_UnsupervisedSelfServiceFacialImageAcquisitionSystem</td><td>Volume GID, Application Profile Unsupervised Self-Service Facial Image Acquisition System</td></tr><tr><td>GID_SupervisedFacialImageAcquisitionSystem</td><td>Volume GID, Application Profile Supervised Facial Image Acquisition System</td></tr><tr><td>GID_SupervisedBasicFacialImageAcquisitionSystem</td><td>Volume GID, Application Profile Supervised Basic Facial Image Acquisition System</td></tr><tr><td>GID_UnsupervisedSelfServiceFingerprintAcquisitionSystem</td><td>Volume GID, Application Profile Unsupervised Self-Service Fingerprint Acquisition System</td></tr><tr><td>GID_SupervisedFingerprintAcquisition</td><td>Volume GID, Application Profile Supervised Fingerprint Acquisition</td></tr><tr><td>ARE_ArrivalAttestationDocument</td><td>Volume ARE, Application Profile Arrival Attestation Document</td></tr></table>

<!-- page: 17 -->

<table><tr><td>Data Format String</td><td>Description</td></tr><tr><td>ARE_ArrivalAttestationDocumentInSpecialSituations</td><td>Volume ARE, Application Profile Arrival Attestation Document in Special Situations</td></tr><tr><td>IMA_MultiModalProcessingImmigrationAuthoritiesEES</td><td>Volume IMA, Application Profile Multimodal Processing in Immigration Authorities for EES</td></tr><tr><td>IMA_MultiModalProcessingImmigrationAuthoritiesSIS</td><td>Volume IMA, Application Profile Multimodal Processing in Immigration Authorities for SIS</td></tr></table>

Table 5.10 DataFormat Format Restrictions

# 5.2.10.2. WSDL Definition

```xml
<simpleType name="DataFormat">
    <restriction base="xsd:string">
    <minLength value="1"/>
    <maxLength value="255"/>
    </restriction>
</simpleType>
```

# 5.2.11. DeviceInformation

Contains information about a biometric device.

## 5.2.11.1. Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>id</td><td>xsd:stringUnique ID of this device.</td></tr><tr><td>vendor</td><td>xsd:stringThe name of the device vendor.</td></tr><tr><td>name</td><td>xsd:stringThe name of the device.</td></tr><tr><td>version?</td><td>xsd:stringThe version of the device (if available).</td></tr><tr><td>firmwareVersion?</td><td>xsd:stringThe firmware version used in the device (if available).</td></tr><tr><td>deviceID?</td><td>xsd:stringThe internal id of the device, e.g. the serial number (if available).</td></tr><tr><td>biometricType</td><td>▶hlbs:BiometricType?The biometric modality this device can capture (if available).</td></tr><tr><td>properties</td><td>▶hlbs:KeyValueThe specific properties of the device.</td></tr></table>

Table 5.11 DeviceInformation Elements

## 5.2.11.2. WSDL Definition

```xml
<complexType name="DeviceInformation">
    <sequence>
    <element name="id" type="xsd:string" minOccurs="1" maxOccurs="1"/>
```

<!-- page: 18 -->

```xml
<element name="vendor" type="xsd:string" minOccurs="1" maxOccurs="1"/>
<element name="name" type="xsd:string" minOccurs="1" maxOccurs="1"/>
<element name="version" type="xsd:string" minOccurs="0" maxOccurs="1" nllable="true"/>
<element name="firmwareVersion" type="xsd:string" minOccurs="0" maxOccurs="1" nllable="true"/>
<element name="deviceID" type="xsd:string" minOccurs="0" maxOccurs="1" nllable="true"/>
<element name="biometricType" type="hlbs:BiometricType" minOccurs="0" maxOccurs="1"
nillable="true"/>
<element name="properties" type="hlbs:KeyValue" minOccurs="0" maxOccurs="unbounded"
nillable="true"/>
</sequence>
</complexType>
```

# 5.2.12. ServiceInformation

Contains information about a biometric service.

## 5.2.12.1. Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>id</td><td>xsd:stringUnique ID of this service.</td></tr><tr><td>type</td><td>»hlbs:ServiceTypeThe type of purpose this service can be used for.</td></tr><tr><td>vendor</td><td>xsd:stringThe vendor of the service.</td></tr><tr><td>name</td><td>xsd:stringThe name of the service.</td></tr><tr><td>version?</td><td>xsd:stringThe version of the service (if available).</td></tr><tr><td>devices*</td><td>»hlbs:DeviceInformationA list of devices which are connected and can be used in combination with this service. MAY be empty if no devices are connected or when the service doesn&#x27;t need any devices for its functionality.</td></tr></table>

Table 5.12 ServiceInformation Elements

## 5.2.12.2. WSDL Definition

```xml
<complexType name="ServiceInformation">
    <sequence>
    <element name="id" type="xsd:string" minOccurs="1" maxOccurs="1"/>
    <element name="type" type="hbls:ServiceType" minOccurs="1" maxOccurs="1"/>
    <element name="vendor" type="xsd:string" minOccurs="1" maxOccurs="1"/>
    <element name="name" type="xsd:string" minOccurs="1" maxOccurs="1"/>
    <element name="version" type="xsd:string" minOccurs="0" maxOccurs="1" nillable="true"/>
    <element name="devices" type="hlbs:DeviceInformation" minOccurs="0" maxOccurs="unbounded"/>
</sequence>
</complexType>
```

# 5.2.13. BiometricImpression

Contains the description of a biometric impression type. It can be used to distinguish between "plain" and "rolled" fingerprint captures for example. At the moment only finger impression types are supported.

<!-- page: 19 -->

# 5.2.13.1. Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>fingerImpression</td><td>▶hlbs:Iso19794FingerImpressionRepresents an impression type according to [BIB_ISO_FINGER]</td></tr></table>

Table 5.13 BiometricImpression Elements

# 5.2.13.2. WSDL Definition

```xml
<complexType name="BiometricImpression">
    <choice>
    <element name="fingerImpression" type="hlbs:Iso19794FingerImpression" minOccurs="1" maxOccurs="1"/>
    </choice>
    </complexType>
```

# 5.2.14. BiometricCode

Contains the description of a biometric modality. This could be, for example, the specific finger code of a finger which is shown in an image or the description of which kind of facial image should be enrolled.

## 5.2.14.1. Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>fingerCode</td><td>»hlbs:Iso19794FingerCodeRepresents a finger or palm code according to [BIB_ISO_FINGER]</td></tr><tr><td>faceImageCode</td><td>»hlbs:Iso19794FaceImageCodeRepresents a face image code according to [BIB_ISO_FACE]</td></tr><tr><td>irisCode</td><td>»hlbs:Iso19794IrisImageCodeRepresents an iris image code according to [BIB_ISO_IRIS]</td></tr></table>

Table 5.14 BiometricCode Elements

## 5.2.14.2. WSDL Definition

```xml
<complexType name="BiometricCode">
    <choice>
    <element name="fingerCode" type="hlbs:Iso19794FingerCode" minOccurs="1" maxOccurs="1"/>
    <element name="faceImageCode" type="hlbs:Iso19794FaceImageCode" minOccurs="1" maxOccurs="1"/>
    <element name="irisCode" type="hlbs:Iso19794IrisImageCode" minOccurs="1" maxOccurs="1"/>
    </choice>
</complexType>
```

# 5.2.15. BiometricCodeList

Contains a list of biometric codes. Can be used for example to represent an arbitrary combination of single fingers. Although it is theoretically possible to mix modalities in this list (e.g. finger and iris), this SHOULD be avoided if possible.

## 5.2.15.1. Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>values*</td><td>»hlbs:BiometricCodeList of biometric codes.</td></tr></table>

Table 5.15 BiometricCodeList Elements

<!-- page: 20 -->

# 5.2.15.2. WSDL Definition

```xml
<complexType name="BiometricCodeList">
    <sequence>
    <element name="values" type="hlbs:BiometricCode" minOccurs="0" maxOccurs="unbounded"/>
    </sequence>
</complexType>
```

# 5.2.16. StringList

Represents a list of strings.

## 5.2.16.1. Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>items*</td><td>xsd:stringThe items of the string list.</td></tr></table>

Table 5.16 StringList Elements

## 5.2.16.2. WSDL Definition

```xml
<complexType name="StringList">
    <sequence>
    <element name="values" type="xsd:string" minOccurs="0" maxOccurs="unbounded"/>
    </sequence>
</complexType>
```

# 5.2.17. UserCommandInfo

Contains information about the current state of a user command. It indicates whether a specific user command can be signalled at the moment (allowed) or not (not-allowed). This information SHOULD be used by the user interface to disable/enable the button/element associated with the command.

## 5.2.17.1. Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>userCommandId</td><td>xsd:stringThe ID of the user command.</td></tr><tr><td>status</td><td>▶h1bs:UserCommandStatusThe current status of the user command.</td></tr></table>

Table 5.17 UserCommandInfo Elements

## 5.2.17.2. WSDL Definition

```xml
<complexType name="UserCommandInfo">
    <sequence>
    <element name="userCommandId" type="xsd:string" minOccurs="1" maxOccurs="1"/>
    <element name="status" type="hIbs:UserCommandStatus" minOccurs="1" maxOccurs="1"/>
    </sequence>
</complexType>
```

# 5.2.18. Image

Represents an image.

<!-- page: 21 -->

# 5.2.18.1. Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>imageData</td><td>xsd:base64BinaryThe image data.</td></tr><tr><td>format?</td><td>▶hlbs:DataFormatThe image format (if available).</td></tr><tr><td>width?</td><td>xsd:intThe width of the image (if available).</td></tr><tr><td>height?</td><td>xsd:intThe height of the image (if available).</td></tr><tr><td>biometricCodeList?</td><td>▶hlbs:BiometricCodeListA list of biometric codes representing what is shown in the image (if available).</td></tr><tr><td>biometricImpression?</td><td>▶hlbs:BiometricImpressionA biometric impression type describing the type of the image (e.g. &quot;plain&quot; or &quot;rolled&quot; - only if available).</td></tr><tr><td>imageRegion*</td><td>▶hlbs:ImageRegionRegion(s) within the image.</td></tr><tr><td>xmlParameter?</td><td>xsd:stringApplication specific metadata for the given image.</td></tr></table>

Table 5.18 Image Elements

# 5.2.18.2. WSDL Definition

```xml
<complexType name="Image">
    <sequence>
    <element name="imageData" type="xsd:base64Binary" minOccurs="1" maxOccurs="1" nillable="true"/>
    <element name="format" type="hlbs:DataFormat" minOccurs="0" maxOccurs="1" nillable="true"/>
    <element name="width" type="xsd:int" minOccurs="0" maxOccurs="1" nillable="true"/>
    <element name="height" type="xsd:int" minOccurs="0" maxOccurs="1" nillable="true"/>
    <element name="biometricCodeList" type="hlbs:BiometricCodeList" minOccurs="0" maxOccurs="1" nillable="true"/>
    <element name="biometricImpression" type="hlbs:BiometricImpression" minOccurs="0" maxOccurs="1" nillable="true"/>
    <element name="imageRegion" type="hlbs:ImageRegion" minOccurs="0" maxOccurs="unbounded" nillable="true"/>
    <element name="xmlParameter" type="xsd:string" minOccurs="0" maxOccurs="1" nillable="true"/>
</sequence>
</complexType>
```

# 5.2.19. Point

Represents a point.

## 5.2.19.1. Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>x</td><td>xsd:intThe x-coordinate of the point.</td></tr><tr><td>y</td><td>xsd:intThe y-coordinate of the point.</td></tr></table>

Table 5.19 Point Elements

<!-- page: 22 -->

# 5.2.19.2. WSDL Definition

```xml
<complexType name="Point">
    <sequence>
    <element name="x" type="xsd:int" minOccurs="1" maxOccurs="1"/>
    <element name="y" type="xsd:int" minOccurs="1" maxOccurs="1"/>
    <sequence>
    </complexType>
```

# 5.2.20. ImageRegion

Represents a rectangular region within an image.

## 5.2.20.1. Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>p1</td><td>▶h1bs:PointThe top left point of an rectangular region within an image.</td></tr><tr><td>p2</td><td>▶h1bs:PointThe bottom right point of an rectangular region within an image.</td></tr></table>

Table 5.20 Image Elements

## 5.2.20.2. WSDL Definition

```xml
<complexType name="ImageRegion">
    <sequence>
    <element name="p1" type="h1bs:Point" minOccurs="1" maxOccurs="1"/>
    <element name="p2" type="h1bs:Point" minOccurs="1" maxOccurs="1"/>
    <sequence>
    </complexType>
</complexType>
```

## 5.2.21. ImageList

Represents a list of images.

### 5.2.21.1. Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>images*</td><td>▶h1bs:ImageThe sequence of images.</td></tr></table>

Table 5.21 ImageList Elements

### 5.2.21.2. WSDL Definition

```xml
<complexType name="ImageList">
    <sequence>
    <element name="images" type="h1bs:Image" minOccurs="0" maxOccurs="unbounded"/>
    </sequence>
</complexType>
```

## 5.2.22. Binary

Represents binary data.

<!-- page: 23 -->

# 5.2.22.1. Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>format</td><td>→h1bs:DataFormatThe dataformat of the binary data.</td></tr><tr><td>data</td><td>xsd:base64BinaryThe data.</td></tr></table>

Table 5.22 Binary Elements

# 5.2.22.2. WSDL Definition

```xml
<complexType name="Binary">
    <sequence>
    <element name="format" type="h1bs:DataFormat" minOccurs="1" maxOccurs="1"/>
    <element name="data" type="xsd:base64Binary" minOccurs="1" maxOccurs="1" nillable="true"/>
    </sequence>
</complexType>
```

# 5.2.23. KeyValue

Represents a key-value-pair. This element is used to describe and distinguish the different configuration, feedback and result values.

## 5.2.23.1. Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>key</td><td>xsd:stringThe unique identifier which specifies the key of the key-value-pair.</td></tr><tr><td>boolValue</td><td>xsd:booleanA bool value.</td></tr><tr><td>intValue</td><td>xsd:intAn integer value.</td></tr><tr><td>floatValue</td><td>xsd:floatA float value.</td></tr><tr><td>stringValue</td><td>xsd:stringA string value.</td></tr><tr><td>biometricImpressionValue</td><td>→h1bs:BiometricImpressionA biometric impression type value.</td></tr><tr><td>biometricCodeValue</td><td>→h1bs:BiometricCodeA biometric code value.</td></tr><tr><td>biometricCodeListValue</td><td>→h1bs:BiometricCodeListA biometric code list value.</td></tr><tr><td>imageValue</td><td>→h1bs:ImageAn image value.</td></tr><tr><td>dataFormatValue</td><td>→h1bs:DataFormatA data format value.</td></tr><tr><td>binaryValue</td><td>→h1bs:BinaryA binary value.</td></tr><tr><td>stringListValue</td><td>→h1bs:StringListA string list value.</td></tr></table>

<!-- page: 24 -->

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>imageListValue</td><td>▶hlbs:ImageListAn image list value.</td></tr></table>

Table 5.23 KeyValue Elements

# 5.2.23.2. WSDL Definition

```xml
<complexType name="KeyValue">
    <sequence>
    <element name="key" type="xsd:string" minOccurs="1" maxOccurs="1"/>
    <choice>
    <element name="boolValue" type="xsd:boolean" minOccurs="1" maxOccurs="1"/>
    <element name="intValue" type="xsd:int" minOccurs="1" maxOccurs="1"/>
    <element name="floatValue" type="xsd:float" minOccurs="1" maxOccurs="1"/>
    <element name="stringValue" type="xsd:string" minOccurs="1" maxOccurs="1" nillable="true"/>
    <element name="biometricImpressionValue" type="hlbs:BiometricImpression" minOccurs="1"
    maxOccurs="1" nillable="true"/>
    <element name="biometricCodeValue" type="hlbs:BiometricCode" minOccurs="1" maxOccurs="1"
    nillable="true"/>
    <element name="biometricCodeListValue" type="hlbs:BiometricCodeList" minOccurs="1" maxOccurs="1"
    nillable="true"/>
    <element name="imageValue" type="hlbs:Image" minOccurs="1" maxOccurs="1" nillable="true"/>
    <element name="dataFormatValue" type="hlbs:DataFormat" minOccurs="1" maxOccurs="1"
    nillable="true"/>
    <element name="binaryValue" type="hlbs:Binary" minOccurs="1" maxOccurs="1" nillable="true"/>
    <element name="stringListValue" type="hlbs:StringList" minOccurs="1" maxOccurs="1"
    nillable="true"/>
    <element name="imageListValue" type="hlbs:ImageList" minOccurs="1" maxOccurs="1" nillable="true"/>
    </choice>
</sequence>
</complexType>
```

## 5.2.24. UserCommand

Represents a user command, which can be signaled by the application. A user command MAY contain parameters which reveal further details about the command. It depends on the concrete service whether parameters for certain commands are supported or not.

### 5.2.24.1. Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>userCommandId</td><td>xsd:stringThe ID if the user command which is signalled.</td></tr><tr><td>parameters*</td><td>→hlbs:KeyValueA list of key-value-pairs describing further details about the command (OPTIONAL).</td></tr></table>

Table 5.24 UserCommand Elements

### 5.2.24.2. WSDL Definition

```xml
<complexType name="UserCommand">
    <sequence>
    <element name="userCommandId" type="xsd:string" minOccurs="1" maxOccurs="1"/>
    <element name="parameters" type="hlbs:KeyValue" minOccurs="0" maxOccurs="unbounded"/>
    </sequence>
</complexType>
```

<!-- page: 25 -->

# 5.2.25. Feedback

Represents the current state of the service execution including information about the user command states, live feedback and the general execution state. An implementation SHOULD only transfer feedback to the user that has changed since the last feedback delivery for performance reasons. However, it SHALL NOT lead to an error in the client if the server sends equal feedback elements in successive calls.

## 5.2.25.1. Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>status</td><td>▶h1bs:FeedbackStatusThe current state of the service execution (running, finished, cancelled, ...).</td></tr><tr><td>userCommands*</td><td>▶h1bs:UserCommandInfoA list of user command info which represent the current state of the user commands.</td></tr><tr><td>feedbackElements*</td><td>▶h1bs:KeyValueA list of feedback elements with live information about the service execution.</td></tr></table>

Table 5.25 Feedback Elements

## 5.2.25.2. WSDL Definition

```xml
<complexType name="Feedback">
    <sequence>
    <element name="status" type="h1bs:FeedbackStatus" minOccurs="1" maxOccurs="1"/>
    <element name="userCommands" type="h1bs:UserCommandInfo" minOccurs="0" maxOccurs="unbounded"/>
    <element name="feedbackElements" type="h1bs:KeyValue" minOccurs="0" maxOccurs="unbounded"/>
    </sequence>
</complexType>
```

## 5.2.26. Results

Represents the results of a service execution. Results can be retrieved as soon as the service execution has finished or was cancelled.

### 5.2.26.1. Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>resultElements*</td><td>h1bs:KeyValueA list of key-value-pairs representing the results of the service execution.</td></tr></table>

Table 5.26 Results Elements

### 5.2.26.2. WSDL Definition

```xml
<complexType name="Results">
    <sequence>
    <element name="resultElements" type="h1bs:KeyValue" minOccurs="0" maxOccurs="unbounded"/>
    </sequence>
</complexType>
```

## 5.3. Fault Types

This section specifies the SOAP faults that are specific to this SOAP API. No fault has any attributes.

### 5.3.1. InvalidId

Base type of other faults which are returned when an invalid id is specified in a call.

<!-- page: 26 -->

# 5.3.1.1. Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>id</td><td>xsd:stringThe value of the invalid id.</td></tr></table>

Table 5.27 InvalidId Elements

# 5.3.1.2. WSDL Definition

```xml
<complexType name="InvalidId">
    <sequence>
    <element name="id" type="xsd:string" minOccurs="1" maxOccurs="1"/>
    </sequence>
</complexType>
```

# 5.3.2. InvalidServiceId

Returned when no service with the given ID is found. Derived from hlbs:InvalidId.

## 5.3.2.1. Elements

None.

## 5.3.2.2. WSDL Definition

```xml
<complexType name="InvalidServiceId">
    <complexContent>
    <extension base="hlbs:InvalidId">
    <sequence>
    </sequence>
    </extension>
    </complexContent>
</complexType>
```

# 5.3.3. InvalidDeviceId

Returned when no device with the given ID is supported by the respective service. Derived from hlbs:InvalidId.

## 5.3.3.1. Elements

None.

## 5.3.3.2. WSDL Definition

```xml
<complexType name="InvalidDeviceId">
    <complexContent>
    <extension base="hlbs:InvalidId">
    <sequence>
    </sequence>
    </extension>
    </complexContent>
</complexType>
```

# 5.3.4. InvalidSessionHandle

Returned when an unknown session handle is specified.

## 5.3.4.1. Elements

None.

<!-- page: 27 -->

# 5.3.4.2. WSDL Definition

```xml
<complexType name="InvalidSessionHandle">
    <complexContent>
    <extension base="hlbs:InvalidId">
    <sequence>
    </sequence>
    </extension>
    </complexContent>
</complexType>
```

# 5.3.5. InvalidParameterKey

Returned when an unknown parameter key is specified in a key-value-pair.

## 5.3.5.1. Elements

None.

## 5.3.5.2. WSDL Definition

```xml
<complexType name="InvalidParameterKey">
    <complexContent>
    <extension base="hlbs:InvalidId">
    <sequence>
    </sequence>
    </extension>
    </complexContent>
</complexType>
```

# 5.3.6. InvalidParameterValue

Returned when the value associated with a parameter key is not valid. This could happen for example if the specified value is out of the valid range or of an invalid type.

## 5.3.6.1. Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>parameterKey</td><td>xsd:stringThe name of the parameter key whose value is considered invalid.</td></tr></table>

Table 5.28 InvalidParameterValue Elements

## 5.3.6.2. WSDL Definition

```xml
<complexType name="InvalidParameterValue">
    <sequence>
    <element name="parameterKey" type="xsd:string" minOccurs="1" maxOccurs="1"/>
    </sequence>
</complexType>
```

# 5.3.7. AlreadyInUse

Returned when a service-device-combination is acquired when it is currently already acquired by someone else.

<!-- page: 28 -->

# 5.3.7.1. Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>serviceId</td><td>xsd:stringThe ID of the service whose acquirement failed.</td></tr><tr><td>deviceId</td><td>xsd:stringThe ID of the device whose acquirement failed.</td></tr></table>

Table 5.29 AlreadyInUse Elements

# 5.3.7.2. WSDL Definition

```xml
<complexType name="AlreadyInUse">
    <sequence>
    <element name="serviceId" type="xsd:string" minOccurs="1" maxOccurs="1"/>
    <element name="deviceId" type="xsd:string" minOccurs="1" maxOccurs="1"/>
    </sequence>
</complexType>
```

# 5.3.8. TimeoutOccured

Returned when a function timed out.

## 5.3.8.1. Elements

None.

## 5.3.8.2. WSDL Definition

```xml
<complexType name="TimeoutOccured">
    <sequence>
    </sequence>
</complexType>
```

# 5.3.9. InvalidUserCommandId

Returned when an unknown user command is signalled.

## 5.3.9.1. Elements

None.

## 5.3.9.2. WSDL Definition

```xml
<complexType name="InvalidUserCommandId">
    <complexContent>
    <extension base="hlbs:InvalidId">
    <sequence>
    </sequence>
    </extension>
</complexContent>
</complexType>
```

# 5.3.10. NotFinishedYet

Returned when results should be retrieved, but the service execution has not finished yet.

## 5.3.10.1. Elements

None.

<!-- page: 29 -->

# 5.3.10.2. WSDL Definition

```xml
<complexType name="NotFinishedYet">
    <sequence>
    </sequence>
</complexType>
```

# 5.3.11. MTOMNotSupported

Return when MTOM attachments are requested for feedback delivery but are not supported by the server.

## 5.3.11.1. Elements

None.

## 5.3.11.2. WSDL Definition

```xml
<complexType name="MTOMNotSupported">
    <sequence>
    </sequence>
</complexType>
```

# 5.3.12. AlreadyRunning

Returned when a service-device-combination should be executed but has already been started before.

## 5.3.12.1. Elements

None.

## 5.3.12.2. WSDL Definition

```xml
<complexType name="AlreadyRunning">
    <sequence>
    </sequence>
    </complexType>
```

# 5.4. Operations

## 5.4.1. getAllServices

Returns a list of all available services. Each service description contains a list devices which can be selected for the service execution.

### 5.4.1.1. Request Elements

None.

### 5.4.1.2. Response Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>service*</td><td>→hIbs:ServiceInformationList of service information.</td></tr></table>

Table 5.30 getAllServices Response Elements

### 5.4.1.3. Faults

None.

<!-- page: 30 -->

# 5.4.1.4. WSDL Definition

```xml
<element name="getAllServices">
    <complexType>
    <sequence>
    </sequence>
    </complexType>
    </element>
    <element name="getAllServicesResponse">
    <complexType>
    <sequence>
    <element name="service" type="hlbs:ServiceInformation" minOccurs="0" maxOccurs="unbounded"/>
    </sequence>
    </complexType>
    </element>
```

# 5.4.2. getServiceDescription

Returns an XML description of a service-device-combination. The XML schema is defined in ▶Section 5.5 and contains a description of the possible configuration values, feedback values, user commands and results. The primary purpose of the description is to give the application programmer an overview of the service and help him to implement the application. But of course it is also possible to parse the description in the application and, for example, dynamically generate or adjust the user interface for the specific service-device-combination.

## 5.4.2.1. Request Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>serviceID</td><td>xsd:stringThe ID of the service.</td></tr><tr><td>deviceID?</td><td>xsd:stringThe ID of the device (OPTIONAL).</td></tr></table>

Table 5.31 getAllServices Request Elements

## 5.4.2.2. Response Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>serviceDescriptionXML</td><td>xsd:stringThe description of the service-device-combination as XML. The XML schema is defined in » Section 5.5.</td></tr></table>

Table 5.32 getServiceDescription Response Elements

## 5.4.2.3. Faults

<table><tr><td>Fault</td><td>Cause</td></tr><tr><td>InvalidServiceId</td><td>The specified service id is unknown.</td></tr><tr><td>InvalidDeviceId</td><td>The specified device id is unknown or is not supported by the selected service.</td></tr></table>

Table 5.33 getServiceDescription Faults

## 5.4.2.4. WSDL Definition

```xml
<element name="getServiceDescription">
    <complexType>
    <sequence>
    <element name="serviceID" type="xsd:string" minOccurs="1" maxOccurs="1"/>
    <element name="deviceID" type="xsd:string" minOccurs="0" maxOccurs="1"/>
```

<!-- page: 31 -->

```xml
</sequence>
</complexType>
</element>
<element name="getServiceDescriptionResponse">
<complexType>
    <sequence>
    <element name="serviceDescriptionXML" type="xsd:string" minOccurs="1" maxOccurs="1"/>
    </sequence>
</complexType>
</element>
```

# 5.4.3. acquireService

Exclusively reserves a service-device-combination for use. Each service-device-combination can only be acquired once at the same time. To release the lock, the function releaseService SHALL be called.

## 5.4.3.1. Request Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>serviceID</td><td>xsd:stringThe ID of the service to acquire.</td></tr><tr><td>deviceID?</td><td>xsd:stringThe ID of the device to acquire (OPTIONAL). If no device ID is specified, the function only succeeds if the service can be executed without a device.</td></tr><tr><td>sessionHandle?</td><td>xsd:stringIf specified, this sessionHandle is used instead of an automatically generated one.</td></tr></table>

Table 5.34 acquireService Request Elements

## 5.4.3.2. Response Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>sessionHandle</td><td>xsd:stringThe session handle which SHALL be used in consecutive calls. If a session handle was specified in the request, the returned handle equals the one from the request.</td></tr></table>

Table 5.35 acquireService Response Elements

## 5.4.3.3. Faults

<table><tr><td>Fault</td><td>Cause</td></tr><tr><td>AlreadyInUse</td><td>The service-device-combination is already acquired. It can only be REQUIRED if it is released before.</td></tr><tr><td>InvalidServiceId</td><td>The specified service ID is unknown.</td></tr><tr><td>InvalidDeviceId</td><td>The specified device ID is unknown or is not supported by this service.</td></tr></table>

Table 5.36 acquireService Faults

## 5.4.3.4. WSDL Definition

```xml
<element name="acquireService">
    <complexType>
    <sequence>
    <element name="serviceID" type="xsd:string" minOccurs="1" maxOccurs="1"/>
    <element name="deviceID" type="xsd:string" minOccurs="0" maxOccurs="1"/>
    <element name="sessionHandle" type="xsd:string" minOccurs="0" maxOccurs="1"/>
    </sequence>
</complexType>
</element>
```

<!-- page: 32 -->

```xml
<element name="acquireServiceResponse">
    <complexType>
    <sequence>
    <element name="sessionHandle" type="xsd:string" minOccurs="1" maxOccurs="1"/>
    </sequence>
</complexType>
</element>
```

## 5.4.4. configureService

Sets configuration values for a service-device-combination which can influence the service behaviour or feedback delivery. It SHALL be possible to call this function multiple times for the same session handle. Newer configuration values SHALL overwrite values which were set in previous calls. It SHALL be possible to call this method before beginServiceExecution is called. It SHOULD be possible to call this method even after beginServiceExecution was called.

### 5.4.4.1. Request Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>sessionHandle</td><td>xsd:stringThe session handle belonging to the service-device-combination which should be configured.</td></tr><tr><td>Parameters+</td><td>→h1bs:KeyValueList of key-value-pairs containing the configuration values to be set.</td></tr></table>

Table 5.37 configureService Request Elements

### 5.4.4.2. Response Elements

None.

### 5.4.4.3. Faults

<table><tr><td>Fault</td><td>Cause</td></tr><tr><td>InvalidSessionHandle</td><td>The specified session handle is not valid.</td></tr><tr><td>InvalidParameterKey</td><td>One of the specified parameter keys is not supported by the service.</td></tr><tr><td>InvalidParameterValue</td><td>One of the specified parameter values is not valid (e.g. because it is out of range or of invalid type).</td></tr></table>

Table 5.38 configureService Faults

### 5.4.4.4. WSDL Definition

```xml
<element name="configureService">
    <complexType>
    <sequence>
    <element name="sessionHandle" type="xsd:string" minOccurs="1" maxOccurs="1"/>
    <element name="parameters" type="hlbs:KeyValue" minOccurs="1" maxOccurs="unbounded"/>
    </sequence>
</complexType>
</element>
<element name="configureServiceResponse">
    <complexType>
    <sequence>
    </sequence>
</complexType>
</element>
```

<!-- page: 33 -->

# 5.4.5. beginServiceExecution

Starts the execution of an acquired service-device-combination. The response of this method contains the initial state of the service execution which SHOULD be used to initialize the user interface. After this call the service process starts and the application SHOULD update the user interface by calling the function getServiceFeedback in a loop until the service execution finished.

## 5.4.5.1. Request Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>sessionHandle</td><td>xsd:stringThe session handle belonging to the acquired service-device-combination which should be started.</td></tr><tr><td>useMTOM?</td><td>xsd:booleanIf true and supported by the server, all binary data in the feedback and result queries are returned as MTOM attachments. Otherwise, all binary data is returned as normal base64 encoded strings. It is recommended to use MTOM attachments because of improved performance.</td></tr></table>

Table 5.39 beginServiceExecution Request Elements

## 5.4.5.2. Response Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>feedback</td><td>▶hlbs:FeedbackFeedback which describes the initial state of the service execution.</td></tr></table>

Table 5.40 beginServiceExecution Response Elements

## 5.4.5.3. Faults

<table><tr><td>Fault</td><td>Cause</td></tr><tr><td>InvalidSessionHandle</td><td>The specified session handle is unknown.</td></tr><tr><td>A1readyRunning</td><td>The service execution has already been started.</td></tr><tr><td>MTOMNotSupported</td><td>The server doesn&#x27;t support MTOM attachments.</td></tr></table>

Table 5.41 beginServiceExecution Faults

## 5.4.5.4. WSDL Definition

```xml
<element name="beginServiceExecution">
    <complexType>
    <sequence>
    <element name="sessionHandle" type="xsd:string" minOccurs="1" maxOccurs="1"/>
    <element name="useMTOM" type="xsd:boolean" minOccurs="0" maxOccurs="1" nillable="true"/>
    </sequence>
</complexType>
</element>
<element name="beginServiceExecutionResponse">
    <complexType>
    <sequence>
    <element name="feedback" type="hlbs:Feedback" minOccurs="1" maxOccurs="1"/>
    </sequence>
</complexType>
</element>
```

<!-- page: 34 -->

# 5.4.6. getServiceFeedback

Returns the current state of the service execution. The server SHOULD only return feedback elements which have changed since the last call of this function. It is assumed that feedback elements which are not present in the response haven't changed. If the function runs into a timeout the application SHOULD still continue the feedback loop.

## 5.4.6.1. Request Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>sessionHandle</td><td>xsd:stringThe session handle of the service execution for which the next feedback should be retrieved.</td></tr><tr><td>timeout-ms</td><td>xsd:intTimeout in ms after which the function returns if no new feedback is available. If the value is smaller than 0, no timeout will be set.</td></tr></table>

Table 5.42 getServiceFeedback Request Elements

## 5.4.6.2. Response Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>feedback</td><td>▶h1bs:FeedbackThe feedback elements.</td></tr></table>

Table 5.43 getServiceFeedback Response Elements

## 5.4.6.3. Faults

<table><tr><td>Fault</td><td>Cause</td></tr><tr><td>InvalidSessionHandle</td><td>The specified session handle is unknown.</td></tr><tr><td>TimeoutOccured</td><td>The timeout has expired and no changed feedback elements were found.</td></tr></table>

Table 5.44 getServiceFeedback Faults

## 5.4.6.4. WSDL Definition

```xml
<element name="getServiceFeedback">
    <complexType>
    <sequence>
    <element name="sessionHandle" type="xsd:string" minOccurs="1" maxOccurs="1"/>
    <element name="timeout-ms" type="xsd:int" minOccurs="1" maxOccurs="1"/>
    </sequence>
</complexType>
</element>
<element name="getServiceFeedbackResponse">
<complexType>
    <sequence>
    <element name="feedback" type="hlbs:Feedback" minOccurs="1" maxOccurs="1"/>
    </sequence>
</complexType>
</element>
```

# 5.4.7. signalUserCommand

Signals a user command with OPTIONAL additional parameters. This function is typically called when a user executes a command in the user interface, like clicking a button for example. The function will return an error when the signalled user command is not allowed by the service at the moment.

<!-- page: 35 -->

# 5.4.7.1. Request Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>sessionHandle</td><td>xsd:stringThe session handle for which this user command is signalled.</td></tr><tr><td>userCommand</td><td>▶hlbs:UserCommandThe user command to be signalled.</td></tr></table>

Table 5.45 signalUserCommand Request Elements

# 5.4.7.2. Response Elements

None.

# 5.4.7.3. Faults

<table><tr><td>Fault</td><td>Cause</td></tr><tr><td>InvalidSessionHandle</td><td>The specified session handle is unknown.</td></tr><tr><td>InvalidUserCommandId</td><td>The specified user command id is unknown or not allowed at the moment.</td></tr><tr><td>InvalidParameterKey</td><td>One of the command parameters has an unknown key.</td></tr><tr><td>InvalidParameterValue</td><td>One of the command parameters has an invalid value (e.g. out of range or of invalid type).</td></tr></table>

Table 5.46 signalUserCommand Faults

# 5.4.7.4. WSDL Definition

```xml
<element name="signalUserCommand">
    <complexType>
    <sequence>
    <element name="sessionHandle" type="xsd:string" minOccurs="1" maxOccurs="1"/>
    <element name="userCommand" type="hlbs:UserCommand" minOccurs="1" maxOccurs="1"/>
    </sequence>
    </complexType>
</element>
<element name="signalUserCommandResponse">
    <complexType>
    <sequence>
    </sequence>
    </complexType>
</element>
```

# 5.4.8. endServiceExecution

Stops the service execution. This call is OPTIONAL because it is also implicitly called when releaseService is called. However, it is recommended to call this function before the function getResults is called to ensure that service execution has finished.

## 5.4.8.1. Request Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>sessionHandle</td><td>xsd:stringThe session handle whose execution should be stopped.</td></tr></table>

Table 5.47 endServiceExecution Request Elements

<!-- page: 36 -->

# 5.4.8.2. Response Elements

None.

# 5.4.8.3. Faults

<table><tr><td>Fault</td><td>Cause</td></tr><tr><td>InvalidSessionHandle</td><td>The specified session handle is unknown.</td></tr></table>

Table 5.48 endServiceExecution Faults

# 5.4.8.4. WSDL Definition

```xml
<element name="endServiceExecution">
    <complexType>
    <sequence>
    <element name="sessionHandle" type="xsd:string" minOccurs="1" maxOccurs="1"/>
    </sequence>
    </complexType>
    </element>
    <element name="endServiceExecutionResponse">
    <complexType>
    <sequence>
    </sequence>
    </complexType>
    </element>
</complexResult>
```

# 5.4.9. getResults

Returns the results generated by the service execution. The service execution SHALL have finished before this function can be called. Even if the execution was cancelled or ran into an error the function getResults SHOULD still be called to get intermediate results or log data describing the errors.

## 5.4.9.1. Request Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>sessionHandle</td><td>xsd:stringThe session handle for which the results are requested.</td></tr></table>

Table 5.49 getResults Request Elements

## 5.4.9.2. Response Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>results</td><td>→hlbs:ResultsThe results generated by the service execution</td></tr></table>

Table 5.50 getResults Response Elements

## 5.4.9.3. Faults

<table><tr><td>Fault</td><td>Cause</td></tr><tr><td>InvalidSessionHandle</td><td>The specified session handle is unknown.</td></tr><tr><td>NotFinishedYet</td><td>The service execution has not been finished yet.</td></tr></table>

Table 5.51 getResults Faults

<!-- page: 37 -->

# 5.4.9.4. WSDL Definition

```xml
<element name="getResults">
    <complexType>
    <sequence>
    <element name="sessionHandle" type="xsd:string" minOccurs="1" maxOccurs="1"/>
    </sequence>
</complexType>
</element>
<element name="getResultsResponse">
    <complexType>
    <sequence>
    <element name="results" type="hlbs:Results" minOccurs="1" maxOccurs="1"/>
    </sequence>
</complexType>
</element>
```

# 5.4.10. releaseService

Releases an acquired service-device-combination and makes this combination available for new acquire-ments. Implicitly calls endServiceExecution to make sure that the service execution has finished before the lock is released. After the call the session handle is invalid.

## 5.4.10.1. Request Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>sessionHandle</td><td>xsd:stringThe session handle to be released.</td></tr></table>

Table 5.52 releaseService Request Elements

## 5.4.10.2. Response Elements

None.

## 5.4.10.3. Faults

<table><tr><td>Fault</td><td>Cause</td></tr><tr><td>InvalidSessionHandle</td><td>The specified session handle is unknown.</td></tr></table>

Table 5.53 releaseService Faults

## 5.4.10.4. WSDL Definition

```xml
<element name="releaseService">
    <complexType>
    <sequence>
    <element name="sessionHandle" type="xsd:string" minOccurs="1" maxOccurs="1"/>
    </sequence>
</complexType>
</element>
<element name="releaseServiceResponse">
    <complexType>
    <sequence>
    </sequence>
</complexType>
</element>
```

<!-- page: 38 -->

# 5.5. Service-Device Description Schema

The XML schema for the HLBS service-device description can be found in the file hlbs_service_v1.xsd. The namespace of the definition is http://trbio.bsi.bund.de/hlbs/1.

An example can be found in ▶Section 6.1.

## 5.5.1. Self-Device Description Document

XML document that provides the following information about a service-device-combination:

- General information about the service

- General information about the device

• Information about possible configuration values

• Information about available user commands

• Information about provided feedback

• Information about provided results

### 5.5.1.1. Root Element

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>Service</td><td>→hlbs:type.serviceRoot element of the service-device description.</td></tr></table>

Table 5.54 Root Element

### 5.5.1.2. XSD Definition

<xs:element name="Service" type="hlbs:type.service" />

## 5.5.2. type.service

Root element of a HLBS service-device description.

### 5.5.2.1. Attributes

<table><tr><td>Attribute Name</td><td>Description</td></tr><tr><td>schemaVersion</td><td>xsd:integerThe schemaVersion currently has the value 1.</td></tr></table>

Table 5.55 type.service Attributes

### 5.5.2.2. Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>Information</td><td>→h1bs:type.informationGeneral information about the service and device.</td></tr><tr><td>Configuration?</td><td>→h1bs:type.configurationInformation about possible configuration values (if available).</td></tr><tr><td>UserCommands?</td><td>→h1bs:type.user.commandsInformation about possible user commands (if available).</td></tr><tr><td>FeedbackElements?</td><td>→h1bs:type.feedbackInformation about possible feedback elements (if available).</td></tr></table>

<!-- page: 39 -->

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>Results</td><td>▶h1bs:type.feedbackInformation about possible results.</td></tr></table>

Table 5.56 type.service Elements

# 5.5.2.3. XSD Definition

```xml
<xs:complexType name="type.service">
    <xs:sequence>
    <xs:element name="Information" type="h1bs:type.information" minOccurs="1" maxOccurs="1" />
    <xs:element name="Configuration" type="h1bs:type.configuration" minOccurs="0" maxOccurs="1" />
    <xs:element name="UserCommands" type="h1bs:type.user.commands" minOccurs="0" maxOccurs="1" />
    <xs:element name="FeedbackElements" type="h1bs:type.feedback" minOccurs="0" maxOccurs="1" />
    <xs:element name="Results" type="h1bs:type.feedback" minOccurs="1" maxOccurs="1" />
</xs:sequence>
<xs:attribute name="schemaVersion" type="xs:integer" use="required" />
</xs:complexType>
```

# 5.5.3. type.information

Provides general information about the service and the corresponding device.

## 5.5.3.1. Attributes

None.

## 5.5.3.2. Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>Id</td><td>xs:stringUnique ID of this service.</td></tr><tr><td>Vendor?</td><td>xs:stringName of the vendor of the service (if available).</td></tr><tr><td>Name</td><td>xs:stringName of the service.</td></tr><tr><td>Version?</td><td>xs:stringVersion of the service (if available).</td></tr><tr><td>Description?</td><td>xs:stringTextual description of the service (if available).</td></tr><tr><td>Type</td><td>→h1bs:type.information.service.typePurpose/Type of this service.</td></tr><tr><td>Device?</td><td>→h1bs:type.information.devices.deviceInformation about the device (if available).</td></tr></table>

Table 5.57 type.information Elements

## 5.5.3.3. XSD Definition

```xml
<xs:complexType name="type.information">
    <xs:sequence>
    <xs:element name="Id" minOccurs="1" maxOccurs="1" type="xs:string" />
    <xs:element name="Vendor" minOccurs="0" maxOccurs="1" type="xs:string" />
    <xs:element name="Name" minOccurs="1" maxOccurs="1" type="xs:string" />
    <xs:element name="Version" minOccurs="0" maxOccurs="1" type="xs:string" />
    <xs:element name="Description" minOccurs="0" maxOccurs="1" type="xs:string" />
    <xs:element name="Type" minOccurs="1" maxOccurs="1" type="hlbs:type.information.service.type" />
```

<!-- page: 40 -->

```xml
<xs:element name="Device" minOccurs="0" maxOccurs="1" type="hlbs:type.information.devices.device" />
</xs:sequence>
</xs:complexType>
```

# 5.5.4. type.information.service.type

Represents the purpose of the service. Derived from xs:string.

## 5.5.4.1. Values

<table><tr><td>Value</td><td>Description</td></tr><tr><td>Enrolment</td><td>The service is used for enrolment.</td></tr><tr><td>Verification</td><td>The service is used for verification.</td></tr><tr><td>Comparison</td><td>The service is used for comparison of two biometric templates.</td></tr><tr><td>Other</td><td>The service is used for another purpose.</td></tr></table>

Table 5.58 type.information.service.type Values

## 5.5.4.2. XSD Definition

```xml
<xs:simpleType name="type.information.service.type">
    <xs:restriction base="xs:string">
    <xs:enumeration value="Enrolment" />
    <xs:enumeration value="Verification" />
    <xs:enumeration value="Comparison" />
    <xs:enumeration value="Other" />
    </xs:restriction>
</xs:simpleType>
```

# 5.5.5. type.information.devices.device

Provides general information about the selected device.

## 5.5.5.1. Attributes

None.

## 5.5.5.2. Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>Id</td><td>xs:stringUnique ID of this service.</td></tr><tr><td>Vendor?</td><td>xs:stringName of the vendor of the device (if available).</td></tr><tr><td>Name</td><td>xs:stringName of the device.</td></tr><tr><td>Version?</td><td>xs:stringVersion of the device (if available).</td></tr><tr><td>FirmwareVersion?</td><td>xs:stringFirmware version of the device (if available).</td></tr><tr><td>DeviceId?</td><td>xs:stringThe device id (if available, e.g. the serial number).</td></tr><tr><td>BiometricType?</td><td>→hlbs:type.device.biometric.typeThe biometric modality this device can capture (if available).</td></tr></table>

<!-- page: 41 -->

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>Properties?</td><td>▶hlbs:type.device.propertiesSpecific properties of the device (if available).</td></tr></table>

Table 5.59 type.information.devices.device Elements

# 5.5.5.3. XSD Definition

```xml
<xs:complexType name="type.information.devices.device">
    <xs:sequence>
    <xs:element name="Id" minOccurs="1" maxOccurs="1" type="xs:string" />
    <xs:element name="Vendor" minOccurs="0" maxOccurs="1" type="xs:string" />
    <xs:element name="Name" minOccurs="1" maxOccurs="1" type="xs:string" />
    <xs:element name="Version" minOccurs="0" maxOccurs="1" type="xs:string" />
    <xs:element name="FirmwareVersion" minOccurs="0" maxOccurs="1" type="xs:string" />
    <xs:element name="DeviceID" minOccurs="0" maxOccurs="1" type="xs:string" />
    <xs:element name="BiometricType" minOccurs="0" maxOccurs="1"
    type="hbls:type.device.biometric.type" />
    <xs:element name="Properties" minOccurs="0" maxOccurs="1" type="hbls:type.device.properties" />
</xs:sequence>
</xs:complexType>
```

# 5.5.6. type.device.biometric.type

Represents the biometric modality a device can capture. Derived from xs:string.

## 5.5.6.1. Values

<table><tr><td>Value</td><td>Description</td></tr><tr><td>Finger</td><td>Fingerprints</td></tr><tr><td>Face</td><td>Face</td></tr><tr><td>Iris</td><td>Iris</td></tr><tr><td>Vein</td><td>Vein</td></tr><tr><td>Signature</td><td>Signature</td></tr><tr><td>Gait</td><td>Gait</td></tr><tr><td>Retina</td><td>Retina</td></tr><tr><td>HandGeometry</td><td>HandGeometry</td></tr><tr><td>Voice</td><td>Voice</td></tr><tr><td>Palm</td><td>Palm</td></tr><tr><td>Other</td><td>Other</td></tr></table>

Table 5.60 type.device.biometric.type Values

## 5.5.6.2. XSD Definition

```xml
<xs:simpleType name="type.device.biometric.type">
    <xs:restriction base="xs:string">
    <xs:enumeration value="Finger" />
    <xs:enumeration value="Face" />
    <xs:enumeration value="Iris" />
    <xs:enumeration value="Vein" />
    <xs:enumeration value="Signature" />
    <xs:enumeration value="Gait" />
    <xs:enumeration value="Retina" />
    <xs:enumeration value="HandGeometry" />
    <xs:enumeration value="Voice" />
```

<!-- page: 42 -->

```xml
<xs:enumeration value="Palm" />
<xs:enumeration value="Other" />
</xs:restriction>
</xs:simpleType>
```

# 5.5.7. type.device.properties

## 5.5.7.1. Attributes

None.

## 5.5.7.2. Elements

A list of one or more of the following elements:

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>Boolean</td><td>▶h1bs:type.device.properties.booleanA boolean device property value.</td></tr><tr><td>Integer</td><td>▶h1bs:type.device.properties.integerAn integer device property value.</td></tr><tr><td>String</td><td>▶h1bs:type.device.properties.stringA string device property value.</td></tr><tr><td>Float</td><td>▶h1bs:type.device.properties.floatA float device property value.</td></tr></table>

Table 5.61 type.device.properties Elements

## 5.5.7.3. XSD Definition

```xml
<xs:complexType name="type.device.properties">
    <xs:choice minOccurs="1" maxOccurs="unbounded">
    <xs:element name="Boolean" type="h1bs:type.device.properties.boolean" />
    <xs:element name="Integer" type="h1bs:type.device.properties.integer" />
    <xs:element name="String" type="h1bs:type.device.properties.string" />
    <xs:element name="Float" type="h1bs:type.device.properties.float" />
</xs:choice>
</xs:complexType>
```

# 5.5.8. type.device.properties.base

Base type that contains data which is shared among all device property values.

## 5.5.8.1. Attributes

<table><tr><td>Attribute Name</td><td>Description</td></tr><tr><td>id</td><td>xs:stringThe id of the device property value.</td></tr></table>

Table 5.62 type.configuration.base Attributes

## 5.5.8.2. Elements

None.

## 5.5.8.3. XSD Definition

```xml
<xs:complexType name="type.device.properties.base">
    <xs:attribute name="id" type="xs:string" use="required"/>
</xs:complexType>
```

<!-- page: 43 -->

# 5.5.9. type.device.properties.boolean

A boolean device property value. Derived from »h1bs:type.device.properties.base .

## 5.5.9.1. Attributes

<table><tr><td>Attribute Name</td><td>Description</td></tr><tr><td>value</td><td>xs:booleanValue of this device property.</td></tr></table>

Table 5.63 type.device.properties.boolean Attributes

## 5.5.9.2. Elements

None.

## 5.5.9.3. XSD Definition

```xml
<xs:complexType name="type.device.properties.boolean">
    <xs:complexContent>
    <xs:extension base="h1bs:type.device.properties.base">
    <xs:attribute name="value" type="xs:boolean" use="required"/>
    </xs:extension>
    </xs:complexContent>
</xs:complexType>
```

## 5.5.10. type.device.properties.integer

An integer device property value. Derived from »h1bs::type.device.properties.base .

### 5.5.10.1. Attributes

<table><tr><td>Attribute Name</td><td>Description</td></tr><tr><td>value</td><td>xs:integerValue of this device property.</td></tr></table>

Table 5.64 type.device.properties.integer Attributes

### 5.5.10.2. Elements

None.

### 5.5.10.3. XSD Definition

```xml
<xs:complexType name="type.device.properties.integer">
    <xs:complexContent>
    <xs:extension base="h1bs:type.device.properties.base">
    <xs:attribute name="value" type="xs:integer" use="required"/>
    </xs:extension>
    </xs:complexContent>
</xs:complexType>
```

## 5.5.11. type.device.properties.string

A string device property value. Derived from >h1bs:type.device.properties.base .

<!-- page: 44 -->

# 5.5.11.1. Attributes

<table><tr><td>Attribute Name</td><td>Description</td></tr><tr><td>value</td><td>xs:stringValue of this device property.</td></tr></table>

Table 5.65 type.device.properties.string Attributes

# 5.5.11.2. Elements

None.

# 5.5.11.3. XSD Definition

```xml
<xs:complexType name="type.device.properties.string">
    <xs:complexContent>
    <xs:extension base="hlbs:type.device.properties.base">
    <xs:attribute name="value" type="xs:string" use="required"/>
    </xs:extension>
    </xs:complexContent>
</xs:complexType>
```

# 5.5.12. type.device.properties.float

A float device property value. Derived from »hlbs:type.device.properties.base .

## 5.5.12.1. Attributes

<table><tr><td>Attribute Name</td><td>Description</td></tr><tr><td>value</td><td>xs:floatValue of this device property.</td></tr></table>

Table 5.66 type.device.properties.float Attributes

## 5.5.12.2. Elements

None.

## 5.5.12.3. XSD Definition

```xml
<xs:complexType name="type.device.properties.float">
    <xs:complexContent>
    <xs:extension base="hlbs:type.device.properties.base">
    <xs:attribute name="value" type="xs:float" use="required"/>
    </xs:extension>
    </xs:complexContent>
</xs:complexType>
```

# 5.5.13. type.configuration

Provides information about all possible configuration values.

## 5.5.13.1. Attributes

None.

## 5.5.13.2. Elements

A list of one or more of the following elements:

<!-- page: 45 -->

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>Boolean</td><td>https:type.configuration.booleanA boolean configuration value.</td></tr><tr><td>Integer</td><td>https:type.configuration.integerAn integer configuration value.</td></tr><tr><td>String</td><td>https:type.configuration.stringA string configuration value.</td></tr><tr><td>Float</td><td>https:type.configuration.floatA float configuration value.</td></tr><tr><td>BiometricCode</td><td>https:type.configuration.biometricCodeA biometric code configuration value.</td></tr><tr><td>BiometricCodeList</td><td>https:type.configuration.biometricCodeListA list of biometric codes configuration value.</td></tr><tr><td>BiometricImpression</td><td>https:type.configuration.biometricImpressionA biometric impression type configuration value.</td></tr><tr><td>Image</td><td>https:type.configuration.imageAn image configuration value.</td></tr><tr><td>ImageList</td><td>https:type.configuration.imageAn image list configuration value.</td></tr><tr><td>DataFormat</td><td>https:type.configuration.dataformatA data format value configuration value.</td></tr><tr><td>Binary</td><td>https:type.configuration.binaryA binary data value configuration value.</td></tr></table>

Table 5.67 type.configuration Elements

# 5.5.13.3. XSD Definition

```xml
<xs:complexType name="type.configuration">
    <xs:choice minOccurs="1" maxOccurs="unbounded">
    <xs:element name="Boolean" type="hlbs:type.configuration.boolean" />
    <xs:element name="Integer" type="hlbs:type.configuration.integer" />
    <xs:element name="String" type="hlbs:type.configuration.string" />
    <xs:element name="Float" type="hlbs:type.configuration.float" />
    <xs:element name="BiometricCode" type="hlbs:type.configuration.biometricCode" />
    <xs:element name="BiometricCodeList" type="hlbs:type.configuration.biometricCodeList" />
    <xs:element name="BiometricImpression" type="hlbs:type.configuration.biometricImpression" />
    <xs:element name="Image" type="hlbs:type.configuration.image" />
    <xs:element name="ImageList" type="hlbs:type.configuration.image" />
    <xs:element name="DataFormat" type="hlbs:type.configuration.dataformat" />
    <xs:element name="Binary" type="hlbs:type.configuration.binary" />
</xs:choice>
</xs:complexType>
```

# 5.5.14. type.configuration.base

Base type that contains data which is shared among all configuration values.

## 5.5.14.1. Attributes

<table><tr><td>Attribute Name</td><td>Description</td></tr><tr><td>id</td><td>xs:stringThe id of the configuration value.</td></tr></table>

<!-- page: 46 -->

<table><tr><td>Attribute Name</td><td>Description</td></tr><tr><td>mandatory?</td><td>xs:booleanIf true, this configuration value SHALL be provided before the service execution starts. Default: false</td></tr><tr><td>modifiable?</td><td>xs:stringName of the service.</td></tr><tr><td>Version?</td><td>xs:booleanIf true, this configuration value can be changed by the application. Otherwise the value is only listed for information. Default: true</td></tr></table>

Table 5.68 type.configuration.base Attributes

## 5.5.14.2. Elements

None.

## 5.5.14.3. XSD Definition

```xml
<xs:complexType name="type.configuration.base">
    <xs:attribute name="id" type="xs:string" use="required"/>
    <xs:attribute name="mandatory" type="xs:boolean" default="false" />
    <xs:attribute name="modifiable" type="xs:boolean" default="true" />
</xs:complexType>
```

## 5.5.15. type.configuration.boolean

A boolean configuration value. Derived from ▶hlbs:type.configuration.base .

### 5.5.15.1. Attributes

<table><tr><td>Attribute Name</td><td>Description</td></tr><tr><td>default</td><td>xs:booleanDefault value of this configuration entry which is used if the value is not overridden by the application.</td></tr></table>

Table 5.69 type.configuration.boolean Attributes

### 5.5.15.2. Elements

None.

### 5.5.15.3. XSD Definition

```xml
<xs:complexType name="type.configuration.boolean">
    <xs:complexContent>
    <xs:extension base="hlbs:type.configuration.base">
    <xs:attribute name="default" type="xs:boolean" use="required"/>
    </xs:extension>
    </xs:complexContent>
</xs:complexType>
```

## 5.5.16. type.configuration.integer

An integer configuration value. Derived from  $ \triangleright $  hls:type.configuration.base.

<!-- page: 47 -->

# 5.5.16.1. Attributes

<table><tr><td>Attribute Name</td><td>Description</td></tr><tr><td>default</td><td>xs:integerDefault value of this configuration entry which is used if the value is not overridden by the application.</td></tr><tr><td>min?</td><td>xs:integerMinimal allowed value for this configuration value. If omitted, there is no lower limit..</td></tr><tr><td>max?</td><td>xs:integerMaximal allowed value for this configuration value. If omitted, there is no upper limit.</td></tr></table>

Table 5.70 type.configuration.integer Attributes

# 5.5.16.2. Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>AllowedValue*</td><td>xs:integerA list of allowed values (OPTIONAL).</td></tr></table>

Table 5.71 type.configuration.integer Elements

# 5.5.16.3. XSD Definition

```xml
<xs:complexType name="type.configuration.integer">
    <xs:complexContent>
    <xs:extension base="hlbs:type.configuration.base">
    <xs:sequence>
    <xs:element name="AllowedValue" type="xs:integer" minOccurs="0" maxOccurs="unbounded"/>
    </xs:sequence>
    <xs:attribute name="default" type="xs:integer" use="required"/>
    <xs:attribute name="min" type="xs:integer"/>
    <xs:attribute name="max" type="xs:integer"/>
    </xs:extension>
    </xs:complexContent>
    </xs:complexType>
```

# 5.5.17. type.configuration.string

A string configuration value. Derived from ▶hlbs:type.configuration.base.

## 5.5.17.1. Attributes

<table><tr><td>Attribute Name</td><td>Description</td></tr><tr><td>default</td><td>xs:stringDefault value of this configuration entry which is used if the value is not overridden by the application.</td></tr></table>

Table 5.72 type.configuration.string Attributes

## 5.5.17.2. Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>AllowedValue*</td><td>xs:stringA list of allowed values (OPTIONAL).</td></tr></table>

Table 5.73 type.configuration.string Elements

<!-- page: 48 -->

# 5.5.17.3. XSD Definition

```xml
<xs:complexType name="type.configuration.string">
    <xs:complexContent>
    <xs:extension base="hlbs:type.configuration.base">
    <xs:sequence>
    <xs:element name="AllowedValue" type="xs:string" minOccurs="0" maxOccurs="unbounded"/>
    </xs:sequence>
    <xs:attribute name="default" type="xs:string" use="required"/>
    </xs:extension>
    </xs:complexContent>
    </xs:complexType>
```

# 5.5.18. type.configuration.float

A float configuration value. Derived from ▶hlbs:type.configuration.base .

## 5.5.18.1. Attributes

<table><tr><td>Attribute Name</td><td>Description</td></tr><tr><td>default</td><td>xs:floatDefault value of this configuration entry which is used if the value is not overridden by the application.</td></tr><tr><td>min?</td><td>xs:floatMinimal allowed value for this configuration value. If omitted, there is no lower limit.</td></tr><tr><td>max?</td><td>xs:floatMaximal allowed value for this configuration value. If omitted, there is no upper limit.</td></tr></table>

Table 5.74 type.configuration.float Attributes

## 5.5.18.2. Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>AllowedValue*</td><td>xs:floatA list of allowed values (OPTIONAL).</td></tr></table>

Table 5.75 type.configuration.float Elements

## 5.5.18.3. XSD Definition

```xml
<xs:complexType name="type.configuration.float">
    <xs:complexContent>
    <xs:extension base="hlbs:type.configuration.base">
    <xs:sequence>
    <xs:element name="AllowedValue" type="xs:float" minOccurs="0" maxOccurs="unbounded"/>
    </xs:sequence>
    <xs:attribute name="default" type="xs:float" use="required"/>
    <xs:attribute name="min" type="xs:float"/>
    <xs:attribute name="max" type="xs:float"/>
    </xs:extension>
</xs:complexContent>
</xs:complexType>
```

# 5.5.19. type.iso19794FingerImpressionType

An impression type as defined in [BIB_ISO_FINGER] (e.g. finger or palm). Derived from xs:unsignedInt.

## 5.5.19.1. Format Restrictions

The same restrictions as ▶ Section 5.2.5 in apply.

<!-- page: 49 -->

# 5.5.19.2. XSD Definition

```xml
<xs:simpleType name="type.iso19794FingerImpressionType">
    <xs:restriction base="xs:unsignedInt">
    <xs:pattern value="[0-9]|1[0-9]|2[0-9]"/>
    </xs:restriction>
</xs:simpleType>
```

# 5.5.20. type.iso19794FingerCode

A code as defined in [BIB_ISO_FINGER] (e.g. finger or palm). Derived from xs:unsignedInt.

## 5.5.20.1. Format Restrictions

The same restrictions as in ▶Section 5.2.6 apply.

## 5.5.20.2. XSD Definition

```xml
<xs:simpleType name="type.iso19794FingerCode">
    <xs:restriction base="xs:unsignedInt">
    <xs:pattern value="[0-9]|10|1[3-5]|2[0-9]|3[0-6]|4[0-9]|50"/>
    </xs:restriction>
</xs:simpleType>
```

## 5.5.21. type.iso19794FaceImageType

A face image type as defined in [BIB_ISO_FACE]. Derived from xs:unsignedInt.

### 5.5.21.1. Format Restrictions

The same restrictions as in ▶ Section 5.2.7 apply.

### 5.5.21.2. XSD Definition

```xml
<xs:simpleType name="type.is019794FaceImageType">
    <xs:restriction base="xs:unsignedInt">
    <xs:minInclusive value="0"/>
    <xs:maxInclusive value="255"/>
    </xs:restriction>
</xs:simpleType>
```

## 5.5.22. type.iso19794IrisCode

A iris code as defined in [BIB_ISO_IRIS]. Derived from xs:unsignedInt.

### 5.5.22.1. Format Restrictions

The same restrictions as in ▶Section 5.2.8 apply.

### 5.5.22.2. XSD Definition

```xml
<xs:simpleType name="type.iso19794IrisCode">
    <xs:restriction base="xs:unsignedInt">
    <xs:minInclusive value="0"/>
    <xs:maxInclusive value="2"/>
    </xs:restriction>
</xs:simpleType>
```

## 5.5.23. type.biometricImpression

A biometric impression type.

<!-- page: 50 -->

# 5.5.23.1. Attributes

None.

# 5.5.23.2. Elements

One of the following elements:

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>FingerImpression</td><td>▶hlbs:type.iso19794FingerImpressionTypeA finger impression type (may also contain a palm).</td></tr></table>

Table 5.76 type.biometricImpression Elements

# 5.5.23.3. XSD Definition

```xml
<xs:complexType name="type.biometricImpression">
    <xs:choice>
    <xs:element name="FingerImpression" type="hlbs:type.iso19794FingerImpressionType"/>
    </xs:choice>
    </xs:complexType>
```

# 5.5.24. type.configuration.biometricImpression

A biometric impression type configuration value. Derived from ▶hlbs:type.configuration.base .

## 5.5.24.1. Attributes

None.

## 5.5.24.2. Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>Default</td><td>▶hlbs:type.biometricImpressionDefault value of this configuration entry which is used if the value is not overridden by the application.</td></tr><tr><td>Allowed*</td><td>▶hlbs:type.biometricImpressionList of allowed values. If omitted, all values are allowed.</td></tr></table>

Table 5.77 type.configuration.biometricImpression Elements

## 5.5.24.3. XSD Definition

```xml
<xs:complexType name="type.configuration.biometricImpression">
    <xs:complexContent>
    <xs:extension base="hlbs:type.configuration.base">
    <xs:sequence>
    <xs:element name="Default" type="hlbs:type.biometricImpression" minOccurs="1" maxOccurs="1"/>
    <xs:element name="Allowed" type="hlbs:type.biometricImpression" minOccurs="0"
    maxOccurs="unbounded"/>
    </xs:sequence>
    </xs:extension>
</xs:complexContent>
</xs:complexType>
```

# 5.5.25. type.biometricCode

A biometric code.

<!-- page: 51 -->

# 5.5.25.1. Attributes

None.

# 5.5.25.2. Elements

One of the following elements:

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>FingerCode</td><td>▶hlbs:type.iso19794FingerCodeA finger code (may also contain a palm code).</td></tr><tr><td>FaceImageType</td><td>▶hlbs:type.iso19794FaceImageTypeA face image type.</td></tr><tr><td>IrisCode</td><td>▶hlbs:type.iso19794IrisCodeAn iris code.</td></tr></table>

Table 5.78 type.biometricCode Elements

# 5.5.25.3. XSD Definition

```xml
<xs:complexType name="type.biometricCode">
    <xs:choice>
    <xs:element name="FingerCode" type="hlbs:type.iso19794FingerCode"/>
    <xs:element name="FaceImageType" type="hlbs:type.iso19794FaceImageType"/>
    <xs:element name="IrisCode" type="hlbs:type.iso19794IrisCode"/>
    </xs:choice>
</xs:complexType>
```

# 5.5.26. type.configuration.biometricCode

A biometric code configuration value. Derived from »hlbs:type.configuration.base .

## 5.5.26.1. Attributes

None.

## 5.5.26.2. Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>Default</td><td>»hlbs:type.biometricCodeDefault value of this configuration entry which is used if the value is not overridden by the application.</td></tr><tr><td>Allowed*</td><td>»hlbs:type.biometricCodeList of allowed values. If omitted, all values are allowed.</td></tr></table>

Table 5.79 type.configuration.biometricCode Elements

## 5.5.26.3. XSD Definition

```xml
<xs:complexType name="type.configuration.biometricCode">
    <xs:complexContent>
    <xs:extension base="hlbs:type.configuration.base">
    <xs:sequence>
    <xs:element name="Default" type="hlbs:type.biometricCode" minOccurs="1" maxOccurs="1"/>
    <xs:element name="Allowed" type="hlbs:type.biometricCode" minOccurs="0" maxOccurs="unbounded"/>
    </xs:sequence>
    </xs:extension>
</xs:complexContent>
```

<!-- page: 52 -->

</xs:complexType>

# 5.5.27. type.configuration.biometricCodeList

A biometric code list configuration value. Derived from »hlbs:type.configuration.base .

## 5.5.27.1. Attributes

None.

## 5.5.27.2. Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>Default*</td><td>»hlbs:type.biometricCodeDefault value of this configuration entry which is used if the value is not overridden by the application.</td></tr></table>

Table 5.80 type.configuration.biometricCodeList Elements

## 5.5.27.3. XSD Definition

```xml
<xs:complexType name="type.configuration.biometricCodeList">
    <xs:complexContent>
    <xs:extension base="hlbs:type.configuration.base">
    <xs:sequence>
    <xs:element name="Default" type="hlbs:type.biometricCode" minOccurs="0" maxOccurs="unbounded"/>
    </xs:sequence>
    </xs:extension>
</xs:complexContent>
</xs:complexType>
```

# 5.5.28. type.configuration.dataformat

A data format configuration value. Derived from »hlbs:type.configuration.base .

## 5.5.28.1. Attributes

<table><tr><td>Attribute Name</td><td>Description</td></tr><tr><td>default</td><td>»hlbs:type.dataformatDefault value of this configuration entry which is used if the value is not overridden by the application.</td></tr></table>

Table 5.81 type.configuration.dataformat Attributes

## 5.5.28.2. Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>AllowedValue*</td><td>»hlbs:DataFormatA list of allowed values (OPTIONAL).</td></tr></table>

Table 5.82 type.configuration.dataformat Elements

## 5.5.28.3. XSD Definition

```xml
<xs:complexType name="type.configuration.dataformat">
    <xs:complexContent>
    <xs:extension base="hlbs:type.configuration.base">
    <xs:sequence>
```

<!-- page: 53 -->

```xml
<xs:element name="AllowedValue" type="hlbs:type.dataformat" minOccurs="0" maxOccurs="unbounded" />
</xs:sequence>
<xs:attribute name="default" type="hlbs:type.dataformat" use="required"/>
</xs:extension>
</xs:complexContent>
</xs:complexType>
```

# 5.5.29. type.dataformat

A data format. Derived from xs:string.

## 5.5.29.1. Values

No restrictions. For a list of currently supported formats see ▶Section 5.2.9.

## 5.5.29.2. XSD Definition

```xml
<xs:simpleType name="type.dataformat">
    <xs:restriction base="xs:string" />
</xs:simpleType>
```

# 5.5.30. type.configuration.image

An image configuration value. Derived from ▶h1bs:type.configuration.base .

## 5.5.30.1. Attributes

<table><tr><td>Attribute Name</td><td>Description</td></tr><tr><td>format</td><td>▶h1bs:type.dataformatThe REQUIRED dataformat of the image.</td></tr></table>

Table 5.83 type.configuration.image Attributes

## 5.5.30.2. Elements

None.

## 5.5.30.3. XSD Definition

```xml
<xs:complexType name="type.configuration.image">
    <xs:complexContent>
    <xs:extension base="h1bs:type.configuration.base">
    <xs:attribute name="format" type="h1bs:type.dataformat" use="required"/>
    </xs:extension>
    </xs:complexContent>
</xs:complexType>
```

## 5.5.31. type.configuration.binary

A binary configuration value. Derived from ▶h1bs:type.configuration.base.

### 5.5.31.1. Attributes

<table><tr><td>Attribute Name</td><td>Description</td></tr><tr><td>format</td><td>▶h1bs:type.dataformatThe REQUIRED dataformat of the binary data.</td></tr></table>

Table 5.84 type.configuration.binary Attributes

<!-- page: 54 -->

# 5.5.31.2. Elements

None.

## 5.5.31.3. XSD Definition

```xml
<xs:complexType name="type.configuration.binary">
    <xs:complexContent>
    <xs:extension base="hlbs:type.configuration.base">
    <xs:attribute name="format" type="hlbs:type.dataformat" use="required"/>
    </xs:extension>
    </xs:complexContent>
</xs:complexType>
```

# 5.5.32. type.user.commands

Provides information about all possible user commands that can be send to the service.

## 5.5.32.1. Attributes

None.

## 5.5.32.2. Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>UserCommand+</td><td>▶hlbs:type.user.commandA list of possible user commands.</td></tr></table>

Table 5.85 type.user.commands Elements

## 5.5.32.3. XSD Definition

```xml
<xs:complexType name="type.user.commands">
    <xs:sequence>
    <xs:element name="UserCommand" type="hlbs:type.user.command" minOccurs="1" maxOccurs="unbounded" />
    </xs:sequence>
    </xs:complexType>
```

## 5.5.33. type.user.command

A user command.

## 5.5.33.1. Attributes

<table><tr><td>Attribute Name</td><td>Description</td></tr><tr><td>id</td><td>xs:stringThe ID of the user command.</td></tr><tr><td>mandatory</td><td>xs:booleanIf true, this user command SHALL be supported by the application because otherwise the service won&#x27;t be able to work. Default: false</td></tr></table>

Table 5.86 type.user.command Attributes

<!-- page: 55 -->

# 5.5.33.2. Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>Configuration*</td><td>https://www.example.com/configuration/</td></tr><tr><td></td><td>A list of configuration values allowed for this user command (if available).</td></tr></table>

Table 5.87 type.user.command Elements

# 5.5.33.3. XSD Definition

```xml
<xs:complexType name="type.user.command">
    <xs:sequence>
    <xs:element name="Configuration" type="hlbs:type.configuration" minOccurs="0" maxOccurs="1"/>
    </xs:sequence>
    <xs:attribute name="id" type="xs:string" use="required" />
    <xs:attribute name="mandatory" type="xs:boolean" default="false"/>
    </xs:complexType>
</xs:complexType>
```

# 5.5.34. type.feedback

Provides information about all possible feedback elements that can be provided by the service. The following table provides the mapping of feedback elements in the service description to the elements which SHALL be used in the SOAP-API feedback type defined in ▶Section 5.2.23. There is no one-to-one mapping, because the elements in the description focus on their semantic meanings while the types in the SOAP API are reduced to the technical minimum.

<table><tr><td>Feedback-Element in Description</td><td>Feedback-Element in SOAP-API</td></tr><tr><td>Boolean</td><td>boolValue</td></tr><tr><td>Integer</td><td>intValue</td></tr><tr><td>Float</td><td>floatValue</td></tr><tr><td>FloatList</td><td>floatListValue</td></tr><tr><td>BiometricCode</td><td>biometricCodeValue</td></tr><tr><td>BiometricCodeList</td><td>biometricCodeListValue</td></tr><tr><td>Binary</td><td>binaryValue</td></tr><tr><td>Image</td><td>imageValue</td></tr><tr><td>ImageList</td><td>imageListValue</td></tr><tr><td>Progress</td><td>intValue</td></tr><tr><td>Icon</td><td>stringValue</td></tr><tr><td>Icons</td><td>stringListValue</td></tr><tr><td>Text</td><td>stringValue</td></tr><tr><td>XML</td><td>stringValue</td></tr><tr><td>Score</td><td>floatValue</td></tr></table>

Table 5.88 Feedback-Element Mapping

Icons and text SHALL be represented by Ids instead of binary data, because the service only defines the process and the application SHALL define the concrete look and feel and localisation.

## 5.5.34.1. Attributes

None.

<!-- page: 56 -->

# 5.5.34.2. Elements

A list of one or more of the following elements:

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>Boolean</td><td>»hlbs:type.feedback.booleanA boolean feedback element.</td></tr><tr><td>Integer</td><td>»hlbs:type.feedback.integerAn integer feedback element.</td></tr><tr><td>Float</td><td>»hlbs:type.feedback.floatAn float feedback element.</td></tr><tr><td>FloatList</td><td>»hlbs:type.feedback.floatListAn float list feedback element.</td></tr><tr><td>BiometricCode</td><td>»hlbs:type.feedback.biometricCodeA biometric code feedback element.</td></tr><tr><td>BiometricCodeList</td><td>»hlbs:type.feedback.biometricCodeListA biometric code list feedback element.</td></tr><tr><td>Binary</td><td>»hlbs:type.feedback.binaryA binary data feedback element.</td></tr><tr><td>Image</td><td>»hlbs:type.feedback.imageAn image feedback element.</td></tr><tr><td>ImageList</td><td>»hlbs:type.feedback.imageAn image list feedback element.</td></tr><tr><td>Progress</td><td>»hlbs:type.feedback.progressA progress feedback element.</td></tr><tr><td>Icon</td><td>»hlbs:type.feedback.iconAn icon feedback element.</td></tr><tr><td>Icons</td><td>»hlbs:type.feedback.iconAn icon list feedback element.</td></tr><tr><td>Text</td><td>»hlbs:type.feedback.textA text feedback element.</td></tr><tr><td>XML</td><td>»hlbs:type.feedback.xmlAn XML feedback element.</td></tr><tr><td>Score</td><td>»hlbs:type.feedback.scoreA score feedback element.</td></tr></table>

Table 5.89 type.feedback Elements

# 5.5.34.3. XSD Definition

```xml
<xs:complexType name="type.feedback">
    <xs:choice minOccurs="1" maxOccurs="unbounded">
    <xs:element name="Boolean" type="hlbs:type.feedback.boolean" />
    <xs:element name="Integer" type="hlbs:type.feedback.integer" />
    <xs:element name="Float" type="hlbs:type.feedback.float" />
    <xs:element name="FloatList" type="hlbs:type.feedback.floatList" />
    <xs:element name="BiometricCode" type="hlbs:type.feedback.biometricCode" />
    <xs:element name="BiometricCodeList" type="hlbs:type.feedback.biometricCodeList" />
    <xs:element name="Binary" type="hlbs:type.feedback.binary" />
    <xs:element name="Image" type="hlbs:type.feedback.image" />
    <xs:element name="ImageList" type="hlbs:type.feedback.image" />
    <xs:element name="Progress" type="hlbs:type.feedback.progress" />
    <xs:element name="Icon" type="hlbs:type.feedback.icon" />
```

<!-- page: 57 -->

```xml
<xs:element name="Icons" type="hlbs:type.feedback.icons" />
<xs:element name="Text" type="hlbs:type.feedback.text" />
<xs:element name="XML" type="hlbs:type.feedback.xml" />
<xs:element name="Score" type="hlbs:type.feedback.score" />
</xs:choice>
</xs:complexType>
```

# 5.5.35. type.feedback.base

Base type that contains data which is shared among all feedback elements.

## 5.5.35.1. Attributes

<table><tr><td>Attribute Name</td><td>Description</td></tr><tr><td>id</td><td>xs:stringThe id of the feedback element.</td></tr><tr><td>mandatory?</td><td>xs:booleanIf true, this feedback element SHALL be supported by the application because its display is considered critical for the process. Default: false</td></tr></table>

Table 5.90 type.feedback.base Attributes

## 5.5.35.2. Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>Configuration?</td><td>▶hlbs:type.configurationPossible configuration values for this feedback element (if available).</td></tr></table>

Table 5.91 type.feedback.base Elements

## 5.5.35.3. XSD Definition

```xml
<xs:complexType name="type.feedback.base">
    <xs:sequence>
    <xs:element name="Configuration" type="hlbs:type.configuration" minOccurs="0" maxOccurs="1"/>
    </xs:sequence>
    <xs:attribute name="id" type="xs:string" use="required" />
    <xs:attribute name="mandatory" type="xs:boolean" default="false"/>
</xs:complexType>
```

# 5.5.36. type.feedback.boolean

A boolean feedback element. Derived from >hlbs:type.feedback.base .

## 5.5.36.1. Attributes

None.

## 5.5.36.2. Elements

None.

## 5.5.36.3. XSD Definition

```xml
<xs:complexType name="type.feedback.boolean">
    <xs:complexContent>
    <xs:extension base="hlbs:type.feedback.base">
    </xs:extension>
    </xs:complexContent>
    </xs:complexType>
```

<!-- page: 58 -->

# 5.5.37. type.feedback.integer

An integer feedback element. Derived from ▶hlbs:type.feedback.base .

## 5.5.37.1. Attributes

<table><tr><td>Attribute Name</td><td>Description</td></tr><tr><td>min?</td><td>xs:intMinimal possible returned value. If omitted, there is no lower limit.</td></tr><tr><td>max?</td><td>xs:intMaximal possible returned value. If omitted, there is no upper limit.</td></tr></table>

Table 5.92 type.feedback.integer Attributes

## 5.5.37.2. Elements

None.

## 5.5.37.3. XSD Definition

```xml
<xs:complexType name="type.feedback.integer">
    <xs:complexContent>
    <xs:extension base="hlbs:type.feedback.base">
    <xs:attribute name="min" type="xs:int"/>
    <xs:attribute name="max" type="xs:int"/>
    </xs:extension>
    </xs:complexContent>
</xs:complexType>
```

## 5.5.38. type.feedback.float

A float feedback element. Derived from  $ \rightarrow $  hlbs:type.feedback.base.

## 5.5.38.1. Attributes

<table><tr><td>Attribute Name</td><td>Description</td></tr><tr><td>min?</td><td>xs:floatMinimal possible returned value. If omitted, there is no lower limit.</td></tr><tr><td>max?</td><td>xs:floatMaximal possible returned value. If omitted, there is no upper limit.</td></tr></table>

Table 5.93 type.feedback.float Attributes

## 5.5.38.2. Elements

None.

## 5.5.38.3. XSD Definition

```xml
<xs:complexType name="type.feedback.float">
    <xs:complexContent>
    <xs:extension base="hlbs:type.feedback.base">
    <xs:attribute name="min" type="xs:float"/>
    <xs:attribute name="max" type="xs:float"/>
    </xs:extension>
</xs:complexContent>
</xs:complexType>
```

<!-- page: 59 -->

# 5.5.39. type.feedback.floatList

A float list feedback element. Derived from ▶hlbs:type.feedback.base .

## 5.5.39.1. Attributes

<table><tr><td>Attribute Name</td><td>Description</td></tr><tr><td>min?</td><td>xs:floatMinimal possible returned value. If omitted, there is no lower limit.</td></tr><tr><td>max?</td><td>xs:floatMaximal possible returned value. If omitted, there is no upper limit.</td></tr></table>

Table 5.94 type.feedback.floatList Attributes

## 5.5.39.2. Elements

None.

## 5.5.39.3. XSD Definition

```xml
<xs:complexType name="type.feedback.floatList">
    <xs:complexContent>
    <xs:extension base="hlbs:type.feedback.base">
    <xs:attribute name="min" type="xs:float"/>
    <xs:attribute name="max" type="xs:float"/>
    </xs:extension>
    </xs:complexContent>
</xs:complexType>
```

## 5.5.40. type.feedback.biometricCode

A biometric code feedback element. Derived from >hlbs:type.feedback.base .

### 5.5.40.1. Attributes

None.

### 5.5.40.2. Elements

None.

### 5.5.40.3. XSD Definition

```xml
<xs:complexType name="type.feedback.biometricCode">
    <xs:complexContent>
    <xs:extension base="hlbs:type.feedback.base">
    </xs:extension>
    </xs:complexContent>
</xs:complexType>
```

### 5.5.41. type.feedback.biometricCodeList

A biometric code list feedback element. Derived from >hlbs:type.feedback.base .

#### 5.5.41.1. Attributes

None.

#### 5.5.41.2. Elements

None.

<!-- page: 60 -->

# 5.5.41.3. XSD Definition

```xml
<xs:complexType name="type.feedback.biometricCodeList">
    <xs:complexContent>
    <xs:extension base="hlbs:type.feedback.base">
    </xs:extension>
    </xs:complexContent>
</xs:complexType>
```

# 5.5.42. type.feedback.binary

A binary data feedback element. Derived from ▶hlbs:type.feedback.base .

## 5.5.42.1. Attributes

<table><tr><td>Attribute Name</td><td>Description</td></tr><tr><td>format?</td><td>▶hlbs:type.dataformatFormat of the provided binary data.</td></tr></table>

Table 5.95 type.feedback.binary Attributes

## 5.5.42.2. Elements

None.

## 5.5.42.3. XSD Definition

```xml
<xs:complexType name="type.feedback.binary">
    <xs:complexContent>
    <xs:extension base="hlbs:type.feedback.base">
    <xs:attribute name="format" type="hlbs:type.dataformat"/>
    </xs:extension>
    </xs:complexContent>
</xs:complexType>
```

# 5.5.43. type.feedback.image

An image data feedback element. Derived from ▶hlbs:type.feedback.base .

## 5.5.43.1. Attributes

<table><tr><td>Attribute Name</td><td>Description</td></tr><tr><td>format?</td><td>▶hlbs:type.dataformatFormat of the provided image data.</td></tr><tr><td>width?</td><td>xs:unsignedIntWidth of the provided image.</td></tr><tr><td>height?</td><td>xs:unsignedIntHeight of the provided image.</td></tr></table>

Table 5.96 type.feedback.image Attributes

## 5.5.43.2. Elements

None.

## 5.5.43.3. XSD Definition

```xml
<xs:complexType name="type.feedback.image">
    <xs:complexContent>
    <xs:extension base="hlbs:type.feedback.base">
```

<!-- page: 61 -->

```xml
<xs:attribute name="format" type="hlbs:type.dataformat"/>
<xs:attribute name="width" type="xs:unsignedInt"/>
<xs:attribute name="height" type="xs:unsignedInt"/>
</xs:extension>
</xs:complexContent>
</xs:complexType>
```

# 5.5.44. type.feedback.progress

A progress feedback element. Derived from >hlbs:type.feedback.base .

## 5.5.44.1. Attributes

<table><tr><td>Attribute Name</td><td>Description</td></tr><tr><td>min?</td><td>xs:unsignedIntMinimal possible returned value. If omitted, there is no lower limit.</td></tr><tr><td>max?</td><td>xs:unsignedIntMaximal possible returned value. If omitted, there is no upper limit.</td></tr></table>

Table 5.97 type.feedback.progress Attributes

## 5.5.44.2. Elements

None.

## 5.5.44.3. XSD Definition

```xml
<xs:complexType name="type.feedback.progress">
    <xs:complexContent>
    <xs:extension base="hlbs:type.feedback.base">
    <xs:attribute name="min" type="xs:unsignedInt" use="required"/>
    <xs:attribute name="max" type="xs:unsignedInt" use="required"/>
    </xs:extension>
    </xs:complexContent>
</xs:complexType>
```

# 5.5.45. type.feedback.icon

An icon feedback element. Derived from ▶hlbs:type.feedback.base.

## 5.5.45.1. Attributes

None.

## 5.5.45.2. Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>PossibleValue*</td><td>xs:stringPossible provided values for this feedback element.</td></tr></table>

Table 5.98 type.feedback.icon Elements

## 5.5.45.3. XSD Definition

```xml
<xs:complexType name="type.feedback.icon">
    <xs:complexContent>
    <xs:extension base="hlbs:type.feedback.base">
    <xs:sequence>
    <xs:element name="PossibleValue" type="xs:string" minOccurs="0" maxOccurs="unbounded"/>
    </xs:sequence>
</xs:extension>
```

<!-- page: 62 -->

</xs:complexContent>
</xs:complexType>

# 5.5.46. type.feedback.icons

An icon list feedback element. Derived from ▶hlbs:type.feedback.base .

## 5.5.46.1. Attributes

None.

## 5.5.46.2. Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>PossibleValue*</td><td>xs:stringPossible provided values for this feedback element.</td></tr></table>

Table 5.99 type.feedback.icons Elements

## 5.5.46.3. XSD Definition

```xml
<xs:complexType name="type.feedback.icons">
    <xs:complexContent>
    <xs:extension base="hlbs:type.feedback.base">
    <xs:sequence>
    <xs:element name="PossibleValue" type="xs:string" minOccurs="0" maxOccurs="unbounded"/>
    </xs:sequence>
    </xs:extension>
</xs:complexContent>
</xs:complexType>
```

## 5.5.47. type.feedback.text

A text feedback element. Derived from »hlbs:type.feedback.base .

### 5.5.47.1. Attributes

None.

### 5.5.47.2. Elements

<table><tr><td>Element Name</td><td>Description</td></tr><tr><td>PossibleValue*</td><td>xs:stringPossible provided values for this feedback element.</td></tr></table>

Table 5.100 type.feedback.text Elements

### 5.5.47.3. XSD Definition

```xml
<xs:complexType name="type.feedback.text">
    <xs:complexContent>
    <xs:extension base="hlbs:type.feedback.base">
    <xs:sequence>
    <xs:element name="PossibleValue" type="xs:string" minOccurs="0" maxOccurs="unbounded"/>
    </xs:sequence>
    </xs:extension>
</xs:complexContent>
</xs:complexType>
```

<!-- page: 63 -->

# 5.5.48. type.feedback.xml

An XML feedback element. Derived from >h1bs:type.feedback.base .

## 5.5.48.1. Attributes

None.

## 5.5.48.2. Elements

None.

## 5.5.48.3. XSD Definition

```xml
<xs:complexType name="type.feedback.xml">
    <xs:complexContent>
    <xs:extension base="h1bs:type.feedback.base">
    </xs:extension>
    </xs:complexContent>
</xs:complexType>
```

# 5.5.49. type.feedback.score

A score feedback element. Derived from »h1bs:type.feedback.base .

## 5.5.49.1. Attributes

<table><tr><td>Attribute Name</td><td>Description</td></tr><tr><td>min?</td><td>xs:floatMinimal possible returned value. If omitted, there is no lower limit.</td></tr><tr><td>max?</td><td>xs:floatMaximal possible returned value. If omitted, there is no upper limit.</td></tr></table>

Table 5.101 type.feedback.score Attributes

## 5.5.49.2. Elements

None.

## 5.5.49.3. XSD Definition

```xml
<xs:complexType name="type.feedback.score">
    <xs:complexContent>
    <xs:extension base="hlbs:type.feedback.base">
    <xs:attribute name="min" type="xs:float"/>
    <xs:attribute name="max" type="xs:float"/>
    </xs:extension>
</xs:complexContent>
</xs:complexType>
```

<!-- page: 64 -->

# 6. Example (Non-Normative)

## 6.1. Service-Device Description

This section presents an example of a simple service-device-description.

```xml
<?xml version="1.0" encoding="utf-8"?>
<Service schemaVersion="1" xmlns="http://trbio.bsi.bund.de/hlbs/1">
    <Information>
    <Id>301678f1-6c9e-442d-827b-f3ba2cd67cba</Id>
    <Vendor>Example Vendor</Vendor>
    <Name>Capture Service</Name>
    <Version>1.1</Version>
    <Description>Generic Capture Service</Description>
    <Type>Enrolment</Type>
    <Device>
    <Id>979d3850-1e32-42ae-a209-1693675600ad</Id>
    <Vendor>Example Vendor</Vendor>
    <Name>Fingerprint Scanner</Name>
    <BiometricType>Finger</BiometricType>
    </Device>
</Information>
```

This service can be used for enrolment and uses a fingerprint scanner.

```xml
<Configuration>
    <Integer id="TimeoutMs" default="0"/>
</Configuration>
```

One value that can be configured is the timeout after which the service execution automatically stops if nothing has been captured until then. The default value of 0 indicates by convention that the service normally doesn't automatically stop after a certain time.

```xml
<UserCommands>
    <UserCommand id="Cancel"/>
    <UserCommand id="ManualCapture"/>
</UserCommands>
```

During the execution of the service the commands "Cancel" and "ManualCapture" are allowed.

```xml
<FeedbackElements>
    <Image id="LiveImage">
    <Configuration>
    <DataFormat id="LiveImage.Format" default="bmp" modifiable="true" />
    </Configuration>
    </Image>
    <Text id="State">
    <PossibleValue>CAPTURE</PossibleValue>
    <PossibleValue>ERROR_CAPTURE_FAILED</PossibleValue>
    </Text>
</FeedbackElements>
```

<!-- page: 65 -->

The service provides live images via the feedback id "LiveImage". The format of the live image is "bmp" by default but this format can be changed by setting a different value for the configuration key "LiveImage.Format". Furthermore the service reports its state through a text element with id "State" which can be either "CAPTU-RE" or "ERROR_CAPTURE_FAILED".

```xml
<Results>
    <Image id="ResultImage">
    <Configuration>
    <DataFormat id="ResultImage.Format" default="bmp" modifiable="true" />
    </Configuration>
    </Image>
    </Results>
</Service>
```

As result the service returns the captured image with format "bmp" by default. The result format can be changed by setting a value for the configuration key "ResultImage.Format".

<!-- page: 66 -->

# 7. Client-Server Connection Scenarios

Two connection scenarios exist regarding the connection between client and server. Both scenarios are introduced in the following sections. The logical architecture is depicted in ▶Figure 7.1. Within this architecture the HLBS represents the interface between the middleware and the application with two physical connection scenarios described hereafter.

![Figure](images/image_000002_99ac2dcd97a790f1.png)

## 7.1. Connection via TCP/IP

In the Transmission Control Protocol/Internet Protocol (TCP/IP) connection scenario the system that is using HLBS is one autarkic unit that is connected via an ethernet cable with the client computer. This architecture is also shown in ▶Figure 7.2. Whether the connection is established directly or indirectly via one or multiple switches does not matter here. However, if the connection via TCP/IP is chosen, the following configuration SHALL be possible within the unit without the need of calling the ▶configureService operation:

- customizable device name

• Dynamic Host Configuration Protocol (DHCP) and manual mode

- Internet Protocol Version 4 (IPv4) and Internet Protocol Version 6 (IPv6) configuration

- subnet configuration

- Transport Layer Security (TLS) 1.2 end-to-end encryption between client and server

- mutual client and server authentication

- customizable port on which the HLBS runs

<!-- page: 67 -->

![Figure](images/image_000003_b96a625100b39c03.png)

# 7.2. Connection via USB

In the Universal Serial Bus (USB) connection scenario the system that is using HLBS is split into two components. The first component is the actual unit which processes the request (e.g. acquisition of a facial image). This unit is connected via an USB-cable to the client computer where the second component of the system resides. The component on the client computer acts as a driver and implements the HLBS. This architecture is also shown in ▶Figure 7.3. The component on the client computer SHALL have support for configuring the port on which the HLBS runs without the need to call ▶configureService. The set port SHALL only be available as loopback interface.

<!-- page: 68 -->

![Figure](images/image_000004_b62f1dd67816cd26.png)

<!-- page: 69 -->

# 8. Service Definitions

Due to the generic structure of HLBS (e.g. support for custom user commands implemented by developers) it is necessary to define Service Definitions. These Service Definitions show different characteristics for each individual service including their minimum requirements.

## 8.1. Service Definition Facial Image Acquisition System

This Service Definition specifies requirements for a Facial Image Acquisition System (FIAS) that implements HLBS as communication interface.

There are two operation modes that SHALL be supported by the FIAS. These modes are the automated mode and the manual mode. Both modes SHALL be implemented within the following service definition.

### 8.1.1. ServiceInformation

When the ▶getAllServices operation is requested at least the ▶ServiceInformation shown in ▶Table 8.1 SHALL be returned. Further parameters are vendor specific and SHALL be set as well.

<table><tr><td>Parameter ID</td><td>Description</td><td>Type</td><td>Value</td></tr><tr><td>Id</td><td>Unique UUID of the service.</td><td>xsd: string</td><td>1411ad9f-58e6-4d3c-816d-7fe9d7b67336</td></tr><tr><td>Name</td><td>Name of the service.</td><td>xsd: string</td><td>Facial Image Acquisition System</td></tr><tr><td>Version</td><td>Version of BSI TR-03121 of the implemented service.</td><td>xsd: string</td><td>e.g. 6.0</td></tr></table>

Table 8.1 FIAS ServiceInformation

### 8.1.2. Configuration

At least the configuration options listed in ▶Table 8.2 SHALL be available for the ▶configureService operation. These configuration options including their allowed and default values SHALL also be part of the serviceDescriptionXML that is returned with the ▶getServiceDescription operation.

<table><tr><td>Parameter ID</td><td>Description</td><td>Type</td><td>Possible Values</td></tr><tr><td>Purpose</td><td>The purpose of the facial image acquisition.</td><td>▶hlbs:ServiceType</td><td>enrolment, identification, verification, other (e.g. purpose is ambiguous)</td></tr><tr><td>ApplicationProfile</td><td>Relevant Application Profile to be used for the acquisition process and its results.</td><td>▶hlbs:ApplicationProfile</td><td>Choice of the implemented Application Profiles (e.g. BCL_ManualBorderControl)</td></tr></table>

<!-- page: 70 -->

<table><tr><td>Parameter ID</td><td>Description</td><td>Type</td><td>Possible Values</td></tr><tr><td>InitialVerticalPosition</td><td>Sets the initial absolute vertical position of the camera&#x27;s field of view. In case a multi camera solution is used, it SHALL NOT be possible to set the camera&#x27;s field of view to a position where a merge image of two or more cameras is created.</td><td>xsd:float</td><td>Range: [0, ..., 1]Lowest position: 0Middle position: 0.5Highest position: 1</td></tr><tr><td>InitialIlluminationLevel</td><td>Sets the initial absolute illumination brightness.</td><td>xsd:float</td><td>Range: [0, ..., 1]Lowest position: 0Middle position: 0.5Highest position: l</td></tr><tr><td>InitialOperationMode</td><td>Sets the operation mode that SHALL be used, once the service has been started.</td><td>xsd:string</td><td>automated, manual</td></tr><tr><td>TimeOut</td><td>Sets the timeout for acquisitions in milliseconds for the automated operation mode.</td><td>xsd:int</td><td>Arbitrary ValueDefault:0 (no timeout)</td></tr></table>

Table 8.2 FIAS Configuration

# 8.1.3. User Commands

When the ▶signalUserCommand operation is executed the user commands shown in ▶Table 8.3 SHALL be supported in case the existence column is set to REQUIRED and MAY be supported in case the existence column is set to OPTIONAL. Conditional commands SHALL only be available if the manual operation mode is in use, except for the CropManually, acceptImage and rejectImage command. In case a user command is not allowed at a certain point of time during the execution of the service the user SHALL be informed via the ▶getServiceFeedback operation. The user commands of ▶Table 8.3 SHALL also be present within the serviceDescriptionXML that is returned with the ▶getServiceDescription operation.

<table><tr><td>Parameter ID</td><td>M/O/C1</td><td>Description</td><td>Name and type</td><td>Possible Values</td></tr><tr><td>Cancel</td><td>M</td><td>Abort/Terminate a running capture.</td><td>-</td><td>-</td></tr><tr><td>Capture</td><td>M/C</td><td>Force capturing the currently showing camera&#x27;s field of view. This overrules the result of a live-QA. This command SHALL only usable when the live image is visible during the capture process.</td><td>-</td><td>-</td></tr><tr><td>SwitchMode</td><td>M/C</td><td>Allows the switch between the manual and automated operation mode. This command SHALL only usable when the live image is visible during the capture process.</td><td>-</td><td>-</td></tr></table>

1 Mandatory / Optional / Conditional

<!-- page: 71 -->

<table><tr><td>Parameter ID</td><td>M/O/C1</td><td>Description</td><td>Name and type</td><td>Possible Values</td></tr><tr><td>Trigger AutoFocus</td><td>C</td><td>Manual (anew) usage of the auto focus of the camera in order to focus a face positioned infront of the camera. This command SHALL only be available in manual mode.</td><td>-</td><td>-</td></tr><tr><td>SetManual FocusPoint</td><td>C</td><td>Sets the focus of the camera&#x27;s field of view to the given absolute focus distance in cm. This command SHALL only be available in manual mode.</td><td>Focusxsd:float</td><td>Range: [40, ..., 100]Nearest focus: 40cmFarest focus: 100cm</td></tr><tr><td>TriggerAuto Height Adjustment</td><td>C</td><td>Manual (anew) usage of the auto height adjustment. The camera&#x27;s field of view will be adjusted according to the body height of the traveler, so that the traveler&#x27;s face is well-seen in the camera&#x27;s field of view. This command SHALL only be available in manual mode.</td><td>-</td><td>-</td></tr><tr><td>SetVertical Position</td><td>C</td><td>Sets the absolute vertical position of the camera&#x27;s field of view. In case a multi camera solution is used, it SHALL NOT be possible to set the camera&#x27;s field of view to a position where a merge image of two or more cameras is created. This command SHALL only be available in manual mode.</td><td>Positionxsd:float</td><td>Range: [0, ..., 1]Lowest position: 0Middle position: 0.5Highest position: 1</td></tr><tr><td>Increment Vertical Position</td><td>C</td><td>Stepwise increment the vertical position of the camera&#x27;s field of view by the defined value in cm, maximum to the highest position. In case a multi camera solution is used, it SHALL NOT be possible to set the camera&#x27;s field of view to a position where a merge image of two or more cameras is created. This command SHALL only be available in manual mode.</td><td>Stepxsd:int</td><td>Arbitrary Value</td></tr></table>

1 Mandatory / Optional / Conditional

<!-- page: 72 -->

<table><tr><td>Parameter ID</td><td>M/O/C1</td><td>Description</td><td>Name and type</td><td>Possible Values</td></tr><tr><td>Decrement Vertical Position</td><td>C</td><td>Stepwise decrement the vertical position of the camera&#x27;s field of view by the defined value in cm, maximum to the lowest position. In case a multi camera solution is used, it SHALL NOT be possible to set the camera&#x27;s field of view to a position where a merge image of two or more cameras is created. This command SHALL only be available in manual mode.</td><td>Stepxsd:int</td><td>Arbitrary Value</td></tr><tr><td>SetAbsolute Illumination Level</td><td>C</td><td>Set the absolute face illumination-brightness. This command SHALL only be available in manual mode.</td><td>Levelxsd:float</td><td>Range: [0, ..., 1] Minimum brightness: 0 Middle brightness: 0.5 Maximum brightness: 1</td></tr><tr><td>Increment Illumination Level</td><td>C</td><td>Stepwise increment of the face illumination-brightness at the given proportion of the maximum brightness. This command SHALL only be available in manual mode.</td><td>Stepxsd:float</td><td>Range: [0, ..., 1]</td></tr><tr><td>Decrement Illumination Level</td><td>C</td><td>Stepwise decrement of the face illumination-brightness at the given proportion of the maximum brightness. This command SHALL only be available in manual mode.</td><td>Stepxsd:float1</td><td>Range: [0, ..., 1]</td></tr><tr><td>CropManually</td><td>M/C</td><td>After capturing a facial image the operator SHALL have the option to crop the image manually. Thereby the automated cropping will be overruled. The command SHALL NOT be useable anytime else. The source of the image dimensions is the 0AEntireImage feedback.</td><td>Region \h1bs:ImageRegion</td><td>The area to be cropped in is defined by the point of the upper left corner (x1, y1) and the point of the bottom right corner (x2, y,2). Range x1 and x2: [0, ..., Image width in pixel] Range y1 and y2: [0, ..., Image height in pixel]</td></tr></table>

1 Mandatory / Optional / Conditional

<!-- page: 73 -->

<table><tr><td>Parameter ID</td><td>M/O/C1</td><td>Description</td><td>Name and type</td><td>Possible Values</td></tr><tr><td>RotateManually</td><td>M/C</td><td>After capturing a facial image the operator SHALL have the option to rotate the image manually. Thereby the automated de-rotation will be overruled. The command SHALL NOT be useable anytime else. The rotation axis SHALL be the center of the QACroppedFacialImage. Furthermore, the absolute value SHALL always be used, i.e. the rotation always starts from the original image (without rotation) and not relative to a possible previous rotation.</td><td>Anglexsd:float</td><td>Amount of clockwise rotation in degree within the range [0.0,..., 360.0[, where 0.0 means no rotation.</td></tr><tr><td>AcceptImage</td><td>M/C</td><td>After capturing a facial image the operator SHALL have the option to accept the image using this command. The command SHALL NOT be useable anytime else.</td><td>-</td><td>-</td></tr><tr><td>RejectImage</td><td>M/C</td><td>After capturing a facial image the operator SHALL have the option to reject the image using this command. The command SHALL NOT be useable anytime else. Note, that information about the acquisition of a rejected image SHALL still be part of a log. Only the record itself SHALL NOT be stored in the log anymore.</td><td>-</td><td>-</td></tr></table>

Table 8.3 FIAS UserCommands

# 8.1.4. Feedback

When the \getServiceFeedback operation is executed the feedbackElements shown in ▶Table 8.4 SHALL be returned in case the existence column is set to REQUIRED and MAY be returned in case the existence column is set to OPTIONAL. Conditional feedback SHALL only be available if the manual operation mode is in use. Furthermore the userCommands* SHALL contain the \h1bs:UserCommandInfo for each implemented \h1bs:UserCommand that is currently allowed to be used. E.g. for the \h1bs:UserCommand IncrementIlluminationLevel the value not-allowed is to be returned if the maximum illumination-brightness is already reached. The possible feedbackElements* of \Table 8.4 SHALL also be part of the serviceDescriptionXML that is returned with the \getServiceDescription.

1 Mandatory / Optional / Conditional

<!-- page: 74 -->

<table><tr><td>Parameter ID</td><td>M/O/C2</td><td>Description</td><td>Type</td><td>Possible Values</td></tr><tr><td>LiveStatus</td><td>M</td><td>Transmission of status information of the FIAS during the running capture process for further processing within the client software.</td><td>xsd: string</td><td>Initializing (service initializes) SearchingFace (searching for face), FaceRecognized (face detected), Capturing (capture is running), StepBack (face is too close), StepForward (face is too far in the background), StepLeft (face is too far left), StepRight (face is too far right), MoveUp (face is too far down), MoveDown (face is too far up), StandStill (face is too much in movement), LookStraight (face is not facing frontal), OpenEyes (eyes are closed), CloseMouth (mouth is opened), MultipleFaces (multiple faces detected), PerformingQA (software-based QA is running), AssessQuality (operator is asked to accept or reject an acquired image)</td></tr><tr><td>LiveImage</td><td>M</td><td>Contains a live image of the constantly acquired live stream of the camera of the FIAS.</td><td>▶h1bs: Image</td><td>Image in a common data format (e.g. jpeg or bmp) is expected.</td></tr><tr><td>LiveCropped FacialImage</td><td>M</td><td>As soon as a face is within the acquisition area of the FIAS, with this parameter a cropped facial image is transmitted.</td><td>▶h1bs: Image</td><td>Image in a common data format (e.g. jpeg or bmp) is expected.</td></tr><tr><td>Current Focus Point</td><td>C</td><td>Returns the current absolute focus distance of the camera&#x27;s field of view in cm. This feedback SHALL only be available in manual mode.</td><td>xsd: float</td><td>Range: [40, ..., 100]</td></tr></table>

$ ^{2} $  Mandatory / Optional / Conditional

<!-- page: 75 -->

<table><tr><td>Parameter ID</td><td>M/O/C2</td><td>Description</td><td>Type</td><td>Possible Values</td></tr><tr><td>Current Vertical Position</td><td>C</td><td>Returns the current absolute vertical position of the camera&#x27;s field of view. This feedback SHALL only be available in manual mode.</td><td>xsd: float</td><td>Range: [0, ..., 1]</td></tr><tr><td>Current Illumination Level</td><td>C</td><td>Returns the current absolute face illumination-brightness. This feedback SHALL only be available in manual mode.</td><td>xsd: float</td><td>Range: [0, ..., 1]</td></tr><tr><td>QAFeedback</td><td>M/C</td><td>Returns the Face-Feedback node of the TR-03121 XML Schema (see h1bs5v1.xsd) containing all relevant quality information to assist the operator in his or her quality assessment. This feedback SHALL only be returned for the manual operator assessment after the FIAS has made a capture.</td><td>xsd: string</td><td>See TR-03121 XML Schema</td></tr><tr><td>QAEntire FacialImage</td><td>M/C</td><td>Returns the entire image that MAY be used for re-cropping the captured facial image. This feedback SHALL only be returned for the manual operator assessment after the FIAS has made a capture. The h1bs:ImageRegion SHALL mark the image section of the QACroppedFacialImage.</td><td>h1bs: Image</td><td>Image in a common data format (e.g. jpeg or bmp) is expected.</td></tr><tr><td>QACropped FacialImage</td><td>M/C</td><td>Returns the cropped image that shall be assessed by the operator. This feedback SHALL only be returned for the manual operator assessment after the FIAS has made a capture.</td><td>h1bs: Image</td><td>Image in a common data format (e.g. jpeg or bmp) is expected.</td></tr></table>

$ ^{2} $  Mandatory / Optional / Conditional

<!-- page: 76 -->

<table><tr><td>Parameter ID</td><td>M/O/C2</td><td>Description</td><td>Type</td><td>Possible Values</td></tr><tr><td>QACropped FacialImageRotation</td><td>M/C</td><td>Returns the current rotation of the cropped image that shall be assessed by the operator. This feedback SHALL only be returned for the manual operator assessment after the Basic Facial Image Acquisition System has made a capture. It SHALL be updated in case the operator has changed the rotation manually.</td><td>xsd:float</td><td>Amount of clockwise rotation in degree within the range [0.0, ..., 360.0], where 0.0 means no rotation.</td></tr></table>

Table 8.4 FIAS Feedback Elements

# 8.1.5. Results

The ▶getResults operation returns the resultElements* as ▶hlbs:KeyValue . The key-value pairs that SHALL be returned are shown in ▶Table 8.5. The possible results of ▶Table 8.4 SHALL also be part of the serviceDescriptionXML that is returned with the ▶getServiceDescription .

<table><tr><td>Parameter ID</td><td>Description</td><td>Type</td><td>Possible Values</td></tr><tr><td>Result</td><td>Description of the result of the image acquisition.</td><td>xsd:string</td><td>Success (acquisition successful), Canceled (acquisition canceled), TimeOutWithImage (time out and image with insufficient quality captured), TimeOut WithoutImage (time out and no image captured), CameraFailure (camera failure)</td></tr><tr><td>FaceAcquisition</td><td>Contains the full XML root element FaceAcquisition (see TR-03121 XML biotypes5v1.xsd) which logs the entire acquisition process, including quality information and the finally accepted facial image as record. The data format, compression and file size of the record SHALL comply with the configured ApplicationProfile.</td><td>xsd:string</td><td>See TR-03121 XML Schema</td></tr></table>

Table 8.5 FIAS Result Elements

# 8.2. Service Definition Basic Facial Image Acquisition System

This Service Definition specifies requirements for a Facial Image Acquisition System with basic functionality (e.g. used for Supervised Facial Image Acquisition without Central Identity Register (CIR) Lookup) that implements HLBS as communication interface.

$ ^{2} $  Mandatory / Optional / Conditional

<!-- page: 77 -->

# 8.2.1. ServiceInformation

When the ▶getAllServices operation is requested at least the ▶ServiceInformation shown in ▶Table 8.6 SHALL be returned. Further parameters are vendor specific and SHALL be set as well.

<table><tr><td>Parameter ID</td><td>Description</td><td>Type</td><td>Value</td></tr><tr><td>Id</td><td>Unique UUID of the service.</td><td>xsd: string</td><td>ac9317c9-46d5-4925-80cf-0cb45d73ef3d</td></tr><tr><td>Name</td><td>Name of the service.</td><td>xsd: string</td><td>Basic Facial Image Acquisition System</td></tr><tr><td>Version</td><td>Version of BSI TR-03121 of the implemented service.</td><td>xsd: string</td><td>e.g. 6.0</td></tr></table>

Table 8.6 Basic Facial Image Acquisition System ServiceInformation

# 8.2.2. Configuration

At least the configuration options listed in ▶Table 8.7 SHALL be available for the ▶configureService operation. These configuration options including their allowed and default values SHALL also be part of the serviceDescriptionXML that is returned with the ▶getServiceDescription operation.

<table><tr><td>Parameter ID</td><td>Description</td><td>Type</td><td>Possible Values</td></tr><tr><td>Purpose</td><td>The purpose of the facial image acquisition.</td><td>▶hlbs:ServiceType</td><td>enrolment, identification, verification, other (e.g. purpose is ambiguous)</td></tr><tr><td>ApplicationProfile</td><td>Relevant Application Profile to be used for the acquisition process and its results.</td><td>▶hlbs:ApplicationProfile</td><td>Choice of the implemented Application Profiles (e.g. IMA_MultiModalProcessingImmigrationAuthoritiesEES)</td></tr><tr><td>TimeOut</td><td>Sets the timeout for acquisitions in milliseconds for the automated operation mode.</td><td>xsd:int</td><td>Arbitrary ValueDefault:0 (no timeout)</td></tr></table>

Table 8.7 Basic Facial Image Acquisition System Configuration

# 8.2.3. User Commands

When the ▶signalUserCommand operation is executed the user commands shown in ▶Table 8.8 SHALL be supported in case the existence column is set to REQUIRED and MAY be supported in case the existence column is set to OPTIONAL. Conditional commands SHALL only be available if the manual operation mode is in use, except for the CropManually, acceptImage and rejectImage command. In case a user command is not allowed at a certain point of time during the execution of the service the user SHALL be informed via the ▶getServiceFeedback operation. The user commands of ▶Table 8.8 SHALL also be present within the serviceDescriptionXML that is returned with the ▶getServiceDescription operation.

<table><tr><td>Parameter ID</td><td>M/O/C3</td><td>Description</td><td>Type</td><td>Possible Values</td></tr><tr><td>Cancel</td><td>M</td><td>Abort/Terminate a running capture.</td><td>-</td><td>-</td></tr></table>

3 Mandatory / Optional / Conditional

<!-- page: 78 -->

<table><tr><td>Parameter ID</td><td>M/O/C3</td><td>Description</td><td>Type</td><td>Possible Values</td></tr><tr><td>Capture</td><td>M/C</td><td>Force capturing the currently showing camera&#x27;s field of view. This overrules the result of a live-QA. This command SHALL only usable when the live image is visible during the capture process.</td><td>-</td><td>-</td></tr><tr><td>CropManually</td><td>M/C</td><td>After capturing a facial image the operator SHALL have the option to crop the image manually. Thereby the automated cropping will be overruled. The command SHALL NOT be useable anytime else. The source of the image dimensions is the 0AEntireImage feedback.</td><td>Region &gt;h1bs:Image Region</td><td>The area to be cropped in is defined by the point of the upper left corner (x1, y1) and the point of the bottom right corner (x2, y,2). Range x1 and x2: [θ, ..., Image width in pixel] Range y1 and y2: [θ, ..., Image height in pixel]</td></tr><tr><td>RotateManually</td><td>M/C</td><td>After capturing a facial image the operator SHALL have the option to rotate the image manually. Thereby the automated de-rotation will be overruled. The command SHALL NOT be useable anytime else. The rotation axis SHALL be the center of the QACroppedFacialImage. Furthermore, the absolute value SHALL always be used, i.e. the rotation always starts from the original image (without rotation) and not relative to a possible previous rotation.</td><td>Angle xsd:float</td><td>Amount of clockwise rotation in degree within the range [θ. θ, ..., 360 .θ[, where θ . θ means no rotation.</td></tr><tr><td>AcceptImage</td><td>M/C</td><td>After capturing a facial image the operator SHALL have the option to accept the image using this command. The command SHALL NOT be useable anytime else.</td><td>-</td><td>-</td></tr><tr><td>RejectImage</td><td>M/C</td><td>After capturing a facial image the operator SHALL have the option to reject the image using this command. The command SHALL NOT be useable anytime else. Note, that information about the acquisition of a rejected image SHALL still be part of a log. Only the record itself SHALL NOT be stored in the log anymore.</td><td>-</td><td>-</td></tr></table>

Table 8.8 Basic Facial Image Acquisition System UserCommands

$ ^{3} $  Mandatory / Optional / Conditional

<!-- page: 79 -->

# 8.2.4. Feedback

When the ▶getServiceFeedback operation is executed the feedbackElements shown in ▶Table 8.9 SHALL be returned in case the existence column is set to REQUIRED and MAY be returned in case the existence column is set to OPTIONAL. Conditional feedback SHALL only be available if the manual operation mode is in use. Furthermore the userCommands* SHALL contain the ▶h1bs:UserCommandInfo for each implemented ▶h1bs:UserCommand that is currently allowed to be used. E.g. for the ▶h1bs:UserCommand IncrementIlluminationLevel the value not-allowed is to be returned if the maximum illumination-brightness is already reached. The possible feedbackElements* of ▶Table 8.9 SHALL also be part of the serviceDescriptionXML that is returned with the ▶getServiceDescription.

<table><tr><td>Parameter ID</td><td>M/O/C4</td><td>Description</td><td>Type</td><td>Possible Values</td></tr><tr><td>LiveStatus</td><td>M</td><td>Transmission of status information of the Basic Facial Image Acquisition System during the running capture process for further processing within the client software.</td><td>xsd: string</td><td>Initializing (service initializes) SearchingFace (searching for face), FaceRecognized (face detected), Capturing (capture is running), StepBack (face is too close), StepForward (face is too far in the background), StepLeft (face is too far left), StepRight (face is too far right), MoveUp (face is too far down), MoveDown (face is too far up), StandStill (face is too much in movement), LookStraight (face is not facing frontal), OpenEyes (eyes are closed), CloseMouth (mouth is opened), MultipleFaces (multiple faces detected), PerformingQA (software-based QA is running), AssessQuality (operator is asked to accept or reject an acquired image)</td></tr><tr><td>LiveImage</td><td>M</td><td>Contains a live image of the constantly acquired live stream of the camera of the Basic Facial Image Acquisition System.</td><td>▶hlbs: Image</td><td>Image in a common data format (e.g. jpeg or bmp) is expected.</td></tr></table>

4 Mandatory / Optional / Conditional

<!-- page: 80 -->

<table><tr><td>Parameter ID</td><td>M/O/C4</td><td>Description</td><td>Type</td><td>Possible Values</td></tr><tr><td>LiveCropped FacialImage</td><td>M</td><td>As soon as a face is within the acquisition area of the Basic Facial Image Acquisition System, with this parameter a cropped facial image is transmitted.</td><td>▶h1bs:Image</td><td>Image in a common data format (e.g. jpeg or bmp) is expected.</td></tr><tr><td>QAFeedback</td><td>M/C</td><td>Returns the Face-Feedback node of the TR-03121 XML Schema (see h1bs5v1 .xsd) containing all relevant quality information to assist the operator in his or her quality assessment. This feedback SHALL only be returned for the manual operator assessment after the Basic Facial Image Acquisition System has made a capture.</td><td>xsd: string</td><td>See TR-03121 XML Schema</td></tr><tr><td>QAEntire FacialImage</td><td>M/C</td><td>Returns the entire image that MAY be used for re-cropping the captured facial image. This feedback SHALL only be returned for the manual operator assessment after the Basic Facial Image Acquisition System has made a capture.The ▶h1bs:ImageRegion SHALL mark the image section of the QACroppedFacialImage.</td><td>▶h1bs:Image</td><td>Image in a common data format (e.g. jpeg or bmp) is expected.</td></tr><tr><td>QACropped FacialImage</td><td>M/C</td><td>Returns the cropped image that shall be assessed by the operator. This feedback SHALL only be returned for the manual operator assessment after the Basic Facial Image Acquisition System has made a capture. It SHALL be updated in case the operator has changed the cropping or rotation manually.</td><td>▶h1bs:Image</td><td>Image in a common data format (e.g. jpeg or bmp) is expected.</td></tr></table>

$ ^{4} $  Mandatory / Optional / Conditional

<!-- page: 81 -->

<table><tr><td>Parameter ID</td><td>M/O/C4</td><td>Description</td><td>Type</td><td>Possible Values</td></tr><tr><td>QACropped FacialImage Rotation</td><td>M/C</td><td>Returns the current rotation of the cropped image that shall be assessed by the operator. This feedback SHALL only be returned for the manual operator assessment after the Basic Facial Image Acquisition System has made a capture. It SHALL be updated in case the operator has changed the rotation manually.</td><td>xsd:float</td><td>Amount of clockwise rotation in degree within the range [0.0,..., 360.0], where 0.0 means no rotation.</td></tr></table>

Table 8.9 Basic Facial Image Acquisition System Feedback Elements

# 8.2.5. Results

The \getResults operation returns the resultElements* as \hlbs:KeyValue . The key-value pairs that SHALL be returned are shown in ▶Table 8.10. The possible results of ▶Table 8.9 SHALL also be part of the serviceDescriptionXML that is returned with the \getServiceDescription .

<table><tr><td>Parameter ID</td><td>Description</td><td>Type</td><td>Possible Values</td></tr><tr><td>Result</td><td>Description of the result of the image acquisition.</td><td>xsd:string</td><td>Success (acquisition successful), Canceled (acquisition canceled), TimeOutWithImage (time out and image with insufficient quality captured), TimeOut WithoutImage (time out and no image captured), CameraFailure (camera failure)</td></tr><tr><td>FaceAcquisition</td><td>Contains the full XML root element FaceAcquisition (see TR-03121 XML biotypes5v1.xsd) which logs the entire acquisition process, including quality information and the finally accepted facial image as record. The data format, compression and file size of the record SHALL comply with the configured ApplicationProfile.</td><td>xsd:string</td><td>See TR-03121 XML Schema</td></tr></table>

Table 8.10 Basic Facial Image Acquisition System Result Elements

# 8.3. Service Definition Facial Image Delivery System

This Service Definition specifies requirements for a Facial Image Delivery System with basic functionality (e.g. used for cropping and rotating images and for assessing the image quality) that implements HLBS as communication interface.

4 Mandatory / Optional / Conditional

<!-- page: 82 -->

# 8.3.1. ServiceInformation

When the ▶getAllServices operation is requested at least the ▶ServiceInformation shown in ▶Table 8.11 SHALL be returned. Further parameters are vendor specific and SHALL be set as well.

<table><tr><td>Parameter ID</td><td>Description</td><td>Type</td><td>Value</td></tr><tr><td>Id</td><td>Unique UUID of the service.</td><td>xsd: string</td><td>ac9317c9-46d5-4925-80cf-0cb45d73ef3e</td></tr><tr><td>Name</td><td>Name of the service.</td><td>xsd: string</td><td>Facial Image Delivery System</td></tr><tr><td>Version</td><td>Version of BSI TR-03121 of the implemented service.</td><td>xsd: string</td><td>e.g. 6.0</td></tr></table>

Table 8.11 Facial Image Delivery System ServiceInformation

# 8.3.2. Configuration

At least the configuration options listed in ▶Table 8.12 SHALL be available for the ▶configureService operation. These configuration options including their allowed and default values SHALL also be part of the serviceDescriptionXML that is returned with the ▶getServiceDescription operation.

<table><tr><td>Parameter ID</td><td>Description</td><td>Type</td><td>Possible Values</td></tr><tr><td>Purpose</td><td>The purpose of the facial image acquisition.</td><td>▶hlbs:ServiceType</td><td>enrolment, identification, verification, other (e.g. purpose is ambiguous)</td></tr><tr><td>ApplicationProfile</td><td>Relevant Application Profile to be used for the acquisition process and its results.</td><td>▶hlbs:ApplicationProfile</td><td>Choice of the implemented Application Profiles (e.g. ARE_ArrivalAttestationDocument)</td></tr><tr><td>AdjustAutomatically</td><td>Flag for enabling/disabling automatic image adjustments (cropping/rotating).</td><td>xsd:boolean</td><td>true, falseDefault:true</td></tr><tr><td>FacialImages</td><td>The facial image(s) to be assessed and delivered.</td><td>▶hlbs:ImageList</td><td>Image(s) in a common data format (e.g. jpeg or bmp) is expected.</td></tr></table>

Table 8.12 Facial Image Delivery System Configuration

# 8.3.3. User Commands

When the ▶signalUserCommand operation is executed the user commands shown in ▶Table 8.13 SHALL be supported in case the existence column is set to REQUIRED and MAY be supported in case the existence column is set to OPTIONAL. In case a user command is not allowed at a certain point of time during the execution of the service the user SHALL be informed via the ▶getServiceFeedback operation. The user commands of ▶Table 8.13 SHALL also be present within the serviceDescriptionXML that is returned with the ▶getServiceDescription operation.

<table><tr><td>Parameter ID</td><td>M/O/C5</td><td>Description</td><td>Type</td><td>Possible Values</td></tr><tr><td>Cancel</td><td>M</td><td>Abort/Terminate a running operation.</td><td>-</td><td>-</td></tr></table>

5 Mandatory / Optional / Conditional

<!-- page: 83 -->

<table><tr><td>Parameter ID</td><td>M/O/C5</td><td>Description</td><td>Type</td><td>Possible Values</td></tr><tr><td>CropManually</td><td>M/C</td><td>After the automatic cropping has been performed the operator SHALL have the option to crop the image manually. Thereby the automated cropping will be overruled. The command SHALL NOT be useable anytime else. The source of the image dimensions is the QAEntireImage feedback.</td><td>Region h1bs: Image Region</td><td>The area to be cropped in is defined by the point of the upper left corner (x1, y1) and the point of the bottom right corner (x2, y,2). Range x1 and x2: [0, ..., Image width in pixel] Range y1 and y2: [0, ..., Image height in pixel]</td></tr><tr><td>RotateManually</td><td>M/C</td><td>After the automatic rotation has been performed the operator SHALL have the option to rotate the image manually. Thereby the automated de-rotation will be overruled. The command SHALL NOT be useable anytime else. The rotation axis SHALL be the center of the QACropped-FacialImage. Furthermore, the absolute value SHALL always be used, i.e. the rotation always starts from the original image (without rotation) and not relative to a possible previous rotation.</td><td>Angle xsd:float</td><td>Amount of clockwise rotation in degree within the range [0.0, ..., 360.0], where 0.0 means no rotation.</td></tr><tr><td>AcceptImage</td><td>M/C</td><td>After delivering a facial image the operator SHALL have the option to accept the image using this command. The command SHALL NOT be useable anytime else.</td><td>-</td><td>-</td></tr><tr><td>RejectImage</td><td>M/C</td><td>After delivering a facial image the operator SHALL have the option to reject the image using this command. The command SHALL NOT be useable anytime else. Note, that information about the acquisition of a rejected image SHALL still be part of a log. Only the record itself SHALL NOT be stored in the log anymore.</td><td>-</td><td>-</td></tr></table>

Table 8.13 Facial Image Delivery System UserCommands

# 8.3.4. Feedback

When the ▶getServiceFeedback operation is executed the feedbackElements shown in ▶Table 8.14 SHALL be returned in case the existence column is set to REQUIRED and MAY be returned in case the existence column is set to OPTIONAL. Conditional feedback SHALL only be available if the manual operation mode is in use. Furthermore the userCommands* SHALL contain the ▶hlbs:UserCommandInfo for each implemented ▶hlbs:UserCommand that is currently allowed to be used. The possible feedbackElements* of ▶Table 8.14 SHALL also be part of the serviceDescriptionXML that is returned with the ▶getServiceDescription.

5 Mandatory / Optional / Conditional

<!-- page: 84 -->

<table><tr><td>Parameter ID</td><td>M/O/C6</td><td>Description</td><td>Type</td><td>Possible Values</td></tr><tr><td>LiveStatus</td><td>M</td><td>Transmission of status information of the Facial Image Delivery System during the running capture process for further processing within the client software.</td><td>xsd: string</td><td>Initializing (service initializes), PerformingQA (software-based QA is running), AssessQuality (operator is asked to accept or reject a delivered image)</td></tr><tr><td>QAFeedback</td><td>M/C</td><td>Returns the Face-Feedback node of the TR-03121 XML Schema (see h1bs5v1 .xsd) containing all relevant quality information to assist the operator in his or her quality assessment.</td><td>xsd: string</td><td>See TR-03121 XML Schema</td></tr><tr><td>QAEntire FacialImage</td><td>M/C</td><td>Returns the entire image that MAY be used for re-cropping the captured facial image. The ▶h1bs:I-mageRegion SHALL mark the image section of the QACroppedFacialImage.</td><td>▶h1bs: Image</td><td>Image in a common data format (e.g. jpeg or bmp) is expected.</td></tr><tr><td>QACropped FacialImage</td><td>M/C</td><td>Returns the cropped image that shall be assessed by the operator. It SHALL be updated in case the operator has changed the cropping or rotation manually.</td><td>▶h1bs: Image</td><td>Image in a common data format (e.g. jpeg or bmp) is expected.</td></tr><tr><td>QAcropped FacialImage Rotation</td><td>M/C</td><td>Returns the current rotation of the cropped image that shall be assessed by the operator. It SHALL be updated in case the operator has changed the rotation manually.</td><td>xsd:float</td><td>Amount of clockwise rotation in degree within the range [0.0, ..., 360.0], where 0.0 means no rotation.</td></tr></table>

Table 8.14 Facial Image Delivery System Feedback Elements

# 8.3.5. Results

The ▶getResults operation returns the resultElements* as ▶h1bs:KeyValue . The key-value pairs that SHALL be returned are shown in ▶Table 8.15. The possible results of ▶Table 8.14 SHALL also be part of the service-DescriptionXML that is returned with the ▶getServiceDescription .

$ ^{6} $  Mandatory / Optional / Conditional

<!-- page: 85 -->

<table><tr><td>Parameter ID</td><td>Description</td><td>Type</td><td>Possible Values</td></tr><tr><td>Result</td><td>Description of the result of the image delivery.</td><td>xsd: string</td><td>Success (delivery successful), Canceled (delivery canceled), Failure (failure during processing)</td></tr><tr><td>FaceAcquisition</td><td>Contains the full XML root element FaceDelivery (see TR-03121 XML biotypes5v1 .xsd) which logs the entire acquisition process, including quality information and the finally accepted facial image as record. The data format, compression and file size of the record SHALL comply with the configured ApplicationProfile.</td><td>xsd: string</td><td>See TR-03121 XML Schema</td></tr></table>

Table 8.15 Facial Image Delivery System Result Elements

# 8.4. Service Definition Fingerprint Acquisition

This service definition specifies requirements for a system acquiring fingerprints.

## 8.4.1. ServiceInformation

When the \getAllServices operation is requested at least the \hlbs:ServiceInformation shown in \Table 8.16 SHALL be returned. Further parameters are vendor specific and SHALL be set as well.

<table><tr><td>Parameter ID</td><td>Description</td><td>Type</td><td>Value</td></tr><tr><td>Id</td><td>Unique UUID of the service.</td><td>xsd: string</td><td>186266e5-3760-4d0c-b7ec-b866024e6b61</td></tr><tr><td>Name</td><td>Name of the service.</td><td>xsd: string</td><td>Fingerprint Acquisition</td></tr><tr><td>Version</td><td>Version of BSI TR-03121 of the implemented service.</td><td>xsd: string</td><td>e.g. 6.0</td></tr></table>

Table 8.16 Fingerprint Acquisition ServiceInformation

## 8.4.2. Configuration

At least the configuration options listed in ▶Table 8.17 SHALL be available for the ▶configureService operation. These configuration options including their allowed and default values SHALL also be part of the serviceDescriptionXML that is returned with the ▶getServiceDescription operation.

<table><tr><td>Parameter ID</td><td>Description</td><td>Type</td><td>Possible Values</td></tr><tr><td>Purpose</td><td>The purpose of the fingerprint image acquisition.</td><td>→hlbs:ServiceType</td><td>enrolment,identification, verification</td></tr><tr><td>ApplicationProfile</td><td>Relevant Application Profile to be used for the acquisition process and its results.</td><td>→hlbs:ApplicationProfile</td><td></td></tr><tr><td>Fingerprints ToAcquire</td><td>Fingerprints/slaps that shall be acquired.</td><td>→hlbs:BiometricCodeList</td><td>Codes for fingerprints (see →hlbs:Is019794FingerCode).</td></tr></table>

<!-- page: 86 -->

<table><tr><td>Parameter ID</td><td>Description</td><td>Type</td><td>Possible Values</td></tr><tr><td>Missing Fingers</td><td>DEPRECATED. Reports (temporary) missing fingers that can not be acquired, but have been requested to acquire.</td><td>xsd: string</td><td>FingerMissingList (see TR-03121 XML, h1bs1v1 .xsd) is used.</td></tr><tr><td>SlapClassifier</td><td>Configures whether the slap classification shall be performed or not. This SHALL only have effect when a slap acquisition is performed (see FingerprintsToAcquire).</td><td>xsd: string</td><td>activated (default), deactivated, evaluation (classification is only performed for internal evaluation purposes)</td></tr></table>

Table 8.17 Fingerprint Acquisition Configuration

# 8.4.3. User Commands

When the ▶signalUserCommand operation is executed the user commands shown in ▶Table 8.18 SHALL be supported by the service. In case a user command is not allowed at a certain point of time during the execution of the service the user SHALL be informed via the ▶getServiceFeedback operation. The user commands of ▶Table 8.18 SHALL also be present within the serviceDescriptionXML that is returned with the ▶getService-Description operation.

<table><tr><td>Parameter ID</td><td>Description</td><td>Type</td><td>Possible Values</td></tr><tr><td>Cancel</td><td>Abort/Terminate the running service. Command SHALL be executable at any time.</td><td>-</td><td>-</td></tr><tr><td>Capture</td><td>Force capturing the currently showing capture area of the fingerprint acquisition system. This overrules the result of a live-QA (pre-qualification). This command SHALL only usable when the live image is visible during the capture process.</td><td>-</td><td>-</td></tr><tr><td>Continue</td><td>Continue with the next capture or finalise the overall capture process after the last fingerprint has been captured. The command SHALL be executable when the intermediate result image is shown.</td><td>-</td><td>-</td></tr><tr><td>Discard</td><td>Reject the last capture (namely the intermediate result image) and start the capture process for it anew. The command SHALL be executable when the intermediate result image is shown.</td><td>-</td><td>-</td></tr><tr><td>DiscardAll</td><td>Reject all previous captures and start the overall capture process anew. The command SHALL be executable when the intermediate result image is shown.</td><td>-</td><td>-</td></tr><tr><td>UseSingleFinger AcquisitionFallback</td><td>In case a biometric subject is not capable to place the fingers of a slap on the fingerprint scanner this command may be used to activate the fallback acquisition of single fingers for this slap.</td><td>-</td><td>-</td></tr></table>

<!-- page: 87 -->

<table><tr><td>Parameter ID</td><td>Description</td><td>Type</td><td>Possible Values</td></tr><tr><td>SelectMissingFingers</td><td>In case one or more fingers are not available for capture (e.g. amputated, bandaged) missing fingers can be reported using this command. This command SHALL either be triggered for the entire acquisition before the actual acquisition or before each capture of a new finger/slap (e.g. when switching between left and right hand slap). Note, that in the later case the Feedback ExpectedFingers is REQUIRED to be send by the service beforehand. This command SHALL only be executable in the beforehand described scenarios.</td><td>xsd: string</td><td>FingerMissingList (see TR-03121 XML, h1bs1v1 .xsd) is used.</td></tr></table>

Table 8.18 Fingerprint Acquisition UserCommands

# 8.4.4. Feedback

Within the ▶h1bs:Feedback the feedbackElements* of ▶Table 8.19 as ▶h1bs:KeyValue SHALL be returned. Furthermore the userCommands* SHALL contain the ▶h1bs:UserCommandInfo for each implemented ▶h1bs:UserCommand . The possible feedbackElements* of ▶Table 8.19 SHALL also be part of the serviceDescriptionXML that is returned with the ▶getServiceDescription .

<!-- page: 88 -->

<table><tr><td>Parameter ID</td><td>M/O/C7</td><td>Description</td><td>Type</td><td>Possible Values</td></tr><tr><td>LiveStatus</td><td>O</td><td>Transmission of status information during the continuous capture process (live view) for further processing within the client software.</td><td>xsd: string</td><td>Initializing (service initializes), SelectMissingFingers (operator is asked to select missing fingers)SearchingFingers (searching for fingers), FingersRecognized (fingers detected), Capturing (capture is running), ReduceFinger Pressure (fingers are placed with too much pressure), RaiseFingerPressure (fingers are placed with too less pressure or are placed partly in the air), MoveFingersLeft (fingers are too far right), MoveFingersRight (fingers are too far left), MoveFingersForward (fingers are too far back), MoveFingersBackward (fingers are too far ahead), KeepFingersStill (fingers are too much in movement), PerformingQA (software-based QA is running), AssessQuality (operator is asked to accept or reject an acquired image)</td></tr><tr><td>ExpectedFingers</td><td>M</td><td>Indicates which finger(s) are expected to be captured for the current capture round.</td><td>►h1bs: Biometric CodeList</td><td>Codes for fingerprints (see ►h1bs: Iso19794 FingerCode).</td></tr><tr><td>LiveImage</td><td>O</td><td>Contains a live image of the constantly acquired live stream of the fingerprint scanner.</td><td>►h1bs: Image</td><td>Image in a common data format (e.g. jpeg or bmp) is expected.</td></tr><tr><td>Intermediate FingerAmount Mismatch</td><td>O</td><td>There is a problem with the amount of fingers that have been captured with the last intermediate fingerprint image.</td><td>xsd: string</td><td>TooLessFingers Captured (less fingers than expected have been captured), TooManyFingers Captured (more fingers than expected have been captured)</td></tr></table>

7 Mandatory / Optional / Conditional

<!-- page: 89 -->

<table><tr><td>Parameter ID</td><td>M/O/C7</td><td>Description</td><td>Type</td><td>Possible Values</td></tr><tr><td>Intermediate Fingerprint Images</td><td>M</td><td>Contains the fingerprints (segmented) that have been acquired last.</td><td>►hlbs: ImageList</td><td>Image in a common data format (e.g. jpeg or bmp) is expected.</td></tr><tr><td>Intermediate FingerCodes</td><td>M</td><td>Denotes the finger code of each returned intermediate fingerprint image.</td><td>►hlbs: Biometric CodeList</td><td>The order of the ►hlbs: Iso19794FingerCode elements in this list has to be the same as in the previous list of Intermediate FingerprintImages</td></tr><tr><td>Intermediate SlapImage</td><td>O</td><td>In case the acquisition is a slap acquisition, the slap image of the last capture SHALL be contained here.</td><td>►hlbs: Image</td><td>Image in a common data format (e.g. jpeg or bmp) is expected.</td></tr><tr><td>Intermediate FingerFeedback</td><td>M</td><td>Returns the FingerFeedback node of the TR-03121 XML Schema (see hlbs5v1 .xsd) containing all relevant quality, PAD and uniqueness information to assist the operator in his or her quality assessment. This feedback SHALL only be returned for the manual operator assessment after a finger capture has been made.</td><td>xsd: string</td><td>See TR-03121 XML Schema</td></tr></table>

Table 8.19 Fingerprint Acquisition Feedback Elements

# 8.4.5. Results

The ▶getResults operation returns the resultElements* as ▶hlbs:KeyValue . The key-value pairs that SHALL be returned are shown in ▶Table 8.20. The possible results of ▶Table 8.19 SHALL also be part of the service-descriptionXML that is returned with the ▶getServiceDescription .

<table><tr><td>Parameter ID</td><td>Description</td><td>Type</td><td>Possible Values</td></tr><tr><td>Result</td><td>Description of the result of the fingerprint image acquisition.</td><td>xsd : string</td><td>Success (acquisition successful), Canceled (acquisition canceled)</td></tr><tr><td>FingerAcquisition</td><td>Contains the full XML root element Finger-Acquisition (see TR-03121 XML biotypes5v1 .xsd), which logs the entire acquisition process, information about quality, PAD and uniqueness as well as the finally accepted fingerprint(s) as record(s). The data format, compression and file size of the record SHALL comply with the configured ApplicationProfile.</td><td>xsd : string</td><td>See TR-03121 XML Schema</td></tr></table>

Table 8.20 Fingerprint Acquisition Result Elements

7 Mandatory / Optional / Conditional

<!-- page: 90 -->

## 8.5. Service Definition Rolled Fingerprint Acquisition

This service definition specifies requirements for a system acquiring rolled fingerprints.

## 8.5.1. ServiceInformation

When the ▶getAllServices operation is requested at least the ▶hlbs:ServiceInformation shown in ▶Table 8.21 SHALL be returned. Further parameters are vendor specific and SHALL be set as well.

<table><tr><td>Parameter ID</td><td>Description</td><td>Type</td><td>Value</td></tr><tr><td>Id</td><td>Unique UUID of the service.</td><td>xsd: string</td><td>186266e5-3760-4d0c-b7ec-b866024e6b61</td></tr><tr><td>Name</td><td>Name of the service.</td><td>xsd: string</td><td>Rolled Fingerprint Acquisition</td></tr><tr><td>Version</td><td>Version of BSI TR-03121 of the implemented service.</td><td>xsd: string</td><td>e.g. 6.0</td></tr></table>

Table 8.21 Rolled Fingerprint Acquisition Service Information

## 8.5.2. Configuration

At least the configuration options listed in ▶Table 8.22 SHALL be available for the ▶configureService operation. These configuration options including their allowed and default values SHALL also be part of the serviceDescriptionXML that is returned with the ▶getServiceDescription operation.

<table><tr><td>Parameter ID</td><td>Description</td><td>Type</td><td>Possible Values</td></tr><tr><td>Purpose</td><td>The purpose of the fingerprint image acquisition.</td><td>▶hlbs:ServiceType</td><td>enrolment,identification, verification</td></tr><tr><td>ApplicationProfile</td><td>Relevant Application Profile to be used for the acquisition process and its results.</td><td>▶hlbs:ApplicationProfile</td><td>Choice of the implemented App-lication Profiles (e.g. ARE_ArrivalAttestation Document)</td></tr><tr><td>Fingerprints ToAcquire</td><td>Fingerprints that shall be acquired.</td><td>▶hlbs:BiometricCodeList</td><td>Codes for fingerprints (see ▶hlbs: Iso19794 FingerCode).</td></tr><tr><td>ReferenceFingerprints</td><td>GSAT 3.02 XML containing the reference fingerprint images as type 14 records in order to perform a control verification during the acquisition process.</td><td>▶hlbs:binary</td><td>Flat fingerprints of previous acquisition</td></tr></table>

Table 8.22 Rolled Fingerprint Acquisition Configuration

## 8.5.3. User Commands

When the ▶signalUserCommand operation is executed the user commands shown in ▶Table 8.23 SHALL be supported by the service. In case a user command is not allowed at a certain point of time during the execution of the service the user SHALL be informed via the ▶getServiceFeedback operation. The user commands of ▶Table 8.18 SHALL also be present within the serviceDescriptionXML that is returned with the ▶getService-Description operation.

<!-- page: 91 -->

<table><tr><td>Parameter ID</td><td>Description</td><td>Type</td><td>Possible Values</td></tr><tr><td>Cancel</td><td>Abort/Terminate the running service. Command SHALL be executable at any time.</td><td>-</td><td>-</td></tr><tr><td>Capture</td><td>Force capturing the currently showing capture area of the fingerprint acquisition system. This overrules the result of a live-QA (pre-qualification). This command SHALL only usable when the live image is visible during the capture process.</td><td>-</td><td>-</td></tr><tr><td>Continue</td><td>Continue with the next capture or finalise the overall capture process after the last fingerprint has been captured. The command SHALL be executable when the intermediate result image is shown.</td><td>-</td><td>-</td></tr><tr><td>Discard</td><td>Reject the last capture (namely the intermediate result image) and start the capture process for it anew. The command SHALL be executable when the intermediate result image is shown.</td><td>-</td><td>-</td></tr><tr><td>DiscardAll</td><td>Reject all previous captures and start the overall capture process anew. The command SHALL be executable when the intermediate result image is shown.</td><td>-</td><td>-</td></tr><tr><td>SelectMissingFingers</td><td>In case one or more fingers are not available for capture (e.g. amputated, bandaged) missing fingers can be reported using this command. This command SHALL either be triggered for the entire acquisition before the actual acquisition or before each capture of a new finger/slap (e.g. when switching between left and right hand slap). Note, that in the later case the Feedback ExpectedFingers is REQUIRED to be send by the service beforehand. This command SHALL only be executable in the beforehand described scenarios.</td><td>xsd: string</td><td>FingerMissingList (see TR-03121 XML, h1bs1v1 .xsd) is used.</td></tr></table>

Table 8.23 Rolled Fingerprint Acquisition UserCommands

# 8.5.4. Feedback

Within the ▶h1bs:Feedback the feedbackElements* of ▶Table 8.19 as ▶h1bs:KeyValue SHALL be returned. Furthermore the userCommands* SHALL contain the ▶h1bs:UserCommandInfo for each implemented ▶h1bs:UserCommand . The possible feedbackElements* of ▶Table 8.24 SHALL also be part of the serviceDescriptionXML that is returned with the ▶getServiceDescription .

<!-- page: 92 -->

<table><tr><td>Parameter ID</td><td>M/O/C8</td><td>Description</td><td>Type</td><td>Possible Values</td></tr><tr><td>LiveStatus</td><td>O</td><td>Transmission of status information during the continuous capture process (live view) for further processing within the client software.</td><td>xsd: string</td><td>Initializing (service initializes), SelectMissingFingers (operator is asked to select missing fingers) SearchingFingers (searching for fingers), FingersRecognized (fingers detected), Capturing (capture is running), ReduceFinger Pressure (fingers are placed with too much pressure), RaiseFingerPressure (fingers are placed with too less pressure or are placed partly in the air), MoveFingersLeft (fingers are too far right), MoveFingersRight (fingers are too far left), MoveFingersForward (fingers are too far back), MoveFingersBackward (fingers are too far ahead), KeepFingersStill (fingers are too much in movement), PerformingQA (software-based QA is running), AssessQuality (operator is asked to accept or reject an acquired image)</td></tr><tr><td>ExpectedFingers</td><td>M</td><td>Indicates which finger(s) are expected to be captured for the current capture round.</td><td>►h1bs: Biometric CodeList</td><td>Codes for fingerprints (see ►h1bs: Iso19794 FingerCode).</td></tr><tr><td>LiveImage</td><td>O</td><td>Contains a live image of the constantly acquired live stream of the fingerprint scanner.</td><td>►h1bs: Image</td><td>Image in a common data format (e.g. jpeg or bmp) is expected.</td></tr><tr><td>Intermediate Fingerprint Images</td><td>M</td><td>Contains the fingerprints (segmented) that have been acquired last.</td><td>►h1bs: ImageList</td><td>Image in a common data format (e.g. jpeg or bmp) is expected.</td></tr></table>

8 Mandatory / Optional / Conditional

<!-- page: 93 -->

<table><tr><td>Parameter ID</td><td>M/O/C8</td><td>Description</td><td>Type</td><td>Possible Values</td></tr><tr><td>Intermediate FingerFeedback</td><td>M</td><td>Returns the Fin- gerFeedback node of the TR-03121 XML Schema (see h1bs5v1 .xsd) con- taining all relevant quality, PAD and uni- queness informati- on to assist the opera- tor in his or her qua- lity assessment. This feedback SHALL on- ly be returned for the manual operator as- sessment after a fin- ger capture has been made.</td><td>xsd: string</td><td>See TR-03121 XML Schema</td></tr><tr><td>Intermediate ControlVerificati- on Feedback</td><td>O</td><td>Returns the result of the control verifica- tion. This feedback SHALL be returned for the manual opera- tor assessment.</td><td>xsd: string</td><td>undetermined (Application was unable to re- ceive a verification result), successful (Application determined a match between a reference and the captured fingerprint), failed (Application determines a no match between captured fin- gerprint and reference finger- print, but a match between captured fingerprint and ano- ther finger of the set of refe- rence fingerprints)</td></tr></table>

Table 8.24 Rolled Fingerprint Acquisition Feedback Elements

# 8.5.5. Results

The getResults operation returns the resultElements* as hlbs:KeyValue. The key-value pairs that SHALL be returned are shown in Table 8.25. The possible results of Table 8.24 SHALL also be part of the service-DescriptionXML that is returned with the getServiceDescription.

<table><tr><td>Parameter ID</td><td>Description</td><td>Type</td><td>Possible Values</td></tr><tr><td>Result</td><td>Description of the result of the fingerprint image acquisition.</td><td>xsd: string</td><td>Success (acquisition successful), Canceled (acquisition canceled)</td></tr></table>

8 Mandatory / Optional / Conditional

<!-- page: 94 -->

<table><tr><td>Parameter ID</td><td>Description</td><td>Type</td><td>Possible Values</td></tr><tr><td>FingerAcquisition</td><td>Contains the full XML root element Finger-Acquisition (see TR-03121 XML biotypes5v1 .xsd), which logs the entire acquisition process, information about quality, PAD and uniqueness as well as the finally accepted fingerprint(s) as record(s). The data format, compression and file size of the record SHALL comply with the configured ApplicationProfile.</td><td>xsd: string</td><td>See TR-03121 XML Schema</td></tr></table>

Table 8.25 Rolled Fingerprint Acquisition Result Elements

# 8.6. Service Definition for Self-Service System

In this section HLBS service definitions are given that are used for external evaluation of biometric acquisition components within self-service systems (SSSs) individually without executing the entire SSS process. The service definitions stated below mirrors feedback that is shown to the biometric subject infront of the SSS and returns a result that would also be returned in productive mode. Currently, this service definition is only intended for the BCL volume of this technical guideline.

## 8.6.1. Automated Acquisition of Slap Fingerprints

### 8.6.1.1. ServiceInformation

When the ▶getAllServices operation is requested at least the ▶hlbs:ServiceInformation shown in ▶Table 8.26 SHALL be returned. Further parameters are vendor specific and SHALL be set as well.

<table><tr><td>Parameter ID</td><td>Description</td><td>Type</td><td>Value</td></tr><tr><td>Id</td><td>Unique UUID of the ser-vice.</td><td>xsd: string</td><td>eb299a2a-00e6-4e3d-a569-d1e4cf-d2e8fa</td></tr><tr><td>Name</td><td>Name of the service.</td><td>xsd: string</td><td>Automated Acquisition Slap Fin-gerprints SSS</td></tr><tr><td>Version</td><td>Version of BSI TR-03121 of the implemented service.</td><td>xsd: string</td><td>e.g. 6.0</td></tr></table>

Table 8.26 Automated Acquisition of Slap Fingerprints ServiceInformation

### 8.6.1.2. Configuration

At least the configuration options listed in ▶Table 8.27 SHALL be available for the ▶configureService operation. These configuration options including their allowed and default values SHALL also be part of the serviceDescriptionXML that is returned with the ▶getServiceDescription operation.

<table><tr><td>Parameter ID</td><td>M/O9</td><td>Description</td><td>Type</td><td>Possible Values</td></tr><tr><td>Purpose</td><td>M</td><td>The purpose of the fingerprint image acquisition.</td><td>▶hlbs:ServiceType</td><td>enrolment, verification</td></tr><tr><td>RequestSlaps</td><td>M</td><td>Request the acquisition of the right and/or left hand slap.</td><td>▶hlbs:BiometricCodeList</td><td>▶hlbs:Iso19794FingerCode13 and/or 14 is expected within the list.</td></tr></table>

9 Mandatory / Optional

<!-- page: 95 -->

<table><tr><td>Parameter ID</td><td>M/O9</td><td>Description</td><td>Type</td><td>Possible Values</td></tr><tr><td>TimeoutMs</td><td>M</td><td>Maximum time in ms after which the acquisition process will abort, in case no fingerprints have been acquired.</td><td>xsd:int</td><td>Arbitrary value (default: 0)</td></tr><tr><td>SlapClassifier</td><td>O</td><td>Configures whether the slap classification shall be performed or not. This SHALL only have effect when a slap acquisition is performed (see FingerprintsToAcquire).</td><td>xsd:string</td><td>activated (default), deactivated, evaluation (classification is only performed for internal evaluation purposes)</td></tr></table>

Table 8.27 Automated Acquisition of Slap Fingerprints Configuration

# 8.6.1.3. User Commands

When the ▶signalUserCommand operation is executed the user commands shown in ▶Table 8.28 SHALL be supported by the service. In case a user command is not allowed at a certain point of time during the execution of the service the user SHALL be informed via the ▶getServiceFeedback operation. The user commands of ▶Table 8.28 SHALL also be present within the serviceDescriptionXML that is returned with the ▶getService-Description operation.

<table><tr><td>Parameter ID</td><td>Description</td></tr><tr><td>Cancel</td><td>Abort/Terminate the running service. Command SHALL be executable at any time.</td></tr></table>

Table 8.28 Automated Acquisition of Slap Fingerprints UserCommands

# 8.6.1.4. Feedback

Within the ▶hlbs:Feedback the feedbackElements* of ▶Table 8.29 as ▶hlbs:KeyValue SHALL be returned. Furthermore the userCommands* SHALL contain the ▶hlbs:UserCommandInfo for each implemented ▶hlbs:UserCommand . The possible feedbackElements* of ▶Table 8.29 SHALL also be part of the serviceDescriptionXML that is returned with the ▶getServiceDescription .

<table><tr><td>Parameter ID</td><td>M/O10</td><td>Description</td><td>Type</td><td>Possible Values</td></tr><tr><td>ExpectedSlap</td><td>M</td><td>Indicates which slap is currently expected to be captured.</td><td>▶hlbs: Iso19794 FingerCode</td><td>13 or 14</td></tr></table>

9 Mandatory / Optional

$ ^{10} $  Mandatory / Optional

<!-- page: 96 -->

<table><tr><td>Parameter ID</td><td>M/O10</td><td>Description</td><td>Type</td><td>Possible Values</td></tr><tr><td>LiveInformation</td><td>M</td><td>Transmission of status information during the continuous capture process (live view) for further processing within the client software.</td><td>xsd: string</td><td>Initializing (service initializes), SearchingSlap (searching for slap), SlapRecognized (slap detected), Capturing (capture is running), ReduceSlapPressure (slap is placed with too much pressure), RaiseSlapPressure (slap is placed with too less pressure or is placed partly in the air), MoveSlapLeft (slap is too far right), MoveSlapRight (slap is too far left), MoveSlapForward (slap is too far back), MoveSlapBackward (slap is too far ahead), KeepStill (fingers are too much in movement)</td></tr><tr><td>LiveFingerprint Image</td><td>O</td><td>Contains a live image of the constantly acquired live stream of the fingerprint scanner.</td><td>»hlbs: Image</td><td>Image in a common data format (e.g. jpeg or bmp) is expected.</td></tr><tr><td>LiveEnvironment SurveillanceImage</td><td>O</td><td>Contains a live image of the constantly acquired live stream of the environment surveillance camera.</td><td>»hlbs: Image</td><td>Image in a common data format (e.g. jpeg or bmp) is expected.</td></tr><tr><td>LiveFingerprint Scanner SurveillanceImage</td><td>O</td><td>Contains a live image of the constantly acquired live stream of the fingerprint scanner surveillance camera.</td><td>»hlbs: Image</td><td>Image in a common data format (e.g. jpeg or bmp) is expected.</td></tr></table>

Table 8.29 Automated Acquisition of Slap Fingerprints Feedback Elements

# 8.6.1.5. Results

The ▶getResults operation returns the resultElements*as ▶hlbs:KeyValue . The key-value pairs that SHALL be returned are shown in ▶Table 8.30. The possible results of ▶Table 8.29 SHALL also be part of the service-DescriptionXML that is returned with the ▶getServiceDescription .

$ ^{10} $  Mandatory / Optional

<!-- page: 97 -->

<table><tr><td>Parameter ID</td><td>M/O11</td><td>Description</td><td>Type</td><td>Possible Values</td></tr><tr><td>Result</td><td>M</td><td>Description of the result of the fingerprint image acquisition.</td><td>xsd: string</td><td>Success (acquisition successful), Canceled (acquisition canceled), Timeout (acquisition aborted by system due to timeout), BiometricSubject Disappeared (acquisition aborted by system due to disappearance of biometric subject), FingerAmount Mismatch (acquisition failed due to finger amount mismatch for final slap image)</td></tr><tr><td>FingerAcquisition</td><td>M</td><td>Contains the full XML root element FingerAcquisition (see TR-03121 XML biotypes5v1 .xsd) with all relevant information about the process including its results as records. The requirements of the SSS Application Profile of the BCL Volume of this technical guideline apply.</td><td>xsd: string</td><td>See TR-03121 XML Schema</td></tr></table>

Table 8.30 Automated Acquisition of Slap Fingerprints Result Elements

# 8.6.2. Automated Acquisition of Facial Images

## 8.6.2.1. ServiceInformation

When the getAllServices operation is requested at least the https:ServiceInformation shown in Table 8.31 SHALL be returned. Further parameters are vendor specific and SHALL be set as well.

<table><tr><td>Parameter ID</td><td>Description</td><td>Type</td><td>Value</td></tr><tr><td>Id</td><td>Unique UUID of the service.</td><td>xsd: string</td><td>457b3255-568b-43ab-b63c-ccdd120da1fa</td></tr><tr><td>Name</td><td>Name of the service.</td><td>xsd: string</td><td>Automated Acquisition Facial Images SSS</td></tr><tr><td>Version</td><td>Version of BSI TR-03121 of the implemented service.</td><td>xsd: string</td><td>e.g. 6.0</td></tr></table>

Table 8.31 Automated Acquisition of Facial Images ServiceInformation

## 8.6.2.2. Configuration

At least the configuration options listed in ▶Table 8.32 SHALL be available for the ▶configureService operation. These configuration options including their allowed and default values SHALL also be part of the serviceDescriptionXML that is returned with the ▶getServiceDescription operation.

$ ^{11} $  Mandatory / Optional

<!-- page: 98 -->

<table><tr><td>Parameter ID</td><td>M/O12</td><td>Description</td><td>Type</td><td>Possible Values</td></tr><tr><td>Purpose</td><td>M</td><td>The purpose of the facial image acquisition.</td><td>▶hlbs:ServiceType</td><td>enrolment, verification</td></tr><tr><td>TimeoutMs</td><td>M</td><td>Maximum time in ms after which the acquisition process will abort, in case no facial images have been acquired.</td><td>xsd:int</td><td>Arbitrary value (default: 0)</td></tr></table>

Table 8.32 Automated Acquisition of Facial Images Configuration

# 8.6.2.3. User Commands

When the ▶signalUserCommand operation is executed the user commands shown in ▶Table 8.33 SHALL be supported by the service. In case a user command is not allowed at a certain point of time during the execution of the service the user SHALL be informed via the ▶getServiceFeedback operation. The user commands of ▶Table 8.33 SHALL also be present within the serviceDescriptionXML that is returned with the ▶getService-Description operation.

<table><tr><td>Parameter ID</td><td>Description</td></tr><tr><td>Cancel</td><td>Abort/Terminate the running service. Command SHALL be executable at any time.</td></tr></table>

Table 8.33 Automated Acquisition of Facial Images UserCommands

# 8.6.2.4. Feedback

Within the ▶hlbs:Feedback the feedbackElements* of ▶Table 8.34 as ▶hlbs:KeyValue SHALL be returned. Furthermore the userCommands* SHALL contain the ▶hlbs:UserCommandInfo for each implemented ▶hlbs:UserCommand . The possible feedbackElements* of ▶Table 8.34 SHALL also be part of the serviceDescriptionXML that is returned with the ▶getServiceDescription .

$ ^{12} $  Mandatory / Optional

<!-- page: 99 -->

<table><tr><td>Parameter ID</td><td>M/O13</td><td>Description</td><td>Type</td><td>Possible Values</td></tr><tr><td>LiveInformation</td><td>M</td><td>Transmission of status information during the continuous capture process (live view) for further processing within the client software.</td><td>xsd: string</td><td>Initializing (service initializes), SearchingFace (searching for face), FaceRecognized (face detected), Capturing (capture is running), StepBack (face is too close), StepForward (face is too far in the background), MoveLeft (face is too far right), MoveRight (face is too far left), MoveUp (face is too far down), MoveDown (face is too far up), StandStill (face is too much in movement), LookStraight (face is not facing frontal), OpenEyes (eyes are closed), CloseMouth (mouth is opened), MultipleFaces (multiple faces detected)</td></tr><tr><td>LiveFacial Image</td><td>O</td><td>Contains a live image of the constantly acquired live stream of the facial image camera.</td><td>▶hlbs: Image</td><td>Image in a common data format (e.g. jpeg or bmp) is expected.</td></tr></table>

Table 8.34 Automated Acquisition of Facial Images Feedback Elements

# 8.6.2.5. Results

The ▶getResults operation returns the resultElements*s as ▶hlbs:KeyValue . The key-value pairs that SHALL be returned are shown in ▶Table 8.35. The possible results of ▶Table 8.34 SHALL also be part of the service-DescriptionXML that is returned with the ▶getServiceDescription .

$ ^{13} $  Mandatory / Optional

<!-- page: 100 -->

<table><tr><td>Parameter ID</td><td>M/O14</td><td>Description</td><td>Type</td><td>Possible Values</td></tr><tr><td>Result</td><td>M</td><td>Description of the result of the facial image acquisition.</td><td>xsd: string</td><td>Success (acquisition successful), Canceled (acquisition canceled), Timeout (acquisition aborted by system due to timeout), BiometricSubject Disappeared (acquisition aborted by system due to disappearance of biometric subject)</td></tr><tr><td>FaceAcquisition</td><td>M</td><td>Contains the full XML root element Face-Acquisition (see TR-03121 XML biotypes5v1 .xsd) with all relevant information about the process including its results as records. The requirements of the SSS Application Profile of the BCL Volume of this technical guideline apply.</td><td>xsd: string</td><td>See TR-03121 XML Schema</td></tr></table>

Table 8.35 Automated Acquisition of Facial Images Result Elements

$ ^{14} $  Mandatory / Optional

<!-- page: 101 -->

List of Abbreviations

<table><tr><td>Abbreviation</td><td>Description</td></tr><tr><td>API</td><td>Application Programming Interface</td></tr><tr><td>BioAPI</td><td>Biometric Application Programming Interface</td></tr><tr><td>BSP</td><td>Biometric Service Provider</td></tr><tr><td>CIR</td><td>Central Identity Register</td></tr><tr><td>DHCP</td><td>Dynamic Host Configuration Protocol</td></tr><tr><td>FIAS</td><td>Facial Image Acquisition System</td></tr><tr><td>GUI</td><td>graphical user interface</td></tr><tr><td>HLBS</td><td>High Level Biometric Services</td></tr><tr><td>IPv4</td><td>Internet Protocol Version 4</td></tr><tr><td>IPv6</td><td>Internet Protocol Version 6</td></tr><tr><td>SOAP</td><td>Simple Object Access Protocol</td></tr><tr><td>SSS</td><td>self-service system</td></tr><tr><td>TCP/IP</td><td>Transmission Control Protocol/Internet Protocol</td></tr><tr><td>TLS</td><td>Transport Layer Security</td></tr><tr><td>UI</td><td>User Interface</td></tr><tr><td>USB</td><td>Universal Serial Bus</td></tr></table>

<!-- page: 102 -->

# Bibliography

[BIB_ISO_FACE] ISO/IEC 19794-5:2005 "Information technology - Biometric data interchange formats - Part 5: Face image data".

[BIB_ISO_FINGER] ISO/IEC 19794-4:2005 "Information technology - Biometric data interchange formats - Part 4: Finger image data".

[BIB_ISO_IRIS] ISO/IEC 19794-6:2005 "Information technology - Biometric data interchange formats - Part 6: Iris image data".

[BIB_ISO_MINUTIAE] ISO/IEC 19794-2:2005 "Information technology - Biometric data interchange formats - Part 2: Finger minutiae data".

[BIB_RFC2119] RFC 2119: Key words for use in RFCs to Indicate Requirement Levels.
