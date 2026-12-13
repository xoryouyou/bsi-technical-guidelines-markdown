---
source: "tr/BSI-TR-03184_part1.pdf"
doc: "BSI-TR-03184_part1"
pages: 74
sha256: "2401deb352cda55064e3f636dee3af5783a3122bbbf95c6a12206372de9002c6"
converter: "baidu/Unlimited-OCR-2 (transformers 4.57.1, revision 5632329a32e1)"
figures: 6
converted: 2026-12-06
---

## Inhaltsverzeichnis

- [References](#references)
- [1 Introduction](#1-introduction)
- [2 Structure Description - Space Systems](#2-structure-description-space-systems)
- [Space segment:](#space-segment)
- [Operation Ground Segment and Telemetry, Tracking and Command (TTC) Communication:](#operation-ground-segment-and-telemetry-tracking-and-command-ttc-communication)
- [3 Application](#3-application)
- [3.1 Scope of the Technical Guideline](#3-1-scope-of-the-technical-guideline)
- [3.2 Application of the Technical Guideline](#3-2-application-of-the-technical-guideline)
- [5.1 Determining level of security](#5-1-determining-level-of-security)
- [6.1 Security Measures](#6-1-security-measures)
- [Scenario 1: Attack on the process of commissioning by means of disruption of the hardware/software functions](#scenario-1-attack-on-the-process-of-commissioning-by-means-of-disruption-of-the-hardware-software-functions)
- [Affected business processes/risk description](#affected-business-processes-risk-description)
- [Affected business processes/risk description](#affected-business-processes-risk-description)
- [Persons involved](#persons-involved)
- [Description of the scenario](#description-of-the-scenario)
- [Affected business processes/risk description](#affected-business-processes-risk-description)
- [Persons involved](#persons-involved)
- [Description of the scenario](#description-of-the-scenario)
- [7 Cryptographic Notes](#7-cryptographic-notes)

<!-- page: 0 -->

# Technical Guideline BSI TR-03184 Information Security for Space Systems

Part 1: Space segment

Version: 1.0

Date: 28.07.2023

![Figure](images/image_000000_1023888ba06a48ea.png)

<!-- page: 1 -->

# Change history

Table 1: Change history

<table><tr><td>Version</td><td>Date</td><td>Description</td></tr><tr><td>1.0</td><td>28.07.2023</td><td>First publication</td></tr><tr><td></td><td></td><td></td></tr></table>

Revision cycle:

2-yearly

<!-- page: 2 -->

# List of authors

The members of the expert group "Information Security for Space Systems" initiated by the BSI in 2021 were involved in the development of the document.

Table 2: List of authors

<table><tr><td>Name</td><td>Organisation</td></tr><tr><td>Dr. Johanna Niecknig</td><td>Bundesamt für Sicherheit in der Informationstechnik</td></tr><tr><td>Wendel Lohmer</td><td>Bundesamt für Sicherheit in der Informationstechnik</td></tr><tr><td>Dr. Max Gebhardt</td><td>Bundesamt für Sicherheit in der Informationstechnik</td></tr><tr><td>Stefanie Grundner</td><td>Panaglobo GbR</td></tr><tr><td>Manuel Hoffmann</td><td>OHB Digital Connect GmbH</td></tr><tr><td>André Penzien</td><td>OHB Digital Connect GmbH</td></tr><tr><td>Prof. Dr. Steffen Kuntz</td><td>Airbus Defence and Space GmbH</td></tr><tr><td>Miriam Goellner</td><td>Airbus Defence and Space GmbH</td></tr><tr><td>Tarsicio López Delgado</td><td>Airbus Defence and Space GmbH</td></tr><tr><td>Frank Keck</td><td>secunet Security Networks AG</td></tr><tr><td>Prof. Dr. Matthias Berger</td><td>Jade Hochschule Wilhelmshaven</td></tr><tr><td>Sascha Fankhänel</td><td>Jade Hochschule Wilhelmshaven</td></tr></table>

For professional quality assurance, the document was reviewed by:

<table><tr><td>Name</td><td>Organisation</td></tr><tr><td>Stefan Langhammer</td><td>OHB Digital Connect GmbH</td></tr><tr><td>Wim Fleischhauer</td><td>Rheinmetall Electronics GmbH</td></tr><tr><td>Peter Voigt</td><td>Airbus Defence and Space GmbH</td></tr><tr><td>Tobias Kluge</td><td>Airbus Defence and Space GmbH</td></tr><tr><td>Dr. Björn Appel</td><td>INFODAS GmbH</td></tr><tr><td>Justus Bach</td><td>INFODAS GmbH</td></tr><tr><td>Niels Lerch</td><td>INFODAS GmbH</td></tr><tr><td>Daniel Grötsch</td><td>INFODAS GmbH</td></tr></table>

<!-- page: 3 -->

# Foreword by the Head of the Crypto-Technology and IT-Management

With the adoption of the EU's NIS 2 Directive, space as a sector has taken its place as critical infrastructure. This concerns the ground segment first. For the space segment / the satellites themselves, in all phases of life, there are no legal requirements so far. However, in order to design space systems securely, the focus must be on the system as a whole. Thus, equivalent information security requirements are needed for the space segment as for securing critical components in the ground segment.

Therefore, with this Technical Guideline, the BSI would like to provide the user of the guideline with security measures that help to achieve an appropriate level of security for the space segment. Within the framework of the expert group "Information Security for Space Systems" between the BSI and representatives of the German space industry, analyses were carried out in numerous workshops, risks identified and best practices collected, resulting in a comprehensive table that assigns security measures to identified threats for various processes. This is intended to serve the users of the guideline as an applicable tool for future projects to identify threats and assign measures. Likewise, the information, criteria and methods of this Technical Guideline are intended to raise awareness of information security and its manifold aspects to a high level among those responsible in this area.

By focusing on high to very high protection needs in the technical guideline, a refinement of the minimum protection already recommended in the framework of the basic IT-Grundschutz Profile for Space Infrastructures is achieved.

I would like to thank the members of the expert group for their participation in the preparation of the Technical Guideline and wish them every success and good use in applying the Technical Guideline.

![Figure](images/image_000001_d2d834d7fbd5ffcd.png)

Dr. Günther Welsch

Head of Crypto Technology and IT Management Department

<!-- page: 4 -->

# Table of Contents

List of Abbreviations 6

Terms....8

References 12

1 Introduction....13

2 Structure Description - Space Systems....15

3 Application....17

3.1 Scope of the Technical Guideline....17

3.2 Application of the Technical Guideline....18

4 Applications under Consideration ....20

5 Defining Protection Needs....23

5.1 Determining level of security....23

5.2 Threats 24

6 Risk Treatment of Threats....25

6.1 Security Measures....25

6.2 Selected Scenarios....26

7 Cryptographic Notes 31

8 Outlook....33

Appendix A: List of Threats....34

Appendix B: List of Security Measures ....39

Appendix C: Assignment of Threats to Security Measures ....51

<!-- page: 5 -->

# List of Abbreviations

Table 3: List of Abbreviations

<table><tr><td>Abbreviation</td><td>Meaning</td></tr><tr><td>AIS</td><td>Application notes and interpretations for the scheme</td></tr><tr><td>AIT</td><td>Assembly, Integration and Test</td></tr><tr><td>AIV</td><td>Assembly, Integration and Verification</td></tr><tr><td>ASW</td><td>Application Software</td></tr><tr><td>BDSG</td><td>Federal Data Protection Act</td></tr><tr><td>BM (Bewältigungsmaßnahme)</td><td>Security Measure</td></tr><tr><td>BSI</td><td>Federal Office for Information Security</td></tr><tr><td>CCPA</td><td>California Consumer Privacy Act</td></tr><tr><td>CCS</td><td>Central Checkout Systems</td></tr><tr><td>CCSDS</td><td>Consultative Committee for Space Data Systems</td></tr><tr><td>DLR</td><td>German Aerospace Centre</td></tr><tr><td>DMS</td><td>Document Management System</td></tr><tr><td>DNS</td><td>Domain Name System</td></tr><tr><td>DPA</td><td>Data Processing Agreement</td></tr><tr><td>ECSS</td><td>European Cooperation for Space Standardisation</td></tr><tr><td>EGSE</td><td>Electrical Ground Support Equipment</td></tr><tr><td>ERP</td><td>Enterprise Resource Planning</td></tr><tr><td>FPGA</td><td>Field Programmable Gate Array</td></tr><tr><td>G (Gefährdung)</td><td>Threat</td></tr><tr><td>GEO</td><td>Geostationary Earth Orbit</td></tr><tr><td>GDPR</td><td>General Data Protection Bill</td></tr><tr><td>GNSS</td><td>Global Navigation Satellite System</td></tr><tr><td>GP (Geschäftsprozess)</td><td>Business Process</td></tr><tr><td>GPS</td><td>Global Positioning System</td></tr><tr><td>IC</td><td>Integrated Circuit</td></tr><tr><td>IDS</td><td>Intrusion Detection System</td></tr><tr><td>IoT</td><td>Internet of Things</td></tr><tr><td>IPS</td><td>Intrusion Prevention System</td></tr><tr><td>ISL</td><td>Inter-Satellite Link</td></tr><tr><td>ISMS</td><td>Information Security Management System</td></tr><tr><td>KDF</td><td>Key Derivation Function</td></tr><tr><td>KRITIS-V</td><td>Critical Infrastructures (KRITIS) Regulation</td></tr><tr><td>LDAP</td><td>Lightweight Directory Access Protocol</td></tr><tr><td>LEO</td><td>Low Earth Orbit</td></tr><tr><td>LEOP</td><td>Launch and Early Operations Phase</td></tr><tr><td>MDM</td><td>Mobile Device Management</td></tr><tr><td>MEO</td><td>Medium Earth Orbit</td></tr><tr><td>MGSE</td><td>Mechanical Ground Support Equipment</td></tr><tr><td>NIST</td><td>National Institute of Standards and Technology</td></tr><tr><td>OBC</td><td>On Board Computer</td></tr><tr><td>OPS</td><td>Operations</td></tr><tr><td>OTRS</td><td>Open Ticket Request System</td></tr><tr><td>PDPB</td><td>Personal Data Protection Bill</td></tr><tr><td>PQ</td><td>Post Quantum</td></tr><tr><td>PL</td><td>Payload</td></tr></table>

<!-- page: 6 -->

<table><tr><td>Abbreviation</td><td>Meaning</td></tr><tr><td>Requirement-Eng/Mgt</td><td>Requirement Engineering and Management</td></tr><tr><td>RTOS</td><td>Real Time Operating System</td></tr><tr><td>SAT</td><td>Satellite</td></tr><tr><td>SAT ASW</td><td>Application Specific Satellite Software Platform and Payload</td></tr><tr><td>SATCOM</td><td>Satellite Communication</td></tr><tr><td>SatDSiG</td><td>Satellite Data Security Act</td></tr><tr><td>SCM</td><td>Supply Chain Management</td></tr><tr><td>SCOE</td><td>Special Checkout Equipment</td></tr><tr><td>SLE</td><td>(CCSDS) Space Link Extension</td></tr><tr><td>SQL</td><td>Structured Query Language</td></tr><tr><td>STK</td><td>Systems Tool Kit</td></tr><tr><td>TK</td><td>Telecommunications</td></tr><tr><td>TM/TC</td><td>Telemetry &amp; Telecommand</td></tr><tr><td>TR</td><td>Technical Guideline</td></tr><tr><td>TTC</td><td>Telemetry, Tracking and Command</td></tr><tr><td>VPN</td><td>Virtual Private Network</td></tr><tr><td>VS</td><td>Classified information</td></tr><tr><td>WAN</td><td>Wide Area Network</td></tr></table>

<!-- page: 7 -->

# Terms

Table 4: List of Terms used

<table><tr><td>Term</td><td>Meaning</td></tr><tr><td>Actor</td><td>An actor is an acting person within a system. The actor interacts with other actors and with the infrastructure of the system.</td></tr><tr><td>Attack</td><td>An attack is an intentional form of endangerment, namely an unwanted or unauthorised act with the aim of gaining an advantage or harming a third party.</td></tr><tr><td>Application</td><td>In addition to the processes, the information network also includes the applications that support the processing of the processes. In the life cycle of the satellite, these are general applications and services (e.g. e-mail service or data exchange service) as well as applications and services specific to spaceflight (e.g. analysis tools, EGSE, simulators), and applications, components, devices and services located on board the satellite (e.g. platform, payload, SAT controller).</td></tr><tr><td>Threat</td><td>In general, a threat is a circumstance or event that can cause damage. The damage refers to a concrete value such as assets, knowledge, objects or health. Translated into the world of information technology, a threat is a circumstance or event that can affect the availability, integrity or confidentiality of information, which can cause damage to the owner or user of the information. Examples of threats are force majeure, human error, technical failure or intentional acts. If a threat encounters a vulnerability (in particular technical or organisational deficiencies), a threat is created.</td></tr><tr><td>Threat actor, Attacker</td><td>An actor becomes a threat actor or attacker when there is motivation, justification and opportunity for negative action. Attackers can also act on behalf of third parties who want to gain advantages.</td></tr><tr><td>Operator</td><td>In the context of this document, this term refers to the operational operator of a space system.</td></tr><tr><td>Security measure (Security Control, countermeasure) and the quality of their implementation</td><td>Security measures are very similar to counter measures, but they do not strictly relate to the control of security requirements, but are used to address the risks of threats. The quality of implementation of a security measure may be dictated by a required classified security level. For example, an access restriction can be implemented in the following qualities: Turnstile, door, mantrap, security guards, guard dogs, video surveillance, etc.</td></tr><tr><td>Applied Threat</td><td>An applied threat is a threat that has a concrete effect on an object via a vulnerability. A threat thus only becomes an applied threat for an object through an existing vulnerability.</td></tr><tr><td>Business process</td><td>A business process is a set of logically linked individual activities (tasks, workflows) that are executed to achieve a specific business or operational goal.</td></tr><tr><td>Information security</td><td>Information security aims to protect information. Information can be stored on paper, in IT systems or in people&#x27;s heads. The protection goals or basic values of information security are confidentiality, integrity and availability. Many users include other basic values in their considerations.</td></tr><tr><td>Infrastructure</td><td>An infrastructure comprises all physical and technical installations of a system.</td></tr></table>

<!-- page: 8 -->

<table><tr><td>Term</td><td>Meaning</td></tr><tr><td>IT infrastructure</td><td>IT infrastructures are technical systems that serve information processing and form a self-contained functional unit. Typical IT infrastructures are servers, clients, mobile phones, smartphones, tablets, IoT components, routers, switches and firewalls.</td></tr><tr><td>IT security</td><td>IT security is a sub-discipline of information security and refers to a state in which the risks present in the use of information technology due to threats and vulnerabilities are reduced through appropriate measures.</td></tr><tr><td>IT system</td><td>An IT system comprises an IT infrastructure and the procedures for its deployment, monitoring, control, operation, use and protection.</td></tr><tr><td>Keying</td><td>Keying is the process of loading crypto keys into crypto devices. In satellite operations, encryption is usually purely symmetrical (see CCSDS/SDLS); for this purpose, a set of symmetrical master keys is loaded into the two crypto devices - on board and in the satellite control centre - (&quot;shared secrets&quot;), resulting in end-to-end encryption.</td></tr><tr><td>(Classified) Control zone</td><td>Control zones are areas where classified information is processed, if personal custody cannot be guaranteed. The storage of classified information outside classified safe custody is not permitted here.Control areas are special forms of security areas.</td></tr><tr><td>Manipulation (Tamper)</td><td>An unauthorised action on a system to cause a change in data and/or intended behaviour.</td></tr><tr><td>Process</td><td>Processes describe how the components of a system (infrastructure and actors) should interact in order for the system to fulfil its tasks.</td></tr><tr><td>Risk</td><td>Risk is often defined as the combination (i.e. the product) of the probability of a damage occurring and the severity of that damage. Damage is often presented as the difference between a planned and unplanned outcome.In contrast to &quot;threat&quot;, the term &quot;risk&quot; already includes an assessment of the extent to which a particular damage scenario is relevant in the case at hand.</td></tr><tr><td>Risk Treatment</td><td>Risk treatment refers to the process of selecting and establishing measures that affect risks.The aim is usually to reduce the risk of a threat, e.g. by reducing the probability of occurrence or the potential damage of the adverse event through appropriate measures (see security measure).Risk treatment typically falls into one of the following groups:Risk avoidance (Risk Prevention)Risk Reduction/ControlRisk AcceptanceRisk Transfer</td></tr></table>

<!-- page: 9 -->

<table><tr><td>Term</td><td>Meaning</td></tr><tr><td>Risk Management</td><td>Risk management refers to all activities related to the strategic and operational handling of risks, i.e. all activities to identify, manage and control risks for an institution.Strategic risk management describes the essential framework conditions, how the treatment of risks within an institution, the culture for dealing with risks and the methodology are designed. These principles for the treatment of risks within an ISMS must be consistent or aligned with the framework of organisation-wide risk management.The framework of operational risk management comprises the control process ofRisk identification,Risk assessment and evaluation,Risk treatment,Risk monitoring andRisk communication.</td></tr><tr><td>Vulnerability</td><td>A vulnerability is a security-relevant error in an IT system or an institution. Causes can lie in the design, the algorithms used, the implementation, the configuration, the operation as well as the organisation. A vulnerability can cause a threat to take effect and damage an institution or system. A vulnerability makes an object (an institution or a system) susceptible to threats.</td></tr><tr><td>Security requirement (Control)</td><td>Security requirements are requirements of organisational, personnel, infrastructural and technical areas, of which the fulfilment is necessary to increase information security or contributes to it. A security requirement thus describes what must be done to achieve a certain level of information security. How the requirements can be fulfilled in a specific case is described in corresponding security measures. In the English-speaking world, the term &quot;control&quot; is often used for security requirements.IT-Grundschutz distinguishes between basic requirements, standard requirements and requirements for higher protection needs. Basic requirements are fundamental and must always be implemented unless there are serious reasons for not doing so. Standard requirements must always be implemented for normal protection needs, unless they are replaced by at least equivalent alternatives or the deliberate acceptance of the residual risk. Requirements for higher protection needs are exemplary suggestions as to what is reasonable to implement for achieving an adequate protection in accordance to the protection needs.</td></tr><tr><td>Security area</td><td>Security areas are areas to which only certain groups of people have access. Access must be restricted by technical and/or organisational measures in order to regulate the stay of employees, but also of external service providers and visitors.This may be necessary, for example, for reasons of occupational health and safety or information security.When dealing with classified information, special forms of security areas are required because explicit security requirements exist for the quality of implementation.However, security areas may also be necessary without explicit &#x27;classified information&#x27; requirements (e.g. to protect business secrets / intellectual property).</td></tr></table>

<!-- page: 10 -->

<table><tr><td>Term</td><td>Meaning</td></tr><tr><td>Safeguard, Security Measure, Measure</td><td>Security measure (short, measure) refers to all actions that serve to control and counteract security risks. This includes organisational, personnel, technical or infrastructural security measures. Security measures serve to fulfil security requirements.</td></tr><tr><td>Classified information restricted zone</td><td>&#x27;Classified information&#x27;, classified as CONFIDENTIAL or higher may be processed and stored outside &#x27;classified information&#x27; facilities, in restricted areas (rooms, buildings, parts of buildings or demarcated outdoor areas). Restricted zones are special forms of security areas with higher access restrictions and security measures.</td></tr><tr><td>System</td><td>A system consists of different components (infrastructure and actors) that interact with each other (according to processes) to perform certain tasks.</td></tr><tr><td>Classified information depository</td><td>&#x27;Classified information&#x27; storage facilities are specially secured rooms, cabinets or other containers for the storage of classified information.</td></tr><tr><td>Space infrastructure</td><td>The term space infrastructures covers all terrestrial and orbital infrastructures (e.g. satellites, control centres, ground stations) associated with the different functional phases of space systems, such as operation and utilisation, control, manufacturing and protection aspects. The entire life cycle is considered.</td></tr><tr><td>Space system</td><td>Generic term for all components of satellite and space positioning systems. This includes space infrastructures themselves as well as the procedures for their deployment, monitoring, control, operation, use and protection.</td></tr><tr><td>Access (to IT infrastructure)</td><td>Access (to IT infrastructure) refers to the use of IT systems, system components and networks. Access authorisations thus allow a person to use certain resources such as IT systems or system components and networks.</td></tr><tr><td>Access (to information etc.)</td><td>Access (to information etc.) refers to the use of information or data. Access authorisations regulate which persons are authorised to use information, data or IT applications within the scope of their functions or to carry out transactions.</td></tr><tr><td>Admission (to)</td><td>Admission refers to the entering of demarcated areas such as rooms or protected areas on a site. Access authorisations allow people to enter certain locations, e.g. a site, a building or defined rooms in a building.</td></tr></table>

<!-- page: 11 -->

## References

[1] Federal Office for Information Security, Cybersecurity for Space Infrastructures - Positioning of the Federal Office for Information Security, 2022.

[2] BSI, OHB, Airbus, DLR, IT-Grundschutz Profile for Space Infrastructures - Minimum Protection for Satellites Covering their Entire Life Cycle, 2022.

[3] Federal Office for Information Security, IT-Grundschutz Compendium, 2021.

[4] DLR, Tailoring Catalogue – Product Assurance, Safety & Sustainability Requirements for DLR Space Projects, DLR-RF-PS-001, 2019.

[5] ISO - International Standardization Organization, ISO/IEC 27005:2022 Information technology – Security techniques – Information security risk management, 2022.

[6] ISO - International Standardization Organization, ISO.IEC 31010:2019 – Risk management – Risk assessment techniques, 2019.

[7] Federal Office for Information Security, BSI-Standard 200-3 Risk Analysis based on IT-Grundschutz, 2017.

[8] Federal Office for Information Security, BSI-Standard 200-2: IT-Grundschutz Methodology, 2017.

[9] Federal Office for Information Security, TR-02102 Cryptographic Mechanisms: Recommendations and Key Lengths, 2023.

[10] Federal Office for Information Security, AIS 20; A proposal for: Functionality classes for random number generators - Version 2.35 - Draft, 2022.

[11] Federal Office for Information Security, AIS 31, Functionality Classes and Evaluation Methodology for Physical Random Number Generators, 2001.

[12] W. Schindler, Functionality Classes and Evaluation Methodology for Deterministic Random Number Generators. Version 2.0, Mathematical-technical reference of AIS20, 1999.

[13] W. S. W. Killmann, A proposal for: Functionality classes and evaluation methodology for true (physical) random number generators, Version 3.1, Mathematical-technical reference of AIS31, 2001.

[14] ISO - International Organization for Standardization, ISO/IEC 27001:2022 Information technology – Security techniques – Information security management systems – Requirements, 2022.

<!-- page: 12 -->

## 1 Introduction

Space-based services are an indispensable part of our daily lives. In the fields of navigation, communication and Earth observation, today's satellites make unique contributions, e.g., to weather forecasting, disaster prevention, climate research, support of air and ground transport systems, operation of emergency services and management of smart power grids. The reliable availability of these services is needed by our modern society and is therefore in the scientific, social, economic and domestic and foreign policy interest. The more extensive space-based services become in everyday life, the more important the reliable provision of these services becomes.

Like any other IT infrastructure, space-based systems are targets for attacks to limit their usability. Attackers threaten the space segment as well as the ground and user segments. In order to ensure functional and reliable space-based services, resilience must be built up and continuously ensured in all areas and at all stages of life.

In the BSI position paper "Cybersecurity for Space Infrastructures" [1], fields of action were identified from which the development of minimum requirements and the creation of technical guidelines emerge as tasks for the BSI.

This Technical Guideline (TR = Technische Richtlinie) deals with the space segment $ ^{1} $ , i.e., the focus is on the satellite over the entire life cycle.

The aim of the TR is to propagate an appropriate standard in information security. Possible threats to the protection goals are described and measures are defined that enable the user of the TR to formulate project-specific requirements. This requires a mission- or project-specific adaptation (tailoring). The described threats and proposed security measures (BM = Bewältigungsmassnahmen) are to be fully examined or applied by the user and designed in such a way that the risks of all identified threats can be reduced to an acceptable residual risk. Adequate protection is to be achieved by implementing the measures, starting with the planning, manufacture and operation and ending with decommissioning.

This TR is designed for high and very high protection needs and is recommended by BSI for the consideration of space systems of this protection need. Compared to the IT-Grundschutz Profile [2], it also enables a greater depth and refinement of the requirements for the satellite. The TR can also be a guide for obtaining a (possibly later planned) 'classified information' approval. For such an approval, some of the recommendations formulated in this document (shall), such as the cryptographic requirements, become obligations (must).

By adapting the requirements, this TR can also be applied to satellites whose protection needs are rated lower. In this case, the described threats and measures should nevertheless be fully examined. Certain threats and thus security measures may become obsolete; the quality of implementation may also be lower.

Thus, in addition to the IT-Grundschutz Compendium [3] and the IT Grundschutz Profile for Space Infrastructures [2], this TR can also be used as a supplementary contribution to the creation of an information security concept $ ^{2} $ with the protection goals of confidentiality, integrity $ ^{3} $ and availability. The TR is aimed at contractors as well as clients and operators. The TR is also compatible with the "Tailoring Catalogue - Product Assurance, Safety & Sustainability Requirements for DLR Space Projects" [4] or can be used as a supplement to it.

$ ^{1} $  Another TR on the ground segment is planned at a later point in time.

$ ^{2} $  Concept of information security means that in addition to technical aspects, infrastructural, organisational and personnel issues are also considered. This enables a systematic approach to identifying and implementing necessary security measures. The BSI standards provide proven procedures for this, the IT-Grundschutz compendium provide concrete requirements. (From BSI-Broschure

"Informationssicherheit mit System - Der IT-Grundschutz des BSI", 15.06.2021)

$ ^{3} $  Authenticity is an aspect of integrity and thus included in the term integrity.

<!-- page: 13 -->

As a starting point for the considerations, seven business processes are considered relevant, analogous to the IT-Grundschutz Profile, i.e. $ ^{4} $

a GP01: Concept and design

b GP02: Manufacturing

c GP03: Test

d GP04: Transports

e GP05: Launch

f GP06: Operation

g GP07: Decommissioning

Based on these business processes, applications, threats and security measures are identified and determined. These measures are derived from established standards and from the practical experience of the authors (best practices).

The core of the TR is an extensive table ("allocation table") in which threats and security measures for minimising risks are presented and allocated to the applications under consideration.

After a basic chapter explaining the structure of a space system and some elementary terms, Chapter 3 provides guidance on the application and delineation of the TR. Chapter 3.2 guides the user of the TR through the process of how to use the presented results to extract project-specific requirements. Chapter 4 presents the applications considered. Chapter 5 discusses protection goals and threats. Chapter 6 introduces the measures and explains the application of the allocation table with the help of selected scenarios. Cryptographic guidance is presented in Chapter 7 and Chapter 8 provides the reader with a brief outlook. The complete tables on threats, security measures and the allocation table can be found in the appendix, see Table 12, Table 13 and Table 14.

$ ^{4} $  The business process GP00 (common IT infrastructure) is not considered, as the business process usually uses standard IT and the protection should be implemented with common standards, e.g. IT-Grundschutz.

<!-- page: 14 -->

## 2 Structure Description - Space Systems

In preparation for the following chapters, the structure of a space system and some basic terms are explained.

Figure 1 illustrates for a space system the elements considered in this TR (marked in green); the description of the applications can be found in Chapter 4.

## Space segment:

The space segment comprises all components of a space system that fulfil their tasks in space; it therefore usually consists of one or more satellites. Several satellites can form constellations and may also communicate with each other by means of inter-satellite links (ISLs, by radio or laser).

The structure of each satellite can be roughly divided into two typical areas: The platform and the payload. The platform has the task of "keeping the satellite alive" (e.g., energy supply, position control, communication, self-monitoring) so that the payload can fulfil the mission tasks.

![Figure](images/image_000002_dc38ba5b8f23f94a.png)

## Operation Ground Segment and Telemetry, Tracking and Command (TTC) Communication:

The main components of the Operation Ground Segment are Satellite Control Centres and TTC Ground Stations, which are connected by networks (WANs). An established CCSDS protocol for these connections is the Space Link Extension (SLE) protocol; the standardised protocol makes it relatively easy to add additional

<!-- page: 15 -->

TTC Ground Stations to one's own Operation Ground Segment. This can be very useful in emergency situations to provide additional means of contact with a damaged satellite.

In TTC, Telemetry stands for the data received at the Ground Segment (Downlink), Command stands for the data sent from the Ground Segment (Uplink) and Tracking stands for the tracking of a satellite and distance measurement via the tracked antenna of a TTC Ground Station.

The objective of TTC communication is to provide a secure link between the Satellite Control Centre and the platform of the satellite. Secure TTC communication is the only element of the Operation Ground Segment considered in this TR.

# User Ground Segment:

The User Ground Segment is not considered in this TR and is only listed for the sake of completeness.

# Launch Ground Segment:

The Launch Ground Segment is not considered in this TR and is only listed for the sake of completeness. The task of the Launch Ground Segment is to transport satellites into the intended orbit. For this purpose, Launch Service Providers also operate control centres, ground stations and networks in the Launch Ground Segment.

# Satellite manufacturing, testing and transport:

This area of the Ground Segment includes all the premises and facilities needed to manufacture, test and transport a satellite (until it is handed over to the Launch Service Provider).

The manufacturing/testing/transport elements considered in this TR are also listed in the figure above (the description of the applications can be found in Chapter 4).

<!-- page: 16 -->

## 3 Application

## 3.1 Scope of the Technical Guideline

This TR is intended to support the development of a uniform understanding of the security requirements of a satellite for all parties involved in its space mission, so that this can be taken into account and applied in all phases of its life - from planning to decommissioning. It explains which threats exist and with which measures they can be reduced.

The focus in the consideration of possible security threats in this TR is on the satellite. The development, test and launch processes on the ground are also considered. The Ground Segment, which is required to operate the satellite, is not part of the document and is considered in a separate TR.

Figure 2 shows the division of a space system into Space and Ground Segment used in this TR. The area of communication links is added to the Space Segment, resulting in the antenna tips of the Ground Stations as the interface between the Space and Ground Segments.

In this analysis communication between satellites (ISLs) is assigned to the Space Segment.

![Figure](images/image_000003_adc65263bef970ac.png)

This TR describes measures for secure manufacturing and operation of satellite platforms. Specific security requirements for the satellite payload are not the subject of discussion. The payload usually carries specific sensors and other project-dependent systems that cannot be addressed within the scope of this TR.

Based on a risk analysis prepared for the payload, the TR methodology can be applied to any type of mission. As such, the tables of threats and security measures described in the following chapters can be applied analogously to the payload. There will be differences between the platform and payload in the applications under consideration, especially since the level of protection of the payload - depending on the mission - may differ significantly from that of the platform. Consequently, platform and payload should be considered and assessed separately, and the TR should be applied separately.

The methodology and measures applied have been developed under the assumption of high to very high protection needs. However, by adapting the requirements, this TR can also be applied to satellites whose protection needs are rated lower.

<!-- page: 17 -->

The threats and security measures described in this document are considered by the authors to contribute to information security and improved risk management. However, the document does not claim to be complete with regard to all threats and security measures for the information security of a space system.

## 3.2 Application of the Technical Guideline

This TR is to be used in combination with a (mission-specific) risk analysis prepared by the user of the TR (hereinafter referred to as "user"). The security measures are to be seen as basic recommendations. Due to the different (project-specific, but also application/business process-dependent) protection needs, it is up to the user, depending on the result of his risk analysis, how the recommended security measures are shaped into concrete security requirements. The qualitative design can be implemented organisationally, technically or infrastructurally. Furthermore, the security measures can be adapted or extended, i.e.

- a decision can be taken that a security measure does not apply or is obsolete in the business process concerned,

- a security measure not considered for the business process under consideration can be added,

- security measures may be applied that are not described in the table.

The sequence of the individual procedures presented in Figure 3 is highly simplified; it is only intended to visualise the essential steps for applying the method.

![Figure](images/image_000004_743fddeab5d8771b.png)

In Figure 3, the procedures "Identification of relevant Application", "Identification of relevant Threat" and "Identification and assignment of security measure" have a decision character. The procedure "Complete project documentation accordingly" is used to document all decisions, which should promote the flow of communication and transparency. The procedure "Perform Risk Analysis" and the resulting use of appropriate methods is the responsibility of the user and his risk management; the description of this procedure is not part of the TR. The procedure "Determination of qualitative shaping of Security Measures" concludes this presentation and introduces further process chains for implementation by the user.

<!-- page: 18 -->

- As shown in Figure 3, the first step of the proposed methodology starts with the procedure "Identification of relevant Application" for the respective business process (see Chapter 4). In this procedure, the user checks for the business process whether the applications identified in the TR apply and adapts them for the specific project. Applications that have been identified as "not relevant" in the business process under consideration must be documented accordingly and can be discarded. Relevant applications that are missing from the TR in the business process under consideration must be identified, added and taken into account.

The protection requirements of each application in the respective business process are defined in the risk management.

- After "Identification of relevant Application", the second step is the procedure "Identification of relevant Threat". The threats for the project-specific applications in the business process are to be identified, added if necessary or rejected by the user of this TR. The corresponding documentation is done as in the previous procedure.

- Following the second step, the procedure "Perform Risk Analysis" should indicate the performance of a standardised risk analysis (e.g., as from ISO 27005 [5], 31010 [6] or BSI standard 200-3 [7]) of the identified threat(s). A risk analysis is mandatory. Each business process should be considered independently, as the respective risks differ in relation to infrastructure, personnel and processes. In this context, the business process may run in parallel, but also consecutively, and the weighting (or "the level of classification", if applicable) of the security objectives in the business process may differ.

- Following the "Risk Analysis", the fourth step in the procedure "Identification of Security Measures and assignment" is to assign the security measures to the threats. The user (for each business process) has to check whether all threats have been identified and which security measure(s) reduce the risk of the threat; these have to be assigned to the threat accordingly. If security measures have been identified as "not relevant" for an application, they can be discarded after appropriate documentation. Relevant security measures that are missing from the TR in the business process under consideration must be identified, added and taken into account.

- In the fifth step, the procedure "Determination of the qualitative shaping of Security Measures" must be used to check whether the proposed security measure(s) are sufficient to mitigate the threat according to the risk analysis performed, or how this security measure(s) should be qualitatively shaped with regard to its implementation.

Risk management methods must be used to check whether all threats have been mitigated and whether any residual risk can or must be accepted.

Security requirements are crucial and can be specified both internally and externally. These can be defined, among other things, by applicable law (legislator) or contractual requirements of the client, e.g., by a service description or by the protection needs defined by the client. Here, coordination between the contractor and the client is necessary in order to be able to implement the security measures in a qualitative manner according to the weighting of the security objectives. The contractor must communicate these requirements to potential subcontractors and suppliers or regulate them contractually and audit their implementation if necessary.

<!-- page: 19 -->

# 4 Applications under Consideration

The applications considered in this TR are described below. In comparison to the list of relevant applications found in the BSI document "IT-Grundschutz Profile for Space Infrastructures", the authors have limited themselves here to considering those applications that have not yet been adequately addressed in the BSI's IT-Grundschutz building blocks.

The applications are assigned to the following seven business processes, which are based on the life phases of a satellite:

GP01: Concept and design

GP02: Manufacturing

GP03: Test

GP04: Transports

GP05: Commissioning

GP06: Operation

GP07: Decommissioning

This assignment is shown in Figure 4. It should be noted that applications are often found in multiple business processes.

The following applications are considered $ ^{4} $ :

• A214 Soft-/Hardware Test Tools

Software/hardware test tools are all tools for testing software/hardware. These can be stationary, but also mobile tools. Examples are networkable oscilloscopes or digital multimeters.

This application is assigned to the business processes GP02, GP03, GP05 and GP06.

• A215 Simulators

Simulators are usually used in the development network. Simulators in the integration halls are represented by EGSE. Examples of simulators: Flight dynamics with MATLAB, Simulink, AGI's Systems ToolKit (STK), ESA's GODOT, GMAT, Orekit.

This application is assigned to business process GP02.

• A216 Manufacturing systems

Manufacturing systems are proprietary systems based on Windows/Linux/RTOS, among others, supplemented by proprietary and open process control technology where applicable.

This application is assigned to business process GP02.

• A217 Check-Out-System

The check-out system may also be used during take-off, e.g., for charging the batteries. Examples of check-out systems: Terma CCS, SCOS-2000.

This application is assigned to the business processes GP02, GP03 and GP05.

• A218 Electrical Ground Support Equipment (EGSE)

5 The numbering of the applications is taken from the Structure Analysis of the "IT-Grundschutz Profile for Space Infrastructures".

<!-- page: 20 -->

EGSE systems often consist of custom hardware with EGSE controller based on an industrial PC with Windows/Linux. Examples of EGSE systems: S-Band SCOE, Ka-Band SCOE, EPS SCOE, AOCS SCOE, PL SCOE, Crypto SCOE.

This application is assigned to the business processes GP02, GP03, GP04 and GP05.

• A219 Mechanical Ground Support Equipment (MGSE)

In distinction to EGSE systems, MGSE are mainly mechanical aids but have electronic and possibly networked controls. Examples: Trolley, cranes with networked controls.

This application is assigned to the business processes GP02, GP03, GP04 and GP05.

• A220 Applications/Tools of the Test Centre

Applications/tools of the test centre are all systems that are used in the test facility.

These include EGSE and MGSE, which are already dealt with in the dedicated applications. In addition, radiation facilities, vibration test facilities, thermal stress facilities, etc. should be considered here.

This application is assigned to business process GP03.

• A221 Transport container

Transport containers for SAT and components are to be regarded as mobile rooms with air-conditioning, alarm and building services. The containers may contain or be connected to power generators for this purpose. Software used in transport containers is used, for example, for air-conditioning, transport localisation, alarming or ensuring the power supply.

With regard to the security area and restricted zone, the assumption applies here that a defined area around the container can be regarded as the security zone and the container as such represents the restricted zone. This restricted zone is only to be entered by authorised personnel during loading and unloading.

This application is assigned to business process GP04.

• A301 SAT ASW Platform

SAT ASW (application-specific satellite software platform and payload): Application software for the payload can be integrated on the on-board computer (OBC, especially processor module) of the platform for small missions. For larger requirements or missions, a separate OBC or processor module can be provided for the payload.

This application is assigned to business processes GP02, GP03, GP04, GP05, GP06 and GP07.

• A303 SAT Control Unit/Controller

SAT Control Unit/Controller: In subsystems (e.g., thermal, power), microcontrollers can be used which, for example, process sensor data decentral and trigger actions.

This application is assigned to business processes GP02, GP03, GP04, GP05, GP06 and GP07.

• A304 SAT Communication

SAT communication: SAT communication can be integrated in different units of a satellite: TTC, Crypto Unit, On-Board Computer/Data Handling System. For specific payloads (e.g. Telekom-Sat), the payload has dedicated systems for SAT communication.

This application is assigned to business processes GP02, GP03, GP04, GP05, GP06 and GP07.

• A305 SAT GNSS

<!-- page: 21 -->

This is not about the positioning process, but only about the GNSS receiver on board. All other elements of the process (TM generation by SAT ASW and communication to the ground are already covered accordingly in other applications).

This application is assigned to business processes GP02, GP03, GP04, GP05, GP06 and GP07.

# • A306 SAT Autonomy systems

The autonomy is realised through software and hardware elements. However, as the system can only be manipulated via software once the satellite has been put into operation, the focus is placed on application software (similar to A301).

This application is assigned to the business processes GP05, GP06 and GP07.

![Figure](images/image_000005_2b4c5ff4129de9c1.png)

<!-- page: 22 -->

# 5 Defining Protection Needs

The BSI Standard 200-2 IT-Grundschutz Methodology [8] can be used to determine the protection needs $ ^{6} $ . This chapter is therefore based on IT-Grundschutz. If alternative methods are used, e.g., ISO27k, it is possible to deviate from this chapter.

## 5.1 Determining level of security

In principle, the level of security to be maintained should be specified by the client. For this purpose, the security objectives of confidentiality, integrity and availability are classified into categories of protection needs in order to carry out an evaluation. This evaluation should be considered application-specific for each business process and agreed between the client and the contractor.

It should be noted that protection needs of the security objectives can be assessed differently depending on the business processes due to different parameters in the infrastructure, the personnel, the processes and the goals, as the following example using the business processes "GP03 - Test" and "GP06 - Operation" should illustrate, see also Table 5.

### Example:

In GP03, errors and failures are tolerable and are even deliberately provoked in some tests so that the most fail-safe system possible is produced. Failures can be fixed and are tolerable up to a certain level of progress. Requirements on the availability (e.g., for TTC) are normal. The information about the system is to be classified as high to very high throughout the development process and also during testing. It must be prevented that unauthorised persons obtain system-relevant information. Confidentiality is therefore (depending on the project) high to very high. The data derived from testing must always be correct and unaltered. Here, the requirement on integrity is to be classified as very high.

In GP06 operation, the availability of the system is always to be guaranteed, therefore the availability is to be classified as very high. Unlike in GP03, the requirements for the confidentiality of the system in orbit are no longer of the highest priority; there is already a lot of information and parameters known. The information exchanged between the Space and Ground Segment can usually be checked for correctness. The integrity (incl. authenticity) must nevertheless be classified as very high.

Table 5: Exemplary Definition of Protection Needs for GP03 and GP06

<table><tr><td colspan="4">GP03 Test</td></tr><tr><td></td><td>normal</td><td>high</td><td>very high</td></tr><tr><td>Confidentiality</td><td></td><td>X</td><td></td></tr><tr><td>Integrity</td><td></td><td></td><td>X</td></tr><tr><td>Availability</td><td>X</td><td></td><td></td></tr></table>
<MERGE>

<table><tr><td colspan="4">GP06 Operation</td></tr><tr><td></td><td>normal</td><td>high</td><td>very high</td></tr><tr><td>Confidentiality</td><td>X</td><td></td><td></td></tr><tr><td>Integrity</td><td></td><td></td><td>X</td></tr><tr><td>Availability</td><td></td><td></td><td>X</td></tr></table>

$ ^{6} $  The Standard Protection is compatible with ISO 27001 certification [5].

<!-- page: 23 -->

# 5.2 Threats

Based on the assumptions and experiences of the authors $ ^{7} $ and the contents of the BSI-Grundschutz, this chapter identifies the relevant threats for the security objectives of confidentiality, integrity and availability and compiles them in a list.

In the process, the Elementary Threats of the BSI IT-Grundschutz Compendium were checked, compared and added with regard to their relevance for satellite systems.

Table 6 presents an excerpt of the list of all threats as an example; a complete list of threats can be found in the appendix, see Table 12.

Table 6: Extract from the List of Threats

<table><tr><td>Threat number</td><td>Description of the threat</td><td>Explanation</td><td>Category Intent, Negligence Defect, Environmental impact</td><td>Protection goals affected</td></tr><tr><td>G01</td><td>Loss/change of information</td><td>Information is obtained/stored/processed; this information can be lost or changed</td><td>V, F, D</td><td>C, I, A</td></tr></table>

Since the threats are given relevance depending on the application in the business process, the assignment of threats to security measures is done on the level of the applications. This approach in relation to the applications was chosen because the attacks to disrupt the business processes occur directly against the applications.

$ ^{7} $  See also IT-Grundschutz Profile for Space Infrastructures

<!-- page: 24 -->

# 6 Risk Treatment of Threats

## 6.1 Security Measures

Security measures cannot completely eliminate the risk, but only reduce it to the extent that the remaining residual risk can be accepted. There are usually several security measures assigned to a threat. A security measure can reduce the risk for one or several threats.

The security measures must be adapted accordingly to the security requirement of the project, the life phases and the protection needs. In contrast to the approach with e.g. IT-Grundschutz Compendium which uses requirements, in the application of security measures they have to be formulated into requirements through the qualitative, project-specific design.

Table 7 presents an excerpt of the table of all security measures considered, the complete table can be found in the appendix, see Table 13.

Table 7: Extract from table of security measures

<table><tr><td>BM</td><td>Security measure</td><td>Explanation</td><td>Description</td></tr><tr><td>BM1</td><td>Setting up a security area/restricted zone</td><td>Establishment of a security area/restricted zone for office building, integration hall, transport container, archive, test facility and launch facility.</td><td>Security areas are areas where only a certain group of people has access. For this area, there are specifications that regulate the stay of employees, external workers and visitors.</td></tr></table>

For each application, potential threats were identified and each threat was in turn assigned security measures to address the risk. The result is a table that lists possible threats for each application and for each threat assigns a list of security measures. This so-called allocation table is structured according to applications, and the business processes are subordinated accordingly. It shows which security measures are suitable for counteracting the corresponding threats.

As already explained in Chapter 3.2, the user checks whether the application is actually used in the respective business process (or whether there are other applications). If it is used, the threats are to be assessed and the security measures are to be checked. The allocation table with the already assigned security measures is for assistance.

Table 8 shows an exemplary excerpt of the allocation table. The complete allocation table can be found in the appendix, see Table 14.

Table 8: Extract from Allocation Table

<table><tr><td>Business Processes (GP)</td><td>Application NR</td><td>Application Name</td><td>G</td><td>Threat</td><td>BM</td></tr><tr><td rowspan="2">GP02 Manufacturing, GP03 Test, GP05 Commissioning</td><td rowspan="2">A214</td><td rowspan="2">Soft-/Hardware Test Tools</td><td>G01</td><td>Loss/change of information</td><td>BM1, BM2, BM3, BM4, BM7, BM8, BM12, BM 14, BM15, BM16, BM18, BM19, BM20, BM21, BM23, BM24, BM25, BM26, BM27, BM28, BM29, BM31, BM32, BM33, BM34, BM36, BM40, BM42, BM43, BM44, BM45, BM46, BM47, BM48</td></tr><tr><td>G02</td><td>Loss/theft of equipment and/or media</td><td>BM1, BM3, BM4, BM6, BM12, BM15, BM16, BM23, BM26,</td></tr></table>

<!-- page: 25 -->

<table><tr><td>Business Processes (GP)</td><td>Application NR</td><td>Application Name</td><td>G</td><td>Threat</td><td>BM</td></tr><tr><td rowspan="4"></td><td rowspan="4"></td><td rowspan="4"></td><td></td><td></td><td>BM27, BM31, BM32, BM33, BM42, BM43, BM45, BM46</td></tr><tr><td>G03</td><td>Loss/theft during shipment</td><td>BM4, BM31, BM32</td></tr><tr><td>G04</td><td>Unauthorised access to recycled or disposed media</td><td>BM12, BM15, BM23, BM25, BM31, BM32, BM43, BM46</td></tr><tr><td>G05</td><td>Physical access by unauthorised persons</td><td>BM1, BM2, BM3, BM4, BM22, BM23, BM26, BM27, BM31, BM32, BM33, BM42, BM43, BM45, BM47</td></tr></table>

This can be done for each application as shown in Figure 3, see Chapter 3.2.

# 6.2 Selected Scenarios

By means of selected scenarios, the following illustrates how threats can possibly be exploited. In addition, the scenarios are intended to support the qualitative assessment of the security measures. For this purpose, an application in a selected business process (in the overview tables marked in green) is considered with a specific threat. The scenario exemplifies which attacks are possible and how they can be fended off by using different security measures. The scenarios only contain selected security measures, they do not describe the effectiveness of all assigned security measures. They represent measures that reduce the probability of occurrence of the described scenario as far as possible. The security measures described in the specific scenario are marked in green in the respective table.

The following scenarios are being considered:

1 Scenario 1: Attack on the commissioning process by means of a hardware/software malfunction

2 Scenario 2: Manipulation of data from the simulators

3 Scenario 3: Destruction of equipment and media during operation of the MGSE

## Scenario 1: Attack on the process of commissioning by means of disruption of the hardware/software functions

For a better overview, Table 9Table 10: Summary scenario 2: considered threat, affected business process [green] and described security measures [green]. explains the considered application, the affected business process (green) from the list of possible business processes (black), the considered threat and the described security measures (green) from the list of possible security measures (black) for scenario 1.

Table 9: Summary scenario 1: considered threat, affected business process [green] and described security measures [green].

<table><tr><td>Application</td><td>A214 Soft-/Hardware Test Tools</td></tr><tr><td>Possible business processes affected</td><td>GP02, GP03, GP05, GP06</td></tr><tr><td>Threat</td><td>G22: Sabotage by means of hardware/software</td></tr><tr><td>Security measures for G22</td><td>BM1, BM3, BM8, BM17, BM18, BM19, BM24, BM26, BM27, BM28, BM29, BM31, BM33, BM37, BM40, BM47, BM48</td></tr><tr><td>Cause</td><td>Intent</td></tr></table>

## Affected business processes/risk description

In the business process GP05 Commissioning, the hardware/software is to be disrupted and the goal of the actor is to at least delay or prevent the project.

<!-- page: 26 -->

Commissioning includes activities such as launch preparation, instrument activation, rocket performance checks, keying, securing the launch site, launching the satellite or rocket and the LEOP phase.

The actor can actively intervene himself or influence personnel to take negative actions. The influence can happen consciously for the employee (intrinsic as well as extrinsic), but also unconsciously through skilful manipulation.

# Persons involved

Both persons belonging to the production company and external persons can be considered as actors. External persons involved include employees of the start-up facility and personnel who secure the site and property.

# Description of the scenario

The actor gains access to the premises and relevant buildings. If it is an external actor, he must overcome the security facilities provided by the security and control staff, further organisational measures and technical facilities.

If the actor is involved in the project and thus has access authorisation, he can pass the security personnel and security facilities unhindered.

Once the actor has gained physical access, he needs access to relevant systems. Here he can use hardware that disrupts or disables systems or introduce malware. It is also possible to manipulate configurations in the system.

# Effectiveness of security measures

In the best case, the actor fails to pass the established security areas/restricted zones (BM1).

Requiring staff to wear badges openly and visibly at all times within the security area increases the likelihood of detection of unauthorised access, once entry controls have been bypassed (BM26).

Visitor badges (to be worn visibly at all times) and permanent escort by a project member minimise the possibility of manipulation by the actors (BM26/BM33). Additional protection is provided by established meeting places for staff (coffee, smoking areas, etc.) within the security areas. This prevents unauthorised persons from integrating into a group and thus penetrating the security facilities (BM27).

If the above-mentioned security measures do not work, it must be ensured that anomalies in the system and on equipment can be detected.

Here, IDS/IPS systems (BM8), which detect and, if necessary, prevent anomalies in the network, but also monitoring (BM17) and logging systems (BM19) protect against manipulation.

If the actor succeeds in manipulating systems, it is important to have well-trained personnel who are aware of malfunction reports or malfunctions in order to quickly detect damage and changes (BM48). With the help of configuration management (BM18) including version and change tracking (BM24), the affected systems can be restored as quickly as possible.

Sabotage or changes to hardware, especially on the satellite, can be detected and corrected by suitable tamper protection (BM47) with defined test processes before launch.

<!-- page: 27 -->

# Scenario 2: Corrupting simulator data

For a better overview, Table 10 explains the considered application, the affected business process, the considered threat and the described security measures (green) from the list of possible security measures (black) for scenario 2.

Table 10: Summary scenario 2: considered threat, affected business process [green] and described security measures [green].

<table><tr><td>Application</td><td>A215 Simulators</td></tr><tr><td>Possible business processes affected</td><td>GP02</td></tr><tr><td>Threat</td><td>G30: Corrupting of data</td></tr><tr><td>Security measures for G30</td><td>BM1, BM2, BM3, BM7, BM8, BM18, BM19, BM24, BM42, BM43, BM44, BM46, BM48, BM49, BM57</td></tr><tr><td>Cause</td><td>Intent, negligence, defect</td></tr></table>

## Affected business processes/risk description

In the business process GP02 Manufacturing, the simulators within the integration halls are represented by the EGSE. Scenarios are modelled here to simulate a wide variety of impacts on the satellite. Among other things, these influence the development of processes using software that can have an impact on the satellite in defined situations. The results of the simulations can also necessitate material and/or design changes or adjustments.

The information can be manipulated by intent, negligence or defects.

If an actor intervenes here and corrupts the results from the simulations, this changes possible parameters that can lead to the omission of adjustments or negative adjustments. Both simulation results and parameters of the simulation can be changed.

It is also possible that incorrect information is generated or incorrect test parameters are set due to negligence or defects in the simulation unit or the connected sensors.

## Persons involved

Possible actors include an attacker, manipulated/influenced employees, but also unauthorised or poorly trained, careless personnel. The maintenance personnel for plant components can influence the simulation results through incorrect or neglected maintenance.

Personnel working on the equipment or responsible for maintenance and care can also negatively affect the system.

## Description of the scenario

If an actor wants to manipulate the system, he must penetrate the local, personnel, technical and organisational security measures. Once he has gained access to the EGSE and thus the simulation programmes, for which he must break the system's authentication and authentication measures, he can change simulation parameters but also simulation results.

If the systems can also be operated and changed externally, the actor must gain access to the connected systems. In the best case, these should only be accessible within a local network or also within the company network.

If the attack on the system is carried out by an internal perpetrator, the security measures can be breached relatively easily, quickly and undetected. The actor must either become active himself or influence a project participant who has access to the target system so that he manipulates the system as desired.

<!-- page: 28 -->

# Effectiveness of the security measure

In order to gain access to the company premises and to areas relevant to the actor (BM1), the actor can forge employee or visitor badges (BM26) or comply with control mechanisms under false pretences (BM23). Intrusion away from the regular access points is another way to enter the premises.

If the actor is on the premises, he can, for example, infiltrate buildings within a group or, through techniques such as exploiting social customs (social engineering), manipulate his victim so that he even gets the door held open and thus gains access to restricted zones (BM23, BM27). Once the actor has gained access, he can manipulate unsecured systems or gain further access to secured systems (BM2). Here he can use unlocked devices, observe employees entering their access information or use technical means to break access.

Once access has been gained into the systems, they can be manipulated.

If the systems are connected to a network, it is possible to access the systems from less secure facilities in the company. External access is also possible, if the systems are connected to the internet (BM8, BM28).

Errors due to manipulation of results and parameters by application and maintenance personnel can be minimised by appropriate training and qualified personnel (BM48, BM49).

# Scenario 3: Destruction of equipment and media during operation of the MGSE

For a better overview, Table 11 explains the considered application, the affected business processes, the considered threat and the described security measures (green) from the list of possible security measures (black) for scenario 3.

Table 11: Summary scenario 3: considered threat, affected business processes [green] and described security measures [green].

<table><tr><td>Application</td><td>A219 MGSE</td></tr><tr><td>Potential business processes affected</td><td>GP02, GP03, GP04, GP05</td></tr><tr><td>Threat</td><td>G12: Destruction of equipment and media</td></tr><tr><td>Security measures for G22</td><td>BM1, BM2, BM9, BM10, BM11, BM13, BM17, BM18, BM21, BM23, BM24, BM26, BM27, BM33, BM37, BM38, BM39, BM40, BM41, BM45, BM47, BM48, BM49, BM50, BM55, BM48, BM50</td></tr><tr><td>Cause</td><td>Intent, negligence, defect</td></tr></table>

## Affected business processes/risk description

In the business processes GP02, GP03, GP04, GP05, parts of the satellite or the satellite as a whole are clamped in mechanical devices. This enables the assembling of the components and the necessary movement of the satellite as well as the transport. During testing, the satellite is also usually attached to the test fixture. These fixtures are the MGSE.

The fact that the satellite is moved means that there is always a risk of the satellite being damaged. Damage in connection with the MGSE can be caused intentionally, negligently or by defects.

## Persons involved

The negligent or intentional damage or destruction of the satellite or components can be caused by external actors gaining access, but also by internal perpetrators.

Negligent actions leading to damage can be caused by external personnel, maintenance workers, cleaners, etc., but also by carelessness on the part of specialist personnel in the integration and test facilities.

## Description of the scenario

If an actor intends to damage the satellite intentionally, he must gain access to the satellite. To do this, he can gain access to the integration hall, during transport or at the test facility.

<!-- page: 29 -->

An inside perpetrator can damage the satellite through deliberate action. This can be done almost unnoticed and difficult to trace through skilful action.

For example, by manipulating locking bolts, screws or other devices, the actor can separate the satellite from the MGSE in such a way that it is damaged. Also, end stops, end stop switches or configurations can be changed so that the satellite can be controlled beyond the end points. If the control units of the MGSE are networked, an actor, from an exposed position, can move the satellite or components of the satellite beyond possible end points or release locking bolts.

Also, an actor may influence professional or outside personnel to perform harmful acts in relation to the MGSE.

Damage due to negligence can be caused by improper handling of the MGSE and the components attached to it. Errors in attaching the components to the MGSE, loosening of securing bolts, inadequate handovers and documentation, lack of maintenance/TÜV (Technical Inspection Agency) inspections by the specialist personnel or material fatigue can lead to damage.

External personnel operating on the premises may cause damage to the MGSE or components attached to it by unauthorised actions.

# Effectiveness of the security measure

Possible measures to protect against an actor entering restricted zones are already described in scenario 1 (BM1, BM23, BM26).

Inside perpetrators can be very difficult to detect. A fine sense of staff and a high level of information security awareness and behaviour is needed here to recognise suspicious behaviour and report it to the right authorities (BM23).

Clearly defined processes and well-trained or regularly trained personnel (BM21) prepare the employees at sensitive installations for the special threats and processes to be observed. Warning and fault messages on the system and the corresponding reactions as well as reporting chains should be known to the skilled personnel and information about them should be stored in a visible place near the system (BM48, BM50). Markings on safety bolts and interlocks can make a change in the installation quickly recognisable (BM47). A user and role concept that regulates the operation of the system, authentication systems (BM45) and the open wearing of ID cards (employees and visitors) (BM26) can protect against improper/unauthorised use of the systems.

A configuration management system (BM18) ensures that subsequent personnel working on the equipment are informed about changes, thus avoiding accidents and damage or significantly reducing the probability of incidents.

<!-- page: 30 -->

## 7 Cryptographic Notes

The cryptographic concept for securing a satellite must be defined depending on the planned mission, although some aspects are usually the same for almost all missions. The concept must be adapted to the threat scenario, the functional requirements, the protection needs and the elements of the planned system. $ ^{8} $

End-to-end security from Satellite Control Centre to satellite is required, since third-party control, with all its possible effects, is assumed to be the maximum possible damage (total loss).

End-to-end security is enforced by using an encryption device (which can also protect the integrity and authenticity of information) in the satellite and Ground Segment. In this way, the TM/TC link can be protected.

In addition, the communication link between the Satellite Control Centre and the ground station (SLE Link) should also be protected. However, this is less relevant to security, as another ground station antenna can be used in the event of a failure or malfunction of a ground station antenna. To protect the public network connection from the Satellite Control Centre to the ground station, it is recommended to use certified VPN products for the SLE Link.

The security requirements of the payload communication channel (P-link) differ significantly from mission to mission, the minimum requirement being the protection of confidentiality/authenticity/integrity. A mission-specific risk analysis must also be carried out for the payload in order to determine the quality of the measures. It should be noted that the unnoticed compromise of asymmetric key material generally only allows active cryptographic attacks on the confidentiality of data, while the unnoticed compromise of symmetric keys also allows passive (and thus much more difficult to detect) attacks.

Loading the keys into the satellite is another critical aspect, as this may not take place in an environment controlled by the customer or the satellite operator. Residual risks can be reduced by using asymmetric procedures for key agreement between the Ground Segment and the satellite, since, for example, as described above, only active attacks are made possible even in the event of compromise. However, the authenticity of the key material should also be protected accordingly in this case.

Especially for symmetric systems, it should be noted that the requirement for the amount of key material to be provided can be significantly reduced through the appropriate use of key derivation functions (KDFs).

Satellite systems usually require on the ground storage and protection of long-term keys over the lifetime of the system or at least individual satellites of the system. This should be taken into account in the design of the system.

There are approved algorithms, mechanisms, procedures and protocols recommended by the BSI, which are described in the Technical Guideline TR-02102-1 [9]. Deviations from these should be agreed with the client. Especially for high level of protection, the BSI requirements can go beyond the above. Therefore, especially in this case, the BSI must be contacted at an early stage.

Furthermore, protection against quantum cryptographic attacks must always be provided. This is particularly important when using asymmetric cryptographic methods. Information and requirements on suitable procedures, key lengths, etc. can be found in TR-02102-1 and also in the relevant BSI publications. (BSI publication on quantum technologies and post-quantum cryptography)

Due to the typically long development and lifetime of satellite systems, it is strongly recommended to go beyond the security level of TR-02102-1 for all protection levels and to choose cryptographic primitives and key lengths that correspond to a security level of at least 192 bits.

$ ^{8} $  If the project requires the implementation of cryptographic procedures for the satellite, this chapter is mandatory. In addition, it may be specified that a cryptographic concept certifiable by the BSI must be implemented, in which case the Technical Guideline TR-02102-1 shall be applied.

<!-- page: 31 -->

Furthermore, due to these long times, it must be possible to change the crypto procedures used. This so-called crypto-agility of the system (especially of the space part) must be provided for, whereby the authenticity of software/firmware updates must be secured with PQ-suitable cryptographic mechanisms. The mechanism or security anchor for replacing the firmware/software must not be changeable.

Random number generators must be used to generate cryptographic keys and other necessary random numbers. There are BSI requirements for the quality of the random numbers; these are recommended. A specification of functionality classes of random number generators is contained in the documents AIS 20 [10] and AIS 31 [11] or the common mathematical-technical annex [12] and [13]. A PTG.3 or DRG.4 generator should be used. (A PTG.2 compliant random number generator can be used to construct a random number generator that meets the requirements of functionality class PTG.3 through appropriate cryptographic post-processing). For a high level of security, two such generators must be suitably combined for redundancy reasons. Additional information on random number generators and the above-mentioned requirements can be found in Technical Guideline TR-02102-1.

<!-- page: 32 -->

# 8 Outlook

This document is subject to regular review in order to be able to react to new technologies, use cases and risks. The continuous improvement of the guideline and its application notes is also a pursued goal. In a subsequent version of this TR, for example, it is planned to group the identified security measures into categories (e.g., "infrastructure", "organisational"). The BSI welcomes suggestions and ideas for improvement in all aspects of this TR.

The creation of further TRs, in which e.g., the Ground Segment or special features caused by "New Space" are taken into account, is planned.

<!-- page: 33 -->

# Appendix A: List of Threats

Table 12: List of Threats

<table><tr><td>Number Threat</td><td>Description of threat</td><td>Explanation</td><td>Category Intent [V] Negligence [F] Defect [D] Environmental influence [U]</td><td>Protection goals affected Confidentiality [C] Integrity [I] Availability [A]</td></tr><tr><td>G01</td><td>Loss/alteration of information</td><td>Information is obtained/stored/processed; this information can be lost or changed</td><td>V, F, D</td><td>C, I, A</td></tr><tr><td>G02</td><td>Loss/theft of equipment and/or media</td><td>Devices or media are changeable in location with varying degrees of effort; different devices must be changeable (e.g., test devices/measuring devices)</td><td>V, F</td><td>C, A</td></tr><tr><td>G03</td><td>Loss/theft during shipping</td><td>Devices can be sent internally to other locations or externally e.g., for calibration/verification or also sent for repair or use at other locations</td><td>V, F</td><td>C, I, A</td></tr><tr><td>G04</td><td>Unauthorised access to recycled or disposed media</td><td>Third parties get access to information from disposed/recycled media</td><td>V, F, D</td><td>C</td></tr><tr><td>G05</td><td>Physical access by unauthorised persons</td><td>Unauthorised access/intrusion into buildings, premises and systems</td><td>V, D</td><td>C, I, A</td></tr><tr><td>G06</td><td>Unnoticed information theft</td><td>Integrated with other threats.</td><td></td><td></td></tr><tr><td>G07</td><td>Logical compromise of networked devices</td><td>Compromise of devices with communication interface via the network</td><td>V, D</td><td>C, I, A</td></tr><tr><td>G08</td><td>Compromise of updates through malware</td><td>Integrated with other threats.</td><td></td><td></td></tr><tr><td>G09</td><td>Exploitation of vulnerabilities in the application systems</td><td>Exploitation of zero-day vulnerabilities unknown to the user</td><td>V, D</td><td>C, I, A</td></tr></table>

<!-- page: 34 -->

<table><tr><td>G10</td><td>Theft of authentication information</td><td>Physical or logical theft e.g., via keylogger/PIN letter</td><td>V</td><td>C, I, A</td></tr><tr><td>G11</td><td>Damage due to environmental influences</td><td>Damage of information systems/information by e.g., fire, water, environmental pollution, dust, corrosion, frost</td><td>U, V, F</td><td>A</td></tr><tr><td>G12</td><td>Destruction of equipment and media</td><td>Destruction by natural threat, human action or defects</td><td>V, D</td><td>A</td></tr><tr><td>G13</td><td>Failure of power supply</td><td>(See explanation Elementary Threats G 0.8 Failure or Disruption of the Power Supply)</td><td>U, V, F, D</td><td>C, I, A</td></tr><tr><td>G14</td><td>Failure of communication networks</td><td>(See explanation Elementary Threats G 0.9 Failure or disruption of Communication Networks)</td><td>U, V, F, D</td><td>A</td></tr><tr><td>G15</td><td>System failure</td><td>Systems must be examined in relation to the business processes</td><td>U, V, F, D</td><td>I, A</td></tr><tr><td>G16</td><td>Damage due to electromagnetic/ thermal radiation/pulses</td><td>Electromagnetic/thermal radiation refers to the transmission of energy by electromagnetic waves. Damage to systems can result from excessive exposure to radiation. Radiation can affect systems both in the test environment and in orbit.</td><td>U, V, F, D</td><td>I, A</td></tr><tr><td>G17</td><td>Remote spying, eavesdropping</td><td>The methods of eavesdropping range from manipulated telephones and radio bugs, use of laser eavesdropping devices to IP-based and wireless IT and TC systems.</td><td>V</td><td>C</td></tr><tr><td>G18</td><td>Disclosure of information</td><td>Third parties gain knowledge of sensitive information</td><td>V, F, D</td><td>C</td></tr><tr><td>G19</td><td>Theft/manipulation of media or documents</td><td>Theft/manipulation of data carriers, IT systems, accessories, data or documents</td><td>V</td><td>C, I, A</td></tr><tr><td>G20</td><td>Theft of equipment</td><td></td><td>V</td><td>A</td></tr><tr><td>G21</td><td>Use of data from non-trusted sources</td><td>Use of untrusted internal or external values</td><td>V, F</td><td>C, I, A</td></tr><tr><td>G22</td><td>Sabotage through hardware/software</td><td>Targeted or secret intervention to change target objects of all kinds unnoticed, e.g., DVDs, USB sticks, applications, databases, etc.</td><td>V</td><td>C, I, A</td></tr><tr><td>G23</td><td>Failure/malfunction of equipment</td><td></td><td>U, V, F, D</td><td>I, A</td></tr></table>

<!-- page: 35 -->

<table><tr><td>G24</td><td>Saturation of the information system</td><td>Full utilisation of hardware limit or storage capacity reached e.g., DoS</td><td>V, F, D</td><td>C, I, A</td></tr><tr><td>G25</td><td>Malfunction of software</td><td></td><td>V, F, D</td><td>C, I, A</td></tr><tr><td>G26</td><td>Failure to maintain information systems</td><td>Damage due to lack of maintenance or hardware regeneration because of EoL</td><td>V, F</td><td>C, I, A</td></tr><tr><td>G27</td><td>Non-authorised use of equipment</td><td>Unauthorised access to or misuse of device(s)</td><td>V</td><td>C, I, A</td></tr><tr><td>G28</td><td>Use of non-authorised software</td><td>Use of counterfeit or copied software, e.g., pirated software that may contain malware.</td><td>V</td><td>C, I, A</td></tr><tr><td>G29</td><td>External control of the microcontroller</td><td>Tampering with the control or control units (MGSE) by remote control or via networked devices</td><td>V</td><td>C, I, A</td></tr><tr><td>G30</td><td>Corruption of data</td><td>Corruption of data due to measurement errors, errors in data processing and manipulation</td><td>V, F, D</td><td>I, A</td></tr><tr><td>G31</td><td>Operating errors</td><td>Incorrect handling of systems or applications</td><td>F, D</td><td>C, I, A</td></tr><tr><td>G32</td><td>Abuse/falsification of rights</td><td>Misuse and modification of access rights and permissions</td><td>V</td><td>C, I, A</td></tr><tr><td>G33</td><td>Refusal of actions</td><td>e.g., postponing or ignoring updates</td><td>V, F</td><td>C, I, A</td></tr><tr><td>G34</td><td>Social engineering</td><td>(See explanation Elementary Threats G 0.42 Social engineering): Deliberate deception regarding the identity and intention of the perpetrator in order to gain access to desired premises or information.</td><td>V</td><td>C, I, A</td></tr><tr><td>G35</td><td>Malware</td><td>(See explanation Elementary Threats G 0.39 Malware): Use of software with the aim of executing unwanted and usually harmful functions on an IT system; usually without the user&#x27;s knowledge.</td><td>V, D</td><td>C, I, A</td></tr><tr><td>G36</td><td>Faking environmental events/alarms</td><td>Displaying incorrect values e.g., room temperature</td><td>V, D</td><td>A</td></tr><tr><td>G37</td><td>Destruction/damage of the satellite</td><td>Negligence, improper handling, untrained handling and deliberate damage of the satellite</td><td>V, F, D</td><td>A</td></tr></table>

<!-- page: 36 -->

<table><tr><td>G38</td><td>Failure of air conditioning or water supply</td><td>Causing unfavourable climatic conditions for people and systems due to failure of air conditioning and water supply (e.g., heat, frost).</td><td>U, V, F, D</td><td>A</td></tr><tr><td>G39</td><td>Interception of compromising interference signals</td><td>Electronic warfare e.g., recording of frequency bands</td><td>V</td><td>C</td></tr><tr><td>G40</td><td>Position detection (telemetry/power data)</td><td>Derive information on the orientation of the satellite in order to draw conclusions on its function.</td><td>V, D</td><td>C</td></tr><tr><td>G41</td><td>Personnel absence</td><td>Loss of information, non-fulfilment of tasks, non-compliance with the four-eyes principle or non-enforceability of the roles and rights concept, e.g., due to personnel absence.</td><td>V, F</td><td>C, A</td></tr><tr><td>G42</td><td>Change of parameters</td><td>Deliberate or incorrect modification of the satellite&#x27;s parameters or test procedures</td><td>V, F, D</td><td>C, I, A</td></tr><tr><td>G43</td><td>Discharge of the batteries</td><td>Faulty or deliberate discharge of the satellite&#x27;s batteries</td><td>V, F, D</td><td>A</td></tr><tr><td>G44</td><td>Failure of monitoring systems</td><td></td><td>V, F, D</td><td>A</td></tr><tr><td>G45</td><td>Damage/destruction due to errors during loading</td><td>Damage/destruction during loading of the satellite between clean room - container - test station/launch facility.</td><td>V, F, D</td><td>I, A</td></tr><tr><td>G46</td><td>Damage/delay during transport</td><td>Damage of the satellite or delay during transport</td><td>V, F, D</td><td>A</td></tr><tr><td>G47</td><td>Jamming, Spoofing</td><td>Interference with radio signals by using an overly strong signal in the same frequency range or emitting interference signals that imitate the GNSS signal.</td><td>V</td><td>I, A</td></tr><tr><td>G48</td><td>Assault</td><td>(See explanation Elementary Threats G 0.34 Assault)</td><td>V</td><td>A</td></tr><tr><td>G49</td><td>Coercion, Blackmail or Corruption</td><td>(See explanation Elementary Threats G.035 Coercion, Blackmail or Corruption) The threat of violence or other harms in order to gain access to desired premises or information.</td><td>V</td><td>C, I, A</td></tr><tr><td>G50</td><td>Identity theft</td><td>(See explanation Elementary Threats G0.36 Identity theft) targeted take-over of a person&#x27;s identity by stealing personal items or information.</td><td>V</td><td>C, I, A</td></tr></table>

<!-- page: 37 -->

<table><tr><td>G51</td><td>Preventing services</td><td>Deactivation or unavailability of security services e.g., cancellation of virus scan, deactivation of firewall, etc.</td><td>V, F</td><td>C, I, A</td></tr><tr><td>G52</td><td>Attack with Specially Crafted Messages</td><td>(See explanation Elementary Threats G.043 Attack with Specially Crafted Messages)</td><td>V, F</td><td>C, I, A</td></tr><tr><td>G53</td><td>Unauthorised entry to premises</td><td>(See explanation Elementary threats G 0.44 Unauthorised entry to premises) Unauthorised entry into buildings or premises with the aim of gaining unauthorised access to information, systems.</td><td>V, D</td><td>C, I, A</td></tr></table>

Threats G06 and G08 were considered obsolete later in the analysis process, as these threats are already considered elsewhere.

<!-- page: 38 -->

# Appendix B: List of Security Measures

Table 13: List of Security Measures

<table><tr><td>BM</td><td>Security measure</td><td>Explanation</td><td>Description</td></tr><tr><td>BM1</td><td>Setting up a security area/ restricted zone</td><td>Setting up a security area/restricted zone for office building, integration hall, transport container, archive, test facility and launch facilitySee definition of the term in the description: Access should be regulated by an electronic access system (or by guards), access should be logged (logbook), security by means of video surveillance/physical protection (e.g., fence), persons without their own access authorisation must be accompanied, announcement and observance of procedures and guidelines (e.g., observance of the VS-NfD leaflet).</td><td>Security areas are areas where only a certain group of people has access. In this area, there are specifications that regulate the stay of employees, external workers and visitors.Restricted zones are located within the security areas and restrict access to a smaller group of people; higher security measures, which must be defined, apply here.Security areas can start at the entrance to the site, exclusion zones are buildings/rooms within the security areas.Setting up and defining rules for the areas protects against unauthorised entry and stay.Security areas and exclusion zones can also be set up during transport to the test facility or the launch facility. It is conceivable here to define a security area that includes, for example, the truck including the trailer and the restricted zone of the transport container itself.Restricted zones and security areas can be protected by technical and organisational measures.Measures include access control (structural and/or organisational), logging, monitoring, etc.</td></tr><tr><td>BM2</td><td>Definition and implementation of a roles and rights concept</td><td>Logical and physical access/access regulations, e.g. enforcement of least privilege principle, need-to-know principle</td><td>A role and rights concept regulates both logical and physical access. Who has access rights where, how to deal with external persons, but also access rights to files. It regulates the responsibilities and tasks of persons and groups of persons.</td></tr><tr><td>BM3</td><td>Mobile devices under lock and key</td><td>Ensure controlled access to mobile devices (e.g., measuring devices, computers, tablets, cell phones) for authorized personnel only.</td><td>Mobile devices are notebooks, tablets and mobile phones as well as measuring and testing devices. The handling of the devices must be regulated, devices for non-daily use should be kept under lock and key, and the issue could be documented. The group of people who may have access must be defined.</td></tr></table>

<!-- page: 39 -->

<table><tr><td>BM4</td><td>Remote access/ remote deletion in case of loss of equipment</td><td>Implementation of remote access/remote deletion for stationary and especially mobile devices</td><td>If devices are lost, remote access to the devices must be blocked - if technically possible - or, at best, the devices must be deleted.</td></tr><tr><td>BM5</td><td>Integrity check of the software supply chain</td><td>Ensuring integrity through technical measures (e.g., hash sum) and organisational measures (e.g., sealed letters, personal handover) as well as auditing of suppliers</td><td>If processes are defined that ensure the integrity of the delivered software, the risks of infecting affected systems are minimised. Processes can be organisational measures such as sealed shipping envelopes, but also technical measures such as hash sums. In addition to organisational and technical measures, suppliers can be audited and sensitised through audit processes. If commercial or open-source software is used or if software is shipped from other locations, the integrity is not or only minimally protected without appropriate processes and the software could be manipulated. This applies to all processes where software is brought in. Supply chain policies: SLAs with software suppliers should clarify how software is developed and whether security is considered from the outset in development, testing, integration and validation. In parallel, third-party software audits can be considered as an option.</td></tr></table>

<!-- page: 40 -->

<table><tr><td>BM6</td><td>Fixing devices at their workplace</td><td>Theft protection of mobile devices by temporarily fixating the devices in place at the place of work</td><td>Mobile equipment that does not necessarily have to be transportable can be fixated permanently or temporarily. Permanent fixation is a structural measure to install the devices in a fixed location. This can be, for example, tablets that are firmly embedded in tables or built into consoles, as the option of mobility of the device is not needed. Temporary fixation is to be understood as the temporary use of the devices in fixed but changing locations. Here, holders and safety devices can be used so that the devices are protected from falling down and being stolen.</td></tr><tr><td>BM7</td><td>Implementation of a logging and auditing concept</td><td>Record access to information by means of system, security and procedure logging (e.g., confidentiality, data protection) and subsequent auditing.</td><td>The logging and auditing concept provides procedurally secure specifications for logging and auditing. Processes, responsibilities and competences are defined. In auditing, a distinction is generally made between three forms of audits:- System auditing serves to audit the conformity of existing systems to standards and checks the implementation of the defined regulations and specifications.- the security audit checks measures for risk and vulnerability analysis of the systems. Threats that can occur due to organisational deficiencies, technical accidents or even criminal acts are to be considered.A system is said to be compromised when a threat encounters a vulnerability.</td></tr></table>

<!-- page: 41 -->

<table><tr><td>BM8</td><td>Use of IDS/IPS systems</td><td>Use of host or network intrusion detection/prevention systems (signature-based or anomaly-based)</td><td>IDS/IPS systems can be used to monitor data traffic in the network and to identify known harmful behaviour patterns.IDS systems are used to detect known malicious behaviour patterns in networks and inform the administrator and/or user of the affected system.IPS systems identify malicious activities, and in addition, when a malicious activity occurs, measures are initiated to prevent the occurrence of damage.</td></tr><tr><td>BM9</td><td>Installing fire alarm/fire extinguishing systems</td><td>Depending on the environmental conditions, choose appropriate fire detection methods and systems (e.g., use of non-invasive means and fire extinguishing means in the integration hall) as well as use of maintenance measures and regular testing of the measures</td><td>Fire alarm and fire extinguishing systems ensure availability. A suitable choice of fire alarm or fire extinguishing systems must be made according to the environment. In a clean room, for example, a fire extinguishing medium must be selected which, at best, does not negatively affect the conditions of the clean room and protects material and personnel in the best possible way.Regular inspection and maintenance work must be carried out and documented by qualified personnel.</td></tr><tr><td>BM10</td><td>Protect equipment against moisture</td><td>Protection of the units against humidity at the place of manufacture/ in the transport container/ at the place of storage.</td><td>Sensitive equipment must be protected against moisture. In the different phases of life, moisture can affect the project from different sources. Material and organisational measures can protect the equipment.</td></tr><tr><td>BM11</td><td>Operate equipment in a clean and climatically controlled environment.</td><td>Protection of the units against environmental influences (e.g., dust, corrosion)</td><td>Sensitive equipment should be kept in a climatically controlled and monitored environment, up to and including the use of clean rooms in accordance with appropriate standards. This includes the clean room with all associated organisational measures and controls as well as regular inspection/maintenance.</td></tr><tr><td>BM12</td><td>Definition and implementation of a data backup concept</td><td>Define processes for securing the information (e.g., regular creation of backups).</td><td>A data backup concept regulates the technical and organisational implementation of data backup with the aim of protecting information against loss. Backup cycles must be defined, responsibilities and competences must be defined and it must be ensured that the reconstruction of the backed-up data and information is feasible at any time.</td></tr></table>

<!-- page: 42 -->

<table><tr><td>BM13</td><td>Create a radiation-protected environment</td><td>Attention to compromising radiation, installation of sensors and warning systems</td><td>Radiation can emanate from the project and be used by an attacker to obtain information (radiation).Radiation can also affect the project and alter information, render it unusable or damage material.To minimise the risk of interception of information, one can use special hardware that has been tested for radiation resistance. BSI Technical Guideline - 03305 should be used for this purpose. The National Zone Model of Radiation Security deals with the assessment of buildings and properties in terms of their radiation properties.Radiation affecting the project can be detected by sensors and warning systems. Special protection from radiation of sensitive components can be established by shielding materials.</td></tr><tr><td>BM14</td><td>Use checksum test method</td><td>Tamper protection and ensuring authenticity when transferring information to external media</td><td>The checksum check procedure calculates a certain value based on the output data; this value can be used to check the integrity of the files. The complexity of the calculation rule determines the scope and accuracy of the error detection.If information is transmitted - conceivably all transmission paths permitted in the project - it can be marked with a checksum before transmission so that the recipient can check the data for consistency and integrity.Hash-based procedures can also be used.</td></tr><tr><td>BM15</td><td>Location of information on secured server</td><td>Storing files in pre-defined secure locations instead of e.g., mobile devices, and taking appropriate measures, e.g., encryption, access tokens, safekeeping.</td><td>Information can be stored centrally on a server that stores the information redundantly. This means that information does not have to be stored locally on mobile devices, so that if a device is lost, no information can be lost or misused. This protects the information stored on mobile devices in case of loss/theft of the devices.</td></tr></table>

<!-- page: 43 -->

<table><tr><td>BM16</td><td>Have redundancy systems in place</td><td>Ensuring availability and functionality e.g., recovery of data stocks; observance of time specifications e.g., recovery time as well as types of redundancy e.g., high-availability network, diesel generator, air-conditioning systems</td><td>Redundancies ensure a fast change of systems. There are different types of redundancy, which differ in the type of system and the speed of change between systems. From immediate change without downtimes to the exchange of systems/components that are kept in stock and have to be changed in the event of an incident.Not only computer or storage systems are kept redundant. Devices that are necessary for the implementation of the project, such as power supply in the form of UPSs/generators or air-conditioning units, etc., can also be designed redundantly. Measuring instruments can also be operated redundantly to ensure the integrity of the measurement results.</td></tr><tr><td>BM17</td><td>Implement monitoring systems</td><td>e.g., monitoring of system parameters/ system conditions/ production conditions/ weather conditions, localisation of a transport container</td><td>Monitoring systems are used for system monitoring and quick identification and localisation of failures/problems. Computer systems, storage, networks, but also environmental and ambient parameters such as humidity, temperature, etc. are monitored in order to optimally adjust possible regulating devices to the external requirements.</td></tr><tr><td>BM18</td><td>Definition and implementation of configuration management</td><td>Monitoring the configuration and configuration change of devices by means of e.g., lifetime data sheets, version control for information preservation (especially crypto devices)</td><td>Configuration management ensures that the current configurations of the systems are documented. The configurations are monitored and configuration changes are documented. The documented configuration also supports the restoration of systems, e.g., when importing backups.</td></tr><tr><td>BM19</td><td>Regularly check logging information/logs</td><td>Implementation and realisation of the corresponding processes regarding the type and frequency of auditing as well as tool-supported review and evaluation of logging information within the scope of auditing</td><td>Regular checking of logging information in the form of an internal audit (event-related auditing, if required); auditing responsibilities are defined (auditor role); among other things, logging processes, system logs and all types of security-relevant log information are recorded.</td></tr></table>

<!-- page: 44 -->

<table><tr><td>BM20</td><td>Allow installation only of tested and approved software</td><td>Release and installation in compliance with defined rights and processes only by authorised personnel e.g., use of a test environment</td><td>New software or software updates/patches should be checked, tested and released before going into operation in the system. Processes as well as responsibilities and competences should be defined here. A test environment can also be set up so that new software, patches/updates and changes to the configuration can be tested for their functionality and possible effects. In this way, system failures during the installation of the software and configurations can be documented in order to schedule the installation on the live system so that the restrictions can be kept as small as possible.</td></tr><tr><td>BM21</td><td>Staff must be fully trained on the equipment to be used.</td><td>Provision of manuals and training materials as well as regular training on the equipment to be used, e.g., use case modelling.</td><td>Personnel who move around in sensitive environments and operate equipment must be regularly instructed on their activities.</td></tr><tr><td>BM22</td><td>Definition of an emergency preparedness concept and implementation of an emergency manual</td><td>Observance of the BSI 200-4 standard; practical implementation of the concept, e.g., awareness-raising among staff.</td><td>An emergency preparedness concept shall be drawn up that takes into account organisational, personnel and technical measures. Derived from the emergency preparedness concept, an emergency manual shall be prepared that describes the reactive measures.</td></tr><tr><td>BM23</td><td>Regular training on information security topics</td><td>Ensuring that the training content is up to date and that training participation can be proven, e.g., live tests using phishing simulation</td><td>Regular staff sensibilisation helps to notice information security incidents. Only regular information security briefings strengthen the resilience of an organisation.</td></tr><tr><td>BM24</td><td>Change tracking / documentation for (system) changes</td><td>Use of both tool-based change management and version management (e.g., software version)</td><td>Change tracking and documentation of system changes provides information about the version histories of hardware or software components used and which specific changes were made to systems and when.</td></tr><tr><td>BM25</td><td>Definition of the processes for the destruction of information/data carriers</td><td>Defining the processes and ensuring the training of the staff and provision of the necessary tools and equipment</td><td>Information must first be identified and described across all processes and in all life cycles. It is important to specify in each process and thus in each phase exactly when and how information is to be destroyed, e.g., regulations for handling information on a defective data carrier. In the case of highly sensitive information, the (defective) data carrier must be destroyed. For this purpose,</td></tr></table>

<!-- page: 45 -->

<table><tr><td></td><td></td><td></td><td>procedural descriptions are to be made in centrally accessible documentation.</td></tr><tr><td>BM26</td><td>Visible wearing of employee/visitor badges</td><td>Mandatory identification of staff and visitors as well as receiving and escorting for continuous control of staff and visitors; observance of further measures e.g., setting up a restricted zone</td><td>Clear and precise guidelines/instructions are needed that service and visitor badges are to be worn visibly. Authorised persons are to be identified by wearing service and visitor badges.</td></tr><tr><td>BM27</td><td>Prevention of unauthorised access to the restricted zone</td><td>Establish meeting places within the restricted zone (coffee, smoking corners, etc.) by minimising access, e.g., to avoid tailgating.</td><td>Restricted zones may only be entered by authorised persons. This is ensured by access control systems, among other things.</td></tr><tr><td>BM28</td><td>Setting up the network as a security zone</td><td>Network segmentation based on the specifications for network architecture and design</td><td>The creation of different security zones within a network up to the physical separation/separation of dedicated network segments.</td></tr><tr><td>BM29</td><td>Use of separate (task-specific networks)</td><td>Network segmentation based on the requirement profile and security level</td><td>Within a network, zones for services and other task-specific uses are to be defined and set up.</td></tr><tr><td>BM30</td><td>Definition and implementation of a patch management concept</td><td>Carry out/check software updates regularly</td><td>A patch management concept must be created that regulates and documents the responsibilities, patch cycles and processes.</td></tr><tr><td>BM31</td><td>Use suitable transport companies/means</td><td>The services offered by the transport companies, the means of transport provided or the courier services commissioned must be checked with regard to their scope of services and execution - measured against contractually specified requirements. Conducting audits or self-assessments at a courier/transport company can also be a valuable tool to be able to control the transport requirements in practice.</td><td>For security-sensitive critical transports, suitable transport companies and means (e.g., secured containers, courier service) are selected, taking into account customer and project requirements (e.g., security check).</td></tr></table>

<!-- page: 46 -->

<table><tr><td>BM32</td><td>Transport of hardware/documents by trusted personnel</td><td>Trustworthiness can be achieved through security checks of the staff employed.</td><td>Use of trustworthy personnel for transport, taking into account time and security-related general conditions for transport. When sending documents in electronic form, protected communication channels or encryption of the information for transmission via open communication channels can be used.</td></tr><tr><td>BM33</td><td>Supervised presence in a restricted zone of visitors/external personnel</td><td>Registration/ identification/ control of visitors</td><td>Visitors and outside personnel must be supervised at all times.</td></tr><tr><td>BM34</td><td>Use virus protection programmes/update regularly</td><td>Definition of and compliance with requirements and specifications for virus protection programmes, e.g., licensing requirements, specifications for non-networked systems and consideration of testing and update cycles.</td><td>A virus protection concept must be drawn up. In particular, the responsibilities, processes, AV programmes, update cycles, systems to be used including virus definitions are defined in this concept.</td></tr><tr><td>BM35</td><td>Use Cyber Threat Intelligence (CTI)</td><td>Define processes and action chains (e.g., define responsibilities Use of a CERT) when using CTI to receive Indicators of Compromise (IOCs) and import them into the systems (e.g., IDPS).</td><td>Necessary to protect against new types of threats.</td></tr><tr><td>BM36</td><td>Check software suppliers</td><td>Checking the software supply chain e.g., VS instruction</td><td>Determination and implementation of an applicable security standard at the software developer/software supplier.</td></tr><tr><td>BM37</td><td>Air quality monitoring (temperature, humidity, dirt particles)</td><td>Also includes transport</td><td>It must be ensured that no damage occurs due to environmental influences or exceeding/falling below defined limits.</td></tr><tr><td>BM38</td><td>Use of clean rooms</td><td>Use of clean rooms</td><td>It must be ensured that no damage is caused by contamination.</td></tr><tr><td>BM39</td><td>Air conditioning through the use of air conditioning units</td><td>Also includes transport</td><td>It must be ensured that no damage occurs due to environmental influences or exceeding/falling below defined limit values.</td></tr><tr><td>BM40</td><td>Use of emergency power generators and UPS systems</td><td>Definition of requirements for defined facilities and premises before project start and implementation</td><td>It shall be ensured that the function of security equipment and the availability of critical installations are guaranteed in the event of power failures. Damage due to uncontrolled power failures shall be avoided.</td></tr></table>

<!-- page: 47 -->

<table><tr><td>BM41</td><td>Radiation monitoring in threatous areas</td><td>Definition of radiation threat levels to protect equipment and personnel; protection of personnel or damage to equipment from radiation (e.g., shielding of a sensor of a measuring device).</td><td>Use of equipment, instruments and other consumables to detect, monitor, quantify and/or contain threatous radiation in threatous areas.</td></tr><tr><td>BM42</td><td>Keep documents and media under lock and key</td><td>Preparation of clean desk specifications; provision of file storage rooms and/or safes that meet client/project requirements.</td><td>Application of the respective valid project-specific specifications; in the case of VS (classified information) projects, the classified information instruction applies.</td></tr><tr><td>BM43</td><td>Documenting the output of documents and media</td><td>Inventory of documents; define access authorisations, define return periods; serial numbers, authorised users, VS (classified information) registry</td><td>Application of the respective valid project-specific specifications; in the case of VS (classified information) projects, the classified information instruction applies.</td></tr><tr><td>BM44</td><td>Regular checking of the integrity and completeness of information</td><td>Regular inventory control</td><td>Define and implement processes for regular review of the inventory.</td></tr><tr><td>BM45</td><td>Guidelines for password security</td><td>See It-Grundschutz Compendium</td><td></td></tr><tr><td>BM46</td><td>Inventory of equipment, documents and data carriers</td><td>Serial numbers, authorised users, VS (classified information) registry</td><td>Processes should be defined and established for commissioning, inventory, operation and decommissioning.</td></tr><tr><td>BM47</td><td>Measures to protect against changes in devices and their information (tamper)</td><td>Define processes, training to detect attacks Measures: e.g., seal protection, electronic security, alarm, if necessary, reaction such as data deletion, shutdown</td><td>Processes for change detection should be defined and implemented. The following measures could be applied as part of the processes: Training to detect attacks and corresponding measures such as seal protection, electronic security, alarm detection and, if necessary, simultaneous reaction in the form of data deletion or equipment shutdown.</td></tr></table>

<!-- page: 48 -->

<table><tr><td>BM48</td><td>Sensitisation in dealing with fault messages and malfunctions</td><td>Training on timely recognition and appropriate reaction to fault messages in accordance with specifications from the role and rights concept</td><td>Training on timely detection and appropriate response to fault messages according to specifications from the emergency preparedness concept.</td></tr><tr><td>BM49</td><td>Training/instruction of critical installations</td><td>Definition and designation of critical equipment at the beginning of the project (e.g., measuring devices that can lead to overvoltage); provision of manuals and training documents as well as regular training regarding critical equipment (catastrophic effect and existence-threatening damage if used incorrectly); use of equipment is only permitted after proof of training</td><td>Designation of critical equipment, provision of manuals and training materials, and regular training on the handling of critical equipment.</td></tr><tr><td>BM50</td><td>Regular training in accident prevention regulations (UVV)</td><td></td><td></td></tr><tr><td>BM51</td><td>Suitable frequency band management</td><td></td><td>Ensure communication, e.g., by maintaining redundant frequencies and defining processes for changing frequencies during operation.</td></tr><tr><td>BM53</td><td>Communication with the satellite in several communication channels/media</td><td>Ensuring communication, e.g., by providing redundant transmission paths.</td><td>Redundant communication hardware should be available; for example, the use of an optical link via laser communication. This can be used as an additional transmission path to the satellite.</td></tr><tr><td>BM54</td><td>Using encrypted communication</td><td>Ensure confidentiality/integrity/authenticity on the basis of an encryption concept; see also IT-Grundschutz Compendium (CON 1).</td><td>Creation and implementation of a crypto concept to secure the communication channels.</td></tr></table>

<!-- page: 49 -->

<table><tr><td>BM55</td><td>Detection of communication problems</td><td></td><td>Ensure communication through appropriate measures against jamming.</td></tr><tr><td>BM56</td><td>Integrity check of sent/received information</td><td></td><td>Ensuring the integrity of communications through appropriate measures against spoofing and replay attacks.</td></tr><tr><td>BM57</td><td>Carrying out penetration tests</td><td>Applications of the measures from the IT-Grundschutz Compendium</td><td>Planning and execution of regular penetration tests according to current threats and threat scenarios</td></tr><tr><td>BM58</td><td>Conducting vulnerability scans</td><td>Applications of the measures from the IT-Grundschutz Compendium</td><td>Regular internal checks of the S/W used to detect configuration vulnerabilities, e.g., in order to make system changes.</td></tr><tr><td>BM59</td><td>Security Information and Event Management (SIEM) / Security Operations Center (SOC)</td><td>see Grundschutz Compendium (DER 1)</td><td>The logging of security-relevant events of the system management should be integrated into a Security Information and Event Management (SIEM) system.</td></tr></table>

<!-- page: 50 -->

# Appendix C: Assignment of Threats to Security Measures

Table 14: Allocation Table: Assignment of Threats to Security Measures

<table><tr><td>Business Processes (GP)</td><td>Application NR</td><td>Application Name</td><td>G</td><td>Threat</td><td>BM</td></tr><tr><td rowspan="10"></td><td>A214</td><td>Soft-/Hardware Test Tools</td><td>G01</td><td>Loss/alteration of information</td><td>BM1, BM2, BM3, BM4, BM7, BM8, BM12, BM 14, BM15, BM16, BM18, BM19, BM20, BM21, BM23, BM24, BM25, BM26, BM27, BM28, BM29, BM31, BM32, BM33, BM34, BM36, BM40, BM42, BM43, BM44, BM45, BM46, BM47, BM48</td></tr><tr><td></td><td></td><td>G02</td><td>Loss/theft of equipment and/or media</td><td>BM1, BM3, BM4, BM6, BM12, BM15, BM16, BM23, BM26, BM27, BM31, BM32, BM33, BM42, BM43, BM45, BM46</td></tr><tr><td></td><td></td><td>G03</td><td>Loss/theft during shipment</td><td>BM4, BM31, BM32</td></tr><tr><td></td><td></td><td>G04</td><td>Unauthorised access to recycled or disposed media</td><td>BM12, BM15, BM23, BM25, BM31, BM32, BM43, BM46</td></tr><tr><td></td><td></td><td>G05</td><td>Physical access by unauthorised persons</td><td>BM1, BM2, BM3, BM4, BM22, BM23, BM26, BM27, BM31, BM32, BM33, BM42, BM43, BM45, BM47</td></tr><tr><td></td><td></td><td>G06</td><td>unnoticed information theft</td><td>BM1, BM2, BM3, BM7, BM8, BM12, BM15, BM19, BM23, BM25, BM26, BM27, BM28, BM29, BM33, BM34, BM35, BM42, BM43, BM44, BM45</td></tr><tr><td></td><td></td><td>G07</td><td>Logical compromise of networked devices</td><td>BM1, BM2, BM3, BM5, BM7, BM8, BM12, BM15, BM17, BM18, BM19, BM20, BM22, BM23, BM26, BM27, BM28, BM29, BM30, BM33, BM34, BM35, BM36, BM45, BM47, BM48, BM57, BM58, BM59</td></tr><tr><td></td><td></td><td>G12</td><td>Destruction of equipment and media</td><td>BM1, BM3, BM6, BM9, BM10, BM13, BM21, BM22, BM23, BM26, BM27, BM31, BM32, BM33, BM40, BM41, BM42, BM43, BM48</td></tr><tr><td></td><td></td><td>G13</td><td>Power supply failure</td><td>BM12, BM15, BM21, BM22, BM33, BM40, BM48, BM49</td></tr><tr><td></td><td></td><td>G17</td><td>Remote spying, eavesdropping</td><td>BM1, BM2, BM3, BM5, BM7, BM8, BM15, BM17, BM19, BM20, BM23, BM28, BM29, BM30, BM34, BM35, BM36, BM54, BM58</td></tr><tr><td></td><td></td><td>G18</td><td>Disclosure of information</td><td>BM1, BM2, BM3, BM4, BM15, BM19, BM21, BM23, BM25, BM26, BM27, BM28, BM29, BM31, BM32, BM33, BM42, BM43, BM44, BM45, BM47, BM54</td></tr></table>

<!-- page: 51 -->

<table><tr><td rowspan="11"></td><td></td><td></td><td>G21</td><td>Use of data from non-trusted sources</td><td>BM5, BM14, BM20, BM23, BM24, BM30, BM31, BM32, BM34, BM36, BM44, BM46, BM47, BM54, BM56</td></tr><tr><td></td><td></td><td>G22</td><td>Sabotage by means of hardware/software</td><td>BM1, BM2, BM5, BM8, BM14, BM17, BM18, BM19, BM20, BM23, BM24, BM26, BM27, BM28, BM29, BM30, BM31, BM32, BM33, BM34, BM35, BM36, BM45, BM46, BM47, BM48, BM58, BM59 (SIEM)</td></tr><tr><td></td><td></td><td>G23</td><td>Failure/malfunction of equipment</td><td>BM6, BM7, BM8, BM10, BM16, BM17, BM18, BM19, BM20, BM21, BM22, BM23, BM24, BM28, BM29, BM30, BM34, BM35, BM36, BM40, BM48, BM49, BM50</td></tr><tr><td></td><td></td><td>G24</td><td>Saturation of the information system</td><td>BM7, BM8, BM17, BM18, BM19, BM20, BM21, BM28, BM29, BM30, BM34, BM35, BM48, BM56, BM57, BM58</td></tr><tr><td></td><td></td><td>G25</td><td>Malfunction of software</td><td>BM5, BM7, BM17, BM18, BM19, BM20, BM24, BM30, BM36, BM48, BM59</td></tr><tr><td></td><td></td><td>G26</td><td>Breach of information system maintenance</td><td>BM7, BM18, BM21, BM23, BM24, BM30, BM34, BM46, BM48, BM58</td></tr><tr><td></td><td></td><td>G27</td><td>Non-authorised use of equipment</td><td>BM1, BM2, BM3, BM19, BM23, BM26, BM27, BM33, BM45, BM59</td></tr><tr><td></td><td></td><td>G28</td><td>Use of unauthorised software</td><td>BM5, BM7, BM14, BM19, BM20, BM23, BM34</td></tr><tr><td></td><td></td><td>G30</td><td>Corruption of data</td><td>BM1, BM2, BM3, BM7, BM15, BM19, BM21, BM23, BM24, BM26, BM27, BM28, BM29, BM33, BM42, BM43, BM44, BM45, BM46</td></tr><tr><td></td><td></td><td>G34</td><td>Social engineering</td><td>BM1, BM2, BM3, BM23, BM25, BM26, BM27, BM32, BM33, BM42, BM43, BM45, BM57</td></tr><tr><td></td><td></td><td>G35</td><td>Malware</td><td>BM2, BM5, BM8, BM14, BM17, BM20, BM22, BM23, BM28, BM29, BM30, BM34, BM35, BM36, BM48, BM58, BM59</td></tr><tr><td>GP02 Manual</td><td>A215</td><td>Simulators</td><td>G01</td><td>Loss/alteration of information</td><td>BM1, BM2, BM3, BM4, BM6, BM7, BM8, BM12, BM 14, BM15, BM16, BM19, BM20, BM23, BM24, BM25, BM27, BM28, BM32, BM33, BM34, BM35, BM36, BM42, BM43, BM44, BM45, BM46, BM47</td></tr></table>

<!-- page: 52 -->

<table><tr><td></td><td></td><td>G04</td><td>Unauthorised access to recycled or discarded media</td><td>BM12, BM15, BM23, BM31, BM25, BM32</td></tr><tr><td></td><td></td><td>G06</td><td>Unnoticed information theft</td><td>BM1, BM2, BM3, BM7, BM8, BM12, BM15, BM19, BM23, BM25, BM26, BM27, BM28, BM29, BM33, BM34, BM35, BM42, BM43, BM44, BM45</td></tr><tr><td></td><td></td><td>G07</td><td>Logical compromise of networked devices</td><td>BM1, BM2, BM3, BM5, BM8, BM15, BM17, BM19, BM20, BM23, BM28, BM29, BM30, BM34, BM35, BM36, BM45</td></tr><tr><td></td><td></td><td>G08</td><td>Compromise of updates through malware</td><td>BM1, BM2, BM5, BM14, BM20, BM23, BM27, BM28, BM30, BM31, BM32, BM33, BM34, BM36, BM42, BM45, BM47</td></tr><tr><td></td><td></td><td>G12</td><td>Destruction of devices and media</td><td>BM1, BM3, BM9, BM10, BM11, BM13, BM21, BM23, BM26, BM27, BM33, BM37, BM38, BM39, BM40, BM41, BM48, BM50</td></tr><tr><td></td><td></td><td>G13</td><td>Power supply failure</td><td>BM1, BM21, BM22, BM26, BM27, BM33, BM40, BM48, BM49</td></tr><tr><td></td><td></td><td>G14</td><td>Failure of telecommunication connections</td><td>BM1, BM2, BM16, BM17, BM18, BM22, BM23, BM26, BM27, BM29, BM33, BM48</td></tr><tr><td></td><td></td><td>G17</td><td>Remote espionage, eavesdropping</td><td>BM1, BM8, BM15, BM17, BM19, BM20, BM23, BM25, BM28, BM29,</td></tr><tr><td></td><td></td><td>G18</td><td>Disclosure of information</td><td>BM1, BM2, BM3, BM4, BM7, BM8, BM15, BM23, BM25, BM26, BM27, BM28, BM29, BM31, BM32, BM33, BM42, BM43, BM44, BM45, BM47, BM54, BM55</td></tr><tr><td></td><td></td><td>G21</td><td>Use of data from non-trustworthy sources</td><td>BM5, BM14, BM20, BM23, BM30, BM34, BM36, BM47</td></tr><tr><td></td><td></td><td>G22</td><td>Sabotage by means of hardware/software</td><td>BM1, BM2, BM3, BM5, BM8, BM17, BM18, BM19, BM20, BM23, BM24, BM26, BM27, BM28, BM29, BM30, BM31, BM33, BM34, BM35, BM36, BM45, BM47, BM48</td></tr><tr><td></td><td></td><td>G23</td><td>Failure / malfunction of equipment</td><td>BM6, BM8, BM9, BM10, BM16, BM17, BM18, BM20, BM21, BM23, BM24, BM28, BM29, BM30, BM34, BM36, BM40, BM48, BM49, BM50</td></tr></table>

<!-- page: 53 -->

<table><tr><td rowspan="7"></td><td></td><td></td><td>G26</td><td>Violation of information system maintenance</td><td>BM7, BM18, BM21, BM23, BM24, BM30, BM34, BM46, BM48, BM58</td></tr><tr><td></td><td></td><td>G27</td><td>Non-authorised use of equipment</td><td>BM1, BM2, BM3, BM23, BM26, BM27, BM33, BM45, BM59</td></tr><tr><td></td><td></td><td>G28</td><td>Use of unauthorised software</td><td>BM5, BM7, BM14, BM19, BM20, BM23, BM34, BM36, BM47</td></tr><tr><td></td><td></td><td>G30</td><td>Corruption of data</td><td>BM1, BM2, BM3, BM7, BM8, BM15, BM18, BM19, BM21, BM23, BM24, BM26, BM27, BM28, BM29, BM33, BM42, BM43, BM44, BM46, BM57</td></tr><tr><td></td><td></td><td>G31</td><td>Operator error</td><td>BM17, BM18, BM21, BM48, BM49</td></tr><tr><td></td><td></td><td>G32</td><td>Misuse/falsification of rights</td><td>BM2, BM3, BM4, BM7, BM8, BM17, BM18, BM23, BM24, BM29, BM45</td></tr><tr><td></td><td></td><td>G33</td><td>Refusal of actions</td><td>BM18, BM21, BM30, BM34, BM48, BM49</td></tr><tr><td rowspan="7">GPO2 Herstellung</td><td>A216</td><td>Manufacturing systems</td><td>G01</td><td>Loss/alteration of information</td><td>BM1, BM2, BM3, BM4, BM7, BM8, BM12, BM 14, BM15, BM16, BM18, BM19, BM20, BM21, BM23, BM24, BM25, BM26, BM27, BM28, BM28, BM32, BM33, BM34, BM36, BM40, BM41, BM42, BM43, BM44, BM45, BM46, BM47</td></tr><tr><td></td><td></td><td>G02</td><td>Loss/theft of equipment and/or media</td><td>BM1, BM3, BM4, BM6, BM23, BM25, BM26, BM27, BM31, BM32, BM33, BM42, BM43, BM45, BM46</td></tr><tr><td></td><td></td><td>G05</td><td>Physical access by unauthorised persons</td><td>BM1, BM2, BM3, BM4, BM6, BM22, BM23, BM26, BM27, BM29, BM30; BM31, BM32, BM33, BM42, BM43, BM44, BM45, BM47</td></tr><tr><td></td><td></td><td>G08</td><td>Compromise of updates by malware</td><td>BM20, BM23, BM28, BM30, BM34, BM36</td></tr><tr><td></td><td></td><td>G09</td><td>Exploitation of application system vulnerabilities</td><td>BM5, BM8, BM17, BM18, BM20, BM23, BM24, BM28, BM29, BM30, BM34, BM35, BM36, BM46, BM48, BM57, BM58, BM59</td></tr><tr><td></td><td></td><td>G10</td><td>Theft of login information</td><td>BM1, BM2, BM18, BM23, BM26, BM27, BM33, BM42, BM43, BM44, BM45, BM46</td></tr><tr><td></td><td></td><td>G11</td><td>Damage due to environmental influences</td><td>BM1 BM9, BM10, BM11, BM12, BM13, BM15, BM31, BM37, BM38, BM39</td></tr></table>

<!-- page: 54 -->

<table><tr><td></td><td></td><td>G13</td><td>Power supply failure</td><td>BM9, BM10, BM12, BM15, BM21, BM22, BM33, BM40, BM48, BM49</td></tr><tr><td></td><td></td><td>G14</td><td>Failure of telecommunication connections</td><td>BM16, BM17, BM18, BM22, BM48</td></tr><tr><td></td><td></td><td>G17</td><td>Remote espionage, eavesdropping</td><td>BM1, BM2, BM3, BM5, BM7, BM8, BM15, BM17, BM19, BM20, BM22, BM23, BM28, BM29, BM30, BM34, BM35, BM36, BM48, BM54, BM58</td></tr><tr><td></td><td></td><td>G18</td><td>Disclosure of information</td><td>BM1, BM2, BM3, BM4, BM15, BM19, BM21, BM22, BM23, BM25, BM26, BM27, BM29, BM30, BM31, BM32, BM33, BM34, BM42, BM43, BM44, BM45, BM46, BM47, BM54</td></tr><tr><td></td><td></td><td>G19</td><td>Theft/manipulation of media or documents</td><td>BM1, BM2, BM3, BM4, BM7, BM15, BM19, BM23, BM25, BM26, BM27, BM28, BM29, BM31, BM32, BM33, BM42, BM43, BM44, BM45</td></tr><tr><td></td><td></td><td>G20</td><td>Theft of equipment</td><td>BM1, BM2, BM3, BM6, BM12, BM15, BM26, BM27, BM31, BM32, BM33</td></tr><tr><td></td><td></td><td>G21</td><td>Use of data from non-trustworthy sources</td><td>BM5, BM7, BM14, BM19, BM20, BM21, BM22, BM23, BM28, BM29, BM30, BM34, BM36</td></tr><tr><td></td><td></td><td>G22</td><td>Sabotage by means of hardware/software</td><td>BM1, BM2, BM3, BM5, BM8, BM14, BM16, BM17, BM18, BM19, BM20, BM21, BM22, BM23, BM24, BM26, BM27, BM28, BM29, BM30, BM31, BM32, BM33, BM34, BM35, BM36, BM43, BM45, BM46, BM47, BM48, BM58, BM59</td></tr><tr><td></td><td></td><td>G23</td><td>Failure/malfunction of equipment</td><td>BM5, BM7, BM8, BM10, BM17, BM18, BM19, BM20, BM21, BM23, BM24, BM29</td></tr><tr><td></td><td></td><td>G26</td><td>Breach of information system maintenance</td><td>BM2, BM7, BM15, BM17, BM18, BM21, BM23, BM24, BM30, BM34, BM46, BM48, BM58</td></tr><tr><td></td><td></td><td>G27</td><td>Non-authorised use of equipment</td><td>BM1, BM2, BM3, BM4, BM7, BM8, BM19, BM20, BM23, BM26, BM27, BM28, BM29, BM30, BM33</td></tr><tr><td></td><td></td><td>G28</td><td>Use of unauthorised software</td><td>BM1, BM2, BM5, BM7, BM14, BM19, BM20, BM23, BM34, BM36</td></tr></table>

<!-- page: 55 -->

<table><tr><td rowspan="5"></td><td></td><td></td><td>G30</td><td>Corruption of data</td><td>BM1, BM2, BM3, BM7, BM14, BM15, BM17, BM19, BM20, BM21, BM22, BM23, BM24, BM26, BM27, BM28, BM29, BM33, BM36, BM42, BM43, BM44, BM45, BM46</td></tr><tr><td></td><td></td><td>G31</td><td>Operating errors</td><td>BM2, BM17, BM18, BM20, BM21, BM43, BM48, BM49</td></tr><tr><td></td><td></td><td>G32</td><td>Misuse/falsification of rights</td><td>BM2, BM7, BM8, BM17, BM18, BM19, BM23, BM24, BM33, BM45</td></tr><tr><td></td><td></td><td>G33</td><td>Refusal of actions</td><td>BM21, BM23</td></tr><tr><td></td><td></td><td>G36</td><td>Malware</td><td>BM1, BM2, BM10, BM11, BM21, BM22, BM23, BM26, BM27, BM31, BM32, BM33, BM37, BM38, BM39, BM48, BM49</td></tr><tr><td rowspan="8">GP10 Conception and design: GP03 Test GP05 Commissioning</td><td>A217</td><td>Check-out-system</td><td>G01</td><td>Loss/alteration of information</td><td>BM1, BM2, BM3, BM4, BM7, BM8, BM12, BM14, BM15, BM16, BM18, BM19, BM20, BM21, BM23, BM24, BM25, BM26, BM27, BM28, BM32, BM33, BM34, BM36, BM40, BM42, BM43, BM44, BM45, BM46, BM47</td></tr><tr><td></td><td></td><td>G04</td><td>Unauthorised access to recycled or disposed media</td><td>BM12, BM15, BM23, BM25, BM31, BM32, BM46</td></tr><tr><td></td><td></td><td>G05</td><td>Physical access by unauthorised persons</td><td>BM1, BM2, BM3, BM4, BM22, BM23, BM26, BM27, BM31, BM32, BM33, BM42, BM43, BM45, BM47</td></tr><tr><td></td><td></td><td>G11</td><td>Damage due to environmental influences</td><td>BM1, BM2, BM3, BM4, BM5, BM7, BM8, BM11, BM12, BM13, BM14, BM15, BM16, BM18, BM19, BM20, BM23, BM30, BM34, BM36, BM37, BM38, BM39, BM45, BM46, BM57</td></tr><tr><td></td><td></td><td>G12</td><td>Destruction of equipment and media</td><td>BM1, BM3, BM6, BM9, BM10, BM13, BM21, BM22, BM23, BM26, BM27, BM30, BM31, BM32, BM33, BM40, BM41, BM42, BM43, BM48</td></tr><tr><td></td><td></td><td>G13</td><td>Power supply failure</td><td>BM1, BM21, BM22, BM33, BM40, BM48, BM49</td></tr><tr><td></td><td></td><td>G14</td><td>Failure of telecommunications connections</td><td>BM8, BM16, BM17, BM18, BM20, BM22, BM48</td></tr><tr><td></td><td></td><td>G17</td><td>Remote espionage, eavesdropping</td><td>BM1, BM2, BM3, BM5, BM7, BM8, BM15, BM17, BM19, BM20, BM23, BM28, BM29, BM30, BM34, BM35, BM36, BM54, BM55, BM58</td></tr></table>

<!-- page: 56 -->

<table><tr><td></td><td></td><td>G18</td><td>Disclosure of information</td><td>BM1, BM4, BM7, BM8, BM15, BM18, BM23, BM25, BM26, BM27, BM28, BM29, BM33, BM42, BM43, BM44, BM46</td></tr><tr><td></td><td></td><td>G19</td><td>Theft/manipulation of media or documents</td><td>BM1, BM2, BM3, BM4, BM7, BM15, BM19, BM23, BM25, BM26, BM27, BM28, BM29, BM31, BM32, BM33, BM42, BM43, BM44, BM45</td></tr><tr><td></td><td></td><td>G20</td><td>Theft of equipment</td><td>BM1, BM2, BM3, BM4, BM26, BM27, BM31, BM32, BM33</td></tr><tr><td></td><td></td><td>G21</td><td>Use of data from untrusted sources</td><td>BM5, BM14, BM20, BM23, BM28, BM29, BM30, BM34, BM35, BM36</td></tr><tr><td></td><td></td><td>G22</td><td>Sabotage by means of hardware/software</td><td>BM1, BM2, BM3, BM5, BM7, BM8, BM15, BM16, BM17, BM18, BM19, BM20, BM22, BM23, BM26, BM27, BM28, BM29, BM30, BM31, BM32, BM33, BM34, BM36, BM45, BM47, BM48</td></tr><tr><td></td><td></td><td>G23</td><td>Failure/malfunction of equipment</td><td>BM6, BM7, BM8, BM10, BM16, BM17, BM18, BM19, BM20, BM21, BM22, BM23, BM24, BM28, BM28, BM30, BM35, BM36, BM40, BM48, BM49, BM50</td></tr><tr><td></td><td></td><td>G25</td><td>Malfunction of software</td><td>BM5, BM7, BM17, BM18, BM19, BM20, BM21, BM30, BM48, BM49, BM59</td></tr><tr><td></td><td></td><td>G26</td><td>Violation of information system maintenance</td><td>BM7, BM18, BM21, BM23, BM24, BM30, BM34, BM46, BM48, BM58</td></tr><tr><td></td><td></td><td>G27</td><td>Non-authorised use of equipment</td><td>BM1, BM2, BM3, BM19, BM23, BM26, BM27, BM33, BM45, BM59</td></tr><tr><td></td><td></td><td>G28</td><td>Use of unauthorised software</td><td>BM5, BM7, BM14, BM19, BM20, BM23, BM34</td></tr><tr><td></td><td></td><td>G30</td><td>Corruption of data</td><td>BM1, BM2, BM3, BM7, BM15, BM19, BM21, BM23, BM24, BM26, BM27, BM28, BM29, BM33, BM42, BM43, BM44, BM45, BM46</td></tr><tr><td></td><td></td><td>G31</td><td>Operator error</td><td>BM17, BM18, BM48, BM49</td></tr><tr><td></td><td></td><td>G32</td><td>Misuse / falsification of rights</td><td>BM2, BM3, BM7, BM8, BM23, BM26, BM27, BM33, BM45</td></tr><tr><td></td><td></td><td>G33</td><td>Refusal to take action</td><td>BM21, BM23</td></tr></table>

<!-- page: 57 -->

<table><tr><td rowspan="3"></td><td></td><td></td><td>G37</td><td>Destruction/damage of the satellite</td><td>BM1, BM2, BM9, BM10, BM11, BM13, BM17, BM18, BM19, BM21, BM22, BM23, BM26, BM27, BM28, BM29, BM31, BM32, BM33, BM37, BM38, BM39, BM40, BM48, BM49</td></tr><tr><td></td><td></td><td>G38</td><td>Failure of air conditioning or water supply</td><td>BM11, BM16, BM17, BM21, BM22, BM37, BM39, BM40, BM48, BM49</td></tr><tr><td></td><td></td><td>G39</td><td>Interception of compromising interference signals</td><td>BM1, BM47, BM52, BM53, BM54, BM55</td></tr><tr><td rowspan="9">GPO Manufacturing, GPO Testing, GP04 Transport, GPO Commissioning</td><td>A218</td><td>EGSE</td><td>G01</td><td>Loss/alteration of information</td><td>BM1, BM2, BM3, BM7, BM8, BM12, BM14, BM15, BM19, BM20, BM23, BM24, BM25, BM26, BM27, BM31, BM32, BM33, BM34, BM35, BM36, BM42, BM43, BM44, BM45, BM46, BM47, BM54</td></tr><tr><td></td><td></td><td>G04</td><td>Unauthorised access to recycled or discarded media</td><td>BM12, BM15, BM23, BM31, BM32</td></tr><tr><td></td><td></td><td>G05</td><td>Physical access by unauthorised persons</td><td>BM1, BM2, BM3, BM4, BM25, BM26, BM27, BM31, BM32, BM33, BM42, BM43, BM45, BM47</td></tr><tr><td></td><td></td><td>G11</td><td>Damage due to environmental influences</td><td>BM9, BM10, BM11, BM12, BM13, BM15, BM16, BM18, BM22, BM37, BM38, BM39, BM41, BM48, BM49,</td></tr><tr><td></td><td></td><td>G12</td><td>Destruction of equipment and media</td><td>BM1, BM3, BM9, BM10, BM11, BM13, BM21, BM26, BM27, BM33, BM37, BM38, BM39, BM40, BM41, BM42, BM48,</td></tr><tr><td></td><td></td><td>G13</td><td>Power supply failure</td><td>BM22, BM40, BM48</td></tr><tr><td></td><td></td><td>G14</td><td>Failure of telecommunications connections</td><td>BM16, BM22, BM48, BM55</td></tr><tr><td></td><td></td><td>G17</td><td>Remote espionage, eavesdropping</td><td>BM8, BM15, BM17, BM19, BM20, BM23, BM28, BM29, BM30, BM34, BM36, BM54, BM57, BM58</td></tr><tr><td></td><td></td><td>G18</td><td>Disclosure of information</td><td>BM1, BM2, BM3, BM4, BM15, BM19, BM23, BM25, BM26, BM27, BM28, BM29, BM30, BM31, BM32, BM33, BM34, BM42, BM43, BM44, BM45, BM46, BM54</td></tr></table>

<!-- page: 58 -->

<table><tr><td></td><td></td><td>G19</td><td>Theft/manipulation of media or documents</td><td>BM1, BM3, BM4, BM12, BM15, BM23, BM25, BM26, BM27, BM28, BM29, BM31, BM32, BM33, BM42, BM43, BM44</td></tr><tr><td></td><td></td><td>G20</td><td>Theft of equipment</td><td>BM1, BM3, BM6, BM16, BM23, BM26, BM27, BM33, BM46</td></tr><tr><td></td><td></td><td>G21</td><td>Use of data from untrusted sources</td><td>BM5, BM8, BM14, BM20, BM23, BM30, BM31, BM32, BM34, BM35, BM36, BM44, BM46, BM47, BM54, BM56,</td></tr><tr><td></td><td></td><td>G22</td><td>Sabotage by means of hardware/software</td><td>BM1, BM2, BM3, BM5, BM8, BM14, BM17, BM18, BM19, BM20, BM23, BM24, BM26, BM27, BM28, BM29, BM30, BM31, BM32, BM33, BM34, BM35, BM36, BM45, BM46, BM47, BM48, BM57, BM58, BM59</td></tr><tr><td></td><td></td><td>G23</td><td>Failure/malfunction of equipment</td><td>BM10, BM11, BM13, BM16, BM17, BM18, BM20, BM21, BM23, BM24, BM29, BM30, BM37, BM38, BM39, BM41, BM48, BM49</td></tr><tr><td></td><td></td><td>G25</td><td>Malfunction of software</td><td>BM2, BM5, BM7, BM8, BM14, BM18, BM20, BM23, BM24, BM30, BM34, BM36, BM48,</td></tr><tr><td></td><td></td><td>G26</td><td>Violation of information system maintenance</td><td>BM7, BM18, BM20, BM23, BM24, BM30, BM34, BM35, BM46, BM48</td></tr><tr><td></td><td></td><td>G27</td><td>Non-authorised use of equipment</td><td>BM1, BM2, BM3, BM8, BM17, BM19, BM23, BM26, BM27, BM28, BM29, BM31, BM32, BM33, BM45, BM47,</td></tr><tr><td></td><td></td><td>G28</td><td>Use of unauthorised software</td><td>BM5, BM8, BM14, BM20, BM23, BM59</td></tr><tr><td></td><td></td><td>G30</td><td>Corruption of data</td><td>BM1, BM2, BM3, BM7, BM8, BM15, BM18, BM19, BM21, BM24, BM26, BM27, BM33, BM42, BM43, BM44, BM46, BM47, BM54</td></tr><tr><td></td><td></td><td>G31</td><td>Operator error</td><td>BM2, BM17, BM18, BM21, BM48, BM49</td></tr><tr><td></td><td></td><td>G32</td><td>Misuse/falsification of rights</td><td>BM2, BM3, BM7, BM8, BM17, BM19, BM23, BM24, BM28, BM29, BM35, BM45</td></tr><tr><td></td><td></td><td>G33</td><td>Refusal of actions</td><td>BM8, BM17, BM21, BM23, BM30, BM34, BM35, BM48,</td></tr><tr><td></td><td></td><td>G36</td><td>Faking environmental events/alarms</td><td>BM1, BM17, BM21, BM23, BM26, BM27, BM33, BM37, BM48,</td></tr></table>

<!-- page: 59 -->

<table><tr><td rowspan="4"></td><td></td><td></td><td>G38</td><td>Destruction/damage of the satellite</td><td>BM11, BM16, BM17, BM21, BM22, BM37, BM39, BM48</td></tr><tr><td></td><td></td><td>G39</td><td>Failure of air conditioning or water supply</td><td>BM1, BM52, BM54, BM55,</td></tr><tr><td></td><td></td><td>G42</td><td>Change of parameters</td><td>BM1, BM2, BM3, BM7, BM8, BM15, BM17, BM18, BM19, BM23, BM24, BM29, BM32, BM33, BM35, BM42, BM45, BM48,</td></tr><tr><td></td><td></td><td>G43</td><td>Discharging the batteries</td><td>BM1, BM11, BM12, BM15, BM17, BM18, BM21, BM22, BM24, BM26, BM27, BM31, BM32, BM33, BM37, BM39, BM40, BM48, BM49</td></tr><tr><td rowspan="7">GP02 Manufacturing, GP03 Testing, GP04 Transport, GP05 Commissioning</td><td>A219</td><td>MGSE</td><td>G05</td><td>Physical access by unauthorised persons</td><td>BM1, BM2, BM3, BM4, BM7, BM8, BM23, BM25, BM26, BM27, BM31, BM32, BM33, BM42, BM43, BM45, BM47</td></tr><tr><td></td><td></td><td>G07</td><td>Logical compromise of networked devices</td><td>BM1, BM2, BM3, BM5, BM8, BM15, BM17, BM19, BM20, BM23, BM26, BM27, BM28, BM29, BM30, BM34, BM35, BM36, BM45, BM47, BM58</td></tr><tr><td></td><td></td><td>G11</td><td>Damage due to environmental influences</td><td>BM9, BM10, BM11, BM12, BM13, BM15, BM16, BM22, BM37, BM38, BM39, BM41, BM48,</td></tr><tr><td></td><td></td><td>G12</td><td>Destruction of devices and media</td><td>BM1, BM3, BM9, BM10, BM11, BM13, BM21, BM26, BM27, BM31, BM32, BM33, BM37, BM38, BM39, BM40, BM41, BM42, BM48,</td></tr><tr><td></td><td></td><td>G13</td><td>Power supply failure</td><td>BM12, BM15, BM21, BM22, BM33, BM40, BM48, BM49</td></tr><tr><td></td><td></td><td>G18</td><td>Disclosure of information</td><td>BM1, BM2, BM3, BM4, BM15, BM19, BM23, BM25, BM26, BM27, BM28, BM29, BM31, BM32, BM33, BM34, BM42, BM43, BM44, BM45, BM46, BM47, BM54, BM55</td></tr><tr><td></td><td></td><td>G20</td><td>Theft/manipulation of media or documents</td><td>BM1, BM3, BM6, BM16, BM23, BM25, BM26, BM27, BM31, BM32, BM33, BM42, BM46</td></tr><tr><td></td><td></td><td>G22</td><td>Sabotage by means of hardware/software</td><td>BM1, BM2, BM3, BM5, BM8, BM14, BM17, BM18, BM19, BM20, BM23, BM24, BM26, BM27, BM28, BM29, BM30, BM31, BM32, BM33, BM34, BM35, BM36, BM40, BM42, BM45, BM47, BM48, BM57, BM58, BM59</td></tr></table>

<!-- page: 60 -->

<table><tr><td rowspan="7"></td><td></td><td></td><td>G23</td><td>Failure/malfunction of equipment</td><td>BM6, BM10, BM11, BM13, BM16, BM17, BM18, BM20, BM21, BM22, BM23, BM24, BM28, BM29, BM30, BM34, BM37, BM38, BM39, BM40, BM41, BM48, BM49,</td></tr><tr><td></td><td></td><td>G25</td><td>Malfunction of software</td><td>BM2, BM5, BM7, BM8, BM12, BM18, BM20, BM24, BM30, BM34, BM36, BM48,</td></tr><tr><td></td><td></td><td>G27</td><td>Violation of information system maintenance</td><td>BM1, BM2, BM3, BM8, BM17, BM18, BM19, BM23, BM24, BM26, BM27, BM31, BM33, BM45, BM47,</td></tr><tr><td></td><td></td><td>G29</td><td>External control of microcontrollers</td><td>BM1, BM2, BM8, BM17, BM18, BM19, BM22, BM23, BM26, BM27, BM33, BM45, BM47, BM48, BM49, BM58</td></tr><tr><td></td><td></td><td>G30</td><td>Corruption of data</td><td>BM1, BM2, BM3, BM7, BM8, BM15, BM18, BM19, BM21, BM23, BM24, BM26, BM27, BM28, BM29, BM33, BM42, BM43, BM44, BM46, BM47,</td></tr><tr><td></td><td></td><td>G31</td><td>Operating errors</td><td>BM2, BM17, BM18, BM21, BM48, BM49</td></tr><tr><td></td><td></td><td>G33</td><td>Refusal of actions</td><td>BM2, BM8, BM17, BM18, BM21, BM22, BM23, BM30, BM34, BM35, BM48, BM49, BM58</td></tr><tr><td rowspan="7">GP03 Test</td><td>A220</td><td>Applications/t ools of the test centre</td><td>G04</td><td>Unauthorised access to recycled or disposed media</td><td>BM12, BM23, BM25, BM31, BM32</td></tr><tr><td></td><td></td><td>G05</td><td>Physical access by unauthorised persons</td><td>BM1, BM2, BM3, BM4, BM7, BM8, BM25, BM26, BM27, BM28, BM31, BM32, BM33, BM42, BM43, BM47</td></tr><tr><td></td><td></td><td>G11</td><td>Damage due to environmental influences</td><td>BM9, BM10, BM11, BM12, BM13, BM16, BM37, BM38, BM39, BM40, BM41, BM42, BM48</td></tr><tr><td></td><td></td><td>G12</td><td>Destruction of equipment and media</td><td>BM1, BM3, BM6, BM9, BM10, BM11, BM13, BM31, BM32, BM37, BM38, BM39, BM40, BM41, BM42, BM48, BM49</td></tr><tr><td></td><td></td><td>G13</td><td>Power supply failure</td><td>BM22, BM40, BM48</td></tr><tr><td></td><td></td><td>G14</td><td>Failure of telecommunications connections</td><td>BM16, BM22, BM48</td></tr><tr><td></td><td></td><td>G17</td><td>Remote spying, eavesdropping</td><td>BM8, BM15, BM17, BM19, BM20, BM23, BM28, BM29, BM30, BM34, BM45, BM48, BM54, BM57, BM58, BM59</td></tr></table>

<!-- page: 61 -->

<table><tr><td></td><td></td><td>G18</td><td>Disclosure of information</td><td>BM1, BM2, BM3, BM4, BM7, BM8, BM15, BM18, BM19, BM20, BM23, BM25, BM26, BM27, BM28, BM29, BM30, BM31, BM32, BM33, BM34, BM42, BM43, BM44, BM46, BM54, BM57</td></tr><tr><td></td><td></td><td>G19</td><td>Theft/manipulation of media or documents</td><td>BM1, BM2, BM3, BM4, BM12, BM14, BM15, BM23, BM25, BM26, BM27, BM28, BM29, BM31, BM32, BM33, BM42, BM43, BM44</td></tr><tr><td></td><td></td><td>G20</td><td>Theft of equipment</td><td>BM1, BM2, BM3, BM6, BM16, BM23, BM26, BM27, BM33, BM46</td></tr><tr><td></td><td></td><td>G21</td><td>Use of data from untrusted sources</td><td>BM5, BM2, BM8, BM14, BM20, BM23, BM30, BM34, BM35, BM36</td></tr><tr><td></td><td></td><td>G22</td><td>Sabotage by means of hardware/software</td><td>BM1, BM2, BM3, BM5, BM8, BM14, BM17, BM18, BM19, BM20, BM24, BM26, BM27, BM28, BM29, BM30, BM31, BM33, BM34, BM35, BM36, BM40, BM45, BM47, BM48, BM57, BM58, BM59</td></tr><tr><td></td><td></td><td>G23</td><td>Equipment failure/malfunction</td><td>BM6, BM10, BM11, BM13, BM15, BM16, BM17, BM18, BM20, BM21, BM23, BM24, BM29, BM31, BM37, BM38, BM39, BM40, BM41, BM48, BM49</td></tr><tr><td></td><td></td><td>G27</td><td>Unauthorised use of equipment</td><td>BM1, BM2, BM3, BM4, BM6, BM8, BM19, BM26, BM27, BM28, BM29, BM31, BM33, BM47, BM48</td></tr><tr><td></td><td></td><td>G28</td><td>Use of unauthorised software</td><td>BM2, BM5, BM8, BM14, BM18, BM19, BM20, BM23, BM24, BM29, BM34, BM59</td></tr><tr><td></td><td></td><td>G29</td><td>External control of microcontrollers</td><td>BM1, BM2, BM8, BM17, BM19, BM23, BM26, BM27, BM33, BM45, BM47, BM48, BM49</td></tr><tr><td></td><td></td><td>G30</td><td>Corruption of data</td><td>BM1, BM2, BM3, BM7, BM8, BM18, BM19, BM24, BM26, BM27, BM32, BM33, BM42, BM43, BM44, BM46, BM47</td></tr><tr><td></td><td></td><td>G31</td><td>Operating errors</td><td>BM2, BM17, BM40, BM21, BM48, BM49, BM50</td></tr><tr><td></td><td></td><td>G32</td><td>Misuse/Falsification of rights</td><td>BM2, BM3, BM7, BM8, BM17, BM18, BM19, BM20, BM23, BM24, BM28, BM29, BM35, BM45, BM59</td></tr><tr><td></td><td></td><td>G33</td><td>Refusal of actions</td><td>BM8, BM17, BM18, BM21, BM23, BM30, BM48, BM49, BM58</td></tr><tr><td></td><td></td><td>G36</td><td>Faking environmental events/alarms</td><td>BM1, BM2, BM8, BM21, BM23, BM26, BM27, BM33, BM48, BM59</td></tr></table>

<!-- page: 62 -->

<table><tr><td rowspan="3"></td><td></td><td></td><td>G38</td><td>Failure of air conditioning or water supply</td><td>BM11, BM16, BM17, BM21, BM22, BM37, BM40, BM48, BM49</td></tr><tr><td></td><td></td><td>G39</td><td>Interception of compromising interference signals</td><td>BM1, BM26, BM27, BM33, BM53, BM54</td></tr><tr><td></td><td></td><td>G42</td><td>Modification of parameters</td><td>BM2, BM3, BM7, BM8, BM14, BM17, BM18, BM19, BM23, BM24, BM29, BM47, BM48</td></tr><tr><td rowspan="10">GP04 Transports</td><td>A221</td><td>Transport container</td><td>G05</td><td>Physical access by unauthorised persons</td><td>BM1, BM2, BM3, BM17, BM19, BM21, BM22, BM23, BM26, BM27, BM31, BM32, BM33, BM35, BM37, BM40, BM45, BM47, BM48, BM49</td></tr><tr><td></td><td></td><td>G11</td><td>Damage due to environmental influences</td><td>BM9, BM10, BM11, BM17, BM21, BM22, BM23, BM31, BM37, BM38, BM39, BM40, BM48, BM58</td></tr><tr><td></td><td></td><td>G12</td><td>Destruction of equipment and media</td><td>BM1, BM9, BM10, BM11, BM12, BM17, BM21, BM22, BM23, BM26, BM27, BM31, BM32, BM33, BM37, BM38, BM39, BM40, BM47, BM48, BM49,</td></tr><tr><td></td><td></td><td>G13</td><td>Power supply failure</td><td>BM1, BM9, BM10, BM16, BM17, BM21, BM22, BM23, BM26, BM27, BM31, BM33, BM40, BM48, BM49</td></tr><tr><td></td><td></td><td>G18</td><td>Disclosure of information</td><td>BM1, BM2, BM17, BM22, BM23, BM26, BM27, BM31, BM32, BM33</td></tr><tr><td></td><td></td><td>G19</td><td>Theft/manipulation of media or documents</td><td>BM1, BM3, BM4, BM17, BM19, BM22, BM23, BM24, BM26, BM27, BM29, BM31, BM32, BM33, BM42, BM43, BM46, BM45, BM47</td></tr><tr><td></td><td></td><td>G20</td><td>Theft of equipment</td><td>BM1, BM17, BM21, BM22, BM23, BM26, BM27, BM31, BM32, BM33</td></tr><tr><td></td><td></td><td>G22</td><td>Sabotage by means of hardware/software</td><td>BM1, BM10, BM11, BM12, BM16, BM17, BM21, BM22, BM23, BM31, BM32, BM33, BM37, BM38, BM40, BM42, BM47, BM48, BM49</td></tr><tr><td></td><td></td><td>G23</td><td>Failure/malfunction of equipment</td><td>BM9, BM10, BM11, BM12, BM16, BM17, BM19, BM21, BM22, BM23, BM24, BM31, BM32, BM37, BM38, BM39, BM40, BM48, BM49</td></tr><tr><td></td><td></td><td>G27</td><td>Non-authorised use of equipment</td><td>BM1, BM17, BM21, BM22, BM23, BM26, BM27, BM31, BM32, BM47</td></tr></table>

<!-- page: 63 -->

<table><tr><td rowspan="8"></td><td></td><td></td><td>G30</td><td>Corruption of data</td><td>BM1, BM12, BM21, BM22, BM23, BM26, BM27, BM31, BM32, BM33, BM37, BM38, BM39, BM47, BM48, BM49, BM55</td></tr><tr><td></td><td></td><td>G32</td><td>Misuse/falsification of rights</td><td>BM1, BM2, BM6, BM21, BM23, BM26, BM27, BM31, BM32, BM33, BM42, BM45, BM48, BM50</td></tr><tr><td></td><td></td><td>G36</td><td>Faking environmental events/alarms</td><td>BM1, BM2, BM17, BM18, BM19, BM21, BM22, BM23, BM26, BM27, BM33, BM45, BM47, BM48, BM49</td></tr><tr><td></td><td></td><td>G38</td><td>Failure of air conditioning or water supply</td><td>BM1, BM16, BM17, BM18, BM19, BM21, BM22, BM23, BM26, BM27, BM31, BM32, BM33, BM40, BM45, BM47, BM48, BM49, BM56</td></tr><tr><td></td><td></td><td>G43</td><td>Discharge of batteries</td><td>BM1, BM16, BM17, BM18, BM19, BM21, BM22, BM23, BM26, BM27, BM31</td></tr><tr><td></td><td></td><td>G44</td><td>Failure of monitoring systems</td><td>BM1, BM2, BM5, BM7, BM10, BM11, BM15, BM16, BM19, BM21, BM26, BM27, BM30, BM33, BM34, BM40, BM47, BM48, BM49</td></tr><tr><td></td><td></td><td>G45</td><td>Damage/destruction due to loading errors</td><td>BM1, BM21, BM22, BM23, BM27, BM31, BM32, BM33, BM48, BM49, BM50</td></tr><tr><td></td><td></td><td>G46</td><td>Damage/delay during transport</td><td>BM1, BM6, BM9, BM12, BM16, BM17, BM21, BM22, BM23, BM26, BM27, BM31, BM32, BM33, BM46, BM47, BM48, BM49, BM50</td></tr><tr><td rowspan="4">GPO2 Manufacturing, GPO3 Testing, GPO4 Transport, GPO5 Commissioning, GPO6 Operation, GPO7 Decommissioning</td><td>A301</td><td>Sat ASW Platform</td><td>G01</td><td>Loss/alteration of information</td><td>BM1, BM2, BM5, BM12, BM14, BM15, BM20, BM23, BM24, BM25, BM30, BM36, BM42, BM43, BM46, BM48, BM52, BM53, BM55, BM56, BM59</td></tr><tr><td></td><td></td><td>G04</td><td>Unauthorised access to recycled or discarded media</td><td>BM1, BM2, BM3, BM5, BM7, BM12, BM15, BM23, BM25, BM32, BM33</td></tr><tr><td></td><td></td><td>G05</td><td>Physical access by unauthorised persons</td><td>BM1, BM2, BM3, BM4, BM6, BM8, BM15, BM18, BM20, BM21, BM23, BM25, BM26, BM27, BM29, BM33, BM42, BM43, BM45, BM47</td></tr><tr><td></td><td></td><td>G11</td><td>Damage due to environmental influences</td><td>BM9, BM10, BM11, BM12, BM13, BM15, BM16, BM21, BM23, BM27, BM33, BM37, BM38, BM39, BM40, BM41, BM48, BM49</td></tr></table>

<!-- page: 64 -->

<table><tr><td rowspan="12"></td><td></td><td></td><td>G12</td><td>Destruction of equipment and media</td><td>BM1, BM3, BM6, BM9, BM10, BM11, BM13, BM21, BM23, BM26, BM27, BM31, BM32, BM33, BM37, BM38, BM39, BM40, BM41, BM48, BM49, BM57, BM58, BM59</td></tr><tr><td></td><td></td><td>G13</td><td>Power supply failure</td><td>BM1, BM9, BM10, BM17, BM21, BM22, BM23, BM26, BM27</td></tr><tr><td></td><td></td><td>G14</td><td>Failure of telecommunications connections</td><td>BM16, BM17, BM22, BM48, BM55</td></tr><tr><td></td><td>Only GP06</td><td>G15</td><td>System failure</td><td>BM13, BM16, BM17</td></tr><tr><td></td><td></td><td>G16</td><td>Damage due to electromagnetic/ thermal radiation/pulses</td><td>BM13, BM14</td></tr><tr><td></td><td></td><td>G17</td><td>Remote espionage, eavesdropping</td><td>BM1, BM2, BM4, BM5, BM7, BM8, BM14, BM15, BM16, BM17, BM18, BM19, BM20, BM21, BM22, BM23, BM24, BM25, BM26, BM27, BM28, BM29, BM33, BM34, BM35, BM36, BM42, BM43, BM44, BM46, BM48, BM49, BM52, BM55, BM56, BM58</td></tr><tr><td></td><td></td><td>G18</td><td>Disclosure of information</td><td>BM1, BM2, BM3, BM4, BM15, BM19, BM23, BM25, BM26, BM27, BM28, BM29, BM32, BM42, BM43, BM44, BM54</td></tr><tr><td></td><td></td><td>G19</td><td>Theft/manipulation of media or documents</td><td>BM1, BM2, BM3, BM4, BM12, BM14, BM15, BM23, BM24, BM25, BM27, BM28, BM29, BM31, BM32, BM33, BM43, BM44</td></tr><tr><td></td><td></td><td>G20</td><td>Theft of equipment</td><td>BM1, BM3, BM6, BM17, BM23, BM26, BM31, BM32, BM33, BM46</td></tr><tr><td></td><td></td><td>G21</td><td>Use of data from untrusted sources</td><td>BM5, BM14, BM20, BM23, BM30, BM31, BM32, BM34, BM36, BM44, BM47, BM54, BM56</td></tr><tr><td></td><td></td><td>G22</td><td>Sabotage by means of hardware/software</td><td>BM1, BM2, BM3, BM5, BM8, BM14, BM17, BM18, BM19, BM20, BM23, BM26, BM27, BM28, BM29, BM30, BM31, BM32, BM33, BM35, BM36, BM45, BM47, BM48, BM57, BM58, BM59</td></tr><tr><td></td><td></td><td>G23</td><td>Failure/malfunction of equipment</td><td>BM7, BM10, BM11, BM13, BM16, BM17, BM18, BM21, BM23, BM24, BM29, BM30, BM37, BM38, BM39, BM41, BM48, BM49</td></tr></table>

<!-- page: 65 -->

<table><tr><td rowspan="7"></td><td></td><td></td><td>G25</td><td>Malfunction of software</td><td>BM2, BM5, BM14, BM18, BM20, BM23, BM24, BM30, BM34, BM36, BM48</td></tr><tr><td></td><td></td><td>G26</td><td>Violation of information system maintenance</td><td>BM7, BM18, BM20, BM23, BM24, BM30, BM34, BM35, BM46, BM48</td></tr><tr><td></td><td></td><td>G27</td><td>Non-authorised use of equipment</td><td>BM1, BM2, BM3, BM17, BM19, BM23, BM26, BM27, BM31, BM32, BM33, BM45, BM47</td></tr><tr><td></td><td></td><td>G28</td><td>Use of unauthorised software</td><td>BM5, BM8, BM14, BM20, BM23, BM59</td></tr><tr><td></td><td></td><td>G31</td><td>Operator error</td><td>BM2, BM17, BM21, BM48, BM49</td></tr><tr><td></td><td></td><td>G32</td><td>Misuse/falsification of rights</td><td>BM2, BM3, BM7, BM8, BM17, BM19, BM23, BM24, BM28, BM29, BM35, BM45</td></tr><tr><td></td><td></td><td>G33</td><td>Refusal of actions</td><td>BM8, BM17, BM21, BM23, BM30, BM34, BM35, BM48</td></tr><tr><td rowspan="5">GP02 Manufacturing, GP03 Testing, GP04 Transport, GP05 Commissioning, GP06 Operation, GP07 Decommissioning</td><td>A303</td><td>SAT Control Unit/ Controller</td><td>G04</td><td>Unauthorised access to recycled or disposed media</td><td>BM1, BM15, BM23, BM25, BM26, BM27, BM31, BM32, BM33, BM43, BM44, BM46</td></tr><tr><td></td><td></td><td>G05</td><td>Physical access by unauthorised persons</td><td>BM1, BM2, BM3, BM15, BM23, BM25, BM26, BM27, BM31, BM32, BM33, BM42, BM43, BM47</td></tr><tr><td></td><td></td><td>G11</td><td>Damage due to environmental influences</td><td>BM9, BM10, BM11, BM13, BM21, BM22, BM23, BM31, BM37, BM38, BM39, BM40, BM41, BM42, BM48, BM53, BM55</td></tr><tr><td></td><td></td><td>G12</td><td>Destruction of equipment and media</td><td>BM1, BM2, BM3, BM6, BM9, BM10, BM11, BM17, BM20, BM21, BM22, BM23, BM24, BM25, BM26, BM27, BM28, BM29, BM30, BM31, BM32, BM33, BM34, BM35, BM36, BM37, BM38, BM39, BM40, BM41, BM48, BM49, BM55, BM56</td></tr><tr><td></td><td></td><td>G13</td><td>Power supply failure</td><td>BM1, BM16, BM21, BM22, BM23, BM26, BM27, BM31, BM33, BM40, BM48</td></tr><tr><td></td><td></td><td>G14</td><td>Failure of telecommunications connections</td><td>BM1, BM8, BM16, BM17, BM20, BM21, BM22, BM23, BM26, BM27, BM29, BM36, BM34, BM40, BM51, BM53, BM55</td></tr></table>

<!-- page: 66 -->

<table><tr><td></td><td></td><td>G15</td><td>System failure</td><td>BM1, BM5, BM8, BM9, BM10, BM11, BM16, BM17, BM20, BM22, BM23, BM26, BM27, BM31, BM33, BM34, BM35, BM36, BM37, BM39 BM40, BM41, BM48, BM49, BM58, BM59</td></tr><tr><td></td><td></td><td>G16</td><td>Damage due to electromagnetic/ thermal radiation/pulses</td><td>BM13, BM21, BM22, BM41, BM47, BM48, BM49, BM55</td></tr><tr><td></td><td></td><td>G17</td><td>Remote espionage, eavesdropping</td><td>BM5, BM7, BM8, BM14, BM15, BM17, BM19, BM20, BM22, BM23, BM28, BM29, BM30, BM34, BM35, BM36, BM42, BM43, BM45, BM48, BM53, BM54, BM55, BM56, BM57, BM58, BM59</td></tr><tr><td></td><td></td><td>G18</td><td>Disclosure of information</td><td>BM1, BM2, BM3, BM4, BM6, BM8, BM15, BM17, BM19, BM20, BM23, BM26, BM27, BM31, BM32, BM33, BM35, BM36, BM42, BM43, BM44, BM45, BM46, BM47, BM48, BM57, BM58, BM59</td></tr><tr><td></td><td></td><td>G19</td><td>Theft/manipulation of media or documents</td><td>BM1, BM2, BM3, BM5, BM6, BM8, BM17, BM19, BM20, BM23, BM25, BM26, BM27, BM31, BM32, BM33, BM35, BM36, BM42, BM43, BM44, BM45, BM46, BM47, BM48, BM51, BM53, BM54, BM55, BM56, BM57, BM58, BM59</td></tr><tr><td></td><td></td><td>G20</td><td>Theft of equipment</td><td>BM1, BM3, BM6, BM15, BM23, BM26, BM27, BM31, BM32, BM33, BM46</td></tr><tr><td></td><td></td><td>G21</td><td>Use of data from non-trusted sources</td><td>BM2, BM5, BM14, BM15, BM18, BM20, BM22, BM23, BM34, BM36, BM42, BM43, BM44, BM48, BM58</td></tr><tr><td></td><td></td><td>G22</td><td>Sabotage by means of hardware/software</td><td>BM1, BM2, BM3, BM5, BM8, BM14, BM15, BM16, BM17, BM19, BM20, BM22, BM23, BM24, BM25, BM26, BM27, BM28, BM29, BM30, BM31, BM32, BM33, BM34, BM35, BM36, BM42, BM43, BM45, BM46, BM47, BM48, BM51, BM53, BM54, BM55, BM56, BM58, BM59</td></tr><tr><td></td><td></td><td>G23</td><td>Failure/malfunction of equipment</td><td>BM5, BM8, BM9, BM10, BM11, BM13, BM16, BM17, BM18, BM20, BM21, BM22, BM23, BM24, BM31, BM34, BM36, BM37, BM38, BM40, BM41, BM47, BM48, BM49, BM50, BM53, BM55, BM58</td></tr><tr><td></td><td></td><td>G24</td><td>Saturation of the information system</td><td>BM7, BM8, BM12, BM16, BM17, BM18, BM19, BM20, BM21, BM23, BM28, BM29, BM30, BM35, BM48, BM57, BM58, BM59</td></tr><tr><td></td><td></td><td>G25</td><td>Software malfunction</td><td>BM5, BM7, BM17, BM18, BM19, BM20, BM22, BM23, BM24, BM30, BM36, BM48, BM58, BM59</td></tr></table>

<!-- page: 67 -->

<table><tr><td rowspan="12"></td><td></td><td></td><td>G26</td><td>Violation of information system maintenance</td><td>BM7, BM18, BM21, BM22, BM23, BM24, BM30, BM34, BM46, BM48, BM58</td></tr><tr><td></td><td></td><td>G27</td><td>Non-authorised use of equipment</td><td>BM1, BM2, BM3, BM4, BM6, BM17, BM19, BM22, BM23, BM33, BM45, BM47, BM58</td></tr><tr><td></td><td></td><td>G28</td><td>Use of unauthorised software</td><td>BM2, BM5, BM7, BM14, BM19, BM20, BM23, BM34, BM36, BM57</td></tr><tr><td></td><td></td><td>G29</td><td>External control of microcontrollers</td><td>BM1, BM2, BM8, BM17, BM18, BM21, BM22, BM23, BM26, BM27, BM28, BM29, BM33, BM45, BM48, BM49, BM57</td></tr><tr><td></td><td></td><td>G30</td><td>Corruption of data</td><td>BM1, BM2, BM3, BM7, BM15, BM19, BM21, BM23, BM24, BM26, BM27, BM28, BM29, BM32, BM33, BM42, BM43, BM44, BM45, BM46, BM47, BM53, BM54, BM55, BM56</td></tr><tr><td></td><td></td><td>G31</td><td>Operating errors</td><td>BM2, BM21, BM22, BM23, BM24, BM48, BM49, BM50</td></tr><tr><td></td><td></td><td>G32</td><td>Abuse/falsification of rights</td><td>BM2, BM7, BM8, BM17, BM23, BM24, BM26, BM27, BM28, BM29, BM32, BM33, BM45, BM48, BM49, BM56, BM57</td></tr><tr><td></td><td></td><td>G33</td><td>Refusal of actions</td><td>BM2, BM17, BM18, BM22, BM23, BM48, BM49, BM50, BM55</td></tr><tr><td></td><td></td><td>G38</td><td>Failure of air conditioning or water supply</td><td>BM16, BM17, BM21, BM22, BM37, BM40, BM48, BM49</td></tr><tr><td></td><td></td><td>G39</td><td>Interception of compromising interference signals</td><td>BM8, BM35, BM51, BM53, BM54, BM55</td></tr><tr><td></td><td></td><td>G40</td><td>Position detection (telemetry/performance data)</td><td>BM8, BM19, BM20, BM23, BM28, BM29, BM35, BM45, BM54, BM55, BM58</td></tr><tr><td></td><td></td><td>G42</td><td>Modification of parameters</td><td>BM1, BM2, BM3, BM5, BM8, BM14, BM15, BM17, BM18, BM19, BM20, BM21, BM22, BM23, BM24, BM26, BM27, BM28, BM29, BM32, BM33, BM35, BM44, BM45, BM47, BM49, BM55, BM56, BM57</td></tr></table>

<!-- page: 68 -->

<table><tr><td rowspan="9"></td><td>A304</td><td>SAT Communication</td><td>G01</td><td>Loss/alteration of information</td><td>BM1, BM3, BM4, BM5, BM8, BM12, BM15, BM16, BM20, BM22, BM23, BM32, BM33, BM34, BM35, BM36, BM42, BM43, BM44, BM45, BM46, BM47, BM54, BM55, BM56, BM58</td></tr><tr><td></td><td></td><td>G04</td><td>Unauthorised access to recycled or discarded media</td><td>BM1, BM12, BM15, BM23, BM25, BM26, BM27, BM31, BM32, BM33, BM42, BM43, BM46</td></tr><tr><td></td><td></td><td>G05</td><td>Physical access by unauthorised persons</td><td>BM1, BM2, BM3, BM15, BM23, BM25, BM26, BM27, BM31, BM32, BM33, BM42, BM43, BM45, BM47</td></tr><tr><td></td><td></td><td>G13</td><td>Loss of power supply</td><td>BM1, BM9, BM10, BM16, BM19, BM21, BM22, BM23, BM26, BM27, BM31, BM33, BM37, BM40, BM48</td></tr><tr><td></td><td></td><td>G14</td><td>Failure of telecommunication links</td><td>BM1, BM8, BM16, BM17, BM20, BM22, BM23, BM26, BM27, BM29, BM36, BM40, BM48, BM51, BM53, BM58</td></tr><tr><td></td><td></td><td>G16</td><td>Damage due to electromagnetic/thermal radiation/pulses</td><td>BM1, BM13, BM21, BM22, BM23, BM26, BM27, BM33, BM41, BM49, BM55</td></tr><tr><td></td><td></td><td>G17</td><td>Remote espionage, eavesdropping</td><td>BM5, BM7, BM8, BM15, BM17, BM19, BM20, BM22, BM23, BM28, BM29, BM30, BM34, BM35, BM36, BM45, BM48, BM53, BM54, BM55, BM58, BM59</td></tr><tr><td></td><td></td><td>G18</td><td>Disclosure of information</td><td>BM1, BM2, BM3, BM4, BM6, BM8, BM15, BM19, BM23, BM25, BM26, BM27, BM28, BM29, BM31, BM32, BM33, BM36, BM42, BM43, BM45, BM47, BM54, BM55</td></tr><tr><td></td><td></td><td>G19</td><td>Theft/manipulation of media or documents</td><td>BM1, BM2, BM3, BM4, BM6, BM15, BM23, BM25, BM26, BM27, BM31, BM32, BM33, BM34, BM35, BM36, BM42, BM43, BM44, BM45, BM47</td></tr><tr><td></td><td></td><td>G21</td><td>Use of data from untrustworthy sources</td><td>BM2, BM3, BM5, BM14, BM18, BM20, BM22, BM23, BM30, BM32, BM34, BM36, BM42, BM44, BM47, BM56, BM58</td></tr></table>

<!-- page: 69 -->

<table><tr><td rowspan="12"></td><td></td><td></td><td>G22</td><td>Sabotage by means of hardware/software</td><td>BM1, BM2, BM3, BM5, BM8, BM14, BM15, BM17, BM19, BM20, BM22, BM23, BM24, BM26, BM27, BM28, BM29, BM30, BM31, BM32, BM33, BM34, BM35, BM36, BM42, BM44, BM45, BM46, BM47, BM48, BM53, BM54, BM55, BM56, BM58, BM59</td></tr><tr><td></td><td></td><td>G25</td><td>Malfunction of software</td><td>BM5, BM7, BM17, BM18, BM19, BM20, BM21, BM23, BM24, BM30, BM36, BM44, BM48, BM49, BM58,</td></tr><tr><td></td><td></td><td>G26</td><td>Violation of information system maintenance</td><td>BM7, BM18, BM21, BM23, BM24, BM30, BM34, BM46, BM48, BM58</td></tr><tr><td></td><td></td><td>G27</td><td>Non-authorised use of equipment</td><td>BM1, BM2, BM3, BM19, BM23, BM24, BM26, BM27, BM28, BM29, BM31, BM33, BM45,</td></tr><tr><td></td><td></td><td>G28</td><td>Use of non-authorised software</td><td>BM2, BM5, BM7, BM14, BM18, BM19, BM20, BM23, BM34, BM36</td></tr><tr><td></td><td></td><td>G29</td><td>External control of microcontrollers</td><td>BM1, BM2, BM8, BM17, BM18, BM21, BM22, BM23, BM26, BM27, BM28, BM29, BM33, BM45, BM48, BM49, BM58</td></tr><tr><td></td><td></td><td>G30</td><td>Corruption of data</td><td>BM1, BM2, BM3, BM7, BM8, BM15, BM19, BM21, BM23, BM24, BM26, BM27, BM28, BM29, BM32, BM33, BM42, BM43, BM44, BM45, BM46, BM47, BM54, BM55, BM56,</td></tr><tr><td></td><td></td><td>G32</td><td>Misuse/Falsification of rights</td><td>BM2, BM3, BM8, BM18, BM23, BM24, BM26, BM27, BM28, BM29, BM32, BM33, BM42, BM45, BM56</td></tr><tr><td></td><td></td><td>G33</td><td>Refusal of actions</td><td>BM2, BM17, BM18, BM22, BM23, BM48, BM49, BM50, BM55</td></tr><tr><td></td><td></td><td>G34</td><td>Social engineering</td><td>BM1, BM2, BM6, BM23, BM26, BM27, BM31, BM43, BM45, BM48, BM49</td></tr><tr><td></td><td></td><td>G39</td><td>Interception of compromising interference signals</td><td>BM8, BM35, BM51, BM53, BM54, BM55</td></tr><tr><td></td><td></td><td>G40</td><td>Position detection (telemetry/performance data)</td><td>BM8, BM19, BM20, BM23, BM28, BM29, BM35, BM45, BM48, BM54, BM55, BM58</td></tr></table>

<!-- page: 70 -->

<table><tr><td rowspan="2"></td><td></td><td></td><td>G42</td><td>Modification of parameters</td><td>BM1, BM2, BM3, BM5, BM8, BM14, BM15, BM17, BM18, BM19, BM20, BM21, BM22, BM23, BM24, BM26, BM27, BM28, BM29, BM30, BM32, BM33, BM34, BM35, BM42, BM44, BM45, BM46, BM47, BM49, BM54, BM55, BM56, BM57, BM58</td></tr><tr><td></td><td></td><td>G47</td><td>Jamming, spoofing</td><td>BM8, BM17, BM22, BM28, BM29, BM35, BM45, BM48, BM51, BM53, BM54, BM55, BM56, BM57, BM58</td></tr><tr><td rowspan="6">G04 Transports, GPS Commissioning, Gp06 Operation, Gp07 Decommissioning</td><td>A305</td><td>SAT GNSS</td><td>G16</td><td>Damage due to electromagnetic/thermal radiation/pulses</td><td>BM13, BM16, BM41</td></tr><tr><td></td><td></td><td>G21</td><td>Use of data from untrustworthy sources</td><td>BM55, BM56</td></tr><tr><td></td><td></td><td>G23</td><td>Failure/malfunction of equipment</td><td>BM12, BM22, BM24, BM30, BM34, BM35, BM44,</td></tr><tr><td></td><td></td><td>G25</td><td>Malfunction of software</td><td>BM5, BM7, BM18, BM19, BM20, BM24, BM30, BM48</td></tr><tr><td></td><td></td><td>G28</td><td>Use of unauthorised software</td><td>BM5, BM18, BM20, BM24, BM30, BM36</td></tr><tr><td></td><td></td><td>G47</td><td>Jamming, spoofing</td><td>BM22, BM51, BM56</td></tr><tr><td rowspan="4">GPO2 Manufacturing, GPO3 Test, GPO4 Transport, GPO6 Operation, GPO7 Decommissioning</td><td>A306</td><td>SAT Autonomy systems</td><td>G01</td><td>Loss/alteration of information</td><td>BM1, BM2, BM5, BM12, BM14, BM15, BM20, BM23, BM24, BM25, BM30, BM36, BM42, BM43, BM46, BM48, BM52, BM53, BM55, BM56, BM59</td></tr><tr><td></td><td></td><td>G04</td><td>Unauthorised access to recycled or discarded media</td><td>BM1, BM2, BM3, BM5, BM7, BM12, BM15, BM23, BM25, BM32, BM33</td></tr><tr><td></td><td></td><td>G05</td><td>Physical access by unauthorised persons</td><td>BM1, BM2, BM3, BM4, BM6, BM8, BM15, BM18, BM20, BM21, BM23, BM25, BM26, BM27, BM29, BM33, BM42, BM43, BM45, BM47</td></tr><tr><td></td><td></td><td>G11</td><td>Damage due to environmental influences</td><td>BM9, BM10, BM11, BM12, BM13, BM15, BM16, BM21, BM23, BM27, BM33, BM37, BM38, BM39, BM40, BM41, BM48, BM49</td></tr></table>

<!-- page: 71 -->

<table><tr><td rowspan="11"></td><td></td><td></td><td>G12</td><td>Destruction of equipment and media</td><td>BM1, BM3, BM6, BM9, BM10, BM11, BM13, BM21, BM23, BM26, BM27, BM31, BM32, BM33, BM37, BM38, BM39, BM40, BM41, BM48, BM49, BM57, BM58, BM59</td></tr><tr><td></td><td></td><td>G13</td><td>Failure of power supply</td><td>BM1, BM9, BM10, BM17, BM21, BM22, BM23, BM26, BM27</td></tr><tr><td></td><td></td><td>G14</td><td>Failure of telecommunication links</td><td>BM16, BM17, BM22, BM48, BM55</td></tr><tr><td></td><td></td><td>G15</td><td>System failure</td><td>BM13, BM16, BM17</td></tr><tr><td></td><td></td><td>G16</td><td>Damage due to electromagnetic/thermal radiation/pulses</td><td>BM13, BM14</td></tr><tr><td></td><td></td><td>G17</td><td>Remote espionage, eavesdropping</td><td>BM1, BM2, BM4, BM5, BM7, BM8, BM14, BM15, BM16, BM17, BM18, BM19, BM20, BM21, BM22, BM23, BM24, BM25, BM26, BM27, BM28, BM29, BM33, BM34, BM35, BM36, BM42, BM43, BM44, BM46, BM48, BM49, BM52, BM55, BM56, BM58</td></tr><tr><td></td><td></td><td>G18</td><td>Disclosure of information</td><td>BM1, BM2, BM3, BM4, BM15, BM19, BM23, BM25, BM26, BM27, BM28, BM29, BM32, BM42, BM43, BM44, BM54</td></tr><tr><td></td><td></td><td>G19</td><td>Theft/manipulation of media or documents</td><td>BM1, BM2, BM3, BM4, BM12, BM14, BM15, BM23, BM24, BM25, BM27, BM28, BM29, BM31, BM32, BM33, BM43, BM44</td></tr><tr><td></td><td></td><td>G20</td><td>Theft of equipment</td><td>BM1, BM3, BM6, BM17, BM23, BM26, BM31, BM32, BM33, BM46</td></tr><tr><td></td><td></td><td>G21</td><td>Use of data from untrusted sources</td><td>BM5, BM14, BM20, BM23, BM30, BM31, BM32, BM34, BM36, BM44, BM47, BM54, BM56</td></tr><tr><td></td><td></td><td>G22</td><td>Sabotage by means of hardware/software</td><td>BM1, BM2, BM3, BM5, BM8, BM14, BM17, BM18, BM19, BM20, BM23, BM26, BM27, BM28, BM29, BM30, BM31, BM32, BM33, BM35, BM36, BM45, BM47, BM48, BM57, BM58, BM59</td></tr></table>

<!-- page: 72 -->

<table><tr><td></td><td></td><td>G23</td><td>Equipment failure/malfunction</td><td>BM7, BM10, BM11, BM13, BM16, BM17, BM18, BM21, BM23, BM24, BM29, BM30, BM37, BM38, BM39, BM41, BM48, BM49</td></tr><tr><td></td><td></td><td>G25</td><td>Malfunction of software</td><td>BM2, BM5, BM14, BM18, BM20, BM23, BM24, BM30, BM34, BM36, BM48</td></tr><tr><td></td><td></td><td>G26</td><td>Violation of the maintenance of information systems</td><td>BM7, BM18, BM20, BM23, BM24, BM30, BM34, BM35, BM46, BM48</td></tr><tr><td></td><td></td><td>G27</td><td>Non-authorised use of equipment</td><td>BM1, BM2, BM3, BM17, BM19, BM23, BM26, BM27, BM31, BM32, BM33, BM45, BM47</td></tr><tr><td></td><td></td><td>G28</td><td>Use of unauthorised software</td><td>BM5, BM8, BM14, BM20, BM23, BM59</td></tr><tr><td></td><td></td><td>G30</td><td>Corruption of data</td><td>BM1, BM2, BM3, BM7, BM8, BM15, BM18, BM19, BM21, BM24, BM26, BM27, BM33, BM44, BM47</td></tr><tr><td></td><td></td><td>G31</td><td>Operator error</td><td>BM2, BM17, BM21, BM48, BM49</td></tr><tr><td></td><td></td><td>G32</td><td>Misuse/falsification of rights</td><td>BM2, BM3, BM7, BM8, BM17, BM19, BM23, BM24, BM28, BM29, BM35, BM45</td></tr><tr><td></td><td></td><td>G33</td><td>Refusal of actions</td><td>BM8, BM17, BM21, BM23, BM30, BM34, BM35, BM48</td></tr></table>
