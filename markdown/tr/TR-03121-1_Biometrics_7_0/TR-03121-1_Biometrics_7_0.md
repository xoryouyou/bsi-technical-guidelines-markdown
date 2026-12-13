---
source: "tr/TR-03121-1_Biometrics_7_0.pdf"
doc: "TR-03121-1_Biometrics_7_0"
pages: 26
sha256: "663c5457f743d50a35859d17787074ae0403f1c2dd9a8b465cf505f47ffc8c40"
converter: "baidu/Unlimited-OCR-2 (transformers 4.57.1, revision 5632329a32e1)"
figures: 3
converted: 2026-12-06
---

## Inhaltsverzeichnis

- [1.1 Changelog Version 7.0-draft1](#1-1-changelog-version-7-0-draft1)
- [1.2.1 Changelog BSI TR-03121, General](#1-2-1-changelog-bsi-tr-03121-general)
- [1.2.2 Changelog BSI TR-03121, Part 1](#1-2-2-changelog-bsi-tr-03121-part-1)
- [1.2.3 Changelog BSI TR-03121, Part 2, Volume HLBS](#1-2-3-changelog-bsi-tr-03121-part-2-volume-hlbs)
- [1.3.1 Changelog BSI TR-03121, General](#1-3-1-changelog-bsi-tr-03121-general)
- [1.3.2 Changelog BSI TR-03121, Part 1](#1-3-2-changelog-bsi-tr-03121-part-1)
- [2.1 Motivation and Objectives of Technical Guideline Biometrics](#2-1-motivation-and-objectives-of-technical-guideline-biometrics)
- [2.2 Target Audience and User](#2-2-target-audience-and-user)
- [2.3 Terminology](#2-3-terminology)
- [2.4 Business Process Modelling Notation (BPMN)](#2-4-business-process-modelling-notation-bpmn)
- [4 How to use this Technical Guideline](#4-how-to-use-this-technical-guideline)
- [5.1 Use cases](#5-1-use-cases)
- [5.2 XML schemas](#5-2-xml-schemas)

<!-- page: 0 -->

BSI Technical Guideline TR-03121-1

# Biometrics for Public Sector Applications

Part 1: Framework

Version 7.0

![Figure](images/image_000000_98428961887f9660.png)

<!-- page: 1 -->

Federal Office for Information Security

PO Box 20 03 63

53133 Bonn

E-Mail: trbiometrics@bsi.bund.de

Internet: https://www.bsi.bund.de

© Federal Office for Information Security 2025

<!-- page: 3 -->

# Table of Contents

1 Changelog .... 1

1.1 Changelog Version 7.0-draft1 .... 1

1.2 Changelog Version 7.0-draft2 .... 3

1.3 Changelog Version 7.0 .... 5

2 Introduction 9

2.1 Motivation and Objectives of Technical Guideline Biometrics 9

2.2 Target Audience and User 9

2.3 Terminology 9

2.4 Business Process Modelling Notation (BPMN) 10

3 Structure of Technical Guideline Biometrics 11

4 How to use this Technical Guideline 13

5 Logging scheme 14

5.1 Use cases 14

5.2 XML schemas 14

6 Application Profiles 15

7 Organisation of the Function Modules 16

8 Organisation of the Partial Application Processes 18

List of Abbreviations 19

Bibliography 20

<!-- page: 4 -->

# List of Figures

2.1. BPMN Symbols used for the Process Modelling 10

3.1. Class Diagram of the Technical Guidelines ...... 12

<!-- page: 6 -->

# 1 Changelog

The following tables present the changes introduced to this Technical Guideline since version 6.0. The changelog lists the changes grouped per part of this Technical Guideline, and per building block (Application Profile (AP), Partial Application Process (PAP), Task, Function Module (FM)) or element (section, table, figure):

- Added for new features

- Changed for changes in existing functionality

• Deprecated for soon-to-be removed features

- Removed for now removed features

- Fixed for any bug fixes

• Security in case of vulnerabilities

## 1.1 Changelog Version 7.0-draft1

This chapter includes all changes between Version 6.0 and Version 7.0-draft1.

### 1.1.1 Changelog BSI TR-03121, General

<table><tr><td>Element Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>Schema</td><td>Changed</td><td>Replace XMLRecord with BinaryRecord in are5v2_overall_example.xml.</td></tr></table>

Table 1.1 Changelog BSI TR-03121, General

### 1.1.2 Changelog BSI TR-03121, Part 1

<table><tr><td>Element Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>-</td><td>-</td><td>-</td></tr></table>

Table 1.2 Changelog BSI TR-03121, Part 1

### 1.1.3 Changelog BSI TR-03121, Part 2, Volume HLBS

<table><tr><td>Element Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>Service Definition &quot;Rolled Fingerprint Acquisition&quot;</td><td>Changed</td><td>Changed unclear Service UUID to unique UUID</td></tr></table>

Table 1.3 Changelog BSI TR-03121, Part 2

### 1.1.4 Changelog BSI TR-03121, Part 3

<table><tr><td>TR Volume</td><td>Block / Section / Type</td><td>Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>GID</td><td>FM</td><td>REF-FI-GID, LOG-ALL-GID</td><td>Changed</td><td>Changed &quot;Behördenkennziffer (BHKZ)&quot; to &quot;Behördenkennzahl (BKZ)&quot; to standardise the name.</td></tr><tr><td>BCL, GID, VIS, ARE, GIS, IMA</td><td>FM</td><td>AH-FI-DC, AH-FI-DC2</td><td>Changed</td><td>Added clarification for requirements of facial image cameras. Capture of full frontal facial image shall be possible and the camera shall allow cropping of captured facial image.</td></tr><tr><td>BCL, GID, VIS, ARE, GIS, IMA</td><td>FM</td><td>UI-FP-OP, UI-FI-OP</td><td>Changed</td><td>Added clarification for the case that no PAD result is available. This information shall be displayed to the operator.</td></tr></table>

<!-- page: 7 -->

<table><tr><td>TR Volume</td><td>Block / Section / Type</td><td>Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>GID</td><td>FM</td><td>AS-FI-FBS</td><td>Changed</td><td>Removed the selection of the scanning mode for images in colour or in grey scale.</td></tr><tr><td>ARE</td><td>AP</td><td>Arrival At-testation Document</td><td>Changed</td><td>Replaced PAP ACQ-FI-SV-2 with PAP ACQ-FI-SV-4.</td></tr><tr><td>ARE</td><td>AP</td><td>Arrival At-testation Document in Special Situations</td><td>Changed</td><td>Replaced PAP ACQ-FI-SV-2 with PAP ACQ-FI-SV-4.</td></tr><tr><td>ARE</td><td></td><td>Arrival At-testation Document</td><td>Changed</td><td>Marked PAP DEL-FI-SV-1 as optional.</td></tr><tr><td>ARE</td><td></td><td>Arrival At-testation Document in Special Situations</td><td>Changed</td><td>Marked PAP DEL-FI-SV-1 as optional.</td></tr><tr><td>ARE</td><td>AP</td><td>Registration with Biometric Identification</td><td>Added</td><td>Added new Application Profile &quot;Registration with Biometric Identification&quot;.</td></tr><tr><td>ARE</td><td>AP</td><td>Document Issuing with Biometric Verification</td><td>Added</td><td>Added new Application Profile &quot;Document Issuing with Biometric Verification&quot;.</td></tr><tr><td>ARE</td><td>FM</td><td>COD-ALL-ARE</td><td>Changed</td><td>Removed the alternative option of using BinaryRecord elements.</td></tr><tr><td>BCL, GID, VIS, ARE, GIS, IMA</td><td>FM</td><td>LOG-FI-GENERIC, LOG-FP-GENERIC</td><td>Changed</td><td>Added the special case of canceled acquisition.</td></tr><tr><td>BCL, ARE, IMA</td><td>FM</td><td>AS-FP-SLP</td><td>Changed</td><td>Added the alternative of hardware-based detection.</td></tr><tr><td>GID</td><td>FM</td><td>COD-FI-CHIP</td><td>Changed</td><td>Added footnote to ISO reference BIB_ISO_FACE (transition to BIB_ISO_39794-5).</td></tr><tr><td>GID</td><td>FM</td><td>COD-FP-CHIP</td><td>Changed</td><td>Added footnote to ISO references BIB_ISO_FINGER (transition to BIB_ISO_39794-4).</td></tr><tr><td>GID</td><td>Basics for German Identity Documents</td><td>--</td><td>Changed</td><td>Added ISO/IEC 39794-4 and ISO/IEC 39794-5.</td></tr><tr><td>BCL</td><td>Volume Border Control</td><td>--</td><td>Changed</td><td>Added ISO/IEC 39794-4 and ISO/IEC 39794-5.</td></tr><tr><td>ARE</td><td>Volume Alien Register Enrolment</td><td>-</td><td>Changed</td><td>Added chapter for Application Profile combinations.</td></tr></table>

<!-- page: 8 -->

<table><tr><td>TR Volume</td><td>Block / Section / Type</td><td>Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>ARE</td><td>FM</td><td>LOG-ALL-ARE</td><td>Changed</td><td>Added new Application Profiles.</td></tr></table>

Table 1.4 Changelog BSI TR-03121, Part 3

# 1.2 Changelog Version 7.0-draft2

This chapter includes all changes between Version 7.0-draft1 and Version 7.0-draft2.

## 1.2.1 Changelog BSI TR-03121, General

<table><tr><td>Element Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>Schema</td><td>Changed</td><td>Add the attribute selected for bio:FaceCapture.</td></tr><tr><td>Schema</td><td>Changed</td><td>Add PGM and PNM data type to type.record.type.</td></tr><tr><td>Schema</td><td>Changed</td><td>Add result attribute to FingerDelivery and FaceDelivery.</td></tr></table>

Table 1.5 Changelog BSI TR-03121, General

## 1.2.2 Changelog BSI TR-03121, Part 1

<table><tr><td>Element Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>-</td><td>-</td><td>-</td></tr></table>

Table 1.6 Changelog BSI TR-03121, Part 1

## 1.2.3 Changelog BSI TR-03121, Part 2, Volume HLBS

<table><tr><td>Element Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>Service Definition &quot;Rolled Fingerprint Acquisition&quot;</td><td>Changed</td><td>Changed unclear Version value of ServiceInformation to acutal version of the current BSI TR-03121.</td></tr><tr><td>Service Definition &quot;Facial Image Delivery Acquisition&quot;</td><td>Changed</td><td>Changed unclear Version value of ServiceInformation to acutal version of the current BSI TR-03121.</td></tr><tr><td>ervice Definition &quot;Facial Image Delivery System&quot;</td><td>Changed</td><td>Configuration Parameter FacialImages: hlbs:Image SHALL contain bio:Origin within xmlParameters; image format according to Application Profile.</td></tr><tr><td>ervice Definition &quot;Facial Image Delivery System&quot;</td><td>Changed</td><td>User Command Parameter CropManually: added ImageListItem to specify the image to crop.</td></tr><tr><td>ervice Definition &quot;Facial Image Delivery System&quot;</td><td>Changed</td><td>User Command Parameter RotateManually: added ImageListItem to specify the image to rotate manually.</td></tr><tr><td>ervice Definition &quot;Facial Image Delivery System&quot;</td><td>Changed</td><td>User Command Parameter AcceptImage: added ImageListItem to specify the image to accept.</td></tr><tr><td>ervice Definition &quot;Facial Image Delivery System&quot;</td><td>Changed</td><td>User Command Parameter RejectImage: renamed to RejectAllImages.</td></tr><tr><td>ervice Definition &quot;Facial Image Delivery System&quot;</td><td>Changed</td><td>Feedback Parameter QAFeedback: renamed to QAFeedbackList, changed type to hlbs:StringList.</td></tr><tr><td>ervice Definition &quot;Facial Image Delivery System&quot;</td><td>Changed</td><td>Feedback Parameter QAEntireFacialImage: renamed to QAEntireFacialImageList, changed type to hlbs:ImageList; image format according to Application Profile.</td></tr><tr><td>Service Definition &quot;Facial Image Delivery System&quot;</td><td>Changed</td><td>Feedback Parameter QACroppedFacialImage: renamed to QACroppedFacialImageList, changed type to hlbs:ImageList; image format according to Application Profile.</td></tr></table>

<!-- page: 9 -->

<table><tr><td>Element Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>Service Definition &quot;Facial Image Delivery System&quot;</td><td>Changed</td><td>Feedback Parameter QACroppedFacialImageRotation: renamed to QACroppedFacialImageRotationList, changed type to hlbs:StringList.</td></tr><tr><td>Service Definition &quot;Facial Image Delivery System&quot;</td><td>Changed</td><td>Results Parameter FaceAcquisition: renamed to FaceDelivery.</td></tr><tr><td>Service Definition &quot;Facial Image Acquisition System&quot;</td><td>Changed</td><td>Changed unclear Version value of ServiceInformation to acutal version of the current BSI TR-03121.</td></tr><tr><td>Service Definition &quot;Basic Facial Image Acquisition System&quot;</td><td>Changed</td><td>Changed unclear Version value of ServiceInformation to acutal version of the current BSI TR-03121.</td></tr></table>

Table 1.7 Changelog BSI TR-03121, Part 2

1.2.4 Changelog BSI TR-03121, Part 3

<table><tr><td>TR Volume</td><td>Block / Section / Type</td><td>Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>GID</td><td>FM</td><td>LOG-FI-GID</td><td>Changed</td><td>Restricted the Exif data to printable ASCII characters.</td></tr><tr><td>GID</td><td>FM</td><td>AS-FI-DC2, AH-FI-DC2</td><td>Changed</td><td>Restricted the dispensing with a uniform background.</td></tr><tr><td>ARE</td><td>AP</td><td>Document Issuing with Bio-metric Verification, Arrival Attestation Document, Arrival Attestation Document in Special Situations</td><td>Changed</td><td>Changed order of printing and logging.</td></tr><tr><td>ARE</td><td>AP</td><td>Document Issuing with Bio-metric Verification, Arrival Attestation Document</td><td>Changed</td><td>Verification is included in PAP Task.</td></tr><tr><td>GID</td><td>AP</td><td>Biometric Data Selection</td><td>Changed</td><td>Added a clarification for the resolution of non-scanned facial images.</td></tr><tr><td>GID</td><td>FM</td><td>COD-FI-GID</td><td>Changed</td><td>Fixed the image resolution to 1244x1600 pixels.</td></tr></table>

<!-- page: 10 -->

<table><tr><td>TR Volume</td><td>Block / Section / Type</td><td>Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>GID</td><td>FM</td><td>COD-FI-ROD</td><td>Changed</td><td>Fixed the image resolution to 1244x1600 pixels.</td></tr><tr><td>GID</td><td>FM</td><td>COD-FP-CHIP</td><td>Changed</td><td>The ICAO-CBEFF container will be omitted in the future.</td></tr><tr><td>GID</td><td>AP</td><td>Biometric Data Selection</td><td>Changed</td><td>Added required FM LOG-ALL-BDS</td></tr><tr><td>GID</td><td>FM</td><td>LOG-ALL-GID</td><td>Changed</td><td>Moved parts to FM LOG-ALL-BDS</td></tr><tr><td>GID</td><td>FM</td><td>LOG-ALL-BDS</td><td>Added</td><td>Created new FM with parts of FM LOG-ALL-GID</td></tr><tr><td>GID</td><td>Basics for German Identity Documents</td><td>-</td><td>Changed</td><td>Changed ISO references and added footnotes to the ISO/IEC 39794 series.</td></tr><tr><td>BCL</td><td>Volume Border Control</td><td>-</td><td>Changed</td><td>Changed ISO references and added footnotes to the ISO/IEC 39794 series.</td></tr></table>

Table 1.8 Changelog BSI TR-03121, Part 3

# 1.3 Changelog Version 7.0

This chapter includes all changes between Version 7.0-draft2 and Version 7.0.

## 1.3.1 Changelog BSI TR-03121, General

<table><tr><td>Element Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>Bibliography</td><td>Changed</td><td>[BIB_EES_ICD_Annex5] Renamed from [BIB_EES_ICD] as it refers to Annex 5 and updated from Version 0.7.2 to Version 00_07_06_errata2</td></tr><tr><td>Bibliography</td><td>Changed</td><td>[BIB_EES_ICD] Updated from Version 0.7.2 to Version 00_07_06_errata2</td></tr><tr><td>Schema</td><td>Changed</td><td>Changes to the XML schema are recorded in the schema changelog (CHANGELOG.md). However, we would like to highlight a minor change in the XML Schema which has larger impact to the XML-logs to be written: The copyReasons attribute of XMLRecord and BinaryRecord SHALL now be used within the copied record (like the already used copyReferences attribute), instead of being written down to the original record.</td></tr><tr><td>Schema</td><td>Changed</td><td>Introduce new schema version 6v1 for all volumes.</td></tr></table>

Table 1.9 Changelog BSI TR-03121, General

## 1.3.2 Changelog BSI TR-03121, Part 1

<table><tr><td>Element Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>-</td><td>-</td><td>-</td></tr></table>

Table 1.10 Changelog BSI TR-03121, Part 1

<!-- page: 11 -->

# 1.3.3 Changelog BSI TR-03121, Part 2, Volume HLBS

<table><tr><td>Element Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>Service Definition &quot;Rolled Fingerprint Acquisition&quot;</td><td>Changed</td><td>Added &quot;DiscardAll&quot; to possible values of parameter ID &quot;Result&quot; of result elements.</td></tr></table>

Table 1.11 Changelog BSI TR-03121, Part 2

# 1.3.4 Changelog BSI TR-03121, Part 3

<table><tr><td>TR Volume</td><td>Block / Section / Type</td><td>Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>ARE</td><td>FM</td><td>LOG-ALL-ARE</td><td>Changed</td><td>Listed root elements and sub-elements to log</td></tr><tr><td>BCL</td><td>FM</td><td>LOG-ALL-BCL</td><td>Changed</td><td>Listed root elements and sub-elements to log</td></tr><tr><td>GID</td><td>FM</td><td>LOG-ALL-GID</td><td>Changed</td><td>Listed root elements and sub-elements to log</td></tr><tr><td>GID</td><td>FM</td><td>LOG-FI-GID</td><td>Changed</td><td>Changed MultiModalAcquisition to MultiModalProcess</td></tr><tr><td>GID</td><td>FM</td><td>LOG-FP-GID</td><td>Changed</td><td>Changed MultiModalAcquisition to MultiModalProcess</td></tr><tr><td>ARE, BCL, GID</td><td>FM</td><td>LOG-FI-GENERIC</td><td>Changed</td><td>Changed MultiModalAcquisition to MultiModalProcess</td></tr><tr><td>ARE, BCL, GID</td><td>FM</td><td>LOG-FP-GENERIC</td><td>Changed</td><td>Changed MultiModalAcquisition to MultiModalProcess</td></tr><tr><td>GID</td><td>FM</td><td>LOG-ALL-BDS</td><td>Changed</td><td>Added footnote preview for logging fingerprint data during the ISO transition phase</td></tr><tr><td>BCL, IMA</td><td>FM</td><td>COD-FI-EES</td><td>Changed</td><td>Changed requirements according to new EES ICD version.</td></tr><tr><td>BCL, IMA</td><td>FM</td><td>COD-FP-EES</td><td>Changed</td><td>Changed requirements according to new EES ICD version.</td></tr><tr><td>BCL</td><td>FM</td><td>COM-FI-BCL</td><td>Changed</td><td>Changed requirements according to new EES ICD version.</td></tr><tr><td>BCL</td><td>FM</td><td>COM-FP-BCL</td><td>Changed</td><td>Changed requirements according to new EES ICD version.</td></tr><tr><td>IMA</td><td>FM</td><td>COM-FI-IMA</td><td>Changed</td><td>Changed requirements according to new EES ICD version.</td></tr><tr><td>IMA</td><td>FM</td><td>COM-FP-IMA</td><td>Changed</td><td>Changed requirements according to new EES ICD version.</td></tr><tr><td>GID</td><td>FM</td><td>COD-FI-ROD, COD-FI-PRD, COD-FI-GID</td><td>Changed</td><td>The resulting scanned facial image shall be a color image (24 bit sRGB).</td></tr><tr><td>ARE, BCL,GID, IMA</td><td>FM</td><td>AS-FP-MF</td><td>Changed</td><td>List of requirements with respect to acquisition setting levels.</td></tr><tr><td>BCL, GID</td><td>FM</td><td>O-ALL-USV</td><td>Changed</td><td>Maximum visual angle is set to 50°.</td></tr><tr><td>GID</td><td>FM</td><td>PAD-FI-APP1</td><td>Changed</td><td>In case of a PAD alarm, all facial images within an acquisition shall be forwarded.</td></tr></table>

<!-- page: 12 -->

<table><tr><td>TR Volume</td><td>Block / Section / Type</td><td>Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>ARE, BCL, GID, IMA</td><td>FM</td><td>UI-FI-OP</td><td>Changed</td><td>Changed wording and added requirements in the case of a PAD alarm.</td></tr><tr><td>BCL, GID</td><td>FM</td><td>O-ALL-USV</td><td>Changed</td><td>Added requirements for the product documentation.</td></tr><tr><td>ARE</td><td>AP</td><td>Registration with Biometric Identification</td><td>Changed</td><td>Added Function Modules for the case of supervised SSS.</td></tr><tr><td>GID</td><td>FM</td><td>AH-FI-SSS2</td><td>Changed</td><td>Clarified the range of the optical path.</td></tr><tr><td>ARE</td><td>AP</td><td>Document Issuing with Biometric Verification</td><td>Changed</td><td>Updated Process Issuing with Biometric Verification in order to allow re-capture of plain and/or rolled fingerprints. Included FMs accordingly.</td></tr><tr><td>GID</td><td>FM</td><td>AS-FI-FBS</td><td>Changed</td><td>Added color requirements.</td></tr><tr><td>GID</td><td>PAP</td><td>ACQ-FI-SV-4</td><td>Changed</td><td>Added clarification about manual capture mode.</td></tr><tr><td>GID</td><td>PAP</td><td>ACQ-FI-SV-4</td><td>Changed</td><td>Added automatic mode with capture after fixed time interval.</td></tr><tr><td>GID</td><td>PAP</td><td>ACQ-FI-SV-5</td><td>Changed</td><td>Added description for manual trigger in automated mode.</td></tr><tr><td>ARE</td><td>AP</td><td>Arrival At-testation Document (Single Process at Counter)</td><td>Changed</td><td>Updated Arrival Attestation Document (Single Process at Counter) to allow re-capture of plain and/or rolled fingerprints.</td></tr><tr><td>GID</td><td>PAP</td><td>ACQ-FI-AUTO-1</td><td>Changed</td><td>Excluded background replacement in the overall GID timeout.</td></tr><tr><td>GID</td><td>FM</td><td>AS-FI-DC2</td><td>Changed</td><td>Rephrased requirements regarding (uniform) background.</td></tr><tr><td>GID</td><td>FM</td><td>AS-FI-ICS2</td><td>Changed</td><td>Rephrased requirements regarding (uniform) background.</td></tr><tr><td>GID</td><td>FM</td><td>AH-FI-DC2</td><td>Changed</td><td>Rephrased requirements regarding (uniform) background.</td></tr><tr><td>GID</td><td>FM</td><td>COD-FI-PRD</td><td>Changed</td><td>Added clarification about lossless compression.</td></tr><tr><td>GID</td><td>FM</td><td>AH-FI-ICS2</td><td>Changed</td><td>Rephrased requirements regarding (uniform) background.</td></tr><tr><td>GID</td><td>PAP</td><td>ACQ-FI-AUTO-1</td><td>Changed</td><td>Clarified the timeout start in the figure.</td></tr><tr><td>ARE</td><td>AP</td><td>Registration with Biometric Identification</td><td>Changed</td><td>Skip fingerprint acquisition if legal requirements are not given.</td></tr></table>

<!-- page: 13 -->

<table><tr><td>TR Volume</td><td>Block / Section / Type</td><td>Name</td><td>Type of Change</td><td>Change Description</td></tr><tr><td>ARE</td><td>AP</td><td>Document Issuing with Biometric Verification</td><td>Changed</td><td>Skip fingerprint acquisition if legal requirements are not given.</td></tr><tr><td>ARE</td><td>AP</td><td>Arrival Attestation Document</td><td>Changed</td><td>Skip fingerprint acquisition if legal requirements are not given.</td></tr><tr><td>ARE</td><td>AP</td><td>Arrival Attestation Document in Special Situations</td><td>Changed</td><td>Skip fingerprint acquisition if legal requirements are not given.</td></tr><tr><td>ARE</td><td>AP</td><td>Arrival Attestation Document (Single Process at Counter)</td><td>Changed</td><td>Receive trigger for total re-acquisition from PAP ACQ-FP10R-SV-1 and remove duplicate control verification (as already implemented in PAP Task ACQ-FPR-1).</td></tr><tr><td>ARE</td><td>AP</td><td>Document Issuing with Bio-metric Verification</td><td>Changed</td><td>Receive trigger for total re-acquisition from PAP ACQ-FP10R-SV-1 and remove duplicate control verification (as already implemented in Pap Task ACQ-FPR-1).</td></tr><tr><td>ARE</td><td>PAP</td><td>ACQ-FP10R-SV-1</td><td>Changed</td><td>Implement loop for capture sequence and receive trigger from PAP Task ACQ-FPR-1.</td></tr><tr><td>ARE</td><td>PAP Task</td><td>ACQ-FPR-1</td><td>Changed</td><td>Optimized process for captures with insufficient quality and re-designed operator&#x27;s decision tree for successful and non-successful captures.</td></tr><tr><td>GID</td><td>FM</td><td>BIP-FI-GID</td><td>Changed</td><td>Added, that padding SHALL NOT be used.</td></tr><tr><td>ARE</td><td>FM</td><td>BIP-FI-DC-HQ</td><td>Changed</td><td>Added, that padding SHALL NOT be used.</td></tr><tr><td>GID</td><td>FM</td><td>O-ALL-USV</td><td>Changed</td><td>Added description and figure regarding obstruction angles.</td></tr></table>

Table 1.12 Changelog BSI TR-03121, Part 3

<!-- page: 14 -->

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

<!-- page: 15 -->

## 2.4 Business Process Modelling Notation (BPMN)

The processes in this Technical Guideline are modelled using the Business Process Modelling Notation (BPMN). ▶Figure 2.1 gives an overview over the relevant icons herein.

![Figure](images/image_000001_d1584c53c630406f.png)

<!-- page: 16 -->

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

- Border Control (BCL)

• German Identity Documents (GID)

• Alien Register Enrolment (ARE)

• Immigration Authorities (IMA)

Please refer to ▶Figure 3.1 for a class diagram of the structure described above.

<!-- page: 17 -->

![Figure](images/image_000002_de9a428ee6157304.png)

Additionally, the Technical Guideline BSI-TR 03122 "Conformance Test Specification for Technical Guideline TR-03121 Biometrics for Public Sector Applications" describes the requirements that are essential to declare conformance or to declare the absence of conformance. It consists of the following parts:

• Part 1: Framework (TR-03122-1)

• Part 3: Test Cases for Function Modules and Processes (TR-03122-3)

<!-- page: 18 -->

## 4 How to use this Technical Guideline

This chapter gives a short overview how to read and apply this guideline step by step.

1. The user chooses the desired Application Profile. With the help of the Application Profile the user can get a deeper insight into the application, the required software architecture components and the described functionality. TR-03121-2 offers further information about the software architecture component model.

2. Based on the Application Profile, the mandatory Partial Application Processes and Function Modules are identified. One profile can link to several Partial Application Processes and Function Modules due to different kinds of underlying biometric characteristics or the fact that different technologies (e.g. scanners or digital cameras for the digitisation of a photo) are used.

Function Modules are referenced by an explicit identifier, e.g. AH-FP-GID. The first part identifies the requirement type (e.g. Hardware), the second part represents the biometric characteristic (e.g. fingerprint), and the last part denotes a further descriptor, typically the scope (e.g. German Identity Document).

Function Modules for different biometric characteristics are divided by a comma while a choice between different technologies is denoted by a slash (e.g. AH-FP-FTR, AH-PH-FBS/AH-PH-DC).

If a Function Module is denoted with a placeholder between a less-than and greater-than sign (< >) the actual referenced Function Module is dependant on the context in which the Function Module has been mentioned. For example the Function Module AH-FI-<VL> has been mentioned within a Partial Application Process used in the BCL volume, then the actual referenced Function Module is AH-FI-BCL. The same procedure holds for Application Profiles denoted as <AP> analogously. If no specific Function Module applies, then there are no further requirements defined for this context.

Partial Application Processes are referenced by an explicit identifier, refer to Partial Application Profile section.

3. On the basis of the identifier the according Function Module and Partial Application Processes can be examined. Every Function Module and Partial Application Process provides detailed technical requirements and recommendations. Note, each reference to a Function Module or Partial Application Processes is a link within the document.

<!-- page: 19 -->

# 5 Logging scheme

## 5.1 Use cases

This chapter specifies a logging scheme, which allows to document all technical activities performed. The schema files contain additional and mandatory information on technical requirements. Such a logging scheme SHALL be used to measure the quality of the biometric processes across different systems, regardless of the used hard- or software. This enables the possibility of an operational monitoring for technical as well as functional processes and evaluations.

## 5.2 XML schemas

The logging scheme is based on a transactional logging format which collects performance and evaluation results from the different application domains. The schema file trbio6v1.xsd imports all other schema files and as such the main file used for validation.

A separate XML schema definition exists for each volume of TR-03121-3, which SHALL be used within the respective application area. ▶Table 5.1 gives an overview of the different XML schema files.

<table><tr><td>Application domain</td><td>Schemafile</td><td>Namespace</td></tr><tr><td>Alien register enrolment</td><td>are6v1.xsd</td><td>http://trbio.bsi.bund.de/are/6</td></tr><tr><td>Border control log</td><td>bcl6v1.xsd</td><td>http://trbio.bsi.bund.de/bcl/6</td></tr><tr><td>Type definitions</td><td>biotypes6v1.xsd</td><td>http://trbio.bsi.bund.de/base/6</td></tr><tr><td>German identity documents</td><td>gid6v1.xsd</td><td>http://trbio.bsi.bund.de/gid/6</td></tr><tr><td>High level biometric services</td><td>hlbs6v1.xsd</td><td>http://trbio.bsi.bund.de/hlbs/6</td></tr><tr><td>Immigration authorities</td><td>ima6v1.xsd</td><td>http://trbio.bsi.bund.de/ima/6</td></tr><tr><td>Conformance test specification</td><td>biocts6v1.xsd</td><td>http://trbio.bsi.bund.de/biocts/6</td></tr></table>

Table 5.1 Overview XML schema files

<!-- page: 20 -->

# 6 Application Profiles

Different areas in which this guideline can be used are defined in separate Application Profiles. Application Profiles can have mandatory status, e.g. through published regulations and laws or by requirements given in tenders. Besides, such Application Profiles can also be considered as Best Practices. Thus, the certification process SHALL use one or more separate Application Profiles.

An Application Profile is described with the following items:

• Introduction (legal requirements)

- Process overview

- Target audience

- Users

• Relevant standards and conditions

- List of

- required Function Modules

- required Partial Application Processes

<!-- page: 21 -->

# 7 Organisation of the Function Modules

Specific technical requirements are structured in Function Modules. They contain detailed technical requirements for the respective component. Function Modules are aligned to the products on the market and to the targets of evaluation. Every Function Module is built of one or more subclauses which are assigned to unique identifiers. Within the subclauses requirements and recommendations are specified in detail.

Function Modules are referenced by their ID, which can contain up to three information items pointing to its contents. The basic structure of an ID is: "FM AAA-BBB-CCC".

Here, AAA is the primary information item, pointing to the main contents. BBB and CCC are optional information items, which can further specify the Function Module. These information items may be two to seven alphanumeric digits. ▶Table 7.1 gives an overview of the different primary information items used for Function Module categories. ▶Table 7.2 gives an overview of the different optional information items BBB used for Function Module categories.

<table><tr><td>Primary Information Item</td><td>Function Module Category</td><td>Description</td></tr><tr><td>AH</td><td>Acquisition Hardware</td><td>Devices that are used for digitising physical representable biometric characteristics are called Acquisition Hardware. Scanners for capturing photographs, digital cameras to capture facial images, fingerprint sensors, or signature tablets can be named as examples.</td></tr><tr><td>AS</td><td>Acquisition Software</td><td>Acquisition Software encapsulates all functionality regarding image processing except for biometric purposes. Therefore, this module usually contains device driver software for the Acquisition Hardware or in general software that is very close to the physical hardware. Furthermore, colour management and image enhancement mechanisms are often part of this software layer.</td></tr><tr><td>BIP</td><td>Biometric Image Processing</td><td>The module Biometric Image Processing provides the extraction of all relevant biometric information from the data, which is provided by the Acquisition Hardware or the Acquisition Software layer. Thus, a proprietary data block is transformed to a digital image of a biometric characteristic. In general, specific image processing for biometric characteristics is addressed here e.g. provision of full frontal images or segmentation of fingerprints.</td></tr><tr><td>CMP</td><td>Biometric Comparison</td><td>The module Biometric Comparison encloses the mechanisms and algorithms to verify or identify an identity based on a one-to-one or one-to-many biometric comparison between reference data and a current biometric sample (usually a live presented image) no matter where the reference is stored.</td></tr><tr><td>COD</td><td>Coding</td><td>This module contains the procedures to code logging data as well as biometric data in defined formats. Interoperability is provided by means of standard compliant coding.</td></tr></table>

<!-- page: 22 -->

<table><tr><td>Primary Information Item</td><td>Function Module Category</td><td>Description</td></tr><tr><td>COM</td><td>Compression</td><td>The objective of the module Compression is to keep the biometric data below a feasible size without losing too much quality for biometric verification or identification.</td></tr><tr><td>EVA</td><td>Evaluation</td><td>Methods and interfaces which are used in the scope of evaluation are the content of this module.</td></tr><tr><td>LOG</td><td>Logging</td><td>The module Logging contains requirements how and in which modality data has to be logged.</td></tr><tr><td>O</td><td>Operation</td><td>Within the module Operation, the working process is specified for the respective operator.</td></tr><tr><td>PAD</td><td>Presentation Attack Detection</td><td>The Presentation Attack Detection modules give requirements on fake detection. This encloses, among other things, functionality and certification requirements.</td></tr><tr><td>QA</td><td>Quality Assessment</td><td>This module contains all kinds of mechanisms and procedures to check the quality of the biometric data or to select the best quality data out of multiple instances. Quality Assessment is typically used in evaluation of an application&#x27;s performance over time.</td></tr><tr><td>REF</td><td>Reference Storage</td><td>The objective of this module is to store biometric data in a way that it can be used for reference purposes later on.</td></tr><tr><td>UI</td><td>User Interface</td><td>The User Interface modules give requirements on visualization and user interaction. This encloses, among other things, functionality, quality assurance information, and veto messages.</td></tr></table>

Table 7.1 Overview FM Categories Primary Information Items

<table><tr><td>Optional Information Item</td><td>Function Module Category</td></tr><tr><td>ALL</td><td>Overall</td></tr><tr><td>CCTV</td><td>Closed Circuit Television (Surveillance Camera)</td></tr><tr><td>FI</td><td>Facial Image</td></tr><tr><td>FP</td><td>Fingerprint</td></tr></table>

Table 7.2 Overview FM Categories Optional Information Items

<!-- page: 23 -->

# 8 Organisation of the Partial Application Processes

Partial Application Processes are referenced by their ID, which can contain up to three information items pointing to its contents. The basic structure of an ID is: "PAP (Task) AAA-BBB-CCC-#".

Here, "Task" is optional and is only used if the PAP is a task. AAA is the primary information item, pointing to the main contents. BBB and CCC are optional information items, which can further specify the PAP. These information items may be one to six alphanumeric digits. The abbreviations used for the PAP IDs are listed in ▶Table 8.1 and ▶Table 8.2. All PAP IDs end with a number #. This number is usually 1, unless multiple IDs with similar preceding information items exist. In this case, they are enumerated increasingly.

<table><tr><td>Primary Information Item</td><td>Description</td></tr><tr><td>ACQ</td><td>Acquisition</td></tr><tr><td>ASS</td><td>Assessment</td></tr><tr><td>DEL</td><td>Delivery</td></tr><tr><td>EVA</td><td>Evaluation</td></tr><tr><td>ID</td><td>Identification</td></tr><tr><td>UPD</td><td>Update</td></tr><tr><td>VER</td><td>Verification</td></tr></table>

Table 8.1 Overview PAP ID Primary Information Items

<table><tr><td>Optional Information Item</td><td>Description</td></tr><tr><td>ALL</td><td>Overall</td></tr><tr><td>AUTO</td><td>Automated</td></tr><tr><td>B</td><td>Biometrics (fingerprints and facial images)</td></tr><tr><td>EES</td><td>Entry-Exit-System</td></tr><tr><td>FI</td><td>Facial Image</td></tr><tr><td>FP10R</td><td>Fingerprint 10 Finger Rolled</td></tr><tr><td>FP2P</td><td>2 Plain Fingerprints</td></tr><tr><td>FP4141</td><td>Fingerprint 4-1-4-1</td></tr><tr><td>FP442</td><td>Fingerprint 4-4-2</td></tr><tr><td>FPS</td><td>Single Slap Fingerprint Image</td></tr><tr><td>ID</td><td>Identification</td></tr><tr><td>nCIR</td><td>no Connected Identity Register</td></tr><tr><td>SV</td><td>Supervised</td></tr><tr><td>USV</td><td>Unsupervised</td></tr><tr><td>VER</td><td>Verification</td></tr><tr><td>wCIR</td><td>with Connected Identity Register</td></tr></table>

Table 8.2 Overview PAP ID Optional Information Items

<!-- page: 24 -->

List of Abbreviations

<table><tr><td>Abbreviation</td><td>Description</td></tr><tr><td>AP</td><td>Application Profile</td></tr><tr><td>ARE</td><td>Alien Register Enrolment</td></tr><tr><td>BCL</td><td>Border Control</td></tr><tr><td>FM</td><td>Function Module</td></tr><tr><td>GID</td><td>German Identity Documents</td></tr><tr><td>HLBS</td><td>High Level Biometric Services</td></tr><tr><td>IMA</td><td>Immigration Authorities</td></tr><tr><td>PAP</td><td>Partial Application Process</td></tr></table>

<!-- page: 25 -->

# Bibliography

[BIB_RFC2119] RFC 2119: Key words for use in RFCs to Indicate Requirement Levels.
