---
source: "tr/TR-03121-1_Biometrics_6_0.pdf"
doc: "TR-03121-1_Biometrics_6_0"
pages: 28
sha256: "4a0b3fa4e03442b8b6825795bf4d2861fa996bddc545abe961768a4657702ee9"
converter: "baidu/Unlimited-OCR-2 (transformers 4.57.1, revision 5632329a32e1)"
figures: 3
converted: 2026-12-06
---

## Inhaltsverzeichnis

- [1.1. Changelog Version 5.4-draft1](#1-1-changelog-version-5-4-draft1)
- [1.2.1. Changelog BSI TR-03121, General](#1-2-1-changelog-bsi-tr-03121-general)
- [1.2.2. Changelog BSI TR-03121, Part 1](#1-2-2-changelog-bsi-tr-03121-part-1)
- [1.3.1. Changelog BSI TR-03121, General](#1-3-1-changelog-bsi-tr-03121-general)
- [1.3.2. Changelog BSI TR-03121, Part 1](#1-3-2-changelog-bsi-tr-03121-part-1)
- [1.3.3. Changelog BSI TR-03121, Part 2, Volume HLBS](#1-3-3-changelog-bsi-tr-03121-part-2-volume-hlbs)
- [1.3.4. Changelog BSI TR-03121, Part 3](#1-3-4-changelog-bsi-tr-03121-part-3)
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

Version 6.0

![Figure](images/image_000000_15e3bf0b54570fe8.png)

<!-- page: 1 -->

Federal Office for Information Security

P.O. Box 20 03 63

53133 Bonn

E-Mail: tribometrics@bsi.bund.de

Internet: https://www.bsi.bund.de

© Federal Office for Information Security 2023

<!-- page: 2 -->

# Table of Contents

1. Changelog .... 1

1.1. Changelog Version 5.4-draft1 .... 1

1.2. Changelog Version 5.4-draft2 .... 4

1.3. Changelog Version 6.0 8

2. Introduction ...... 12

2.1. Motivation and Objectives of Technical Guideline Biometrics 12

2.2. Target Audience and User 12

2.3. Terminology 13

2.4. Business Process Modelling Notation (BPMN) 13

3. Structure of Technical Guideline Biometrics 14

4. How to use this Technical Guideline 16

5. Logging scheme 17

5.1. Use cases 17

5.2. XML schemas 17

6. Application Profiles 18

7. Organisation of the Function Modules 19

8. Organisation of the Partial Application Processes 22

List of Abbreviations 23

Bibliography 24

<!-- page: 3 -->

# List of Figures

2.1. BPMN Symbols used for the Process Modelling 13

3.1. Class Diagram of the Technical Guidelines .... 15

<!-- page: 4 -->

# 1. Changelog

The following tables present the changes introduced to this Technical Guideline since version 5.2. The changelog lists the changes grouped per part of this Technical Guideline, and per building block (Application Profile (AP), Partial Application Process (PAP), Task, Function Module (FM)) or element (section, table, figure):

- Added for new features

- Changed for changes in existing functionality

• Deprecated for soon-to-be removed features

- Removed for now removed features

- Fixed for any bug fixes

• Security in case of vulnerabilities

## 1.1. Changelog Version 5.4-draft1

This chapter includes all changes between Version 5.3 and Version 5.4-draft1.

### 1.1.1. Changelog BSI TR-03121, General

<table><tr><td>Element Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>Schema</td><td>Changed</td><td>Changed schema version to 5v1 for all volumes.</td></tr></table>

Table 1.1 Changelog BSI TR-03121, General

### 1.1.2. Changelog BSI TR-03121, Part 1

<table><tr><td>Element Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>Logging scheme</td><td>Changed</td><td>Updated chapter according to new usage of schema 5v1.</td></tr></table>

Table 1.2 Changelog BSI TR-03121, Part 1

### 1.1.3. Changelog BSI TR-03121, Part 2, Volume HLBS

<table><tr><td>Element Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>Service Definition Facial Image Acquisition System</td><td>Changed</td><td>Usage of schema 5v1 for all volumes.</td></tr><tr><td>Service Definition Basic Facial Image Acquisition System</td><td>Changed</td><td>Usage of schema 5v1 for all volumes.</td></tr><tr><td>Service Definition Fingerprint Acquisition</td><td>Changed</td><td>Usage of schema 5v1 for all volumes.</td></tr><tr><td>Service Definition Rolled Fingerprint Acquisition</td><td>Changed</td><td>Usage of schema 5v1 for all volumes.</td></tr></table>

<!-- page: 5 -->

<table><tr><td>Element Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>Service Definition Self-Service System</td><td>Changed</td><td>Usage of schema 5v1 for all volumes.</td></tr></table>

Table 1.3 Changelog BSI TR-03121, Part 2

1.1.4. Changelog BSI TR-03121, Part 3

<table><tr><td>TR Volume</td><td>Block / Section / Type</td><td>Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>ARE, BCL, GID, IMA</td><td>FM</td><td>LOG-ALL-GENERIC</td><td>Changed</td><td>Changed requirements for IDs.</td></tr><tr><td>ARE, BCL, GID, IMA</td><td>FM</td><td>LOG-FI-GENERIC</td><td>Changed</td><td>Introduced Delivery Element and tradd:BinaryData.</td></tr><tr><td>GID</td><td>FM</td><td>LOG-FP-GENERIC</td><td>Changed</td><td>Introduced Delivery Element and tradd:BinaryData.</td></tr><tr><td>GID</td><td>FM</td><td>LOG-FI-GID2</td><td>Changed</td><td>Introduced Delivery Element and tradd:BinaryData.</td></tr><tr><td>GID</td><td>FM</td><td>LOG-FP-GID2</td><td>Changed</td><td>Introduced tradd:BinaryData Element.</td></tr><tr><td>GID</td><td>FM</td><td>COD-FI-GENERIC</td><td>Changed</td><td>Introduced Delivery Element.</td></tr><tr><td>GID</td><td>Basics</td><td>Legal Requirements</td><td>Changed</td><td>Added bibliography reference to EU regulation 1157/2019.</td></tr><tr><td>BCL, IMA</td><td>FM</td><td>COM-FI-BCL, COM-FI-IMA</td><td>Changed</td><td>Changing description of compression ratio</td></tr><tr><td>ARE, IMA</td><td>FM</td><td>COM-FP-WSQE</td><td>Changed</td><td>Changing description of compression ratio</td></tr><tr><td>GID</td><td>FM</td><td>BIP-FI-GID</td><td>Changed</td><td>Updated requirements</td></tr><tr><td>ARE</td><td>PAP Task</td><td>ACQ-FPR-1</td><td>Changed</td><td>Logging of each quality value of a capture attempt</td></tr><tr><td>IMA</td><td>FM</td><td>COM-FP-IMA</td><td>Changed</td><td>GSAT3 format for SIS instead of NIST file</td></tr><tr><td>ARE</td><td>FM</td><td>COD-ALL-ARE</td><td>Changed</td><td>Changed root element to are-log for new schema version 5v1.</td></tr><tr><td>BCL</td><td>FM</td><td>COD-ALL-BCL</td><td>Changed</td><td>Changed schema version to 5v1.</td></tr><tr><td>GID</td><td>FM</td><td>COD-ALL-GID</td><td>Changed</td><td>Changed root element to gid-log for new schema version 5v1.</td></tr><tr><td>IMA</td><td>FM</td><td>COD-ALL-IMA</td><td>Changed</td><td>Changed schema version to 5v1.</td></tr><tr><td>ARE, BCL, GID, IMA</td><td>FM</td><td>COD-FI-GENERIC</td><td>Changed</td><td>Changed schema version 5v1 for all volumes.</td></tr><tr><td>BCL</td><td>FM</td><td>COD-FI-VER</td><td>Changed</td><td>Fixed element to log for verifications to bcl-log and example reference accordingly.</td></tr></table>

<!-- page: 6 -->

<table><tr><td>TR Volume</td><td>Block / Section / Type</td><td>Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>BCL</td><td>FM</td><td>COD-FP-VER</td><td>Changed</td><td>Fixed element to log for verifications to bcl-log and example reference accordingly.</td></tr><tr><td>ARE</td><td>FM</td><td>LOG-ALL-ARE</td><td>Changed</td><td>Reduced information in LOG FM and moved to schema documentation.</td></tr><tr><td>ARE, BCL, GID, IMA</td><td>FM</td><td>LOG-ALL-GENERIC</td><td>Changed</td><td>Reduced information in LOG FM and moved to schema documentation.</td></tr><tr><td>GID</td><td>FM</td><td>LOG-ALL-GID</td><td>Changed</td><td>Added application profile log information.</td></tr><tr><td>ARE, BCL, GID, IMA</td><td>FM</td><td>LOG-FI-GENERIC</td><td>Changed</td><td>Added FaceDelivery. Removed information from FM, as they are already defined in the schema. Restructured left information.</td></tr><tr><td>ARE, BCL, GID, IMA</td><td>FM</td><td>LOG-FP-GENERIC</td><td>Changed</td><td>Added FaceDelivery. Removed information from FM, as they are already defined in the schema. Restructured left information.</td></tr></table>

<table><tr><td>GID</td><td>FM</td><td>LOG-FP-GID</td><td>Changed</td><td>Restructured FM.</td></tr><tr><td>GID</td><td>FM</td><td>LOG-FI-GID</td><td>Changed</td><td>Restructured FM.</td></tr><tr><td>ARE</td><td>FM</td><td>LOG-ALL-ARE</td><td>Changed</td><td>Added ApplicationProfile information.</td></tr><tr><td>GID</td><td>AP</td><td>AP Scan of Photo-graph</td><td>Added/Changed</td><td>Application Profile &quot;Scan of Photograph&quot; was added again to Volume GID since there will be a few special cases, in which scanning of photographs is still permitted after 1st of May 2025. The scan shall result in a facial image of 622x800 pixels (meaning scan with 600 dpi) to be compliant with the future passport production procedures.</td></tr><tr><td>GID</td><td>FM</td><td>COD-FI-PRD</td><td>Changed</td><td>All facial images which are delivered to the German passport production shall have a size of 622x800 pixels, no matter the source of the image (live enrolled, delivered, scanned).</td></tr><tr><td>GID</td><td>FM</td><td>COD-FI-ROR</td><td>Changed</td><td>Images captured live or delivered to the authority are stored in the Register of Residents with a resolution of at least 1244x1600 pixels. Scanned images are stored with a resolution of at least 622x800 pixels.</td></tr><tr><td>GID</td><td>FM</td><td>COD-FI-GID/GID2</td><td>Renamed</td><td>COD-FI-GID was renamed to COD-FI-CHIP. COD-FI-GID2 was renamed to COD-FI-GID.</td></tr><tr><td>GID</td><td>FM</td><td>QA-FI-GID</td><td>Changed</td><td>Quality assessment was adapted to the new scanning scenario: The quality assessment is to be conducted on the original image. For live captured and delivered images, the original image has a size of 1244x1600 pixels (with an IED of at least 300 pixels), for scanned images, the size is 622x800 pixels (with an IED of at least 90 pixels).</td></tr><tr><td>GID</td><td>FM</td><td>LOG-FI-GID2</td><td>Changed</td><td>Facial images are stored as JPEG in the future. File type &quot;icao-cbeff-bit-bdb-19794-5&quot; was therefore replaced with &quot;JPEG&quot;.</td></tr><tr><td>ARE, BCL, GID, IMA</td><td>FM</td><td>Different FMs</td><td>Changed</td><td>For facial images in colour, the colour space &quot;sRGB&quot; with a colour depth of 24 bit is now mandatory in all Volumes. For grey scale images 8 bit sRGB is used.</td></tr><tr><td>ARE, BCL, GID, IMA</td><td>FM</td><td>UI-FI-BSJ</td><td>Partly Removed</td><td>UI-FI-BSJ ist only required in scenarios with automated facial image acquisition. FM was consequently removed from all scenarios in which a digital camera is used.</td></tr><tr><td>BCL, GID</td><td>FM</td><td>AH-FI-ICS/ICS2</td><td>Changed</td><td>Mandatory Digital Mirror: The feedback screen (digital mirror) is now mandatory in all scenarios where facial images are captured automatically (i.e. SSS, FIAS and ABC in Volumes BCL and GID).</td></tr></table>

<!-- page: 7 -->

<table><tr><td>TR Volume</td><td>Block / Section / Type</td><td>Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>GID</td><td>AP</td><td>AP Bio-metric Data Selection</td><td>Changed</td><td>AP Biometric Data Selection now includes the control verification of fingerprint images which was previously part of AP Unsupervised Self-Service Fingerprint Acquisition System.</td></tr><tr><td>GID</td><td>AP</td><td>AP Unsupervised Self-Service Fingerprint Acquisition System</td><td>Changed</td><td>The control verification of fingerprint images was moved from AP Unsupervised Self-Service Fingerprint Acquisition System to AP Biometric Data Selection.</td></tr><tr><td>GID</td><td>AP</td><td>AP Supervised Fingerprint Acquisition</td><td>Changed</td><td>UI-FP-BSJ is no longer part of AP Supervised Fingerprint Acquisition, because in supervised scenarios, no feedback for biometric subjects is needed.</td></tr><tr><td>GID</td><td>FM</td><td>COM-FI-JP2</td><td>Changed</td><td>The chip image shall have a file size of 17 kB including header information.</td></tr><tr><td>ARE, BCL, GID, IMA</td><td>PAP</td><td>Different PAPs</td><td>Changed</td><td>HLBS has been included as a possible interface in all matching PAPs. HLBS is optional when capturing facial images and fingerprints. However, if HLBS is used, then the corresponding service definition from Volume 2, Part 2 shall be implemented.</td></tr><tr><td>GID</td><td>AP</td><td>AP De-Mail</td><td>Deleted</td><td>Delivery of facial images via De-Mail is no longer permitted from May 2025 on. Therefore, the corresponding Application Profile was deleted.</td></tr></table>

Table 1.4 Changelog BSI TR-03121, Part 3

# 1.2. Changelog Version 5.4-draft2

This chapter includes all changes between Version 5.4-draft1 and Version 5.4-draft2.

## 1.2.1. Changelog BSI TR-03121, General

<table><tr><td>Element Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>NFIQ Version</td><td>Changed</td><td>Use NFIQ Version 2.2</td></tr></table>

Table 1.5 Changelog BSI TR-03121, General

## 1.2.2. Changelog BSI TR-03121, Part 1

<table><tr><td>Element Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>Organisation of Partial Application Processes</td><td>Changed</td><td>Added DEL (Delivery) to table of primary information items.</td></tr></table>

Table 1.6 Changelog BSI TR-03121, Part 1

<!-- page: 8 -->

# 1.2.3. Changelog BSI TR-03121, Part 2, Volume HLBS

<table><tr><td>Element Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>Data Type Application-Profile</td><td>Changed</td><td>Considered new application profile name of GID Basic FIAS.</td></tr></table>

Table 1.7 Changelog BSI TR-03121, Part 2

# 1.2.4. Changelog BSI TR-03121, Part 3

<table><tr><td>TR Volume</td><td>Block / Section / Type</td><td>Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>GID</td><td>FM</td><td>AH-FI-ICS2, AH-FI-SSS2</td><td>Changed</td><td>Added sitting position for SSS in context GID as alternative to standing position. The biometric subject can now be standing upright in front of the camera or sitting upright in front of the camera. In both cases, a body height range of 140-200 cm shall be covered.</td></tr><tr><td>GID</td><td>FM</td><td>AH-FI-ICS2</td><td>Changed</td><td>Added clarification, that adaption to environmental lighting conditions is only expected within common environmental setting and with normal lighting conditions (no direct light from windows etc.).</td></tr><tr><td>GID</td><td>FM</td><td>QA-FI-GID</td><td>Changed</td><td>Inter-eye distance of scanned facial mages was set to (minimum) 120 pixels.</td></tr><tr><td>GID</td><td>AP</td><td>Facial Image Digital Delivery via Cloud</td><td>Changed</td><td>Added clarification for requirements of facial images delivered via cloud. Capture has to be conducted by natural person who ensures quality of facial image and the exclusion of presentation attacks.</td></tr><tr><td>GID</td><td>AP</td><td>Facial Image Digital Delivery via Cloud</td><td>Changed</td><td>Added clarification for requirements of facial images delivered via cloud.Facial images taken by a non-professional photographer shall not be used.</td></tr><tr><td>GID</td><td>AP</td><td>Self Service Systems</td><td>Changed</td><td>Application Profiles &quot;Unsupervised Self-Service Facial Image Acquisition System&quot; and &quot;Unsupervised Self-Service Fingerprint Acquisition System&quot; were clarified to only be used for systems located within agencies and connected directly to the agency&#x27;s network.</td></tr><tr><td>GID</td><td>AP</td><td>Biometric Data Selection</td><td>Changed</td><td>Added clarification on which sources of facial images exist.</td></tr><tr><td>All</td><td>FM</td><td>PAD-FI-APP/APP1</td><td>Changed</td><td>Added requirement of 2% false-alarm-rate maximum.</td></tr><tr><td>All</td><td>FM</td><td>PAD-FP-APP/APP1</td><td>Changed</td><td>Added requirement of 2% false-alarm-rate maximum.</td></tr><tr><td>GID</td><td>FM</td><td>AH-FI-ICS2</td><td>Changed</td><td>For automated facial images acquisitions systems, the requirement to display a feedback screen (digital mirror) was changed from mandatory to optional.</td></tr><tr><td>IMA</td><td>FM</td><td>COD-ALL-IMA</td><td>Changed</td><td>Added alternative to log GSAT container as base64 encoded Binary-Record.</td></tr><tr><td>ARE</td><td>FM</td><td>COD-ALL-ARE</td><td>Changed</td><td>Changed Record to BinaryRecord (was renamed in schema).</td></tr></table>

<!-- page: 9 -->

<table><tr><td>TR Volume</td><td>Block / Section / Type</td><td>Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>GID</td><td>FM</td><td>Different FMs</td><td>Changed</td><td>Removed grey scale images for all live captured and cloud images. Only in the case of scanning, grey scale photographs can be scanned in grey scale (photographs in colour shall be scanned in colour, not grey scale).</td></tr><tr><td>GID</td><td>AP</td><td>AP Supervised Basic Facial Image Acquisition</td><td>Changed</td><td>Renamed Application Profile &quot;Supervised Facial Image Acquisition with Digital Camera&quot; to &quot;Supervised Basic Facial Image Acquisition&quot; to clarify scope of AP.</td></tr><tr><td>GID</td><td>AP</td><td>AP Facial Image Delivery by Digital Camera</td><td>Added</td><td>Added new Application Profile for Facial Image Delivery by Digital Camera that is detached from the operators application.</td></tr><tr><td>GID</td><td>FM</td><td>COM-FI-JP2</td><td>Changed</td><td>Renamed to COM-FI-CHIP to make usage clearer.</td></tr><tr><td>GID</td><td>FM</td><td>COD-FI-PRD</td><td>Changed</td><td>Changed image format to JPEG 2000. The facial image is coded as JPEG 2000 before data transmission to the central document production. The highest possible quality level (i.e. the least compression possible) shall be used.</td></tr><tr><td>GID</td><td>General</td><td>Basics</td><td>Changed</td><td>Changed introduction text to clarify that for fingerprints, a repeated quality assessment at the counter is not necessary. For fingerprints, quality assessment is only done during the enrolment process, not during control verification.</td></tr><tr><td>GID</td><td>PAP</td><td>DEL-FI-SV-1</td><td>Added</td><td>Added new PAP for digital delivered facial images.</td></tr><tr><td>GID</td><td>FM</td><td>LOG-ALL-GID</td><td>Changed</td><td>Changed ApplicationProfile entries according to name changes of application profiles.</td></tr><tr><td>ARE, BCL, GID, IMA</td><td>FM</td><td>UI-FI-OP</td><td>Changed</td><td>Added requirements to display PAD warning and result to the operator if PAD was detected.</td></tr><tr><td>GID</td><td>FM</td><td>O-ALL-USV</td><td>Changed</td><td>Added requirement that within the application scenario GID, the device shall be set up in such a way that it can be permanently observed by an official.</td></tr><tr><td>GID</td><td>FM</td><td>AS-FI-FBS</td><td>Changed</td><td>Requirement &quot;no compression&quot; was sharpened to the effect, that apart from the compression of JPEG itself, no prior or further compression shall be applied.</td></tr><tr><td>GID</td><td>PAP</td><td>ACQ-FI-AUTO-1</td><td>Changed</td><td>Added distinction regarding time limits of the acquisition process: Within the application context GID, the overall acquisition process shall not exceed 30 seconds.</td></tr><tr><td>GID</td><td>FM</td><td>QA-FI-GID</td><td>Changed</td><td>The dimensions of the images (width and height in pixels) may now be +/- 10 pixels.</td></tr><tr><td>ARE</td><td>FM</td><td>LOG-ALL-ARE</td><td>Changed</td><td>Precised logging for facial images from CIR.</td></tr><tr><td>BCL</td><td>FM</td><td>LOG-ALL-BCL</td><td>Changed</td><td>Adapted FM to current schema version.</td></tr><tr><td>GID</td><td>FM</td><td>LOG-ALL-GID</td><td>Changed</td><td>Removed Processing for Document Production from Application-Profile list for logging.</td></tr><tr><td>GID</td><td>FM</td><td>LOG-FI-GID2</td><td>Changed</td><td>Adapted FM to current schema version.</td></tr></table>

<!-- page: 10 -->

<table><tr><td>TR Volume</td><td>Block / Section / Type</td><td>Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>GID</td><td>FM</td><td>LOG-FP-GID2</td><td>Changed</td><td>Adapted FM to current schema version.</td></tr><tr><td>GID</td><td>AP</td><td>Biometric Data Selection</td><td>Changed</td><td>Clarified wording about the resolution of facial images. Also, post-processing of facial images (repeated rotation and cropping) is no longer a step of the Facial Image Selection Procedure.</td></tr><tr><td>BCL, GID</td><td>PAP Task</td><td>ACQ-FPP-USV-1</td><td>Changed</td><td>Simplified timeouts: Only one timeout.</td></tr><tr><td>BCL, GID</td><td>PAP Task</td><td>ACQ-FPS-USV-1</td><td>Changed</td><td>Simplified timeouts: Only one timeout.</td></tr><tr><td>BCL, GID</td><td>PAP Task</td><td>AcQ-FPS-USV-1</td><td>Changed</td><td>Add configurable number of retries, if wrong slap is detected.</td></tr><tr><td>GID</td><td>General</td><td>Basics</td><td>Changed</td><td>Changed text regarding sources of facial images because of the introduction of AP Facial Image Delivery by Digital Camera. The distinction between live images and delivered images is updated to cover all possible image origins.</td></tr><tr><td>GID</td><td>FM</td><td>COD-FI-GID and COD-FI-ROR</td><td>Changed</td><td>Added requirement that the highest possible quality level (i.e. the least compression possible) shall be used.</td></tr><tr><td>GID</td><td>FM</td><td>REF-FI-GID</td><td>Changed</td><td>Added requirements for storage of location where the facial image was taken (&quot;lichtbildaufnehmende Stelle&quot;).</td></tr><tr><td>GID</td><td>AP</td><td>Supervised Facial Image Acquisition System</td><td>Changed</td><td>Added clarification that system is not required to provide a manual mode. In this case, other means to capture a facial image manually must be available within the agency (Basic Facial Image Acquisition System and/or Facial Image Digital Delivery via Digital Camera).</td></tr><tr><td>GID</td><td>FM</td><td>COM-FI-CHIP</td><td>Changed</td><td>Deleted requirement of test interface as compression of JPEG2000 is no longer a task that is performed within the agency but in document production only.</td></tr><tr><td>GID</td><td>FM</td><td>LOG-FI-GID and LOG-FI-GID2</td><td>Changed</td><td>Renamed LOG-FI-GID to LOG-FI-CHIP to make usage in document production clearer. Renamed LOG-FI-GID2 to LOG-FI-GID for consistency.</td></tr><tr><td>GID</td><td>FM</td><td>LOG-FP-GID and LOG-FP-GID2</td><td>Changed</td><td>Renamed LOG-FP-GID to LOG-FP-CHIP to make usage in document production clearer. Renamed LOG-FP-GID2 to LOG-FP-GID for consistency.</td></tr><tr><td>GID</td><td>AP</td><td>Biometric Data Selection</td><td>Changed</td><td>Added reference to AP Supervised Fingerprint Acquisition to be used during control verification. When conducting a control verification, no quality thresholds are to be applied during the repeated acquisition of fingerprints.</td></tr><tr><td>GID</td><td>FM</td><td>AH-FI-DC2 and AH-FI-ICS2</td><td>Changed</td><td>Added reference to ICAO Technical Guideline &quot;Portrait Quality&quot;. Wide-angle setting must not be used.</td></tr><tr><td>ARE, BCL, IMA</td><td>FM</td><td>AH-FI-DC and AH-FI-ICS</td><td>Changed</td><td>Added reference to ICAO Technical Guideline &quot;Portrait Quality&quot;. Wide-angle setting must not be used.</td></tr><tr><td>GID</td><td>FM</td><td>AS-FI-ICS2</td><td>Changed</td><td>Clarified uniform background greyscale in case of elimination of the original background.</td></tr></table>

<!-- page: 11 -->

<table><tr><td>TR Volume</td><td>Block / Section / Type</td><td>Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>GID</td><td>AP</td><td>Biometric Data Selection</td><td>Changed</td><td>Modified the figure concerning the process of control verification of fingerprints: added the operator&#x27;s task to control the biometric subject&#x27;s fingers in case of PAD alarms.</td></tr><tr><td>GID</td><td>FM</td><td>EVA-* and EVA-ALL-APP</td><td>Deleted resp. Added</td><td>Deleted current EVA-FMs from GID volume. The quality statistics that are to be created by the document manufacturer shall be build according to an annex of this TR in the future. This annex will be specified in a future version of this TR. Added EVA-ALL-APP as link to future annex.</td></tr></table>

Table 1.8 Changelog BSI TR-03121, Part 3

# 1.3. Changelog Version 6.0

This chapter includes all changes between Version 5.4-draft2 and Version 6.0.

## 1.3.1. Changelog BSI TR-03121, General

<table><tr><td>Element Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td></td><td></td><td></td></tr></table>

Table 1.9 Changelog BSI TR-03121, General

## 1.3.2. Changelog BSI TR-03121, Part 1

<table><tr><td>Element Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td></td><td></td><td></td></tr></table>

Table 1.10 Changelog BSI TR-03121, Part 1

## 1.3.3. Changelog BSI TR-03121, Part 2, Volume HLBS

<table><tr><td>Element Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>Service Definition Facial Delivery System</td><td>Added</td><td>Added new service definition.</td></tr></table>

Table 1.11 Changelog BSI TR-03121, Part 2

## 1.3.4. Changelog BSI TR-03121, Part 3

<table><tr><td>TR Volume</td><td>Block / Section / Type</td><td>Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>GID</td><td>FM</td><td>AS-FI-ICS3</td><td>Changed</td><td>Replaced the distance measurement by a face recognition property: process terminates if a face completely leaves the capture area.</td></tr><tr><td>GID</td><td>AP</td><td>Biometric Data Selection</td><td>Changed</td><td>Modified two figures to be compliant with the TR regulations.</td></tr><tr><td>BCL, GID</td><td>FM</td><td>O-ALL-USV</td><td>Changed</td><td>Edited requirements to make specifications of ‘visible’ and ‘observable’ clearer.</td></tr><tr><td>GID</td><td>FM</td><td>AH-FI-SSS2</td><td>Changed</td><td>Added the definition of Frankfurt Horizon.</td></tr></table>

<!-- page: 12 -->

<table><tr><td>TR Volume</td><td>Block / Section / Type</td><td>Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>GID</td><td>AP</td><td>Unsupervised Self-Service Facial Image Acquisition System</td><td>Changed</td><td>Added a clarifying footnote that the selection of acquired facial images by the biometric subject is allowed under certain conditions.</td></tr><tr><td>GID</td><td>AP</td><td>Biometric Data Selection</td><td>Changed</td><td>Modified and simplified process flow of figure &quot;Process Facial Image Selection Procedure for German Identity Documents purposes&quot;. Adjusted some wording.</td></tr><tr><td>GID</td><td>AP</td><td>Biometric Data Selection</td><td>Changed</td><td>Modified and simplified process flow of figure &quot;Overview Process of Control Verification of Fingerprints&quot;.</td></tr><tr><td>GID</td><td>AP</td><td>Biometric Data Selection</td><td>Changed</td><td>Added required function modules to the table.</td></tr><tr><td>GID</td><td>AP</td><td>Biometric Data Selection</td><td>Changed</td><td>Rephrased and clarified text regarding Mandatory Process of Fingerprint Images.</td></tr><tr><td>GID</td><td>FM</td><td>PAD-FI-APP1</td><td>Changed</td><td>Deleted relation to fingerprints.</td></tr><tr><td>GID</td><td>AP</td><td>Biometric Data Selection</td><td>Changed</td><td>Modified figure &quot;Process Facial Image Selection Procedure for German Identity Documents purposes&quot; regarding referenced FMs at first task box. Added accidentally deleted text in Mandatory Process regarding both modalities.</td></tr><tr><td>BCL, GID, ARE, IMA</td><td>FM</td><td>LOG-FP-GENERIC</td><td>Changed</td><td>Added configured pixel density of fingerprint scanner to log as ConfigurationInformation.</td></tr><tr><td>GID</td><td>FM</td><td>LOG-FI-GID</td><td>Changed</td><td>Added configured pixel density to log for scanned images as ConfigurationInformation.</td></tr><tr><td>GID</td><td>AP</td><td>Unsupervised Self-Service Finger-print Acquisition System</td><td>Changed</td><td>Removed unnecessary FM (FM UI-FP-OP) from table with Mandatory Function Modules.</td></tr><tr><td>GID</td><td>AP</td><td>Unsupervised Self-Service Finger-print Acquisition System</td><td>Changed</td><td>Added necessary FM (FM COD-FP-CHIP) in table with Mandatory Function Modules.</td></tr><tr><td>GID</td><td>General</td><td>Basics</td><td>Changed</td><td>Added an example how multiple processes can be reduced.</td></tr><tr><td>GID</td><td>FM</td><td>QA-FI-GENERIC</td><td>Changed</td><td>Deleted the explicit mention of the file format JPEG2000.</td></tr><tr><td>GID</td><td>FM</td><td>COD-FI-CHIP</td><td>Changed</td><td>Added Source Type as information to be stored together with facial image in the chip.</td></tr></table>

<!-- page: 13 -->

<table><tr><td>TR Volume</td><td>Block / Section / Type</td><td>Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>GID</td><td>FM</td><td>AH-FI-DC2, AH-FI-ICS2, AS-FI-ICS2</td><td>Changed</td><td>Added reference to &#x27;ICAO Technical Report Portrait Quality&#x27; regarding uniform background. Also, added recommendation that uniform background should be grey.</td></tr><tr><td>ARE, BCL, IMA</td><td>FM</td><td>AH-FI-DC</td><td>Changed</td><td>Added reference to &#x27;ICAO Technical Report Portrait Quality&#x27; regarding uniform background. Also, added recommendation that uniform background should being grey.</td></tr><tr><td>GID</td><td>FM</td><td>QA-FI-GID</td><td>Changed</td><td>Removed range of +/- 10 pixels for image height and image width, as there is no tolerance necessary for these criteria.</td></tr><tr><td>GID</td><td>General</td><td>---</td><td>Changed</td><td>Renamed Register of Residents to Register of Documents.</td></tr><tr><td>GID</td><td>FM</td><td>LOG-ALL-GID</td><td>Changed</td><td>Renamed RegisterOfResidents to RegisterOfDocuments.</td></tr><tr><td>GID</td><td>FM</td><td>LOG-ALL-GID</td><td>Changed</td><td>Added information on StartTime and EndTime of enrolment element as well as the information that all collected data are to be maintained if not explicitly stated otherwise.</td></tr><tr><td>GID</td><td>FM</td><td>LOG-FP-GID</td><td>Changed</td><td>Changed allowance of appearance of Finger element to FingerAcquisition.</td></tr><tr><td>GID</td><td>FM</td><td>COD-FI-ROR</td><td>Changed</td><td>Renamed to COD-FI-ROD (Register of Documents)</td></tr><tr><td>GID</td><td>FM</td><td>REF-FI-GID</td><td>Changed</td><td>Added detailed information on the location, where the facial image was captured (lichtbildaufnehmende Stelle).</td></tr><tr><td>BCL, GID</td><td>PAP Task</td><td>ACQ-FPS-USV-1</td><td>Changed</td><td>Modified describing text to bring it in line with corresponding model.</td></tr><tr><td>BCL, GID</td><td>PAP</td><td>ACQ-FI-SV-5</td><td>Changed</td><td>Modified describing text regarding software based QA and manual review of the operator to bring it in line with corresponding model.</td></tr><tr><td>BCL, GID</td><td>PAP</td><td>ACQ-FI-SV-5</td><td> Changed</td><td>The support of a manual service mode is optional within the application context GID but mandatory otherwise.</td></tr><tr><td>ARE</td><td>AP</td><td>Arrival Attestation Document</td><td>Changed</td><td>Precised overview process and introduced PAP Supervised Facial Image Digital Delivery.</td></tr><tr><td>ARE</td><td>AP</td><td>Arrival Attestation Document</td><td>Changed</td><td>Precised overview process and introduced PAP Supervised Facial ImageDigital Delivery.</td></tr><tr><td>ARE, GID</td><td>PAP</td><td>DEL-FI-SV-1</td><td>Changed</td><td>Added interface requirements.</td></tr><tr><td>BCL</td><td>---</td><td>Bibliography</td><td>Changed</td><td>Updates EES Interface Control Document to version 0.7.2.</td></tr><tr><td>ARE</td><td>PAP</td><td>ACQ-FP442-SV-2</td><td>Changed</td><td>Modified model regarding addition of selection option right before capture of thumbs.</td></tr><tr><td>BCL, GID, ARE, IMA</td><td>FM</td><td>UI-FI-OP</td><td>Changed</td><td>Added requirements regarding displaying PAD alarms to the operator.</td></tr><tr><td>BCL</td><td>FM</td><td>QA-FI-BCL</td><td>Changed</td><td>Deleted ratio of image width and height of 3:4 as quality criterion.</td></tr><tr><td>ARE, BCL, GID, IMA</td><td>FM</td><td>BIP-FP-APP</td><td>Changed</td><td>Resolution of 1000 ppi was missing.</td></tr></table>

<!-- page: 14 -->

<table><tr><td>TR Volume</td><td>Block / Section / Type</td><td>Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>GID</td><td>FM</td><td>AS-FI-ICS2</td><td>Changed</td><td>Marked background elimination as full alternative for using a uniform background (removed disclaimer).</td></tr><tr><td>GID</td><td>AP</td><td>Biometric Data Selection</td><td>Changed</td><td>All biometric data from a SSS are to be retrieved together (not separated in facial images and fingerprints).</td></tr><tr><td>IMA</td><td>APs</td><td>Multi-modal Processing in Immigration Authorities for EES and for SIS</td><td>Changed</td><td>Added FM AS-FP-SF for processes where single-finger scanner are used as backup.</td></tr><tr><td>GID</td><td>FM</td><td>PAD-FI-APP1</td><td>Changed</td><td>Changed interpretation of PAD score. In dependence on the ISO/IEC 30107-2:2017 the value 0 is bona fide, 1 (not 100) is an attack. The value range/data type is kept to [0,1] and double, in order to keep more interim values.</td></tr><tr><td>ARE, GID, IMA</td><td>FM</td><td>PAD-FP-APP</td><td>Changed</td><td>Changed interpretation of PAD score. In dependence on the ISO/IEC 30107-2:2017 the value 0 is bona fide. 1 (not 100) is an attack. The value range/data type is kept to [0,1] and double, in order to keep more interim values</td></tr><tr><td>BCL</td><td>FM</td><td>PAD-FI-APP</td><td>Changed</td><td>Changed interpretation of PAD score. In dependence on the ISO/IEC 30107-2:2017 the value 0 is bonafide, 1 (not 100) is an attack. The value range/data type is kept to [0,1] and double, in order to keep more interim values.</td></tr><tr><td>BCL</td><td>FM</td><td>PAD-FP-APP1</td><td>Changed</td><td>Changed interpretation of PAD score. In dependence on the ISO/IEC 30107-2:2017 the value 0 is bonafid, 1 (not 100) is an attack. The value range/data type is kept to [0,1] and double, in order to keep more interim valuos.</td></tr></table>

Table 1.12 Changelog BSI TR-03121, Part 3

<!-- page: 15 -->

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

<!-- page: 16 -->

Beside these users, this guideline also addresses vendors of biometric systems as well as integrators and application developers.

## 2.3. Terminology

The key words "MUST", MUST NOT", "REQUIRED", "SHALL", "SHALL NOT", "SHOULD", "SHOULD NOT", "RECOMMENDED", "MAY", and "OPTIONAL" in this Technical Guideline are to be interpreted as described in [BIB_RFC2119].

## 2.4. Business Process Modelling Notation (BPMN)

The processes in this Technical Guideline are modelled using the Business Process Modelling Notation (BPMN). ▶Figure 2.1 gives an overview over the relevant icons herein.

![Figure](images/image_000001_fb3a6907b0ee792a.png)

<!-- page: 17 -->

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

<!-- page: 18 -->

![Figure](images/image_000002_60f3fd0d12a64af9.png)

Additionally, the Technical Guideline BSI-TR 03122 "Conformance Test Specification for Technical Guideline TR-03121 Biometrics for Public Sector Applications" describes the requirements that are essential to declare conformance or to declare the absence of conformance. It consists of the following parts:

• Part 1: Framework (TR-03122-1)

• Part 3: Test Cases for Function Modules and Processes (TR-03122-3)

<!-- page: 19 -->

## 4. How to use this Technical Guideline

This chapter gives a short overview how to read and apply this guideline step by step.

1. The user chooses the desired Application Profile. With the help of the Application Profile the user can get a deeper insight into the application, the required software architecture components and the described functionality. TR-03121-2 offers further information about the software architecture component model.

2. Based on the Application Profile, the mandatory Partial Application Processes and Function Modules are identified. One profile can link to several Partial Application Processes and Function Modules due to different kinds of underlying biometric characteristics or the fact that different technologies (e.g. scanners or digital cameras for the digitisation of a photo) are used.

Function Modules are referenced by an explicit identifier, e.g. AH-FP-GID. The first part identifies the requirement type (e.g. Hardware), the second part represents the biometric characteristic (e.g. fingerprint), and the last part denotes a further descriptor, typically the scope (e.g. German Identity Document).

Function Modules for different biometric characteristics are divided by a comma while a choice between different technologies is denoted by a slash (e.g. AH-FP-FTR, AH-PH-FBS/AH-PH-DC).

If a Function Module is denoted with a placeholder between a less-than and greater-than sign (< >) the actual referenced Function Module is dependant on the context in which the Function Module has been mentioned. For example the Function Module AH-FI-<VL> has been mentioned within a Partial Application Process used in the BCL volume, then the actual referenced Function Module is AH-FI-BCL. The same procedure holds for Application Profiles denoted as <AP> analogously. If no specific Function Module applies, then there are no further requirements defined for this context.

Partial Application Processes are referenced by an explicit identifier, refer to Partial Application Profile section.

3. On the basis of the identifier the according Function Module and Partial Application Processes can be examined. Every Function Module and Partial Application Process provides detailed technical requirements and recommendations. Note, each reference to a Function Module or Partial Application Processes is a link within the document.

<!-- page: 20 -->

# 5. Logging scheme

## 5.1. Use cases

This chapter specifies a logging scheme, which allows to document all technical activities performed. The schema files contain additional and mandatory information on technical requirements. Such a logging scheme SHALL be used to measure the quality of the biometric processes across different systems, regardless of the used hard- or software. This enables the possibility of an operational monitoring for technical as well as functional processes and evaluations.

## 5.2. XML schemas

The logging scheme is based on a transactional logging format which collects performance and evaluation results from the different application domains. The schema file trbio5v1.xsd imports all other schema files and as such the main file used for validation.

A separate XML schema definition exists for each volume of TR-03121-3, which SHALL be used within the respective application area. ▶Table 5.1 gives an overview of the different XML schema files.

<table><tr><td>Application domain</td><td>Schemafile</td><td>Namespace</td></tr><tr><td>Alien register enrolment</td><td>are5v1.xsd</td><td>http://trbio.bsi.bund.de/are/5</td></tr><tr><td>Border control log</td><td>bcl5v1.xsd</td><td>http://trbio.bsi.bund.de/bcl/5</td></tr><tr><td>Type definitions</td><td>biotypes5v1.xsd</td><td>http://trbio.bsi.bund.de/base/5</td></tr><tr><td>German identity documents</td><td>gid5v1.xsd</td><td>http://trbio.bsi.bund.de/gid/5</td></tr><tr><td>High level biometric services</td><td>hlbs5v1.xsd</td><td>http://trbio.bsi.bund.de/hlbs/5</td></tr><tr><td>Immigration authorities</td><td>ima5v1.xsd</td><td>http://trbio.bsi.bund.de/ima/5</td></tr><tr><td>Conformance test specification</td><td>biocts5v1.xsd</td><td>http://trbio.bsi.bund.de/biocts/5</td></tr></table>

Table 5.1 Overview XML schema files

<!-- page: 21 -->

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

<!-- page: 22 -->

## 7. Organisation of the Function Modules

Specific technical requirements are structured in Function Modules. They contain detailed technical requirements for the respective component. Function Modules are aligned to the products on the market and to the targets of evaluation. Every Function Module is built of one or more subclauses which are assigned to unique identifiers. Within the subclauses requirements and recommendations are specified in detail.

Function Modules are referenced by their ID, which can contain up to three information items pointing to its contents. The basic structure of an ID is: "FM AAA-BBB-CCC".

Here, AAA is the primary information item, pointing to the main contents. BBB and CCC are optional information items, which can further specify the Function Module. These information items may be two to seven alphanumeric digits. ▶Table 7.1 gives an overview of the different primary information items used for Function Module categories. ▶Table 7.2 gives an overview of the different optional information items BBB used for Function Module categories.

<table><tr><td>Primary Information Item</td><td>Function Module Category</td><td>Description</td></tr><tr><td>AH</td><td>Acquisition Hardware</td><td>Devices that are used for digitising physical representable biometric characteristics are called Acquisition Hardware. Scanners for capturing photographs, digital cameras to capture facial images, fingerprint sensors, or signature tablets can be named as examples.</td></tr><tr><td>AS</td><td>Acquisition Software</td><td>Acquisition Software encapsulates all functionality regarding image processing except for biometric purposes. Therefore, this module usually contains device driver software for the Acquisition Hardware or in general software that is very close to the physical hardware. Furthermore, colour management and image enhancement mechanisms are often part of this software layer.</td></tr><tr><td>BIP</td><td>Biometric Image Processing</td><td>The module Biometric Image Processing provides the extraction of all relevant biometric information from the data, which is provided by the Acquisition Hardware or the Acquisition Software layer. Thus, a proprietary data block is transformed to a digital image of a biometric characteristic. In general, specific image processing for biometric characteristics is addressed here e.g. provision of full frontal images or segmentation of fingerprints.</td></tr></table>

<!-- page: 23 -->

<table><tr><td>Primary Information Item</td><td>Function Module Category</td><td>Description</td></tr><tr><td>CMP</td><td>Biometric Comparison</td><td>The module Biometric Comparison encloses the mechanisms and algorithms to verify or identify an identity based on a one-to-one or one-to-many biometric comparison between reference data and a current biometric sample (usually a live presented image) no matter where the reference is stored.</td></tr><tr><td>COD</td><td>Coding</td><td>This module contains the procedures to code logging data as well as biometric data in defined formats. Interoperability is provided by means of standard compliant coding.</td></tr><tr><td>COM</td><td>Compression</td><td>The objective of the module Compression is to keep the biometric data below a feasible size without losing too much quality for biometric verification or identification.</td></tr><tr><td>EVA</td><td>Evaluation</td><td>Methods and interfaces which are used in the scope of evaluation are the content of this module.</td></tr><tr><td>LOG</td><td>Logging</td><td>The module Logging contains requirements how and in which modality data has to be logged.</td></tr><tr><td>O</td><td>Operation</td><td>Within the module Operation, the working process is specified for the respective operator.</td></tr><tr><td>PAD</td><td>Presentation Attack Detection</td><td>The Presentation Attack Detection modules give requirements on fake detection. This encloses, among other things, functionality and certification requirements.</td></tr><tr><td>QA</td><td>Quality Assessment</td><td>This module contains all kinds of mechanisms and procedures to check the quality of the biometric data or to select the best quality data out of multiple instances. Quality Assessment is typically used in evaluation of an application&#x27;s performance over time.</td></tr><tr><td>REF</td><td>Reference Storage</td><td>The objective of this module is to store biometric data in a way that it can be used for reference purposes later on.</td></tr><tr><td>UI</td><td>User Interface</td><td>The User Interface modules give requirements on visualization and user interaction. This encloses, among other things, functionality, quality assurance information, and veto messages.</td></tr></table>

Table 7.1 Overview FM Categories Primary Information Items

<table><tr><td>Optional Information Item</td><td>Function Module Category</td></tr><tr><td>ALL</td><td>Overall</td></tr><tr><td>CCTV</td><td>Closed Circuit Television (Surveillance Camera)</td></tr></table>

<!-- page: 24 -->

<table><tr><td>Optional Information Item</td><td>Function Module Category</td></tr><tr><td>FI</td><td>Facial Image</td></tr><tr><td>FP</td><td>Fingerprint</td></tr></table>

Table 7.2 Overview FM Categories Optional Information Items

<!-- page: 25 -->

# 8. Organisation of the Partial Application Processes

Partial Application Processes are referenced by their ID, which can contain up to three information items pointing to its contents. The basic structure of an ID is: "PAP (Task) AAA-BBB-CCC-#".

Here, "Task" is optional and is only used if the PAP is a task. AAA is the primary information item, pointing to the main contents. BBB and CCC are optional information items, which can further specify the PAP. These information items may be one to six alphanumeric digits. The abbreviations used for the PAP IDs are listed in ▶Table 8.1 and ▶Table 8.2. All PAP IDs end with a number #. This number is usually 1, unless multiple IDs with similar preceding information items exist. In this case, they are enumerated increasingly.

<table><tr><td>Primary Information Item</td><td>Description</td></tr><tr><td>ACQ</td><td>Acquisition</td></tr><tr><td>ASS</td><td>Assessment</td></tr><tr><td>DEL</td><td>Delivery</td></tr><tr><td>EVA</td><td>Evaluation</td></tr><tr><td>ID</td><td>Identification</td></tr><tr><td>UPD</td><td>Update</td></tr><tr><td>VER</td><td>Verification</td></tr></table>

Table 8.1 Overview PAP ID Primary Information Items

<table><tr><td>Optional Information Item</td><td>Description</td></tr><tr><td>ALL</td><td>Overall</td></tr><tr><td>AUTO</td><td>Automated</td></tr><tr><td>B</td><td>Biometrics (fingerprints and facial images)</td></tr><tr><td>EES</td><td>Entry-Exit-System</td></tr><tr><td>FI</td><td>Facial Image</td></tr><tr><td>FP10R</td><td>Fingerprint 10 Finger Rolled</td></tr><tr><td>FP2P</td><td>2 Plain Fingerprints</td></tr><tr><td>FP4141</td><td>Fingerprint 4-1-4-1</td></tr><tr><td>FP442</td><td>Fingerprint 4-4-2</td></tr><tr><td>FPS</td><td>Single Slap Fingerprint Image</td></tr><tr><td>ID</td><td>Identification</td></tr><tr><td>nCIR</td><td>no Connected Identity Register</td></tr><tr><td>SV</td><td>Supervised</td></tr><tr><td>USV</td><td>Unsupervised</td></tr><tr><td>VER</td><td>Verification</td></tr><tr><td>wCIR</td><td>with Connected Identity Register</td></tr></table>

Table 8.2 Overview PAP ID Optional Information Items

<!-- page: 26 -->

List of Abbreviations

<table><tr><td>Abbreviation</td><td>Description</td></tr><tr><td>AP</td><td>Application Profile</td></tr><tr><td>ARE</td><td>Alien Register Enrolment</td></tr><tr><td>BCL</td><td>Border Control</td></tr><tr><td>FM</td><td>Function Module</td></tr><tr><td>GID</td><td>German Identity Documents</td></tr><tr><td>HLBS</td><td>High Level Biometric Services</td></tr><tr><td>IMA</td><td>Immigration Authorities</td></tr><tr><td>PAP</td><td>Partial Application Process</td></tr></table>

<!-- page: 27 -->

# Bibliography

[BIB_RFC2119] RFC 2119: Key words for use in RFCs to Indicate Requirement Levels.
