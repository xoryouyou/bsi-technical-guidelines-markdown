---
source: "tr/TR-03121-1_Biometrics_GID_5_2_1-OR.pdf"
doc: "TR-03121-1_Biometrics_GID_5_2_1-OR"
pages: 28
sha256: "5a6e0120de85f330c72456ddeebace7b03bc8b18f0710ecf57ebcc92e1c84e77"
converter: "baidu/Unlimited-OCR-2 (transformers 4.57.1, revision 5632329a32e1)"
figures: 3
converted: 2026-12-06
---

## Inhaltsverzeichnis

- [1.1 Changelog Version 5.2-draft1](#1-1-changelog-version-5-2-draft1)
- [1.2 Changelog Version 5.2-draft2](#1-2-changelog-version-5-2-draft2)
- [1.3.1 Changelog BSI TR-03121, General](#1-3-1-changelog-bsi-tr-03121-general)
- [1.3.2 Changelog BSI TR-03121, Part 1](#1-3-2-changelog-bsi-tr-03121-part-1)
- [1.4.1 Changelog BSI TR-03121, General](#1-4-1-changelog-bsi-tr-03121-general)
- [1.4.2 Changelog BSI TR-03121, Part 1](#1-4-2-changelog-bsi-tr-03121-part-1)
- [1.4.3 Changelog BSI TR-03121, Part 2, Volume HLBS](#1-4-3-changelog-bsi-tr-03121-part-2-volume-hlbs)
- [1.5.1 Changelog BSI TR-03121, General](#1-5-1-changelog-bsi-tr-03121-general)
- [2.1 Motivation and Objectives of Technical Guideline Biometrics](#2-1-motivation-and-objectives-of-technical-guideline-biometrics)
- [2.2 Target Audience and User](#2-2-target-audience-and-user)
- [2.3 Terminology](#2-3-terminology)
- [2.4 Business Process Modelling Notation (BPMN)](#2-4-business-process-modelling-notation-bpmn)
- [4 How to use this Technical Guideline](#4-how-to-use-this-technical-guideline)
- [5.1 Use cases](#5-1-use-cases)
- [5.2 XML schemas](#5-2-xml-schemas)
- [7.1 Organisation of the Function Modules](#7-1-organisation-of-the-function-modules)
- [7.2 Function Module Classes](#7-2-function-module-classes)
- [8.1 Organisation of the Partial Application Processes](#8-1-organisation-of-the-partial-application-processes)

<!-- page: 0 -->

BSI Technical Guideline TR-03121-1

# Biometrics for Public Sector Applications

Part 1: Framework

Version 5.2.1

![Figure](images/image_000000_b777a3b34cc507dd.png)

<!-- page: 1 -->

Federal Office for Information Security

PO Box 20 03 63

53133 Bonn

E-Mail: TRBiometrics@bsi.bund.de

Internet: https://www.bsi.bund.de

© Federal Office for Information Security 2021

<!-- page: 3 -->

# Table of Content

1 Changelog 1

1.1 Changelog Version 5.2-draft1 1

1.2 Changelog Version 5.2-draft2 1

1.3 Changelog Version 5.2-draft3 4

1.4 Changelog Version 5.2 7

1.5 Changelog Version 5.2.1 8

2 Introduction 10

2.1 Motivation and Objectives of Technical Guideline Biometrics 10

2.2 Target Audience and User 10

2.3 Terminology 10

2.4 Business Process Modelling Notation (BPMN) 11

3 Structure of Technical Guideline Biometrics 12

4 How to use this Technical Guideline 14

5 Logging scheme 15

5.1 Use cases 15

5.2 XML schemas 15

6 Application Profiles 16

7 Function Modules 17

7.1 Organisation of the Function Modules 17

7.2 Function Module Classes 17

8 Partial Application Processes 19

8.1 Organisation of the Partial Application Processes 19

List of Abbreviations 20

Bibliography 21

<!-- page: 4 -->

# List of figures

2.1. BPMN Symbols used for the Process Modelling .... 11

3.1. Class Diagram of the Technical Guidelines .... 13

<!-- page: 6 -->

# 1 Changelog

The following tables present the changes introduced to this Technical Guideline since version 5.1. The changelog lists the changes grouped per part of this Technical Guideline, per building block (Application Profile (AP), Partial Application Process (PAP), Task, Function Module (FM)) or element (section, table, figure).

## 1.1 Changelog Version 5.2-draft1

This chapter includes all changes between Version 5.1 and Version 5.2-draft1.

### 1.1.1 Changelog BSI TR-03121, Part 3

<table><tr><td>TR Volume</td><td>Block / Section / Type</td><td>Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>IMA</td><td>-</td><td>-</td><td>Added</td><td>Initial release of volume BSI TR-03121-3.6 (Immigration Authorities)</td></tr></table>

Table 1.1 Changelog BSI TR-03121, Part 3

## 1.2 Changelog Version 5.2-draft2

This chapter includes all changes between Version 5.2-draft1 and Version 5.2-draft2.

### 1.2.1 Changelog BSI TR-03121, Part 1

<table><tr><td>Element Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>-</td><td>-</td><td>No Changes</td></tr></table>

Table 1.2 Changelog BSI TR-03121, Part 1

### 1.2.2 Changelog BSI TR-03121, Part 2, Volume HLBS

<table><tr><td>Element Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>Service Definition &quot;Facial Image Acquisition System&quot;</td><td>Changed</td><td>Added User Command &quot;RotateManually&quot; and feedback &quot;QACroppedFacialImageRotation&quot;. Added information for feedback &quot;QAEntireFacialImage&quot; that the ImageRegion SHALL be used for marking the area of the cropped facial image.</td></tr><tr><td>Service Definition &quot;Basic Facial Image Acquisition System&quot;</td><td>Added</td><td>Service Definition Basic Facial Image Acquisition System added.</td></tr><tr><td>Service Definition &quot;Facial Image Acquisition System&quot;</td><td>Changed</td><td>Changed possible value annotation for feedback images from &quot;Image in a common data format (jpeg, bmp or png) expected&quot; to &quot;Image in a common data format (e.g. jpeg or bmp) expected&quot;.</td></tr><tr><td>Service Definition &quot;Fingerprint Acquisition&quot;</td><td>Changed</td><td>Changed possible value annotation for feedback images from &quot;Image in a common data format (jpeg, bmp or png) expecting&quot; to &quot;Image in a common data format (e.g. jpeg or bmp) expected&quot;.</td></tr><tr><td>Service Definition for &quot;Self Service System&quot;</td><td>Changed</td><td>Changed possible value annotation for feedback images from &quot;Image in a common data format (jpeg, bmp or png) expected&quot; to &quot;Image in a common data format (e.g. jpeg or bmp) expected&quot;.</td></tr><tr><td>Data Types &quot;Application-Profile&quot;</td><td>Added</td><td>Format Restriction added: &quot;IMA_MultiModalProcessingImmigrationAuthoritiesEES&quot;</td></tr><tr><td>Data Types &quot;Application-Profile&quot;</td><td>Added</td><td>Format Restriction added: &quot;IMA_MultiModalProcessingImmigrationAuthorityEESIS&quot;</td></tr></table>

Table 1.3 Changelog BSI TR-03121, Part 2

<!-- page: 7 -->

1.2.3 Changelog BSI TR-03121, Part 3

<table><tr><td>TR Volume</td><td>Block / Section / Type</td><td>Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>BCL</td><td>FM</td><td>UI-FI-BSJ</td><td>Fixed</td><td>Requirements for the UI of the feedback screen take only effect, if another FM requires the system to have such a feedback screen.</td></tr><tr><td>BCL, GID, ARE, IMA</td><td>FM</td><td>QA-FI-SB</td><td>Changed, Renamed</td><td>Removed volume specific information (threshold requirements) and renamed FM to QA-FI-GENERIC.</td></tr><tr><td>BCL</td><td>FM</td><td>QA-FI-BCL</td><td>Added</td><td>Volume specific threshold requirements added to this FM.</td></tr><tr><td>GID</td><td>FM</td><td>QA-FI-GID</td><td>Added</td><td>Volume specific threshold requirements added to this FM.</td></tr><tr><td>ARE</td><td>FM</td><td>QA-FI-ARE</td><td>Added</td><td>Volume specific threshold requirements added to this FM.</td></tr><tr><td>IMA</td><td>FM</td><td>QA-FI-IMA</td><td>Added</td><td>Volume specific threshold requirements added to this FM.</td></tr><tr><td>BCL, IMA</td><td>FM</td><td>COM-FI-EES</td><td>Removed</td><td>Removed FM from volumes BCL and IMA.</td></tr><tr><td>BCL</td><td>FM</td><td>COM-FI-BCL</td><td>Added</td><td>Added compression requirements for entire volume.</td></tr><tr><td>IMA</td><td>FM</td><td>COM-FI-IMA</td><td>Added</td><td>Added compression requirements for entire volume.</td></tr><tr><td>BCL, IMA</td><td>FM</td><td>COM-FP-EES</td><td>Removed</td><td>Removed FM from volumes BCL and IMA.</td></tr><tr><td>BCL</td><td>FM</td><td>COM-FP-BCL</td><td>Added</td><td>Added compression requirements for entire volume.</td></tr><tr><td>IMA</td><td>FM</td><td>COM-FP-IMA</td><td>Added</td><td>Added compression requirements for entire volume.</td></tr><tr><td>IMA</td><td>FM</td><td>REF-FI-AAD</td><td>Removed</td><td>Removed FM from volume IMA.</td></tr><tr><td>IMA</td><td>FM</td><td>REF-FP-AAD</td><td>Removed</td><td>Removed FM from volume IMA.</td></tr><tr><td>IMA</td><td>FM</td><td>O-ALL-USV</td><td>Removed</td><td>Removed FM from volume IMA.</td></tr><tr><td>IMA</td><td>FM</td><td>COM-FP-WSQ</td><td>Removed</td><td>Removed FM from volume IMA.</td></tr><tr><td>IMA</td><td>AP</td><td>Multi-modal Processing in Immigration Authorities</td><td>Changed</td><td>&quot;elongation of resident permits&quot; changed to &quot;renewal of resident permits&quot;.</td></tr><tr><td>IMA</td><td>PAP</td><td>ACQ-FI-SV-4</td><td>Changed</td><td>Reference in Fig. fixed.</td></tr><tr><td>IMA</td><td>PAP Task</td><td>ACQ-FPS-SV-1</td><td>Changed</td><td>&quot;Increment i&quot; added in Fig.</td></tr><tr><td>GID</td><td>FM</td><td>EVA-FI-GENERIC</td><td>Changed</td><td>Detailed description in Tab.</td></tr><tr><td>GID</td><td>FM</td><td>EVA-FP-GENERIC</td><td>Changed</td><td>Detailed description in Tab.</td></tr><tr><td>BCL</td><td>FM</td><td>AS-FP-MF</td><td>Removed</td><td>PNG as return format.</td></tr><tr><td>BCL</td><td>FM</td><td>AS-FI-ICS</td><td>Removed</td><td>PNG as return format.</td></tr><tr><td>BCL</td><td>FM</td><td>AS-FP-SLP</td><td>Changed</td><td>Classification threshold only for more than two classes.</td></tr></table>

<!-- page: 8 -->

<table><tr><td>TR Volume</td><td>Block / Section / Type</td><td>Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>BCL, GID, ARE, IMA</td><td>FM</td><td>LOG-ALL-GENERIC</td><td>Changed</td><td>Added Application Profile element.</td></tr><tr><td>BCL, GID, ARE, IMA</td><td>FM</td><td>LOG-FI-GENERIC</td><td>Changed</td><td>Added Application Profile and time out, element. For each capture added the operation mode, vertical position, illumination level and focus distance attribute.</td></tr><tr><td>BCL, GID, ARE, IMA</td><td>FM</td><td>LOG-FP-GENERIC</td><td>Changed</td><td>Added Application Profile and time out element.</td></tr><tr><td>IMA</td><td>PAP</td><td>ACQ-FI-SV-4</td><td>Changed</td><td>Adapted Capture Process to new HLBS Service Definition Basic Facial Image Acquisition System</td></tr><tr><td>BCL, IMA</td><td>PAP Task</td><td>ACQ-FI-1</td><td>Changed</td><td>Removed annotation with used FMs on &quot;Retrieve image from hardware&quot;, due to ambiguous mapping of FMs in Volumes where FM is not used.</td></tr><tr><td>BCL, GID, ARE, IMA</td><td>PAP</td><td>Introduction</td><td>Changed</td><td>Removed example FM categories that may apply for Application Profiles, as not all of them are existing in each Volume.</td></tr><tr><td>IMA</td><td>FM</td><td>COD-ALL-IMA</td><td>Added</td><td>Added new log schema for immigration authorities.</td></tr><tr><td>IMA</td><td>AP</td><td>Multi-modal Processing in Immigration Authorities</td><td>Changed</td><td>Removed rolled finger acquisition and facial image acquisition from overall process.</td></tr><tr><td>IMA</td><td>FM</td><td>AH-FI-ICS</td><td>Removed</td><td>Not relevant for IMA Volume.</td></tr><tr><td>IMA</td><td>FM</td><td>AS-FI-ICS</td><td>Removed</td><td>Not relevant for IMA Volume.</td></tr><tr><td>IMA</td><td>FM</td><td>AS-FP-ROLL</td><td>Removed</td><td>Not relevant for IMA Volume.</td></tr><tr><td>IMA</td><td>PAP</td><td>ACQ-FI-M-1</td><td>Removed</td><td>Not relevant for IMA Volume.</td></tr><tr><td>IMA</td><td>PAP</td><td>ACQ-FP10R-SV-1</td><td>Removed</td><td>Not relevant for IMA Volume.</td></tr><tr><td>IMA</td><td>PAP</td><td>ACQ-FP4141-SV-1</td><td>Changed</td><td>HLBS Service Definition to implement referenced.</td></tr><tr><td>IMA</td><td>PAP</td><td>ACQ-FP442-SV-1</td><td>Changed</td><td>HLBS Service Definition to implement referenced.</td></tr><tr><td>IMA</td><td>AP</td><td>Application Profile Multi-modal Processing in Immigration Authorities</td><td>Changed</td><td>Split into two APs: &quot;Application Profile Multimodal Processing in Immigration Authorities for EES&quot; and &quot;Application Profile Multimodal Processing in Immigration Authorities for SIS&quot;</td></tr><tr><td>IMA</td><td>Introduction</td><td>Introduction</td><td>Changed</td><td>Introduction taken from &quot;Application Profile Multimodal Processing in Immigration Authorities&quot;</td></tr><tr><td>BCL, IMA</td><td>FM</td><td>BIP-FI-BCL</td><td>Renamed</td><td>Renamed FM BIP-FI-BCL to BIP-FI-APP.</td></tr><tr><td>BCL, IMA</td><td>FM</td><td>BIP-FI-APP</td><td>Changed</td><td>Generalised wording (e.g. passenger to biometric subject) to better suit for more volumes.</td></tr></table>

<!-- page: 9 -->

<table><tr><td>TR Volume</td><td>Block / Section / Type</td><td>Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>BCL</td><td>FM</td><td>LOG-ALL-BCL</td><td>Changed</td><td>Added recommendation to log record image also separately.</td></tr><tr><td>IMA</td><td>FM</td><td>LOG-ALL-IMA</td><td>Added</td><td>Added new FM to IMA Volume.</td></tr><tr><td>BCL, IMA</td><td>FM</td><td>COD-ALL-EES</td><td>Added</td><td>Added new FM to BCL and IMA Volume.</td></tr><tr><td>IMA</td><td>FM</td><td>COD-ALL-GSAT3</td><td>Added</td><td>Added new FM to IMA Volume.</td></tr><tr><td>BCL, IMA</td><td>PAP</td><td>ACQ-FPS-SV-1</td><td>Changed</td><td>Shortened to technical aspects and renamed to &quot;Supervised Acquisition Single Slap&quot;.</td></tr><tr><td>BCL, IMA</td><td>PAP</td><td>ACQ-FPS-SV-1</td><td>Changed</td><td>HLBS Service Definition to implement referenced.</td></tr><tr><td>-</td><td>Bibliography</td><td>EES_ICD_FP</td><td>Removed</td><td>-</td></tr><tr><td>-</td><td>Bibliography</td><td>EES_ICD_FI</td><td>Removed</td><td>-</td></tr><tr><td>-</td><td>Bibliography</td><td>EES_ICD</td><td>Added</td><td>Version 06_00_00, 2021</td></tr><tr><td>BCL, GID, VIS, GIS, IMA</td><td>FM</td><td>AS-FP-SLP</td><td>Changed</td><td>This FM only applies, when the scanner runs in slap acquisition mode.</td></tr><tr><td>IMA</td><td>AP</td><td>Application Profile Multi-modal Processing in Immigration Authorities for SIS</td><td>Changed</td><td>FI acquisition removed.</td></tr><tr><td>BCL, IMA</td><td>PAP Task</td><td>ACQ-FPP-SV-2</td><td>Changed</td><td>Added the operator decision to accept or recapture a fingerprint of the process diagram in the text.</td></tr></table>

Table 1.4 Changelog BSI TR-03121, Part 3

# 1.3 Changelog Version 5.2-draft3

This chapter includes all changes between Version 5.2-draft2 and Version 5.2-draft3.

## 1.3.1 Changelog BSI TR-03121, General

<table><tr><td>Element Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>-</td><td>-</td><td>No Changes</td></tr></table>

Table 1.5 Changelog BSI TR-03121, Part 1

## 1.3.2 Changelog BSI TR-03121, Part 1

<table><tr><td>Element Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>-</td><td>-</td><td>No Changes</td></tr></table>

Table 1.6 Changelog BSI TR-03121, Part 1

<!-- page: 10 -->

# 1.3.3 Changelog BSI TR-03121, Part 2, Volume HLBS

<table><tr><td>Element Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>Service Definition Self-Service System</td><td>Changed</td><td>Removed ReferenceImage configuration parameter for SSS Service Definition (Automated Acquisition of Facial Images).</td></tr><tr><td>Client-Server Connection Scenarios</td><td>Added</td><td>Figure for logical HLBS Architecture.</td></tr></table>

Table 1.7 Changelog BSI TR-03121, Part 2

# 1.3.4 Changelog BSI TR-03121, Part 3

<table><tr><td>TR Volume</td><td>Block / Section / Type</td><td>Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>BCL</td><td>FM</td><td>AH-ALL-SSS</td><td>Changed</td><td>Clarified that the identification of multiple persons is required during the capture of fingerprints.</td></tr><tr><td>BCL, IMA</td><td>PAP Task</td><td>ACQ-FPS-SV-1</td><td>Fixed</td><td>Uniformed information of text and process diagram (added more information about counter handling in the text).</td></tr><tr><td>ARE</td><td>PAP Task</td><td>ACQ-FPS-SV-2</td><td>Fixed</td><td>Uniformed information of text and process diagram (added more information about counter handling in the text).</td></tr><tr><td>BCL, GID</td><td>PAP Task</td><td>ACQ-FPP-SV-2</td><td>Fixed</td><td>Uniformed information of text and process diagram (added more information about counter handling in the text).</td></tr><tr><td>ARE</td><td>PAP Task </td><td>ACQ-FPS-SV-2</td><td>Changed</td><td>Slap classifier added.</td></tr><tr><td>ARE</td><td>AP</td><td>Application Profile Arrival Attestation Document</td><td>Changed</td><td>FM AS-FP-SLP added to List of Mandatory Function Modules.</td></tr><tr><td>BCL</td><td>AP</td><td>Application Profile Automated Border Control (Face-Verification Only)</td><td>Changed</td><td>FM COD-FI-GENERIC added to List of Mandatory Function Modules.</td></tr><tr><td>BCL, VIS, IMA</td><td>FM</td><td>COD-ALL-GENERIC</td><td>Removed</td><td></td></tr><tr><td>BCL</td><td>FM</td><td>AH-FI-BCL</td><td>Changed</td><td>Background blurring removed.</td></tr><tr><td>BCL, GID, VIS, ARE, GIS, IMA</td><td>FM</td><td>QA-FI-SB</td><td>Removed</td><td>All references to FM QA-FI-SB changed to FM QA-FI-GENERIC and FM QA-FI-</td></tr><tr><td>BCL</td><td>PAP</td><td>ACQ-FI-M-1</td><td>Renamed</td><td>The process was renamed from PAP ACQ-FI-M-1 &quot;Manual Facial Image Acquisition System&quot; to PAP ACQ-FI-SV-5 &quot;Supervised Facial Image Acquisition System&quot;.</td></tr><tr><td>BCL</td><td>PAP</td><td>ACQ-FI-SV-5</td><td>Changed</td><td>Specified process to perform cropping and de-rotation to face automatically with the option for the operator to optimise the cropping and the de-rotation manually.</td></tr><tr><td>BCL</td><td>PAP</td><td>ACQ-FI-AUTO-1</td><td>Changed</td><td>Specified process to perform cropping and de-rotation to face automatically.</td></tr><tr><td>BCL</td><td>PAP</td><td>ACQ-FI-USV-1</td><td>Changed</td><td>Specified process to perform cropping and de-rotation to face automatically.</td></tr></table>

<!-- page: 11 -->

<table><tr><td>TR Volume</td><td>Block / Section / Type</td><td>Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>BCL</td><td>PAP Task</td><td>Slap Acquisition Request EES</td><td>Removed</td><td></td></tr><tr><td>BCL</td><td>PAP</td><td>ACQ-FPS-USV-1</td><td>Changed</td><td>Process simplified. Title changed to: &quot;Unsupervised Acquisition Slap&quot; and process description added.</td></tr><tr><td>ARE</td><td>FM</td><td>COD-ALL-AAD</td><td>Renamed</td><td>Renamed FM COD-ALL-AAD to FM COD-ALL-ARE.</td></tr><tr><td>ARE</td><td>FM</td><td>COD-ALL-ARE</td><td>Changed</td><td>The name of corresponding schema file for logging changed from aadXvX.xsd to areXvX.xsd and the root element changed from aad-app to are-log.</td></tr><tr><td>ARE</td><td>FM</td><td>EVA-ALL-AAD</td><td>Renamed</td><td>Renamed FM EVA-ALL-AAD to FM EVA-ALL-ARE.</td></tr><tr><td>ARE</td><td>FM</td><td>EVA-FI-AAD</td><td>Renamed</td><td>Renamed FM EVA-FI-AAD to FM EVA-FI-ARE.</td></tr><tr><td>ARE</td><td>FM</td><td>EVA-FP-AAD</td><td>Renamed</td><td>Renamed FM EVA-FP-AAD to FM EVA-FP-ARE.</td></tr><tr><td>ARE</td><td>FM</td><td>LOG-ALL-AAD</td><td>Renamed</td><td>Renamed FM LOG-ALL-AAD to FM LOG-ALL-ARE.</td></tr><tr><td>ARE</td><td>FM</td><td>REF-FI-AAD</td><td>Renamed</td><td>Renamed FM REF-FI-AAD to FM REF-FI-ARE.</td></tr><tr><td>ARE</td><td>FM</td><td>REF-FP-AAD</td><td>Renamed</td><td>Renamed FM REF-FP-AAD to FM REF-FP-ARE.</td></tr><tr><td>GID, ARE, GIS, IMA</td><td>FM</td><td>AS-FI-DC</td><td>Changed</td><td>Camera resolution SHALL be chosen to acquire a facial image of at least 1200 x 1600 pixels with an inter eye distance of at least 120 pixels.</td></tr><tr><td>GID, VIS</td><td>PAP Task</td><td>ACQ-FPP-USV-1</td><td>Added</td><td>Display warning message to user, if sequence check fails.</td></tr><tr><td>BCL</td><td>FM</td><td>AS-FI-ICS</td><td>Removed</td><td>Export requirements for uncompressed images removed.</td></tr><tr><td>GID</td><td>FM</td><td>COD-FI-GID2</td><td>Added</td><td></td></tr><tr><td>GID</td><td>AP</td><td>Facial Images Cloud</td><td>Added</td><td>Initial Release.</td></tr><tr><td>GID</td><td>AP</td><td>Biometric Data Selection Procedure</td><td>Added</td><td>Initial Release.</td></tr><tr><td>GID</td><td>FM</td><td>PAD-FI-APP1</td><td>Added</td><td></td></tr><tr><td>BCL</td><td>AP</td><td>Application Profile Semi-Mobile Manual Border Control</td><td>Added</td><td>Initial Release.</td></tr><tr><td>BCL</td><td>AP</td><td>Application Profile Update Process</td><td>Removed</td><td>Removed empty application profile.</td></tr></table>

<!-- page: 12 -->

<table><tr><td>TR Volume</td><td>Block / Section / Type</td><td>Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>BCL</td><td>AP</td><td>Application Profile Second Line</td><td>Removed</td><td>Removed unused application profile. See application profile MBC or Semi-Mobile MBC as replacements.</td></tr><tr><td>IMA</td><td>AP</td><td>Application Profile Multimodal Processing in Immigration Authorities for EES</td><td>Changed</td><td>FM QA-FI-PG is no requirement anymore within this application profile.</td></tr><tr><td>BCL, GID, ARE</td><td>PAP</td><td>General Process Requirements</td><td>Removed</td><td></td></tr><tr><td>BCL, GID, ARE</td><td>FM</td><td>Category Biometric Comparison</td><td>Changed</td><td>FM is now recommended.</td></tr><tr><td>BCL</td><td>PAP</td><td>VER-FP-1</td><td>Removed</td><td></td></tr></table>

Table 1.8 Changelog BSI TR-03121, Part 3

# 1.4 Changelog Version 5.2

This chapter includes all changes between Version 5.2-draft3 and Version 5.2.

## 1.4.1 Changelog BSI TR-03121, General

<table><tr><td>Element Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>-</td><td>-</td><td>No Changes</td></tr></table>

Table 1.9 Changelog BSI TR-03121, Part 1

## 1.4.2 Changelog BSI TR-03121, Part 1

<table><tr><td>Element Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>Function Module Classes</td><td>Add</td><td>Primary Information Item added to table.</td></tr></table>

Table 1.10 Changelog BSI TR-03121, Part 1

## 1.4.3 Changelog BSI TR-03121, Part 2, Volume HLBS

<table><tr><td>Element Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>API DataType &quot;ApplicationProfile&quot;</td><td>Changed</td><td>Added elements &quot;BCL_SemiMobileManualBorderControl&quot; and &quot;BCL_SelfService-System&quot;. Removed &quot;VIS_ManualCounter&quot; and &quot;GIS_MultimodalIndenticationWithWatchlistChecks&quot;.</td></tr></table>

Table 1.11 Changelog BSI TR-03121, Part 2

<!-- page: 13 -->

1.4.4 Changelog BSI TR-03121, Part 3

<table><tr><td>TR Volume</td><td>Block / Section / Type</td><td>Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>GID</td><td>FM</td><td>QA-FI-PT</td><td>Clarified</td><td>The way template gets on the image is variable (e.g. manually done by supervisor or automatically done by software) and the medium of the template is not fixed (it can be physically or digitally).</td></tr><tr><td>GID</td><td>FM</td><td>COD-ALL-GID</td><td>Changed</td><td>Relevant schema version is 4v6 for this release.</td></tr><tr><td>ARE</td><td>FM</td><td>COD-ALL-ARE</td><td>Changed</td><td>Relevant schema version is 4v6 for this release.</td></tr><tr><td>BCL, GID, ARE, IMA</td><td>FM</td><td>COD-FI-GENERIC</td><td>Changed</td><td>Relevant schema version for volumes BCL and IMA is 4v7. Relevant schema version for volumes GID and ARE is 4v6.</td></tr><tr><td>BCL</td><td>FM</td><td>LOG-ALL-BCL</td><td>Changed</td><td>Added mapping of BCL Application Profiles to ApplicationProfile-element for logging.</td></tr><tr><td>IMA</td><td>FM</td><td>LOG-ALL-IMA</td><td>Changed</td><td>Added mapping of IMA Application Profiles to ApplicationProfile-element for logging. Removed requirement to not log purpose in case purpose is ambiguous (purpose &quot;other&quot; may be used now).</td></tr><tr><td>BCL, GID, ARE, IMA</td><td>FM</td><td>QA-FI-GENERIC</td><td>Changed</td><td>Clarified that the image type to process depends on the requirements of the application profile to implement.</td></tr><tr><td>BCL, GID, ARE, IMA</td><td>FM</td><td>LOG</td><td>Changed</td><td>Clarified that the logging modules and schema-requirements apply both.</td></tr><tr><td>BCL, GID, ARE, IMA</td><td>FM</td><td>LOG-FP-GENERIC</td><td>Changed</td><td>Reference to probe SHALL be logged.</td></tr><tr><td>BCL</td><td>FM</td><td>COD-ALL-BCL</td><td>Changed</td><td>Optional schema elements/attributes SHALL be considered as far as possible.</td></tr><tr><td>GID</td><td>FM</td><td>COD-ALL-GID</td><td>Changed</td><td>Optional schema elements/attributes SHALL be considered as far as possible.</td></tr><tr><td>ARE</td><td>FM</td><td>COD-ALL-ARE</td><td>Changed</td><td>Optional schema elements/attributes SHALL be considered as far as possible.</td></tr><tr><td>IMA</td><td>FM</td><td>COD-ALL-IMA</td><td>Changed</td><td>Optional schema elements/attributes SHALL be considered as far as possible.</td></tr><tr><td>BCL, GID</td><td>PAP Task</td><td>ACQ-FPS-USV-1</td><td>Changed</td><td>Harmonized BPMN-process with process description (sequence check only required for acquisitions of multiple slaps).</td></tr></table>

Table 1.12 Changelog BSI TR-03121, Part 3

# 1.5 Changelog Version 5.2.1

This chapter includes all changes between Version 5.2 and Version 5.2.1.

## 1.5.1 Changelog BSI TR-03121, General

<table><tr><td>Element Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>-</td><td>-</td><td>No Changes</td></tr></table>

Table 1.13 Changelog BSI TR-03121, Part 1

<!-- page: 14 -->

# 1.5.2 Changelog BSI TR-03121, Part 1

<table><tr><td>Element Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>-</td><td>-</td><td>No Changes</td></tr></table>

Table 1.14 Changelog BSI TR-03121, Part 1

# 1.5.3 Changelog BSI TR-03121, Part 2, Volume HLBS

<table><tr><td>Element Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>-</td><td>-</td><td>No Changes</td></tr></table>

Table 1.15 Changelog BSI TR-03121, Part 2

# 1.5.4 Changelog BSI TR-03121, Part 3

<table><tr><td>TR Volume</td><td>Block / Section / Type</td><td>Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>GID</td><td>AP</td><td>Facial Images Cloud</td><td>Removed</td><td>AP only required for Live Enrolment May 2025.</td></tr><tr><td>GID</td><td>AP</td><td>Biometric Data Selection Procedure</td><td>Removed</td><td>AP only required for Live Enrolment May 2025.</td></tr><tr><td>GID</td><td>FM</td><td>COD-FI-GID2</td><td>Removed</td><td>Part of AP Facial Images Cloud and therefore not needed anymore.</td></tr><tr><td>GID</td><td>FM</td><td>COD-FI-EXIF</td><td>Removed</td><td>Part of AP Facial Images Cloud and therefore not needed anymore.</td></tr></table>

Table 1.16 Changelog BSI TR-03121, Part 3

<!-- page: 15 -->

# 2 Introduction

## 2.1 Motivation and Objectives of Technical Guideline Biometrics

Biometric methods are used in many different areas of applications. The solutions and systems available on the market are able to serve a broad range regarding performance, security, usability and standard conformance. For public sector applications, it is necessary to define precise requirements and general conditions. Furthermore, the systems have to be defined in a way which allows for extension in future developments.

The objective of this Technical Guideline (TR Biometrics) is to offer a basis for a consistent and comparable quality of public sector applications and for building a common architecture.

This guideline has the following objectives:

- Modularity: The complete guideline is built from several single guideline modules. For a single application area only the respective modules have to be taken into account. This is done in order to avoid side effects between different kinds of applications which would occur due to changes of special functions.

- Clarity: The concept of this guideline follows a well structured framework. With this framework it is easily understandable which kind of guideline modules are valid for the respective application scenario.

- Expandability: Modularity is the key component of expandability in the scope of this guideline. This is valid regarding new applications as well as new functional units.

- Standard conformance: The Technical Guideline takes national and international standards and guidelines into account and deploys them for governmental applications.

- Conformance and certification: The guideline modules are designed in such a way that requirements and conditions for single functional units are clearly separated from each other. Products for single functional units are clearly defined regarding the interfaces and the range of their functionality so that they can be tested for conformance with this guideline and certified.

- Ability to reference: The use of functional units allows to specify precise requirements for products that are used in according application scenarios. Therefore, this guideline can be used as a reference e.g. for tenders.

- Market orientation: The definition of functional units is related to the products that can be found on the market. Requirements of the guideline can be unambiguously assigned to the respective systems and components.

It should be noted that the content of this guideline is limited to the aspects of biometric characteristics. Interfaces to further technologies (e.g. connection of optical or electronic document readers) are out of scope of this document.

## 2.2 Target Audience and User

Audience for this guideline are institutions that are dealing with projects using biometric characteristics in public sector applications. These include:

- Agencies that are issuing identity documents or visas, e.g. passport agencies of the local authorities or missions abroad of the Federal Foreign Office.

- Public Authorities using biometric applications for identity verification of people, e.g. the German Federal Police (Polizeien des Bundes) or the Police of the Federal States (Polizeien der Länder), the German Customs Administration (Bundeszollverwaltung) or the Federal Administrative Office (Bundesverwaltungsamt).

Beside these users, this guideline also addresses vendors of biometric systems as well as integrators and application developers.

## 2.3 Terminology

The key words "MUST", MUST NOT", "REQUIRED", "SHALL", "SHALL NOT", "SHOULD", "SHOULD NOT", "RECOMMENDED", "MAY", and "OPTIONAL" in this Technical Guideline are to be interpreted as described in [BIB_RFC2119].

<!-- page: 16 -->

## 2.4 Business Process Modelling Notation (BPMN)

The processes in this Technical Guideline are modelled using the Business Process Modelling Notation (BPMN). ▶Figure 2.1 gives an overview over the relevant icons herein.

![Figure](images/image_000001_98cd906eb1837431.png)

<!-- page: 17 -->

# 3 Structure of Technical Guideline Biometrics

This Technical Guideline consists of the following parts:

• Part 1: Framework (TR-03121-1)

TR-03121-1 is the framework document of the guideline. It explains the concept and the relation between the different parts.

• Part 2: Software Architecture (TR-03121-2)

The High Level Biometric Services (HLBS) as well as Service Definitions for specific use cases are specified here.

• Part 3: Application Profiles, Function Modules and Processes (TR-03121-3)

- In the third part, the different Application Profiles with corresponding Partial Application Processes and Function Modules are defined. These contain the detailed technical requirements for each of the components.

- Application Profiles may reference Function Modules, Partial Application Processes and Service Definitions (refer to Part 2).

- Partial Application Processes may refer to Function Module Categories and may be comprised of Tasks. Tasks are processes which are part of more than one Partial Application Process.

- For practical purposes, this part is split up in different volumes to serve different user groups.

Please refer to ▶Figure 3.1 for a class diagram of the structure described above.

<!-- page: 18 -->

![Figure](images/image_000002_7ab0762cb24624ed.png)

Additionally, the Technical Guideline BSI-TR 03122 "Conformance Test Specification for Technical Guideline TR-03121 Biometrics for Public Sector Applications" describes the requirements that are essential to declare conformance or to declare the absence of conformance. It consists of the following parts:

• Part 1: Framework (TR-03122-1)

• Part 3: Test Cases for Function Modules and Processes (TR-03122-3)

• Part 4: Additional Test Cases (TR-03122-4)

<!-- page: 19 -->

## 4 How to use this Technical Guideline

This chapter gives a short overview how to read and apply this guideline step by step.

1. The user chooses the desired Application Profile. With the help of the Application Profile the user can get a deeper insight into the application, the required software architecture components and the described functionality. TR-03121-2 offers further information about the software architecture component model.

2. Based on the Application Profile, the mandatory Partial Application Processes and Function Modules are identified. One profile can link to several Partial Application Processes and Function Modules due to different kinds of underlying biometric characteristics or the fact that different technologies (e.g. scanners or digital cameras for the digitisation of a photo) are used.

Function Modules are referenced by an explicit identifier, e.g. AH-FP-GID. The first part identifies the requirement type (e.g. Hardware), the second part represents the biometric characteristic (e.g. fingerprint), and the last part denotes a further descriptor, typically the scope (e.g. German Identity Document).

Function Modules for different biometric characteristics are divided by a comma while a choice between different technologies is denoted by a slash (e.g. AH-FP-FTR, AH-PH-FBS/AH-PH-DC).

If a Function Module is denoted with a placeholder between a less-than and greater-than sign (< >) the actual referenced Function Module is dependant on the context in which the Function Module has been mentioned. For example the Function Module AH-FI-<VL> has been mentioned within a Partial Application Process used in the Border Control (BCL) volume, then the actual referenced Function Module is AH-FI-BCL. The same procedure holds for Application Profiles denoted as <AP> analogously. If no specific Function Module applies, then there are no further requirements defined for this context.

Partial Application Processes are referenced by an explicit identifier, refer to Partial Application Profile section.

3. On the basis of the identifier the according Function Module and Partial Application Processes can be examined. Every Function Module and Partial Application Process provides detailed technical requirements and recommendations. Note, each reference to an Function Module or Partial Application Processes is a link within the document.

<!-- page: 20 -->

# 5 Logging scheme

## 5.1 Use cases

This chapter specifies a logging scheme, which allows to document all technical activities performed. The schema files contain additional and mandatory information on technical requirements.

## 5.2 XML schemas

The schema file trbio4v7.xsd imports all other schema files and as such the main file used for validation.

▶ Table 5.1 gives an overview of the different XML schema files.

<table><tr><td>Application domain</td><td>Schemafile</td><td>Namespace</td></tr><tr><td>Alien register enrolment</td><td>aad4v6.xsd</td><td>http://trbio.bsi.bund.de/aad/4</td></tr><tr><td>Border control log</td><td>bcl4v7.xsd</td><td>http://trbio.bsi.bund.de/bcl/4</td></tr><tr><td>Type definitions</td><td>biotypes4v7.xsd</td><td>http://trbio.bsi.bund.de/base/4</td></tr><tr><td>German identity documents</td><td>gid4v6.xsd</td><td>http://trbio.bsi.bund.de/gid/4</td></tr><tr><td>High level biometric services</td><td>hlbs4v7.xsd</td><td>http://trbio.bsi.bund.de/hlbs/4</td></tr><tr><td>Immigration authorities</td><td>ima4v7.xsd</td><td>http://trbio.bsi.bund.de/ima/4</td></tr><tr><td>Conformance test specification</td><td>biocsts4v7.xsd</td><td>http://trbio.bsi.bund.de/biocsts/4</td></tr></table>

Table 5.1 Overview XML schema files

<!-- page: 21 -->

# 6 Application Profiles

Different areas in which this guideline can be used are defined in separate Application Profiles. Application Profiles can have mandatory status, e.g. through published regulations and laws or by requirements given in tenders. Besides, such Application Profiles can also be considered as Best Practices.

An Application Profile is described with the following items:

- Introduction (legal requirements)

- Process overview

- Target audience

- Users

• Relevant standards and conditions

- List of

• mandatory Function Modules

• mandatory Partial Application Processes

<!-- page: 22 -->

# 7 Function Modules

## 7.1 Organisation of the Function Modules

Specific technical requirements are structured in Function Modules. They contain detailed technical requirements for the respective component.

Function Modules are aligned to the products on the market and to the targets of evaluation.

Every Function Module is built of one or more sub-clauses which are assigned to unique identifiers. Within the sub-clauses requirements and recommendations are specified in detail.

Partial Application Processes are referenced by their ID, which can contain up to three information items pointing to its contents.

The basic structure of an ID is: "FM AAA-BBB-CCC", where "AAA" is the so-called primary information item (see: ▶Table 7.1).

## 7.2 Function Module Classes

▶ Table 7.1 gives an overview of the different Function Module categories.

<table><tr><td>Function Module Category</td><td>Primary Information Item</td><td>Description</td></tr><tr><td>Acquisition Hardware</td><td>AH</td><td>Devices that are used for digitising physical representable biometric characteristics are called Acquisition Hardware. Scanners for capturing photographs, digital cameras to capture facial images, fingerprint sensors, or signature tablets can be named as examples.</td></tr><tr><td>Acquisition Software</td><td>AS</td><td>Acquisition Software encapsulates all functionality regarding image processing except for biometric purposes. Therefore, this module usually contains device driver software for the Acquisition Hardware or in general software that is very close to the physical hardware. Furthermore, colour management and image enhancement mechanisms are often part of this software layer.</td></tr><tr><td>Biometric Image Processing</td><td>BIP</td><td>The module Biometric Image Processing provides the extraction of all relevant biometric information from the data, which is provided by the Acquisition Hardware or the Acquisition Software layer. Thus, a proprietary data block is transformed to a digital image of a biometric characteristic. In general, specific image processing for biometric characteristics is addressed here e.g. provision of full frontal images or segmentation of fingerprints.</td></tr><tr><td>Biometric Comparison</td><td>CMP</td><td>The module Biometric Comparison encloses the mechanisms and algorithms to verify or identify an identity based on a one-to-one or one-to-many biometric comparison between reference data and a current biometric sample (usually a live presented image) no matter where the reference is stored.</td></tr></table>

<!-- page: 23 -->

<table><tr><td>Function Module Category</td><td>Primary Information Item</td><td>Description</td></tr><tr><td>Coding</td><td>COD</td><td>This module contains the procedures to code logging data as well as biometric data in defined formats. Interoperability is provided by means of standard compliant coding.</td></tr><tr><td>Compression</td><td>COM</td><td>The objective of the module Compression is to keep the biometric data below a feasible size without losing too much quality for biometric verification or identification.</td></tr><tr><td>Evaluation</td><td>EVA</td><td>Methods and interfaces which are used in the scope of evaluation are the content of this module.</td></tr><tr><td>Logging</td><td>LOG</td><td>The module Logging contains requirements how and in which modality data has to be logged.</td></tr><tr><td>Operation</td><td>O</td><td>Within the module Operation, the working process is specified for the respective operator.</td></tr><tr><td>Presentation Attack Detection</td><td>PAD</td><td>The Presentation Attack Detection modules give requirements on fake detection. This encloses, among other things, functionality and certification requirements.</td></tr><tr><td>Quality Assessment</td><td>QA</td><td>This module contains all kinds of mechanisms and procedures to check the quality of the biometric data or to select the best quality data out of multiple instances. Quality Assessment is typically used in evaluation of an application&#x27;s performance over time.</td></tr><tr><td>Reference Storage</td><td>REF</td><td>The objective of this module is to store biometric data in a way that it can be used for reference purposes later on.</td></tr><tr><td>User Interface</td><td>UI</td><td>The User Interface modules give requirements on visualization and user interaction. This encloses, among other things, functionality, quality assurance information, and veto messages.</td></tr></table>

Table 7.1 Overview Function Module Categories

<!-- page: 24 -->

# 8 Partial Application Processes

## 8.1 Organisation of the Partial Application Processes

Partial Application Processes are referenced by their ID, which can contain up to three information items pointing to its contents.

The basic structure of an ID is: "PAP (Task) AAA-BBB-CCC-#".

Here, "Task" is optional and is only used if the PAP is a task. AAA is the primary information item, pointing to the main contents. BBB and CCC are optional information items, which can further specify the PAP. These information items may be 1-6 alphanumeric digits. The abbreviations used for the PAP ID are listed in ▶Table 8.1 and ▶Table 8.2. All PAP IDs end with a number #. This number is usually 1, unless multiple IDs with similar preceding information items exist. In this case, they are enumerated increasingly.

<table><tr><td>Primary Information Item</td><td>Description</td></tr><tr><td>ACQ</td><td>Acquisition</td></tr><tr><td>ASS</td><td>Assessment</td></tr><tr><td>EVA</td><td>Evaluation</td></tr><tr><td>ID</td><td>Identification</td></tr><tr><td>LNK</td><td>Linking</td></tr><tr><td>REQ</td><td>Request</td></tr><tr><td>UPD</td><td>Update</td></tr><tr><td>VER</td><td>Verification</td></tr></table>

Table 8.1 Overview PAP ID Primary Information Items

<table><tr><td>Optional Information Item</td><td>Description</td></tr><tr><td>B</td><td>Biometrics (fingerprints and facial images)</td></tr><tr><td>CL</td><td>Candidate List</td></tr><tr><td>FI</td><td>Facial Image</td></tr><tr><td>FP</td><td>Fingerprint</td></tr><tr><td>FP1P</td><td>1 Plain Fingerprint</td></tr><tr><td>FP2P</td><td>2 Plain Fingerprints</td></tr><tr><td>FP4141</td><td>Fingerprint 4-1-4-1</td></tr><tr><td>FP442</td><td>Fingerprint 4-4-2</td></tr><tr><td>FPP</td><td>Plain Fingerprint</td></tr><tr><td>FPR</td><td>Rolled Fingerprint</td></tr><tr><td>FPS</td><td>Single Slap Fingerprint Image</td></tr><tr><td>ID</td><td>Identification</td></tr><tr><td>nCIR</td><td>no Connected Identity Register</td></tr><tr><td>SV</td><td>Supervised</td></tr><tr><td>TF</td><td>Traveller File</td></tr><tr><td>USV</td><td>Unsupervised</td></tr><tr><td>VER</td><td>Verification</td></tr><tr><td>wCIR</td><td>with Connected Identity Register</td></tr></table>

Table 8.2 Overview PAP ID Optional Information Items

<!-- page: 25 -->

List of Abbreviations

<table><tr><td>Abbreviation</td><td>Description</td></tr><tr><td>AP</td><td>Application Profile</td></tr><tr><td>FM</td><td>Function Module</td></tr><tr><td>HLBS</td><td>High Level Biometric Services</td></tr><tr><td>PAP</td><td>Partial Application Process</td></tr></table>

<!-- page: 26 -->

# Bibliography

[BIB_RFC2119] RFC 2119: Key words for use in RFCs to Indicate Requirement Levels.
