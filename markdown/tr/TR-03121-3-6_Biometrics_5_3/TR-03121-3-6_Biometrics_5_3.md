---
source: "tr/TR-03121-3-6_Biometrics_5_3.pdf"
doc: "TR-03121-3-6_Biometrics_5_3"
pages: 53
sha256: "990cb39e177406411a34dbd92eb5d81b77713d88dc8b9900b419a9fb8ae912aa"
converter: "baidu/Unlimited-OCR-2 (transformers 4.57.1, revision 5632329a32e1)"
figures: 14
converted: 2026-12-06
---

## Inhaltsverzeichnis

- [Table of Contents](#table-of-contents)
- [1. Volume Immigration Authorities](#1-volume-immigration-authorities)
- [2.1. Application Profile Multimodal Processing in Immigration Authorities for EES](#2-1-application-profile-multimodal-processing-in-immigration-authorities-for-ees)
- [2.2.1. Mandatory Process](#2-2-1-mandatory-process)
- [2.2.2. Relevant Standards and Conditions](#2-2-2-relevant-standards-and-conditions)
- [2.2.3. Mandatory Function Modules](#2-2-3-mandatory-function-modules)
- [2.2.4. Mandatory Partial Application Processes](#2-2-4-mandatory-partial-application-processes)
- [3. Partial Application Processes](#3-partial-application-processes)
- [3.1. PAP ACQ-FI-SV-4: Supervised Facial Image Acquisition without CIR Lookup](#3-1-pap-acq-fi-sv-4-supervised-facial-image-acquisition-without-cir-lookup)
- [3.1.1. Process](#3-1-1-process)
- [3.2.1. Process](#3-2-1-process)
- [3.2.1.1. Interface Requirements](#3-2-1-1-interface-requirements)
- [3.2.2. PAP Task ACQ-FPS-SV-1: Capture Slap Supervised](#3-2-2-pap-task-acq-fps-sv-1-capture-slap-supervised)
- [3.3.1. Process](#3-3-1-process)
- [3.3.1.1. Interface Requirements](#3-3-1-1-interface-requirements)
- [3.3.2. PAP Task ACQ-FPS-SV-1: Capture Slap Supervised](#3-3-2-pap-task-acq-fps-sv-1-capture-slap-supervised)
- [3.4.1. Process](#3-4-1-process)
- [3.4.2. PAP Task ACQ-FPS-SV-1: Capture Slap Supervised](#3-4-2-pap-task-acq-fps-sv-1-capture-slap-supervised)
- [3.4.2.1. PAP Task ACQ-FPP-SV-2: Capture Plain Fingerprint Supervised](#3-4-2-1-pap-task-acq-fpp-sv-2-capture-plain-fingerprint-supervised)
- [4.1. FM Category Acquisition Hardware](#4-1-fm-category-acquisition-hardware)
- [4.1.2.1.3. Contrast Transfer Function](#4-1-2-1-3-contrast-transfer-function)
- [4.2. FM Category Acquisition Software](#4-2-fm-category-acquisition-software)
- [4.2.3.1. Requirements](#4-2-3-1-requirements)
- [4.3.1. FM BIP-FI-APP](#4-3-1-fm-bip-fi-app)
- [4.3.2. FM BIP-FP-APP](#4-3-2-fm-bip-fp-app)
- [4.4.1. FM QA-FI-GENERIC](#4-4-1-fm-qa-fi-generic)
- [4.4.2.1. Requirements](#4-4-2-1-requirements)
- [4.4.3.1. Requirements](#4-4-3-1-requirements)
- [4.4.3.1.4. Thresholds for Plain Fingerprints for Enrolment Purposes](#4-4-3-1-4-thresholds-for-plain-fingerprints-for-enrolment-purposes)
- [4.5.1. FM PAD-FP-APP](#4-5-1-fm-pad-fp-app)
- [4.6.1. FM COM-FI-GENERIC](#4-6-1-fm-com-fi-generic)
- [4.6.2.1. Requirements](#4-6-2-1-requirements)
- [4.6.3. FM COM-FP-IMA](#4-6-3-fm-com-fp-ima)
- [4.6.4. FM COM-FP-WSQE](#4-6-4-fm-com-fp-wsqe)
- [4.7. FM Category Operation](#4-7-fm-category-operation)
- [4.8.1. FM UI-FI-OP](#4-8-1-fm-ui-fi-op)
- [4.8.2.2. Recommendations](#4-8-2-2-recommendations)
- [4.8.3. FM UI-FP-OP](#4-8-3-fm-ui-fp-op)
- [4.8.3.2. Recommendations](#4-8-3-2-recommendations)
- [4.8.4. FM UI-FP-BSJ](#4-8-4-fm-ui-fp-bsj)
- [4.9.1. FM LOG-ALL-GENERIC](#4-9-1-fm-log-all-generic)
- [4.9.2. FM LOG-ALL-IMA](#4-9-2-fm-log-all-ima)
- [4.9.3. FM LOG-FI-GENERIC](#4-9-3-fm-log-fi-generic)
- [4.9.4. FM LOG-FP-GENERIC](#4-9-4-fm-log-fp-generic)
- [4.9.4.1. Requirements](#4-9-4-1-requirements)
- [4.10. FM Category Coding](#4-10-fm-category-coding)
- [4.10.1. FM COD-ALL-IMA](#4-10-1-fm-cod-all-ima)
- [4.10.1.1. Requirements](#4-10-1-1-requirements)
- [4.10.2. FM COD-ALL-EES](#4-10-2-fm-cod-all-ees)
- [4.10.2.1. Requirements](#4-10-2-1-requirements)
- [4.10.3. FM COD-ALL-GSAT3](#4-10-3-fm-cod-all-gsat3)
- [4.10.3.1. Requirements](#4-10-3-1-requirements)
- [4.10.3.2. Recommendations](#4-10-3-2-recommendations)
- [4.10.4.1. Requirements](#4-10-4-1-requirements)
- [4.10.5. FM COD-FI-EES](#4-10-5-fm-cod-fi-ees)
- [4.10.6. FM COD-FI-GSAT3](#4-10-6-fm-cod-fi-gsat3)
- [4.10.7. FM COD-FP-EES](#4-10-7-fm-cod-fp-ees)
- [4.10.8. FM COD-FP-GSAT3](#4-10-8-fm-cod-fp-gsat3)
- [Bibliography](#bibliography)

<!-- page: 0 -->

BSI Technical Guideline TR-03121-3

# Biometrics for Public Sector Applications

Part 3: Application Profiles, Function Modules and Processes

Volume 6: Immigration Authorities (IMA)

Version 5.3

![Figure](images/image_000000_4cab074ece09fcaf.png)

<!-- page: 1 -->

Federal Office for Information Security

P.O. Box 20 03 63

53133 Bonn

E-Mail: TRBiometrics@bsi.bund.de

Internet: https://bsi.bund.de

© Federal Office for Information Security 2022

<!-- page: 2 -->

## Table of Contents

1. Volume Immigration Authorities .... 1

2. Application Profiles 2

2.1. Application Profile Multimodal Processing in Immigration Authorities for EES 2

2.2. Application Profile Multimodal Processing in Immigration Authorities for SIS 3

3. Partial Application Processes 6

3.1. PAP ACQ-FI-SV-4: Supervised Facial Image Acquisition without CIR Lookup 6

3.2. PAP ACQ-FP442-SV-1: Supervised Acquisition 4-4-2 for Enrolment 7

3.3. PAP ACQ-FP4141-SV-1: Supervised Acquisition 4-1-4-1 for Enrolment 11

3.4. PAP ACQ-FPS-SV-1: Supervised Acquisition Single Slap 15

4. Function Modules 19

4.1. FM Category Acquisition Hardware 19

4.2. FM Category Acquisition Software 22

4.3. FM Category Biometric Image Processing 23

4.4. FM Category Quality Assessment 24

4.5. FM Category Presentation Attack Detection 30

4.6. FM Category Compression 31

4.7. FM Category Operation 33

4.8. FM Category User Interface 34

4.9. FM Category Logging 36

4.10. FM Category Coding 41

List of Abbreviations 48

Bibliography 49

<!-- page: 3 -->

# List of Figures

2.1. Data Acquisition and Processing at an Immigration Authority 2

2.2. Data Acquisition and Processing at an Immigration Authority 4

3.1. Partial Application Process "Supervised Facial Image Acquisition without CIR Lookup" 7

3.2. Partial Application Process Task "Capture Live Facial Image" 7

3.3. Partial Application Process "Supervised Acquisition 4-4-2 for Enrolment" 8

3.4. Partial Application Process Task "Capture Slap Supervised" 10

3.5. Partial Application Process Task "Capture Plain Fingerprint Supervised" 11

3.6. Partial Application Process "Supervised Acquisition 4-1-4-1 for Enrolment" 12

3.7. Partial Application Process Task "Capture Slap Supervised" 14

3.8. Partial Application Process Task "Capture Plain Fingerprint Supervised" 15

3.9. Partial Application Process "Supervised Acquisition Slap" 15

3.10. Partial Application Process Task "Capture Slap Supervised" 17

3.11. Partial Application Process Task "Capture Plain Fingerprint Supervised" 18

<!-- page: 4 -->

## 1. Volume Immigration Authorities

German Immigration Authorities (IMA) are assigned various tasks, which, among others, include the issuance of resident permits, the renewal of resident permits, or the handling of illegal staying Third-Country Nationals (TCNs). Using biometrics in these tasks enhances the quality of these tasks and is therefore usually not only legally allowed but even more compulsory. The biometric modalities, which are generally in use, are fingerprints (flat) and the facial image. Which biometrics are needed in a given use-case heavily depends on the specific use-case and the corresponding legislation. This also applies to usage of the biometrics once they are acquired, which might be an enrolment in identity registers, a 1:1-verification against biometric data in an identity register or in an electronic document, or a 1:n identification in identity registers.

To achieve a uniform level of quality and security across Germany whenever biometric data is used, a standardized approach is needed when it comes to the acquisition of biometric for further usage. On the one hand, varying quality in the acquisition of biometrics would inevitably also result in varying quality in the subsequent processes, which should be avoided. On the other hand, a standardized acquisition (quality, data format, etc.) also facilitates standardization of all subsequent steps in public sector applications.

This Technical Guideline (TR) therefore defines standards for the acquisition of biometric data to be used in applications of the German immigration authorities. Different processes are modelled with the goal, that for each relevant use-cases, a process can be found herein, which meets the specific technical and legal demands. Nevertheless, the decision, which process is to be called in which use-case at which time, is not in the scope of this document.

This volume consists out of two Application Profiles (APs), namely ▶Section 2.1 and ▶Section 2.2

<!-- page: 5 -->

# 2. Application Profiles

## 2.1. Application Profile Multimodal Processing in Immigration Authorities for EES

### 2.1.1. Mandatory Process

Figure 2.1 depicts the acquisition process at an Immigration Authority. In general, the biometric data of the applicant SHALL be captured sequentially. Depending on the use-case it is required to acquire fingerprints and / or a facial image of the biometric subject. For all acquisitions enrolment quality SHALL be used in order to simplify the over all processes (e.g. a facial image that has been used for a verification is not needed to be recaptured for an enrolment).

In the case of fingerprint acquisition for a verification within Entry-Exit System (EES) as Central Identity Register (CIR) it would be sufficient to acquire the four flat fingerprints of the slap which is stored within the EES.

In the case of facial image acquisition a digital camera SHALL be used.

In the end the acquired biometrics are used for enrolment, verifications and / or identifications within one or multiple CIRs. Within this application profile this is mainly EES.

![Figure](images/image_000001_49a9b2a4a85ae3a8.png)

### 2.1.2. Relevant Standards and Conditions

In addition to the legal requirements, further basic directives and standards are applicable:

• [BIB_ISO_FINGER]

• [BIB_ISO_FACE]

<!-- page: 6 -->

# 2.1.3. Mandatory Function Modules

All Function Modules which SHALL be applied for the Application Profile are presented in ▶Table 2.1 whereby slash-separated entries denote alternative Function Modules and comma-separated entries denote requirements for all specified Function Modules.

<table><tr><td>Module Category</td><td>Required Function Modules</td></tr><tr><td>Acquisition Hardware</td><td>▶FM AH-FI-DC, ▶FM AH-FP-OPT</td></tr><tr><td>Acquisition Software</td><td>▶FM AS-FI-DC, ▶FM AS-FP-MF, ▶FM AS-FP-SLP</td></tr><tr><td>Biometric Image Processing</td><td>▶FM BIP-FI-APP, ▶FM BIP-FP-APP</td></tr><tr><td>Quality Assessment</td><td>▶FM QA-FI-GENERIC, ▶FM QA-FI-IMA, ▶FM QA-FP-APP</td></tr><tr><td>Presentation Attack Detection</td><td>▶FM PAD-FP-APP</td></tr><tr><td>Coding</td><td>▶FM COD-ALL-IMA, ▶FM COD-ALL-EES, ▶FM COD-FI-GENERIC, ▶FM COD-FI-EES, ▶FM COD-FP-EES</td></tr><tr><td>Compression</td><td>▶FM COM-FI-GENERIC, ▶FM COM-FI-IMA, ▶FM COM-FP-IMA, ▶FM COM-FP-WSQE</td></tr><tr><td>Operation</td><td>▶FM O-FI-ALL, ▶FM O-FI-DC, ▶FM O-FP-ALL</td></tr><tr><td>User Interface</td><td>▶FM UI-FI-OP, ▶FM UI-FI-BSJ, ▶FM UI-FP-OP, ▶FM UI-FP-BSJ</td></tr><tr><td>Reference Storage</td><td>-</td></tr><tr><td>Biometric Comparison</td><td>-</td></tr><tr><td>Logging</td><td>▶FM LOG-ALL-GENERIC, ▶FM LOG-ALL-IMA, ▶FM LOG-FI-GENERIC, ▶FM LOG-FP-GENERIC</td></tr><tr><td>Evaluation</td><td>Will be amended in a future version of this TR.</td></tr></table>

Table 2.1 Required Function Modules Application Profile Multimodal Processing in Immigration Authorities for EES

# 2.1.4. Mandatory Partial Application Processes

All Partial Application Processes which SHALL be applied for the Application Profile are presented in ▶Table 2.2 whereby slash-separated entries denote alternative Partial Application Processes and comma-separated entries denote requirements for all specified Partial Application Processes.

<table><tr><td>No.</td><td>Required Partial Application Process</td></tr><tr><td>1</td><td>▶PAP ACQ-FI-SV-4: Supervised Facial Image Acquisition without CIR Lookup</td></tr><tr><td>2</td><td>▶PAP ACQ-FPS-SV-1: Supervised Acquisition Single Slap</td></tr></table>

Table 2.2 Required Partial Application Processes Application Profile Multimodal Processing in Immigration Authorities for EES

# 2.2. Application Profile Multimodal Processing in Immigration Authorities for SIS

## 2.2.1. Mandatory Process

▶Figure 2.2 depicts the acquisition process at an Immigration Authority. The acquisition of ten flat fingerprints of the biometric subject SHALL be conducted. For all acquisitions enrolment quality SHALL be used in order to simplify the over all processes (e.g. a set of fingerprints that has been used for a verification within Schengen Information System (SIS) is not needed to be recaptured for an enrolment later).

<!-- page: 7 -->

In the end the acquired biometrics are used for enrolment, verifications and / or identifications within one or multiple CIRs. Within this application profile this is mainly SIS.

![Figure](images/image_000002_70f3b36c408d6241.png)

## 2.2.2. Relevant Standards and Conditions

In addition to the legal requirements, further basic directives and standards are applicable: [BIB_ISO_FINGER]

## 2.2.3. Mandatory Function Modules

All Function Modules which SHALL be applied for the Application Profile are presented in ▶Table 2.3 whereby slash-separated entries denote alternative Function Modules and comma-separated entries denote requirements for all specified Function Modules.

<table><tr><td>Module Category</td><td>Required Function Modules</td></tr><tr><td>Acquisition Hardware</td><td>▶FM AH-FP-OPT</td></tr><tr><td>Acquisition Software</td><td>▶FM AS-FP-MF, ▶FM AS-FP-SLP</td></tr><tr><td>Biometric Image Processing</td><td>▶FM BIP-FP-APP</td></tr><tr><td>Quality Assessment</td><td>▶FM QA-FP-APP</td></tr><tr><td>Presentation Attack Detection</td><td>▶FM PAD-FP-APP</td></tr><tr><td>Coding</td><td>▶FM COD-ALL-IMA, ▶FM COD-ALL-GSAT3, ▶FM COD-FP-GSAT3</td></tr><tr><td>Compression</td><td>▶FM COM-FP-IMA, ▶FM COM-FP-WSQE</td></tr><tr><td>Operation</td><td>▶FM O-FP-ALL</td></tr><tr><td>User Interface</td><td>▶FM UI-FP-OP, ▶FM UI-FP-BSJ</td></tr><tr><td>Reference Storage</td><td>-</td></tr><tr><td>Biometric Comparison</td><td>-</td></tr><tr><td>Logging</td><td>▶FM LOG-ALL-GENERIC, ▶FM LOG-ALL-IMA, ▶FM LOG-FP-GENERIC</td></tr><tr><td>Evaluation</td><td>Will be amended in a future version of this TR.</td></tr></table>

Table 2.3 Required Function Modules Application Profile Multimodal Processing in Immigration Authorities for SIS

## 2.2.4. Mandatory Partial Application Processes

All Partial Application Processes which SHALL be applied for the Application Profile are presented in ▶Table 2.4 whereby slash-separated entries denote alternative Partial Application Processes and comma-separated entries denote requirements for all specified Partial Application Processes.

<!-- page: 8 -->

<table><tr><td>No.</td><td>Required Partial Application Process</td></tr><tr><td>1</td><td>▶PAP ACQ-FP442-SV-1: Supervised Acquisition 4-4-2 for Enrolment / ▶PAP ACQ-FP4141-SV-1: Supervised Acquisition 4-1-4-1 for Enrolment</td></tr></table>

Table 2.4 Required Partial Application Profile Multimodal Processing in Immigration Authorities for SIS

<!-- page: 9 -->

## 3. Partial Application Processes

The Partial Application Processes (PAPs) specified by the following sections provide process specifications of basic biometric processes, e.g. the acquisition, identification or verification of biometrics or the evaluation processes for verification and identification. The PAPs are referenced by the relevant Application Profiles and are part of the overall processes specified therein.

A PAP MAY also be a task. A task is a process which functions as a generic reusable building block which is used by another PAP and is not referenced by an Application Profile directly.

The specific Function Modules that SHALL be implemented in the processes of this chapter are specified by the relevant Application Profiles.

## 3.1. PAP ACQ-FI-SV-4: Supervised Facial Image Acquisition without CIR Lookup

## 3.1.1. Process

The facial image acquisition process, refer to ▶Figure 3.1, described by this section requires a supervised situation. Note, that the ▶PAP Task ACQ-FI-1: Capture Live Facial Image is used here. The biometric subject's facial image is captured using live enrolment equipment (including a digital camera within a photo studio setup) operated by an operator $ ^{1} $ .

In case the system detects a face, the facial image capture SHALL be performed automatically. However, the operator SHALL also have the option to perform the capture manually. An immediately performed cropping and de-rotation to the face and software quality assessment for the captured facial image ensures its biometric usability. If the quality assessment succeeds positively, the image SHALL be shown to the operator. If the quality is assessed as insufficient and the timeout has not exceeded yet, the system SHALL recapture. If the operator has captured manually, the image SHALL be shown to the operator in any case. In case the timeout has exceeded, the system SHALL identify the best captured facial image and show this image to the operator. The operator has the option to correct the cropping and de-rotation on the shown image manually. The operator has the option to accept the captured facial image. The image is then release to the calling application. This is also the case, if the quality has been assessed as insufficient by the system. In the negative case, the facial image SHALL be discarded, the timeout is reset and a recapture is performed.

If the timeout exceeds and no facial image has been captured (neither with sufficient nor with insufficient quality), the process terminates without releasing an image. It is the operator's decision to restart the acquisition process or to perform other actions.

The process SHALL be supervised by an operator.

1 See ISO/IEC 19794-5, Annex B for "Best practices for Face Images"

<!-- page: 10 -->

![Figure](images/image_000003_a1d5eead4d58eb2c.png)

# 3.1.1.1. Interface Requirements

If High Level Biometric Services (HLBS) is used by the system, the "Service Definition Basic Facial Image Acquisition System" of Part 2, Volume 2 of this Technical Guideline SHALL be implemented.

# 3.1.2. PAP Task ACQ-FI-1: Capture Live Facial Image

▶ Figure 3.2 depicts the basic process of a live facial image capture. If the image acquisition is not supervised Presentation Attack Detection (PAD) SHALL be performed. In case of supervised image acquisition PAD is OPTIONAL.

![Figure 3.1. Partial Application Process "Supervised Facial Image Acquisition without CIR Lookup"](images/image_000004_60cb0c97db08957a.png)

*Figure 3.1. Partial Application Process "Supervised Facial Image Acquisition without CIR Lookup"*

# 3.2. PAP ACQ-FP442-SV-1: Supervised Acquisition 4-4-2 for Enrolment

## 3.2.1. Process

▶ Figure 3.3 depicts the capture process for the 4-4-2 enrolment scenario. Note, that the ▶ PAP Task ACQ-FPS-SV-1: Capture Slap Supervised is used here. The 4-4-2 sequences are described in detail subsequently:

1. acquire right hand: index finger, middle finger, ring finger, little finger

2. acquire left hand: index finger, middle finger, ring finger, little finger

3. thumbs of both hands (simultaneously)

<!-- page: 11 -->

Additional single finger captures are possible for each slap capture. This variant is only RECOMMENDED to be provided by the workflow if a slap capture does not yield to sufficient quality.

The process SHALL be supervised by an operator.

![Figure](images/image_000005_1a6149376b1a859b.png)

## 3.2.1.1. Interface Requirements

If HLBS is used by the system, the "Service Definition Fingerprint Acquisition" of Part 2, Volume 2 of this Technical Guideline SHALL be implemented.

## 3.2.2. PAP Task ACQ-FPS-SV-1: Capture Slap Supervised

Figure 3.4 depicts the basic process for a plain supervised slap capture. A plain slap capture can be part of more complex acquisition processes, e.g. a ten finger acquisition by the 4-1-4-1 capture sequence. The plain slap capture is subsequently described in detail. The quality assessment is conducted according to the requirements of the applicable $\triangleright$ FM Category Quality Assessment. Note, that the $\triangleright$ PAP Task ACQ-FPP-SV-2: Capture Plain Fingerprint Supervised is used here.

If the biometric subject is physically not capable to place all fingers of the slap on the capture hardware at the same time to achieve a slap image of good quality, the operator can decide to capture each finger of the slap in single finger capture mode. This SHALL be possible during the entire process. Hereby, single finger capture mode refers to the ▶ PAP Task ACQ-FPP-SV-2: Capture Plain Fingerprint Supervised as described below.

<!-- page: 12 -->

1. The counter variable for the number of attempts for capturing the current slap SHALL be initialized as i = 1.

2. The slap image SHALL be retrieved from hardware. While the image is retrieved from hardware, PAD SHALL be performed. Note: The operator SHALL have the option to manually conduct the capture of slap(s).

3. The fingerprints SHALL be segmented and each SHALL be quality assessed.

a. In case the quality of the fingerprints meets the quality requirements defined in the corresponding Quality Assessment (QA) Function Module, the captured slap and the set of segmented fingerprints and parameter data (e.g. quality values) SHALL be temporarily stored.

b. In case the quality requirements for one or more fingerprints of the slap are not met, the capture SHALL be repeated up to two times (i.e. the acquisition of a single slap consists of a maximum of three capture attempts). The counter SHALL be set to  $ i = i + 1 $ .

4. A uniqueness check SHALL be conducted for the captured slap image to detect the capture of wrong fingers, e.g. due to interchanged hands or multiple acquisition of the same hand or finger. Note, that it is RECOMMENDED to conduct the uniqueness check as early as possible after a fingerprint image is available.

a. In case

- the comparison of any fingerprint of the current slap with any previously accepted fingerprint of a previous slap or

- the comparison of any fingerprint of the current slap with another fingerprint of the current slap is successful, the uniqueness check SHALL raise an alert.

b. In case the comparisons of all fingerprints of the current slap with all fingerprints of previous slaps are not successful, the uniqueness check SHALL NOT show a warning.

5. Generally, a slap classifier SHALL be used for the captured slap image to detect the capture of the wrong slap. It SHALL be configurable to switch the classifier off or in evaluation mode (logging of the result without showing the result/error to the operator). Note, that the slap classifier is only required for 4 finger slaps. Other acquisitions currently do not require the corresponding FM.

a. If the result of the classification concludes that the acquired slap mismatches the expected slap, an error SHALL be reported.

b. If the result of the classification concludes that the acquired slap matches the expected slap, no error SHALL be reported.

If the quality check of the third capture attempt fails (counter i is set to 3), the best of the captured slaps SHALL be identified according to the corresponding QA Function Module and temporarily stored along with the corresponding information.

The process SHALL be supervised by an operator.

At the end of the process the operator decides on one of the three options:

1. Use the acquired slap.

2. Recapture the current slap. The counter SHALL be reset to i = 1.

3. Restart the total slap acquisition workflow.

The operator SHALL have the following veto options:

- Select none of the captured slaps despite sufficient quality.

- Select a slap of insufficient quality from the acquisition process.

At any point of the process the operator MAY decide to acquire any finger of the slap individually.

<!-- page: 13 -->

![Figure](images/image_000006_5a013018b0a0e95b.png)

# 3.2.2.1. PAP Task ACQ-FPP-SV-2: Capture Plain Fingerprint Supervised

▶Figure 3.5 depicts the basic supervised capture process for a plain fingerprint capture. A plain fingerprint capture can be part of more complex acquisition processes, e.g. a ten finger acquisition by the 4-1-4-1 capture process. The plain fingerprint capture is described in detail subsequently. The quality assessment is conducted according to the requirements of the applicable ▶FM Category Quality Assessment.

1. The counter variable for the number of attempts for capturing the current fingerprints SHALL be initialized as i = 1.

2. The fingerprint image SHALL be retrieved from hardware. While the image is retrieved from hardware, PAD SHALL be performed. Note: The operator SHALL have the option to manually conduct the capture of fingerprint(s).

3. The fingerprint SHALL be quality assessed and the captured fingerprint and parameter data (e.g. quality values) SHALL be temporarily stored.

4. In case the quality requirements for the fingerprint are not met, the capture SHALL be repeated up to two times (i.e. the acquisition of a finger consists of a maximum of three capture attempts). The counter SHALL be set to  $ i = i + 1 $ .

5. A uniqueness check SHALL be conducted for the captured fingerprint image to detect the capture of wrong fingers, e.g. due to interchanged hands or multiple acquisition of the same hand or finger. Note: It is RE-COMMENDED to conduct the uniqueness check as early as possible after a fingerprint image is available.

a. In case the comparison of the current fingerprint with any previously captured fingerprint is successful, the uniqueness check SHALL report an alert.

b. In case the comparison of the current fingerprint with any previously captured fingerprint is not successful, the uniqueness check SHALL NOT report an alert.

6. The acquired finger prints and the results of PAD, QA and uniqueness check SHALL be displayed to the operator.

If the quality check of the third capture attempt fails (counter i is set to 3), the best of the captured fingerprint images SHALL be identified according to the corresponding QA Function Module and temporarily stored along with the corresponding information.

The process SHALL be supervised by an operator.

At the end of the process the operator decides on one of the three options:

1. Use the acquired fingerprint.

2. Recapture the current fingerprint. The counter SHALL be reset to i = 1.

3. Restart the ▶Figure 3.5 acquisition workflow.

<!-- page: 14 -->

The operator SHALL have the following veto options:

- Select none of the captured fingerprints despite sufficient quality.

- Select a fingerprint of insufficient quality from the acquisition process.

![Figure](images/image_000007_2ac4e27a53c83aed.png)

# 3.3. PAP ACQ-FP4141-SV-1: Supervised Acquisition 4-1-4-1 for Enrolment

## 3.3.1. Process

▶Figure 3.6 depicts the acquisition process for 4-1-4-1 the enrolment scenarios. Note, that the ▶PAP Task ACQ-FPS-SV-1: Capture Slap Supervised is used here. The 4-1-4-1 sequence is described in detail subsequently:

1. capture right hand: index finger, middle finger, ring finger, little finger

2. capture right hand: thumb

3. capture left hand: index finger, middle finger, ring finger, little finger

4. capture left hand: thumb

Additional single finger captures are possible for the slaps. This variant is only RECOMMENDED, IF a slap capture does not yield to sufficient quality.

The process SHALL be supervised by an operator.

<!-- page: 15 -->

![Figure](images/image_000008_63b0df9c05d0daae.png)

## 3.3.1.1. Interface Requirements

If HLBS is used by the system, the "Service Definition Fingerprint Acquisition" of Part 2, Volume 2 of this Technical Guideline SHALL be implemented.

## 3.3.2. PAP Task ACQ-FPS-SV-1: Capture Slap Supervised

Figure 3.4 depicts the basic process for a plain supervised slap capture. A plain slap capture can be part of more complex acquisition processes, e.g. a ten finger acquisition by the 4-1-4-1 capture sequence. The plain slap capture is subsequently described in detail. The quality assessment is conducted according to the requirements of the applicable ▶FM Category Quality Assessment. Note, that the ▶PAP Task ACQ-FPP-SV-2: Capture Plain Fingerprint Supervised is used here.

If the biometric subject is physically not capable to place all fingers of the slap on the capture hardware at the same time to achieve a slap image of good quality, the operator can decide to capture each finger of the slap in single finger capture mode. This SHALL be possible during the entire process. Hereby, single finger capture mode refers to the ▶PAP Task ACQ-FPP-SV-2: Capture Plain Fingerprint Supervised as described below.

<!-- page: 16 -->

1. The counter variable for the number of attempts for capturing the current slap SHALL be initialized as i = 1.

2. The slap image SHALL be retrieved from hardware. While the image is retrieved from hardware, PAD SHALL be performed. Note: The operator SHALL have the option to manually conduct the capture of slap(s).

3. The fingerprints SHALL be segmented and each SHALL be quality assessed.

a. In case the quality of the fingerprints meets the quality requirements defined in the corresponding QA Function Module, the captured slap and the set of segmented fingerprints and parameter data (e.g. quality values) SHALL be temporarily stored.

b. In case the quality requirements for one or more fingerprints of the slap are not met, the capture SHALL be repeated up to two times (i.e. the acquisition of a single slap consists of a maximum of three capture attempts). The counter SHALL be set to  $ i = i + 1 $ .

4. A uniqueness check SHALL be conducted for the captured slap image to detect the capture of wrong fingers, e.g. due to interchanged hands or multiple acquisition of the same hand or finger. Note, that it is RECOMMENDED to conduct the uniqueness check as early as possible after a fingerprint image is available.

a. In case

- the comparison of any fingerprint of the current slap with any previously accepted fingerprint of a previous slap or

- the comparison of any fingerprint of the current slap with another fingerprint of the current slap is successful, the uniqueness check SHALL raise an alert.

b. In case the comparisons of all fingerprints of the current slap with all fingerprints of previous slaps are not successful, the uniqueness check SHALL NOT show a warning.

5. Generally, a slap classifier SHALL be used for the captured slap image to detect the capture of the wrong slap. It SHALL be configurable to switch the classifier off or in evaluation mode (logging of the result without showing the result/error to the operator). Note, that the slap classifier is only required for 4 finger slaps. Other acquisitions currently do not require the corresponding FM.

a. If the result of the classification concludes that the acquired slap mismatches the expected slap, an error SHALL be reported.

b. If the result of the classification concludes that the acquired slap matches the expected slap, no error SHALL be reported.

If the quality check of the third capture attempt fails (counter i is set to 3), the best of the captured slaps SHALL be identified according to the corresponding QA Function Module and temporarily stored along with the corresponding information.

The process SHALL be supervised by an operator.

At the end of the process the operator decides on one of the three options:

1. Use the acquired slap.

2. Recapture the current slap. The counter SHALL be reset to i = 1.

3. Restart the total slap acquisition workflow.

The operator SHALL have the following veto options:

- Select none of the captured slaps despite sufficient quality.

- Select a slap of insufficient quality from the acquisition process.

At any point of the process the operator MAY decide to acquire any finger of the slap individually.

<!-- page: 17 -->

![Figure](images/image_000009_5a013018b0a0e95b.png)

# 3.3.2.1. PAP Task ACQ-FPP-SV-2: Capture Plain Fingerprint Supervised

▶Figure 3.5 depicts the basic supervised capture process for a plain fingerprint capture. A plain fingerprint capture can be part of more complex acquisition processes, e.g. a ten finger acquisition by the 4-1-4-1 capture process. The plain fingerprint capture is described in detail subsequently. The quality assessment is conducted according to the requirements of the applicable ▶FM Category Quality Assessment.

1. The counter variable for the number of attempts for capturing the current fingerprints SHALL be initialized as i = 1.

2. The fingerprint image SHALL be retrieved from hardware. While the image is retrieved from hardware, PAD SHALL be performed. Note: The operator SHALL have the option to manually conduct the capture of fingerprint(s).

3. The fingerprint SHALL be quality assessed and the captured fingerprint and parameter data (e.g. quality values) SHALL be temporarily stored.

4. In case the quality requirements for the fingerprint are not met, the capture SHALL be repeated up to two times (i.e. the acquisition of a finger consists of a maximum of three capture attempts). The counter SHALL be set to  $ i = i + 1 $ .

5. A uniqueness check SHALL be conducted for the captured fingerprint image to detect the capture of wrong fingers, e.g. due to interchanged hands or multiple acquisition of the same hand or finger. Note: It is RE-COMMENDED to conduct the uniqueness check as early as possible after a fingerprint image is available.

a. In case the comparison of the current fingerprint with any previously captured fingerprint is successful, the uniqueness check SHALL report an alert.

b. In case the comparison of the current fingerprint with any previously captured fingerprint is not successful, the uniqueness check SHALL NOT report an alert.

6. The acquired finger prints and the results of PAD, QA and uniqueness check SHALL be displayed to the operator.

If the quality check of the third capture attempt fails (counter i is set to 3), the best of the captured fingerprint images SHALL be identified according to the corresponding QA Function Module and temporarily stored along with the corresponding information.

The process SHALL be supervised by an operator.

At the end of the process the operator decides on one of the three options:

1. Use the acquired fingerprint.

2. Recapture the current fingerprint. The counter SHALL be reset to i = 1.

3. Restart the ▶Figure 3.5 acquisition workflow.

<!-- page: 18 -->

The operator SHALL have the following veto options:

- Select none of the captured fingerprints despite sufficient quality.

- Select a fingerprint of insufficient quality from the acquisition process.

![Figure](images/image_000010_066c812ca1f3904c.png)

# 3.4. PAP ACQ-FPS-SV-1: Supervised Acquisition Single Slap

## 3.4.1. Process

▶ Figure 3.9 depicts the supervised acquisition process of a slap.

At first the operator flags the missing fingers of the hand of the biometric subject. (Alternative: The operator flags the missing fingers of both hands of the biometric subject.)

The biometric subject SHALL be guided to place the hand correctly on the scanner and the slap SHALL be captured. Note, that the ▶Section 3.2.2 is used here.

If already slaps of both hands were acquired, the process SHALL end here. Otherwise the operator SHALL decide if he likes to capture the slap of the other hand, too.

The process SHALL be supervised by an operator.

![Figure 3.8. Partial Application Process Task "Capture Plain Fingerprint Supervised"](images/image_000011_0859c45376d8112d.png)

*Figure 3.8. Partial Application Process Task "Capture Plain Fingerprint Supervised"*

### 3.4.1.1. Interface Requirements

If HLBS is used by the system, the "Service Definition Fingerprint Acquisition" of Part 2, Volume 2 of this Technical Guideline SHALL be implemented.

## 3.4.2. PAP Task ACQ-FPS-SV-1: Capture Slap Supervised

▶ Figure 3.4 depicts the basic process for a plain supervised slap capture. A plain slap capture can be part of more complex acquisition processes, e.g. a ten finger acquisition by the 4-1-4-1 capture sequence. The plain

<!-- page: 19 -->

slap capture is subsequently described in detail. The quality assessment is conducted according to the requirements of the applicable ▶FM Category Quality Assessment. Note, that the ▶PAP Task ACQ-FPP-SV-2: Capture Plain Fingerprint Supervised is used here.

If the biometric subject is physically not capable to place all fingers of the slap on the capture hardware at the same time to achieve a slap image of good quality, the operator can decide to capture each finger of the slap in single finger capture mode. This SHALL be possible during the entire process. Hereby, single finger capture mode refers to the ▶PAP Task ACQ-FPP-SV-2: Capture Plain Fingerprint Supervised as described below.

1. The counter variable for the number of attempts for capturing the current slap SHALL be initialized as i = 1.

2. The slap image SHALL be retrieved from hardware. While the image is retrieved from hardware, PAD SHALL be performed. Note: The operator SHALL have the option to manually conduct the capture of slap(s).

3. The fingerprints SHALL be segmented and each SHALL be quality assessed.

a. In case the quality of the fingerprints meets the quality requirements defined in the corresponding QA Function Module, the captured slap and the set of segmented fingerprints and parameter data (e.g. quality values) SHALL be temporarily stored.

b. In case the quality requirements for one or more fingerprints of the slap are not met, the capture SHALL be repeated up to two times (i.e. the acquisition of a single slap consists of a maximum of three capture attempts). The counter SHALL be set to  $ i = i + 1 $ .

4. A uniqueness check SHALL be conducted for the captured slap image to detect the capture of wrong fingers, e.g. due to interchanged hands or multiple acquisition of the same hand or finger. Note, that it is RECOMMENDED to conduct the uniqueness check as early as possible after a fingerprint image is available.

a. In case

- the comparison of any fingerprint of the current slap with any previously accepted fingerprint of a previous slap or

- the comparison of any fingerprint of the current slap with another fingerprint of the current slap is successful, the uniqueness check SHALL raise an alert.

b. In case the comparisons of all fingerprints of the current slap with all fingerprints of previous slaps are not successful, the uniqueness check SHALL NOT show a warning.

5. Generally, a slap classifier SHALL be used for the captured slap image to detect the capture of the wrong slap. It SHALL be configurable to switch the classifier off or in evaluation mode (logging of the result without showing the result/error to the operator). Note, that the slap classifier is only required for 4 finger slaps. Other acquisitions currently do not require the corresponding FM.

a. If the result of the classification concludes that the acquired slap mismatches the expected slap, an error SHALL be reported.

b. If the result of the classification concludes that the acquired slap matches the expected slap, no error SHALL be reported.

If the quality check of the third capture attempt fails (counter i is set to 3), the best of the captured slaps SHALL be identified according to the corresponding QA Function Module and temporarily stored along with the corresponding information.

The process SHALL be supervised by an operator.

At the end of the process the operator decides on one of the three options:

1. Use the acquired slap.

2. Recapture the current slap. The counter SHALL be reset to i = 1.

<!-- page: 20 -->

3. Restart the total slap acquisition workflow.

The operator SHALL have the following veto options:

- Select none of the captured slaps despite sufficient quality.

- Select a slap of insufficient quality from the acquisition process.

At any point of the process the operator MAY decide to acquire any finger of the slap individually.

![Figure](images/image_000012_6b0baac16c30e7bb.png)

## 3.4.2.1. PAP Task ACQ-FPP-SV-2: Capture Plain Fingerprint Supervised

▶ Figure 3.5 depicts the basic supervised capture process for a plain fingerprint capture. A plain fingerprint capture can be part of more complex acquisition processes, e.g. a ten finger acquisition by the 4-1-4-1 capture process. The plain fingerprint capture is described in detail subsequently. The quality assessment is conducted according to the requirements of the applicable ▶ FM Category Quality Assessment.

1. The counter variable for the number of attempts for capturing the current fingerprints SHALL be initialized as i = 1.

2. The fingerprint image SHALL be retrieved from hardware. While the image is retrieved from hardware, PAD SHALL be performed. Note: The operator SHALL have the option to manually conduct the capture of fingerprint(s).

3. The fingerprint SHALL be quality assessed and the captured fingerprint and parameter data (e.g. quality values) SHALL be temporarily stored.

4. In case the quality requirements for the fingerprint are not met, the capture SHALL be repeated up to two times (i.e. the acquisition of a finger consists of a maximum of three capture attempts). The counter SHALL be set to  $ i = i + 1 $ .

5. A uniqueness check SHALL be conducted for the captured fingerprint image to detect the capture of wrong fingers, e.g. due to interchanged hands or multiple acquisition of the same hand or finger. Note: It is RE-COMMENDED to conduct the uniqueness check as early as possible after a fingerprint image is available.

a. In case the comparison of the current fingerprint with any previously captured fingerprint is successful, the uniqueness check SHALL report an alert.

b. In case the comparison of the current fingerprint with any previously captured fingerprint is not successful, the uniqueness check SHALL NOT report an alert.

6. The acquired finger prints and the results of PAD, QA and uniqueness check SHALL be displayed to the operator.

If the quality check of the third capture attempt fails (counter i is set to 3), the best of the captured fingerprint images SHALL be identified according to the corresponding QA Function Module and temporarily stored along with the corresponding information.

<!-- page: 21 -->

The process SHALL be supervised by an operator.

At the end of the process the operator decides on one of the three options:

1. Use the acquired fingerprint.

2. Recapture the current fingerprint. The counter SHALL be reset to i = 1.

3. Restart the ▶Figure 3.5 acquisition workflow.

The operator SHALL have the following veto options:

- Select none of the captured fingerprints despite sufficient quality.

- Select a fingerprint of insufficient quality from the acquisition process.

![Figure](images/image_000013_e64771cb4dfa15b7.png)

<!-- page: 22 -->

# 4. Function Modules

This chapter lists all Function Modules for the defined Application Profiles.

## 4.1. FM Category Acquisition Hardware

Devices that are used for digitising physical, representable biometric characteristics are called Acquisition Hardware (AH). Digital cameras to capture images of the face, fingerprint sensors, or signature tablets can be named as examples.

### 4.1.1. FM AH-FI-DC

This Function Module describes the requirements for facial image cameras and physical setups that are used to obtain facial images.

#### 4.1.1.1. Requirements

- The minimum physical resolution of the camera SHALL allow a cropping of an image to 1200 x 1600 pixels without any upscaling. Note, this requirement is OPTIONAL for scenarios where only a facial verification is performed.

- Adequate image quality to meet the requirements of [BIB_ISO_FACE] SHALL be provided.

- The physical and environmental conditions for capturing facial images, such as the positioning of the camera, proper lighting of the face and a uniform background as described in [BIB_ISO_FACE] SHALL be complied with.

- The camera system SHALL be able to capture images in colour (24 bit RGB). Note, this requirement is OPTIONAL for scenarios where only a facial verification is performed.

### 4.1.2. FM AH-FP-OPT

This Function Module describes the requirements for optical high quality fingerprint scanners (single finger and multi finger).

#### 4.1.2.1. Requirements

- For the acquisition of the fingerprints, optical sensors using the principal of frustrated total reflection or direct contact (the imaging system is the sensor surface, typically separated by a transparent protection layer) according to the certification requirements of [BIB_ISO_FINGER] (especially this means a resolution of 500 ppi or 1000 ppi) SHALL be used exclusively.

- For the acquisition of the fingerprints, only devices are permitted which meet the following requirements (in analogy to [BIB_EBTS/F]). Notwithstanding, a capturing area of at minimum 16 mm width and 20 mm height is REQUIRED (deviating from table F 1 in [BIB_EBTS/F]) for single finger scanners.

##### 4.1.2.1.1. Grey Scale Linearity

When measuring a stepped series of uniform target reflectance patches ("step tablet") that substantially covers the scanner's grey range, the average value of each patch SHALL be within 7.65 grey levels of a linear, least squares regression line fitted between target reflectance patch values (independent variable) and scanner output grey levels of 8 bit resolution (dependent variable).

<!-- page: 23 -->

# 4.1.2.1.2. Resolution and Geometrical Accuracy

Resolution: The scanner's final output fingerprint image SHALL have a resolution, in both sensor detector row and column directions, in the range:  $ (R - 0.01R) $  to  $ (R + 0.01R) $ . The magnitude of R is either 500 ppi or 1000 ppi; a scanner MAY be certified at either one or both of these resolution levels. The scanner's true optical resolution SHALL be greater than or equal to R.

Across-Bar geometric accuracy: When scanning a 1.0 cy/mm, multiple parallel bar target, in both vertical bar and horizontal bar orientations, the absolute value of the difference (D) between the actual distance across parallel target bars (X), and the corresponding distance measured in the image (Y) SHALL NOT exceed the following values for at least 99 % of the tested cases in each print block measurement area and in each of the two directions:

• for 500 ppi scanners:

$$
D \leq 0. 0 0 0 7, \text {for} 0. 0 0 <   X \leq 0. 0 7 \text {and}
$$

$$
D \leq 0. 0 1 X, \text {for} 0. 0 7 \leq X \leq 1. 5 0
$$

• for 1000 ppi scanners:

$$
D \leq 0. 0 0 0 5, \text {for} 0. 0 0 <   X \leq 0. 0 7 \text {and}
$$

$$
D \leq 0. 0 0 7 1 X, \text {for} 0. 0 7 \leq X \leq 1. 5 0
$$

where  $ D = |Y - X| $ , X = actual target distance, Y = measured image distance (D, X, Y are in inches).

Along-Bar geometric accuracy: When scanning a 1.0 cy/mm, multiple parallel bar target, in both vertical bar and horizontal bar orientations, the maximum difference in the horizontal or vertical direction, respectively, between the locations of any two points within a 1.5 inch segment of a given bar image, SHALL be less than 0.016 inches for at least 99 % of the tested cases in each print block measurement area and in each of the two orthogonal directions.

## 4.1.2.1.3. Contrast Transfer Function

The spatial frequency response SHALL be measured using a binary grid target (Ronchi-Grating), denoted as contrast transfer function (CTF) measurement. When measuring the bar CTF, it SHALL meet or exceed the minimum modulation values defined by equation ▶Equation 4.1 or equation ▶Equation 4.2, in both the detector's row and detector's column directions, and over any region of the scanner's field of view. CTF values computed from equations ▶Equation 4.1 and ▶Equation 4.2 for nominal test frequencies are given in the following table. None of the CTF modulation values measured at specification spatial frequencies SHALL exceed 1.05. The output bar target image SHALL NOT exhibit any significant amount of aliasing. It is NOT REQUIRED that the bar target contains the exact frequencies listed in ▶Table 4.1, however, the target does need to cover the listed frequency range and contain bar patterns close to each of the listed frequencies.

The following equations are used to obtain the minimum acceptable CTF modulation values when using bar targets that contain frequencies not listed in ▶Table 4.1:

- 500 ppi scanner, for $ f = 1.0 $ to $ 10.0 \, \text{cy/mm} $:

$$
C T F = 3. 0 4 1 0 5 \cdot 1 0 ^ {- 4} \cdot f ^ {2} - 7. 9 9 0 9 5 \cdot 1 0 ^ {- 2} \cdot f + 1. 0 2 7 7 4 \tag {4.1}
$$

• 1000 ppi scanner, for f = 1.0 to 20.0 cy/mm:

$$
C T F = - 1. 8 5 4 8 7 \cdot 1 0 ^ {- 5} \cdot f ^ {3} + 1. 4 1 6 6 6 \cdot 1 0 ^ {- 3} \cdot f ^ {2} - 5. 7 3 7 0 1 \cdot 1 0 ^ {- 2} \cdot f + 1. 0 1 3 4 1 \tag {4.2}
$$

For a given bar target, the specification frequencies include all of the bar frequencies which that target has in the range 1 to 10 cy/mm (500 ppi scanner) or 1 to 20 cy/mm (1000 ppi scanner).

<table><tr><td>Frequency [cy/mm]</td><td>Minimum Modulation for 500 ppi scanners</td><td>Minimum Modulation for 1000 ppi scanners</td><td>Maximum Modulation</td></tr><tr><td>1.0</td><td>0.948</td><td>0.957</td><td>1.05</td></tr></table>

<!-- page: 24 -->

<table><tr><td>Frequency [cy/mm]</td><td>Minimum Modulation for 500 ppi scanners</td><td>Minimum Modulation for 1000 ppi scanners</td><td>Maximum Modulation</td></tr><tr><td>2.0</td><td>0.869</td><td>0.904</td><td>1.05</td></tr><tr><td>3.0</td><td>0.791</td><td>0.854</td><td>1.05</td></tr><tr><td>4.0</td><td>0.713</td><td>0.805</td><td>1.05</td></tr><tr><td>5.0</td><td>0.636</td><td>0.760</td><td>1.05</td></tr><tr><td>6.0</td><td>0.559</td><td>0.716</td><td>1.05</td></tr><tr><td>7.0</td><td>0.483</td><td>0.675</td><td>1.05</td></tr><tr><td>8.0</td><td>0.408</td><td>0.636</td><td>1.05</td></tr><tr><td>9.0</td><td>0.333</td><td>0.598</td><td>1.05</td></tr><tr><td>10.0</td><td>0.259</td><td>0.563</td><td>1.05</td></tr><tr><td>12.0</td><td>---</td><td>0.497</td><td>1.05</td></tr><tr><td>14.0</td><td>---</td><td>0.437</td><td>1.05</td></tr><tr><td>16.0</td><td>---</td><td>0.382</td><td>1.05</td></tr><tr><td>18.0</td><td>---</td><td>0.332</td><td>1.05</td></tr><tr><td>20.0</td><td>---</td><td>0.284</td><td>1.05</td></tr></table>

Table 4.1 Minimum and Maximum Modulation

# 4.1.2.1.4. Signal-to-Noise Ratio and the Grey-Level Uniformity

The white signal-to-noise ratio (SNR) and black SNR SHALL each be greater than or equal to 125.0, in at least 97 % of respective cases, within each measurement area.

The grey level uniformity is defined for the three following cases:

- Adjacent row, column uniformity: At least 99 % of the average grey levels between every two adjacent quarter-inch long rows and 99 % between every two adjacent quarter-inch long columns, within each imaged area, SHALL NOT differ by more than 1.0 grey levels when scanning a uniform low reflectance target, and SHALL NOT differ by more than 2.0 grey levels when scanning a uniform high reflectance target.

- Pixel to pixel uniformity: For at least 99.9 % of all pixels within every independent 0.25 inch by 0.25 inch area located within each imaged area, individual pixel's grey level SHALL NOT vary from the average by more than 22.0 grey levels, when scanning a uniform high reflectance target, and SHALL NOT vary from the average by more than 8.0 grey levels, when scanning a uniform low reflectance target.

- Small area uniformity: For every two independent 0.25 inch by 0.25 inch areas located within each imaged area, the average grey levels of the two areas SHALL NOT differ by more than 12.0 grey levels when scanning a uniform high reflectance target, and SHALL NOT differ by more than 3.0 grey levels when scanning a uniform low reflectance target.

# 4.1.2.1.5. Grey Scale Range of Fingerprint Images

A fingerprint scanner operating at 500 ppi or 1000 ppi, SHALL perform the following sets of live scans:

- For a standard roll and plain finger live scanner: capture a complete set of fingerprints from each of 10 subjects; i.e. 10 rolls (all 5 fingers from each hand), 2 plain thumb impressions, and 2 plain 4-finger impressions.

- For a palm scanner component of a live scan system: capture left and right palms from each of 10 subjects.

- For an identification flat live scanner: capture left and right 4-finger plain impressions and dual thumb plain impressions from each of 10 subjects.

<!-- page: 25 -->

Within the histogram of each image all grey values with at least 5 Pixels in this image are counted. The histogram SHALL show no break and no other artefact. At least 80 % of the captured individual fingerprint images SHALL have a grey scale dynamic range of at least 200 grey levels, and at least 99% SHALL have a dynamic range of at least 128 grey levels.

## 4.2. FM Category Acquisition Software

The Function Module category Acquisition Software (AS) contains all functionality regarding image processing for biometric purposes. Therefore, these Function Modules usually contains device driver software for the acquisition hardware or, in general, software that is very close to the physical hardware such as firmware. Furthermore, colour management and image enhancement mechanisms are part of this software layer.

### 4.2.1. FM AS-FI-DC

This Function Module describes the requirements and interfaces for acquisition software used for facial image cameras in order to obtain digitised images.

#### 4.2.1.1. Requirements

- In regard to the application scenario an adequate resolution of the camera SHALL be chosen to acquire a facial image of at least 1200 x 1600 pixels with an inter eye distance of at least 120 pixels.

- The images SHALL be captured and stored in colour (24 bit RGB). Note, this requirement is OPTIONAL for scenarios where only a facial verification is performed.

- In normal mode of operation, no compression artefacts SHALL be detectable in the image.

#### 4.2.1.2. Recommendations

- The image data SHOULD be provided without any compression or with lossless compression. If the acquisition device does not support a lossless mode, the image MAY alternatively be provided with the minimal level of compression possible.

- Acquisition software that supports calibration procedures for the respective digital camera SHOULD be used (in particular colour management).

### 4.2.2. FM AS-FP-MF

This Function Module describes the requirements and interfaces for acquisition software for multi finger scanners.

#### 4.2.2.1. Requirements

- The image provided by acquisition software SHALL meet the criteria of fingerprints as described in [BIB_ISO_FINGER]. The requirements according to the certification requirements of [BIB_ISO_FINGER] SHALL be met.

- For the acquisition process, a pre-qualification of the fingerprints to prefer high quality SHALL be used. The activation of the acquisition SHALL occur automatically. The capture SHOULD prefer the highest quality image of a sequence.

- This functionality MAY be part of the hardware firmware and MAY NOT be available as separate software component.

- The thresholds of the pre-qualification for performing a capture SHALL be documented by the vendor.

- If the acquisition software allows multiple thresholds for pre-qualification, it SHALL be configurable by the system administrator.

- In case further requirements demand for an export of the uncompressed fingerprint image data BMP SHALL be used as image format.

<!-- page: 26 -->

# 4.2.2.2. Recommendations

In order to prevent unwanted duplicate acquisitions of the same fingers or slaps, the software SHOULD start the acquisition process not before the fingers from a previous acquisition have been removed from the sensor surface.

# 4.2.3. FM AS-FP-SLP

This Function Module describes the requirements and interfaces for acquisition software for four finger slap scanners running in slap acquisition mode.

## 4.2.3.1. Requirements

- It SHALL be classified by software whether the left or right hand slap has been acquired. Thumb slap classification is NOT REQUIRED. This MAY be achieved by using the acquired fingerprint images or with the help of further sensors or images (e.g. surveillance) if available.

- The classification SHALL have a performance of at least 99% i.e. 99% of all left hand slaps SHALL be correctly classified as left hand slaps and 99% of all right hand slaps SHALL be correctly classified as right hand slaps.

- In case the classification can return more than two possible results, e.g. "left", "right", or "unknown", a classification threshold SHALL be configurable.

- It SHALL be configurable to switch the classification off or to only use the classification result information for evaluation purposes.

# 4.3. FM Category Biometric Image Processing

The Function Module Biometric Image Processing (BIP) provides the extraction of all relevant biometric information from the data which is provided by the acquisition hardware or the acquisition software layer. Thus, a proprietary data block is transformed to a digital image of a biometric characteristic. In general, specific image processing for biometric characteristics is addressed here.

## 4.3.1. FM BIP-FI-APP

This Function Module describes requirements and interfaces for biometric image processing with respect to the output of (integrated) camera systems to obtain a facial image that fulfils the requirements.

### 4.3.1.1. Requirements

- The colour depth SHALL be 24 bit RGB. Note, this requirement is OPTIONAL for scenarios where only a facial verification is performed.

- The face SHALL be fully visible in the foreground of the provided image.

- The minimum distance between both eyes for capture positions of the biometric subject in the preferred area of the camera range SHALL be 120 pixels.

- The face SHALL be cropped and de-rotated from the overall scene in the captured image. Post processing of the image orientation in regard to pitch and jaw (see [BIB_ISO_FACE]) SHALL NOT be done.

- The size of the face within the image SHALL be according to the geometric requirements of [BIB_ISO_FACE] and QA category of this TR.

## 4.3.2. FM BIP-FP-APP

This Function Module describes requirements and interfaces for the biometric image processing to provide up to four single finger images for the subsequent reference storage or biometric comparison.

<!-- page: 27 -->

# 4.3.2.1. Requirements

- The resolution of the fingerprint image has to be 500 ppi corresponding to the certification requirements of [BIB_ISO_FINGER] and, therefore, MAY differ from the scan resolution.

- Depending on the call, as many individual fingerprints as requested SHALL be extracted from the input image and provided as single fingerprints.

Note: Segmentation for single finger scanners is OPTIONAL.

For this segmentation process, the following requirements SHALL be fulfilled:

- ability to accept fingerprints which are rotated in the same direction up to 45 degrees

- in the same direction rotated fingerprints have to be corrected to be vertical

• segment the first part over the finger (fingertip)

• segmentation has to occur on uncompressed data

- Fingerprint images SHALL NOT be upscaled. If the targeted system or database requires fingerprint images of higher size than captured the fingerprint image SHALL be evenly surrounded with white pixels to reach the desired size.

# 4.4. FM Category Quality Assessment

The Function Module Quality Assessment contains all kinds of mechanisms and procedures to check the quality of the biometric data or to select the best quality data out of multiple instances.

## 4.4.1. FM QA-FI-GENERIC

This Function Module describes requirements and interfaces for software that is used for quality assessment of digital images to ensure compliance with [BIB_ISO_FACE].

### 4.4.1.1. Requirements

#### 4.4.1.1.1. General Requirements

The QA module is used for the software-based automatic check of the conformance of the picture to [BIB_ISO_FACE] after the digitisation. Thereby, the geometric properties of the picture as well as the digital parameters of the image are analysed and rated.

The standard which is relevant for the quality of facial images [BIB_ISO_FACE] hierarchically describes requirements for the facial images. In the following, full frontal images are expected.

The QA module SHALL analyse and evaluate all of the quality criteria listed in ▶Table 4.2. For the criteria marked with "M", the quality values SHALL be provided while quality values for the criteria marked with "O" MAY be provided in the defined format according to the respective criteria.

A criterion is fulfilled if its calculated value is in the given threshold boundaries.

Based on the results of all provided quality criteria the QA module SHALL reject or approve the picture. The total result is true if every single quality criteria is fulfilled.

The QA module SHALL provide an interface for conformance testing where a single image (JPEG or JPEG2000 encoded) can be processed and the calculated values and configuration data are returned. The image type to process depends on the image type requirements of the application profile to implement.

The QA module SHOULD operate on cropped images retrieved from the image processing according to ▶ FM Category Biometric Image Processing.

<!-- page: 28 -->

<table><tr><td>ID</td><td>Criterion</td><td>ISO-Ref., compare [BIB_ISO_FACE]</td><td>Mandatory / Optional</td><td>Unit/Range</td></tr><tr><td colspan="5">Pose of the head</td></tr><tr><td>1.1</td><td>Yaw, neck axis</td><td>7.2.2</td><td>O</td><td>Degrees</td></tr><tr><td>1.2</td><td>Pitch, ear axis</td><td>7.2.2</td><td>O</td><td>Degrees</td></tr><tr><td>1.3</td><td>Roll, nose axis</td><td>7.2.2</td><td>M</td><td>Degrees</td></tr><tr><td colspan="5">Facial expression</td></tr><tr><td>2.1</td><td>Neutral expression</td><td>7.2.3</td><td>O</td><td>Arbitrary units</td></tr><tr><td>2.2</td><td>Mouth closed</td><td>7.2.3</td><td>M</td><td>Arbitrary units</td></tr><tr><td>2.3</td><td>No raised eyebrows</td><td>7.2.3</td><td>O</td><td>Arbitrary units</td></tr><tr><td colspan="5">Eyes</td></tr><tr><td>3.1</td><td>Eyes open</td><td>7.2.3</td><td>O</td><td>Arbitrary units</td></tr><tr><td>3.2</td><td>No occlusion (glasses, hair, eye patch)</td><td>7.2.11 7.2.12</td><td>O</td><td>Arbitrary units</td></tr><tr><td>3.3</td><td>Eyes looking to the camera</td><td>7.2.3</td><td>O</td><td>Arbitrary units</td></tr><tr><td colspan="5">Background</td></tr><tr><td>4.1</td><td>Uniformity (plainness, no textures, colour)</td><td>7.2.6 A.2.4.3</td><td>O</td><td>Arbitrary units</td></tr><tr><td>4.2</td><td>No shadows</td><td>7.2.6 A.2.4.2</td><td>O</td><td>Arbitrary units</td></tr><tr><td>4.3</td><td>No further people / objects</td><td>7.2.4 A2.3</td><td>O</td><td>Arbitrary units</td></tr><tr><td colspan="5">Geometry</td></tr><tr><td>5.1</td><td>Image height</td><td>8.3.5 A.3.1.1 A.3.2.1</td><td>M</td><td>In pixel</td></tr><tr><td>5.2</td><td>Image width</td><td>8.3.4 A.3.1.1 A.3.2.1</td><td>M</td><td>In pixel</td></tr><tr><td>5.3</td><td>Ratio: Head width / image width</td><td>8.3.4</td><td>M</td><td>As ratio between 0 and 1</td></tr><tr><td>5.4</td><td>Ratio: Head height / image height</td><td>8.3.5</td><td>M</td><td>As ratio between 0 and 1</td></tr><tr><td>5.5</td><td>Vertical position of the face</td><td>8.3.3</td><td>M</td><td>As ratio between 0 and 1</td></tr><tr><td>5.6</td><td>Horizontally centred face</td><td>8.3.2</td><td>M</td><td>As ratio between 0 and 1</td></tr><tr><td>5.7</td><td>Eye distance</td><td>8.4.1 A3.1.1</td><td>M</td><td>In pixel</td></tr><tr><td colspan="5">Subject lighting</td></tr><tr><td>6.1</td><td>Equally distributed lighting</td><td>7.2.7</td><td>O</td><td>Arbitrary units</td></tr><tr><td>6.2</td><td>No shadows over the face nor in the eye-sockets</td><td>7.2.8 7.2.9</td><td>O</td><td>Arbitrary units</td></tr><tr><td>6.3</td><td>No hot spots on skin</td><td>7.2.10</td><td>O</td><td>Arbitrary units</td></tr><tr><td>6.4</td><td>No effects on glasses</td><td>7.2.11</td><td>O</td><td>Arbitrary units</td></tr><tr><td colspan="5">Photographic requirements</td></tr><tr><td>7.1</td><td>Proper exposure</td><td>7.3.2</td><td>M</td><td>Arbitrary units</td></tr></table>

<!-- page: 29 -->

<table><tr><td>ID</td><td>Criterion</td><td>ISO-Ref., compare [BIB_ISO_FACE]</td><td>Mandatory / Optional</td><td>Unit/Range</td></tr><tr><td>7.2</td><td>Focus and depth of field</td><td>7.3.3</td><td>M</td><td>Arbitrary units</td></tr><tr><td>7.3</td><td>No unnatural colours</td><td>7.3.4</td><td>O</td><td>Arbitrary units</td></tr><tr><td>7.4</td><td>No red eyes</td><td>7.3.4</td><td>O</td><td>Arbitrary units</td></tr><tr><td>7.5</td><td>Colour space</td><td>7.4.2.3</td><td>M</td><td>According to [BIB_ISO_FACE] using Decimal notation (e.g. &quot;1&quot; for RGB-24bit, &quot;2&quot; for YUV422 or &quot;3&quot; for 8bit-grey scale and &quot;0&quot; for unknown or errors)</td></tr><tr><td>7.6</td><td>Grey scale density and colour saturation</td><td>7.4.2.1 7.4.2.2</td><td>M</td><td>Counted numbers of intensity values existing within the image</td></tr></table>

Table 4.2 Mapping of Relevant Quality Criteria

# 4.4.1.1.2. Requirements Identification of the Best Capture

When multiple captures of facial images and their corresponding set of quality metrics are passed, the best capture of the captures SHALL be identified as described in the following:

1. If exactly one facial image conforms to more mandatory criteria than all other images, this image is chosen.

2. If more than one image is conform to most mandatory criteria than all other images, the most recent image among the facial images fulfilling the most criteria SHALL be chosen. If no timestamp is available, a random selection SHALL be applied among the facial images fulfilling the most criteria.

# 4.4.2. FM QA-FI-IMA

This Function Module describes requirements and interfaces for software that is used for quality assessment of digital images within the context of immigration authorities to ensure compliance with [BIB_ISO_FACE].

## 4.4.2.1. Requirements

The threshold requirements of ▶Table 4.3 SHALL be in place within the context of immigration authorities. These thresholds relate to the generic quality criteria of ▶FM QA-FI-GENERIC.

<table><tr><td>ID</td><td>Criterion</td><td>Minimum</td><td>Maximum</td><td>Unit/Range</td></tr><tr><td colspan="5">Image ratio 4:3 (Image height / image width)</td></tr><tr><td>1.1</td><td>Yaw, neck axis</td><td>-5</td><td>5</td><td>Degrees</td></tr><tr><td>1.2</td><td>Pitch, ear axis</td><td>-5</td><td>5</td><td>Degrees</td></tr><tr><td>1.3</td><td>Roll, nose axis</td><td>-8</td><td>8</td><td>Degrees</td></tr><tr><td>5.1</td><td>Image height</td><td>800</td><td>1600</td><td>In pixel</td></tr><tr><td>5.2</td><td>Image width</td><td>600</td><td>1200</td><td>In pixel</td></tr><tr><td>5.3</td><td>Ratio: Head width / image width</td><td>0,5</td><td>0,75</td><td>As ratio between 0 and 1</td></tr><tr><td>5.4</td><td>Ratio: Head height / image height</td><td>0,6</td><td>0,9</td><td>As ratio between 0 and 1</td></tr><tr><td>5.5</td><td>Vertical position of the face</td><td>0,3</td><td>0,5</td><td>As ratio between 0 and 1</td></tr><tr><td>5.6</td><td>Horizontally centred face</td><td>0,45</td><td>0,55</td><td>As ratio between 0 and 1</td></tr><tr><td>5.7</td><td>Eye distance</td><td>120</td><td>-</td><td>In pixel</td></tr></table>

Table 4.3 Quality Threshold Requirements for Facial Images for Immigration Authorities

<!-- page: 30 -->

# 4.4.3. FM QA-FP-APP

This Function Module describes requirements for the quality assessment of plain or rolled fingerprints including quality assessment of single fingerprint, respectively slap and selection of the best quality image out of multiple instances.

## 4.4.3.1. Requirements

### 4.4.3.1.1. Quality Algorithm

As quality algorithm, the latest version of NIST Fingerprint Image Quality 2 (NFIQ2) [BIB_NFIQ2] SHALL be used, and therefore, images with 1000 ppi SHALL be resampled to 500 ppi before application of NFIQ2. Note, that the resampled image SHALL be used for NFIQ2 only. As resulting quality value, the output value of NFIQ2 in the integer range of [0,100] SHALL be used. In the case of failure, the returned error code 255 indicates that a computation was not successful and the resulting quality value SHALL be returned as the result, as described in ▶Section 4.9.1.

### 4.4.3.1.2. Quality Evaluation Process for a Slap or Single Fingerprint

In case a single captured fingerprint, respectively slap is passed, the QA SHALL be performed as described in the following. Beforehand, the fingerprints of the passed capture SHALL be segmented (considering missing fingers). Note, that in verification applications, a QA is not conducted. Thus, every slap capture is considered sufficient and no thresholds are specified here. Skipping the QA is expected to accelerate the overall process. OPTIONALLY, a QA can be performed.

1. For each segmented fingerprint  $ F_{A,j} $  of a passed capture A, a quality value  $ Q_{A,j} $  is calculated with  $ j \in 1, \ldots, 10 $  (up to 4 fingers in one slap) representing the specific finger code according to [BIB_ISO_FINGER].

2. The resulting quality value is compared with the defined threshold  $ TH_{j} $  for this finger. The application specific thresholds as defined in the following section apply.

3. In case all of the fingerprint qualities reach the specified threshold (i.e.  $ \forall j, Q_{A,j} \geq TH_{j} $ ), the boolean information b = 1 indicates a successful capture.

4. In case one or more fingerprints do not reach the threshold (i.e.  $ \exists j, Q_{A,j} < TH_{j} $ ), the boolean information b = 0 indicates insufficient quality of the capture.

5. For the segmented fingerprint  $ F_{A,j} $  the corresponding parameter set  $ P_{A,j} $  is compiled and returned.

6. As a result of the QA process, the following values are returned to the calling process:

a. the boolean information b

b. the parameter set  $ P_{A} = Q_{A,j}, \ldots, Q_{A,l} $  with  $ j, l \in 1, \ldots, 10 $  representing the specific finger code

### 4.4.3.1.3. Identification of the Best Capture out of Multiple Captures

When multiple captures  $ A_{i}, i \in 1, \ldots, n $  and their corresponding set of segmented fingerprints  $ F_{A_{i},j} $  with  $ j \in 1, \ldots, 10 $  representing the specific finger code according to [BIB_ISO_FINGER] are passed, the best of the captures SHALL be identified as described in the following section:

1. For each segmented fingerprint  $ F_{A_{i},j} $  of a passed capture  $ A_{i} $ , the quality value  $ Q_{A_{i},j} $  is calculated with representing the specific finger code according to [BIB_ISO_FINGER].

2. The captures are ranked according to the quality values of the fingerprints according to the following (lexicographical) order. The highest ranked capture is considered as the capture yielding the best quality.

a. for left/right four-finger slaps, the order is as follows:

<!-- page: 31 -->

i. index finger (highest priority)

ii. middle finger

iii. ring finger

iv. little finger (lowest priority)

Example 1: Two Slaps of a right hand. Middle finger, ring finger and little finger of the first slap have a better quality than the middle finger, ring finger and little finger of the second slap, but the quality of the index finger is better in the second slap. Consequently, the second slap SHALL be taken.

Example 2: Three Slaps of a left hand. The quality of the index finger and the middle finger is the same in all three slaps, but the quality of the ring finger is better in the first slap. So the first slap SHALL be taken, no matter how high or low the quality of the little finger is in any slap.

b. for thumb slaps, the order is as follows:

i. right thumb (highest priority)

ii. left thumb (lowest priority)

c. for index finger slaps:

i. In contrast to the other two slap types, the best capture of index finger slaps is a set of the best captures of each index finger as indicated by the following two options.

If each index finger yields sufficient quality in at least one of the already conducted captures, the index fingers of sufficient quality are accepted and the total index finger slap capture is considered as of sufficient quality.

If not both index fingers yield at least once sufficient quality in a capture, the best image for each index finger is returned as the best capture and the slap captured is considered as of insufficient quality.

ii. If for a single slap both index fingers yield to sufficient quality, those two index fingers SHALL be selected even if an index finger of another slap yield to better quality.

d. for rolled single finger captures:

i. Of the set of captured images obtained in the process beforehand, which are not annotated by a hardware reported issue, the capture with the highest quality value is considered as the best image.

ii. If the set of captured images obtained in the process beforehand on does only contain images which are annotated by hardware reported issues, the capture with the highest quality value of the entire set is considered as the best image.

iii. In case several captures yield to the same highest quality value, the last (temporal) of highest quality captures is considered as the best image.

3. As a result of the QA process, the following values are returned:

a. the identifier i representing the capture yielding the best quality

b. the parameter set  $ P_{A} = Q_{A_{i,j}}, Q_{A_{i,l}} $  with  $ j, l \in 1, \ldots, 10 $ .

## 4.4.3.1.4. Thresholds for Plain Fingerprints for Enrolment Purposes

The following thresholds as indicated in ▶Table 4.4 apply when fingerprints are captured plain for enrolment purposes. Note, the thresholds in ▶Table 4.4 do not apply to plain captured fingerprint in enrolment scenarios where the plain fingerprints are captured for control purpose of rolled fingerprints. In that case, thresholds as indicated in ▶Table 4.5 apply for the plain fingerprints.

<!-- page: 32 -->

<table><tr><td>Finger Position</td><td>Finger Code</td><td>NFIQ2 Threshold</td></tr><tr><td>Right thumb</td><td>1</td><td>30</td></tr><tr><td>Right index finger</td><td>2</td><td>30</td></tr><tr><td>Right middle finger</td><td>3</td><td>20</td></tr><tr><td>Right ring finger</td><td>4</td><td>10</td></tr><tr><td>Right little finger</td><td>5</td><td>10</td></tr><tr><td>Left thumb</td><td>6</td><td>30</td></tr><tr><td>Left index finger</td><td>7</td><td>30</td></tr><tr><td>Left middle finger</td><td>8</td><td>20</td></tr><tr><td>Left ring finger</td><td>9</td><td>10</td></tr><tr><td>Left little finger</td><td>10</td><td>10</td></tr></table>

Table 4.4 Thresholds for Plain Fingerprints for Enrolment Purposes

# 4.4.3.1.5. Thresholds for Plain Control Fingerprints and Fingerprints used for Identification Searches

The following thresholds as indicated in ▶Table 4.5 apply when fingerprints are captured plain for the purpose of control slaps (used for comparison with rolled prints) or for use in identification searches. Note, the thresholds in ▶Table 4.5 do apply to plain captured fingerprint in enrolment scenarios where the plain fingerprints are captured for control purpose of rolled fingerprints.

<table><tr><td>Finger Position</td><td>Finger Code</td><td>NFIQ2 Threshold</td></tr><tr><td>Right thumb</td><td>1</td><td>20</td></tr><tr><td>Right index finger</td><td>2</td><td>20</td></tr><tr><td>Right middle finger</td><td>3</td><td>20</td></tr><tr><td>Right ring finger</td><td>4</td><td>10</td></tr><tr><td>Right little finger</td><td>5</td><td>10</td></tr><tr><td>Left thumb</td><td>6</td><td>20</td></tr><tr><td>Left index finger</td><td>7</td><td>20</td></tr><tr><td>Left middle finger</td><td>8</td><td>20</td></tr><tr><td>Left ring finger</td><td>9</td><td>10</td></tr><tr><td>Left little finger</td><td>10</td><td>10</td></tr></table>

Table 4.5 Thresholds for Plain Control /Identification Fingerprints

# 4.4.3.1.6. Thresholds for Rolled Fingerprints

The following thresholds as indicated in ▶Table 4.6 apply when fingerprints are captured rolled for enrolment purposes.

<table><tr><td>Finger Position</td><td>Finger Code</td><td>NFIQ2 Threshold</td></tr><tr><td>Right thumb</td><td>1</td><td>20</td></tr><tr><td>Right index finger</td><td>2</td><td>15</td></tr><tr><td>Right middle finger</td><td>3</td><td>15</td></tr><tr><td>Right ring finger</td><td>4</td><td>10</td></tr></table>

<!-- page: 33 -->

<table><tr><td>Finger Position</td><td>Finger Code</td><td>NFIQ2 Threshold</td></tr><tr><td>Right little finger</td><td>5</td><td>5</td></tr><tr><td>Left thumb</td><td>6</td><td>20</td></tr><tr><td>Left index finger</td><td>7</td><td>15</td></tr><tr><td>Left middle finger</td><td>8</td><td>15</td></tr><tr><td>Left ring finger</td><td>9</td><td>10</td></tr><tr><td>Left little finger</td><td>10</td><td>5</td></tr></table>

Table 4.6 Thresholds for Rolled Fingerprints

# 4.5. FM Category Presentation Attack Detection

The objective of the Function Module Presentation Attack Detection is to avoid presentations with the goal to subvert an enrolment, verification of identification process.

## 4.5.1. FM PAD-FP-APP

This Function Module describes requirements for PAD in the context of the acquisition of biometric characteristics of fingerprints.

### 4.5.1.1. Requirements

#### 4.5.1.1.1. General Requirements

The capture system SHALL contain a PAD subsystem according to [BIB_ISO_PAD_1] detecting spoofing attempts using artefacts by which an attacker is trying to establish a different biometric characteristic as probe in the verification or identification process.

The PAD subsystem MAY consist of hardware and software (e.g. the used fingerprint scanner MAY have additional sensors designed for this purpose).

According to the used fingerprint scanner, PAD subsystem SHALL be able to detect artefact classes listed in the following:

- Fingertips, created in different thicknesses

- Single fingers (massive)

The PAD subsystem SHALL be able to detect all typical artefact material types listed in the following:

• Artefacts created from different kinds of silicon

• Artefacts created from different kinds of latex

• Artefacts created from different kinds of gelatine

• Artefacts created from different kinds of wood glue

• Artefacts created from different kinds of window painting

• Artefacts created from different kinds of paper

each in different colourings.

Also, the detection subsystem SHALL be adequate to the usage setting in correspondence with the security requirements in question. The performance MAY be described by a risk analysis for every considered attack type. The current version of [BIB_ISO_PAD_3] SHALL be taken into account.

The PAD SHALL be conducted both in supervised acquisition scenarios, e.g. in a counter scenario, and in unsupervised acquisition scenarios, e.g. in self-service system (SSS) scenarios. Thereby, the PAD SHALL be conducted for all acquisition purposes, e.g. enrolment, identification and verification.

<!-- page: 34 -->

# 4.5.1.1.2. Integration Requirements

The PAD subsystem SHALL be independent of the regular capture subsystem.

It SHALL signal its detection results in the form of a PAD score for each finger individually. Additionally, an overall result SHALL be returned to the calling application.

The score for each finger SHALL be a normalized as double in the range  $ [0,1] $  using at least ten uniformly distributed interim values, where 1 indicates bona fide and 0 presentation attack. A binary score SHALL NOT be used (e.g. True or False, 1 or 0). The PAD subsystem SHALL additionally provide detailed information about the scores of the PAD.

The overall result SHALL be a boolean value (e.g. True or False). The value SHALL be true, if any of the fingers individual result triggers a PAD alarm.

Even if the Function Module is used within a comparison scenario, the detection result SHALL be signaled in any case, independent from any biometric matching score. Also, the omission of the detection result SHALL be signalled in any case.

The PAD result SHALL correspond to the respective finger capture attempt.

Note, that an image of the fingerprint or slap in question SHALL be acquired independently of a possible PAD alarm.

# 4.5.1.1.3. Maintenance Requirements

As new technologies and new attack mechanisms are developed over time, the PAD subsystem SHALL be updated and checked whenever necessary, so it stays capable against old and new attacks and attack types.

# 4.5.1.1.4. Certification Requirements

To ensure comparable performance of presentation attack detection subsystems, the system SHALL be certified either under the Common Criteria Agreement according to one of following Protection Profiles:

• BSI-CC-PP-0063-2010: Fingerprint Spoof Detection Protection Profile (FSDPP)

- BSI-CC-PP-0062-2010: Fingerprint Spoof Detection Protection Profile based on Organisational Security Policies (FSDPP_OSP)

- BSI-CC-PP-0118-2022: Common Criteria Protection Profile - Biometric Mechanisms Protection Profile (BMPP), Version 2.0, base PP and at least the functional package PAD

or according to BSI TR-03122: Conformance Test Specification for Technical Guideline TR-03121 - Biometrics for Public Sector Applications, respectively this technical guideline.

# 4.6. FM Category Compression

The objective of the Function Module Compression (COM) is to keep the biometric data within a feasible size without losing too much quality for a biometric verification or identification.

## 4.6.1. FM COM-FI-GENERIC

The following requirements are generic and apply to all Function Modules (FMs) regarding compression of facial images.

### 4.6.1.1. Requirements

Multiple lossy compressions of the facial image data SHALL NOT take place with the exception of the initial capture by a digital camera whenever that camera does not support uncompressed image capture.

<!-- page: 35 -->

# 4.6.2. FM COM-FI-IMA

This Function Module describes requirements and interfaces for the compression of live images used within the context of immigration authorities.

## 4.6.2.1. Requirements

### 4.6.2.1.1. General Requirements

For conformance testing the software component encapsulating the compression SHALL provide an interface that accepts predefined test data instead of performing the regular process.

### 4.6.2.1.2. Compression Requirements

The following compression requirements as indicated in ▶Table 4.7 apply for facial images for immigration authorities.

<table><tr><td>Property</td><td>Value</td></tr><tr><td>Compression method (Image format)</td><td>JPEG 2000 (compare [BIB_ISO_15444]) or JPEG (compare [BIB_ISO_10918-1])</td></tr><tr><td>Multiple lossy compressions</td><td>not allowed</td></tr><tr><td>Maximum compression ratio</td><td>1:20</td></tr><tr><td>Minimum file size</td><td>-</td></tr><tr><td>Maximum file size</td><td>375 kB</td></tr></table>

Table 4.7 Compression Requirements for Facial Images for Immigration Authorities

## 4.6.3. FM COM-FP-IMA

This Function Module describes requirements and interfaces for the compression of fingerprint images contained in [BIB_ANSI_NIST_2011:2015] files within the context of immigration authorities.

### 4.6.3.1. Requirements

The NIST file size after compression SHALL have a maximum file size of 5332 kB for EES purposes.

The NIST file size after compression SHALL have a maximum file size of 3000 kB for SIS purposes.

## 4.6.4. FM COM-FP-WSQE

This Function Module describes requirements and interfaces for the compression of fingerprint images by Wavelet Scalar Quantisation (WSQ) method.

### 4.6.4.1. Requirements

WSQ SHALL be used as compression method for fingerprint images. A bit rate of 0.75 SHALL be used as compression parameter. This is equivalent to a compression factor of approximately 1:15 $ ^{1} $ (according to [BIB_ISO_FINGER]). The implementation of the used WSQ algorithm SHALL be certified by the FBI and SHALL be referenced by the respective certificate number (coded in the WSQ header). The certified WSQ implementation SHALL be version 3.1 and SHALL base on NBIS Version 5.0. Multiple lossy compressions SHALL NOT take place.

If the resulting effective compression rate C does not fulfil the requirement of ▶Equation 4.3 for this particular case only a stronger or weaker compression C SHALL be used.

$$
1: 2 0 <   = C <   = 1: 1 0 \tag {4.3}
$$

1 For estimation of compression factor it is allowed to crop to the minimum size containing the fingerprint defined if a sensor is used with a larger capturing area than this minimum.

<!-- page: 36 -->

Therefore, an iterative process SHALL be applied, which results in an image file with an effective compression rate within the defined range, refer to ▶Equation 4.3.

The effective compression rate SHALL be calculated by ▶Equation 4.4 where  $ S_{wsq} $  is the size in bytes of the resulting WSQ file and  $ S_{raw} $  is the size in bytes of the raw fingerprint image.

$$
C = \frac {S _ {w s q}}{S _ {r a w}} \tag {4.4}
$$

## 4.7. FM Category Operation

Within the Function Module Operation (O), the working process is specified for the respective operator. All steps that have to be executed are described sequentially and in more detail. This also includes descriptions of how to proceed in error cases.

### 4.7.1. FM O-FI-ALL

This Function Module describes requirements to be observed by the operator who handles the facial image acquisition process. This includes the full working process.

#### 4.7.1.1. Requirements

- If the software based QA rejects the image, the operator SHALL have the option to give a veto in order to release the image despite a negative software decision and vice versa.

- The operator SHALL be responsible for an adequate cleanliness of all capture hardware components.

#### 4.7.1.2. Recommendations

OPTIONALLY, the operator can use the photo guideline.

### 4.7.2. FM O-FI-DC

This Function Module describes requirements to be observed by the operator who handles the facial image acquisition process with a digital camera.

#### 4.7.2.1. Requirements

- The operator SHALL ensure that different environmental lighting conditions caused by direct or indirect sunlight and different seasons of the year SHALL NOT influence the proper and uniform lighting of the captured facial image.

- Direct and cross irradiation of lighting SHALL be avoided by the operator.

### 4.7.3. FM O-FP-ALL

This Function Module describes requirements to be observed by the operator who handles the acquisition process of fingerprint images.

#### 4.7.3.1. Requirements

##### 4.7.3.1.1. Operation of Devices

- The operator SHALL be responsible for an adequate cleanliness of all capture hardware components. Fingerprint scanners SHALL be cleaned regularly to provide good probe images.

- The fingerprint scanner SHALL be regularly calibrated (e.g. once a day), if the used fingerprint scanner technology requires such a calibration. The operator SHALL ensure that the sensor platen is clean before calibration to reduce the risk of ghost images.

<!-- page: 37 -->

# 4.7.3.1.2. Environmental Requirements

- The operator SHALL ensure that different environmental lighting conditions caused by direct or indirect sunlight and different seasons of the year SHALL NOT influence the scanner capture process.

- Direct and cross irradiation of lighting on the sensor platen SHALL be avoided completely.

# 4.8. FM Category User Interface

It is the task of the User Interface (UI) to display and visualise the respective information that is obtained from the underlying Function Modules.

## 4.8.1. FM UI-FI-OP

This Function Module describes requirements for the user interface of the software displaying the result of the quality assessment and verification (if performed) of facial images to the operator.

### 4.8.1.1. Requirements

The following SHALL be shown to the operator for the enrolment:

• displaying of the current evaluated picture

- displaying of all criteria evaluated with the current value and threshold as well as their relation: OK/NOK for every criterion

- displaying of the summarised result OK/NOK for the current picture

• provision of the veto power for the operator

• enforcement of OK for obvious reasons (e.g. disability)

• enforcement of OK without obvious reasons

• enforcement of NOK to overrule software based quality assessment

If verifications are performed $ ^{2} $ the following SHALL be shown to operator:

- Visual feedback of the verification process SHALL be provided for the operator. At least both images (live and reference) and the (boolean) result of the verification SHALL be displayed to the operator.

- If the verification fails, then the operator SHALL get access to at least one complete and coherent set of biometric samples and verification results corresponding to a single verification attempt. For instance, in case of verification of a live-captured facial image against a facial image from chip (Data Group 2) and CIR, such a complete set would consist of the live-captured facial image, the facial image extracted from chip, the facial image stored in the CIR, and both corresponding verification results of the live-captured facial image against the facial image from chip and the CIR image.

### 4.8.2. FM UI-FI-BSJ

This Function Module describes requirements for the user interface of facial image acquisition shown to the biometric subject.

#### 4.8.2.1. Requirements

In case the acquisition system is required by another $ ^{3} $ Function Module to have a feedback screen for the facial acquisition, the following requirements SHALL be fulfilled:

- The acquisition system SHALL show a digital or physical mirror image to the biometric subject to guide it for the correct positioning in front of the camera.

2 This is only the case if the application profile defines verification processes explicitly.

3 If no Function Module of the Application Profile to implement requires a feedback screen, there is no need to implement the requirements within this section.

<!-- page: 38 -->

- The acquisition system SHALL show user guidance information to help the biometric subject with the correct positioning in front of the camera when one of the following conditions is met:

- The biometric subject is too close to or too far away from the camera.

- The biometric subject is too far left or right to the camera.

- The biometric subject is too high or low and the camera is not able to compensate this with a vertical adjustment.

- The biometric subject is in too much movement.

- The biometric subject is not facing frontally to the camera.

- The eyes of the biometric subject are closed.

- The mouth of the biometric subject is opened.

- Multiple faces were detected in front of the camera.

If PAD was conducted: Neither the PAD result nor PAD score SHALL be displayed to the person whose facial image is acquired. In a supervised acquisition scenario the process operator MAY be responsible for screen positioning, so that the PAD result or the PAD score is not displayed to the person whose facial image is acquired.

## 4.8.2.2. Recommendations

- An indicator showing the capture status SHOULD be displayed to the biometric subject.

- Graphics (e.g. buttons or pictograms) SHOULD use a uniform colour palette without utilizing clashing colours.

## 4.8.3. FM UI-FP-OP

This Function Module describes requirements for the user interface of the software displaying the live feedback and results of the fingerprint acquisition, QA and control verification of fingerprint images to the operator.

### 4.8.3.1. Requirements

- The user interface SHALL signal which fingerprints are expected for the current slap or fingerprint acquisition such that the operator can guide the biometric subject to place the correct fingers on the fingerprint scanner.

- Visual feedback of the fingerprint acquisition at least displaying of the final images SHALL be provided to the operator.

- If a uniqueness check error occurs, the fingers involved in the unexpected successful comparisons SHALL be pictorially displayed to the operator and in case of a slap image only the affected finger(s) SHALL be marked in the displayed image. In case a control verification was attempted and no successful comparison occurred during the control verification, a warning SHALL be displayed to the operator that the control verification was not successful.

- The segmented single fingerprints SHALL be visualised to the operator to identify potential failures in segmentation. This can be realised by displaying the result containing up to ten segmented single fingerprints. In case the amount of captured fingerprints mismatches with the amount of expected fingers a warning SHALL be displayed to the operator.

- If a slap acquisition is in place and a slap classifier is in use (and activated not only for evaluation purpose), a warning SHALL be displayed to the operator when the classification result mismatches with the expected slap of the current acquisition.

- If PAD was performed and a presentation attack was detected, a warning SHALL be displayed to the operator and displayed for each finger individually. An overall result SHALL also be displayed additionally.

<!-- page: 39 -->

- The indication of the quality level SHALL be displayed to the operator.

- The provision of the veto power for the operator SHALL be shown to the operator for the enrolment:

• enforcement of OK for obvious reasons (e.g. disability)

• enforcement of OK without obvious reasons

• enforcement of NOK to overrule software based quality assessment

## 4.8.3.2. Recommendations

A live view from the fingerprint scanner SHOULD be displayed to the operator during the fingerprint acquisition. This also includes live information, e.g. about the correct positioning of fingers on the fingerprint scanner or about the current quality level, that supports the operator guiding the biometric subject.

The user interface SHOULD show a graphical representation of the fingerprints that are expected for the current slap or fingerprint acquisition.

## 4.8.4. FM UI-FP-BSJ

This Function Module describes requirements for the user interface of the biometric subject for fingerprint acquisitions. The user interface MAY be e.g. monitors, buttons, pictograms or status lights.

### 4.8.4.1. Requirements

The following requirements SHALL be met for the user interface:

- An indicator showing the capture status and an indication when the capture process has finished SHALL be displayed to the biometric subject. The capture status SHALL include: Where to place the fingers, an indication of the scanning process and the feedback in case of mispositioning of fingers.

- In an unsupervised scenario a visualisation which fingerprint or hand to place on the sensor SHALL be given, whereby in the case of a supervised scenario the visualisation MAY be given.

If PAD was conducted: Neither the PAD result nor PAD score SHALL be displayed to the person whose fingerprints are acquired. In a supervised acquisition scenario the process operator MAY be responsible for screen positioning, so that the PAD result or the PAD score is not displayed to the person whose fingerprints are acquired.

### 4.8.4.2. Recommendations

The following recommendations SHOULD be met for the user interface:

- Graphics (e.g. buttons or pictograms) SHOULD use a uniform colour palette without utilizing clashing colours.

- The acquisition process SHOULD be displayed as real time feedback to the biometric subject (e.g. with the help of a feedback monitor).

# 4.9. FM Category Logging

The Function Module Logging (LOG) contains logging requirements. The requirements of this chapter and the requirements of the schema of information to log apply both.

## 4.9.1. FM LOG-ALL-GENERIC

The Function Module Logging contains requirements as to which data has to be logged for a specific application.

<!-- page: 40 -->

# 4.9.1.1. Requirements

- A transaction SHALL cover all information concerning one single biometric subject. Created IDs (except the transaction UUID) only need to be unique locally within one transaction, as usually only one transaction is stored per XML-file. However, for scenarios where multiple transactions are collected within one XML-file, the created IDs SHALL be unique globally.

- During the biometric process all available data SHALL be gathered / created by the application.

- generic process information:

- name of the implemented application profile (e.g. BCL_ManualBorderControl) if suitable (only applicable for scheme version 4v7 and higher)

- a globally unique Transaction ID conforming to [BIB_RFC4122] Version 1 UUID specification

- global start time of the transaction (timestamp of the beginning of the biometric process as defined by the application profile$ ^{4} $)

- global end time of the transaction (timestamp of the end of the biometric process as defined by the application profile)

- fully qualified host name (or if not available any other locally unique identifier serving as host name) of the station

• type of station (e.g. stationary/mobile)

- location of station (The exact semantic of this value is profile-dependent. See the specific profile for a refined definition.)

- the software used in this transaction (biometric component), at least with the following identifiers

- vendor name

- software name

- version number (Using a version numbering scheme which allows for proper lexicographic ordering is highly recommended)

• optional configuration information

- error code (optional) detailing any abnormal termination of the process

- a transaction reference if this transaction is dependent or derived from another transaction (reference to ▶Transaction ID)

• information about any identification processes performed during this transaction:

4 For example this may be the moment in time when the operator has started the process by clicking on "start acquisition".

<!-- page: 41 -->

- a globally unique ID conforming to [BIB_RFC4122] Version 1 UUID specification for the identification (only applicable for scheme version 4v7 and higher)

- start time of the identification process (i.e. beginning of capturing biometric data)

- submit time of the identification process (i.e. when the captured data is submitted to the backend system for identification)

- end time of the identification process (i.e. when the results from the backend system are available or the process terminated with a timeout)

• a list of modalities used for identification

• the result of the identification

• the count of candidates available

- for each candidate:

• the rank of the candidate

• score and threshold information

- an error code in case of abnormal termination of the identification process

• information about any enrolment processes performed during this transaction:

- a globally unique ID conforming to [BIB_RFC4122] Version 1 UUID specification for the enrolment (only applicable for scheme version 4v7 and higher)

- start time of the enrolment process (i.e. beginning of capturing biometric data)

- optional submit time of the enrolment process (i.e. when the captured data is submitted to the backend for identification). This element SHALL be present in cases where the central system replies directly with enrolment status information.

• end time of the enrolment process (e.g. when the process terminated with a timeout)

• a list of modalities used for enrolment

• the enrolment status (i.e. whether the subject was enrolled successfully)

• an error code in case of abnormal termination of the enrolment process

• information about any control verifications performed during enrolment

• information about any verification processes performed during this transaction

- a globally unique ID conforming to [BIB_RFC4122] Version 1 UUID specification for the verificationcr (only applicable for scheme version 4v7 and higher)

- start time of the verification process (i.e. beginning of capturing biometric data)

• end time of the verification process

• information about the references used for this verification processes (image type, position codes)

• the verification result

• for each verification:

• the verification result

- for each comparison: the result of the comparison, the duration of the comparison process, detailed scoring and threshold information and an error code in case of abnormal termination of the comparison process

- an error code in case of abnormal termination of the verification process

<!-- page: 42 -->

• information about the records collected in this transaction:

- unique ID of record

- size of record

• type of record (encoding format)

• purpose of the record (enrolment, identification, verification)

The vendor SHALL provide a detailed list of error codes used with complete semantic descriptions.

## 4.9.2. FM LOG-ALL-IMA

The Function Module Logging contains requirements as to which data has to be logged for the application of immigration authorities.

### 4.9.2.1. Requirements

In order to allocate logs of immigration authorities to their respective application profile the element ApplicationProfile SHALL be filled as described in ▶Table 4.8.

<table><tr><td>Application Profile within TR</td><td>ApplicationProfile-Element</td></tr><tr><td>▶Application Profile Multimodal Processing in Immigration Authorities for EES</td><td>IMA_MultiModalProcessingImmigrationAuthoritiesEES</td></tr><tr><td>▶Application Profile Multimodal Processing in Immigration Authorities for SIS</td><td>IMA_MultiModalProcessingImmigrationAuthoritiesSIS</td></tr></table>

Table 4.8 Mapping Logs to Application Profiles

### 4.9.2.2. Recommendations

It is RECOMMENDED to store the images of the fingerprints and the facial image not only in the application specific container (e.g. GSAT-XML or EES-ANSI-NIST) record within the log, but also as separated records (e.g. in JPEG, BMP, WSQ). In this case, exactly the same image is to be used. Thereby, the log-reading applications are able to parse the images easier, as they only need knowledge about the syntax of the TR-03121 log schema.

## 4.9.3. FM LOG-FI-GENERIC

This Function Module describes requirements and interfaces for the logging of information regarding facial images for all profiles.

### 4.9.3.1. Requirements

Within a transaction for each facial image used for enrolment / verification / identification, all available data items SHALL be collected

- a globally unique ID conforming to [BIB_RFC4122] Version 1 UUID specification for the acquisition (only applicable for scheme version 4v7 and higher)

- name of the implemented application profile (e.g. BCL_ManualBorderControl) if suitable (only applicable for scheme version 4v7 and higher)

- the overall result for the acquisition process (only applicable for scheme version 4v7 and higher)

- the purpose of the acquisition (enrolment, identification, verification)

- start time of the facial acquisition process

• end time of the facial acquisition process

- the time out if configured (only applicable for scheme version 4v7 and higher)

- software used in this facial acquisition process

<!-- page: 43 -->

- hardware used in this facial acquisition process

• the source of the facial image under consideration

• the count of face captures performed

• for each face capture:

- if a veto was put by the operator: the type of veto (OK/NOK)

• the operation mode (if information is available)

- the vertical position of the camera (if information is available, only applicable for scheme version 4v7 and higher)

- the illumination level (if information is available, only applicable for scheme version 4v7 and higher)

- the focus distance (if information is available, only applicable for scheme version 4v7 and higher)

• for the selected capture, detailed quality information about the result, detailing:

• information about the quality assessment software

• duration of quality assessment

• detailed quality values accompanied by:

- identifiers

• upper and lower value bounds, if available

• upper and lower threshold bounds, if available

- any error code in case of abnormal termination of the quality assessment

• information about PAD data during the capture:

• information about the PAD subsystem

• the overall PAD assessment result

- for each probe:

- the PAD result

- detailed PAD quality values accompanied by identifiers, upper and lower value bounds and upper and lower threshold bounds

• information about the user interface:

- an indication of a displayed PAD alert if PAD was performed during the acquisition process, the PAD result was at least once detected and displayed to the operator during the acquisition process

- an indication that a live feedback screen was available to the biometric subject if a live feedback screen was available to the biometric subject

- an error code in case of abnormal termination of the facial acquisition process

The vendor SHALL provide a detailed list of error codes used with complete semantic descriptions

## 4.9.4. FM LOG-FP-GENERIC

This Function Module describes requirements and interfaces for the logging of information regarding fingerprint images for all profiles.

<!-- page: 44 -->

## 4.9.4.1. Requirements

- Within a transaction for each fingerprint acquisition performed for enrolment, verification, control verification or identification, all data defined in FingerAcquisition SHALL be collected, if available. If a fingerprint could not be acquired, the reason for each missing finger SHALL be logged.

- For each capture process of a dedicated fingerprint or slap, all available information SHALL be logged. In case of multiple captures for a finger or slap the number of the capture details for which slap was selected as the best capture SHALL be specified. Within the finger capture the reference to the corresponding record of the probe SHALL be set. Further the details of each during the capture performed attempt SHALL be provided, including the reference to the corresponding record if available. In case of an unacceptable capture attempt the reason for rejection of this capture attempt SHALL be selected. If the rejection reason is other an error code detailing the reason of rejection SHALL be set.

- For the best capture attempt, detailed quality information about the result SHALL be logged. For all other capture attempts quality information, if calculated during the process, SHOULD be logged. For each finger or slap within a capture the quality result value and the threshold SHALL be presented within a range from 0 to 100 when available. If an overall quality value can be estimated by the quality assessment algorithm it SHALL be specified.

- If a slap classification is performed during the acquisition process, the details SHALL be logged as Finger-ClassifierInformation. This includes the classification results, information about the configured threshold of the algorithm and whether the classifier has been used in evaluation mode.

- When a uniqueness check is performed, the results SHALL be collected. If the FMR is known, the security level for the uniqueness check SHALL be contained. The log SHALL specify all detected duplicate fingers.

- For each performed PAD the detailed PAD quality values accompanied by identifiers, upper and lower value bounds and upper and lower threshold bounds SHALL be collected. In case the probe is a slap and a PAD result is expected for each individual finger of the slap, the finger code SHALL be defined and PAD information SHALL be present for each finger.

- If a user interface is available during the acquisition process, the displayed information, e.g. an indication of a PAD alert or live feedback screen SHALL be logged.

- In unsupervised acquisition scenarios all available surveillance information SHALL be stored for each corresponding capture attempt. The surveillance image contained within a record SHALL be linked to the fingerprint capture attempt.

If multiple persons have been present during the fingerprint acquisition process or single capture attempts, the detection of multiple persons SHALL be logged.

- When the acquisition process is performed with the presence of a configured timeout the corresponding value SHALL be specified in milliseconds. The logging of the configured value SHALL be independent from the occurrence of a timeout.

- If a control verification is performed (e.g. for rolled vs flat fingerprints or for fingerprints acquired at a SSS vs fingerprints acquired at the counter) all available information SHALL be logged within a Verification element.

- In case of abnormal termination of the fingerprint acquisition process or any of its sub-processes, the error code SHALL be logged. Errors during the fingerprint segmentation or uniqueness check SHALL be specified additionally by their corresponding error element. The vendor SHALL provide a detailed list of all error codes used with complete semantic descriptions.

## 4.10. FM Category Coding

This Function Module Coding (COD) contains the procedures to encode quality data as well as biometric data in defined formats. Interoperability is provided by means of standard compliant coding.

<!-- page: 45 -->

## 4.10.1. FM COD-ALL-IMA

This Function Module describes requirements and interfaces for the overall coding of biometric and biographic data used within the context of immigration authorities.

## 4.10.1.1. Requirements

- The logging data as defined by the FM of the ▶FM Category Logging SHALL be encoded as XML according to the schema definition as ima-log element. The XML encoding is defined by the XML schema definition in the file „ima4v7.xsd“ and referenced schema files.

- Optional attributes and elements of the schema SHALL be considered as far as possible (e.g. error codes only need to be logged, in case an error occurred; an acquisition element is only required, in case an acquisition process has at least been started).

- All log data SHALL be encoded as far as it is available throughout the acquisition process (e.g. fingerprint quality data is encoded if and only if fingerprint capture was performed).

## 4.10.2. FM COD-ALL-EES

This Function Module describes requirements and interfaces for the coding of general information according to EES-ANSI-NIST transactions.

## 4.10.2.1. Requirements

The general coding SHALL be conformant to the current version of the [BIB_EES_ICD] in the binary format. Some required EES-ANSI-NIST data fields (e.g. biographic information) may not be available for the acquisition system (see ▶Table 4.9). In order to keep the schema conformance during the entire process, these fields SHALL be filled with conformant placeholders. These placeholders SHALL be replaced as soon as possible with the actual values by the calling application.

<table><tr><td>Record Type</td><td>Mnemonic</td><td>Field Name</td></tr><tr><td>1</td><td>PRY</td><td>Priority</td></tr><tr><td>1</td><td>ORI</td><td>Originating Agency Identifier</td></tr><tr><td>10</td><td>SRC</td><td>Source Agency</td></tr><tr><td>14</td><td>SRC</td><td>Source Agency</td></tr></table>

Table 4.9 Potential EES-ANSI-NIST Fields for Placeholders

## 4.10.3. FM COD-ALL-GSAT3

This Function Module describes requirements and interfaces for the coding of general information according to the German Standard for Automated Fingerprint Identification System (AFIS) transactions in XML format.

## 4.10.3.1. Requirements

For data format and encoding, the XML-based standard [BIB_GSAT3] SHALL apply. The current version of the German Standard for AFIS Transactions Version 3 (GSAT3) SHALL be used. Some required GSAT3 data fields (e.g. biographic information) may not be available for the acquisition system. In order to keep the schema conformance during the entire process, these fields SHALL be filled with placeholders. These placeholders SHALL be replaced as soon as possible with the actual values by the calling application.

## 4.10.3.2. Recommendations

The example-placeholders listed in the ▶Table 4.10 MAY be used.

<!-- page: 46 -->

<table><tr><td>Mnemonic</td><td>Remarks</td><td>Position in document</td></tr><tr><td>DAT</td><td>Section: 8.13.Example: 1555-05-05</td><td>it1:NISTBiometricInformationExchangePackage/ it1:PackageInformationRecord/ int-i:Transaction/ ansi-nist:TransactionDate/ nc:Date/</td></tr><tr><td>DAI</td><td>Section: 8.16.Example: ABC</td><td>it1:NISTBiometricInformationExchangePackage/ it1:PackageInformationRecord/ int-i:Transaction/ ansi-nist:TransactionDestinationnoOrganization/ nc:OrganizationIdentification/ nc:IdentificationID/</td></tr><tr><td>DAI</td><td>Section: 8.18.Example: DEU</td><td>it1:NISTBiometricInformationExchangePackage/ it1:PackageInformationRecord/ int-i:Transaction/ ansi-nist:TransactionDestinationnoOrganization/ nc:OrganizationLocation/ nc:LocationAddress/ nc:StructuredAddress/ nc:LocationCountryISO3166Al-pha3Code/</td></tr><tr><td>ORI</td><td>Section: 8.20.Example: org_abc</td><td>it1:NISTBiometricInformationExchangePackage/ it1:PackageInformationRecord/ int-i:Transaction/ ansi-nist:TransactionOriginat-tingOrganization/ nc:OrganizationIdentification/ nc:IdentificationID/</td></tr><tr><td>???</td><td>Section: 8.19.Example: DEU</td><td>it1:NISTBiometricInformationExchangePackage/ it1:PackageInformationRecord/ int-i:Transaction/ ansi-nist:TransactionOriginat-tingOrganizational/ nc:OrganizationLocation/ nc:LocationAddress/ nc:StructuredAddress/ nc:LocationCountryISO3166Al-pha3Code/</td></tr><tr><td>GMT</td><td>Section: 8.30.Example: 1555-05-25T11:17:33Z</td><td>it1:NISTBiometricInformationExchangePackage/ it1:PackageInformationRecord/ int-i:Transaction/ ansi-nist:TransactionUTCDate/ nc:DateTime/</td></tr><tr><td>TCN</td><td>Section: 8.23.Example: 2100000005A</td><td>it1:NISTBiometricInformationExchangePackage/ it1:PackageInformationRecord/ int-i:Transaction/ ansi-nist:TransactionControl-Identification/ nc:IdentificationID/</td></tr></table>

<!-- page: 47 -->

<table><tr><td>Mnemonic</td><td>Remarks</td><td>Position in document</td></tr><tr><td>PRY</td><td>Section: 8.14.Example: 2</td><td>it1:NISTBiometricInformationExchangePackage/ it1:PackageInformationRecord/int-i:Transaction/ansi-nist:TransactionPriorityValue/</td></tr><tr><td>TOT</td><td>Section: 8.12.Example: CPS</td><td>it1:NISTBiometricInformationExchangePackage/ it1:PackageInformationRecord/int-i:Transaction/int-i:TransactionAugmentation/int-i:TransactionCategoryCode/</td></tr><tr><td>OB6</td><td>Section: 9.33.Example: DEUAccording to GSAT3 this can also contain a complete address instead of only the country code.</td><td>it1:NISTBiometricInformationExchangePackage/ it1:PackageDescriptiveTextRecord/it1:UserDefinedDescriptiveText/gsat:DomainDefinedDescriptive-Fields/int-i:RecordActivity/ansi-nist:CaptureOrganization/nc:OrganizationLocation/nc:LocationAddress/nc:StructuredAddress/nc:LocationCountryISO3166Al-pha3Code/</td></tr><tr><td>OB1</td><td>Section: 9.28.Example: UTO</td><td>it1:NISTBiometricInformationExchangePackage/ it1:PackageDescriptiveTextRecord/it1:UserDefinedDescriptiveText/gsat:DomainDefinedDescriptive-Fields/int-i:RecordActivity/ansi-nist:CaptureOrganization/nc:OrganizationName/</td></tr><tr><td>SEX</td><td>Section: 9.51.Example: F</td><td>it1:NISTBiometricInformationExchangePackage/ it1:PackageDescriptiveTextRecord/it1:UserDefinedDescriptiveText/gsat:DomainDefindDescriptive-Fields/gsat:RecordSubject/int-i:PersonSexCode/</td></tr><tr><td>PCN</td><td>Section: 9.68.Example: 1111111111V001</td><td>it1:NISTBiometricInformationExchangePackage/ it1:PackageDescriptiveTextRecord/it1:UserDefinedDescriptiveText/gsat:DomainDefinedDescriptive-Fields/gsat:TransactionMetadata/gsat:PersonalControlNumber/nc:IdentificationID/</td></tr></table>

<!-- page: 48 -->

<table><tr><td>Mnemonic</td><td>Remarks</td><td>Position in document</td></tr><tr><td>OIC1</td><td>Section: 9.66.Example: Erika</td><td>it1:NISTBiometricInformationExchangePackage/ it1:PackageDescriptiveTextRecord/ it1:UserDefinedDescriptiveText/gsat:DomainDefinedDescriptive-Fields/ gsat:TransactionMetadata/ gsat:OfficerInCharge/ nc:PersonGivenName/</td></tr><tr><td>OIC2</td><td>Section: 9.67.Example: Mustermann</td><td>it1:NISTBiometricInformationExchangePackage/ it1:PackageDescriptiveTextRecord/ it1:UserDefinedDescriptiveText/gsat:DomainRefinedDescriptive-Fields/ gsat:TransactionMetadata/ gsat:OfficerInCharge/ nc:PersonSurName/</td></tr><tr><td>OIC</td><td>Section: 9.65.Example: 069 12345-678</td><td>it1:NISTBiometricInformationExchangePackage/ it1:PackageDescriptiveTextRecord/ it1:UserDefinedDescriptiveText/gsat:DomainDefinedDescriptive-Fields/ gsat:TransactionMetadata/ gsat:OfficerInCharge/ nc:ContactTelephoneNumber/ nc:FullTelephoneNumber/ nc:TelephoneNumberFullID/</td></tr><tr><td>SEN</td><td>Section: 9.71.Example: ABC</td><td>it1:NISTBiometricInformationExchangePackage/ it1:PackageDescriptiveTextRecord/ it1:UserDefinedDescriptiveText/gsat:DomainDefinedDescriptive-Fields/ gsat:TransactionMetadata/ gsat:Workflow/ gsat:Sender/</td></tr><tr><td>REG</td><td>Section: 9.72.Example: AS</td><td>it1:NISTBiometricInformationExchangePackage/ it1:PackageDescriptiveTextRecord/ it1:UserDefinedDescriptiveText/gsat:DomainRefinedDescriptive-Fields/ gsat:TransactionMetadata/ gsat:Workflow/ gsat:Laenderkennung/</td></tr></table>

<!-- page: 49 -->

<table><tr><td>Mnemonic</td><td>Remarks</td><td>Position in document</td></tr><tr><td>SNA</td><td>Section: 9.74.Example: NATIONAL</td><td>it1:NISTBiometricInformationExchangePackage/ it1:PackageDescriptiveTextRecord/ it1:UserDefinedDescriptiveText/gsat:DomainDefinedDescriptive-Fields/ gsat:TransactionMetadata/ gsat:Workflow/ gsat:System/ gsat:Name/</td></tr><tr><td>SPC</td><td>Section: 9.75.Example: FASTID</td><td>it1:NISTBiometricInformationExchangePackage/ it1:PackageDescriptiveTextRecord/ it1:UserDefinedDescriptiveText/gsat:DomainRefinedDescriptive-Fields/ gsat:TransactionMetadata/ gsat:Workflow/ gsat:System/ gsat:Process/</td></tr><tr><td>???</td><td>Section: 13.6.Example: DEUAppears for every captured fingerprint.</td><td>it1:NISTBiometricInformationExchangePackage/ it1:PackageFingerprintImageRecord/ it1:FingerprintImage/ ansi-nist:ImageCaptureDetail/ ansi-nist:CaptureOrganization/ nc:OrganizationLocation/ nc:LocationAddress/ nc:StructuredAddress/ nc:LocationCountryISO3166A1-pha3Code/</td></tr><tr><td>???</td><td>Section: NoneExample: org_abcAppears for every captured fingerprint.Not defined in GSAT3</td><td>it1:NISTBiometricInformationExchangePackage/ it1:PackageFingerprintImageRecord/ it1:FingerprintImage/ ansi-nist:ImageCaptureDetail/ ansi-nist:CaptureOrganization/ nc:OrganizationName/</td></tr></table>

Table 4.10 GSAT3 Placeholders

# 4.10.4. FM COD-FI-GENERIC

This Function Module describes requirements for the coding used during the acquisition process of facial images.

## 4.10.4.1. Requirements

All results of the acquisition process SHALL be encoded in XML as FaceAcquisition.

The XML encoding is defined by the XML schema definition in:

- biotypes4v6.xsd for volume ARE

- biotypes4v7.xsd for volumes BCL and IMA

<!-- page: 50 -->

- biotypes5v1.xsd for volume GID

## 4.10.5. FM COD-FI-EES

This Function Module describes requirements for the coding used within the context of border control.

### 4.10.5.1. Requirements

- The coding for facial images SHALL be conformant to the current version of the [BIB_EES_ICD] in the binary format.

- The minimum image resolution SHALL be 600 x 800 pixels.

- The maximum image resolution SHALL be 1200 x 1600 pixels.

## 4.10.6. FM COD-FI-GSAT3

This Function Module describes requirements and interfaces for the coding of facial images according to the German Standard for AFIS transactions in XML format.

### 4.10.6.1. Requirements on Encoding

For data format and encoding, the XML-based standard [BIB_GSAT3] SHALL apply. The current version of GSAT3 SHALL be used.

## 4.10.7. FM COD-FP-EES

This Function Module describes requirements for the coding used to send fingerprint images to the Central System EES (CS EES).

### 4.10.7.1. Requirements

The coding for fingerprint images SHALL be conformant to the current version of the [BIB_EES_ICD] in the binary format.

## 4.10.8. FM COD-FP-GSAT3

This Function Module describes requirements and interfaces for the coding of fingerprint images according to the German Standard for AFIS transactions in XML format.

### 4.10.8.1. Requirements on Encoding

For data format and encoding, the XML-based standard [BIB_GSAT3] SHALL apply. The current version of the GSAT3 SHALL be used.

Note, if all fingers are available, a total number of 14 fingerprint records (it1:PackageFingerprintImageRecord) is to be transferred (10 fingerprints plus 4 slap images of right hand, left hand, right thumb and left thumb), regardless of the setting in use (4-1-4-1 or 4-4-2).

<!-- page: 51 -->

List of Abbreviations

<table><tr><td>Abbreviation</td><td>Description</td></tr><tr><td>AFIS</td><td>Automated Fingerprint Identification System</td></tr><tr><td>AH</td><td>Acquisition Hardware</td></tr><tr><td>AP</td><td>Application Profile</td></tr><tr><td>AS</td><td>Acquisition Software</td></tr><tr><td>BIP</td><td>Biometric Image Processing</td></tr><tr><td>CIR</td><td>Central Identity Register</td></tr><tr><td>COD</td><td>Coding</td></tr><tr><td>COM</td><td>Compression</td></tr><tr><td>CS EES</td><td>Central System EES</td></tr><tr><td>CTF</td><td>contrast transfer function</td></tr><tr><td>EES</td><td>Entry-Exit System</td></tr><tr><td>FM</td><td>Function Module</td></tr><tr><td>GSAT3</td><td>German Standard for AFIS Transactions Version 3</td></tr><tr><td>HLBS</td><td>High Level Biometric Services</td></tr><tr><td>IMA</td><td>Immigration Authorities</td></tr><tr><td>LOG</td><td>Logging</td></tr><tr><td>NFIQ2</td><td>NIST Fingerprint Image Quality 2</td></tr><tr><td>O</td><td>Operation</td></tr><tr><td>PAD</td><td>Presentation Attack Detection</td></tr><tr><td>PAP</td><td>Partial Application Process</td></tr><tr><td>QA</td><td>Quality Assessment</td></tr><tr><td>SIS</td><td>Schengen Information System</td></tr><tr><td>SNR</td><td>signal-to-noise ratio</td></tr><tr><td>SSS</td><td>self-service system</td></tr><tr><td>TCN</td><td>Third-Country National</td></tr><tr><td>TR</td><td>Technical Guideline</td></tr><tr><td>UI</td><td>User Interface</td></tr><tr><td>WSQ</td><td>Wavelet Scalar Quantisation</td></tr></table>

<!-- page: 52 -->

## Bibliography

[BIB_ANSI_NIST_2011:2015] ANSI/NIST-ITL 1-2011: Update 2015, American National Standard for Information Systems – Data Format for the Interchange of Fingerprint, Facial & Other Biometric Information ANSI/NIST-ITL 1-2011 NIST Special Publication 500-290 Edition 3, available at: http://dx.doi.org/10.6028/NIST.SP.500-290e3.

[BIB_EBTS/F] FBI Electronic Biometric Transmission Specification Version 11, Appendix F, April 2021.

[BIB_EES_ICD] euLISA EES Interface Control Document, Annex 5 - NIST Fields, Version 06_05, 2022, 14.02.2022.

[BIB_GSAT3] German Standard for AFIS transactions. XML schema files current version..

[BIB_ISO_10918-1] ISO/IEC 10918-1:1994 "Information technology – Digital compression and coding of continuous-tone still images: Requirements and guidelines".

[BIB_ISO_15444] ISO/IEC 15444-1:2004 "Information technology – JPEG 2000 image coding system: Core coding system".

[BIB_ISO_FACE] ISO/IEC 19794-5:2005 "Information technology - Biometric data interchange formats - Part 5: Face image data".

[BIB_ISO_FINGER] ISO/IEC 19794-4:2005 "Information technology - Biometric data interchange formats - Part 4: Finger image data".

[BIB_ISO_PAD_1] ISO/IEC 30107-1:2016 "Information technology – Biometric presentation attack detection – Part 1: Framework".

[BIB_ISO_PAD_3] ISO/IEC 30107-3:2017 "Information technology – Biometric presentation attack detection – Part 3: Testing and reporting".

[BIB_NFIQ2] NIST Fingerprint Image Quality 2.

[BIB_RFC4122] RFC 4122: A Universally Unique IDentifier (UUID) URN Namespace.
