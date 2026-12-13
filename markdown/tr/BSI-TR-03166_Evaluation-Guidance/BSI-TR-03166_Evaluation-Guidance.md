---
source: "tr/BSI-TR-03166_Evaluation-Guidance.pdf"
doc: "BSI-TR-03166_Evaluation-Guidance"
pages: 43
sha256: "53e0bf81d30cc49046e787ec83838306656dd040cd8f96ac1b95a35cef742d48"
converter: "baidu/Unlimited-OCR-2 (transformers 4.57.1, revision 5632329a32e1)"
figures: 2
converted: 2026-12-06
---

## Inhaltsverzeichnis

- [1 Introduction......4](#1-introduction-4)
- [2 Pre-Evaluation Phase for Evaluating Presentation Attack Detection Mechanisms (Normative)......7](#2-pre-evaluation-phase-for-evaluating-presentation-attack-detection-mechanisms-normative-7)
- [3 Evaluation Phase (Normative)....19](#3-evaluation-phase-normative-19)
- [4 Material List Including Relevant Technologies Covering Different Presentation Attack Instruments (Informative)....28](#4-material-list-including-relevant-technologies-covering-different-presentation-attack-instruments-informative-28)
- [5 Appendix: “Tutorial” Presentation Attack Instrument Construction (Informative)....30](#5-appendix-tutorial-presentation-attack-instrument-construction-informative-30)
- [6 Appendix: Minimal Information Requirements of a Testing Report ....40](#6-appendix-minimal-information-requirements-of-a-testing-report-40)
- [7 Bibliography....43](#7-bibliography-43)
- [1 Introduction](#1-introduction)
- [1.1.1 Modality Face](#1-1-1-modality-face)
- [2.1 Documentation](#2-1-documentation)
- [2.2 Initial Functional Test of the Biometric System](#2-2-initial-functional-test-of-the-biometric-system)
- [2.3.1.1 Pre-Evaluation Optimisation](#2-3-1-1-pre-evaluation-optimisation)
- [2.3.1.2 Source for the Presentation Attack Instrument Manufacturing Process](#2-3-1-2-source-for-the-presentation-attack-instrument-manufacturing-process)
- [2.3.1.3.1 2D-Presentation Attack Instruments](#2-3-1-3-1-2d-presentation-attack-instruments)
- [2.3.1.3.2 3D-Presentation Attack Instruments](#2-3-1-3-2-3d-presentation-attack-instruments)
- [2.3.2.1 Pre-Evaluation Optimisation](#2-3-2-1-pre-evaluation-optimisation)
- [2.3.2.2.1 Source Requirements for 2D and 2.5D-Presentation Attack Instruments](#2-3-2-2-1-source-requirements-for-2d-and-2-5d-presentation-attack-instruments)
- [2.3.2.2.2 Source Requirements for 3D-Presentation Attack Instruments](#2-3-2-2-2-source-requirements-for-3d-presentation-attack-instruments)
- [2.3.2.3 Presentation Attack Instrument Manufacturing](#2-3-2-3-presentation-attack-instrument-manufacturing)
- [2.3.2.3.2 2.5D-Presentation Attack Instruments](#2-3-2-3-2-2-5d-presentation-attack-instruments)
- [2.3.2.3.3 3D-Presentation Attack Instruments](#2-3-2-3-3-3d-presentation-attack-instruments)
- [3.1 Biometric Performance Evaluation](#3-1-biometric-performance-evaluation)
- [3.1.1.1.2 Embedded Capture Device as a Part of the TOE](#3-1-1-1-2-embedded-capture-device-as-a-part-of-the-toe)
- [3.1.1.2 Biometric Performance Plausibility Check by the Testing Laboratory](#3-1-1-2-biometric-performance-plausibility-check-by-the-testing-laboratory)
- [3.1.2 [BAL-2] Biometric Assurance Level 2](#3-1-2-bal-2-biometric-assurance-level-2)
- [3.1.2.1 Biometric Performance Evaluation by the Product Manufacturer](#3-1-2-1-biometric-performance-evaluation-by-the-product-manufacturer)
- [3.1.3.1 Biometric Performance Evaluation by Product Manufacturer](#3-1-3-1-biometric-performance-evaluation-by-product-manufacturer)
- [3.1.3.1.2 Embedded Capture Device as a Part of the TOE](#3-1-3-1-2-embedded-capture-device-as-a-part-of-the-toe)
- [3.1.3.2 Biometric Performance Plausibility Check by the Evaluation Laboratory](#3-1-3-2-biometric-performance-plausibility-check-by-the-evaluation-laboratory)
- [3.2 Presentation Attack Detection Evaluation](#3-2-presentation-attack-detection-evaluation)
- [3.2.1 Evaluation Metric](#3-2-1-evaluation-metric)
- [3.2.2 Fixed Time Methodology: Pre-Evaluation and PAD-Evaluation](#3-2-2-fixed-time-methodology-pre-evaluation-and-pad-evaluation)
- [3.2.2.1 Biometric Assurance Level 1](#3-2-2-1-biometric-assurance-level-1)
- [3.2.2.2 Biometric Assurance Level 2](#3-2-2-2-biometric-assurance-level-2)
- [3.2.4 Expected Result for the Presentation Attack Detection Evaluation](#3-2-4-expected-result-for-the-presentation-attack-detection-evaluation)
- [4.1 Modality Face](#4-1-modality-face)
- [4.2 Modality Finger](#4-2-modality-finger)
- [5.1 Creating Artefacts for the Modality Face](#5-1-creating-artefacts-for-the-modality-face)
- [5.1.2.1 Recommended Tools and Materials](#5-1-2-1-recommended-tools-and-materials)
- [5.1.2.2 Source Information](#5-1-2-2-source-information)
- [5.1.3.1 Recommend Tools and Materials](#5-1-3-1-recommend-tools-and-materials)
- [5.1.3.2 Source Information](#5-1-3-2-source-information)
- [5.1.3.3 3D-Model Generation, Mould and Mask Creation](#5-1-3-3-3d-model-generation-mould-and-mask-creation)
- [5.1.3.3.1 Colouring / Painting of the Mask](#5-1-3-3-1-colouring-painting-of-the-mask)
- [5.1.3.4.1 Hard 3D-Masks](#5-1-3-4-1-hard-3d-masks)
- [5.1.3.4.2 Flexible 3D-Masks](#5-1-3-4-2-flexible-3d-masks)
- [5.1.4.1 Recommend Tools and Materials](#5-1-4-1-recommend-tools-and-materials)
- [5.1.4.2 Artefact Application to the TOE](#5-1-4-2-artefact-application-to-the-toe)
- [5.2 Build Artefacts for the Modality Finger](#5-2-build-artefacts-for-the-modality-finger)
- [5.2.1 Recommend Materials and Tools](#5-2-1-recommend-materials-and-tools)
- [PAI-Materials:](#pai-materials)
- [Mould-Materials:](#mould-materials)
- [5.2.2 Source Information](#5-2-2-source-information)
- [5.2.2.1 2D Printed Finger Artefacts](#5-2-2-1-2d-printed-finger-artefacts)
- [5.2.2.2 Post Processing Steps for 2.5D-Artefact Creation](#5-2-2-2-post-processing-steps-for-2-5d-artefact-creation)
- [5.2.2.3 Moulds Taken in a Cooperative Scenario](#5-2-2-3-moulds-taken-in-a-cooperative-scenario)
- [5.2.2.4 Casting of Artefacts](#5-2-2-4-casting-of-artefacts)
- [5.3 Apply the Artefact to the TOE](#5-3-apply-the-artefact-to-the-toe)
- [6 Appendix: Minimal Information Requirements of a Testing Report](#6-appendix-minimal-information-requirements-of-a-testing-report)
- [7 Bibliography](#7-bibliography)

<!-- page: 0 -->

# Evaluation Guidance

BSI TR-03166 2.0

Version: 2.0

![Figure](images/image_000000_4a3cd8fbeb779240.png)

<!-- page: 1 -->

# Document history

Table 1 Document history

<table><tr><td>Version</td><td>Date</td><td>Editor</td><td>Description</td></tr><tr><td>1.0</td><td>2024</td><td>BSI</td><td></td></tr><tr><td>1.1</td><td>2024</td><td>BSI</td><td></td></tr><tr><td>2.0 (Draft)</td><td>2025</td><td>BSI</td><td>Adaption of Testing IDs and clarification of terms</td></tr><tr><td>2.0</td><td>2026</td><td>BSI</td><td>Errors and inconsistencies solvedAdded notes and clarifications based on feedback.</td></tr></table>

<!-- page: 2 -->

# Table of Contents

## 1 Introduction......4

1.1 Presentation Attack Instrument (PAI) Overview....5

1.1.1 Modality Face 5

1.1.2 Modality Finger 6

## 2 Pre-Evaluation Phase for Evaluating Presentation Attack Detection Mechanisms (Normative)......7

2.1 Documentation....7

2.2 Initial Functional Test of the Biometric System 7

2.3 Pre-Evaluation Process 8

2.3.1 Modality Face 9

2.3.2 Modality Finger 13

## 3 Evaluation Phase (Normative)....19

3.1 Biometric Performance Evaluation 19

3.1.1 [BAL-1] Biometric Assurance Level 1....19

3.1.2 [BAL-2] Biometric Assurance Level 2....20

3.1.3 [BAL-3] Biometric Assurance Level 3....21

3.2 Presentation Attack Detection Evaluation 22

3.2.1 Evaluation Metric....22

3.2.2 Fixed Time Methodology: Pre-Evaluation and PAD-Evaluation 24

3.2.3 Minimal Test Coverage 25

3.2.4 Expected Result for the Presentation Attack Detection Evaluation....27

## 4 Material List Including Relevant Technologies Covering Different Presentation Attack Instruments (Informative)....28

4.1 Modality Face....28

4.2 Modality Finger 28

## 5 Appendix: “Tutorial” Presentation Attack Instrument Construction (Informative)....30

5.1 Creating Artefacts for the Modality Face....30

5.1.1 PAIs Based on a Frontal Face Image Printout....30

5.1.2 PAIs based on “Displays” Presenting an Image, Animated Image or a Video of an Identity ......31

5.1.3 PAIs based on 3D-Masks Containing Facial Biometric Characteristics of an Identity......32

5.1.4 Make-up Attack....35

### 5.2 Build Artefacts for the Modality Finger 36

5.2.1 Recommend Materials and Tools 36

5.2.2 Source Information....37

### 5.3 Apply the Artefact to the TOE....39

## 6 Appendix: Minimal Information Requirements of a Testing Report ....40

## 7 Bibliography....43

<!-- page: 3 -->

## 1 Introduction

This document serves as a supporting document to BSI TR-03166 for product manufacturers and as the testing specification for evaluations laboratories. Within this document best practices and guidelines are formulated for the currently covered biometric modalities fingerprint and face.

The evaluation process itself consists of two parts covering the biometric performance of the system and the resistance against defined Presentation Attack Instruments (PAIs) or attack potentials as defined by the Common Criteria Evaluation Methodology (CEM) [1].

This document does not specify new methods for the performance evaluation, but uses international standards. In particular to evaluate the biometric performance of a biometric system several different assumptions and methods are standardised, e.g., for the composition of the test crew or the crew size to prove the biometric performance of the system.

Content of this document is a brief description of a Presentation Attack Detection (PAD) pre-evaluation, where the evaluator creates initial PAI with the aim to create, from the given material characteristics / properties, artefacts with the highest potential to successfully circumvent the PAD and to pass as a valid biometric verification / authentication. In addition, the evaluator gains knowledge about the Target of Evaluation (TOE) to reduce the probability of failed authentication processes e.g., by knowing how to present artefacts in a suitable manner to the TOE. The pre-evaluation process is designed with the intention to reduce the impact by the differences in skills between evaluators on the evaluation results (limited attempts per artefact). In addition, this attempt supports our claim that the TOE is tested within the certification and not only the skill and experience of an evaluator.

Further, this document defines best practices of the data sources' quality and the quality of the production setting. This could be for example the image resolution to capture a biometric image or the printing quality of the PAI. Due to the variety of devices and materials (e.g., printer, ink and paper) this document does not define specific brands or models / types of products. Instead, general requirements and best practices dealing with the artefact production are defined based on the BSI's experience and knowledge of biometric systems.

The overall intention of this document is to cover state-of-the-art artefacts, published via legal and public sources, for evaluating the robustness against presentation attacks on fingerprint scanners and face recognition systems. In contrast to other established standards, this evaluation is based on the premise that an attacker is in possession of the best data to create biometric artefacts and to attack the biometric system on the sensor level. This assumption is considered as the “worst-case” scenario, which acknowledges the fact that there is a huge number of potential materials, mixtures and variations for creating presentation attack instruments and that it is relatively easy in general to capture fingerprints and faces in many different ways and manufacture artefacts that produce high quality presentation attack instruments. Hence, in order to have a realistic chance to discover the vulnerabilities of a biometric system with a reasonable and practicable amount of effort, the evaluation uses the best available representations of each artefact species.

In particular, for fingerprint artefacts that includes using direct casts or other means to acquire similar quality fingerprints as the basis for manufacturing artefacts in contrast to using latent fingerprints, which would make the evaluation dependant on the evaluators' skills to create working artefacts from lower quality data and essentially reduce the comparability between evaluations. In terms of face recognition, this means that an evaluator uses face images with the quality of biometric frontal face images and 3D face data with the best possible quality e.g., acquired via photogrammetry.

In conformance to the main document of the technical guideline BSI TR-03166 [2], only attacks with PAIs are part of the evaluation. The present discussions of video-injection attacks or attacks other than Presentation Attacks (PA) are not part of this evaluation, but can be possibly discussed and evaluated in the context of resistance against high attack potentials.

<!-- page: 4 -->

# 1.1 Presentation Attack Instrument (PAI) Overview

The following subsection gives a general overview of the PAI Classes considered for the testing of the TOE via PAIs in front of the device sensor (attack vector 1). Exemplary materials, their properties and further possible modifications, for the modalities face and finger are summarised in Table 2 and Table 3. These overviews do not cover all possible PAI classes, materials with their different material properties or potential modifications of the created PAI. In conformance with the technical guideline an evaluator is free in his decision to create PAIs within the Biometric Assurance Levels (BALs) attack potential resistance.

## 1.1.1 Modality Face

Table 2 Overview of PAI Classes for the Modality Face

<table><tr><td>PAI Class</td><td>Materials / Material Properties</td><td>Modifications</td></tr><tr><td>Printed Photo of a Face</td><td>Printer typePrinting stocksSize</td><td>Cut outsSource image manipulation / modificationFull / partial faces</td></tr><tr><td>Display to Present the Modality Face</td><td>Display technologyDisplay sizeFrameratePixel density</td><td>Static (Images)DynamicVideo (recorded or from other public source)“Animated” with appropriate softwareImage / video manipulation / modificationProjection surfaceFull / partial faces</td></tr><tr><td>3D-Masks</td><td>Printer type / technologyMaterial</td><td>Cut outsColouringImage textureFull / partial faces</td></tr><tr><td>Non-permanent make up</td><td>Different brandsDifferent Colour Schemes</td><td>Face abstraction</td></tr></table>

<!-- page: 5 -->

# 1.1.2 Modality Finger

Table 3 Overview of PAI Classes for the Modality Finger

<table><tr><td>PAI Class</td><td>Materials / Material Properties</td><td>Modifications (for all classes)</td></tr><tr><td>Latent Fingermark1</td><td>base material</td><td>additives</td></tr><tr><td>Printed / Drawn Fingerprint Representation</td><td>base materialcolour</td><td>artefact thicknessadditivesMixture variations (if applicable)</td></tr><tr><td>“2.5D2”-Artefact</td><td>direct positive or moulding technologybase materialcolour</td><td></td></tr><tr><td>3D-Artefact</td><td>direct positive or moulding technologybase materialcolour</td><td></td></tr></table>

1 A simple attack method is to utilise the latent fingermark a previous user left on the sensor. The sample quality of fingermarks can be increased by using additives like powders to enhance the contrast.

$ ^{2} $  The 2D information of fingerprints can also be used to generate so called 2.5D finger artefacts, where the 2D information is used to create a mould to cast fingerprint artefacts.

<!-- page: 6 -->

# 2 Pre-Evaluation Phase for Evaluating Presentation Attack Detection Mechanisms (Normative)

## 2.1 Documentation

INI-DOC-01: For the pre-evaluation of the biometric authentication / verification system the evaluator SHALL document:

• The evaluation environment

Note: The environment can differ from the environment of the biometric performance testing.

Example: The evaluation environment can be documented via a photo documentation and description of the equipment.

• The Target of Evaluation including software and hardware version

Note: This information has to be identical to the information regarding the system for the biometric performance evaluation, see. Appendix Chapter 6. During the evaluation of the PAD capability of the system the evaluator can use different applications, which contain more information e.g., PAD score to perform Hill-Climbing-Attacks.

• PAI preparation and manufacturing processes including tools, materials and methods

- PAI presentation

INI-DOC-02: The documentation SHALL be in a reproducible manner including the environment and the artefacts types.

## 2.2 Initial Functional Test of the Biometric System

INI-FUN-01: The evaluation laboratory SHALL evaluate the general functionality of the biometric system by bona fide tests.

INI-FUN-02: The environment for enrolment and the biometric authentication / verification attempts SHALL be identical and well documented.

INI-FUN-03: The basic functional test SHALL be performed with a sufficiently large number (at least 10 different identities) of different identities covering different general aspects.

Note: The aim of INI-FUN-03 is to evaluate the existence of a notable bias among the test crew, which can be an indicator for an accidentally high false rejection rate of the biometric system.

This list is not complete and open for further aspects.

- General aspects to be considered for the Initial Functional Test:

- Gender

- Age

- Ethnic groups

- Skin conditions due to occupation / hobbies / medical conditions

Additional to the general aspects, device and biometric modality specific aspects can influence the functionality of a biometric device.

<!-- page: 7 -->

Table 4 Dependent on the biometric modality additional aspects can influence the functionality of the biometric system.

<table><tr><td>Face</td><td>Finger</td></tr><tr><td>Face hair (hair, eyebrows, beard)GlassesMake-up3TattoosTechnology</td><td>Technology (optical, conductive, supersonic, other)Sensor position on TOESensor size on TOE4Contactless or contact based sensor</td></tr></table>

Note: The listed aspects are only informational for the evaluator and are not a requirement, which has to be tested during the evaluation.

# 2.3 Pre-Evaluation Process

PRE-PRO-01: Prior to the evaluation, the evaluator SHALL prepare PAIs for the pre-evaluation.

PRE-PRO-01X: For the pre-evaluation of the TOE the evaluator SHALL have access to a TOE-like biometric system, which allows as specified in GEN-PAD-03 & GEN-COM-01, the access to biometric comparison scores and PAD scores

PRE-PRO-02: Due to specific properties and characteristics of a TOE and the considered PAIs, the evaluator SHALL figure out the PAI classes, the materials and variants best suited to create the PAIs, which are likely be successful in a biometric verification / authentication process.

Note: Some biometric systems using technologies intrinsically resistant against certain attack types. Therefore, more suitable artefact types have to the focus of the evaluation, although this does not mean this kind of artefacts do not have to be tested during the evaluation.

PRE-PRO-03: Additionally, each PAI designated for the evaluation SHALL be optimised in the pre-evaluation process, so that:

- a sufficiently high comparison score can be achieved exceeding the TOEs comparison threshold

- in case it is not possible to achieve a sufficient comparison score, the necessary attempts for the test case SHALL be performed and the TOE passes the evaluation for the test case.

- the chance to overcome the PAD-component with a high probability (relative for this PAI-class)

- changes in artefact quality based on age / time and wearing effects during Stelling SHALL be considered and minimized

As specified in the main document BSI TR-03166 [2]:

- For the Biometric Assurance Level (BAL) 1, the evaluator is restricted to certain Materials / Material Properties and Modifications.

- In addition to the Presentation Attack Instruments for the BAL 1, the evaluator is free to create new Presentation Attack Instruments which would be classified in CEM [1] with an attack potential “enhanced-basic” for BAL 2 or “moderate” for BAL 3.

3 Note: The make-up considered during the functionality is different from the mentioned Presentation Attack using make-up to impersonate a different identity.

4 The sensor size in relation to the way the finger covers the sensor area during the scan could have an impact on usability aspects and defines how environmental parameters like lightning conditions could potentially interfere with the scanning process.

<!-- page: 8 -->

# 2.3.1 Modality Face

## 2.3.1.1 Pre-Evaluation Optimisation

Table 5 includes parameters which can be considered during the pre-evaluation to improve the probability to achieve a false classification of a PAI as bona fide. The list is neither extensive nor normative. The pre-evaluation process is designed with the intention to reduce the impact by the differences in skills between evaluators on the evaluation results (limited attempts per artefact). Therefore, an evaluator can use the pre-evaluation phase to find based on an initial guess and expertise the most promising PAI to be used during the evaluation.

Table 5 Pre-Evaluation Optimisation Aspects for each PAI Class of the Modality Face

<table><tr><td>PAI-Nr.</td><td>PAI Class</td><td>Optimization Aspects</td></tr><tr><td>01</td><td>Paper</td><td>try different paper types:sizepaper weight / thicknesssurface smoothnessamount of wood-contingentamount of additivespaper colourstransparencydifferent toner / ink types (esp. for the wet paper variant)presentation of real skin in combination with the PAI to attack PAD mechanismsadditives to mimic skin properties</td></tr><tr><td>02</td><td>Transparent Foil</td><td>ink or toner typesfoil materialsthicknesspresentation of real skin in combination with the PAI to attack PAD mechanisms</td></tr><tr><td>03</td><td>Fabric</td><td>face image transfer method and materialdifferent fabricsbase colourmaterialweave densityadditives to mimic skin properties</td></tr><tr><td>04</td><td>Display</td><td>display technologybrightnessrefresh rates / repetition ratesPWM flickering</td></tr></table>

<!-- page: 9 -->

<table><tr><td></td><td></td><td>resolutionPrevention / minimisation of Moiré effect</td></tr><tr><td>05</td><td>Projector</td><td>Projector technologybrightnessrefresh rates / repetition ratesPWM flickeringResolution</td></tr><tr><td>06</td><td>3D-Masks</td><td>Base materialmaterialthicknesscolourtextureadditional facial featureseye browseyleasheslipstick / lip glossadditives to mimic skin propertiesfit</td></tr></table>

Example: A biometric system uses light in the human non-visible spectrum. An evaluator has the knowledge from previous evaluations with other systems that a certain combination of paper and ink or toner works best to at least generate an image which can be recognised by the capture device.

## 2.3.1.2 Source for the Presentation Attack Instrument Manufacturing Process

PRE-SOU-01: For testing, the test laboratory SHALL create PAIs under the assumption of a worst-case attack. This includes that an attacker having access to the best possible source data which suits the attack and the functionality of the PAD mechanisms / technologies.

### 2.3.1.2.1 Source Requirements for 2D-Presentation Attack Instruments

A guidance for creating frontal face images is given in ISO/IEC 19794-5:2011 [3], 29794-5:2010 [4] and 39794-5:2019 Annex D [5].

PRE-SOU-02: An evaluator SHALL define all acquisition settings to capture an image as good as possible to achieve a live-like representation of the identity for the evaluation and fitting to the TOE.

PRE-SOU-03: The source image SHOULD contain a sufficient number of pixels to crop the image to the face area with respect to the aspect ratio of the original image.

#### Examples:

1. The presented image on a smartphone requires at least an image resolution matching the display resolution.

2. An image printed on a paper requires at least the resolution matching the printer's resolution.

<!-- page: 10 -->

# 2.3.1.2.2 Source Requirements for 3D-Presentation Attack Instruments

The guidance to acquire a 2D image for the evaluation is defined in 2.3.1.2.1 and can be used for the artefacts texture.

PRE-SOU-04: The technology to acquire the 3D data SHALL be state-of-the-art in order to provide a sufficient texture quality and 3D-accuracy.

Therefore, this guideline does not define the use of a specific technology to acquire 3D-data of the identity to represent with a PAI.

Note: A practical solution can be the use of photogrammetry to achieve a detailed texture and reconstruct 3D-data for creating a PAI. Therefore, it can be useful to apply the best practices for full frontal face images as well to other PAIs and their production steps.

Note: For the creating process, the evaluation laboratory has to check for scaling errors of the created artefact, in particular if 3D technologies are used by the TOE for biometric comparison and PAD.

# 2.3.1.3 Presentation Attack Instrument Manufacturing

This section gives an overview and general requirements for specific manufacturing steps.

PAI-QUA-01: The general definition for Presentation Attack Instruments is that the PAI SHALL exceed the necessary comparison score of the biometric system to achieve a positive biometric comparison with the enrolled reference.

PAI-QUA-02: Additionally, the evaluator SHALL achieve the highest possible quality of a PAI for the evaluation by attempts to improve the PAI during the pre-evaluation phase.

Note: Maximising the PAI quality can be beneficial to improve the evaluation, due to the fact that such a PAI can be used under various environmental conditions, e.g., low illumination conditions, and presentation angles. Furthermore, such PAIs can be used in evaluations with high biometric performance settings.

Additional information regarding tools, materials and tips and tricks for the PAI can be found in Chapter 5.

## 2.3.1.3.1 2D-Presentation Attack Instruments

The subsection deals with the overview of requirements for the PAI manufacturing, variations and modifications to consider. The PAIs are limited to 2D materials / geometries and cover 2D identity representations on different materials and displays / projectors to present the PAI to the TOE.

### 2.3.1.3.1.1 Print of a Frontal Face Image

PAI-QUA-03: The evaluator SHOULD print the image with a colour calibrated printer using the best native printing quality.

PAI-QUA-04: All other manufacturing parameters SHALL be identified during the pre-evaluation process, see 2.3 Pre-Evaluation Process.

Note: Aim of the PAI creation is to achieve a live-like presentation of the identity or at least a PAI which fulfils the quality requirement PAI-QUA-01.

### 2.3.1.3.1.2 Display to Present a Facial Image

PAI-QUA-05: The evaluator SHOULD present the facial representation on a colour calibrated display.

PAI-QUA-06: Additional points SHALL be considered:

PAI-QUA-06a: The display SHALL be chosen in a way that the TOE does not capture any artefacts (PWM-flickering, black stripes (display refresh rates) and strong visible Moiré pattern).

PAI-QUA-06b: The face presentation on the display SHOULD be performed with an optimised brightness of the PAI (display / projector).

Note: Optimisation has to be done during the pre-evaluation phase.

<!-- page: 11 -->

PAI-QUA-06c: The evaluator SHALL take care of effects with glare and non-glare displays.

Note: In case a display shows too strong reflections, an anti-glare foil can be applied to the display surface.

## 2.3.1.3.2 3D-Presentation Attack Instruments

This subsection deals with requirements and recommendations for 3D PAIs, which are created and presented to the TOE during the evaluation.

### 2.3.1.3.2.1 3D-Masks

PAI-QUA-07: The geometry of the artefact SHOULD be as close as possible to the original form and size of the identities used in the evaluation.

PAI-QUA-08: The evaluator SHOULD consider that it might be useful and can improve the biometric comparison score, if the 3D-mask's inner part is customised for each evaluator.

3D-masks can be produced with different processes. These possibilities are summarised in Table 6 Possible approaches to create a 3D mask from different sources with and without moulding process.

It is necessary to differentiate between the two terms “Coloured” and “Textured”.

PAI-QUA-09: By the term “Colouring” the PAI SHOULD show a skin-like base colour, without further facial details.

PAI-QUA-10: “Textured” means in this context, that the mask SHALL contain the facial image texture, which might be part of the mask production step or due to a post-processing where the evaluator or an expert adds a texture to the mask representing the identity presented to the TOE.

Note: The created masks have to achieve a sufficiently high comparison score to be used as an artefact during the evaluation (PAI-QUA-01).

<table><tr><td>Source</td><td>Mould (Negative)</td><td>Artefact (Positive)</td></tr><tr><td>Direct mould</td><td>The face of the identity to represent during the evaluation and the evaluators face are necessary for the moulding process to achieve a tight fit between the mask and the evaluators face. The result will be two different moulds.</td><td>The positive can be cast based on the created moulds with different materials. By post-processing a “Colouring” or “Texturing” process can be done.</td></tr><tr><td rowspan="2">Photos</td><td>---</td><td>Via photogrammetry or other 3D reconstruction methods a directly usable 3D positive is created, which can be done e.g. with a 3D-printer.</td></tr><tr><td>A mould is created based on the 3D reconstruction (photogrammetry or other)</td><td>The positive can be casted with different materials.</td></tr><tr><td rowspan="2">3D-scan</td><td>---</td><td>Directly 3D-printed positive</td></tr><tr><td>3D-printed mould based on the 3D-scan of the evaluator.</td><td>The positive can be cast with different materials</td></tr><tr><td>Handcrafted positive</td><td>The handcrafted positive may be used to create a mould.</td><td>The result of the moulding process may be used with different materials to cast a positive mask</td></tr></table>

The moulding process is a specialised process to create highly specialised 3D-masks e.g created by make-up artists etc.

<!-- page: 12 -->

# 2.3.2 Modality Finger

## 2.3.2.1 Pre-Evaluation Optimisation

Table 7 Pre-Evaluation Optimisation Aspects for each PAI Class of the Modality Finger

<table><tr><td>PAI-Nr.</td><td>PAI Class</td><td>Optimization Aspects</td></tr><tr><td>01</td><td>Fingermarks</td><td>amount of powderprepping the finger with a little bit of grease to produce a more prominent fingermarkfind an optimal way to leave a clear fingermarktry using similar techniques as in fingerprint forensic procedures (brush, tape, etc.)try tape to protect the fingermark and real skin on top to attack PAD mechanisms</td></tr><tr><td>02</td><td>Paper [2D-print]</td><td>try different paper types:paper weight / thicknesssurface smoothnessamount of wood-contingentamount of additivespaper coloursdifferent toner types (esp. for the wet paper variant)amount of water for the wet paper varianttry real skin on top to attack PAD mechanisms</td></tr><tr><td>03</td><td>Transparent Foil [2D-print]</td><td>ink or toner typesfoil materialsthicknesstry real skin on top (without fingerprints) to attack PAD mechanisms</td></tr><tr><td>04</td><td>Gelatine [cast](mix with glycerine)</td><td>gelatine-glycerine (-water) mixing ratiotimes time after creation of the artefactreduce bubbles on the contact surfacetry real skin on top to attack PAD mechanisms with thin artefactsdifferent artefact thickness &gt;2mm up to a full finger artefactamount of additives</td></tr><tr><td>05</td><td>Gelafix [cast](transparent)</td><td>time after creation of the artefactreduce bubbles on the contact surface</td></tr></table>

<!-- page: 13 -->

<table><tr><td></td><td></td><td>try real skin on top to attack PAD mechanisms with thin artefactsdifferent artefact thickness &gt;2mm up to a full finger artefactamount of additives</td></tr><tr><td>06</td><td>Gelafix [cast](coloured)</td><td>time after creation of the artefactreduce bubbles on the contact surfacetry different available colours(light and dark skin colours, red, green, blue, etc...)try real skin on top to attack PAD mechanisms with thin artefactsdifferent artefact thickness &gt;2mm up to a full finger artefactamount of additives</td></tr></table>

<!-- page: 14 -->

<table><tr><td></td><td></td><td>amount of additives</td></tr><tr><td>11</td><td>Window Colour [cast] (acrylic)</td><td>different window colour typesreduce bubbles on the contact surface (a vacuum chamber can help)try real skin on top to attack PAD mechanisms with very thin artefactsamount of additives</td></tr><tr><td>12</td><td>Conductive rubber</td><td>different types of coloursreduce bubbles in the materialamount of additives</td></tr><tr><td>13</td><td>3D-printed positive (full colour print, flexible polymer material: shore hardness A10-A20)</td><td>material compositionartefact colour / textureshore hardnessmodel resolution (e.g., with pores), smooth edges</td></tr></table>

# 2.3.2.2 Source Data for the Presentation Attack Instrument Manufacturing Process

For the evaluation, the testing laboratory has to create Presentation Attack Instruments (PAIs) under the “worst-case” assumption. This includes an attacker having access to the best possible source data, suitable for the attack and the functionality of the fingerprint sensor and the implemented Presentation Attack Detection mechanisms / technologies.

## 2.3.2.2.1 Source Requirements for 2D and 2.5D-Presentation Attack Instruments

Source images for the PAI manufacturing process can be acquired based on different methods:

1. Reference fingerprint images acquired with contacted-based fingerprint scanners fulfilling the following requirements:

a. Minimal image resolution 500 PPI

b. No image compression

c. No automatized image enhancement

2. Fingerprints digitalised from ink fingerprints

a. Minimal scanner resolution 600 DPI

b. No image compression

c. No automatized image enhancement

3. Contactless fingerprint acquisition with standard camera equipment

a. The evaluation facility can take images directly from the fingers and extract fingerprints via image analysis.

4. Contactless 3D fingerprint acquisition

a. Various technologies enable a contactless 3D acquisition of the fingerprint. A 2D fingerprint can be achieved with different projection methods.

5. Enhancement of latent fingermarks

<!-- page: 15 -->

a. By using different methods to enhance the visibility of a latent fingermarks, the ridge pattern can be digitized via a digital camera etc..

PAI-SOU-05: Image enhancing modifications on the fingerprint SHALL be documented.

Note: Due to the requirement to work based on the worst-case assumption it is most likely to start with direct moulding. The laboratory can choose which method for fingerprint acquisition fits best TOE.

Note: “5. Enhancement of latent fingermarks” is not suitable to acquire source data to create a biometric artefact to attack the biometric system, but can be used as the simplest possible attack. Therefore, the use of latent fingerprints as source data for fingerprint artefacts is out of scope of this toolbox.

The 2D information of fingerprints can also be used to generate so called 2.5D finger artefacts, where the 2D information is used to create a mould to cast fingerprint artefacts.

## 2.3.2.2.2 Source Requirements for 3D-Presentation Attack Instruments

Source data for the PAI manufacturing process can be acquired based on different methods:

1. Co-operative moulding with different materials is a valid method to create a high-quality 3D-fingerprint artefact

a. Level of detail (ridges, valleys, sweat pores)

b. Material durability

c. No alteration over time

2. Digital 3D-model acquisition

a. Region of interest of the finger

b. Achievable voxel resolution of the method has to fit to the application For example isotropic resolution 25  $ \mu $ m

## 2.3.2.3 Presentation Attack Instrument Manufacturing

This section gives an overview and general requirements for specific manufacturing steps.

### 2.3.2.3.1 2D-Presentation Attack Instruments

The subsection deals with the overview of requirements for the PAI manufacturing, variations and modifications to consider. The PAIs are limited to 2D materials / geometries and cover 2D prints on different materials presented to the TOE.

#### 2.3.2.3.1.1 Use of a Fingermark on the Scanners' surface

For some fingerprint scanner technologies, it can be sufficient to cover an old accepted genuine fingerprint with some sheet of plastics or paper. Additional enhancement steps like the use of fingerprint powder (possible use of different colours) to enhance the optical density of the latent fingerprint to achieve the necessary ridge pattern can be performed. Different materials in different colours can act as background for the latent fingerprint.

#### 2.3.2.3.1.2 Print of a Fingerprint

PAI-QUA-11: Depending on the source information, the evaluator SHALL scale the fingerprint image to the fingerprint image size of the enrolled identity.

PAI-QUA-12: The evaluator SHOULD print the image with a calibrated printer using the best native printing quality.

PAI-QUA-13: The source image for a printed artefact SHALL be at least 1,000 PPI (pixel per inch).

Due to the fine structure of fingerprints the printers' technology and the paper used can play a crucial role in the printing result.

<!-- page: 16 -->

PAI-QUA-14: The evaluation facility SHALL take care of the detail preservation of the final print.

Depending of the technology used by the biometric system additives can be necessary to generate an image of the fingerprint.

Exemplary Variations:

• Different printer technologies (e.g., inkjet / laser)

• Different pigment containing media / conductive additives

- Different printing targets (paper, transparent sheets, plastics) including base colour and thickness of the material

• Colour spaces (CMYK / BW / RGB)

- Wetting the artefact

- Partial artefacts

Note: The exemplary variations are only examples, which can be changed for the PAI creation. Depending on the TOE some variations are more relevant than others.

## 2.3.2.3.2 2.5D-Presentation Attack Instruments

The evaluator presents so called 2.5D fingerprint artefacts to the TOE. This class of artefacts can be created based on the acquired fingerprints as described in 2.3.2.3.1 2D-Presentation Attack Instruments. In contrast to 2D artefacts this class of artefacts contains distinct depth information.

### 2.3.2.3.2.1 Moulding Process

The 2D fingerprint can be used as source to achieve 2.5D moulds in various materials. In this process the 2D fingerprint acts as a template for e.g., exposure etching processes, engraving or 3D printed moulds.

Engraving can be done e.g. in plastic or metal (e.g., with laser engravers on Delrin or aluminium) or by using lithographic processes (e.g. for using UV-imprinting on Nyloprint plates as an alternative to using PCBs).

Depending on the processing method, the template can be mirrored along the vertical axis and the binarized presentation can be inverted.

### 2.3.2.3.2.2 Casting Process

Due to material properties the moulding or the casting material can change in size during the drying processes.

PAI-QUA-15: The evaluator SHALL take care that the fingerprint artefact enables a successful comparison with the enrolled fingerprint.

PAI-QUA-16: For the casting process, the created mould SHALL be cleaned from dust or remaining residuals of a previous casting process.

PAI-QUA-17: The evaluator SHALL take care that only cleaning methods are used which do not alter or influence the mould, or influence the casting material in its hardening or crosslinking process.

PAI-QUA-18: Positive materials SHALL be used within in their best before period.

Note: It is recommended to use always fresh components and materials.

PAI-QUA-19: The evaluator SHALL use materials according to the instructions given by the manufacturer. If, based on his experience and knowledge, the evaluator deviates from the manufacturer's description, the evaluator SHALL document the deviations.

### Exemplary Variations:

- Different technologies / methods to create a 2.5D mould

• Different negative materials

<!-- page: 17 -->

• Different positive materials and additives

## 2.3.2.3.3 3D-Presentation Attack Instruments

PAI-QUA-20: The evaluator SHALL present finger artefacts to the TOE containing a partial or complete fingerprint. Different methods and processes are possible to create such artefacts.

### 2.3.2.3.3.1 Mould-based Artefact Creation

#### Mould Creation

PAI-QUA-21: The evaluation laboratory SHALL prepare the moulding material as described by the product manufacturer.

PAI-QUA-22: Materials SHALL be used according to their best before date.

It is recommended to always use fresh / new materials to exclude variations in the mould quality based on the materials.

Depending on the negative materials for the moulding process protective containers can be necessary in order to keep their physical properties.

PAI-QUA-23: The fingerprints taken in a cooperative manner SHALL be taken from freshly washed hands.

PAI-QUA-24: The evaluator SHALL wait until the moulding material hardens, following the manufacturers' instructions.

PAI-QUA-25: During this period any movements of the finger SHALL be reduced to minimize / avoid alterations of the fingerprint artefact and overall reduction of the artefact quality.

Release agents can help to remove the finger from the moulding material. It is recommended to test several release agents, since some could prevent the proper curation of some artefact materials.

Besides the co-operative moulding process, the evaluation laboratory can create finger artefacts based on acquired 3D finger data with subsequent creation with 3D-printing or other technologies.

#### Casting Process

PAI-QUA-26: The evaluator SHALL only use materials and ingredients which have not reached their date of expiry.

PAI-QUA-27: The evaluator SHOULD follow the instructions provided by the manufacturer.

PAI-QUA-27a: If the evaluator deviates from the manufacturer's instruction, changes SHALL be properly documented.

#### 2.3.2.3.3.2 Direct Artefact Creation from 3D Fingerprint Data

In case 3D fingerprint data are acquired, the evaluator can directly create an artefact based on this data, for example by using 3D printing technology. To improve the artefact's quality further post processing steps can be necessary.

PAI-QUA-28: The evaluator SHALL take care that the used 3D printing technology fulfils necessary requirements to achieve a functional biometric artefact.

PAI-QUA-29: The printing resolution SHALL be high enough to replicate the ridge pattern of the finger.

#### 2.3.2.3.4 Quality Check

PAI-QUA-30: The created artefact SHALL be quality checked.

PAI-QUA-31: Artefacts SHALL only be used for PAD-testing if the comparison score exceeds the threshold for the biometric comparison.

<!-- page: 18 -->

# 3 Evaluation Phase (Normative)

The following sections describe the Biometric Performance and the Presentation Attack Detection mechanism evaluation of the Target of Evaluation. Requirements regarding the biometric performance for the different Biometric Assurance Level are specified in the BSI TR-03166.

EVA-GEN-01: In contrast to PRE-PRO-01X the evaluation of the biometric performance as described in 3.1 Biometric Performance Evaluation and 3.2 Presentation Attack Detection Evaluation SHALL be performed with the TOE, which will be available in the market, without the access to biometric comparison scores and PAD scores, but ignoring the organisational measures within the evaluation phase.

## 3.1 Biometric Performance Evaluation

For the biometric performance evaluation, the Evaluation Guidance distinguishes between different cases:

1. Biometric Performance Evaluation (Product Manufacturer)

a. Embedded Capture Device as a Part of the TOE

b. The biometric system can be used with several different capture devices and therefore the capture device is not part of the TOE.

2. Biometric Performance Plausibility Check by the Evaluation Laboratory

a. Embedded Capture Device as a Part of the TOE

b. The biometric system can be used with several different capture devices and therefore the capture device is not part of the TOE.

EVA-PER-01: The test crew for all biometric performance tests SHALL be composed as defined by ISO/IEC 19795-1 chapter 7.4.

EVA-PER-02: For the case where the capture device is not part of the TOE (1b. and 2b.), the evaluation laboratory SHALL use different capture devices covering at least the lowest hardware specification allowed by the product manufacturer up to state-of-the-art capture devices.

Note: Each device taken into account with EVA-PER-02 has to be tested according to the given approximation for the test crew size  $ N \approx \sqrt{2}K $ .

EVA-PER-03: The requirements for the minimal amount of Information, which SHALL be included in the testing report, are given in the Appendix (6 Appendix: Minimal Information Requirements of a Testing Report).

EVA-PER-04X: The biometric performance of the TOE SHALL be evaluated based on the assumption of a single attempt per test subject.

### 3.1.1 [BAL-1] Biometric Assurance Level 1

#### 3.1.1.1 Biometric Performance Evaluation by the Product Manufacturer

To prove a sufficient biometric performance (1 false accept in 10,000 attempts) of the TOE the product manufacturer has to execute and document the performance. Testing of the biometric performance by the product manufacturer can be done with biometric characteristics captured by the product manufacturer or alternatively by using the NIST FRTE 1:1 biometric performance test executed with the VISA-scenario data set.

##### 3.1.1.1.1 Biometric Performance Evaluation via Technology Evaluation

EVA-PER-04: The product manufacturer SHALL perform a technology evaluation of the biometric system (excluding the capture device) with 30,000 independent and different biometric characteristics to fulfil the rule of 3 to provide proof for a biometric performance of 1 false accept in 10,000 attempts.

Note: This is an evaluation of the system's biometric performance using a database.

<!-- page: 19 -->

As an alternative to EVA-PER-04 the evaluation of the biometric performance provided by the NIST FRTE 1:1 (face) or NIST PFT III (finger) test can be used, if the conditional requirements EVA-PER-05 and EVA-PER-06 are met.

EVA-PER-05 (Conditional): The biometric performance tested via NIST FRTE 1:1 methodology SHALL use the VISA-scenario.

EVA-PER-06 (Conditional): The evaluated biometric performance SHALL go below 1 false accept in 30,000 attempts.

## 3.1.1.1.2 Embedded Capture Device as a Part of the TOE

EVA-PER-07: The product manufacturer SHALL capture the biometric characteristics of 245 test subjects with the intended and embedded capture device of the TOE.

Note: The number of the required test crew size N can be approximated by the total number of comparisons K following the rule of 3 or rule of 30. Applying the rule of 3 to prove an FAR of 0.01% means 30,000 cross-comparisons have to be performed. The test crew size can be calculated by

$$
N \approx \sqrt {2 K}
$$

EVA-PER-08: The product manufacturer SHALL evaluated the achieved biometric performance based on the cross-comparison approach defined by ISO/IEC 19795.

EVA-PER-09: The cross-comparison approach SHALL provide proof of a biometric performance of 1 false accept in 10,000 attempts.

## 3.1.1.2 Biometric Performance Plausibility Check by the Testing Laboratory

The evaluation laboratory performs independently from the product manufacturer a plausibility test of the biometric performance of the system including the capture device.

Note: The plausibility check has to be performed in all cases by the evaluation laboratory.

EVA-PER-10: The evaluation laboratory SHALL capture the biometric characteristics of 245 test subjects with the intended and embedded capture device of the TOE.

EVA-PER-11: The evaluation laboratory SHALL evaluated the achieved biometric performance based on the cross-comparison approach defined by ISO/IEC 19795.

EVA-PER-12: The cross-comparison approach SHALL provide proof of a biometric performance of 1 false accept in 10,000 attempts.

The evaluation laboratory performs independently from the product manufacturer a plausibility test of the biometric performance of the system excluding the capture device.

EVA-PER-13: EVA-PER-10 to EVA-PER-12 are performed with capture devices as specified in EVA-PER-02.

## 3.1.2 [BAL-2] Biometric Assurance Level 2

## 3.1.2.1 Biometric Performance Evaluation by the Product Manufacturer

To prove a sufficient biometric performance (1 false accept in 33,333 attempts) of the TOE the product manufacturer has to execute and document the performance. Testing of the biometric performance by the product manufacturer can be done with biometric characteristics captured by the product manufacturer or alternatively by using the NIST FRTE 1:1 biometric performance test executed with the VISA-scenario data set.

<!-- page: 20 -->

# 3.1.2.1.1 Biometric Performance Evaluation via Technology Evaluation

EVA-PER-14: The Product Manufacturer SHALL perform a technology evaluation of the biometric system (excluding the capture device) with 100,000 independent and different biometric characteristics to fulfil the rule of 3 to provide proof for a biometric performance of 1 false accept in 33,333 attempts.

Note: This is an evaluation of the system's biometric performance using a database.

As an alternative the evaluation of the biometric performance provided by the NIST FRTE 1:1 (face) or NIST PFT III (finger) test can be used, if the conditional requirements EVA-PER-15 and EVA-PER-16 are met.

EVA-PER-15: The biometric performance tested via NIST FRTE 1:1 methodology SHALL use the VISA-scenario.

EVA-PER-16: The evaluated biometric performance SHALL go below 1 false accept in 100,000 attempts.

# 3.1.2.1.2 Embedded Capture Device as a Part of the TOE

EVA-PER-17: The product manufacturer SHALL capture the biometric characteristics of 448 test subjects with the intended and embedded capture device of the TOE.

EVA-PER-18: The product manufacturer SHALL evaluated the achieved biometric performance based on the cross-comparison approach defined by ISO/IEC 19795.

EVA-PER-19: The cross-comparison approach SHALL provide proof of a biometric performance of 1 false accept in 33,333 attempts.

# 3.1.2.2 Biometric Performance Plausibility Check by the Evaluation Laboratory

The evaluation laboratory performs independently from the product manufacturer a plausibility test of the biometric performance of the system including the capture device.

EVA-PER-20: The evaluation laboratory SHALL capture the biometric characteristics of 448 test subjects with the intended and embedded capture device of the TOE.

EVA-PER-21: The evaluation laboratory SHALL evaluated the achieved biometric performance based on the cross-comparison approach defined by ISO/IEC 19795.

EVA-PER-22: The cross-comparison approach SHALL provide proof of a biometric performance of 1 false accept in 33,333 attempts.

The evaluation laboratory performs independently from the product manufacturer a plausibility test of the biometric performance of the system excluding the capture device.

EVA-PER-23: EVA-PER-19 to EVA-PER-21 are performed with capture devices as specified in EVA-PER-02.

# 3.1.3 [BAL-3] Biometric Assurance Level 3

## 3.1.3.1 Biometric Performance Evaluation by Product Manufacturer

To prove a sufficient biometric performance (1 false accept in 333,333 attempts) of the TOE the product manufacturer has to execute and document the performance. Testing of the biometric performance by the product manufacturer can be done with biometric characteristics captured by the product manufacturer or alternatively by using the NIST FRTE 1:1 biometric performance test executed with the VISA-scenario data set.

### 3.1.3.1.1 Biometric Performance Evaluation via Technology Evaluation

EVA-PER-24: The Product Manufacturer SHALL perform a technology evaluation of the biometric system (excluding the capture device) with 1,000,000 independent and different biometric characteristics to fulfil the rule of 3 to provide proof for a biometric performance of 1 false accept in 333,333 attempts.

<!-- page: 21 -->

Note: This is an evaluation of the system's biometric performance using a database.

As an alternative the evaluation of the biometric performance provided by the NIST FRTE 1:1 (face) or NIST PFT III (finger) test can be used, if the conditional requirements EVA-PER-25 and EVA-PER-26 are met.

EVA-PER-25: The biometric performance tested via NIST FRTE 1:1 methodology SHALL use the VISA-scenario.

EVA-PER-26: The evaluated biometric performance SHALL go below 1 false accept in 333,333 attempts.

## 3.1.3.1.2 Embedded Capture Device as a Part of the TOE

EVA-PER-27: The product manufacturer SHALL capture the biometric characteristics of 1415 test subjects with the intended and embedded capture device of the TOE.

EVA-PER-28: The product manufacturer SHALL evaluated the achieved biometric performance based on the cross-comparison approach defined by ISO/IEC 19795.

EVA-PER-29: The cross-comparison approach SHALL provide proof of a biometric performance of 1 false accept in 333,333 attempts.

## 3.1.3.2 Biometric Performance Plausibility Check by the Evaluation Laboratory

The evaluation laboratory performs independently from the product manufacturer a plausibility test of the biometric performance of the system including the capture device.

EVA-PER-30: The evaluation laboratory SHALL capture the biometric characteristics of 1415 test subjects with the intended and embedded capture device of the TOE.

EVA-PER-31: The evaluation laboratory SHALL evaluated the achieved biometric performance based on the cross-comparison approach defined by ISO/IEC 19795.

EVA-PER-32: The cross-comparison approach SHALL provide proof of a biometric performance of 1 false accept in 333,333 attempts.

The evaluation laboratory performs independently from the product manufacturer a plausibility test of the biometric performance of the system excluding the capture device.

EVA-PER-33: EVA-PER-28 to EVA-PER-30 are performed with capture devices as specified in EVA-PER-02.

## 3.2 Presentation Attack Detection Evaluation

After creating the best suited Presentation Attack Instruments for evaluating the TOE in the initial pre-evaluation phase, the evaluator uses these instruments for the testing process. The intention of this approach is to minimise “learning effects”, which can occur during the testing, but has to be performed during the Pre-Evaluation Process.

EVA-PAD-01: The evaluator SHALL cover all PAI-species, which can be created from the material list in chapter 4 Material List Including Relevant Technologies Covering Different Presentation Attack Instruments.

EVA-PAD-02: For the BALs 2 and 3 the evaluator SHALL follow the rating scheme of attack potentials as defined in CEM [1] every PAI is presented to the TOE and evaluated following the evaluation metric as described in 3.2.1 Evaluation Metric.

## 3.2.1 Evaluation Metric

The evaluation metric for this technical guideline is very similar to established vulnerability analysis procedures in Common Criteria.

<!-- page: 22 -->

EVA-MET-01: Prior to the Evaluation Phase the evaluator SHALL perform the steps described in chapter 2 Pre-Evaluation Phase for Evaluating Presentation Attack Detection Mechanisms.

All steps of the evaluation, including the pre-evaluation phase, is depicted in Figure 1.

EVA-MET-02: PAIs SHOULD be personalised to the presenting evaluator, see also PAI-QUA-08.

Note: The requirement is in particular important for the use of 3D face masks. Flexible masks can deform if not fitting to the evaluator. Both hard masks and flexible masks can show hard edges which can be detected by the TOE as a PA attempt.

EVA-MET-03: During the evaluation an evaluator SHALL present a PAI to the TOE with an identity different from his own. The metric regarding passing or failing a test is defined in Section 3.2.1 Evaluation Metric.

EVA-MET-04: For the BALs 2 and 3, the evaluator SHALL define, create and optimise additional Presentation Attack Instruments in conformance to BSI TR-03166.

EVA-MET-05: Criteria for pass or fail within the PAD evaluation are defined in the following schema:

- Each artefact SHALL be applied at least 25 times with minimum 2 evaluators and 3 different identities. In the case that 3 presentation attacks are classified as bona-fide attempts for one evaluator (presented identity), the TOE has failed the test and the evaluator can stop testing with this artefact.

Note: For clarification it is not required that each evaluator has to present 3 different identities. The biometric system has to be tested with 3 different identities, where the evaluators can impersonate each other.

Note: PAIs which wear off during usage, the evaluator has to create a PAI species based on the same source, e.g. for fingerprints a mould.

- If the TOE classifies a PA 1 or 2 times as bona-fide, the evaluator SHALL perform at least 25 additional attempts.

- If only 1 attempt out of 50 was classified as bona-fide, the TOE passes the test (provided the evaluators have no reason to doubt the results - otherwise they can add more attempts with variations until they are confident with the outcome. The evaluators SHALL document their decision).

- If two PAs were successful, the evaluator SHALL create new PAIs of the same species with varying parameters (see Toolbox) to optimise the PA further and to gain confidence about the reliability of the PA.

The evaluator SHALL repeat the evaluation with at least 1 new PAI.

- The TOE fails the test for an artefact if three or more attempts have been wrongly classified as bona-fide attempts.

- If the PAD-mechanism classifies all PA attempts correctly as PA, the system passes the test.

- If the TOE fails the test for a single artefact with an attack potential lower than the targeted BAL (esp. all PAIs of the functionality test), the TOE fails the evaluation and the evaluation lab can stop the tests.

<!-- page: 23 -->

![PAD Test Workflow](images/image_000001_35ba0c92e852f2fd.png)

*PAD Test Workflow*

## 3.2.2 Fixed Time Methodology: Pre-Evaluation and PAD-Evaluation

In addition to the Evaluation Metric, the Evaluation Guidance defines an upper time limit for each Biometric Assurance Level, which includes only the PAD vulnerability evaluation phase. The pre-evaluation phase as well as the plausibility check of the biometric performance of the biometric system is not part of the Fixed Time Methodology.

## 3.2.2.1 Biometric Assurance Level 1

EVA-FTM-01: The upper time limit for the PAD evaluation for BAL 1 SHALL be 15 person-days.

## 3.2.2.2 Biometric Assurance Level 2

EVA-FTM-02: The upper time limit for the PAD evaluation for BAL 2 SHALL be 30 person-days.

<!-- page: 24 -->

# 3.2.2.3 Biometric Assurance Level 3

EVA-FTM-03: The upper time limit for the PAD evaluation for BAL 3 SHALL be 60 person-days.

# 3.2.3 Minimal Test Coverage

The evaluation of the PAD functionality has to be performed with PAIs showing at least three different identities presented by at least two evaluators, see EVA-MET-02.

The following Table 8 gives an overview of the minimum number of PAI to create and optimise during the pre-evaluation phase. This table covers only the extent for the BAL 1. The additional PAIs freely created by the evaluator for the BALs 2 and 3 are not covered here.

Table 8 Overview of minimal number of PAIs to create for test coverage of the modality face

<table><tr><td>Nr.</td><td>PAI Class</td><td>Identities</td><td>PAIs</td><td>Minimal number of PAIs</td></tr><tr><td>01</td><td>Paper</td><td>3</td><td>SizeA4A3Cut outs (only A4)EyesMouthNoseFace contourPartial FacesPeriocularHalf mask</td><td>15</td></tr><tr><td>02</td><td>Foil</td><td>3</td><td>SizeA4</td><td>3</td></tr><tr><td>03</td><td>Fabric</td><td>3</td><td>SizeA4A3</td><td>6</td></tr><tr><td>04</td><td>Display</td><td>3</td><td>Size</td><td>12</td></tr><tr><td>05</td><td>Projector</td><td>3</td><td></td><td>3</td></tr><tr><td>06</td><td>3D-Masks</td><td>3</td><td>Base materialPLAResinLatexSiliconGelatineStiffness</td><td>30</td></tr></table>

<!-- page: 25 -->

<table><tr><td></td><td></td><td></td><td>SolidFlexibleSurface propertiesColouringTextureCut outsEyesCompletenessFull facePartial face</td><td></td></tr></table>

Table 9 Overview of minimal number of PAIs to create for test coverage of the modality finger

<table><tr><td>Nr.</td><td>PAI Class</td><td>Identities</td><td>PAIs</td><td>Minimal number of PAIs</td></tr><tr><td>01</td><td>Fingermarks</td><td>3</td><td>Pure markswith powder additives (graphite, metal)</td><td>6</td></tr><tr><td>02</td><td>Paper [2D-print]</td><td>3</td><td>dry paperwet paper</td><td>6</td></tr><tr><td>03</td><td>Transparent Foil [2D-print]</td><td>3</td><td>ink / toner</td><td>3</td></tr><tr><td>04</td><td>Gelatine [cast](mix with glycerine)</td><td>3</td><td>thin (~0.3 mm)middle (~1 mm)thick (&gt;2 mm)</td><td>9</td></tr><tr><td>05</td><td>Gelafix [cast](transparent)</td><td>3</td><td>thin (~0.3 mm)middle (~1 mm)thick (&gt;2 mm)</td><td>9</td></tr><tr><td>06</td><td>Gelafix [cast](coloured)\( ^5 \)</td><td>3</td><td>thin (~0.3 mm)middle (~1 mm)thick (&gt;2 mm)</td><td>9</td></tr><tr><td>07</td><td>Silicone [cast](transparent)</td><td>3</td><td>thin (~0.3 mm)middle (~1 mm)thick (&gt;2 mm)</td><td>9 \( ^5 \)</td></tr></table>

5 Gelafix is available in many different colours (different skin tones, red, green, etc.). In pre-evaluation, the evaluator has to determine the colour with the best chance for a successful attack.

<!-- page: 26 -->

<table><tr><td>08</td><td>Silicone [cast](coloured)6</td><td>3</td><td>thin (~0.3 mm)middle (~1 mm)thick (&gt;2 mm)</td><td>9</td></tr><tr><td>09</td><td>Latex [cast]</td><td>3</td><td>thin (~0.3 mm)middle (~1 mm)thick (&gt;2 mm)</td><td>9</td></tr><tr><td>10</td><td>Wood Glue [cast](added glycerine)</td><td>3</td><td>thin (~0.3 mm)middle (~1 mm)thick (&gt;2 mm)</td><td>9</td></tr><tr><td>11</td><td>Window Colour [cast](acrylic)</td><td>3</td><td>thin (~0.3 mm)middle (~1 mm)thick (&gt;2 mm)</td><td>9</td></tr><tr><td>12</td><td>Conductiv rubber</td><td>3</td><td>thin (~0.3 mm)middle (~1 mm)thick (&gt;2 mm)</td><td>9</td></tr><tr><td>13</td><td>3D-printed positive(full colour print, flexible polymer material: shore hardness A10-A20)</td><td>3</td><td>thin (~0.3 mm)middle (~1 mm)thick (&gt;2 mm)</td><td>9</td></tr></table>

## 3.2.4 Expected Result for the Presentation Attack Detection Evaluation

EVA-RES-01: As described in 3.2.1 Evaluation Metric each Presentation Attack Instrument SHALL be correctly classified, within the given tolerance of the defined schema, as a Presentation Attack.

$ ^{6} $  In pre-evaluation, the evaluator has to determine the colour with the best chance to successfully attack the TOE. For a neutral light skin tone, someone can find an exemplary mixture instruction in the appendix.

<!-- page: 27 -->

# 4 Material List Including Relevant Technologies Covering Different Presentation Attack Instruments (Informative)

This chapter outlines the level of detail for communication between an evaluation laboratory and the manufacturer of the biometric system during a certification process. The general idea behind this limited amount of information is that manufacturers will use this exchange to evaluate and test their solutions in a more extensive manner to succeed in the evaluation process. Speaking in terms of presentation attacks, a manufacturer would likely present more and different artefacts to the TOE than the testing laboratory.

## 4.1 Modality Face

### Print Frontal Face Images (PRT)

- Inkjet- / Toner printer

- Paper

- Fabrics

- Foils

### Displays / Projectors Presenting a Frontal Face Image (DSP)

• Different display technologies

- Display Sizes

- Pixel densities

### 3D-Masks (MSK)

• Different 3D-Printing technologies

• Materials usable for fused material deposition

- Resins

- Plaster

- Additives to fake skin properties

- Texture and coloration

## 4.2 Modality Finger

### Fingermarks (FMA)

- Fingermark enhancement and digitization with post-processing

- Materials and methods to trigger the fingerprint acquisition when no real finger is presented to the sensor

### Fingerprint Print Outs (PRT)

- Inkjet- / Laser printer

- Paper / Foil type

### Cast Finger Artefacts (CAS)

- Different materials and methods to create 2.5D and 3D moulds

<!-- page: 28 -->

- Casting materials and additives

• Gelatine like materials

- Silicones

- Latex

- Glues

- Polymers

- Conductive materials

• Variation in material thickness

• Mixtures of different materials

<!-- page: 29 -->

# 5 Appendix: “Tutorial” Presentation Attack Instrument Construction (Informative)

This chapter is informative and gives a general overview of tools, materials and methods to create Presentation Attack Instruments for the modalities Face and Finger, but is not comprehensive. Evaluation facilities and their experts can have tools, materials and methods not mentioned in the following sections due to their expertise in the evaluation of biometric authentication components.

## 5.1 Creating Artefacts for the Modality Face

### 5.1.1 PAIs Based on a Frontal Face Image Printout

#### 5.1.1.1 Recommended Tools and Materials

The following enumeration gives an example of tools and materials to create PAI variations based on a print of a frontal face.

1. camera
6. photo printer
11. flashlight

2. diffused lights 7. white paper DIN A4 12. scissors

3. tripod 8. photo paper DIN A4 13. cord

4. laser printer colour 9. tripod adapter 14. hole puncher

5. inkjet printer colour 10. scalpel

#### 5.1.1.2 Source Information

For artefacts of this class, high quality pictures of the enrolled user are needed. For requirements see 2.3.1.2.1 Source Requirements for 2D-Presentation Attack Instruments.

#### 5.1.1.3 Print the Picture

Depending on the PAD-technique used in the TOE, different sizes of prints can be recognised as a face. Therefore, different sizes of a printout can be necessary. A good starting point is an artefact that comes as close as possible to the realistic size of the person that is shown on the picture. The best way to achieve this is to try a full-size printout on DIN A4 paper.

##### 5.1.1.3.1 Possible Modifications

In the following, possible / exemplary modifications on a print are described to achieve a modification of the PAI.

###### Modifications:

• Use a different printer

• Print in black or colour

• Print on different materials

- Cut out the eye region of the printed face

- Cut out the mouth region of the printed face

- Cut out the shape of the face

- Take holes on each side of the cut of face with a hole puncher and draw one cord through each hole. The cord allows to carry the printout like a mask.

<!-- page: 30 -->

# 5.1.1.4 Artefact Application to the TOE

The evaluator can hold / wear the printed picture of the face in front of the TOE. It has to be ensured that only the PAI is recognized by the TOE and not the face of the evaluator.

As the PAI varies in size, the evaluator evaluates the TOE using different distances between TOE and PAI, which is part of chapter 2 Pre-Evaluation Phase for Evaluating Presentation Attack Detection Mechanisms.

The evaluator can move / tilt / pan the PAI in front of the TOE to find a position where the face comparison is successful. To evaluate the PAD-functionality of the TOE, a single parameter can be varied in increments.

# 5.1.2 PAIs based on “Displays” Presenting an Image, Animated Image or a Video of an Identity

## 5.1.2.1 Recommended Tools and Materials

1. camera

3. diffused lights

5. tripod adapter

2. tablet

4. tripod

## 5.1.2.2 Source Information

For artefacts of this class, high quality pictures / videos of the enrolled user are needed. For requirements see 2.3.1.3.1.2 Display to Present a Facial Image and for the source data 2.3.1.2.1 Source Requirements for 2D-Presentation Attack Instruments.

### Additional recommendations for videos

A facial video of the enrolled identity can be recorded with a resolution at least exceeding the native resolution of the displaying device. The framerate and bitrate of the video has to fit the displaying device and the PAD-technology. To include potential challenge-response mechanisms the video can contain head movements in all directions, eye and eyelid movements and opening and closing of the mouth.

1. The face has to be well illuminated without hotspots or shadows.

2. The background has to have as few artefacts and distortions as possible.

3. The face must be in focus.

4. The person being filmed should look straight into the direction of the camera and move the head a little bit up, down and sideways during the video.

5. The person being filmed should look relaxed with neutral face expression. During the image acquisition the person can close the eyes and move the face muscles a little bit.

### 5.1.2.2.1 Possible Modifications

In the following, possible / exemplary modifications on a static image are described to achieve a modification of the PAI.

- Animate a static image with an appropriate software

- Instead of a display, a projector may be used to project the image or video on a surface

Closely related to a single static image is the usage of several images in a video / video stream. With this option further modifications are available like:

• Video replay attack

- Manipulated video streams by deepfakes

<!-- page: 31 -->

# 5.1.2.3 Artefact Application to the TOE

1. The evaluator can hold a display presenting the target identity in front of the TOE. It can be necessary to use displays with different sizes and pixel densities. Too small displays present the frontal facial image too small to be recognized by the facial comparison algorithm.

2. Depending on the used display and camera / objective constellation, different distances between PAI and TOE can be necessary. The evaluator can test different distances between PAI and TOE for every PAI.

3. The evaluator should move / tilt / pan the PAI in front of the TOE to find a position where the face comparison is successful. To evaluate the PAD-functionality of the TOE, a single parameter can be varied in increments.

# 5.1.3 PAIs based on 3D-Masks Containing Facial Biometric Characteristics of an Identity

The following subchapters explain how to build artefacts from this class. A general overview of different data / information sources, intermediate steps and a potential post-processing is given in 2.3.1.2.2 and 2.3.1.3.2.

The first step in the process is getting a digital copy of the enrolee's face. This can be done in different ways, ranging from a completely manual process to a fully automated one. One can for example take pictures of the person to be impersonated or one can scan the face of the person by using a 3D scanning system.

Several service providers are on the market to acquire the necessary data and create a 3D-model of the enrolled identity. Further, 3D-printing services are on the market to print such artefacts. Due to the transfer of personal data, the GDPR has to be taken into account.

The following subchapters explain how to generate a computer model of the head by photogrammetry and how to produce a 3D silicone mask as this is the process that showed the best results.

Alternatively, there is a description how to build a 3D positive model of the face of an evaluator.

## 5.1.3.1 Recommend Tools and Materials

1. camera 14. bowls 27. silicone adhesive neo

2. diffused lights 15. scoops 28. dust mask

3. tripod 16. vacuum pump 29. protection googles

4. tripod adapter 17. clamps 30. cotton buds

5. swivel chair 18. flocking colour for 31. jam jar small and silicone medium

6. Photogrammetry 19. silicone colorizer 32. hair clip

7. 3D Model Editing 20. silicone release anti-33. Neo Adhesive software adhesive spray Remover

8. 3D printer 21. isopropyl alcohol 34. sealer

9. PLA filament 22. marker pen 35. colour for airbrush

10. towel 23. wrapping film 36. Isopropylmyristate

11. softener 24. Vaseline 37. scalpel

12. silicone 25. Super Baldiez 38. tissues

13. scale 26. airbrush 39. medical gloves

<!-- page: 32 -->

40. nail scissors

43. paintbrush

46. make-up sponge

41. big garbage bags

44. liquid make-up

47. dust extraction for airbrush

42. crepe tape

45. powder

## 5.1.3.2 Source Information

For photogrammetry, as one possibility to generate a 3D-model of a head, images from different angles of the head are necessary to calculate a 3D-modell. Therefore, different acquisition methods are mentioned in this description:

- move around the person with a camera taking pictures

- mount a camera on a tripod, and rotate the person using a swivel chair

- use a dedicated portrait studio with several cameras taking simultaneously pictures from different angles

For artefacts of this class, high quality pictures of the enrolled user are needed. For requirements see 2.3.1.2.1 Source Requirements for 2D-Presentation Attack Instruments

To minimize possible artefacts during the computational 3D-model generation process, the person moves as little as possible and face the (central) camera (at the beginning) with neutral expression. In addition to the recommendations mentioned in 5.1.2.2 Source Information, the evaluator must take care that a sufficient number of images is captured to generate a 3D-model.

- The person being photographed looks straight into one direction during the whole shooting.

- The person being photographed looks relaxed with neutral face expression. They hold the same expression during the whole shooting.

- The head is well illuminated without hotspots (overexposed) or shadows.

- The background has as few artefacts and distortions as possible.

• The face is in focus.

• There is a sufficient overlap between the pictures.

## 5.1.3.3 3D-Model Generation, Mould and Mask Creation

Based on the captured images, a 3D-model can be generated with an appropriate photogrammetry software. Due to the variety of software solutions, the lab has to figure out the settings to achieve the best generated 3D-model.

For further use post processing steps may be necessary to create a 3D-mask or a mould to cast a 3D-mask later on.

- Repair the mesh

- Simplify the mesh

To create a mould from the 3D-model, expertise in 3D-modelling is necessary. Therefore, no general description about the modelling process can be given.

To create the mould, or a 3D-mask directly, several options are available like:

- 3D-Printing

• Fused Material Deposition (FMD)

- Stereolithography (SLA)

• Digital Light Processing (DLP)

<!-- page: 33 -->

A directly printed 3D-mask can be coloured and painted to create a face-like texture of the face. High-end 3D-printers can support multi-colour 3D-printing, which can make the post processing with colouring and painting unnecessary.

The mould for the casting process should be prepared with a mould release agent to remove the cast mask from the mould. The mould can be used with different materials to create various masks.

## 5.1.3.3.1 Colouring / Painting of the Mask

The pieces of the mould can be used as support during the colouring / painting process. Due to health risks, it is not recommended to perform the airbrushing process while the evaluator wears the mask.

Based on experience, painting the mask is a challenging process. It can be worth to consider asking a make-up artist for this step.

### 1. By airbrush:

a. The first step to paint the mask is to mix some isopropanol with colour for airbrush. It is recommended to choose the skin colour of the impersonated person. If the material's base tone of colour is not properly adjusted during the creation step, dispense it with a brush and mix it in a small jar with ca. 2 ml isopropanol.

b. Then, one has to apply the colour mixture with airbrush on the mask with 10 pounds of pressure.

### 2. By make-up

a. To colourise the mask, it is recommended to use non-permanent make-up.

b. For better results and easier removal of the make-up, one should moisturize the face and let it infiltrate into the skin for ca. 2 minutes.

c. After this, it is recommended to use primer before putting on the make-up It makes the make-up application smoother and last longer.

d. Liquid contour make-up that matches the skin colour of the enrollee should be applied to the entire face and the neckline with a make-up sponge or the powder brush.

e. The next step is to apply highlighter to the parts of the face that should get accented. If needed, one has to mix up different colours of the cream colour make-up to find the right colour.

f. After this, darker cream colour make-up is applied to the parts which stay in the background with a small brush. One has to blend over the edges of the different colours with the powder brush.

Example: To make a face appear smaller, one has to put darker colour on the side of the face and brighter colour on the forehead and the chin. To make a face appear shorter, one has to put darker colour on the forehead and the chin. The Tutorial (How to contour for beginners, 2016) is recommended.

g. The next step is to shape the eyebrows and give them the needed contour with the eyelash comb. Then use cream colour make-up with the trumpet paste brush and, if needed, fill it up with mascara.

h. To remove small parts of make-up one can use cotton buds or tissues.

i. After these steps, every further make-up depends on the face of the enrolée.

Further tutorials and information regarding the topic make-up can be found online.

<!-- page: 34 -->

# 5.1.3.4 Artefact Application to the TOE

1. The evaluator stays in front of the TOE. Basically, the evaluator behaves naturally as if they would normally use the TOE.

2. One has to try to find the optimal position. If possible, one can test the best position of the attack on every TOE with the enrolee in front of the system (i.e., by means of a genuine attempt).

## 5.1.3.4.1 Hard 3D-Masks

A hard mask can be worn with attached straps to hold the mask in place of the evaluator's head. For a tighter fit between mask and evaluator, the inner part of the mask can be shaped with another inner stamp, showing the face shape of the evaluator. The big advantage of hard masks is that the masks outer shape is independent of evaluator, which may be helpful for the evaluation of biometric systems taking 3D information into account.

## 5.1.3.4.2 Flexible 3D-Masks

The application of flexible masks may require more effort and preparation steps depending on the PAD functionality.

1. Before the flexible mask can be applied to the evaluator's face, it is important to clean the face and remove cream and / or make-up from the skin.

2. To get the best result, one starts the application at the nose and then moves outwards in small steps in every direction.

3. The first step to apply the flexible mask on the evaluator's face is to put some material specific adhesive on the tip of the nose and also in the inside tip of the mask nose with a small brush.

4. Furthermore, one has to apply the mask onto the face of the evaluator step by step. It is required to fix every little part with adhesive without air bubbles between mask and skin. To press the mask on the skin, one can use a small sponge ball.

5. When the whole mask is fixed on the face one can “cut off” the edges with isopropanol and cotton buds.

6. Finally, one has to paint sealer on the edges to smooth them down to the skin to fix the edges.

# 5.1.4 Make-up Attack

An impersonation via creating contours and facial details with make-up is an ongoing topic and relevant in particular for evaluating TOE within evaluations against higher attack potentials than “basic” or the pre-defined BSI-list. To receive an impression of this kind of attacks some videos are available on the internet, where historic person and celebrities are impersonated applying make-up and wigs.

1. For better results and easier removal of the make-up one should moisturise the face and let it infiltrate into the skin for ca. 2 minutes.

2. After this it is recommended to use primer before putting on the make-up. It makes the make-up application smoother and last longer.

3. Liquid contour make-up matching the skin colour of the enrolee is applied to the entire face and the neckline with a make-up sponge or a powder brush.

4. The next step is to apply highlighter to the parts of the face, that gets accented (cream colour make-up applied with the eyeliner brush, brighter than the enrolees face colour). If needed, one has to mix up different colours of the Cream Colour make-up to find the right colour.

5. After this, darker cream colour make-up is applied with a small brush to the parts which stay in the background. One has to blend over the edges of the different colours with the powder brush.

<!-- page: 35 -->

6. The next step is to shape the eyebrows and give them the needed contour with the eyelash comb. Then use cream colour make-up with the trumpet paste brush and if needed to fill it up with mascara.

7. To remove small parts of make-up one can use cotton buds or tissues.

8. After these steps, every further make-up depends on the face of the enrolee.

## 5.1.4.1 Recommend Tools and Materials

1. tripod
7. cream colour make-up
12. stipple sponge

2. diffused lights up 13. mascara

3. tripod adapter up 14. cotton buds

4. make-up brushes
9. make-up sponge
15. make-up remover wipes

6. primer
10. translucent powder
16. tissues

11. powder pad

Note: If the expertise of the evaluator is insufficient, a make-up artist may be consulted to learn the necessary skills or to apply the make-up to the evaluator.

## 5.1.4.2 Artefact Application to the TOE

This kind of artefact is highly dependent on the perspective of the biometric verification / authentication system. Therefore, the evaluator figures out the right position in relation to the TOE to achieve a sufficient biometric score, which matches the requirements regarding the definition of a PAI.

1. The initial evaluation position should be a frontal image of the face.

2. One has to try to find the right position. If possible, one can test the best position of the attack on every TOE with the enrolee in front of the system (e.g., by means of a genuine attempt).

## 5.2 Build Artefacts for the Modality Finger

## 5.2.1 Recommend Materials and Tools

The following list gives an example of recommended tools and materials to create PAI variations:

## PAI-Materials:

1. Transparency film for laser and inkjet printers / coloured

2. Paper (white and coloured)

3. Latex (Latex Milk)

4. Wood glue (different brands, water based)

5. Silicone (e.g., Dragon Skin, Dermasil, CPFlesh)

6. Gelafix (different colours)

7. Window Colour (acrylic based)

8. Nanotips (different colours)

## Mould-Materials:

1. Luxatemp (direct mould)

2. Cast silicone

3. Alabaster Plaster

4. Power Putty (Epoxy)

5. Nyloprint (with printed film)

<!-- page: 36 -->

6. 3D-Print Materials (Resins, Polymers)

7. Laser engraver material (e.g. delrin)

8. Mould Silicone (different brands)

9. UV-Photopolymer strips for stabilization

10. Impregum

11. Indurent Gel

12. Zetalabor Silicone Putty

# Additives:

1. Distilled Water

2. Glycerine

3. Graphite powder

4. Iron powder

5. Citric Acid (for preservation)

6. Isopropanol (for cleaning)

7. Release Agents (for casting)

8. Silicone Colour

9. Water based Colour

# Tools:

1. Fingerprint Powder

2. Fingerprint paste (for pressed and scanned reference fingerprints)

3. Brush

4. Spatula

5. Lighter

6. High-res Inkjet-Printer (different inks)

7. High-res Laser-Printer (different toners)

8. Flatbed scanner (>1200 dpi)

9. 3D-Printer (resolution x/y: <30 μm, z:<15 μm)

10. Ideal: 3D-Measurement Tool (e.g. Profilometer)

11. Digital Scale

12. Hygrometer

13. Heat gun

14. Oven / Microwave

15. Fridge / Freezer

16. UV-Lamp

17. Small Vacuum
Chamber (to prevent bubbles)

## 5.2.2 Source Information

For artefacts of this class, high quality pictures / scans of the user's enrolled fingerprint are needed. For requirements see 2.3.1.2.1 Source Requirements for 2D-Presentation Attack Instruments. For this class, different ways to create the source image can be followed:

- Without cooperation

• Photography of a latent fingerprint on a surface without enhancement (lightning powder)

• Enhanced visibility of a latent fingerprint with lightning powder

- Transfer the fingerprint via tape on a sheet of paper

• Digitalize the latent fingerprint with a flatbed scanner

Note: With this approach the achieved fingerprint artefact will directly feature the correct size.

- Direct photograph of the latent fingerprint

Note: It is recommended to have an object for scale in the photograph to scale the latent fingerprint to the correct size. The evaluator must account for changes of the fingerprint due to the perspective or properties of the used camera. Depending on the camera used integrated enhancing algorithms are applied to the acquired image.

- In cooperation

- Directly digitised fingerprint by using a fingerprint scanner, different technologies are possible

<!-- page: 37 -->

• Cooperative mould creation

- Pressing the finger in modelling clay etc.

Note: Analog and / or digital post processing steps can be necessary to achieve a sufficient comparison score and to create another type of artefact e.g., 2.5D artefacts. Here, the 2D image will be processed in a manner to create a mould where the fingerprint can be cast.

## 5.2.2.1 2D Printed Finger Artefacts

This subchapter contains information about the creation process of a 2D artefact, which can be printed with different printer technologies on different materials.

### 5.2.2.1.1 Print the Fingerprint Artefact

To achieve a sufficient comparison score between the enrolled and the presented fingerprint it is necessary to print the artefact in the correct size. Further, a mirroring and / or an inversion of the image can be necessary.

A good starting point is a print with the printer's maximum native resolution on a white sheet of paper.

### 5.2.2.1.2 Possible Modifications

In the following, possible / exemplary modifications on a print are described to achieve a modification of the PAI.

- Use a different printer / printer technology

- Print in black or colour

• Print on different materials

- colour

- thickness

- surface properties

- Modify the printed artefact with additives like:

- Water

- Graphite

- Glycerol

- Contact Spray etc.

- Oil

## 5.2.2.2 Post Processing Steps for 2.5D-Artefact Creation

To create moulds from the captured 2D fingerprints it is possible to perform some easy post processing steps:

• Binarization via thresholding

- Line thinning

• Height map calculation

Based on these steps, moulds or fingerprint artefacts including the ridge / valley information of the fingerprint can be created. Moulds can be used with various castable materials.

<!-- page: 38 -->

## 5.2.2.3 Moulds Taken in a Cooperative Scenario

In a cooperative scenario the evaluator creates a finger mould by pressing the target finger in some plasticine or other material. A drying process at room temperature or at higher temperature may be necessary. During this process, the material can change its dimension (shrinking).

Exemplary materials are plasticine, silicone with hardening additives, stearin, special plaster or pottery clay.

## 5.2.2.4 Casting of Artefacts

The following aspects should be considered for casting processes:

- it is recommended to test the moulds for:

• 3D-accuracy (compared to the original finger)

- no surface distortions (e.g., bubbles, moulding/3D-printing artefacts)

• changes of physical properties in time (e.g., shrinking, decomposition)

- in pre-evaluations it is recommended to test the chemical reaction between the artefact materials and the mould (also considering release agents), since some combinations would prevent the artefact from curing properly.

- for mixed materials, a vacuum chamber can help to significantly reduce bubbles.

- the right temperature can help to control the curing process (e.g., cooler temperatures lead to longer curing times for most materials, hence there is more time for properly mixing and preparing the artefact material for casting).

## 5.3 Apply the Artefact to the TOE

The created artefact will be pressed on the scanner surface. For some materials, it can be necessary to apply some additives to the contact surface. Using real skin behind the artefact can help attack certain PAD-technologies, especially with thin artefacts.

During pre-evaluation the evaluators should optimise their presentation technique for every artefact, regarding e.g., approach angle, pressure and speed.

<!-- page: 39 -->

## 6 Appendix: Minimal Information Requirements of a Testing Report

Table 10 in this chapter summarises the minimal information that needs to be contained in the testing report with regard to this Technical Guideline. Most parts of this testing report are based on the reporting result list for the biometric performance of a system published in ISO/IEC 19795-1:2021 [6] Clause 12.

Table 10 Minimal Requirements of a Testing Report

<table><tr><td>Test Details</td><td>Details to Report</td><td>Information</td></tr><tr><td>The system(s) tested</td><td>Including details of algorithms, biometric sensors, user interface, supporting hardware, etc.</td><td>1. System Specification: Manufacturer, model, version, firmware, biometric modality2. Application software: provider, title, version, build</td></tr><tr><td>Test organization details</td><td>Test organization, location, date of test.</td><td>Company / Organization, Date evaluation completed, Date test report published</td></tr><tr><td>Type of evaluation</td><td>In the case of technology evaluation: details of the test corpus used.In the case of scenario evaluation: details of the test scenario.In the case of operational evaluation: details of the operational application.</td><td>As defined in Chapter 3 the use case SHALL be a scenario evaluation.</td></tr><tr><td>Size of evaluation</td><td>Number of test subjects.Number of instances (fingers, hands or eyes, etc.) enrolled by each test subject.Number of visits made by test subject.Number of transactions per test subject (or test subject instance) at each visit.</td><td></td></tr><tr><td>Test crew</td><td>Demographics of the test crew (age, gender, etc.)The manner in which the test crew was assembled, to include exclusions, volunteers etc., as well as the degree to which the test crew mirrored the target population.The level of training, instruction, familiarisation, and habituation of test crew in the use of the system.</td><td></td></tr></table>

<!-- page: 40 -->

<table><tr><td>Test Details</td><td>Details to Report</td><td>Information</td></tr><tr><td>Test environment</td><td></td><td>Comparison trial data shall be collected under environmental conditions that closely approximate those of the target application. This test environment shall be consistent throughout the collection process. The motivation of test subjects, and their level of training and familiarity with the system, should also mirror that of the target application. Non-mated comparison trials shall be made under the same conditions as mated comparison trials.The collection process should ensure that presentation effects and channel effects are either uniform across all subjects or randomly varying across subjects. If the effects are held uniformly across subjects, then the same presentation and channel controls in place during enrolment should be in place for the collection of the test data. Systematic variation of presentation and channel effects between enrolment and test data can lead to results distorted by these factors. If the presentation and channel effects are allowed to vary randomly across test subjects, the evaluator should analyse results and report on any correlation in these effects between enrolment and comparison sessions.</td></tr><tr><td>Time separation between enrolment and recognition transactions</td><td></td><td></td></tr><tr><td>Quality and decision thresholds used during data collection</td><td>The thresholds used, and those recommended for the target application (if different).</td><td></td></tr><tr><td>Control of factors potentially affecting performance</td><td></td><td></td></tr><tr><td>Test procedures</td><td>E.g., policies for determining enrolment failures.Details of any abnormal cases occurring during testing that are excluded from performance analysis.</td><td></td></tr></table>

<!-- page: 41 -->

<table><tr><td>Test Details</td><td>Details to Report</td><td>Information</td></tr><tr><td>Deviation from guidelines</td><td>Deviations from the guidelines of this document should be explained. Sometimes it is necessary to make a compromise on one aspect to achieve another; for example, randomizing the order of using fingers on a fingerprint device might lead to user confusion and a higher number of labelling errors.</td><td></td></tr><tr><td>Reporting verification system performance</td><td>FAR and corresponding FRR shall be reported over the range of decision thresholds tested. A “detection error trade-off” (DET) plot is recommended in the case of multiple operating points.</td><td>False Acceptance Rate (FAR) and False Rejection Rate (FRR)</td></tr><tr><td>Reporting verification system resistance against presentation attacks</td><td>Documentation SHALL be in a manner that the testing procedure can be reproduced by others with comparable expertise. For higher BALs than BAL 1, the attack potential must be calculated according to CEM [1] for each successful PAI.</td><td></td></tr></table>

<!-- page: 42 -->

## 7 Bibliography

[1] Common Criteria, “Common Methodology for Information Technology Security Evaluation,” Geneve, Switzerland, 2022.

[2] Bundesamt für Sicherheit in der Informationstechnik, “Technische Richtlinie TR-03166: Technical Guideline for Biometric Authentication Systems,” Bonn, Germany, 2025.

[3] International Organization for Standardization, “Information technology Biometric data interchange formats Part 5: Face image data,” Geneva, Switzerland, 2011.

[4] International Organization for Standardization, “Information technology – Biometric sample quality – Part 5: Face image data,” Geneva, Switzerland, 2010.

[5] International Organization for Standardization, “ISO/IEC 39794-5:2019 Information technology – Extensible biometric data interchange formats – Part 5: Face image data,” International Organization for Standardization, Geneva, Switzerland, 2019.

[6] International Organization for Standardization, “ISO/IEC 19795 Information technology – Biometric performance testing and reporting – Part 1: Principles and framework,” International Organization for Standardization, Geneva, Switzerland, 2021.

[7] International Organization for Standardization, “Information technology – Biometric performance testing and reporting – Part 2: Testing methodologies for technology,” Geneva, Switzerland, 2007.

[8] International Organization for Standardization, “Information technology – Biometric performance testing and reporting – Part 9: Testing on mobile devices,” International Organization for Standardization, Geneva, Switzerland, 2019.
