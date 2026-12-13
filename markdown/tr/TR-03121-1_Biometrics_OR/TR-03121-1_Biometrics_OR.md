---
source: "tr/TR-03121-1_Biometrics_OR.pdf"
doc: "TR-03121-1_Biometrics_OR"
pages: 34
sha256: "1dc4a0621a727d26b91b1cb38a48ea65db59dd209eb9a508dad2a746479b7bf0"
converter: "baidu/Unlimited-OCR-2 (transformers 4.57.1, revision 5632329a32e1)"
figures: 3
converted: 2026-12-06
---

## Inhaltsverzeichnis

- [1.1. Changelog Version 5.3-draft1](#1-1-changelog-version-5-3-draft1)
- [1.2.1. Changelog BSI TR-03121, General](#1-2-1-changelog-bsi-tr-03121-general)
- [2. Introduction](#2-introduction)
- [2.1. Motivation and Objectives of Technical Guideline Biometrics](#2-1-motivation-and-objectives-of-technical-guideline-biometrics)
- [2.2. Target Audience and User](#2-2-target-audience-and-user)
- [2.3. Terminology](#2-3-terminology)
- [2.4. Business Process Modelling Notation (BPMN)](#2-4-business-process-modelling-notation-bpmn)
- [4. How to use this Technical Guideline](#4-how-to-use-this-technical-guideline)
- [5.1. Use cases](#5-1-use-cases)
- [5.2. XML schemas](#5-2-xml-schemas)
- [7. Organisation of the Function Modules](#7-organisation-of-the-function-modules)

<!-- page: 0 -->

BSI Technical Guideline TR-03121-1

# Biometrics for Public Sector Applications

Part 1: Framework

Version 5.3

![Figure](images/image_000000_b8259c514216af3d.png)

<!-- page: 1 -->

Federal Office for Information Security

P.O. Box 20 03 63

53133 Bonn

E-Mail: TRBiometrics@bsi.bund.de

Internet: https://www.bsi.bund.de

© Federal Office for Information Security 2022

<!-- page: 2 -->

# Table of Contents

1. Changelog .... 1

1.1. Changelog Version 5.3-draft1 .... 1

1.2. Changelog Version 5.3-draft2 6

1.3. Changelog Version 5.3 12

2. Introduction ...... 18

2.1. Motivation and Objectives of Technical Guideline Biometrics 18

2.2. Target Audience and User 18

2.3. Terminology 19

2.4. Business Process Modelling Notation (BPMN) 19

3. Structure of Technical Guideline Biometrics 20

4. How to use this Technical Guideline 22

5. Logging scheme 23

5.1. Use cases 23

5.2. XML schemas 23

6. Application Profiles 24

7. Organisation of the Function Modules 25

8. Organisation of the Partial Application Processes 28

List of Abbreviations 29

Bibliography 30

<!-- page: 3 -->

# List of Figures

2.1. BPMN Symbols used for the Process Modelling 19

3.1. Class Diagram of the Technical Guidelines ...... 21

<!-- page: 4 -->

# 1. Changelog

The following tables present the changes introduced to this Technical Guideline since version 5.2. The changelog lists the changes grouped per part of this Technical Guideline, and per building block (Application Profile (AP), Partial Application Process (PAP), Task, Function Module (FM)) or element (section, table, figure):

- Added for new features

- Changed for changes in existing functionality

• Deprecated for soon-to-be removed features

- Removed for now removed features

- Fixed for any bug fixes

• Security in case of vulnerabilities

## 1.1. Changelog Version 5.3-draft1

This chapter includes all changes between Version 5.2 and Version 5.3-draft1.

### 1.1.1. Changelog BSI TR-03121, General

<table><tr><td>Element Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>Bibliography</td><td>Changed</td><td>Changed EES ICD Version to 00_07_00, 14th February 2022</td></tr></table>

Table 1.1 Changelog BSI TR-03121, General

### 1.1.2. Changelog BSI TR-03121, Part 1

<table><tr><td>Element Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>LNK, REQ</td><td>Removed</td><td>Removed LNK (Linking) and REQ (Request) in Overview PAP ID Primary Information Items due to lack of existence.</td></tr><tr><td>CL, FP1P, FPP, FPR, TF, FP</td><td>Removed</td><td>Removed CL (Candidate List), FP1P (1 Plain Fingerprint), FPP (Plain Fingerprint), FPR (Rolled Fingerprint), TF (Traveller File) and FP (Fingerprint) in Overview PAP ID Optional Information Items due to lack of reference.</td></tr><tr><td>FP10R, ALL, AU-TO, EES</td><td>Added</td><td>Added FP10R (Fingerprint 10 Finger Rolled), ALL (Overall), AUTO (Automated) and EES (Entry-Exit-System) in Overview PAP ID Optional Information Items due to existing reference.</td></tr><tr><td>Overview FM Categories Optional Information Items</td><td>Added</td><td>Added a new table.</td></tr></table>

Table 1.2 Changelog BSI TR-03121, Part 1

<!-- page: 5 -->

# 1.1.3. Changelog BSI TR-03121, Part 2, Volume HLBS

<table><tr><td>Element Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>Service Definition &quot;Fingerprint Acquisition&quot;</td><td>Changed</td><td>Changed type of Feedback-parameter &quot;ExpectedFingers&quot; from Iso19794FingerCode to BiometricCodeList.</td></tr><tr><td>Service Definition &quot;Fingerprint Acquisition&quot;</td><td>Changed</td><td>Marked Configuration-parameter &quot;MissingFingers&quot; as deprecated.</td></tr><tr><td>Service Definition &quot;Fingerprint Acquisition&quot;</td><td>Changed</td><td>Added new User Command &quot;SelectMissingFingers&quot; to enable more dynamic selection of missing fingers instead of static configuration.</td></tr><tr><td>Service Definition &quot;Fingerprint Acquisition&quot;</td><td>Changed</td><td>Added new value &quot;SelectMissingFingers&quot; to LiveStatus Feedback.</td></tr><tr><td>Service Definition &quot;Fingerprint Acquisition&quot;</td><td>Changed</td><td>Added new User Command &quot;Capture&quot; (e.g. in case fingerprint acquisition system does not trigger automatically due to insufficient quality during pre-qualification).</td></tr></table>

Table 1.3 Changelog BSI TR-03121, Part 2

# 1.1.4. Changelog BSI TR-03121, Part 3

<table><tr><td>TR Volume</td><td>Block / Section / Type</td><td>Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>GID</td><td>AP</td><td>Facial Images Cloud</td><td>Changed</td><td>Replaced word &quot;photographer&quot; by &quot;service provider&quot;.</td></tr><tr><td>BCL, GID, ARE, IMA</td><td>FM</td><td>AS-FI-DC</td><td>Changed</td><td>Moved already existing recommendations regarding image formats to designated subsection. Deleted the list of uncompressed image formats.</td></tr><tr><td>GID</td><td>Basics</td><td>Basics for German Identity Documents</td><td>Added</td><td>Rearrangement of the first three APs from former version.</td></tr><tr><td>GID</td><td>AP</td><td>Scan-of-Photograph</td><td>Added</td><td>Rearrangement of the first three APs from former version.</td></tr><tr><td>GID</td><td>AP</td><td>Unsupervised Self-Service Facial Image Live Enrolment</td><td>Added</td><td>Rearrangement of the first three APs from former version.</td></tr><tr><td>GID</td><td>AP</td><td>Supervised Facial Image Live Enrolment</td><td>Added</td><td>Rearrangement of the first three APs from former version.</td></tr></table>

<!-- page: 6 -->

<table><tr><td>TR Volume</td><td>Block / Section / Type</td><td>Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>GID</td><td>AP</td><td>Facial Image Digital-Transmission via De-Mail (BSI TR-03136)</td><td>Added</td><td>Rearrangement of the first three APs from former version.</td></tr><tr><td>GID</td><td>AP</td><td>Facial Image Digital-Transmission via Cloud (BSI TR-03170)</td><td>Changed</td><td>Title changed.</td></tr><tr><td>GID</td><td>AP</td><td>Supervised Fingerprint Live Enrolment Process</td><td>Added</td><td>Rearrangement of the first three APs from former version.</td></tr><tr><td>GID</td><td>AP</td><td>Unsupervised Self-Service Fingerprint Live Enrolment</td><td>Added</td><td>Rearrangement of the first three APs from former version.</td></tr><tr><td>GID</td><td>AP</td><td>German Identity Card</td><td>Removed</td><td>Rearrangement of the first three APs from former version.</td></tr><tr><td>GID</td><td>AP</td><td>German Electronic Passport</td><td>Removed</td><td>Rearrangement of the first three APs from former version.</td></tr><tr><td>GID</td><td>AP</td><td>German Residence Permit</td><td>Removed</td><td>Rearrangement of the first three APs from former version.</td></tr><tr><td>GID</td><td>AP</td><td>Scan-of-Photo-graph</td><td>Changed</td><td>Added Deadline</td></tr><tr><td>GID</td><td>PAP</td><td>ACQ-FI-SV-1</td><td>Changed</td><td>Added Deadline</td></tr><tr><td>BCL, IMA</td><td>FM</td><td>COD-FI-EES</td><td>Changed</td><td>Max. and min. image resolution added.</td></tr><tr><td>BCL, GID, ARE, IMA</td><td>FM</td><td>AH-FI-DC</td><td>Changed</td><td>Colour image requirement added.</td></tr><tr><td>BCL, GID</td><td>FM</td><td>AS-FP-SF</td><td>Changed</td><td>Added documentation of pre-qualification threshold.</td></tr><tr><td>GID</td><td>FM</td><td>EVA-ALL-GID</td><td>Changed</td><td>Added annual report time period definition</td></tr></table>

<!-- page: 7 -->

<table><tr><td>TR Volume</td><td>Block / Section / Type</td><td>Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>ARE</td><td>PAP</td><td>ACQ-FI-SV-2</td><td>Changed</td><td>Added identification and pre-selection of best image and updated display settings for the operator.</td></tr><tr><td>BCL</td><td>FM</td><td>AH-FI-BCL</td><td>Changed</td><td>New definition for distance between camera system and biometric subject.</td></tr><tr><td>GID</td><td>FM</td><td>AH-FI-SSS2</td><td>Changed</td><td>New definition for distance between camera system and biometric subject.</td></tr><tr><td>BCL, GID</td><td>FM</td><td>AS-FP-SF</td><td>Changed</td><td>Timeout moved to PAP</td></tr><tr><td>BCL, GID, IMA, ARE</td><td>FM</td><td>AS-FP-MF</td><td>Changed</td><td>Timeout moved to PAP</td></tr><tr><td>GID</td><td>FM</td><td>COD-FI-GID2</td><td>Changed</td><td>Removed one requirement.</td></tr><tr><td>GID</td><td>FM</td><td>BIP-FI-GID</td><td>Changed</td><td>Modified one requirement.</td></tr><tr><td>BCL</td><td>FM</td><td>CMP-FI-VER</td><td>Changed</td><td>Modified one Requirement on the Algorithm Performance.</td></tr><tr><td>BCL, GID</td><td>FM</td><td>CMP-FP-VER</td><td>Changed</td><td>Modified one Requirement on the Algorithm Performance.</td></tr><tr><td>GID</td><td></td><td></td><td>Changed</td><td>Volume title changed from Enrolment Scenarios for Identity Documents to German Identity Documents</td></tr><tr><td>GID</td><td>PAP Task</td><td>ACQ-FPP-USV-1</td><td>Changed</td><td>Removed one bullet point</td></tr><tr><td>GID</td><td>AP</td><td>Biometric Data Selection</td><td>Changed</td><td>Modified text (third and fifth bullet point) and figure regarding Facial Image Selection Procedure to better map the process</td></tr><tr><td>BCL, GID, IMA</td><td>FM</td><td>COD-FI-GENERIC</td><td>Changed</td><td>Modified Requirements</td></tr><tr><td>BCL, GID, ARE, IMA</td><td>FM</td><td>LOG-ALL-GENERIC</td><td>Changed</td><td>UUIDs SHALL be logged for enrolments, verifications and identifications (only scheme version 4v7)</td></tr><tr><td>BCL, GID, ARE, IMA</td><td>FM</td><td>LOG-FI-GENERIC</td><td>Changed</td><td>UUID SHALL be logged for the acquisition (only scheme version 4v7)</td></tr><tr><td>BCL, GID, ARE, IMA</td><td>FM</td><td>LOG-FP-GENERIC</td><td>Changed</td><td>UUID SHALL be logged for the acquisition (only scheme version 4v7)</td></tr><tr><td>GID</td><td>PAP</td><td>ACQ-FP2P-USV-1</td><td>Changed</td><td>Only index fingers with sufficient quality are recorded unsupervised.</td></tr><tr><td>GID</td><td>PAP</td><td>ACQ-FP2P-USV-2</td><td>Changed</td><td>Only index fingers with sufficient quality are recorded unsupervised.</td></tr><tr><td>GID</td><td>PAP</td><td>ACQ-FP2P-USv-2</td><td>removed</td><td>Brackets reffering to self service systems removed. The whole chapter is written in context of self service systems.</td></tr><tr><td>GID</td><td>FM</td><td>AH-FI-SSS2</td><td>Changed</td><td>Modified Requirements</td></tr><tr><td>GID</td><td>-</td><td>-</td><td>Added</td><td>Added overview process section to chapter &quot;Basics for German Identity Documents&quot; which briefly explains the relation between the application profiles of the GID volume.</td></tr></table>

<!-- page: 8 -->

<table><tr><td>TR Volume</td><td>Block / Section / Type</td><td>Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>GID</td><td>FM</td><td>AH-FI-DC</td><td>Removed</td><td></td></tr><tr><td>GID</td><td>FM</td><td>AH-FI-DC2</td><td>Added</td><td></td></tr><tr><td>GID</td><td>FM</td><td>AH-FI-ICS</td><td>Removed</td><td></td></tr><tr><td>GID</td><td>FM</td><td>AH-FI-ICS2</td><td>Added</td><td></td></tr><tr><td>GID</td><td>FM</td><td>AS-FI-DC</td><td>Removed</td><td></td></tr><tr><td>GID</td><td>FM</td><td>AS-FI-DC2</td><td>Added</td><td></td></tr><tr><td>BCL, GID, ARE, IMA</td><td>FM</td><td>UI-FP-OP</td><td>Changed</td><td>Clarified: Fingers involved in the unexpected successful comparisons SHALL be pictorially displayed.</td></tr><tr><td>GID</td><td>FM</td><td>BIP-FI-GID</td><td>Changed</td><td>Updated image size and added inter eye distance.</td></tr><tr><td>GID</td><td>AP</td><td>Facial Image Digital-Transmission via Cloud (BSI TR-03170)</td><td>Changed</td><td>QA and further processing of the facial image(s) within the facial images cloud is now optional. However, in the end the facial image(s) for transmission to the counter at the agency have to comply to COD-FI-GID2.</td></tr><tr><td>GID</td><td>FM</td><td>QA-FI-GID</td><td>Changed</td><td>Updated image size and inter eye distance.</td></tr><tr><td>BCL, GID, ARE, GIS</td><td>FM</td><td>QA-FP-APP</td><td>Modified</td><td>The error code and result value are now specified in a more understandable fashion.</td></tr><tr><td>GID</td><td>FM</td><td>COM-FI-JPG</td><td>Changed</td><td>Updated image size.</td></tr><tr><td>GID</td><td>FM</td><td>COD-FI-GID2</td><td>Changed</td><td>Updated image size.</td></tr><tr><td>GID</td><td>FM</td><td>COD-ALL-GID</td><td>Changed</td><td>Increased Schema-Version to 5v0, changed root element to gid-log.</td></tr><tr><td>GID</td><td>FM</td><td>LOG-ALL-GENERIC</td><td>Changed</td><td>Adapted logging to new Schema-Version 5v0.</td></tr><tr><td>GID</td><td>FM</td><td>LOG-FI-GENERIC</td><td>Changed</td><td>Adapted logging to new Schema-Version 5v0.</td></tr><tr><td>GID</td><td>FM</td><td>LOG-FP-GENERIC</td><td>Changed</td><td>Adapted logging to new Schema-Version 5v0.</td></tr><tr><td>GID</td><td>FM</td><td>LOG-FIGID</td><td>Changed</td><td>Adapted logging to new Schema-Version 5v0.</td></tr><tr><td>GID</td><td>FM</td><td>LOG-FP-GID</td><td>Changed</td><td>Adapted logging to new Schema-Version 5v0.</td></tr><tr><td>GID</td><td>FM</td><td>LOG-ALL-GID</td><td>Changed</td><td>Adapted logging to new Schema-Version 5v0.</td></tr><tr><td>GID</td><td>FM</td><td>COD-FI-EXIF</td><td>Removed</td><td>Will be covered implicit within this TR within the AP of biometric data Selection at the counter</td></tr></table>

<!-- page: 9 -->

<table><tr><td>TR Volume</td><td>Block / Section / Type</td><td>Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>GID</td><td>AP</td><td>Processing for Document Production</td><td>Added</td><td></td></tr><tr><td>BCL, GID</td><td>FM</td><td>AS-FP-SF</td><td>Changed</td><td>Modified requirements regarding timeout</td></tr><tr><td>BCL, GID, ARE, IMA</td><td>FM</td><td>AS-FP-MF</td><td>Changed</td><td>Modified requirements regarding timeout</td></tr><tr><td>BCL, GID, ARE, IMA</td><td>FM</td><td>COD-FI-GENERIC</td><td>Changed</td><td>Adapted logging to new Schema-Version 5v0 for GID.</td></tr><tr><td>GID</td><td>AP</td><td>Biometric Data Selection</td><td>Changed</td><td>Precised process and added annotations at the process.</td></tr><tr><td>GID</td><td>FM</td><td>REF-FI-GID</td><td>Changed</td><td>FM COM-FI-JPG removed to be applied on the facial image for reference storage. In case image originates from facial images cloud additional information from the log-file has to be extracted to the reference storage.</td></tr><tr><td>GID</td><td>FM</td><td>COD-FI-GID</td><td>Changed</td><td>Removed section about reference storage, removed information about TR-03121 logging nodes (definitions are placed in the LOG FMs).</td></tr><tr><td>GID</td><td>FM</td><td>COD-FI-GID</td><td>Changed</td><td>Removed information about TR-03121 logging nodes (definitions are placed in the LOG FMs).</td></tr><tr><td>GID</td><td>FM</td><td>LOG-FI-GID2</td><td>Added</td><td>Added information on how to log facial images and further information relating to the facial images for GID.</td></tr><tr><td>GID</td><td>FM</td><td>LOG-FP-GID2</td><td>Added</td><td>Added information on how to log fingerprint images for GID.</td></tr><tr><td>BCL,GID</td><td>PAP Task</td><td>ACQ-FPS-USV-1</td><td>Modified</td><td>Distinguished between two different timeouts and therefore changed BPMN model as well as describing text.</td></tr><tr><td>GID</td><td>PAP Task</td><td>ACQ-FPP-USV-1</td><td>Modified</td><td>Distinguished between two different timeouts and therefore changed BPMN model as well as describing text.</td></tr><tr><td>BCL, GID, ARE, IMA</td><td>FM</td><td>UI-FI-BSJ</td><td>Modified</td><td>Added information about Presentation Attack Detection (PAD).</td></tr><tr><td></td><td>FM</td><td>PAD-FP/FI-APP/APP1</td><td>Changed</td><td>Show Presentation Attack Detection result in any case.</td></tr></table>

Table 1.4 Changelog BSI TR-03121, Part 3

# 1.2. Changelog Version 5.3-draft2

This chapter includes all changes between Version 5.3-draft1 and Version 5.3-draft2.

## 1.2.1. Changelog BSI TR-03121, General

<table><tr><td>Element Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>Bibliography</td><td>Changed</td><td>Updated [BIB_ISO_19795-1:2006] to [BIB_ISO_19795-1:2021]</td></tr></table>

Table 1.5 Changelog BSI TR-03121, General

<!-- page: 10 -->

# 1.2.2. Changelog BSI TR-03121, Part 1

<table><tr><td>Element Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>-</td><td>-</td><td>-</td></tr></table>

Table 1.6 Changelog BSI TR-03121, Part 1

# 1.2.3. Changelog BSI TR-03121, Part 2, Volume HLBS

<table><tr><td>Element Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>Data Type &quot;Application-Profile&quot;</td><td>Changed</td><td>Updated GID Application Profiles.</td></tr><tr><td>ServiceInformation</td><td>Changed</td><td>Added Parameter Version.</td></tr></table>

Table 1.7 Changelog BSI TR-03121, Part 2

# 1.2.4. Changelog BSI TR-03121, Part 3

<table><tr><td>TR Volume</td><td>Block / Section / Type</td><td>Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>GID</td><td>PAP</td><td>ACQ-FP2P-SV-1</td><td>Changed</td><td>New Layout</td></tr><tr><td>GID</td><td>PAP</td><td>ACQ-FP2P-SV-2</td><td>Changed</td><td>New Layout</td></tr><tr><td>BCL, GID, IMA</td><td>PAP Task</td><td>ACQ-FPS-SV-1</td><td>Changed</td><td>Added option for the operator regarding manual conduct of capture</td></tr><tr><td>BCL, GID, IMA</td><td>PAP Task</td><td>ACQ-FPS-SV-1</td><td>Changed</td><td>Added case in which a comparison of each finger print of the current slap with any other finger print of the current slap is being conducted.</td></tr><tr><td>BCL, GID, IMA</td><td>PAP Task</td><td>ACQ-FPS-SV-1</td><td>Changed</td><td>Added &#x27;Perform PAD&#x27; to the description. Figure and description now match.</td></tr><tr><td>BCL, GID, IMA</td><td>PAP Task</td><td>ACQ-FPS-SV-1</td><td>Changed</td><td>Added step 6 to the description. Information displayed at the end of the process now explicitly include PAD and QA information.</td></tr><tr><td>ARE</td><td>PAP Task</td><td>ACQ-FPS-SV-2</td><td>Changed</td><td>Added option for the operator regarding manual conduct of capture</td></tr><tr><td>BCL, GID, IMA</td><td>PAP Task</td><td>ACQ-FPP-SV-2</td><td>Changed</td><td>Added option for the operator regarding manual conduct of capture</td></tr><tr><td>BCL, GID, IMA</td><td>PAPI Task</td><td>ACQ-FPS-SV-2</td><td>Added</td><td>Added step 6 to the description. Information displayed at the end of the process now explicitly include PAD and QA information.</td></tr><tr><td>BCL, GID, IMA</td><td>PAPI Task</td><td>ACQ-FPS-SV-2</td><td>Changed</td><td>Changed step 4 (sequence check) such that a PAD warning also occurs if fingers are matching within the currently acquired slap.</td></tr><tr><td>BCL, GID</td><td>PAPI Task</td><td>ACQ-FI-1</td><td>Changed</td><td>Changed BPMN. Description of FM for PAD is now generic.</td></tr><tr><td>GID</td><td>AP</td><td>Unsupervised Self-Service Facial Image Live En-rolment</td><td>Changed</td><td>Added mandatory PAP ACQ-FI-AUTO-1.</td></tr></table>

<!-- page: 11 -->

<table><tr><td>TR Volume</td><td>Block / Section / Type</td><td>Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>GID</td><td>AP</td><td>Biometric Data Selection</td><td>Changed</td><td>Merged three sub-chapters with mostly the same text into one</td></tr><tr><td>GID</td><td>AP</td><td>Processing for Document Production</td><td>Added</td><td>Quality assessments added to mandatory FM&#x27;s</td></tr><tr><td>BCL, GID, ARE, IMA</td><td>FM</td><td>COM-FI-GENERIC</td><td>Added</td><td>Added new chapter and assigned a generic COM requirement to it.</td></tr><tr><td>GID</td><td>FM</td><td>LOG-ALL-GID</td><td>Changed</td><td>Added ApplicationProfile-Element table</td></tr><tr><td>GID</td><td>PAP Task</td><td>ACO-FPS-USV-1</td><td>Changed</td><td>Discard all captured images after first sequence error.</td></tr><tr><td>GID</td><td>PAP Task</td><td>ACQ-FPP-USV-1</td><td>Changed</td><td>Discard all captured images after first sequence error.</td></tr><tr><td>GID</td><td>AP</td><td>Application Profile Processing for Document Production</td><td>Removed</td><td>Removed requirement regarding holograms in pass production.</td></tr><tr><td>GID, BCL, ARE, IMA</td><td>FM</td><td>QA-FP-APP</td><td>Changed</td><td>Images of 500 ppi shall be used for NFIQ 2.0.</td></tr><tr><td>GID, BCL</td><td>FM</td><td>PAD-FI-APP</td><td>Changed</td><td>Further specification of PAD results included via reference. Technical information shall now be stored if available.</td></tr><tr><td>GID</td><td>AP</td><td>Processing for Document Production</td><td>Changed</td><td>Changed Melderegister to Pass- und Ausweisregister in all BPMNs and texts.</td></tr><tr><td>GID</td><td>FM</td><td>AS-FI-ICS2</td><td>Created</td><td>New FM</td></tr><tr><td>GID</td><td>FM</td><td>AH-FI-ICS2</td><td>Changed</td><td>Added requirement regarding background for capturing facial images</td></tr><tr><td>GID</td><td>AP</td><td>Unsupervised Self-Service Facial Image Live Enrolment</td><td>Changed</td><td>In Mandatory Function Modules: Replaced FM AS-FI-DC2 with FM AS-FI-ICS2</td></tr><tr><td>GID</td><td>AP</td><td>Processing for Document Production</td><td>Changed</td><td>Removed process for Register of Residents and removed FM COM-FI-JPG and FM REF-FI-GID and FM COD-FI-GID2</td></tr><tr><td>GID</td><td>AP</td><td>Biometric Data Selection</td><td>Changed</td><td>Added process for Register of Residents and added FM COM-FI-JPG and FM REF-FI-GID</td></tr><tr><td>GID</td><td>FM</td><td>LOG-FP-GID2</td><td>Changed</td><td>Introduced Finger Element.</td></tr></table>

<!-- page: 12 -->

<table><tr><td>TR Volume</td><td>Block / Section / Type</td><td>Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>GID</td><td>AP</td><td>Biometric Data Selection</td><td>Changed</td><td>Added Evaluation of PAD Alarm</td></tr><tr><td>GID</td><td>FM</td><td>AH-FI-SSS2</td><td>Changed</td><td>Minimum distance fixed to 70 cm</td></tr><tr><td>GID</td><td>FM</td><td>COD-FI-PRD</td><td>Created</td><td>Coding requirements for document production</td></tr><tr><td>GID</td><td>AP</td><td>Processing for Document Production</td><td>Changed</td><td>Added FM COD-FI-PRD</td></tr><tr><td>GID</td><td>FM</td><td>COD-FI-ROR</td><td>Added</td><td>Coding requirements for Register of Residence</td></tr><tr><td>GID</td><td>AP</td><td>Biometric Data Selection</td><td>Changed</td><td>Added FM COD-FI-ROR</td></tr><tr><td>GID, ARE</td><td>FM</td><td>O-ALL</td><td>Added</td><td>Added further requirements to the organisational requirements.</td></tr><tr><td>GID, ARE</td><td>FM</td><td>COM-FI-JPG</td><td>Added</td><td>Added and Updated requirements regarding compression rates of images.</td></tr><tr><td>GID</td><td>FM</td><td>LOG-FP-GID2</td><td>Changed</td><td>Added instructions for FingerprintCaptureAllowed</td></tr><tr><td>BCL</td><td>FM</td><td>COD-FI-VER</td><td>Changed</td><td>Changed the references from outdated ones to bcl-log.</td></tr><tr><td>BCL, GID, ARE, IMA</td><td>FM</td><td>QA-FI-GENERIC</td><td>Changed</td><td>Added &#x27;0&#x27; as error code for criteria 7.5</td></tr><tr><td>GID, BCL</td><td>FM</td><td>PAD-FI-APP</td><td>Removed</td><td>Removed a case, where the omission of the PAD alarm is allowed.</td></tr><tr><td>GID, BCL</td><td>FM</td><td>PAD-FI-APP1</td><td>Removed</td><td>Removed a case, where the omission of the PAD alarm is allowed.</td></tr><tr><td>GID, BCL</td><td>FM</tr><tr><td>GID, BCL</td><td>FM</td><td>PAD-FI-APP_5_0</td><td>Removed</td><td>Removed a case, where the omission of the PAD alarm is allowed.</td></tr><tr><td>GID, BCL</td><td>FM</td><td>PAD-FI-APP1</td><td>Changed</td><td>Transition rules now specify a new date. The FM has to be applied until May 2025.</td></tr><tr><td>GID</td><td>FM</td><td>COM-FI-JP2</td><td>Changed</td><td>Changed the constant file size from 15kB to 18kB.</td></tr><tr><td>GID, BCL</td><td>FM</td><td>PAD-FP-APP</td><td>Changed</td><td>Removed the requirement to test complete hands as massive artifacts</td></tr><tr><td>GID, BCL</td><td>FM</td><td>PAD-FP-APP1</td><td>Changed</td><td>Removed the requirement to test complete hands as massive artifacts</td></tr><tr><td>GID, BCL</td><td>FM</td><td>AS-FP-SF</td><td>Changed</td><td>Thresholds for pre-qualification configurable, image data format</td></tr><tr><td>BCL, GID, ARE, IMA</td><td>FM</td><td>LOG-FP-GENERIC</td><td>Changed</td><td>Added logging instructions for control verifications.</td></tr><tr><td>BCL, GID, ARE, IMA</td><td>FM</td><td>COM-FI-JPG</td><td>Changed</td><td>Added medium image size</td></tr><tr><td>GID</td><td>FM</td><td>LOG-FP-GID2</td><td>Changed</td><td>Introduced tradd:BinaryData</td></tr></table>

<!-- page: 13 -->

<table><tr><td>TR Volume</td><td>Block / Section / Type</td><td>Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>GID</td><td>FM</td><td>AS-FI-DC2</td><td>Changed</td><td>Info added: If necessary, downscaling of the facial image MAY be done before cropping.</td></tr><tr><td>GID, BCL</td><td>FM</td><td>PAD-FP-APP</td><td>Changed</td><td>Provided additional information over how the overall PAD result differs from the result of individual fingers.</td></tr><tr><td>BCL</td><td>FM</td><td>LOG-FP-BCL</td><td>Removed</td><td>Removed the FM.</td></tr><tr><td>ARE, BCL, GID, IMA</td><td>FM</td><td>LOG-FP-GENERIC</td><td>Added</td><td>Added the requirements prior included in LOG-FP-BCL.</td></tr><tr><td>GID</td><td>FM</td><td>COM-FI-JPG</td><td>Removed</td><td>Removed from GID.</td></tr><tr><td>BCL</td><td>FM</td><td>LOG-FP-BCL</td><td>Removed</td><td>Removed FM from BCL.</td></tr><tr><td>GID, ARE</td><td>FM</td><td>LOG-FP-GENERIC</td><td>Added</td><td>Added LOG-FP-BCL requirements.</td></tr><tr><td>ARE</td><td>FM</td><td>AH-FP-ALL</td><td>Added</td><td>Added an alternative set of requirements for certification processes. This includes the requirements for the certification of capacitive fingerprint scanners.</td></tr><tr><td>GID</td><td>AP</td><td>Supervised Facial Image Acquisition System</td><td>Added</td><td>Added application profile for supervised facial image acquisition with an integrated camera system.</td></tr><tr><td>GID</td><td>FM</td><td>AH-FI-ICS2</td><td>Changed</td><td>Added requirement for body height range.</td></tr><tr><td>GID</td><td>FM</td><td>REF-FI-GID</td><td>Changed</td><td>XML for AdditionalInformation is placed within Value-element.</td></tr><tr><td>GID</td><td>FM</td><td>LOG-FI-GID2</td><td>Changed</td><td>XML for AdditionalInformation is placed within Value-element.</td></tr><tr><td>GID</td><td>AP</td><td>Supervised Facial Image Acquisition Live En-rolment</td><td>Changed</td><td>Added PAP ACQ-FI-SV-4.</td></tr><tr><td>GID</td><td>AP</td><td>Biometric Data Selection</td><td>Changed</td><td>Added description for fingerprint selection procedure.</td></tr><tr><td>GID</td><td>AP</td><td>Biometric Data Selection</td><td>Changed</td><td>Added post-processing step for operator</td></tr><tr><td>GID</td><td>AP</td><td>Facial Image Digital-Trans-mission via Cloud</td><td>Changed</td><td>Added FM LOG-FI-GID2</td></tr></table>

<!-- page: 14 -->

<table><tr><td>TR Volume</td><td>Block / Section / Type</td><td>Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>GID</td><td>AP</td><td>Facial Image Digital-Transmission via De-Mail</td><td>Changed</td><td>Added FM LOG-FI-GID2</td></tr><tr><td>GID</td><td>AP</td><td>Unsupervised Self-Service Facial Image Live Enrolment</td><td>Changed</td><td>Removed FM UI-FI-OP</td></tr><tr><td>GID</td><td>AP</td><td>Unsupervised Self-Service Fingerprint Live Enrolment</td><td>Changed</td><td>Removed FM REF-FP-CHIP</td></tr><tr><td>GID</td><td>AP</td><td>Supervised Fingerprint Live Enrolment</td><td>Changed</td><td>Removed FM REF-FP-CHIP</td></tr><tr><td>GID</td><td>AP</td><td>Biometric Data Selection</td><td>Changed</td><td>Updated selection process concerning quality and veto decisions</td></tr><tr><td>GID</td><td>PAP</td><td>Capture Slap Unsupervised</td><td>Changed</td><td>Rearranged and changed the workflow for the capture of unsupervised slaps</td></tr><tr><td>GID</td><td>Basics</td><td>Basics for German Identity Documents</td><td>Changed</td><td>Mentions now biometric data selection and quality assessment at the counter. The AP Facial image acquisition at the counter is now mandatory.</td></tr><tr><td>GID</td><td>AP</td><td>Facial Image Digital-Transmission via De-Mail (BSI TR-03136)</td><td>Changed</td><td>Renamed AP to Facial Image Digital Transmission via De-Mail (BSI TR-03136)</td></tr><tr><td>GID</td><td>AP</td><td>Facial Image Digital-Transmission via Cloud (BSI TR-03170)</td><td>Changed</td><td>Renamed AP to Facial Image Digital Transmission via Cloud (BSI TR-03170)</td></tr></table>

<!-- page: 15 -->

<table><tr><td>TR Volume</td><td>Block / Section / Type</td><td>Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>GID</td><td>PAP</td><td>ACQ-FI-AUTO</td><td>Changed</td><td>Renamed hardware with capture system and counter with calling application for clarification.</td></tr><tr><td>GID</td><td>PAP</td><td>ACQ-FPP-SV</td><td>Changed</td><td>Alerts replaced errors in this PAP.</td></tr><tr><td>GID</td><td>FM</td><td>AS-FI-ICS2</td><td>Changed</td><td>Requirement removed: The integrated camera system SHALL have the diffuse lighting activated within software.</td></tr><tr><td>GID</td><td>AP</td><td>Unsupervised Self-Service Facial Image Live En-rolment</td><td>Changed</td><td>Renamed to Unsupervised Self-Service Facial Image Acquisition System</td></tr><tr><td>GID</td><td>AP</td><td>Supervised Facial Image Live En-rolment</td><td>Changed</td><td>Renamed to Supervised Facial Image Acquisition with Digital Camera</td></tr><tr><td>GID</td><td>AP</td><td>Facial Image Digital Transmission via De-Mail (BSI TR-03146)</td><td>Changed</td><td>Renamed to Facial Image Digital Delivery via De-Mail (BSI TR-03146)</td></tr><tr><td>GID</td><td>AP</td><td>Facial Image Digital Transmission via Cloud (BSI TR-03170)</td><td>Changed</td><td>Renamed to Facial Image Digital Delivery via Cloud (BSI TR-03170)</td></tr><tr><td>GID</td><td>AP</td><td>Supervised Fingerprint Live En-rolment</td><td>Changed</td><td>Renamed to Supervised Fingerprint Acquisition</td></tr><tr><td>GID</td><td>AP</td><td>Unsupervised Self-Service Fingerprint Live En-rolment</td><td>Changed</td><td>Renamed to Unsupervised Self-Service Fingerprint Acquisition Sys-tem</td></tr><tr><td>GID</td><td>FM</td><td>AH-FI-DC2</td><td>Changed</td><td>Moved no (minimal) compression recommendations to require-ments.</td></tr></table>

Table 1.8 Changelog BSI TR-03121, Part 3

# 1.3. Changelog Version 5.3

This chapter includes all changes between Version 5.3-draft2 and Version 5.3.

<!-- page: 16 -->

# 1.3.1. Changelog BSI TR-03121, General

<table><tr><td>Element Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>-</td><td>-</td><td>-</td></tr></table>

Table 1.9 Changelog BSI TR-03121, General

# 1.3.2. Changelog BSI TR-03121, Part 1

<table><tr><td>Element Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>-</td><td>-</td><td>-</td></tr></table>

Table 1.10 Changelog BSI TR-03121, Part 1

# 1.3.3. Changelog BSI TR-03121, Part 2, Volume HLBS

<table><tr><td>Element Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>SlapClassifier</td><td>Changed</td><td>Chapter &quot;Service Definition for Self-Service System&quot;, sub-chapter &quot;Automated Acquisition of Slap Fingerprints&quot;, sub-sub-chapter &quot;Configuration&quot;, table &quot;Automated Acquisition of Slap Fingerprints Configuration&quot;: Changed Parameter ID &quot;SlapClassifier&quot; from Mandatory (M) to Optional (O).</td></tr><tr><td>Service Definition Facial Image Acquisition System, User Command &quot;Rotate Manually&quot;</td><td>Changed</td><td>Added information about rotation value.</td></tr><tr><td>Service Definition Basic Facial Image Acquisition System, User Command &quot;Rotate Manually&quot;</td><td>Changed</td><td>Added information about rotation value.</td></tr><tr><td>Service Definition Facial Image Acquisition System, User Command &quot;SetManualFocusPoint&quot;</td><td>Changed</td><td>Added (parameter) name &quot;Focus&quot;</td></tr><tr><td>Service Definition Facial Image Acquisition System, User Command &quot;SetVerticalPosition&quot;</td><td>Changed</td><td>Added (parameter) name &quot;Position&quot;</td></tr><tr><td>Service Definition Facial Image Acquisition System, User Command &quot;In-crementVerticalPosition&quot;</td><td>Changed</td><td>Added (parameter) name &quot;Step&quot;</td></tr><tr><td>Service Definition Facial Image Acquisition System, User Command &quot;De-crementVerticalPosition&quot;</td><td>Changed</td><td>Added (parameter) name &quot;Step&quot;</td></tr><tr><td>Service Definition Facial Image Acquisition System, User Command &quot;SetAbsoluteIlluminationLevel&quot;</td><td>Changed</td><td>Added (parameter) name &quot;Level&quot;</td></tr></table>

<!-- page: 17 -->

<table><tr><td>Element Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>Service Definition Facial Image Acquisition System, User Command &quot;IncrementIlluminationLevel&quot;</td><td>Changed</td><td>Added (parameter) name &quot;Step&quot;</td></tr><tr><td>Service Definition Facial Image Acquisition System, User Command &quot;DecrementIlluminationLevel&quot;</td><td>Changed</td><td>Added (parameter) name &quot;Step&quot;</td></tr><tr><td>Service Definition Facial Image Acquisition System,User Command &quot;CropManually&quot;</td><td>Changed</td><td>Added (parameter) name &quot;Region&quot;</td></tr><tr><td>Service Definition Facial Image Acquisition System,User Command &quot;RotateManually&quot;</td><td>Changed</td><td>Added (parameter) name &quot;Angle&quot;</td></tr><tr><td>Service Definition Basic Facial Image Acquisition System,User Command &quot;CropManually&quot;</td><td>Changed</td><td>Added (parameter) name &quot;Region&quot;</td></tr><tr><td rowspan="2">Service Definition Basic Facial Image Acquisition System,User Command &quot;RotateManually&quot;</td><td rowspan="2">Changed</td><td rowspan="2">Added (parameter) name &quot;Angle&quot;</td></tr><tr></tr><tr><td>Service Definition Rolled Fingerprint Acquisition</td><td>Added</td><td>Added new service definition.</td></tr></table>

Table 1.11 Changelog BSI TR-03121, Part 2

# 1.3.4. Changelog BSI TR-03121, Part 3

<table><tr><td>TR Volume</td><td>Block / Section / Type</td><td>Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>GID</td><td>FM</td><td>COM-FI-JP2</td><td>Changed</td><td>Changed filesize from 18kb (+/-5%) to 17kB (+0/-5%).</td></tr><tr><td>ARE</td><td>AP</td><td>Arrival At-testation Document</td><td>Removed</td><td>Prior to removing all Function Modules regarding Evaluation from ARE-Volume, in Table &quot;Required Function Modules Application Profile Arrival Attestation Document&quot; for &quot;Evaluation&quot; removed all 3 references: FM EVA-ALL-ARE, FM EVA-FI-ARE as well as FM-EVA-FP-ARE.</td></tr><tr><td>ARE</td><td>FM</td><td>EVA-ALL-ARE</td><td>Removed</td><td>Removed FM from ARE-Volume</td></tr><tr><td>ARE</td><td>FM</td><td>EVA-ALL-GENERIC</td><td>Removed</td><td>Removed FM from ARE-Volume</td></tr><tr><td>ARE</td><td>FM</td><td>EVA-ALL-PROCESS</td><td>Removed</td><td>Removed FM from ARE-Volume</td></tr><tr><td>ARE</td><td>FM</td><td>EVA-FI-ARE</td><td>Removed</td><td>Removed FM from ARE-Volume</td></tr></table>

<!-- page: 18 -->

<table><tr><td>TR Volume</td><td>Block / Section / Type</td><td>Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>ARE</td><td>FM</td><td>EVA-FI-CENTRAL</td><td>Removed</td><td>Removed FM from ARE-Volume</td></tr><tr><td>ARE</td><td>FM</td><td>EVA-FI-GENERIC</td><td>Removed</td><td>Removed FM from ARE-Volume</td></tr><tr><td>ARE</td><td>FM</td><td>EVA-FP-ARE</td><td>Removed</td><td>Removed FM from ARE-Volume</td></tr><tr><td>ARE</td><td>FM</td><td>EVA-FP-CENTRAL</td><td>Removed</td><td>Removed FM from ARE-Volume</td></tr><tr><td>ARE</td><td>FM</td><td>EVA-FP-GENERIC</td><td>Removed</td><td>Removed FM from ARE-Volume</td></tr><tr><td>ARE</td><td>FM</td><td>EVA-FP-PAD</td><td>Removed</td><td>Removed FM from ARE-Volume</td></tr><tr><td>ARE</td><td>FM</td><td>QA-FI-ARE</td><td>Changed</td><td>Added criterion &quot;Colour space&quot; (ID 7.5) to table in FM QA-FI-ARE including further information about the possible existence of greyscale images.</td></tr><tr><td>IMA</td><td>FM</td><td>LOG-ALL-IMA</td><td>Changed</td><td>Modified recommendations on FM LOG-ALL-IMA in order to specify the case of separated records.</td></tr><tr><td>ARE</td><td>PAP Task</td><td>ACQ-FPR-1</td><td>Changed</td><td>Added comment for successful comparison.</td></tr><tr><td>ARE</td><td>FM</td><td>LOG-ALL-ARE</td><td>Changed</td><td>Added more precise information regarding &quot;Issuance status of Arrival Attestation Document&quot;</td></tr><tr><td>GID, ARE, IMA, BCL</td><td>FM</td><td>QA-FI-GENERIC</td><td>Changed</td><td>Changed the description of the process when more than one image fullfills the most mandatory criteria.</td></tr><tr><td>ARE, BCL</td><td>PAP</td><td>ACQ-FPR-1</td><td>Added</td><td>Added the Uniqueness Check to the Capture Rolled Finger process and the respective process overview.</td></tr><tr><td>GID</td><td>FM</td><td>LOG-ALL-GID</td><td>Changed</td><td>Changed AP names in ApplicationProfile-Element table</td></tr><tr><td>ARE</td><td>FM</td><td>COD-ALL-ARE</td><td>Changed</td><td>Biometric information embedded in the XML log can now either be saved as an XML or a base64 encoded XML.</td></tr><tr><td>ARE</td><td>AP</td><td>Arrival At-testation Document in Special Situations</td><td>Added</td><td>Added Application Profile for the Arrival Attestation Document in Special Situations which differs from the standard Application Profile Arrival Attestation Document.</td></tr><tr><td>ARE</td><td>FM</td><td>CMP-FP-CV</td><td>Changed</td><td>Changed all occurrences of cross-comparison to control-verification including the title (now ends with CV, was CC)</td></tr><tr><td>BCL</td><td>FM</td><td>COM-FP-BCL</td><td>Changed</td><td>File size</td></tr><tr><td>IMA</td><td>FM</td><td>COM-FP-IMA</td><td>Changed</td><td>File size</td></tr><tr><td>GID</td><td>AP</td><td>Supervised Facial Image Acquisition with Digital Camera</td><td>Changed</td><td>Added FM UI-FI-OP as a Mandatory Function Module</td></tr></table>

<!-- page: 19 -->

<table><tr><td>TR Volume</td><td>Block / Section / Type</td><td>Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>GID</td><td>AP</td><td>Biometric Data Selection</td><td>Changed</td><td>Added AP Supervised Facial Image Acquisition System to possible sources in Facial Image Selection Procedure within AP Biometric Data Selection.</td></tr><tr><td>GID</td><td>AP</td><td>Unsupervised Self-Service Facial Image Acquisition System</td><td>Changed</td><td>Added FM COM-FI-GENERIC as a Mandatory Function Module.</td></tr><tr><td>GID</td><td>AP</td><td>Supervised Facial Image Acquisition with Digital Camera</td><td>Changed</td><td>Added FM COM-FI-GENERIC as a Mandatory Function Module.</td></tr><tr><td>BCL</td><td>FM</td><td>AS-FI-BCL</td><td>Changed</td><td>Renamed FM AS-FI-BCL to FM AS-FI-ICS3</td></tr><tr><td>GID</td><td>AP</td><td>Unsupervised Self-Service Facial Image Acquisition System</td><td>Changed</td><td>Added FM AS-FI-ICS3 as a Mandatory Function Module</td></tr><tr><td>GID</td><td>AP</td><td>Supervised Facial Image Acquisition System</td><td>Changed</td><td>Added FM AS-FI-ICS3 as a Mandatory Function Module</td></tr><tr><td>GID</td><td>AP</td><td>Biometric Data Selection</td><td>Changed</td><td>Added footnote regarding redundant operations in an application</td></tr><tr><td>GID, ARE, BCL</td><td>Basics</td><td>GSAT3</td><td>Changed</td><td>Changed all references to state conformance to the current/ most recent version of GSAT3 to ensure compatibility despite the different production cycles for this guideline and the GSAT3 standard.</td></tr><tr><td>ARE</td><td>AP</td><td>Arrival At-testation Document</td><td>Changed</td><td>Changed FM AS-FP-SLP from requirement to recommendation.</td></tr><tr><td>BCL, GID, ARE, IMA</td><td>PAP Task</td><td>ACQ-FPS-SV-2</td><td>Changed</td><td>Added footnote that slap classification is only a recommendation for volume ARE.</td></tr><tr><td>ARE</td><td>FM</td><td>BIP-FI-DC-HQ</td><td>Changed</td><td>Added information that the resolution requirement og GSAT overwrite the mentioned one in the TR</td></tr><tr><td>BCL, GID</td><td>FM</td><td>Presentation At-tack Detection for facial images</td><td>Changed</td><td>Added certification according to technical guideline as alternative to certification under Common Criteria.</td></tr></table>

<!-- page: 20 -->

<table><tr><td>TR Volume</td><td>Block / Section / Type</td><td>Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>BCL, GID</td><td>FM</td><td>Presentation Attack Detection for facial images</td><td>Changed</td><td>Added new Protection Profile &quot;Biometric Mechanisms&quot; as possible Common Criteria certification.</td></tr><tr><td>BCL, GID, ARE, IMA</td><td>FM</td><td>Presentation Attack Detection for fingerprints</td><td>Changed</td><td>Added certification according to technical guideline as alternative to certification under Common Criteria.</td></tr><tr><td>BCL, GID, ARE, IMA</td><td>FM</td><td>Presentation Attack Detection for fingerprints</td><td>Changed</td><td>Added new Protection Profile &quot;Biometric Mechanisms&quot; as possible Common Criteria certification.</td></tr><tr><td>ARE</td><td>FM</td><td>Hardware certification of additional fingerprint scanner types</td><td>Added</td><td>Alternatively to the certification of optical fingerprint scanners according to AH-FP-OPT, the new Function Module AH-FP-ALL allows for the usage of FBI-certifications instead. Via AH-FP-ALL, additional fingerprint scanner types such as capacitive scanners may be used in the context of ARE.</td></tr><tr><td>BCL, GID, ARE, IMA</td><td>FM</td><td>QA-FP-APP</td><td>Changed</td><td>The quality requirements for fingerprints allow for NFIQ2 in general instead of NFIQ 2.0 only.</td></tr></table>

Table 1.12 Changelog BSI TR-03121, Part 3

<!-- page: 21 -->

## 2. Introduction

## 2.1. Motivation and Objectives of Technical Guideline Biometrics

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

## 2.2. Target Audience and User

Audience for this guideline are institutions that are dealing with projects using biometric characteristics in public sector applications. These include:

- Agencies that are issuing identity documents or visas, e.g. passport agencies of the local authorities or missions abroad of the Federal Foreign Office.

- Public Authorities using biometric applications for identity verification of people, e.g. the German Federal Police (Polizeien des Bundes) or the Police of the Federal States (Polizeien der Länder), the German Customs Administration (Bundeszollverwaltung) or the Federal Administrative Office (Bundesverwaltungsamt).

<!-- page: 22 -->

Beside these users, this guideline also addresses vendors of biometric systems as well as integrators and application developers.

## 2.3. Terminology

The key words "MUST", MUST NOT", "REQUIRED", "SHALL", "SHALL NOT", "SHOULD", "SHOULD NOT", "RECOMMENDED", "MAY", and "OPTIONAL" in this Technical Guideline are to be interpreted as described in [BIB_RFC2119].

## 2.4. Business Process Modelling Notation (BPMN)

The processes in this Technical Guideline are modelled using the Business Process Modelling Notation (BPMN). ▶Figure 2.1 gives an overview over the relevant icons herein.

![Figure](images/image_000001_3c4ce347d8258798.png)

<!-- page: 23 -->

# 3. Structure of Technical Guideline Biometrics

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

- Border Control (BCL)

• German Identity Documents (GID)

• Alien Register Enrolment (ARE)

• Immigration Authorities (IMA)

Please refer to ▶Figure 3.1 for a class diagram of the structure described above.

<!-- page: 24 -->

![Figure](images/image_000002_6ca68d6690a77090.png)

Additionally, the Technical Guideline BSI-TR 03122 "Conformance Test Specification for Technical Guideline TR-03121 Biometrics for Public Sector Applications" describes the requirements that are essential to declare conformance or to declare the absence of conformance. It consists of the following parts:

• Part 1: Framework (TR-03122-1)

• Part 3: Test Cases for Function Modules and Processes (TR-03122-3)

<!-- page: 25 -->

## 4. How to use this Technical Guideline

This chapter gives a short overview how to read and apply this guideline step by step.

1. The user chooses the desired Application Profile. With the help of the Application Profile the user can get a deeper insight into the application, the required software architecture components and the described functionality. TR-03121-2 offers further information about the software architecture component model.

2. Based on the Application Profile, the mandatory Partial Application Processes and Function Modules are identified. One profile can link to several Partial Application Processes and Function Modules due to different kinds of underlying biometric characteristics or the fact that different technologies (e.g. scanners or digital cameras for the digitisation of a photo) are used.

Function Modules are referenced by an explicit identifier, e.g. AH-FP-GID. The first part identifies the requirement type (e.g. Hardware), the second part represents the biometric characteristic (e.g. fingerprint), and the last part denotes a further descriptor, typically the scope (e.g. German Identity Document).

Function Modules for different biometric characteristics are divided by a comma while a choice between different technologies is denoted by a slash (e.g. AH-FP-FTR, AH-PH-FBS/AH-PH-DC).

If a Function Module is denoted with a placeholder between a less-than and greater-than sign (< >) the actual referenced Function Module is dependant on the context in which the Function Module has been mentioned. For example the Function Module AH-FI-<VL> has been mentioned within a Partial Application Process used in the BCL volume, then the actual referenced Function Module is AH-FI-BCL. The same procedure holds for Application Profiles denoted as <AP> analogously. If no specific Function Module applies, then there are no further requirements defined for this context.

Partial Application Processes are referenced by an explicit identifier, refer to Partial Application Profile section.

3. On the basis of the identifier the according Function Module and Partial Application Processes can be examined. Every Function Module and Partial Application Process provides detailed technical requirements and recommendations. Note, each reference to a Function Module or Partial Application Processes is a link within the document.

<!-- page: 26 -->

# 5. Logging scheme

## 5.1. Use cases

This chapter specifies a logging scheme, which allows to document all technical activities performed. The schema files contain additional and mandatory information on technical requirements. Such a logging scheme SHALL be used to measure the quality of the biometric processes across different systems, regardless of the used hard- or software. This enables the possibility of an operational monitoring for technical as well as functional processes and evaluations.

## 5.2. XML schemas

The logging scheme is based on a transactional logging format which collects performance and evaluation results from the different application domains. The schema file trbio4v7.xsd imports all other schema files and as such the main file used for validation.

A separate XML schema definition exists for each volume of TR-03121-3, which SHALL be used within the respective application area. ▶Table 5.1 gives an overview of the different XML schema files.

<table><tr><td>Application domain</td><td>Schemafile</td><td>Namespace</td></tr><tr><td>Alien register enrolment</td><td>aad4v6.xsd</td><td>http://trbio.bsi.bund.de/aad/4</td></tr><tr><td>Border control log</td><td>bcl4v7.xsd</td><td>http://trbio.bsi.bund.de/bcl/4</td></tr><tr><td>Type definitions</td><td>biotypes4v7.xsd</td><td>http://trbio.bsi.bund.de/base/4</td></tr><tr><td>German identity documents</td><td>gid4v6.xsd</td><td>http://trbio.bsi.bund.de/gid/4</td></tr><tr><td>High level biometric services</td><td>hlbs4v7.xsd</td><td>http://trbio.bsi.bund.de/hlbs/4</td></tr><tr><td>Immigration authorities</td><td>ima4v7.xsd</td><td>http://trbio.bsi.bund.de/ima/4</td></tr><tr><td>Conformance test specification</td><td>biocts4v7.xsd</td><td>http://trbio.bsi.bund.de/biocts/4</td></tr></table>

Table 5.1 Overview XML schema files

<!-- page: 27 -->

# 6. Application Profiles

Different areas in which this guideline can be used are defined in separate Application Profiles. Application Profiles can have mandatory status, e.g. through published regulations and laws or by requirements given in tenders. Besides, such Application Profiles can also be considered as Best Practices. Thus, the certification process SHALL use one or more separate Application Profiles.

An Application Profile is described with the following items:

• Introduction (legal requirements)

- Process overview

- Target audience

- Users

• Relevant standards and conditions

- List of

• mandatory Function Modules

• mandatory Partial Application Processes

<!-- page: 28 -->

## 7. Organisation of the Function Modules

Specific technical requirements are structured in Function Modules. They contain detailed technical requirements for the respective component. Function Modules are aligned to the products on the market and to the targets of evaluation. Every Function Module is built of one or more subclauses which are assigned to unique identifiers. Within the subclauses requirements and recommendations are specified in detail.

Function Modules are referenced by their ID, which can contain up to three information items pointing to its contents. The basic structure of an ID is: "FM AAA-BBB-CCC".

Here, AAA is the primary information item, pointing to the main contents. BBB and CCC are optional information items, which can further specify the Function Module. These information items may be two to seven alphanumeric digits. ▶Table 7.1 gives an overview of the different primary information items used for Function Module categories. ▶Table 7.2 gives an overview of the different optional information items BBB used for Function Module categories.

<table><tr><td>Primary Information Item</td><td>Function Module Category</td><td>Description</td></tr><tr><td>AH</td><td>Acquisition Hardware</td><td>Devices that are used for digitising physical representable biometric characteristics are called Acquisition Hardware. Scanners for capturing photographs, digital cameras to capture facial images, fingerprint sensors, or signature tablets can be named as examples.</td></tr><tr><td>AS</td><td>Acquisition Software</td><td>Acquisition Software encapsulates all functionality regarding image processing except for biometric purposes. Therefore, this module usually contains device driver software for the Acquisition Hardware or in general software that is very close to the physical hardware. Furthermore, colour management and image enhancement mechanisms are often part of this software layer.</td></tr><tr><td>BIP</td><td>Biometric Image Processing</td><td>The module Biometric Image Processing provides the extraction of all relevant biometric information from the data, which is provided by the Acquisition Hardware or the Acquisition Software layer. Thus, a proprietary data block is transformed to a digital image of a biometric characteristic. In general, specific image processing for biometric characteristics is addressed here e.g. provision of full frontal images or segmentation of fingerprints.</td></tr></table>

<!-- page: 29 -->

<table><tr><td>Primary Information Item</td><td>Function Module Category</td><td>Description</td></tr><tr><td>CMP</td><td>Biometric Comparison</td><td>The module Biometric Comparison encloses the mechanisms and algorithms to verify or identify an identity based on a one-to-one or one-to-many biometric comparison between reference data and a current biometric sample (usually a live presented image) no matter where the reference is stored.</td></tr><tr><td>COD</td><td>Coding</td><td>This module contains the procedures to code logging data as well as biometric data in defined formats. Interoperability is provided by means of standard compliant coding.</td></tr><tr><td>COM</td><td>Compression</td><td>The objective of the module Compression is to keep the biometric data below a feasible size without losing too much quality for biometric verification or identification.</td></tr><tr><td>EVA</td><td>Evaluation</td><td>Methods and interfaces which are used in the scope of evaluation are the content of this module.</td></tr><tr><td>LOG</td><td>Logging</td><td>The module Logging contains requirements how and in which modality data has to be logged.</td></tr><tr><td>O</td><td>Operation</td><td>Within the module Operation, the working process is specified for the respective operator.</td></tr><tr><td>PAD</td><td>Presentation Attack Detection</td><td>The Presentation Attack Detection modules give requirements on fake detection. This encloses, among other things, functionality and certification requirements.</td></tr><tr><td>QA</td><td>Quality Assessment</td><td>This module contains all kinds of mechanisms and procedures to check the quality of the biometric data or to select the best quality data out of multiple instances. Quality Assessment is typically used in evaluation of an application&#x27;s performance over time.</td></tr><tr><td>REF</td><td>Reference Storage</td><td>The objective of this module is to store biometric data in a way that it can be used for reference purposes later on.</td></tr><tr><td>UI</td><td>User Interface</td><td>The User Interface modules give requirements on visualization and user interaction. This encloses, among other things, functionality, quality assurance information, and veto messages.</td></tr></table>

Table 7.1 Overview FM Categories Primary Information Items

<table><tr><td>Optional Information Item</td><td>Function Module Category</td></tr><tr><td>ALL</td><td>Overall</td></tr><tr><td>CCTV</td><td>Closed Circuit Television (Surveillance Camera)</td></tr></table>

<!-- page: 30 -->

<table><tr><td>Optional Information Item</td><td>Function Module Category</td></tr><tr><td>FI</td><td>Facial Image</td></tr><tr><td>FP</td><td>Fingerprint</td></tr></table>

Table 7.2 Overview FM Categories Optional Information Items

<!-- page: 31 -->

# 8. Organisation of the Partial Application Processes

Partial Application Processes are referenced by their ID, which can contain up to three information items pointing to its contents. The basic structure of an ID is: "PAP (Task) AAA-BBB-CCC-#".

Here, "Task" is optional and is only used if the PAP is a task. AAA is the primary information item, pointing to the main contents. BBB and CCC are optional information items, which can further specify the PAP. These information items may be one to six alphanumeric digits. The abbreviations used for the PAP IDs are listed in ▶Table 8.1 and ▶Table 8.2. All PAP IDs end with a number #. This number is usually 1, unless multiple IDs with similar preceding information items exist. In this case, they are enumerated increasingly.

<table><tr><td>Primary Information Item</td><td>Description</td></tr><tr><td>ACQ</td><td>Acquisition</td></tr><tr><td>ASS</td><td>Assessment</td></tr><tr><td>EVA</td><td>Evaluation</td></tr><tr><td>ID</td><td>Identification</td></tr><tr><td>UPD</td><td>Update</td></tr><tr><td>VER</td><td>Verification</td></tr></table>

Table 8.1 Overview PAP ID Primary Information Items

<table><tr><td>Optional Information Item</td><td>Description</td></tr><tr><td>ALL</td><td>Overall</td></tr><tr><td>AUTO</td><td>Automated</td></tr><tr><td>B</td><td>Biometrics (fingerprints and facial images)</td></tr><tr><td>EES</td><td>Entry-Exit-System</td></tr><tr><td>FI</td><td>Facial Image</td></tr><tr><td>FP10R</td><td>Fingerprint 10 Finger Rolled</td></tr><tr><td>FP2P</td><td>2 Plain Fingerprints</td></tr><tr><td>FP4141</td><td>Fingerprint 4-1-4-1</td></tr><tr><td>FP442</td><td>Fingerprint 4-4-2</td></tr><tr><td>FPS</td><td>Single Slap Fingerprint Image</td></tr><tr><td>ID</td><td>Identification</td></tr><tr><td>nCIR</td><td>no Connected Identity Register</td></tr><tr><td>SV</td><td>Supervised</td></tr><tr><td>USV</td><td>Unsupervised</td></tr><tr><td>VER</td><td>Verification</td></tr><tr><td>wCIR</td><td>with Connected Identity Register</td></tr></table>

Table 8.2 Overview PAP ID Optional Information Items

<!-- page: 32 -->

List of Abbreviations

<table><tr><td>Abbreviation</td><td>Description</td></tr><tr><td>AP</td><td>Application Profile</td></tr><tr><td>ARE</td><td>Alien Register Enrolment</td></tr><tr><td>BCL</td><td>Border Control</td></tr><tr><td>FM</td><td>Function Module</td></tr><tr><td>GID</td><td>German Identity Documents</td></tr><tr><td>HLBS</td><td>High Level Biometric Services</td></tr><tr><td>IMA</td><td>Immigration Authorities</td></tr><tr><td>PAD</td><td>Presentation Attack Detection</td></tr><tr><td>PAP</td><td>Partial Application Process</td></tr></table>

<!-- page: 33 -->

# Bibliography

[BIB_RFC2119] RFC 2119: Key words for use in RFCs to Indicate Requirement Levels.
