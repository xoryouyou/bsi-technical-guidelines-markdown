---
source: "tr/TR-03121-3_4_Biometrics_ARE_OR.pdf"
doc: "TR-03121-3_4_Biometrics_ARE_OR"
pages: 50
sha256: "43fcab372bfcc210d93590fec358d95ead3ee7d2d5b23fb65ee479d302d15be1"
converter: "baidu/Unlimited-OCR-2 (transformers 4.57.1, revision 5632329a32e1)"
figures: 11
converted: 2026-12-06
---

## Inhaltsverzeichnis

- [Table of Contents](#table-of-contents)
- [1.1. System Overview](#1-1-system-overview)
- [2.1. Application Profile Arrival Attestation Document](#2-1-application-profile-arrival-attestation-document)
- [2.2.3. Mandatory Function Modules](#2-2-3-mandatory-function-modules)
- [2.2.4. Mandatory Partial Application Processes](#2-2-4-mandatory-partial-application-processes)
- [3. Partial Application Processes](#3-partial-application-processes)
- [3.1. PAP ACQ-FI-SV-2: Supervised Facial Image Acquisition with CIR Lookup](#3-1-pap-acq-fi-sv-2-supervised-facial-image-acquisition-with-cir-lookup)
- [3.2. PAP ACQ-FP442-SV-2: Supervised Acquisition 4-4-2 for Enrolment without Fall-back Single Finger Acquisition](#3-2-pap-acq-fp442-sv-2-supervised-acquisition-4-4-2-for-enrolment-without-fall-back-single-finger-acquisition)
- [3.4. PAP ACQ-FP10R-SV-1: Ten Finger Rolled Supervised Acquisition for Enrolment](#3-4-pap-acq-fp10r-sv-1-ten-finger-rolled-supervised-acquisition-for-enrolment)
- [4.1. FM Category Acquisition Hardware](#4-1-fm-category-acquisition-hardware)
- [4.1.3. FM AH-FP-OPT](#4-1-3-fm-ah-fp-opt)
- [4.1.3.1.4. Signal-to-Noise Ratio and the Grey-Level Uniformity](#4-1-3-1-4-signal-to-noise-ratio-and-the-grey-level-uniformity)
- [4.1.3.1.5. Grey Scale Range of Fingerprint Images](#4-1-3-1-5-grey-scale-range-of-fingerprint-images)
- [4.2. FM Category Acquisition Software](#4-2-fm-category-acquisition-software)
- [4.2.1. FM AS-FI-DC](#4-2-1-fm-as-fi-dc)
- [4.2.1.1. Requirements](#4-2-1-1-requirements)
- [4.2.1.2. Recommendations](#4-2-1-2-recommendations)
- [4.2.2. FM AS-FP-ROLL](#4-2-2-fm-as-fp-roll)
- [4.2.3.1. Requirements](#4-2-3-1-requirements)
- [4.2.3.2. Recommendations](#4-2-3-2-recommendations)
- [4.2.4.1. Requirements](#4-2-4-1-requirements)
- [4.3.1. FM BIP-FI-DC-HQ](#4-3-1-fm-bip-fi-dc-hq)
- [4.3.2.1. Requirements](#4-3-2-1-requirements)
- [4.4.1. FM QA-FI-PG](#4-4-1-fm-qa-fi-pg)
- [4.4.2. FM QA-FI-GENERIC](#4-4-2-fm-qa-fi-generic)
- [4.4.3.1. Requirements](#4-4-3-1-requirements)
- [4.4.4. FM QA-FP-APP](#4-4-4-fm-qa-fp-app)
- [4.4.4.1.4. Thresholds for Plain Fingerprints for Enrolment Purposes](#4-4-4-1-4-thresholds-for-plain-fingerprints-for-enrolment-purposes)
- [4.5.1. FM PAD-FP-APP](#4-5-1-fm-pad-fp-app)
- [4.5.1.1.3. Maintenance Requirements](#4-5-1-1-3-maintenance-requirements)
- [4.6.1. FM COM-FI-GENERIC](#4-6-1-fm-com-fi-generic)
- [4.6.2.1. Requirements](#4-6-2-1-requirements)
- [4.6.3.1. Requirements](#4-6-3-1-requirements)
- [4.7.1. FM O-FI-ALL](#4-7-1-fm-o-fi-all)
- [4.7.2. FM O-FI-DC](#4-7-2-fm-o-fi-dc)
- [4.7.3. FM O-FP-ALL](#4-7-3-fm-o-fp-all)
- [4.8.1. FM UI-FI-OP](#4-8-1-fm-ui-fi-op)
- [4.8.2.2. Recommendations](#4-8-2-2-recommendations)
- [4.8.3. FM UI-FP-OP](#4-8-3-fm-ui-fp-op)
- [4.8.3.2. Recommendations](#4-8-3-2-recommendations)
- [4.8.4. FM UI-FP-BSJ](#4-8-4-fm-ui-fp-bsj)
- [4.9.1. FM REF-FP-ARE](#4-9-1-fm-ref-fp-are)
- [4.9.2.1. Requirements](#4-9-2-1-requirements)
- [4.10.1. FM CMP-FP-CV](#4-10-1-fm-cmp-fp-cv)
- [4.11. FM Category Logging](#4-11-fm-category-logging)
- [4.11.2. FM LOG-ALL-ARE](#4-11-2-fm-log-all-are)
- [4.11.3. FM LOG-FP-GENERIC](#4-11-3-fm-log-fp-generic)
- [4.11.4. FM LOG-FI-GENERIC](#4-11-4-fm-log-fi-generic)
- [4.12. FM Category Coding](#4-12-fm-category-coding)
- [4.12.1.3. Requirements on Encoding Logging Data](#4-12-1-3-requirements-on-encoding-logging-data)
- [4.12.2. FM COD-FP-GSAT3](#4-12-2-fm-cod-fp-gsat3)
- [4.12.2.1. Requirements on Encoding](#4-12-2-1-requirements-on-encoding)
- [4.12.3. FM COD-FI-GSAT3](#4-12-3-fm-cod-fi-gsat3)
- [4.12.3.1. Requirements on Encoding](#4-12-3-1-requirements-on-encoding)
- [Bibliography](#bibliography)

<!-- page: 0 -->

BSI Technical Guideline TR-03121-3

# Biometrics for Public Sector Applications

Part 3: Application Profiles, Function Modules and Processes

Volume 4: Alien Register Enrolment (ARE)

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

1. Volume Alien Register Enrolment .... 1

1.1. System Overview .... 1

2. Application Profiles 2

2.1. Application Profile Arrival Attestation Document 2

2.2. Application Profile Arrival Attestation Document in Special Situations 4

3. Partial Application Processes 8

3.1. PAP ACQ-FI-SV-2: Supervised Facial Image Acquisition with CIR Lookup 8

3.2. PAP ACQ-FP442-SV-2: Supervised Acquisition 4-4-2 for Enrolment without Fall-back Single Finger Acquisition 9

3.3. PAP ACQ-FP4141-SV-2: Supervised Acquisition 4-1-4-1 for Enrolment without Fall-back Single Finger Acquisition .... 11

3.4. PAP ACQ-FP10R-SV-1: Ten Finger Rolled Supervised Acquisition for Enrolment 13

4. Function Modules 16

4.1. FM Category Acquisition Hardware 16

4.2. FM Category Acquisition Software 19

4.3. FM Category Biometric Image Processing 22

4.4. FM Category Quality Assessment 23

4.5. FM Category Presentation Attack Detection 30

4.6. FM Category Compression 31

4.7. FM Category Operation 33

4.8. FM Category User Interface 34

4.9. FM Category Reference Storage 36

4.10. FM Category Biometric Comparison 37

4.11. FM Category Logging 37

4.12. FM Category Coding 43

List of Abbreviations 45

Bibliography 46

<!-- page: 3 -->

# List of Figures

1.1. System Architecture Overview Alien Register Enrolment .... 1

2.1. Process Overview Arrival Attestation Document 3

2.2. Process Overview Arrival Attestation Document in Special Situations .... 5

3.1. Partial Application Process "Supervised Facial Image Acquisition Process with CIR Lookup" ...... 8

3.2. Partial Application Process "Supervised Acquisition 4-4-2 for Enrolment without Fall-back Single Finger Acquisition" 9

3.3. Partial Application Process Task "Capture Slap Supervised without Fall-back Single Finger Acquisition" 11

3.4. Partial Application Process "Supervised Acquisition 4-1-4-1 for Enrolment without Fall-back Single Finger Acquisition" 11

3.5. Partial Application Process Task "Capture Slap Supervised without Fall-back Single Finger Acquisition" 13

3.6. Partial Application Process "Ten Finger Rolled Supervised Acquisition for Enrolment" 13

3.7. Partial Application Process Task "Capture Rolled Finger" 15

<!-- page: 4 -->

# 1. Volume Alien Register Enrolment

This document defines Application Profiles, Function Modules and Processes for the Alien Register Enrolment (ARE) of biometric data for Identity Documents of asylum seekers.

## 1.1. System Overview

The main components in this context consist of the Central Indentity Registers (CIRs), the Biometric Evaluation Authority (BEA) and the local registration authority as depicted in ▶Figure 1.1. Any request for biometric and biographic data retrieval or storage is performed via the CIRs, which connects and proxies further background systems. The BEA represents the destination for log files documenting the process in detail. The applicant appears in person at the local registration authority, where an operator controls the live enrolment equipment and guides the process.

![Figure](images/image_000001_d938ead0e1c64561.png)

In the depicted architecture, the CIRs comprises of the Central Register of Foreigners (operated by Federal Office of Administration) in conjunction with the Automated Fingerprint Identification System (AFIS) (operated by Federal Criminal Office). The BEA is also operated by the Federal Office of Administration.

<!-- page: 5 -->

# 2. Application Profiles

The following sections specify the Application Profiles of this Volume.

## 2.1. Application Profile Arrival Attestation Document

The following Application Profile describes the application for an Arrival Attestation Document. Function Modules (FMs) may have additional transition rules for their requirements.

The requirements for the application and issuance of an Arrival Attestation Document are determined by national law [BIB_AsylG] §63a according to [BIB_AKNV].

By legal requirements, the enrolment of the applicant's facial image and fingerprints (only for applicants 14 years of age or older) is mandatory. In addition to the issued document, the recorded information must be transferred to the Central Register of Foreigners (according to [BIB_AZRG] §3 and [BIB_AZRGDV] §5).

### 2.1.1. Mandatory Process

In general, two different scenarios exist, refer to ▶Figure 2.1: One scenario is the pre-registration with storage of the applicant's biographic and biometric data in the CIR. The issuance of the Arrival Attestation Document is performed at any registration office later on in a separate process by retrieving the already existing data from the CIR. In the other scenario, the process consists of both biographic and biometric data assessment and the immediate subsequent issuance of the document.

In any case, the main process SHALL begin with an initial identification request to the CIR. Up to ten plain fingerprints SHALL be captured from the applicant and sent to the CIR in order to perform a biometric identification and check whether the applicant has already been registered upfront. The returned result is either empty or contains a set of identification results.

In case the identification fails, i.e. no record is returned from the CIR, a new data record for the applicant SHALL be created and subsequently sent to the CIR for storage. For this purpose, rolled fingerprints SHALL be captured additionally. A biometric control verification (cross verification) with the previously captured plain fingerprints SHALL be used as Quality Assessment (QA) in this process.

In case one or more facial images of the applicant are present in a retrieved record, they SHALL be assessed in regard to quality requirements and re-usability for the issuance of the Arrival Attestation Document. If no facial image is available from the CIR, a high quality image SHALL be captured live by the operator using a facial image camera with subsequently applied QA. Note that this Application Profile allows for high quality digital cameras only, the use of webcams is not permitted within this application context.

The applicant's biographic and biometric data including process and quality information are coded and passed to the calling application, which directs the data to the back-end system for enrolment.

<!-- page: 6 -->

![Figure](images/image_000002_94622d20c8da3481.png)

# 2.1.2. Relevant Standards and Conditions

In addition to the legal requirements, further basic directives and standards are applicable.

• [BIB_GSAT3]

• [BIB_ISO_FACE]

• [BIB_ISO_FINGER]

# 2.1.3. Mandatory Function Modules

All FMs which SHALL be applied for the Application Profile are presented in ▶Table 2.1 whereby slash-separated entries denote alternative FMs, comma-separated entries denote requirements for all specified FMs, and bracketed entries denote RECOMMENDED FMs.

<table><tr><td>Module Category</td><td>Required Function Modules</td></tr><tr><td>Acquisition Hardware</td><td>▶FM AH-FI-DC▶FM AH-FP-ALL / ▶FM AH-FP-OPT</td></tr><tr><td>Acquisition Software</td><td>▶FM AS-FI-DC▶FM AS-FP-MF, (▶FM AS-FP-SLP), ▶FM AS-FP-ROLL</td></tr><tr><td>Biometric Image Processing</td><td>▶FM BIP-FI-DC-HQ▶FM BIP-FP-APP</td></tr><tr><td>Quality Assessment</td><td>▶FM QA-FI-PG, ▶FM QA-FI-GENERIC, ▶FM QA-FI-ARE▶FM QA-FP-APP</td></tr><tr><td>Presentation Attack Detection</td><td>▶FM PAD-FP-APP</td></tr><tr><td>Compression</td><td>▶FM COM-FI-GENERIC▶FM COM-FI-JPG▶FM COM-FP-WSQE</td></tr><tr><td>Operation</td><td>▶FM O-FI-ALL▶FM O-FI-DC▶FM O-FP-ALL</td></tr></table>

<!-- page: 7 -->

<table><tr><td>Module Category</td><td>Required Function Modules</td></tr><tr><td>User Interface</td><td>▶FM UI-FI-OP, ▶FM UI-FI-BSJ▶FM UI-FP-OP, ▶FM UI-FP-BSJ</td></tr><tr><td>Reference Storage</td><td>▶FM REF-FI-ARE▶FM REF-FP-ARE</td></tr><tr><td>Biometric Comparison</td><td>▶FM CMP-FP-CV</td></tr><tr><td>Logging</td><td>▶FM LOG-ALL-GENERIC, ▶FM LOG-ALL-ARE▶FM LOG-FI-GENERIC▶FM LOG-FP-GENERIC</td></tr><tr><td>Coding</td><td>▶FM COD-ALL-ARE▶FM COD-FI-GSAT3▶FM COD-FP-GSAT3</td></tr><tr><td>Evaluation</td><td>-</td></tr></table>

Table 2.1 Required Function Modules Application Profile Arrival Attestation Document

# 2.1.4. Mandatory Partial Application Processes

All Partial Application Processes which SHALL be applied for the Application Profile are presented in ▶Table 2.2 whereby slash-separated entries denote alternative Partial Application Processes and comma-separated entries denote requirements for all specified Partial Application Processes.

<table><tr><td>No.</td><td>Required Partial Application Process</td></tr><tr><td>1</td><td>▶PAP ACQ-FP10R-SV-1: Ten Finger Rolled Supervised Acquisition for Enrolment</td></tr><tr><td>2</td><td>▶PAP ACQ-FP442-SV-2: Supervised Acquisition 4-4-2 for Enrolment without Fall-back Single Finger Acquisition / ▶PAP ACQ-FP4141-SV-2: Supervised Acquisition 4-1-4-1 for Enrolment without Fall-back Single Finger Acquisition</td></tr><tr><td>3</td><td>▶PAP ACQ-FI-SV-2: Supervised Facial Image Acquisition with CIR Lookup</td></tr></table>

Table 2.2 Required Partial Application Processes Application Profile Arrival Attention Document

# 2.2. Application Profile Arrival Attestation Document in Special Situations

The following Application Profile describes the application for an Arrival Attestation Document in special situations. A special situation is in place, e.g. when the number of applicants for an Arrival Attestation Document is significantly higher than usual due to external events. Note that applications under this profile can only be used at particular (temporary) agencies in charge that are specifically approved for this special situation by the German Federal Ministry of the Interior.

Instead of the usual process (described in ▶ Section 2.1), the capture of rolled fingerprints is neglected in favour of the capture of plain fingerprints, as described in ▶ Section 3.2 or ▶ Section 3.3. FMs may have additional transition rules for their requirements.

The requirements for the application and issuance of an Arrival Attestation Document are determined by national law [BIB_AsylG] §63a according to [BIB_AKNV].

By legal requirements, the enrolment of the applicant's facial image and fingerprints (only for applicants 14 years of age or older) is mandatory. In addition to the issued document, the recorded information must be transferred to the Central Register of Foreigners (according to [BIB_AZRG] §3 and [BIB_AZRGDV] §5).

<!-- page: 8 -->

# 2.2.1. Mandatory Process

In general, two different scenarios exist, refer to ▶Figure 2.2: One scenario is the pre-registration with storage of the applicant's biographic and biometric data in the CIR. The issuance of the Arrival Attestation Document is performed at any registration office later on in a separate process by retrieving the already existing data from the CIR. In the other scenario, the process consists of both biographic and biometric data assessment and the immediate subsequent issuance of the document.

In any case, the main process SHALL begin with an initial identification request to the CIR. Up to ten plain fingerprints SHALL be captured from the applicant and sent to the CIR in order to perform a biometric identification and check whether the applicant has already been registered upfront. The returned result is either empty or contains a set of identification results.

In case the identification fails, i.e. no record is returned from the CIR, a new data record for the applicant SHALL be created and subsequently sent to the CIR for storage.

In case one or more facial images of the applicant are present in a retrieved record, they SHALL be assessed in regard to quality requirements and re-usability for the issuance of the Arrival Attestation Document. If no facial image is available from the CIR, a facial image SHALL be captured live by the operator using a facial image camera with subsequently applied QA. Note that this Application Profile allows for digital cameras as well as for webcams.

The applicant's biographic and biometric data including process and quality information are coded and passed to the calling application, which directs the data to the back-end system for enrolment.

![Figure](images/image_000003_50aafeb500acc824.png)

# 2.2.2. Relevant Standards and Conditions

In addition to the legal requirements, further basic directives and standards are applicable.

• [BIB_GSAT3]

• [BIB_ISO_FACE]

• [BIB_ISO_FINGER]

<!-- page: 9 -->

## 2.2.3. Mandatory Function Modules

All FMs which SHALL be applied for the Application Profile are presented in ▶Table 2.3 whereby slash-separated entries denote alternative FMs, comma-separated entries denote requirements for all specified FMs, and bracketed entries denote RECOMMENDED FMs.

<table><tr><td>Module Category</td><td>Required Function Modules</td></tr><tr><td>Acquisition Hardware</td><td>▶FM AH-FI-DC, ▶FM AH-FP-ALL / ▶FM AH-FP-OPT</td></tr><tr><td>Acquisition Software</td><td>▶FM AS-FI-DC▶FM AS-FP-MF, (▶FM AS-FP-SLP)</td></tr><tr><td>Biometric Image Processing</td><td>▶FM BIP-FI-DC-HQ▶FM BIP-FP-APP</td></tr><tr><td>Quality Assessment</td><td>▶FM QA-FI-PG, ▶FM QA-FI-GENERIC, ▶FM QA-FI-ARE▶FM QA-FP-APP</td></tr><tr><td>Presentation Attack Detection</td><td>(▶FM PAD-FP-APP)</td></tr><tr><td>Compression</td><td>▶FM COM-FI-GENERIC▶FM COM-FI-JPG▶FM COM-FP-WSQE</td></tr><tr><td>Operation</td><td>▶FM O-FI-ALL▶FM O-FI-DC▶FM O-FP-ALL</td></tr><tr><td>User Interface</td><td>▶FM UI-FI-OP, ▶FM UI-FI-BSJ▶FM UI-FP-OP, ▶FM UI-FP-BSJ</td></tr><tr><td>Reference Storage</td><td>▶FM REF-FI-ARE▶FM REF-FP-ARE</td></tr><tr><td>Biometric Comparison</td><td>▶FM CMP-FP-CV</td></tr><tr><td>Logging</td><td>▶FM LOG-ALL-GENERIC, ▶FM LOG-ALL-ARE▶FM LOG-FI-GENERIC▶FM LOG-FP-GENERIC</td></tr><tr><td>Coding</td><td>▶FM COD-ALL-ARE▶FM COD-FI-GSAT3▶FM COD-FP-GSAT3</td></tr><tr><td>Evaluation</td><td>-</td></tr></table>

Table 2.3 Required Function Modules Application Profile Arrival Attestation Document

## 2.2.4. Mandatory Partial Application Processes

All Partial Application Processes which SHALL be applied for the Application Profile are presented in ▶Table 2.4 whereby slash-separated entries denote alternative Partial Application Processes and comma-separated entries denote requirements for all specified Partial Application Processes.

<!-- page: 10 -->

<table><tr><td>No.</td><td>Required Partial Application Process</td></tr><tr><td>1</td><td>▶PAP ACQ-FP442-SV-2: Supervised Acquisition 4-4-2 for Enrolment without Fall-back Single Finger Acquisition / ▶PAP ACQ-FP4141-SV-2: Supervised Acquisition 4-1-4-1 for Enrolment without Fall-back Single Finger Acquisition</td></tr><tr><td>2</td><td>▶PAP ACQ-FI-SV-2: Supervised Facial Image Acquisition with CIR Lookup</td></tr></table>

Table 2.4 Required Partial Application Processes Application Profile Arrival Attention Document

<!-- page: 11 -->

## 3. Partial Application Processes

The Partial Application Processes (PAPs) specified by the following sections provide process specifications of basic biometric processes, e.g. the acquisition, identification or verification of biometrics or the evaluation processes for verification and identification. The PAPs are referenced by the relevant Application Profiles and are part of the overall processes specified therein.

A PAP MAY also be a task. A task is a process which functions as a generic reusable building block which is used by another PAP and is not referenced by an Application Profile directly.

The specific Function Modules that SHALL be implemented in the processes of this chapter are specified by the relevant Application Profiles.

## 3.1. PAP ACQ-FI-SV-2: Supervised Facial Image Acquisition with CIR Lookup

The facial image acquisition process described in this section SHALL be supervised. Also, the required CIRs which MAY already contain a facial image of the biometric subject SHALL be available. Thus, two options of how an image of the biometric subject can be obtained are available, refer to ▶Figure 3.1:

1. The biometric subject's facial image is captured by an operator using live enrolment equipment (including a facial image camera within a photo studio setup)$^{1}$. Note that the requirements regarding the facial image camera in use (digital camera, webcam, etc.) depend on the specific application context. Refer to the corresponding Application Profile for further information.

2. One or more facial images of the biometric subject already exist in the CIR and can be retrieved to be examined for re-use.

In the first case, a facial image of the biometric subject is taken live by the operator using a facial image camera. An immediately performed software QA for the captured facial image ensures its biometric usability. If the QA succeeds, the facial image is released to the calling software. If the quality is assessed as insufficient, the operator can recapture or has the option to put a veto in order to accept the captured facial image despite the negative software decision. In case of an overruling veto, the facial image is accepted and released to the calling application. In the negative case, the facial image is discarded and a re-capture is performed.

![Figure](images/image_000004_479dfd94ae065059.png)

1 See ISO/IEC 19794-5, Annex B for "Best practices for Face Images"

<!-- page: 12 -->

In case one or more facial images of the biometric subject are available in the CIR, they can potentially be reused for the issuance of the document. In case the CIR does provide information about the capture date or date of storing, only facial images SHALL be retrieved which are not older than six months by capture date or date of storing. The quality of each retrieved facial image SHALL be assessed by the software in regard to quality requirements and usability for the purpose of enrolment. Additionally, the best retrieved image SHALL be identified by the software QA. After the images were processed by the software QA, they are displayed to the operating operator for selection via the graphical user interface (GUI) of the software in order to be selected for release. Thereby, only those images are displayed which pass the QA with a positive result and they SHALL be displayed in descending order of QA-rating. Further, the best image SHALL be clearly marked and automatically pre-selected, so that the operator still needs to confirm the pre-selection of the image. In case none of the retrieved images are considered to be of sufficient quality a live facial image SHALL be captured (see first case).

The operator SHALL have the following veto options:

- Select none of the retrieved facial images despite sufficient quality from the CIR.

- Select a facial image of insufficient quality from the acquisition process.

The process SHALL be supervised by an operator.

## 3.2. PAP ACQ-FP442-SV-2: Supervised Acquisition 4-4-2 for Enrolment without Fall-back Single Finger Acquisition

The capture process for the 4-4-2 enrolment scenario is shown in ▶Figure 3.2. Single finger acquisition as fall-back is not allowed in this process. Note, that the ▶PAP Task ACQ-FPS-SV-2: Capture Slap Supervised without Fall-back Single Finger Acquisition is used here. The 4-4-2 sequences are described in detail subsequently:

1. acquire right slap: index finger, middle finger, ring finger, little finger

2. acquire left slap: index finger, middle finger, ring finger, little finger

3. thumbs of both hands (simultaneously)

The process SHALL be supervised by an operator.

![Figure](images/image_000005_c9fa1aa7300d65a9.png)

### 3.2.1. PAP Task ACQ-FPS-SV-2: Capture Slap Supervised without Fall-back Single Finger Acquisition

▶ Figure 3.3 depicts the basic process for a plain supervised slap capture. A plain slap capture can be part of more complex acquisition processes, e.g. a ten finger acquisition by the 4-1-4-1 capture sequence. The plain slap capture is subsequently described in detail. The QA is conducted according to the requirements of the applicable ▶FM Category Quality Assessment.

1. The counter variable for the number of attempts for capturing the current slap SHALL be initialized as i = 1.

<!-- page: 13 -->

2. The slap image SHALL be retrieved from hardware. While the image is retrieved from hardware, Presentation Attack Detection (PAD) SHALL be performed. Note: The operator SHALL have the option to manually conduct the capture of slap(s).

3. The fingerprints SHALL be segmented and each SHALL be quality assessed.

a. In case the quality of the fingerprints meets the quality requirements defined in the corresponding QA FM, the captured slap and the set of segmented fingerprints and parameter data (e.g. quality values) SHALL be temporarily stored.

b. In case the quality requirements for one or more fingerprints of the slap are not met, the capture SHALL be repeated up to two times (i.e. the acquisition of a single slap consists of a maximum of three capture attempts). The counter SHALL be set to  $ i = i + 1 $ .

4. A uniqueness check SHALL be conducted for the captured slap image to detect the capture of wrong fingers, e.g. due to interchanged hands or multiple acquisition of the same hand or finger. Note, that it is RECOMMENDED to conduct the uniqueness check as early as possible after a fingerprint image is available.

a. In case

- the comparison of any fingerprint of the current slap with any previously accepted fingerprint of a previous slap or

- the comparison of a fingerprint of the current slap with another finger print of the current slap is successful, the uniqueness check SHALL show a warning.

b. In case the comparisons of all fingers of the current slap with all fingers of previous slaps are not successful, the uniqueness check SHALL report no error.

5. Generally, a slap classifier SHALL $ ^{2} $ be used for the captured slap image to detect the capture of the wrong slap. It SHALL be configurable to switch the classifier off or in evaluation mode (logging of the result without showing the result/error to the operator). Note, that the slap classifier is only required for 4 finger slaps. Other acquisitions currently do not require the corresponding FM.

a. If the result of the classification concludes that the acquired slap mismatches the expected slap, an error SHALL be reported.

b. If the result of the classification concludes that the acquired slap matches the expected slap, no error SHALL be reported.

If the quality check of the third capture attempt fails (counter i is set to 3), the best of the captured slaps SHALL be identified according to the corresponding QA Function Module and temporarily stored along with corresponding information.

The process SHALL be supervised by an operator.

At the end of the process the operator decides on one of the three options:

1. Use the acquired slap.

2. Recapture the current slap. The counter will be reset to i = 1.

3. Restart the total slap acquisition workflow.

2 For Volume ARE, this is only RECOMMENDED.

<!-- page: 14 -->

![Figure](images/image_000006_d6873b3b6078a03d.png)

# 3.3. PAP ACQ-FP4141-SV-2: Supervised Acquisition 4-1-4-1 for Enrolment without Fall-back Single Finger Acquisition

▶ Figure 3.4 depicts the acquisition process for 4-1-4-1 the enrolment scenarios. Note, that the ▶PAP Task ACQ-FPS-SV-2: Capture Slap Supervised without Fall-back Single Finger Acquisition is used here. The 4-1-4-1 sequence is described in detail subsequently:

1. capture right hand: index finger, middle finger, ring finger, little finger

2. capture right hand: thumb

3. capture left hand: index finger, middle finger, ring finger, little finger

4. capture left hand: thumb

The process SHALL be supervised by an operator.

![Figure 3.3. Partial Application Process Task "Capture Slap Supervised without Fall-back Single Finger Acquisition"](images/image_000007_04a4d10f721a79ce.png)

*Figure 3.3. Partial Application Process Task "Capture Slap Supervised without Fall-back Single Finger Acquisition"*

<!-- page: 15 -->

# 3.3.1. PAP Task ACQ-FPS-SV-2: Capture Slap Supervised without Fall-back Single Finger Acquisition

▶Figure 3.3 depicts the basic process for a plain supervised slap capture. A plain slap capture can be part of more complex acquisition processes, e.g. a ten finger acquisition by the 4-1-4-1 capture sequence. The plain slap capture is subsequently described in detail. The QA is conducted according to the requirements of the applicable ▶FM Category Quality Assessment.

1. The counter variable for the number of attempts for capturing the current slap SHALL be initialized as i = 1.

2. The slap image SHALL be retrieved from hardware. While the image is retrieved from hardware, PAD SHALL be performed. Note: The operator SHALL have the option to manually conduct the capture of slap(s).

3. The fingerprints SHALL be segmented and each SHALL be quality assessed.

a. In case the quality of the fingerprints meets the quality requirements defined in the corresponding QA FM, the captured slap and the set of segmented fingerprints and parameter data (e.g. quality values) SHALL be temporarily stored.

b. In case the quality requirements for one or more fingerprints of the slap are not met, the capture SHALL be repeated up to two times (i.e. the acquisition of a single slap consists of a maximum of three capture attempts). The counter SHALL be set to  $ i = i + 1 $ .

4. A uniqueness check SHALL be conducted for the captured slap image to detect the capture of wrong fingers, e.g. due to interchanged hands or multiple acquisition of the same hand or finger. Note, that it is RECOMMENDED to conduct the uniqueness check as early as possible after a fingerprint image is available.

a. In case

- the comparison of any fingerprint of the current slap with any previously accepted fingerprint of a previous slap or

- the comparison of a fingerprint of the current slap with another finger print of the current slap is successful, the uniqueness check SHALL show a warning.

b. In case the comparisons of all fingers of the current slap with all fingers of previous slaps are not successful, the uniqueness check SHALL report no error.

5. Generally, a slap classifier SHALL $ ^{3} $ be used for the captured slap image to detect the capture of the wrong slap. It SHALL be configurable to switch the classifier off or in evaluation mode (logging of the result without showing the result/error to the operator). Note, that the slap classifier is only required for 4 finger slaps. Other acquisitions currently do not require the corresponding FM.

a. If the result of the classification concludes that the acquired slap mismatches the expected slap, an error SHALL be reported.

b. If the result of the classification concludes that the acquired slap matches the expected slap, no error SHALL be reported.

If the quality check of the third capture attempt fails (counter i is set to 3), the best of the captured slaps SHALL be identified according to the corresponding QA Function Module and temporarily stored along with corresponding information.

The process SHALL be supervised by an operator.

At the end of the process the operator decides on one of the three options:

1. Use the acquired slap.

3 For Volume ARE, this is only RECOMMENDED.

<!-- page: 16 -->

2. Recapture the current slap. The counter will be reset to i = 1.

3. Restart the total slap acquisition workflow.

![Figure](images/image_000008_8b63ad403270e53a.png)

## 3.4. PAP ACQ-FP10R-SV-1: Ten Finger Rolled Supervised Acquisition for Enrolment

▶ Figure 3.6 depicts the acquisition process for ten rolled fingers. Note, that the ▶PAP Task ACQ-FPR-1: Capture Rolled Fingerprint is used here. The sequence is described in detail subsequently:

1. The permanently and temporarily missing fingers are selected.

2. Each available finger is captured according to "Capture Rolled Fingerprint" process. In case the finger to be captured is permanently or temporarily missing (e.g. due to injury) or unable to be captured, the current capture is skipped.

When all available fingers have been captured, the process finishes.

![Figure 3.5. Partial Application Process Task "Capture Slap Supervised without Fall-back Single Finger Acquisition"](images/image_000009_cc86356b0769c7fd.png)

*Figure 3.5. Partial Application Process Task "Capture Slap Supervised without Fall-back Single Finger Acquisition"*

### 3.4.1. PAP Task ACQ-FPR-1: Capture Rolled Fingerprint

▶Figure 3.7 defines the basic sequence for a rolled fingerprint capture. The basic sequence for a rolled fingerprint capture can be part of more complex acquisition processes, e.g. a ten finger rolled acquisition. The basic sequence for a rolled fingerprint capture is described in detail subsequently. The QA is conducted according to the requirements of the applicable ▶Section 4.4.

<!-- page: 17 -->

1. The counter variable for the number of attempts for capturing is initialized as i = 1.

2. The finger SHALL be placed on the fingerprint sensor with the guidance of the operator.

3. The rolled fingerprint images is retrieved from the acquisition hardware.

4. If the hardware reports an issue of the rolling process, the capture SHALL be repeated if i < 3. i is increased by 1.

5. If no hardware reported issue was found, QA SHALL ensure proper quality of the captured fingerprint.

a. In case the quality of the fingerprint meets the quality requirements defined in the corresponding QA Function Module, the captured fingerprint and parameter data (e.g. quality values) are temporarily stored and the capture of the current finger finishes.

b. In case the quality requirements of the rolled fingerprint is not met, the capture SHALL be repeated if i < 3. i is increased by 1.

6. A uniqueness check SHALL be conducted for the captured fingerprint image to detect the capture of wrong fingers, e.g. due to interchanged hands or multiple acquisition of the same hand or finger. Note: It is RECOMMENDED to conduct the uniqueness check as early as possible after a fingerprint image is available.

a. In case the comparison of the current fingerprint with any previously captured fingerprint is successful, the uniqueness check SHALL report an alert.

b. In case the comparison of the current fingerprint with any previously captured fingerprint is not successful, the uniqueness check SHALL NOT report an alert.

7. A control verification SHALL be conducted for each captured rolled image. Therefore, plain control slaps have to be captured in a workflow upfront. Note, it is RECOMMENDED to conduct the control verification as early as possible after a fingerprint image is available.

a. In case the comparison of the rolled finger and its corresponding plain finger is successful, the control verification is considered successful.

b. In case the comparison of the rolled finger and its plain finger is not successful and the rolled finger is successfully compared with any other plain finger, the control verification is considered not successful.

c. In case no successful comparison of the rolled finger and any plain finger occurs, the control verification is considered undetermined.

8. The capture SHALL be repeated up to two times because of hardware reported issues of the rolling process or quality issues. The operator SHALL be allowed to capture additional images if after the third attempt no fingerprint without hardware reported issue and sufficient quality was conducted.

If the quality check of the third capture attempt fails or the hardware reported an issue of the rolling process, the best of the previously captured images is identified according to the corresponding QA Function Module and temporarily stored along with corresponding information.

<!-- page: 18 -->

![Figure](images/image_000010_2a16a68a0440b1d0.png)

<!-- page: 19 -->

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

### 4.1.2. FM AH-FP-ALL

This Function Module describes requirements for high quality fingerprint scanners (single finger and multi finger). In this set of requirements, one of the following certification SHALL be used:

- FBI/CJIS Image Quality Specifications from Electronic Biometric Transmission Specification (EBTS) Appendix F [BIB_EBTS/F]

- FBI/CJIS Biometric Specifications, Personal Identity Verification (PIV) Image Quality Specification for Single Finger Capture Devices [BIB_PIV]

Note, that the FBI certification allows for multiple types of fingerprint scanners e.g. capacitive and optical fingerprint scanners.

#### 4.1.2.1. Requirements

For the acquisition of the fingerprints, only devices are permitted which meet the following requirements (in analogy to [BIB_EBTS/F] and [BIB_PIV]).

- Multi fingerprint scanners SHALL be certified according to [BIB_EBTS/F] and the respective certificate SHALL be at hand.

- Single fingerprint scanners SHALL be certified according to [BIB_EBTS/F] or [BIB_PIV] and the respective certificate SHALL be at hand.

<!-- page: 20 -->

- For single singer scanners, a capturing area of at minimum 16 mm width and 20 mm height is REQUIRED (deviating from table F 1 in [BIB_EBTS/F]).

- The certificate according to [BIB_EBTS/F] or [BIB_PIV] SHOULD NOT be older than 5 years in order to ensure proper actuality. The certificate SHALL NOT be older than a maximum of 10 years.

## 4.1.3. FM AH-FP-OPT

This Function Module describes the requirements for optical high quality fingerprint scanners (single finger and multi finger).

### 4.1.3.1. Requirements

- For the acquisition of the fingerprints, optical sensors using the principal of frustrated total reflection or direct contact (the imaging system is the sensor surface, typically separated by a transparent protection layer) according to the certification requirements of [BIB_ISO_FINGER] (especially this means a resolution of 500 ppi or 1000 ppi) SHALL be used exclusively.

- For the acquisition of the fingerprints, only devices are permitted which meet the following requirements (in analogy to [BIB_EBTS/F]). Notwithstanding, a capturing area of at minimum 16 mm width and 20 mm height is REQUIRED (deviating from table F 1 in [BIB_EBTS/F]) for single finger scanners.

### 4.1.3.1.1. Grey Scale Linearity

When measuring a stepped series of uniform target reflectance patches ("step tablet") that substantially covers the scanner's grey range, the average value of each patch SHALL be within 7.65 grey levels of a linear, least squares regression line fitted between target reflectance patch values (independent variable) and scanner output grey levels of 8 bit resolution (dependent variable).

### 4.1.3.1.2. Resolution and Geometrical Accuracy

Resolution: The scanner's final output fingerprint image SHALL have a resolution, in both sensor detector row and column directions, in the range:  $ (R - 0.01R) $  to  $ (R + 0.01R) $ . The magnitude of R is either 500 ppi or 1000 ppi; a scanner MAY be certified at either one or both of these resolution levels. The scanner's true optical resolution SHALL be greater than or equal to R.

Across-Bar geometric accuracy: When scanning a 1.0 cy/mm, multiple parallel bar target, in both vertical bar and horizontal bar orientations, the absolute value of the difference (D) between the actual distance across parallel target bars (X), and the corresponding distance measured in the image (Y) SHALL NOT exceed the following values for at least 99 % of the tested cases in each print block measurement area and in each of the two directions:

• for 500 ppi scanners:

$$
D \leq 0. 0 0 0 7, \text {   for   } 0. 0 0 <   X \leq 0. 0 7 \text {   and   }
$$

$$
D \leq 0. 0 1 X, \text {   for   } 0. 0 7 \leq X \leq 1. 5 0
$$

• for 1000 ppi scanners:

$$
D \leq 0. 0 0 0 5, \text {   for   } 0. 0 0 <   X \leq 0. 0 7 \text {   and   }
$$

$$
D \leq 0. 0 0 7 1 X, \text {   for   } 0. 0 7 \leq X \leq 1. 5 0
$$

where  $ D = |Y - X| $ , X = actual target distance, Y = measured image distance (D, X, Y are in inches).

Along-Bar geometric accuracy: When scanning a 1.0 cy/mm, multiple parallel bar target, in both vertical bar and horizontal bar orientations, the maximum difference in the horizontal or vertical direction, respectively, between the locations of any two points within a 1.5 inch segment of a given bar image, SHALL be less than 0.016 inches for at least 99 % of the tested cases in each print block measurement area and in each of the two orthogonal directions.

<!-- page: 21 -->

# 4.1.3.1.3. Contrast Transfer Function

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

<table><tr><td>Frequency [cy/mm]</td><td>Minimum Modulation for 500 ppi scanners</td><td>Minimum Modulation for 1000 ppi scanners</td><td>Maximum Modulation</td></tr><tr><td>1.0</td><td>0.948</td><td>0.957</td><td>1.05</td></tr><tr><td>2.0</td><td>0.869</td><td>0.904</td><td>1.05</td></tr><tr><td>3.0</td><td>0.791</td><td>0.854</td><td>1.05</td></tr><tr><td>4.0</td><td>0.713</td><td>0.805</td><td>1.05</td></tr><tr><td>5.0</td><td>0.636</td><td>0.760</td><td>1.05</td></tr><tr><td>6.0</td><td>0.559</td><td>0.716</td><td>1.05</td></tr><tr><td>7.0</td><td>0.483</td><td>0.675</td><td>1.05</td></tr><tr><td>8.0</td><td>0.408</td><td>0.636</td><td>1.05</td></tr><tr><td>9.0</td><td>0.333</td><td>0.598</td><td>1.05</td></tr><tr><td>10.0</td><td>0.259</td><td>0.563</td><td>1.05</td></tr><tr><td>12.0</td><td>---</td><td>0.497</td><td>1.05</td></tr><tr><td>14.0</td><td>---</td><td>0.437</td><td>1.05</td></tr><tr><td>16.0</td><td>---</td><td>0.382</td><td>1.05</td></tr><tr><td>18.0</td><td>---</td><td>0.332</td><td>1.05</td></tr><tr><td>20.0</td><td>---</td><td>0.284</td><td>1.05</td></tr></table>

Table 4.1 Minimum and Maximum Modulation

## 4.1.3.1.4. Signal-to-Noise Ratio and the Grey-Level Uniformity

The white signal-to-noise ratio (SNR) and black SNR SHALL each be greater than or equal to 125.0, in at least 97 % of respective cases, within each measurement area.

The grey level uniformity is defined for the three following cases:

<!-- page: 22 -->

- Adjacent row, column uniformity: At least 99 % of the average grey levels between every two adjacent quarter-inch long rows and 99 % between every two adjacent quarter-inch long columns, within each imaged area, SHALL NOT differ by more than 1.0 grey levels when scanning a uniform low reflectance target, and SHALL NOT differ by more than 2.0 grey levels when scanning a uniform high reflectance target.

- Pixel to pixel uniformity: For at least 99.9 % of all pixels within every independent 0.25 inch by 0.25 inch area located within each imaged area, individual pixel's grey level SHALL NOT vary from the average by more than 22.0 grey levels, when scanning a uniform high reflectance target, and SHALL NOT vary from the average by more than 8.0 grey levels, when scanning a uniform low reflectance target.

- Small area uniformity: For every two independent 0.25 inch by 0.25 inch areas located within each imaged area, the average grey levels of the two areas SHALL NOT differ by more than 12.0 grey levels when scanning a uniform high reflectance target, and SHALL NOT differ by more than 3.0 grey levels when scanning a uniform low reflectance target.

## 4.1.3.1.5. Grey Scale Range of Fingerprint Images

A fingerprint scanner operating at 500 ppi or 1000 ppi, SHALL perform the following sets of live scans:

- For a standard roll and plain finger live scanner: capture a complete set of fingerprints from each of 10 subjects; i.e. 10 rolls (all 5 fingers from each hand), 2 plain thumb impressions, and 2 plain 4-finger impressions.

- For a palm scanner component of a live scan system: capture left and right palms from each of 10 subjects.

- For an identification flat live scanner: capture left and right 4-finger plain impressions and dual thumb plain impressions from each of 10 subjects.

Within the histogram of each image all grey values with at least 5 Pixels in this image are counted. The histogram SHALL show no break and no other artefact. At least 80 % of the captured individual fingerprint images SHALL have a grey scale dynamic range of at least 200 grey levels, and at least 99% SHALL have a dynamic range of at least 128 grey levels.

## 4.2. FM Category Acquisition Software

The Function Module category Acquisition Software (AS) contains all functionality regarding image processing for biometric purposes. Therefore, these Function Modules usually contains device driver software for the acquisition hardware or, in general, software that is very close to the physical hardware such as firmware. Furthermore, colour management and image enhancement mechanisms are part of this software layer.

## 4.2.1. FM AS-FI-DC

This Function Module describes the requirements and interfaces for acquisition software used for facial image cameras in order to obtain digitised images.

## 4.2.1.1. Requirements

- In regard to the application scenario an adequate resolution of the camera SHALL be chosen to acquire a facial image of at least 1200 x 1600 pixels with an inter eye distance of at least 120 pixels.

- The images SHALL be captured and stored in colour (24 bit RGB). Note, this requirement is OPTIONAL for scenarios where only a facial verification is performed.

- In normal mode of operation, no compression artefacts SHALL be detectable in the image.

## 4.2.1.2. Recommendations

- The image data SHOULD be provided without any compression or with lossless compression. If the acquisition device does not support a lossless mode, the image MAY alternatively be provided with the minimal level of compression possible.

<!-- page: 23 -->

- Acquisition software that supports calibration procedures for the respective digital camera SHOULD be used (in particular colour management).

## 4.2.2. FM AS-FP-ROLL

This Function Module describes the requirements and interfaces for Acquisition Software for scanners supporting rolled fingerprint capture.

### 4.2.2.1. Requirements

The acquisition software SHALL support the acquisition of rolled fingerprints. Therefore, the following requirements apply:

1. The captured fingerprint image SHALL depict the fingerprint from nail to nail.

2. The captured fingerprint image SHALL depict a faithful reproduction of the fingerprint, especially in the areas where the rolled fingerprint overlaps with the corresponding plain print.

3. Uniform Depiction

a. The captured fingerprint image SHALL NOT depict visible distortion or interruptions.

b. The captured fingerprint image SHALL NOT depict puzzle effects such that parts of the fingerprint image are displaced from their actual position.

4. Clear Depiction

a. The captured fingerprint image SHALL clearly depict friction ridges and ridge pattern.

b. The captured fingerprint image SHALL NOT depict blurring and smearing. Blurring and also smearing SHALL be detected by the acquisition software. If any blurring or smearing is detected, a warning SHALL be shown to the operator. The acquisition software SHALL NOT perform any correction concerning the blurring and smearing.

c. If features exists for the given fingerprint:

i. The captured fingerprint image SHALL clearly depict features.

ii. If loop features exists for the given fingerprint: The captured fingerprint image SHALL clearly depict loop features (core and delta).

d. The captured fingerprint image SHALL clearly depict existing features at the border zone of the image.

5. Complete Fingerprint

a. The captured fingerprint image SHALL depict the fingerprint's upper part.

b. The captured fingerprint image SHALL depict the fingerprint's core area with ridge lines.

c. If delta features exists for the given fingerprint: The captured fingerprint image SHALL depict the fingerprints delta features.

d. The captured fingerprint image SHALL depict the fingerprint's baseline (bottom area).

6. The captured fingerprint image SHALL be unrotated. Thus, the vertical axis of the fingerprint depicted in the captured image SHALL be in parallel with the fingerprint image's vertical axis.

7. The captured fingerprint image provided by Acquisition Software SHALL meet the criteria of fingerprints as described in [BIB_ISO_FINGER]. The requirements according to ▶Table 4.2 are MANDATORY.

8. The acquisition software SHALL detect and provide information about issues while rolling a finger which affect the quality of the captured fingerprint. Those information SHALL be considered as hardware reported issues in the capture process, see relevant PAP.

<!-- page: 24 -->

<table><tr><td>Setting Level</td><td>Scan Resolution Pixels/Centi-meter (ppcm)</td><td>Scan Resolution Pixels/Inch (ppi)</td><td>Pixel Depth (bits)</td><td>Dynamic Range (Grey Levels)</td><td>Certification</td></tr><tr><td>31</td><td>197</td><td>500</td><td>8</td><td>200</td><td>EFTS/F</td></tr><tr><td>41</td><td>394</td><td>1000</td><td>8</td><td>200</td><td>EFTS/F</td></tr></table>

Table 4.2 Image Acquisition Settings Levels

# 4.2.3. FM AS-FP-MF

This Function Module describes the requirements and interfaces for acquisition software for multi finger scanners.

## 4.2.3.1. Requirements

- The image provided by acquisition software SHALL meet the criteria of fingerprints as described in [BIB_ISO_FINGER]. The requirements according to the certification requirements of [BIB_ISO_FINGER] SHALL be met.

- For the acquisition process, a pre-qualification of the fingerprints to prefer high quality SHALL be used. The activation of the acquisition SHALL occur automatically. The capture SHOULD prefer the highest quality image of a sequence.

- This functionality MAY be part of the hardware firmware and MAY NOT be available as separate software component.

- The thresholds of the pre-qualification for performing a capture SHALL be documented by the vendor.

- If the acquisition software allows multiple thresholds for pre-qualification, it SHALL be configurable by the system administrator.

- In case further requirements demand for an export of the uncompressed fingerprint image data BMP SHALL be used as image format.

## 4.2.3.2. Recommendations

In order to prevent unwanted duplicate acquisitions of the same fingers or slaps, the software SHOULD start the acquisition process not before the fingers from a previous acquisition have been removed from the sensor surface.

# 4.2.4. FM AS-FP-SLP

This Function Module describes the requirements and interfaces for acquisition software for four finger slap scanners running in slap acquisition mode.

## 4.2.4.1. Requirements

- It SHALL be classified by software whether the left or right hand slap has been acquired. Thumb slap classification is NOT REQUIRED. This MAY be achieved by using the acquired fingerprint images or with the help of further sensors or images (e.g. surveillance) if available.

- The classification SHALL have a performance of at least 99% i.e. 99% of all left hand slaps SHALL be correctly classified as left hand slaps and 99% of all right hand slaps SHALL be correctly classified as right hand slaps.

- In case the classification can return more than two possible results, e.g. "left", "right", or "unknown", a classification threshold SHALL be configurable.

- It SHALL be configurable to switch the classification off or to only use the classification result information for evaluation purposes.

<!-- page: 25 -->

# 4.3. FM Category Biometric Image Processing

The Function Module Biometric Image Processing (BIP) provides the extraction of all relevant biometric information from the data which is provided by the acquisition hardware or the acquisition software layer. Thus, a proprietary data block is transformed to a digital image of a biometric characteristic. In general, specific image processing for biometric characteristics is addressed here.

## 4.3.1. FM BIP-FI-DC-HQ

This Function Module describes requirements and interfaces for Biometric Image Processing with respect to the output of digital cameras to obtain a high quality facial image that fulfils the ISO requirements.

### 4.3.1.1. General Requirements

As a result of the image processing of this module, a facial image SHALL be compliant to the requirements of full frontal images specified in [BIB_ISO_FACE]. The minimum distance between both eyes for capture positions of the applicant in the preferred area of the camera range SHALL be at least 120 pixel.

The image processing SHALL enclose cropping the facial image, resulting in images with a height/width ratio of 4:3. The general requirements for the image cropping in ▶Table 4.3 SHALL apply to all images if no dedicate requirements are defined for a given use case in this Function Module. If the image is smaller than described in ▶Table 4.3 it SHALL NOT be rescaled.

Depending on the requirements of the modules of ▶Section 4.12, multiple differently cropped versions of the image might be created at this step of image processing.

<table><tr><td>Criterion</td><td>Value</td><td>Unit</td></tr><tr><td>Image height</td><td>1600</td><td>Pixel</td></tr><tr><td>Image width</td><td>1200</td><td>Pixel</td></tr></table>

Table 4.3 Requirements for the Size of Facial Images

### 4.3.1.2. Requirements GSAT Transactions

Requirements in ▶Table 4.3 SHALL NOT apply for German Standard for AFIS Transactions Version 3 (GSAT3) transactions. The requirements in ▶Table 4.4 SHALL apply to images used in GSAT3 transactions. If the image is smaller than described in ▶Table 4.4 it SHALL NOT be rescaled.

Note, the requirements regarding the image resolution for GSAT3 transactions of ▶Table 4.4 MAY be outdated. If the current version of [BIB_GSAT3] requires a different resolution the image resolution of [BIB_GSAT3] SHALL be applied instead.

<table><tr><td>Criterion</td><td>Value</td><td>Unit</td></tr><tr><td>Image height</td><td>800</td><td>Pixel</td></tr><tr><td>Image width</td><td>600</td><td>Pixel</td></tr></table>

Table 4.4 Requirements for the Size of Facial Images in GSAT Transactions

### 4.3.1.3. Requirements on Printing

If the image is also used for printing to the target size of 45mm x 35mm, it SHALL be cropped equidistantly from the original 4:3 aspect ratio.

Note that for the purpose of biometric processing, the 45:35 image SHALL NOT be considered any further.

<!-- page: 26 -->

# 4.3.2. FM BIP-FP-APP

This Function Module describes requirements and interfaces for the biometric image processing to provide up to four single finger images for the subsequent reference storage or biometric comparison.

## 4.3.2.1. Requirements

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

## 4.4.1. FM QA-FI-PG

This Function Module describes requirements for a photo guideline that is used for Quality Assessment.

### 4.4.1.1. Recommendations

If the QA is to be performed by a person, visual tools like a photo guideline MAY be used for support.

If the visual check is conducted with the photo guideline, it always SHALL be done even if the checks with the photo template and/or the QA software will be performed afterwards. A recent picture is required according to [BIB_ISO_FACE].

If these basic criteria are not met, the image SHALL be rejected without any further checks by the software or the photo template.

In the case of the photo guideline, the following criteria SHALL be described, preferably using sample images for compliant and non compliant images (compare [BIB_ISO_FACE]):

- frontal pose

- neutral expression

- mouth closed

- eyes open

• no occlusion (glasses, hair, eye patch)

- eyes looking to the camera

• background uniformity (plainness, no textures, colour)

<!-- page: 27 -->

- no shadows

- no head coverings

• no further people / objects

• equally distributed lighting

• no shadows over the face

• no shadows in the eye sockets

- no hot spots on skin

• no effects from glasses

- correct exposure

- correct contrast

- focus and depth of field

- no unnatural colours

- no red eyes

## 4.4.2. FM QA-FI-GENERIC

This Function Module describes requirements and interfaces for software that is used for quality assessment of digital images to ensure compliance with [BIB_ISO_FACE].

### 4.4.2.1. Requirements

#### 4.4.2.1.1. General Requirements

The QA module is used for the software-based automatic check of the conformance of the picture to [BIB_ISO_FACE] after the digitisation. Thereby, the geometric properties of the picture as well as the digital parameters of the image are analysed and rated.

The standard which is relevant for the quality of facial images [BIB_ISO_FACE] hierarchically describes requirements for the facial images. In the following, full frontal images are expected.

The QA module SHALL analyse and evaluate all of the quality criteria listed in ▶Table 4.5. For the criteria marked with "M", the quality values SHALL be provided while quality values for the criteria marked with "O" MAY be provided in the defined format according to the respective criteria.

A criterion is fulfilled if its calculated value is in the given threshold boundaries.

Based on the results of all provided quality criteria the QA module SHALL reject or approve the picture. The total result is true if every single quality criteria is fulfilled.

The QA module SHALL provide an interface for conformance testing where a single image (JPEG or JPEG2000 encoded) can be processed and the calculated values and configuration data are returned. The image type to process depends on the image type requirements of the application profile to implement.

The QA module SHOULD operate on cropped images retrieved from the image processing according to ▶FM Category Biometric Image Processing.

<table><tr><td>ID</td><td>Criterion</td><td>ISO-Ref., compare [BIB_ISO_FACE]</td><td>Mandatory / Optional</td><td>Unit/Range</td></tr><tr><td colspan="5">Pose of the head</td></tr><tr><td>1.1</td><td>Yaw, neck axis</td><td>7.2.2</td><td>O</td><td>Degrees</td></tr><tr><td>1.2</td><td>Pitch, ear axis</td><td>7.2.2</td><td>O</td><td>Degrees</td></tr></table>

<!-- page: 28 -->

<table><tr><td>ID</td><td>Criterion</td><td>ISO-Ref., compare [BIB_ISO_FACE]</td><td>Mandatory / Optional</td><td>Unit/Range</td></tr><tr><td>1.3</td><td>Roll, nose axis</td><td>7.2.2</td><td>M</td><td>Degrees</td></tr><tr><td colspan="5">Facial expression</td></tr><tr><td>2.1</td><td>Neutral expression</td><td>7.2.3</td><td>O</td><td>Arbitrary units</td></tr><tr><td>2.2</td><td>Mouth closed</td><td>7.2.3</td><td>M</td><td>Arbitrary units</td></tr><tr><td>2.3</td><td>No raised eyebrows</td><td>7.2.3</td><td>O</td><td>Arbitrary units</td></tr><tr><td colspan="5">Eyes</td></tr><tr><td>3.1</td><td>Eyes open</td><td>7.2.3</td><td>O</td><td>Arbitrary units</td></tr><tr><td>3.2</td><td>No occlusion (glasses, hair, eye patch)</td><td>7.2.11 7.2.12</td><td>O</td><td>Arbitrary units</td></tr><tr><td>3.3</td><td>Eyes looking to the camera</td><td>7.2.3</td><td>O</td><td>Arbitrary units</td></tr><tr><td colspan="5">Background</td></tr><tr><td>4.1</td><td>Uniformity (plainness, no textures, colour)</td><td>7.2.6 A.2.4.3</td><td>O</td><td>Arbitrary units</td></tr><tr><td>4.2</td><td>No shadows</td><td>7.2.6 A.2.4.2</td><td>O</td><td>Arbitrary units</td></tr><tr><td>4.3</td><td>No further people / objects</td><td>7.2.4 A2.3</td><td>O</td><td>Arbitrary units</td></tr><tr><td colspan="5">Geometry</td></tr><tr><td>5.1</td><td>Image height</td><td>8.3.5 A.3.1.1 A.3.2.1</td><td>M</td><td>In pixel</td></tr><tr><td>5.2</td><td>Image width</td><td>8.3.4 A.3.1.1 A.3.2.1</td><td>M</td><td>In pixel</td></tr><tr><td>5.3</td><td>Ratio: Head width / image width</td><td>8.3.4</td><td>M</td><td>As ratio between 0 and 1</td></tr><tr><td>5.4</td><td>Ratio: Head height / image height</td><td>8.3.5</td><td>M</td><td>As ratio between 0 and 1</td></tr><tr><td>5.5</td><td>Vertical position of the face</td><td>8.3.3</td><td>M</td><td>As ratio between 0 and 1</td></tr><tr><td>5.6</td><td>Horizontally centred face</td><td>8.3.2</td><td>M</td><td>As ratio between 0 and 1</td></tr><tr><td>5.7</td><td>Eye distance</td><td>8.4.1 A3.1.1</td><td>M</td><td>In pixel</td></tr><tr><td colspan="5">Subject lighting</td></tr><tr><td>6.1</td><td>Equally distributed lighting</td><td>7.2.7</td><td>O</td><td>Arbitrary units</td></tr><tr><td>6.2</td><td>No shadows over the face nor in the eye-so-ckets</td><td>7.2.8 7.2.9</td><td>O</td><td>Arbitrary units</td></tr><tr><td>6.3</td><td>No hot spots on skin</td><td>7.2.10</td><td>O</td><td>Arbitrary units</td></tr><tr><td>6.4</td><td>No effects on glasses</td><td>7.2.11</td><td>O</td><td>Arbitrary units</td></tr><tr><td colspan="5">Photographic requirements</td></tr><tr><td>7.1</td><td>Proper exposure</td><td>7.3.2</td><td>M</td><td>Arbitrary units</td></tr><tr><td>7.2</td><td>Focus and depth of field</td><td>7.3.3</td><td>M</td><td>Arbitrary units</td></tr><tr><td>7.3</td><td>No unnatural colours</td><td>7.3.4</td><td>O</td><td>Arbitrary units</td></tr><tr><td>7.4</td><td>No red eyes</td><td>7.3.4</td><td>O</td><td>Arbitrary units</td></tr></table>

<!-- page: 29 -->

<table><tr><td>ID</td><td>Criterion</td><td>ISO-Ref., compare [BIB_ISO_FACE]</td><td>Mandatory / Optional</td><td>Unit/Range</td></tr><tr><td>7.5</td><td>Colour space</td><td>7.4.2.3</td><td>M</td><td>According to [BIB_ISO_FACE] using Decimal notation (e.g. &quot;1&quot; for RGB-24bit, &quot;2&quot; for YUV422 or &quot;3&quot; for 8bit-grey scale and &quot;0&quot; for unknown or errors)</td></tr><tr><td>7.6</td><td>Grey scale density and colour saturation</td><td>7.4.2.1 7.4.2.2</td><td>M</td><td>Counted numbers of intensity values existing within the image</td></tr></table>

Table 4.5 Mapping of Relevant Quality Criteria

# 4.4.2.1.2. Requirements Identification of the Best Capture

When multiple captures of facial images and their corresponding set of quality metrics are passed, the best capture of the captures SHALL be identified as described in the following:

1. If exactly one facial image conforms to more mandatory criteria than all other images, this image is chosen.

2. If more than one image is conform to most mandatory criteria than all other images, the most recent image among the facial images fulfilling the most criteria SHALL be chosen. If no timestamp is available, a random selection SHALL be applied among the facial images fulfilling the most criteria.

# 4.4.3. FM QA-FI-ARE

This Function Module describes requirements and interfaces for software that is used for quality assessment of digital images within the context of alien register enrolment to ensure compliance with [BIB_ISO_FACE].

## 4.4.3.1. Requirements

The threshold requirements of ▶Table 4.6 SHALL be in place within the context of alien register enrolment. These thresholds relate to the generic quality criteria of ▶FM QA-FI-GENERIC.

<table><tr><td>ID</td><td>Criterion</td><td>Minimum</td><td>Maximum</td><td>Unit/Range</td></tr><tr><td colspan="5">Image ratio 4:3 (Image height / image width)</td></tr><tr><td>1.1</td><td>Yaw, neck axis</td><td>-5</td><td>5</td><td>Degrees</td></tr><tr><td>1.2</td><td>Pitch, ear axis</td><td>-5</td><td>5</td><td>Degrees</td></tr><tr><td>1.3</td><td>Roll, nose axis</td><td>-8</td><td>8</td><td>Degrees</td></tr><tr><td>5.1</td><td>Image height</td><td>800</td><td>1600</td><td>In pixel</td></tr><tr><td>5.2</td><td>Image width</td><td>600</td><td>1200</td><td>In pixel</td></tr><tr><td>5.3</td><td>Ratio: Head width / image width</td><td>0,5</td><td>0,75</td><td>As ratio between 0 and 1</td></tr><tr><td>5.4</td><td>Ratio: Head height / image height</td><td>0,6</td><td>0,9</td><td>As ratio between 0 and 1</td></tr><tr><td>5.5</td><td>Vertical position of the face</td><td>0,3</td><td>0,5</td><td>As ratio between 0 and 1</td></tr><tr><td>5.6</td><td>Horizontally centred face</td><td>0,45</td><td>0,55</td><td>As ratio between 0 and 1</td></tr><tr><td>5.7</td><td>Eye distance</td><td>120</td><td>-</td><td>In pixel</td></tr><tr><td>7.5</td><td>Colour space</td><td>-</td><td>-</td><td>According to [BIB_ISO_FACE] using Decimal notation (e.g. &quot;1&quot; for RGB-24bit, &quot;2&quot; for YUV422 or &quot;3&quot; for 8bit-grey scale and &quot;0&quot; for unknown or errors)</td></tr></table>

Table 4.6 Quality Threshold Requirements for Facial Images for Alien Register Enrolment

<!-- page: 30 -->

Please note, that for criterion 7.5 (Colour space) there still might be facial images from CIR that are greyscale images.

## 4.4.4. FM QA-FP-APP

This Function Module describes requirements for the quality assessment of plain or rolled fingerprints including quality assessment of single fingerprint, respectively slap and selection of the best quality image out of multiple instances.

### 4.4.4.1. Requirements

#### 4.4.4.1.1. Quality Algorithm

As quality algorithm, the latest version of NIST Fingerprint Image Quality 2 (NFIQ2) [BIB_NFIQ2] SHALL be used, and therefore, images with 1000 ppi SHALL be resampled to 500 ppi before application of NFIQ2. Note, that the resampled image SHALL be used for NFIQ2 only. As resulting quality value, the output value of NFIQ2 in the integer range of [0,100] SHALL be used. In the case of failure, the returned error code 255 indicates that a computation was not successful and the resulting quality value SHALL be returned as the result, as described in ▶Section 4.11.1.

#### 4.4.4.1.2. Quality Evaluation Process for a Slap or Single Fingerprint

In case a single captured fingerprint, respectively slap is passed, the QA SHALL be performed as described in the following. Beforehand, the fingerprints of the passed capture SHALL be segmented (considering missing fingers). Note, that in verification applications, a QA is not conducted. Thus, every slap capture is considered sufficient and no thresholds are specified here. Skipping the QA is expected to accelerate the overall process. OPTIONALLY, a QA can be performed.

1. For each segmented fingerprint  $ F_{A,j} $  of a passed capture A, a quality value  $ Q_{A,j} $  is calculated with  $ j \in 1, \ldots, 10 $  (up to 4 fingers in one slap) representing the specific finger code according to [BIB_ISO_FIN-GER].

2. The resulting quality value is compared with the defined threshold  $ TH_{j} $  for this finger. The application specific thresholds as defined in the following section apply.

3. In case all of the fingerprint qualities reach the specified threshold (i.e.  $ \forall j, Q_{A,j} \geq TH_{j} $ ), the boolean information b = 1 indicates a successful capture.

4. In case one or more fingerprints do not reach the threshold (i.e.  $ \exists j, Q_{A,j} < TH_{j} $ ), the boolean information b = 0 indicates insufficient quality of the capture.

5. For the segmented fingerprint  $ F_{A,j} $  the corresponding parameter set  $ P_{A,j} $  is compiled and returned.

6. As a result of the QA process, the following values are returned to the calling process:

a. the boolean information b

b. the parameter set  $ P_{A} = Q_{A,j}, \ldots, Q_{A,l} $  with  $ j, l \in 1, \ldots, 10 $  representing the specific finger code

#### 4.4.4.1.3. Identification of the Best Capture out of Multiple Captures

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

## 4.4.4.1.4. Thresholds for Plain Fingerprints for Enrolment Purposes

The following thresholds as indicated in ▶Table 4.7 apply when fingerprints are captured plain for enrolment purposes. Note, the thresholds in ▶Table 4.7 do not apply to plain captured fingerprint in enrolment scenarios where the plain fingerprints are captured for control purpose of rolled fingerprints. In that case, thresholds as indicated in ▶Table 4.8 apply for the plain fingerprints.

<!-- page: 32 -->

<table><tr><td>Finger Position</td><td>Finger Code</td><td>NFIQ2 Threshold</td></tr><tr><td>Right thumb</td><td>1</td><td>30</td></tr><tr><td>Right index finger</td><td>2</td><td>30</td></tr><tr><td>Right middle finger</td><td>3</td><td>20</td></tr><tr><td>Right ring finger</td><td>4</td><td>10</td></tr><tr><td>Right little finger</td><td>5</td><td>10</td></tr><tr><td>Left thumb</td><td>6</td><td>30</td></tr><tr><td>Left index finger</td><td>7</td><td>30</td></tr><tr><td>Left middle finger</td><td>8</td><td>20</td></tr><tr><td>Left ring finger</td><td>9</td><td>10</td></tr><tr><td>Left little finger</td><td>10</td><td>10</td></tr></table>

Table 4.7 Thresholds for Plain Fingerprints for Enrolment Purposes

# 4.4.4.1.5. Thresholds for Plain Control Fingerprints and Fingerprints used for Identification Searches

The following thresholds as indicated in ▶Table 4.8 apply when fingerprints are captured plain for the purpose of control slaps (used for comparison with rolled prints) or for use in identification searches. Note, the thresholds in ▶Table 4.8 do apply to plain captured fingerprint in enrolment scenarios where the plain fingerprints are captured for control purpose of rolled fingerprints.

<table><tr><td>Finger Position</td><td>Finger Code</td><td>NFIQ2 Threshold</td></tr><tr><td>Right thumb</td><td>1</td><td>20</td></tr><tr><td>Right index finger</td><td>2</td><td>20</td></tr><tr><td>Right middle finger</td><td>3</td><td>20</td></tr><tr><td>Right ring finger</td><td>4</td><td>10</td></tr><tr><td>Right little finger</td><td>5</td><td>10</td></tr><tr><td>Left thumb</td><td>6</td><td>20</td></tr><tr><td>Left index finger</td><td>7</td><td>20</td></tr><tr><td>Left middle finger</td><td>8</td><td>20</td></tr><tr><td>Left ring finger</td><td>9</td><td>10</td></tr><tr><td>Left little finger</td><td>10</td><td>10</td></tr></table>

Table 4.8 Thresholds for Plain Control /Identification Fingerprints

# 4.4.4.1.6. Thresholds for Rolled Fingerprints

The following thresholds as indicated in ▶Table 4.9 apply when fingerprints are captured rolled for enrolment purposes.

<table><tr><td>Finger Position</td><td>Finger Code</td><td>NFIQ2 Threshold</td></tr><tr><td>Right thumb</td><td>1</td><td>20</td></tr><tr><td>Right index finger</td><td>2</td><td>15</td></tr><tr><td>Right middle finger</td><td>3</td><td>15</td></tr><tr><td>Right ring finger</td><td>4</td><td>10</td></tr></table>

<!-- page: 33 -->

<table><tr><td>Finger Position</td><td>Finger Code</td><td>NFIQ2 Threshold</td></tr><tr><td>Right little finger</td><td>5</td><td>5</td></tr><tr><td>Left thumb</td><td>6</td><td>20</td></tr><tr><td>Left index finger</td><td>7</td><td>15</td></tr><tr><td>Left middle finger</td><td>8</td><td>15</td></tr><tr><td>Left ring finger</td><td>9</td><td>10</td></tr><tr><td>Left little finger</td><td>10</td><td>5</td></tr></table>

Table 4.9 Thresholds for Rolled Fingerprints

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

## 4.5.1.1.3. Maintenance Requirements

As new technologies and new attack mechanisms are developed over time, the PAD subsystem SHALL be updated and checked whenever necessary, so it stays capable against old and new attacks and attack types.

### 4.5.1.1.4. Certification Requirements

To ensure comparable performance of presentation attack detection subsystems, the system SHALL be certified either under the Common Criteria Agreement according to one of following Protection Profiles:

• BSI-CC-PP-0063-2010: Fingerprint Spoof Detection Protection Profile (FSDPP)

- BSI-CC-PP-0062-2010: Fingerprint Spoof Detection Protection Profile based on Organisational Security Policies (FSDPP_OSP)

- BSI-CC-PP-0118-2022: Common Criteria Protection Profile - Biometric Mechanisms Protection Profile (BMPP), Version 2.0, base PP and at least the functional package PAD

or according to BSI TR-03122: Conformance Test Specification for Technical Guideline TR-03121 - Biometrics for Public Sector Applications, respectively this technical guideline. Note that the PAD certification according to BSI TR-03122 is preliminary and still subject to amendments. Anticipating certification under this Function Modul MAY only be realised with the permission of the Federal Ministry of the Interior and Community and upon consultation with the Federal Office for Information Security.

# 4.6. FM Category Compression

The objective of the Function Module Compression (COM) is to keep the biometric data within a feasible size without losing too much quality for a biometric verification or identification.

## 4.6.1. FM COM-FI-GENERIC

The following requirements are generic and apply to all FMs regarding compression of facial images.

### 4.6.1.1. Requirements

Multiple lossy compressions of the facial image data SHALL NOT take place with the exception of the initial capture by a digital camera whenever that camera does not support uncompressed image capture.

<!-- page: 35 -->

# 4.6.2. FM COM-FI-JPG

This Function Module describes requirements and interfaces for the compression of images using the JPEG format for reference storage.

## 4.6.2.1. Requirements

The compression method for facial images SHALL be JPEG (compare [BIB_ISO_10918-1]). The compression algorithm SHALL be parametrized in such a way that the application specific requirements as listed in ▶Table 4.10 are met by the resulting compressed image. Multiple lossy compressions SHALL NOT take place.

<table><tr><td>Minimum File Size</td><td>Recommended Compression Ratio</td><td>Maximum Compression Ratio</td></tr><tr><td colspan="3">Small size image (600x800 /622x800 pixel)</td></tr><tr><td>35 KiB</td><td>5:1</td><td>15:1</td></tr><tr><td colspan="3">Standard size image (1200x1600 / 1244x1600 pixel)</td></tr><tr><td>100 KiB</td><td>5:1</td><td>15:1</td></tr></table>

Table 4.10 Requirements to Compression Using JPEG Format

For conformance the implementation encapsulating the compression has to provide an interface that accepts predefined test data instead of performing the regular process.

# 4.6.3. FM COM-FP-WSQE

This Function Module describes requirements and interfaces for the compression of fingerprint images by Wavelet Scalar Quantisation (WSQ) method.

## 4.6.3.1. Requirements

WSQ SHALL be used as compression method for fingerprint images. A bit rate of 0.75 SHALL be used as compression parameter. This is equivalent to a compression factor of approximately  $ 1:15^{1} $  (according to [BIB_ISO_FINGER]). The implementation of the used WSQ algorithm SHALL be certified by the FBI and SHALL be referenced by the respective certificate number (coded in the WSQ header). The certified WSQ implementation SHALL be version 3.1 and SHALL base on NBIS Version 5.0. Multiple lossy compressions SHALL NOT take place.

If the resulting effective compression rate C does not fulfil the requirement of ▶Equation 4.3 for this particular case only a stronger or weaker compression C SHALL be used.

$$
1: 2 0 <   = C ^ {\prime} <   = 1: 1 0 \tag {4.3}
$$

Therefore, an iterative process SHALL be applied, which results in an image file with an effective compression rate within the defined range, refer to ▶Equation 4.3.

The effective compression rate SHALL be calculated by ▶Equation 4.4 where  $ S_{wsq} $  is the size in bytes of the resulting WSQ file and  $ S_{raw} $  is the size in bytes of the raw fingerprint image.

$$
C = \frac {S _ {w s q}}{S _ {r a w}} \tag {4.4}
$$

1 For estimation of compression factor it is allowed to crop to the minimum size containing the fingerprint defined if a sensor is used with a larger capturing area than this minimum.

<!-- page: 36 -->

# 4.7. FM Category Operation

Within the Function Module Operation (O), the working process is specified for the respective operator. All steps that have to be executed are described sequentially and in more detail. This also includes descriptions of how to proceed in error cases.

## 4.7.1. FM O-FI-ALL

This Function Module describes requirements to be observed by the operator who handles the facial image acquisition process. This includes the full working process.

### 4.7.1.1. Requirements

- If the software based QA rejects the image, the operator SHALL have the option to give a veto in order to release the image despite a negative software decision and vice versa.

- The operator SHALL be responsible for an adequate cleanliness of all capture hardware components.

### 4.7.1.2. Recommendations

OPTIONALLY, the operator can use the photo guideline.

## 4.7.2. FM O-FI-DC

This Function Module describes requirements to be observed by the operator who handles the facial image acquisition process with a digital camera.

### 4.7.2.1. Requirements

- The operator SHALL ensure that different environmental lighting conditions caused by direct or indirect sunlight and different seasons of the year SHALL NOT influence the proper and uniform lighting of the captured facial image.

- Direct and cross irradiation of lighting SHALL be avoided by the operator.

## 4.7.3. FM O-FP-ALL

This Function Module describes requirements to be observed by the operator who handles the acquisition process of fingerprint images.

### 4.7.3.1. Requirements

#### 4.7.3.1.1. Operation of Devices

- The operator SHALL be responsible for an adequate cleanliness of all capture hardware components. Fingerprint scanners SHALL be cleaned regularly to provide good probe images.

- The fingerprint scanner SHALL be regularly calibrated (e.g. once a day), if the used fingerprint scanner technology requires such a calibration. The operator SHALL ensure that the sensor platen is clean before calibration to reduce the risk of ghost images.

#### 4.7.3.1.2. Environmental Requirements

- The operator SHALL ensure that different environmental lighting conditions caused by direct or indirect sunlight and different seasons of the year SHALL NOT influence the scanner capture process.

- Direct and cross irradiation of lighting on the sensor platen SHALL be avoided completely.

<!-- page: 37 -->

# 4.8. FM Category User Interface

It is the task of the User Interface (UI) to display and visualise the respective information that is obtained from the underlying Function Modules.

## 4.8.1. FM UI-FI-OP

This Function Module describes requirements for the user interface of the software displaying the result of the quality assessment and verification (if performed) of facial images to the operator.

### 4.8.1.1. Requirements

The following SHALL be shown to the operator for the enrolment:

• displaying of the current evaluated picture

- displaying of all criteria evaluated with the current value and threshold as well as their relation: OK/NOK for every criterion

• displaying of the summarised result OK/NOK for the current picture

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

- The acquisition system SHALL show user guidance information to help the biometric subject with the correct positioning in front of the camera when one of the following conditions is met:

2 This is only the case if the application profile defines verification processes explicitly.

3 If no Function Module of the Application Profile to implement requires a feedback screen, there is no need to implement the requirements within this section.

<!-- page: 38 -->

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

- The indication of the quality level SHALL be displayed to the operator.

- The provision of the veto power for the operator SHALL be shown to the operator for the enrolment:

<!-- page: 39 -->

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

# 4.9. FM Category Reference Storage

The objective of the Function Module Reference Storage (REF) is to store biometric data in a way that it can be used for reference purposes later on.

## 4.9.1. FM REF-FP-ARE

This Function Module describes requirements how fingerprint images are stored as reference data within the context of the Application Arrival Document.

### 4.9.1.1. Requirements

The captured fingerprints of an applicant SHALL be stored in the CIR and made available immediately for further identification requests.

<!-- page: 40 -->

# 4.9.2. FM REF-FI-ARE

This Function Module describes requirements how facial images are stored as reference data in the context of the Application Arrival Document.

## 4.9.2.1. Requirements

The facial image of an applicant SHALL be stored in the CIR and made available immediately for further identification requests.

# 4.10. FM Category Biometric Comparison

The Function Module Biometric Comparison (CMP) encloses the mechanisms and algorithms to verify or identify an identity based on a 1:1 or 1:n biometric comparison between reference data and a current biometric probe (usually a live presented image) regardless of where the reference is stored (e.g. passport, identity card, Automated Biometric Identification System (ABIS), database, ...).

It is RECOMMENDED that the verifications conducted during uniqueness checks comply with this FM.

## 4.10.1. FM CMP-FP-CV

This Function Module contains requirements for the control-verification of plain and rolled captured fingerprints.

### 4.10.1.1. Requirements

A fingerprint verification algorithm SHALL be used for control-verification of the plain and rolled captured fingerprints intended for enrolment.

The used verification algorithm SHALL be configured at a security level (threshold) guaranteeing a maximum false-match-rate (FMR) of at least 0,1 % (1/1000) at a false-non-match-rate (FNMR) below 2 %. It SHALL be allowed to configure a threshold which allows stronger settings (lower FMR and/or FNMR).

Furthermore, the overall system SHALL be calibrated for the security level set within this specific scenario of verification. The vendor of the verification algorithm SHALL provide calibration data based on the actual system performance.

Input data of the verification are the segmented plain and rolled captured fingerprints from the applicant. Output of the algorithm SHALL be a comparison score for both prints of each captured finger and the result of the verification depending on the configured threshold of the algorithm.

## 4.11. FM Category Logging

The Function Module Logging (LOG) contains logging requirements. The requirements of this chapter and the requirements of the schema of information to log apply both.

### 4.11.1. FM LOG-ALL-GENERIC

The Function Module Logging contains requirements as to which data has to be logged for a specific application.

#### 4.11.1.1. Requirements

- A transaction SHALL cover all information concerning one single biometric subject. Created IDs (except the transaction UUID) only need to be unique locally within one transaction, as usually only one transaction is stored per XML-file. However, for scenarios where multiple transactions are collected within one XML-file, the created IDs SHALL be unique globally.

- During the biometric process all available data SHALL be gathered / created by the application.

• generic process information:

<!-- page: 41 -->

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

- a globally unique ID conforming to [BIB_RFC4122] Version 1 UUID specification for the identification (only applicable for scheme version 4v7 and higher)

- start time of the identification process (i.e. beginning of capturing biometric data)

- submit time of the identification process (i.e. when the captured data is submitted to the backend system for identification)

- end time of the identification process (i.e. when the results from the backend system are available or the process terminated with a timeout)

• a list of modalities used for identification

• the result of the identification

• the count of candidates available

• for each candidate:

• the rank of the candidate

• score and threshold information

- an error code in case of abnormal termination of the identification process

• information about any enrolment processes performed during this transaction:

4 For example this may be the moment in time when the operator has started the process by clicking on "start acquisition".

<!-- page: 42 -->

- a globally unique ID conforming to [BIB_RFC4122] Version 1 UUID specification for the enrolment (only applicable for scheme version 4v7 and higher)

- start time of the enrolment process (i.e. beginning of capturing biometric data)

- optional submit time of the enrolment process (i.e. when the captured data is submitted to the backend for identification). This element SHALL be present in cases where the central system replies directly with enrolment status information.

• end time of the enrolment process (e.g. when the process terminated with a timeout)

• a list of modalities used for enrolment

- the enrolment status (i.e. whether the subject was enrolled successfully)

- an error code in case of abnormal termination of the enrolment process

• information about any control verifications performed during enrolment

• information about any verification processes performed during this transaction

- a globally unique ID conforming to [BIB_RFC4122] Version 1 UUID specification for the verification (only applicable for scheme version 4v7 and higher)

- start time of the verification process (i.e. beginning of capturing biometric data)

• end time of the verification process

• information about the references used for this verification processes (image type, position codes)

• the verification result

• for each verification:

• the verification result

- for each comparison: the result of the comparison, the duration of the comparison process, detailed scoring and threshold information and an error code in case of abnormal termination of the comparison process

- an error code in case of abnormal termination of the verification process

• information about the records collected in this transaction:

- unique ID of record

- size of record

• type of record (encoding format)

• purpose of the record (enrolment, identification, verification)

The vendor SHALL provide a detailed list of error codes used with complete semantic descriptions.

## 4.11.2. FM LOG-ALL-ARE

This Function Module describes additional requirements and interfaces for the logging of process information for the application Arrival Attestation Document.

### 4.11.2.1. Requirements

The following additional data SHALL be gathered during the biometric process:

• Information about any existing facial images of the applicant in the CIR

<!-- page: 43 -->

• number of images

• whether an acceptable image is available and

• whether any of the acceptable images was used.

- Issuance status of Arrival Attestation Document (i.e. document issued vs. issuance postponed - Within the scope of the process leading to the corresponding log file it is to be logged (in the field "Issuance status of Arrival Attestation Document" (boolean)) whether an Arrival Attestation Document was issued (true) or not (false).)

• Information whether fingerprints are legally allowed to be captured

The location SHALL be logged by the name of the city or village where the biometric process takes place.

## 4.11.3. FM LOG-FP-GENERIC

This Function Module describes requirements and interfaces for the logging of information regarding fingerprint images for all profiles.

### 4.11.3.1. Requirements

Within a transaction for each set of fingerprints used for enrolment / verification / identification, all available data items SHALL be collected

- a globally unique ID conforming to [BIB_RFC4122] Version 1 UUID specification for the acquisition (only applicable for scheme version 4v7 and higher)

- name of the implemented application profile (e.g. BCL_ManualBorderControl) if suitable (only applicable for scheme version 4v7 and higher)

- the purpose of the acquisition (enrolment, identification, verification)

- the overall result for the acquisition process (only applicable for scheme version 4v7 and higher)

- start time of the fingerprint acquisition process

• end time of the fingerprint acquisition process

- the time out if configured (only applicable for scheme version 4v7 and higher)

- software components used in this fingerprint acquisition process

- hardware components used in this fingerprint acquisition process

• the finger capture mode (plain, rolled, contactless)

• information about missing fingers (in relation to the requirement of the profile)

• information for each capture process for a dedicated fingerprint of the slap, detailing:

- fingerprint or slap code

• duration of the capture

• information whether this capture satisfies the quality requirements of the profile

• count of single capture attempts performed for this fingerprint of the slap

- the capture number of the selected fingerprint or slap in case of multiple acquisitions

- results from the control verification process for each finger (when comparing a rolled image against a finger extracted from a control slap)

• reference to the selected probe

• for each capture attempt, detailing:

<!-- page: 44 -->

- whether this was an acceptable capture attempt (from the application software perspective, independent of the quality assessment)

• the duration of the capture attempt

- in case of an unacceptable capture attempt: the reason for rejecting this capture attempt and an error code detailing the reason for rejection (SHOULD be present when acceptableCapture is false, it SHALL be present when the rejection reason is "other")

- For the best capture attempt, detailed quality information about the result SHALL be logged. For all other capture attempts detailed quality information, if calculated during the process, SHOULD be logged:

• information about the quality assessment software

• duration of quality assessment

• detailed quality values in the range 0-100

- fingerprint or slap code

- any error code in case of abnormal termination of the quality assessment

• for the acquisition of slaps: finger classifier information, detailing:

• information about the slap classifier algorithm

• information whether the classifier has been used in evaluation mode

- classification result

• information about the configured threshold of the algorithm

• uniqueness check information, detailing:

• information about the uniqueness check algorithm

• the configured security level (only required, if known)

• information about potential duplicates including finger codes and detailed scoring information

- any error code in case of abnormal termination of the uniqueness check

• information about PAD data during the capture:

• information about the PAD subsystem

• the overall PAD assessment result

- for each probe:

- the PAD result

- detailed PAD quality values accompanied by identifiers, upper and lower value bounds and upper and lower threshold bounds

- In case the probe is a slap and a PAD result is expected for each individual finger of the slap, the finger code SHALL be defined and PAD information SHALL be present for each finger.

- an error code in case of abnormal termination of the fingerprint acquisition process

• information about the user interface:

- an indication of a displayed PAD alert if PAD was performed during the acquisition process, the PAD result was at least once detected and displayed to the operator during the acquisition process

- an indication that a live feedback screen was available to the biometric subject if alive feedback screen was available to the biometric subject

• additional information for unsupervised scenarios:

<!-- page: 45 -->

- if available, adding surveillance images for each fingerprint acquisition attempt with

• a reference of the fingerprint's probe and

- for each surveillance image an annotation about the camera's field of view.

- adding finger/slap classification information with:

• information about the used subsystem and

- for each performed classification: the probe where this classification refers to, the finger code which is expected, the finger code which has been determined by the finger classifier and details about the confidence and/or occurred errors.

- adding information whether multiple persons have been present during acquisition attempts

The vendor SHALL provide a detailed list of error codes used with complete semantic descriptions

## 4.11.4. FM LOG-FI-GENERIC

This Function Module describes requirements and interfaces for the logging of information regarding facial images for all profiles.

### 4.11.4.1. Requirements

Within a transaction for each facial image used for enrolment / verification / identification, all available data items SHALL be collected

- a globally unique ID conforming to [BIB_RFC4122] Version 1 UUID specification for the acquisition (only applicable for scheme version 4v7 and higher)

- name of the implemented application profile (e.g. BCL_ManualBorderControl) if suitable (only applicable for scheme version 4v7 and higher)

- the overall result for the acquisition process (only applicable for scheme version 4v7 and higher)

- the purpose of the acquisition (enrolment, identification, verification)

- start time of the facial acquisition process

• end time of the facial acquisition process

- the time out if configured (only applicable for scheme version 4v7 and higher)

- software used in this facial acquisition process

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

<!-- page: 46 -->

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

## 4.12. FM Category Coding

This Function Module Coding (COD) contains the procedures to encode quality data as well as biometric data in defined formats. Interoperability is provided by means of standard compliant coding.

### 4.12.1. FM COD-ALL-ARE

This Function Module describes requirements and interfaces for the overall coding of biometric and biographic data used within the context of the Arrival Attestation Document.

#### 4.12.1.1. Requirements on Biometric and Biographic Data Encoding for the Central Foreigners Register

Biographic data and the facial image are delivered to the Central Foreigners Register in the compressed format as defined by ▶Section 4.6 with further encoding.

#### 4.12.1.2. Requirements on Biometric and Biographic Data Encoding in GSAT 3

In general the XML-based standard [BIB_GSAT3] does apply for coding of both biometric and biographic data of an applicant and process related data. Depending on the biometric modality, the corresponding coding Function Module SHALL be considered. The current version of the GSAT3 SHALL be used.

<!-- page: 47 -->

## 4.12.1.3. Requirements on Encoding Logging Data

- The logging data as defined by the ▶Section 4.11 SHALL be encoded as XML according to the schema definition as aad-app element. The XML encoding is defined by the XML schema definition in the file „aad4v6.xsd“ and referenced schema files.

- Optional attributes and elements of the schema SHALL be considered as far as possible (e.g. error codes only need to be logged, in case an error occurred; an acquisition element is only required, in case an acquisition process has at least been started).

- All log data SHALL be encoded as far as it is available throughout the acquisition process (e.g. fingerprint quality data is encoded if and only if fingerprint capture was performed).

- The GSAT3 transaction container SHALL be embedded in the XML log (XMLRecord element) for conformance testing of the encoding. Alternatively, the base64 encoded GSAT3 transaction container SHALL be embedded in the XML log (Record element).

## 4.12.2. FM COD-FP-GSAT3

This Function Module describes requirements and interfaces for the coding of fingerprint images according to the German Standard for AFIS transactions in XML format.

## 4.12.2.1. Requirements on Encoding

For data format and encoding, the XML-based standard [BIB_GSAT3] SHALL apply. The current version of the GSAT3 SHALL be used.

Note, if all fingers are available, a total number of 14 fingerprint records (it1:PackageFingerprintImageRecord) is to be transferred (10 fingerprints plus 4 slap images of right hand, left hand, right thumb and left thumb), regardless of the setting in use (4-1-4-1 or 4-4-2).

## 4.12.3. FM COD-FI-GSAT3

This Function Module describes requirements and interfaces for the coding of facial images according to the German Standard for AFIS transactions in XML format.

## 4.12.3.1. Requirements on Encoding

For data format and encoding, the XML-based standard [BIB_GSAT3] SHALL apply. The current version of GSAT3 SHALL be used.

<!-- page: 48 -->

List of Abbreviations

<table><tr><td>Abbreviation</td><td>Description</td></tr><tr><td>ABIS</td><td>Automated Biometric Identification System</td></tr><tr><td>AFIS</td><td>Automated Fingerprint Identification System</td></tr><tr><td>AH</td><td>Acquisition Hardware</td></tr><tr><td>ARE</td><td>Alien Register Enrolment</td></tr><tr><td>AS</td><td>Acquisition Software</td></tr><tr><td>BEA</td><td>Biometric Evaluation Authority</td></tr><tr><td>BIP</td><td>Biometric Image Processing</td></tr><tr><td>CIR</td><td>Central Identity Register</td></tr><tr><td>CMP</td><td>Biometric Comparison</td></tr><tr><td>COD</td><td>Coding</td></tr><tr><td>COM</td><td>Compression</td></tr><tr><td>CTF</td><td>contrast transfer function</td></tr><tr><td>EBTS</td><td>Electronic Biometric Transmission Specification</td></tr><tr><td>FM</td><td>Function Module</td></tr><tr><td>FMR</td><td>false-match-rate</td></tr><tr><td>FNMR</td><td>false-non-match-rate</td></tr><tr><td>GSAT3</td><td>German Standard for AFIS Transactions Version 3</td></tr><tr><td>GUI</td><td>graphical user interface</td></tr><tr><td>LOG</td><td>Logging</td></tr><tr><td>NFIQ2</td><td>NIST Fingerprint Image Quality 2</td></tr><tr><td>O</td><td>Operation</td></tr><tr><td>PAD</td><td>Presentation Attack Detection</td></tr><tr><td>PAP</td><td>Partial Application Process</td></tr><tr><td>PIV</td><td>Personal Identity Verification</td></tr><tr><td>QA</td><td>Quality Assessment</td></tr><tr><td>REF</td><td>Reference Storage</td></tr><tr><td>SNR</td><td>signal-to-noise ratio</td></tr><tr><td>SSS</td><td>self-service system</td></tr><tr><td>UI</td><td>User Interface</td></tr><tr><td>WSQ</td><td>Wavelet Scalar Quantisation</td></tr></table>

<!-- page: 49 -->

## Bibliography

[BIB_AKNV] Ankunftsnachweisverordnung.

[BIB_AsylG] Asylgesetz of 02. September 2008 (BGBl. I S. 1798), last changed by law from 20. July 2017 (BGBl. I S. 2780).

[BIB_AZRG] Allgemeine Verwaltungsvorschrift zum Gesetz über das Ausländerzentralregister und zur Verordnung zur Durchführung des Gesetzes über das Ausländerzentralregister of 26. October 2009.

[BIB_AZRGDV] Verordnung zur Durchführung des Gesetzes über das Ausländerzentralregister of 17. May 1995 (BGBl. I S. 695), last changed by Art. 3 VO zur Umsetzung aufenthaltsrechtlicher Richtlinien der EU zur Arbeitsmigration of 1. August 2017 (BGBl. I S. 3066).

[BIB_EBTS/F] FBI Electronic Biometric Transmission Specification Version 11, Appendix F, April 2021.

[BIB_GSAT3] German Standard for AFIS transactions. XML schema files current version..

[BIB_ISO_10918-1] ISO/IEC 10918-1:1994 "Information technology – Digital compression and coding of continuous-tone still images: Requirements and guidelines".

[BIB_ISO_FACE] ISO/IEC 19794-5:2005 "Information technology - Biometric data interchange formats – Part 5: Face image data".

[BIB_ISO_FINGER] ISO/IEC 19794-4:2005 "Information technology - Biometric data interchange formats – Part 4: Finger image data".

[BIB_ISO_PAD_1] ISO/IEC 30107-1:2016 "Information technology – Biometric presentation attack detection – Part 1: Framework".

[BIB_ISO_PAD_3] ISO/IEC 30107-3:2017 "Information technology – Biometric presentation attack detection – Part 3: Testing and reporting".

[BIB_NFIQ2] NIST Fingerprint Image Quality 2.

[BIB_PIV] Personal Identity Verification (PIV) Image Quality Specification for Single Finger Capture Devices, FBI/CJIS Biometric Specifications, 10 July 2006.

[BIB_RFC4122] RFC 4122: A Universally Unique IDentifier (UUID) URN Namespace.
