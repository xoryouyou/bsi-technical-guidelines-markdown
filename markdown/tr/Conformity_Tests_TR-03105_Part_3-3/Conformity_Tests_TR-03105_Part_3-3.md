---
source: "tr/Conformity_Tests_TR-03105_Part_3-3.pdf"
doc: "Conformity_Tests_TR-03105_Part_3-3"
pages: 420
sha256: "4fc5b00c00ad9967dd24e91af4b4b7e519c1c44bbd1cd74c354ecdb5053e5f16"
converter: "baidu/Unlimited-OCR-2 (transformers 4.57.1, revision 5632329a32e1)"
figures: 3
converted: 2026-12-06
---

## Inhaltsverzeichnis

- [Content](#content)
- [1 Introduction....13](#1-introduction-13)
- [2 General test requirements....18](#2-general-test-requirements-18)
- [3 Tests for layer 6 (ISO 7816)....133](#3-tests-for-layer-6-iso-7816-133)
- [1.1 Abbreviations](#1-1-abbreviations)
- [1.4.1 MRTD with BAC and EAC 1.x](#1-4-1-mrtd-with-bac-and-eac-1-x)
- [2.1 Test setup](#2-1-test-setup)
- [2.2 Test profiles](#2-2-test-profiles)
- [2.4.1 Certificate Set 1](#2-4-1-certificate-set-1)
- [2.4.3.1 DV_CERT_3](#2-4-3-1-dv-cert-3)
- [2.4.4.1 DV_CERT_4](#2-4-4-1-dv-cert-4)
- [2.4.5.1 DV_CERT_5](#2-4-5-1-dv-cert-5)
- [2.4.6.1 DV_CERT_6](#2-4-6-1-dv-cert-6)
- [2.4.7.1 LINK_CERT_7](#2-4-7-1-link-cert-7)
- [2.4.8.1 LINK_CERT_8](#2-4-8-1-link-cert-8)
- [2.4.9.1 LINK_CERT_9](#2-4-9-1-link-cert-9)
- [2.4.11.1 LINK_CERT_11a](#2-4-11-1-link-cert-11a)
- [2.4.12.1 DV_CERT_12a](#2-4-12-1-dv-cert-12a)
- [2.4.13.1 LINK_CERT_13](#2-4-13-1-link-cert-13)
- [2.4.14.1 DV_CERT_14a](#2-4-14-1-dv-cert-14a)
- [2.4.14.2 DV_CERT_14b](#2-4-14-2-dv-cert-14b)
- [2.4.18.1 DV_CERT_18](#2-4-18-1-dv-cert-18)
- [2.4.21.1 DV_CERT_21](#2-4-21-1-dv-cert-21)
- [2.4.24.1 DV_CERT_24](#2-4-24-1-dv-cert-24)
- [3.1 Test case notation](#3-1-test-case-notation)
- [3.2 General requirements](#3-2-general-requirements)
- [Reference 1: Security Status definition in the EAC 2.0 specification](#reference-1-security-status-definition-in-the-eac-2-0-specification)
- [3.2.2 Extended length APDUs](#3-2-2-extended-length-apdus)
- [3.2.3 Command Chaining](#3-2-3-command-chaining)
- [3.3.1 Test case EAC2_ISO7816_H_1](#3-3-1-test-case-eac2-iso7816-h-1)
- [3.4.1 Test case EAC2_ISO7816_I_1](#3-4-1-test-case-eac2-iso7816-i-1)
- [3.4.4 Test case EAC2_ISO7816_I_4](#3-4-4-test-case-eac2-iso7816-i-4)
- [3.4.11 Test case EAC2_ISO7816_I_11](#3-4-11-test-case-eac2-iso7816-i-11)
- [3.5.1 Test case EAC2_ISO7816_J_1](#3-5-1-test-case-eac2-iso7816-j-1)
- [3.6.1 Test case EAC2_ISO7816_K_1](#3-6-1-test-case-eac2-iso7816-k-1)
- [3.6.10 Test case EAC2_ISO7816_K_10](#3-6-10-test-case-eac2-iso7816-k-10)
- [3.6.11 Test case EAC2_ISO7816_K_11](#3-6-11-test-case-eac2-iso7816-k-11)
- [3.6.13 Test case EAC2_ISO7816_K_13](#3-6-13-test-case-eac2-iso7816-k-13)
- [3.7.1 Test case EAC2_ISO7816_L_1](#3-7-1-test-case-eac2-iso7816-l-1)
- [3.7.10 Test case EAC2_ISO7816_L_10](#3-7-10-test-case-eac2-iso7816-l-10)
- [3.7.19 Test case EAC2_ISO7816_L_19](#3-7-19-test-case-eac2-iso7816-l-19)
- [3.8.1 Test case EAC2_ISO7816_M_1](#3-8-1-test-case-eac2-iso7816-m-1)
- [3.8.5 Test case EAC2_ISO7816_M_5](#3-8-5-test-case-eac2-iso7816-m-5)
- [3.9.1 Test case EAC2_ISO7816_N_1](#3-9-1-test-case-eac2-iso7816-n-1)
- [3.11.1 Test case EAC2_ISO7816_P_1](#3-11-1-test-case-eac2-iso7816-p-1)
- [3.12.1 Test case EAC2_ISO7816_Q_1](#3-12-1-test-case-eac2-iso7816-q-1)
- [3.12.2 Test case EAC2_ISO7816_Q_2](#3-12-2-test-case-eac2-iso7816-q-2)
- [3.13.1 Test case EAC2_ISO7816_R_1](#3-13-1-test-case-eac2-iso7816-r-1)
- [3.14.1 Test case EAC2_ISO7816_T_1](#3-14-1-test-case-eac2-iso7816-t-1)
- [3.15.1 Test case EAC2_ISO7816_U_1_Template](#3-15-1-test-case-eac2-iso7816-u-1-template)
- [3.16.1 Test case EAC2_ISO7816_V_1](#3-16-1-test-case-eac2-iso7816-v-1)
- [3.16.12 Test case EAC2_ISO7816_V_12](#3-16-12-test-case-eac2-iso7816-v-12)
- [4.1 Unit EAC2_DATA_A, EF.CardAccess](#4-1-unit-eac2-data-a-ef-cardaccess)
- [4.2.1 Test case EAC2_DATA_B_1](#4-2-1-test-case-eac2-data-b-1)
- [4.3.1 Test case EAC2_EIDDATA_B_1](#4-3-1-test-case-eac2-eiddata-b-1)
- [4.4.2 Test cases EAC2_DATA_C_2 to EAC2_DATA_C_10](#4-4-2-test-cases-eac2-data-c-2-to-eac2-data-c-10)
- [4.4.3 Test case EAC2_DATA_C_11](#4-4-3-test-case-eac2-data-c-11)
- [4.4.4 Test case EAC2_DATA_C_12](#4-4-4-test-case-eac2-data-c-12)
- [A.1 Supported profiles](#a-1-supported-profiles)

<!-- page: 0 -->

Technical Guideline TR-03105

# Conformity Tests for Official Electronic ID Documents

Part 3.3: Test Plan for eID-Cards with Advanced Security Mechanisms – EAC 2

Version 1.1

December 17 $ ^{th} $  2018

![Figure](images/image_000000_4c671c5ef219feb9.png)

<!-- page: 1 -->

Version history

<table><tr><td>Version</td><td>Date</td><td>Editor</td><td>Description</td></tr><tr><td>0.30</td><td>12-10-2007</td><td>BSI/Networkers AG</td><td>EAC 2.0 conformity testsProposal for harmonized documentWorking Draft</td></tr><tr><td>0.40</td><td>26-10-2007</td><td>BSI/Networkers AG</td><td>Editorial changesAdditional test cases for layer 7</td></tr><tr><td>0.50</td><td>03-12-2007</td><td>BSI/Networkers AG</td><td>Editorial changesNew test case definitionsIncluding Comments from EAC 1.1 specification</td></tr><tr><td>0.60</td><td>18-01-2008</td><td>BSI/Networkers AG</td><td>Including changes from EAC 2.0 Public Beta 3</td></tr><tr><td>0.70</td><td>24-01-2008</td><td>BSI/Networkers AG</td><td>New test unit structure</td></tr><tr><td>0.80</td><td>23-10-2008</td><td>BSI/secunet AG</td><td>Including changes from EAC 1.12 and EAC 2.0 Almost Released</td></tr><tr><td>0.90</td><td>31-10-2008</td><td>BSI/secunet AG</td><td>Including changes from EAC 2.0 (Final)</td></tr><tr><td>1.00 beta 1</td><td>19-12-2008</td><td>BSI/secunet AG</td><td>Minor editorial changes</td></tr><tr><td>1.00 beta 2</td><td>20-02-2009</td><td>BSI/secunet AG</td><td>Resolved comments from DIF</td></tr><tr><td>1.00 beta 3</td><td>06-04-2009</td><td>BSI/secunet AG</td><td>Resolved comments from DIF</td></tr><tr><td>1.00 RC</td><td>06-12-2009</td><td>BSI/secunet AG</td><td>Resolved comments from DIFIncluding changes from EAC 2.02</td></tr><tr><td>1.00</td><td>24-02-2010</td><td>BSI/secunet AG</td><td>Resolved comments from DIF</td></tr><tr><td>1.01</td><td>2010-03-23</td><td>BSI</td><td>Minor editorial changes</td></tr><tr><td>1.02</td><td>2010-08-02</td><td>BSI</td><td>Correction in ISO chaining (PACE: General Authenticate command)Updated test case EAC2_DATA_A_3 for standardized domain parameters</td></tr><tr><td>1.03</td><td>2010-08-20</td><td>BSI</td><td>Test cases for layer 7 are updated for using standardized domain parameters</td></tr></table>

<!-- page: 2 -->

<table><tr><td rowspan="2" colspan="4"></td><td>Minor updates on test casesEAC2_ISO7816_I_8, EAC2_ISO7816_L_15, EAC2_ISO7816_L_16,EAC2_ISO7816_L_19</td></tr><tr><td>Minor updates on Certificates 9:10AT_CERT_21 and AT_CERT_22</td></tr><tr><td>1.1 RC1</td><td>2018-01-19</td><td>BSI/secunet AG</td><td></td><td>Integrated Amendment Release 3Resolved commentsEditorial changesAdded new test suites for Manage Channel, Compare, Envelope/Get Response and CAv3</td></tr><tr><td>1.1 RC2</td><td>2018-04-30</td><td>BSI/secunet AG</td><td></td><td>Resolved comments of DIF AG Chip</td></tr><tr><td>1.1 RC3</td><td>2018-09-17</td><td>BSI/secunet AG</td><td></td><td>Resolved comments of DIF AG Chip</td></tr><tr><td>1.1 RC4</td><td>2018-11-22</td><td>BSI/secunet AG</td><td></td><td>Resolved comments of DIF AG ChipHandling of chips without CA-Infos in EF.CardAccess</td></tr><tr><td>1.1</td><td>2018-12-14</td><td>BSI</td><td></td><td>Resolution DIF AG Chip comments on RC 4</td></tr></table>

<!-- page: 3 -->

## Content

## 1 Introduction....13

1.1 Abbreviations....13

1.2 Reference documentation....14

1.3 Terminology....14

1.4 Test Coverage....16

1.4.1 MRTD with BAC and EAC 1.x....16

1.4.2 MRTD with PACE and EAC 1.x....17

1.4.3 eID-Card with EAC 2.x....17

1.4.4 ePassport Application Data Groups....17

1.4.5 eSign Application Data Groups....17

## 2 General test requirements....18

2.1 Test setup....18

2.2 Test profiles....18

2.2.1 Application Profiles....18

2.2.2 Protocol Profiles....19

2.2.3 Algorithm Profiles....21

2.2.4 Data Group Profiles....21

2.3 Key pair definition....21

2.4 Certificate specification....23

2.4.1 Certificate Set 1....24

2.4.2 Certificate Set 2....35

2.4.3 Certificate Set 3....38

2.4.4 Certificate Set 4....42

2.4.5 Certificate Set 5....44

2.4.6 Certificate Set 6....46

2.4.7 Certificate Set 7....50

2.4.8 Certificate Set 8....52

2.4.9 Certificate Set 9....54

2.4.10 Certificate Set 10....55

2.4.11 Certificate Set 11....61

2.4.12 Certificate Set 12....69

2.4.13 Certificate Set 13....83

2.4.14 Certificate Set 14....86

2.4.15 Certificate Set 15....89

2.4.16 Certificate Set 16....89

2.4.17 Certificate Set 17....89

2.4.18 Certificate Set 18....101

2.4.19 Certificate Set 19....105

2.4.20 Certificate Set 20....111

<!-- page: 4 -->

2.4.21 Certificate Set 21....114

2.4.22 Certificate Set 22....117

2.4.23 Certificate Set 23....120

2.4.24 Certificate Set 24....123

2.4.25 Certificate Set 25....125

2.4.26 Certificate Set 26....125

2.4.27 Certificate Set 27....125

2.4.28 Certificate Set 28....125

2.4.29 Certificate Set 29....125

2.4.30 Certificate Set 30....125

2.4.31 Certificate Set 31....129

## 3 Tests for layer 6 (ISO 7816)....133

3.1 Test case notation....133

3.2 General requirements....133

3.2.1 Security Status....133

3.2.2 Extended length APDUs....134

3.2.3 Command Chaining....134

3.3 Unit test EAC2_ISO7816_H – Password Authenticated Connection Establishment (PACE)....135

3.3.1 Test case EAC2_ISO7816_H_1....135

3.3.2 Test case EAC2_ISO7816_H_2....136

3.3.3 Test case EAC2_ISO7816_H_3....137

3.3.4 Test case EAC2_ISO7816_H_4_Template....138

3.3.5 Test case EAC2_ISO7816_H_5_Template....139

3.3.6 Test case EAC2_ISO7816_H_6_Template....140

3.3.7 Test case EAC2_ISO7816_H_7....141

3.3.8 Test case EAC2_ISO7816_H_8....141

3.3.9 Test case EAC2_ISO7816_H_9....141

3.3.10 Test case EAC2_ISO7816_H_10....141

3.3.11 Test case EAC2_ISO7816_H_11....141

3.3.12 Test case EAC2_ISO7816_H_12....142

3.3.13 Test case EAC2_ISO7816_H_13....142

3.3.14 Test case EAC2_ISO7816_H_14....142

3.3.15 Test case EAC2_ISO7816_H_15....142

3.3.16 Test case EAC2_ISO7816_H_16....142

3.3.17 Test case EAC2_ISO7816_H_17....142

3.3.18 Test case EAC2_ISO7816_H_18....142

3.3.19 Test case EAC2_ISO7816_H_19....142

3.3.20 Test case EAC2_ISO7816_H_20....142

3.3.21 Test case EAC2_ISO7816_H_21....143

3.3.22 Test case EAC2_ISO7816_H_22....143

3.3.23 Test case EAC2_ISO7816_H_23....143

3.3.24 Test case EAC2_ISO7816_H_24....143

3.3.25 Test case EAC2_ISO7816_H_25....143

3.3.26 Test case EAC2_ISO7816_H_26....144

<!-- page: 5 -->

3.3.27 Test case EAC2_ISO7816_H_27....144

3.3.28 Test case EAC2_ISO7816_H_28....144

3.3.29 Test case EAC2_ISO7816_H_29....144

3.3.30 Test case EAC2_ISO7816_H_30....144

3.3.31 Test case EAC2_ISO7816_H_31....144

3.3.32 Test case EAC2_ISO7816_H_32....144

3.3.33 Test case EAC2_ISO7816_H_33....144

3.3.34 Test case EAC2_ISO7816_H_34....145

3.3.35 Test case EAC2_ISO7816_H_35....146

3.3.36 Test case EAC2_ISO7816_H_36....147

3.4 Unit EAC2_ISO7816_I - Chip Authentication....147

3.4.1 Test case EAC2_ISO7816_I_1....148

3.4.2 Test case EAC2_ISO7816_I_2....149

3.4.3 Test case EAC2_ISO7816_I_3....150

3.4.4 Test case EAC2_ISO7816_I_4....150

3.4.5 Test case EAC2_ISO7816_I_5....151

3.4.6 Test case EAC2_ISO7816_I_6....152

3.4.7 Test case EAC2_ISO7816_I_7....153

3.4.8 Test case EAC2_ISO7816_I_8....154

3.4.9 Test case EAC2_ISO7816_I_9....155

3.4.10 Test case EAC2_ISO7816_I_10....155

3.4.11 Test case EAC2_ISO7816_I_11....156

3.4.12 Test case EAC2_ISO7816_I_12....157

3.4.13 Test case EAC2_ISO7816_I_13....158

3.4.14 Test case EAC2_ISO7816_I_14....159

3.4.15 Test case EAC2_ISO7816_I_15....160

3.4.16 Test case EAC2_ISO7816_I_16....161

3.4.17 Test case EAC2_ISO7816_I_17....162

3.5 Unit EAC2_ISO7816_J - Certificate verification....163

3.5.1 Test case EAC2_ISO7816_J_1....163

3.5.2 Test case EAC2_ISO7816_J_2....164

3.5.3 Test case EAC2_ISO7816_I_3....165

3.5.4 Test case EAC2_ISO7816_J_4....166

3.5.5 Test case EAC2_ISO7816_J_5....167

3.5.6 Test case EAC2_ISO7816_J_6....168

3.5.7 Test case EAC2_ISO7816_J_7....169

3.5.8 Test case EAC2_ISO7816_J_8....170

3.5.9 Test case EAC2_ISO7816_J_9....171

3.5.10 Test case EAC2_ISO7816_J_10....172

3.5.11 Test case EAC2_ISO7816_J_11....173

3.5.12 Test case EAC2_ISO7816_J_12....175

3.5.13 Test case EAC2_ISO7816_J_13....176

3.5.14 Test case EAC2_ISO7816_J_14....177

3.5.15 Test case EAC2_ISO7816_J_15....178

3.5.16 Test case EAC2_ISO7816_J_16....179

<!-- page: 6 -->

3.5.17 Test case EAC2_ISO7816_J_17....180

3.5.18 Test case EAC2_ISO7816_J_18....181

3.5.19 Test case EAC2_ISO7816_J_19....182

3.5.20 Test case EAC2_ISO7816_J_20....183

3.5.21 Test case EAC2_ISO7816_J_21....184

3.5.22 Test case EAC2_ISO7816_J_22....185

3.5.23 Test case EAC2_ISO7816_J_23....186

3.5.24 Test case EAC2_ISO7816_J_24....187

3.5.25 Test case EAC2_ISO7816_J_25....188

3.5.26 Test case EAC2_ISO7816_J_26....189

3.5.27 Test case EAC2_ISO7816_J_27....190

3.5.28 Test case EAC2_ISO7816_J_28....191

3.5.29 Test case EAC2_ISO7816_J_29....192

3.5.30 Test case EAC2_ISO7816_J_30....193

3.5.31 Test case EAC2_ISO7816_J_31....195

3.5.32 Test case EAC2_ISO7816_J_32....196

3.5.33 Test case EAC2_ISO7816_J_33....197

3.5.34 Test case EAC2_ISO7816_J_34....198

3.5.35 Test case EAC2_ISO7816_J_35....199

3.5.36 Test case EAC2_ISO7816_J_36....200

3.5.37 Test case EAC2_ISO7816_J_37....201

3.5.38 Test case EAC2_ISO7816_J_38....202

3.5.39 Test case EAC2_ISO7816_J_39....203

3.5.40 Test case EAC2_ISO7816_J_40....204

3.5.41 Test case EAC2_ISO7816_J_41....205

3.5.42 Test case EAC2_ISO7816_J_42....206

3.5.43 Test case EAC2_ISO7816_J_43....207

3.5.44 Test case EAC2_ISO7816_J_44....208

3.5.45 Test case EAC2_ISO7816_J_45....209

3.5.46 Test case EAC2_ISO7816_J_46....209

3.5.47 Test case EAC2_ISO7816_J_47....210

3.5.48 Test case EAC2_ISO7816_J_48....212

3.5.49 Test case EAC2_ISO7816_J_49....213

3.5.50 Test case EAC2_ISO7816_J_50....214

3.5.51 Test case EAC2_ISO7816_J_51....216

3.5.52 Test case EAC2_ISO7816_J_52....217

3.6 Unit EAC2_ISO7816_K Terminal Authentication....218

3.6.1 Test case EAC2_ISO7816_K_1....218

3.6.2 Test case EAC2_ISO7816_K_2....219

3.6.3 Test case EAC2_ISO7816_K_3....221

3.6.4 Test case EAC2_ISO7816_K_4....222

3.6.5 Test case EAC2_ISO7816_K_5....223

3.6.6 Test case EAC2_ISO7816_K_6....224

3.6.7 Test case EAC2_ISO7816_K_7....225

3.6.8 Test case EAC2_ISO7816_K_8....227

<!-- page: 7 -->

3.6.9 Test case EAC2_ISO7816_K_9....228

3.6.10 Test case EAC2_ISO7816_K_10....229

3.6.11 Test case EAC2_ISO7816_K_11....230

3.6.12 Test case EAC2_ISO7816_K_12....232

3.6.13 Test case EAC2_ISO7816_K_13....233

3.6.14 Test case EAC2_ISO7816_K_14....235

3.6.15 Test case EAC2_ISO7816_K_15....236

3.6.16 Test case EAC2_ISO7816_K_16....238

3.7 Unit EAC2_ISO7816_L Effective Access Conditions....239

3.7.1 Test case EAC2_ISO7816_L_1....239

3.7.2 Test case EAC2_ISO7816_L_2....241

3.7.3 Test case EAC2_ISO7816_L_3....243

3.7.4 Test case EAC2_ISO7816_L_4....245

3.7.5 Test case EAC2_ISO7816_L_5....246

3.7.6 Test case EAC2_ISO7816_L_6....248

3.7.7 Test case EAC2_ISO7816_L_7....250

3.7.8 Test case EAC2_ISO7816_L_8....251

3.7.9 Test case EAC2_ISO7816_L_9....253

3.7.10 Test case EAC2_ISO7816_L_10....254

3.7.11 Test case EAC2_ISO7816_L_11....256

3.7.12 Test case EAC2_ISO7816_L_12....258

3.7.13 Test case EAC2_ISO7816_L_13 Template....259

3.7.14 Test case EAC2_ISO7816_L_14 Template....263

3.7.15 Test case EAC2_ISO7816_L_15 Template....266

3.7.16 Test case EAC2_ISO7816_L_16 Template....268

3.7.17 Test case EAC2_ISO7816_L_17....271

3.7.18 Test case EAC2_ISO7816_L_18....273

3.7.19 Test case EAC2_ISO7816_L_19....275

3.7.20 Test case EAC2_ISO7816_L_20....276

3.7.21 Test case EAC2_ISO7816_L_21....278

3.7.22 Test case EAC2_ISO7816_L_22....278

3.7.23 Test case EAC2_ISO7816_L_23....279

3.7.24 Test case EAC2_ISO7816_L_24....280

3.7.25 Test case EAC2_ISO7816_L_25....280

3.7.26 Test case EAC2_ISO7816_L_26....282

3.7.27 Test case EAC2_ISO7816_L_27....284

3.7.28 Test case EAC2_ISO7816_L_28....285

3.7.29 Test case EAC2_ISO7816_L_29....287

3.7.30 Test case EAC2_ISO7816_L_30....287

3.7.31 Test case EAC2_ISO7816_L_31....287

3.7.32 Test case EAC2_ISO7816_L_32....287

3.7.33 Test case EAC2_ISO7816_L_33....287

3.7.34 Test case EAC2_ISO7816_L_34....287

3.7.35 Test case EAC2_ISO7816_L_35....287

3.7.36 Test case EAC2_ISO7816_L_36....289

<!-- page: 8 -->

3.7.37 Test case EAC2_ISO7816_L_37....291

3.8 Unit EAC2_ISO7816_M Update mechanism....292

3.8.1 Test case EAC2_ISO7816_M 1....293

3.8.2 Test case EAC2_ISO7816_M 2....295

3.8.3 Test case EAC2_ISO7816_M 3....296

3.8.4 Test case EAC2_ISO7816_M 4....298

3.8.5 Test case EAC2_ISO7816_M 5....299

3.8.6 Test case EAC2_ISO7816_M 6....300

3.8.7 Test case EAC2_ISO7816_M 7....301

3.8.8 Test case EAC2_ISO7816_M 8....303

3.9 Unit test EAC2_ISO7816_N – Migration policies....304

3.9.1 Test case EAC2_ISO7816_N 1....304

3.9.2 Test case EAC2_ISO7816_N 2....305

3.10 Unit EAC2_ISO7816_O Effective Access Conditions with PACE CHAT Restrictions....305

3.10.1 Test case EAC2_ISO7816_O 1....306

3.10.2 Test case EAC2_ISO7816_O 2....307

3.10.3 Test case EAC2_ISO7816_O 3....309

3.10.4 Test case EAC2_ISO7816_O 4....311

3.10.5 Test case EAC2_ISO7816_O_5 Template....312

3.10.6 Test case EAC2_ISO7816_O_6 Template....316

3.10.7 Test case EAC2_ISO7816_O_7 Template....319

3.10.8 Test case EAC2_ISO7816_O_8 Template....322

3.10.9 Test case EAC2_ISO7816_O_9....325

3.10.10 Test case EAC2_ISO7816_O_10....326

3.10.11 Test case EAC2_ISO7816_O_11....328

3.10.12 Test case EAC2_ISO7816_O_12....328

3.11 Unit test EAC2_ISO7816_P-PIN-Management....330

3.11.1 Test case EAC2_ISO7816_P_1....330

3.11.2 Test case EAC2_ISO7816_P_2....331

3.11.3 Test case EAC2_ISO7816_P_3....333

3.11.4 Test case EAC2_ISO7816_P_4....333

3.11.5 Test case EAC2_ISO7816_P_5....334

3.11.6 Test case EAC2_ISO7816_P_6....336

3.11.7 Test case EAC2_ISO7816_P_7....337

3.11.8 Test case EAC2_ISO7816_P_8....338

3.11.9 Test case EAC2_ISO7816_P_8a....340

3.11.10 Test case EAC2_ISO7816_P_9....340

3.11.11 Test case EAC2_ISO7816_P_10....342

3.11.12 Test case EAC2_ISO7816_P_11....343

3.11.13 Test case EAC2_ISO7816_P_12....344

3.11.14 Test case EAC2_ISO7816_P_13....345

3.11.15 Test case EAC2_ISO7816_P_14....346

3.11.16 Test case EAC2_ISO7816_P_15....347

3.11.17 Test case EAC2_ISO7816_P_16....348

<!-- page: 9 -->

3.11.18 Test case EAC2_ISO7816_P_17....348

3.11.19 Test case EAC2_ISO7816_P_18....349

3.11.20 Test case EAC2_ISO7816_P_19....349

3.11.21 Test case EAC2_ISO7816_P_20....349

3.12 Unit test EAC2_ISO7816_Q Auxiliary Data Verification....351

3.12.1 Test case EAC2_ISO7816_Q_1....351

3.12.2 Test case EAC2_ISO7816_Q_2....351

3.12.3 Test case EAC2_ISO7816_Q_3....352

3.12.4 Test case EAC2_ISO7816_Q_4....352

3.12.5 Test case EAC2_ISO7816_Q_5....353

3.12.6 Test case EAC2_ISO7816_Q_6....353

3.12.7 Test case EAC2_ISO7816_Q_7....354

3.12.8 Test case EAC2_ISO7816_Q_8....354

3.12.9 Test case EAC2_ISO7816_Q_9....355

3.12.10 Test case EAC2_ISO7816_Q_10....355

3.12.11 Test case EAC2_ISO7816_Q_11....356

3.12.12 Test case EAC2_ISO7816_Q_12....356

3.12.13 Test case EAC2_ISO7816_Q_13....357

3.12.14 Test case EAC2_ISO7816_Q_14....357

3.12.15 Test case EAC2_ISO7816_Q_15....358

3.12.16 Test case EAC2_ISO7816_Q_16....359

3.12.17 Test case EAC2_ISO7816_Q_17....359

3.12.18 Test case EAC2_ISO7816_Q_18....360

3.12.19 Test case EAC2_ISO7816_Q_19....361

3.12.20 Test case EAC2_ISO7816_Q_20....361

3.12.21 Test case EAC2_ISO7816_Q_21....362

3.12.22 Test case EAC2_ISO7816_Q_22....362

3.13 Unit test EAC2_ISO7816_R Restricted Identification....363

3.13.1 Test case EAC2_ISO7816_R_1....363

3.13.2 Test case EAC2_ISO7816_R_2....364

3.13.3 Test case EAC2_ISO7816_R_3....364

3.13.4 Test case EAC2_ISO7816_R_4....365

3.13.5 Test case EAC2_ISO7816_R_5....365

3.13.6 Test case EAC2_ISO7816_R_6....365

3.13.7 Test case EAC2_ISO7816_R_7....366

3.13.8 Test case EAC2_ISO7816_R_8....366

3.13.9 Test case EAC2_ISO7816_R_9....367

3.13.10 Test case EAC2_ISO7816_R_10....367

3.13.11 Test case EAC2_ISO7816_R_11....368

3.13.12 Test case EAC2_ISO7816_R_12....368

3.14 Unit test EAC2_ISO7816_T_Envelope mechanism....370

3.14.1 Test case EAC2_ISO7816_T_1....370

3.14.2 Test case EAC2_ISO7816_T_2....372

3.14.3 Test case EAC2_ISO7816_T_3....373

<!-- page: 10 -->

3.14.4 Test case EAC2_ISO7816_T_4....373

3.14.5 Test case EAC2_ISO7816_T_5....374

3.15 Unit test EAC2_ISO7816_U_Compare....375

3.15.1 Test case EAC2_ISO7816_U_1_Template....375

3.15.2 Test case EAC2_ISO7816_U_2_Template....376

3.15.3 Test case EAC2_ISO7816_U_3_Template....378

3.15.4 Test case EAC2_ISO7816_U_4_Template....379

3.15.5 Test case EAC2_ISO7816_U_5_Template....380

3.15.6 Test case EAC2_ISO7816_U_6_Template....382

3.15.7 Test case EAC2_ISO7816_U_7_Template....383

3.15.8 Test case EAC2_ISO7816_U_8_Template....385

3.15.9 Test case EAC2_ISO7816_U_9....386

3.15.10 Test case EAC2_ISO7816_U_10....387

3.15.11 Test case EAC2_ISO7816_U_11....388

3.15.12 Test case EAC2_ISO7816_U_12....388

3.15.13 Test case EAC2_ISO7816_U_13....389

3.15.14 Test case EAC2_ISO7816_U_14....389

3.16 Unit test EAC2_ISO7816_V_Chip Authentication Version 3....391

3.16.1 Test case EAC2_ISO7816_V_1....391

3.16.2 Test case EAC2_ISO7816_V_2....392

3.16.3 Test case EAC2_ISO7816_V_3....393

3.16.4 Test case EAC2_ISO7816_V_4....394

3.16.5 Test case EAC2_ISO7816_V_5....395

3.16.6 Test case EAC2_ISO7816_V_6....396

3.16.7 Test case EAC2_ISO7816_V_7....397

3.16.8 Test case EAC2_ISO7816_V_8....397

3.16.9 Test case EAC2_ISO7816_V_9....398

3.16.10 Test case EAC2_ISO7816_V_10....399

3.16.11 Test case EAC2_ISO7816_V_11....399

3.16.12 Test case EAC2_ISO7816_V_12....400

# 4 Tests for layer 7 (Data Structure)....402

4.1 Unit EAC2_DATA_A, EF.CardAccess....402

4.1.1 Test case EAC2_DATA_A_1a....402

4.1.2 Test case EAC2_DATA_A_1b....402

4.1.3 Test case EAC2_DATA_A_2....403

4.1.4 Test case EAC2_DATA_A_3....403

4.1.5 Test case EAC2_DATA_A_4....404

4.1.6 Test case EAC2_DATA_A_5....404

4.1.7 Test case EAC2_DATA_A_6....405

4.1.8 Test case EAC2_DATA_A_7....405

4.1.9 Test case EAC2_DATA_A_8....406

4.1.10 Test case EAC2_DATA_A_9....406

4.2 Unit EAC2_DATA_B. EF.CardSecurity....406

4.2.1 Test case EAC2_DATA_B_1....406

<!-- page: 11 -->

4.2.2 Test cases EAC2_DATA_B_2 to EAC2_DATA_B_7....407

4.2.3 Test case EAC2_DATA_B_8....407

4.2.4 Test case EAC2_DATA_B_9....408

4.2.5 Test case EAC2_DATA_B_10....408

4.2.6 Test case EAC2_DATA_B_11....409

4.3 Unit EAC2_EIDDATA_B eID Data Groups....409

4.3.1 Test case EAC2_EIDDATA_B_1....409

4.3.2 Test case EAC2_EIDDATA_B_2....410

4.3.3 Test case EAC2_EIDDATA_B_3....410

4.3.4 Test case EAC2_EIDDATA_B_4....410

4.3.5 Test case EAC2_EIDDATA_B_5....410

4.3.6 Test case EAC2_EIDDATA_B_6....411

4.3.7 Test case EAC2_EIDDATA_B_7....411

4.3.8 Test case EAC2_EIDDATA_B_8....411

4.3.9 Test case EAC2_EIDDATA_B_9....411

4.3.10 Test case EAC2_EIDDATA_B_10....412

4.3.11 Test case EAC2_EIDDATA_B_11....412

4.3.12 Test case EAC2_EIDDATA_B_12....412

4.3.13 Test case EAC2_EIDDATA_B_13....412

4.3.14 Test case EAC2_EIDDATA_B_14....413

4.3.15 Test case EAC2_EIDDATA_B_15....413

4.3.16 Test case EAC2_EIDDATA_B_16....413

4.3.17 Test case EAC2_EIDDATA_B_17....413

4.3.18 Test case EAC2_EIDDATA_B_18....414

4.3.19 Test case EAC2_EIDDATA_B_19....414

4.3.20 Test case EAC2_EIDDATA_B_20....414

4.3.21 Test case EAC2_EIDDATA_B_21....414

4.4 Unit EAC2_DATA_C, EF.ChipSecurity....415

4.4.1 Test case EAC2_DATA_C_1....415

4.4.2 Test cases EAC2_DATA_C_2 to EAC2_DATA_C_10....415

4.4.3 Test case EAC2_DATA_C_11....416

4.4.4 Test case EAC2_DATA_C_12....416

# Annex A Implementation conformance statement....417

A.1 Supported profiles....417

A.2 Supported cryptographic algorithm....418

A.3 Cryptosystem migration policy....418

A.4 EF.CardSecurity information....418

A.5 Additional Information....420

A.6 PSA Information....420

<!-- page: 12 -->

# 1 Introduction

The TR 03105 defines a RF protocol and application test standard for eID-Cards. Version 2.0 of that document includes security mechanisms for ePassport, eID and eSign applications.

This document describes the test plan for machine-readable travel documents (eMRTDs) with advanced security mechanisms used for ePassport, eID and eSign applications referring to EAC version 2 and the corresponding dependencies.

As already known by the EAC version 1 test plan, this specification has a layer based structure. The layers 1 - 4 refer the RF protocol according to the ISO/IEC 14443 1-4 standard. Since the defined security mechanisms have no direct influence on this abstraction layer, this amendment does not contain any tests for these layers.

However, this document concentrates on the tests for the layer 6 (ISO/IEC 7816) and 7 (data group encoding).

This document is heavily based on the AFNOR/BSI test plan for EAC-passports. Especially tests for Chip and Terminal Authentication as well as the certificate structure are adopted by that document.

## 1.1 Abbreviations

<table><tr><td colspan="2">Abbreviation</td></tr><tr><td>ADH</td><td>Asynchronous Diffie-Hellman</td></tr><tr><td>AT</td><td>Authentication Template</td></tr><tr><td>BAC</td><td>Basic Access Control</td></tr><tr><td>CA</td><td>Chip Authentication (in MRTD security mechanism contexts)Certificate Authority (in certificate contexts)</td></tr><tr><td>CAN</td><td>Card Access Number</td></tr><tr><td>CAR</td><td>Certification Authority Reference</td></tr><tr><td>CHAT</td><td>Certificate Holder Authorization Template</td></tr><tr><td>CHR</td><td>Certificate Holder Reference</td></tr><tr><td>CSCA</td><td>Country Signing Certificate Authority</td></tr><tr><td>CV</td><td>Card Verifiable</td></tr><tr><td>CVCA</td><td>Country Verifying Certificate Authority</td></tr><tr><td>DDO</td><td>Discretionary Data Object</td></tr><tr><td>DG</td><td>Data Group</td></tr><tr><td>DO</td><td>Data Object</td></tr><tr><td>EAC</td><td>Extended Access Control</td></tr><tr><td>ECDH</td><td>Elliptic Curve Diffie-Hellman</td></tr><tr><td>ECDSA</td><td>Elliptic Curve Digital Signature Algorithm</td></tr><tr><td>DH</td><td>Diffie-Hellman</td></tr><tr><td>DST</td><td>Digital Signature Template</td></tr><tr><td>DV</td><td>Document Verifier</td></tr><tr><td>ICS</td><td>Implementation Conformance Statement (see Annex A)</td></tr><tr><td>IS</td><td>Inspection System</td></tr><tr><td>LDS</td><td>Logical Data Structure</td></tr><tr><td>KAEG</td><td>Key Agreement ElGamal-type</td></tr></table>

<!-- page: 13 -->

<table><tr><td>MRTD</td><td>Machine Readable Travel Document</td></tr><tr><td>MRZ</td><td>Machine Readable Zone</td></tr><tr><td>MSE</td><td>Manage Security Environment</td></tr><tr><td>OID</td><td>Object Identifier</td></tr><tr><td>PACE</td><td>Password Authenticated Connection Establishment</td></tr><tr><td>PIN</td><td>Personal Identification Number</td></tr><tr><td>PS</td><td>Pseudonymous Signature</td></tr><tr><td>PSA</td><td>Pseudonymous Signature for Authentication</td></tr><tr><td>PSO</td><td>Perform Security Operation</td></tr><tr><td>PUK</td><td>PIN Unblocking Key</td></tr><tr><td>RFU</td><td>Reserved for Future Use</td></tr><tr><td>RSA</td><td>Rivest Shamir Adleman</td></tr><tr><td>TA</td><td>Terminal Authentication</td></tr></table>

# 1.2 Reference documentation

The following documentation serves as a reference for this specification:

[R1] ICAO Doc 9303, Seventh Edition, Part 10

[R2] TR-03110: Advanced Security Mechanisms for Machine Readable Travel Documents – Part 1: eMRTDs with BAC/PACEv2 and EACv1, Version 2.10, March 2012

[R3] RFC 2119, S. Bradner, "Key Words for Use in RFCs to Indicate Requirement Levels", BCP 14, RFC 2119, March 1997

[R4] ISO/IEC 7816-4:2013. Identification cards – Integrated circuit cards – Part 4: Organization, security and commands for interchange

[R5] PKCS #3: Diffie-Hellman Key-Agreement Standard, Version 1.4, November 1993

[R6] TR-03111: Technical Guideline, Elliptic Curve Cryptography, Version 2.0, June 2012

[R7] TR-03105: Technical Guideline, Advanced Security Mechanisms for Machine Readable Travel Documents – Extended Access Control (EAC), Version 1.1, July 2007, referencing EAC version 1.1

[R8] TR-03110: Advanced Security Mechanisms for Machine Readable Travel Documents and eIDAS Token – Part 3: Common Specifications, Version 2.21, December 2016

[R9] BSI, AFNOR: TR-03105 Part 3.2. Advanced Security Mechanisms for Machine Readable Travel Documents – Extended Access Control (EAC), Tests for Security Implementation, Version 1.5, 2018

[R10] RFC 3852, Housley, Russel, Cryptographic message syntax (CMS), RFC3852, 2004

[R11] ANSI, Public Key Cryptography for the Financial Services Industry: Agreement of Symmetric Keys Using Discrete Logarithm Cryptography, ANSI X9.42-2000, 1999

# 1.3 Terminology

The key words "MUST", "SHALL", "REQUIRED", "SHOULD", "RECOMMENDED", and "MAY" in this document are to be interpreted as described in [R3].

MUST

This word, or the terms "REQUIRED" or "SHALL", mean that the definition is an

<!-- page: 14 -->

<table><tr><td></td><td>absolute requirement of the specification.</td></tr><tr><td>MUST NOT</td><td>This phrase, or the phrase „SHALL NOT“, means that the definition is an absolute prohibition of the specification.</td></tr><tr><td>SHOULD</td><td>This word, or the adjective &quot;RECOMMENDED&quot;, mean that there may exist valid reasons in particular circumstances to ignore a particular item, but the full implications MUST be understood and carefully weighed before choosing a different course.</td></tr><tr><td>SHOULD NOT</td><td>This phrase, or the phrase &quot;NOT RECOMMENDED&quot; mean that there may exist valid reasons in particular circumstances when the particular behavior is acceptable or even useful, but the full implications SHOULD be understood and the case carefully weighed before implementing any behavior described with this label.</td></tr><tr><td>MAY</td><td>This word, or the adjective „OPTIONAL“, means that an item is truly optional. One vendor may choose to include the item because a particular marketplace requires it or because the vendor feels that it enhances the product while another vendor may omit the same item. An implementation which does not include a particular option MUST be prepared to interoperate with another implementation which does include the option, though perhaps with reduced functionality. In the same vein an implementation which does include a particular option MUST be prepared to interoperate with another implementation which does not include the option (except, of course, for the feature the option provides.)</td></tr></table>

<!-- page: 15 -->

# 1.4 Test Coverage

The following figure shows the test coverage of the different test specifications.

![Figure](images/image_000001_233d9d47cfa94f24.png)

The structure of the document is based on the EAC 1.11 test specification ([R9]). As far as possible identical unit names have been used for identical algorithm types, e.g. Chip Authentication is named as “Unit I” in this document as well as in the EAC 1.11 specification. The list of certificates is also based on the EAC 1.11 specification and extended by certificate types defined in the EAC 2.0 standard.

Three kinds of eID-Cards have to be observed as described below.

## 1.4.1 MRTD with BAC and EAC 1.x

If your MRTD is a BAC/EAC Version 1.x card please refer to [R9] only. There are no tests within this document that fit your needs.

<!-- page: 16 -->

# 1.4.2 MRTD with PACE and EAC 1.x

If your MRTD is an EAC Version 1.x card which also supports PACE, you have to perform the PACE tests defined here (see 3.3) and after that the following additional units of [R9]:

- ISO7816_H

- ISO7816_I

- ISO7816_J

- ISO7816_K

- ISO7816_L

- ISO7816_M

All test cases mentioned above have to be performed twice. In the first test run replace the precondition called “The BAC mechanism MUST/MUST NOT be performed” by “The PACE mechanism (with MRZ) MUST/MUST NOT be performed”. In the second test run replace the precondition called “The BAC mechanism MUST/MUST NOT be performed” by “The PACE mechanism (with CAN) MUST/MUST NOT be performed”.

Nevertheless PACE with EAC 1.x is not tested explicitly here.

# 1.4.3 eID-Card with EAC 2.x

If your MRTD is an eID-Card with EAC Version 2.x only, the test cases defined here have to be performed. If there are any references to other documents, they are described within the corresponding test unit.

# 1.4.4 ePassport Application Data Groups

The ePassport data groups are not tested within this specification.

# 1.4.5 eSign Application Data Groups

eSign is out of scope of both the EAC 1.x and EAC 2.x specification and therefore not tested here.

<!-- page: 17 -->

# 2 General test requirements

## 2.1 Test setup

For setting up these tests, any contactless reader supporting type A and type B protocols can be used. However, this reader has to support extended length APDUs requested for Terminal Authentication.

To execute any of the test cases described here, several types of test samples are required.

For executing all tests with one sample, this sample has to implement the ePassport application as defined by [R1], [R2] and [R8], the eID application as specified in [R9] and the eSign application for electronic signatures.

For executing separate tests of each application type one sample per application type is required (e.g. ePassport or eID card or eSign card). Cross-Application tests cannot be performed with these types of samples.

For executing cross-application mechanisms two types of samples are required: for executing read access tests to eID applications from ePassport application a sample with ePassport and eID application is necessary.

Some of the tests specified for layer 6 (ISO/IEC 7816) rely on the proper coding of the logical data structure stored in the chip. Therefore, it is RECOMMENDED that the layer 7 tests are performed before the layer 6 tests to detect coding related issues beforehand.

IMPORTANT NOTE: This test plan contains certain test cases, which verify the MRTD's behavior with expired certificates. During these tests, the effective date stored inside the chip is changed. Therefore a set of certificates can be used only once with a single card sample. After these tests have been performed, another sample or a new set of certificates is needed to repeat the tests.

This test plan also defines tests, which block or suspend PINs. After these tests have been performed, some of the features of the MRTD may be temporarily or permanently blocked or unusable.

Therefore, it is recommended to perform these tests as the last ones in a test sequence. If there is no way to unblock blocked or suspended PINs using PUKs or similar mechanisms, the vendor has to decide whether to perform or to skip these destructive tests.

## 2.2 Test profiles

This amendment defines several types of profiles. It is distinguished between “Application Profiles”, “Protocol Profiles”, “Algorithm Profiles” and “Data Group Profiles”. These types of profiles can be combined as defined by the corresponding card/application specification. Especially application profiles may include some implicit assumptions as defined in the corresponding specification (e.g. existence of PIN mechanisms when using eID application).

Profiles not mentioned within a test case MAY be present nevertheless (e.g. an eID application within ePassport tests). If the absence of a profile is necessary to fulfill the test case, it is separately mentioned in the test requirements.

### 2.2.1 Application Profiles

<table><tr><td>Profile-ID</td><td>Profile</td><td>Remark</td></tr><tr><td>ePassport</td><td>Electronic Passport Application</td><td>An application which contains data as specified in [R8] and [R1]. This profile implicitly includes usage of PACE with MRZ</td></tr><tr><td>eID</td><td>Electronic Identification Application</td><td>An application which contains data as specified in [R8]. This profile implicitly includes PIN/PUK management as</td></tr></table>

<!-- page: 18 -->

<table><tr><td></td><td></td><td>defined in [R8].</td></tr><tr><td>eSign</td><td>Electronic Signature Application</td><td>An application which contains eSign specific data.</td></tr></table>

2.2.2 Protocol Profiles

<table><tr><td>Profile-ID</td><td>Profile</td><td>Remark</td></tr><tr><td>PACE</td><td>Password Authenticated Connection Establishment</td><td>A MRTD which does not contain sensitive biometric data, like finger prints, can still use the Password Authenticated Connection Establishment mechanism to support strong communication encryption. This profile only covers version 2.</td></tr><tr><td>TA2</td><td>Terminal Authentication, Version 2</td><td>Terminal Authentication MUST be performed for all EAC version 2 capable MRTDs within the general authentication procedure. This profile only covers version 2 Terminal Authentication.</td></tr><tr><td>CA2</td><td>Chip Authentication, Version 2</td><td>In addition to Terminal Authentication Chip authentication MUST be performed for all EAC version 2 capable MRTDs within the general authentication procedure. It supports chip cloning protection and strong communication encryption. This profile only covers version 2 Chip Authentication.</td></tr><tr><td>CA3</td><td>Chip Authentication, Version 3</td><td>This protocol is an alternative to the combination of Chip Authentication Version 2 and Restricted Identification (RI) providing additional features.</td></tr><tr><td>CA3_ReUse</td><td>Chip Authentication, Version 3 with Re-Use of PACE key</td><td>The ephemeral PACE-GM public key is reused by the chip during CA3.</td></tr><tr><td>MIG</td><td>Migration</td><td>According to the EAC specification the algorithm used for the Terminal Authentication process can be changed with an appropriate link certificate if the chip supports more than one algorithm. The tests for this Migration profile MUST only be performed, if the chip supports the migration from one cryptosystem to another. This must be stated in the ICS.</td></tr><tr><td>DATE</td><td>Date validation</td><td>Since the validation of the certificates effective and expiration date is not explicitly required by the EAC specification, the optional tests which belong to the Date validation profile must only be performed if this is supported by the chip. This must be stated in ICS.</td></tr><tr><td>RI</td><td>Restricted Identification</td><td>A MRTD which supports the Restricted Identification of terminals as specified in [R8].</td></tr><tr><td>RI_DP</td><td>Restricted Identification Domain Parameters</td><td>As RI. The MRTD additionally provides an optional RestrictedIdentificationDomainParameterInfo data structure. According to EAC specification, this is optional and must be stated in ICS.</td></tr><tr><td>AUX</td><td>Auxiliary Data Verification</td><td>A MRTD which supports Auxiliary Data Verification mechanisms (age verification, document validity</td></tr></table>

<!-- page: 19 -->

<table><tr><td></td><td></td><td>verification or Municipality ID verification) as specified in [R8].</td></tr><tr><td>(NOT)CNG_PIN_PUK</td><td>Change PIN using PACE with PUK</td><td>This profile allows a “Change PIN” procedure after PACE has been performed using PUK as authentication secret. Vice versa, if “Change PIN” procedure is NOT allowed, that profile is prefixed with NOT. According to EAC specification, this is optional and must be stated in ICS.</td></tr><tr><td>(NOT)CNG_PIN_AR</td><td>Change PIN allowed by Access Rights</td><td>This profile allows a “Change PIN” procedure for authentication terminals with “PIN Management” access right. Vice versa, if “Change PIN” procedure is NOT allowed, that profile is prefixed with NOT. According to EAC specification, this is optional and must be states in ICS.</td></tr><tr><td>(NOT)CNG_CAN_AR</td><td>Change CAN allowed by Access Rights</td><td>This profile allows a “Change CAN” procedure for authentication terminals with “PIN Management” access right. Vice versa, if “Change CAN” procedure is NOT allowed, that profile is prefixed with NOT. According to EAC specification, this is optional and must be states in ICS.</td></tr><tr><td>CS</td><td>Chip Security</td><td>A MRTD which stores a ChipSecurity file containing PrivilegedTerminalInfo with chip-individual keys and eIDSecurityInfo.</td></tr><tr><td>ENV</td><td>Envelope Mechanism</td><td>To support also terminals without extended length transport capability, chips can use the alternative Envelope mechanism.</td></tr><tr><td>CMP</td><td>Compare</td><td>The command Compare is used to verify authenticated auxiliary data.</td></tr><tr><td>AUTH_EXT</td><td>Authorization Extension</td><td>Authorization Extensions are special type of certificate extension. These extensions convey authorizations additional to those in the CHAT contained in the certificate.</td></tr><tr><td>BAC</td><td>Basic Access Control</td><td>According to ICAO Doc 9303 Part 11 starting on January 1st 2018 eMRTDs may support PACE only.</td></tr><tr><td>CSTA</td><td>EF.CardSecurity is protected by TA</td><td>EF.CardSecurity can be protected by PACE or by TA. Protection by TA was initially introduced in [R8] and protection by PACE was initially introduced in [R1].</td></tr><tr><td>PSAInfo</td><td>Use of PSAInfo</td><td>EF.CardAccess or EF.CardSecurity contains a PSAInfo element.</td></tr><tr><td>CardInfo</td><td>Use of CardInfo</td><td>EF.CardAccess or EF.CardSecurity contains a CardInfo element.</td></tr><tr><td>PrivTerInfo</td><td>Use of PrivilegedTerminalInfo</td><td>EF.CardAccess or EF.CardSecurity contains a PrivilegedTerminalInfo element.</td></tr></table>

<!-- page: 20 -->

# 2.2.3 Algorithm Profiles

<table><tr><td>Profile-ID</td><td>Profile</td><td>Remark</td></tr><tr><td>DH</td><td>Diffie-Hellman</td><td>According to the EAC specification, the chip can support Diffie-Hellman or elliptic curve based Diffie-Hellman key agreement algorithms. Test cases which belong to the DH profile are only applicable if the DH algorithm is used.</td></tr><tr><td>ECDH</td><td>Elliptic Curve Diffie-Hellman</td><td>According to the EAC specification, the chip can support Diffie-Hellman or elliptic curve based Diffie-Hellman key agreement algorithms.Test cases which belong to the ECDH profile are only applicable if the elliptic curve based DH algorithm is used.</td></tr><tr><td>ECDSA</td><td>Elliptic curve algorithm</td><td>According to the EAC specification a chip is free to support either elliptic curve or RSA based keys. All tests which belong to the ECDSA profile MUST only be processed if the test object is personalized with elliptic curve based keys.</td></tr><tr><td>RSA</td><td>RSA algorithm</td><td>According to the EAC specification a chip is free to support either elliptic curve or RSA based keys. All tests which belong to the RSA profile MUST only be processed if the test object is personalized with RSA based keys.</td></tr></table>

# 2.2.4 Data Group Profiles

If there are any (optional) data groups that have to be present to perform the corresponding tests, theses data groups are mentioned separately.

<table><tr><td>Profile-ID</td><td>Profile</td><td>Remark</td></tr><tr><td>DGx</td><td>Data Group x</td><td>Data group x must be present on the card</td></tr></table>

# 2.3 Key pair definition

The certificate sets defined in chapter 2.4 are based on several asymmetric key pairs. In preparation to the tests, these key pairs have to be generated. The parameter used for these keys are depending on the initial CVCA private keys.

The initial CVCA root private keys SHOULD be provided by the ePassport vendor. It is also possible the ePassport vendor generates all keys and certificates on its own and passes it to the test operator for the tests.

There are separate CVCA roots for each terminal type. These CVCA roots have different key pairs.

For the key set 13 (CVCA_KEY_13, DV_KEY_13, IS_KEY_13) the algorithm for the cryptosystem migration MUST be used as defined in the ICS.

All key pairs MUST be generated independently, so it is not permitted to use the same key pair for all sets.

<table><tr><td>Key pair</td><td></td></tr><tr><td>CVCA_KEY_00</td><td>The key pair CV_KEY_00 is the public/private key for the initial CVCA root.</td></tr><tr><td>DV_KEY_01</td><td>Key pair of the test DV 01</td></tr><tr><td>IS_KEY_01</td><td>Key pair of the test IS 01</td></tr><tr><td>DV_KEY_02</td><td>Key pair of the test DV 02</td></tr></table>

<!-- page: 21 -->

<table><tr><td>IS KEY 02</td><td>Key pair of the test IS 02</td></tr><tr><td>DV_KEY_03</td><td>Key pair of the test DV 03</td></tr><tr><td>IS_KEY_03</td><td>Key pair of the test IS 03</td></tr><tr><td>DV_KEY_04</td><td>Key pair of the test DV 04</td></tr><tr><td>IS_KEY_04</td><td>Key pair of the test IS 04</td></tr><tr><td>DV_KEY_05</td><td>Key pair of the test DV 05</td></tr><tr><td>IS_KEY_05</td><td>Key pair of the test IS 05</td></tr><tr><td>DV_KEY_06</td><td>Key pair of the test DV 06</td></tr><tr><td>IS_KEY_06</td><td>Key pair of the test IS 06</td></tr><tr><td>CVCA_KEY_07</td><td>Key pair of the test CVCA 07</td></tr><tr><td>DV_KEY_07</td><td>Key pair of the test DV 07</td></tr><tr><td>IS_KEY_07</td><td>Key pair of the test IS 07</td></tr><tr><td>CVCA_KEY_08</td><td>Key pair of the test CVCA 08</td></tr><tr><td>CVCA_KEY_09</td><td>Key pair of the test CVCA 09</td></tr><tr><td>DV_KEY_09</td><td>Key pair of the test DV 09</td></tr><tr><td>CVCA_KEY_10</td><td>Key pair of the test CVCA 10</td></tr><tr><td>DV_KEY_10</td><td>Key pair of the test DV 10</td></tr><tr><td>IS_KEY_10</td><td>Key pair of the test IS 10</td></tr><tr><td>CVCA_KEY_11</td><td>Key pair of the test CVCA 11</td></tr><tr><td>DV_KEY_11</td><td>Key pair of the test DV 11</td></tr><tr><td>IS_KEY_11</td><td>Key pair of the test IS 11</td></tr><tr><td>DV_KEY_12</td><td>Key pair of the test DV 12</td></tr><tr><td>CVCA_KEY_13</td><td>Key pair of the test CVCA 13</td></tr><tr><td>DV_KEY_13</td><td>Key pair of the test DV 13</td></tr><tr><td>IS_KEY_13</td><td>Key pair of the test IS 13</td></tr><tr><td>DV_KEY_14a</td><td>Key pair of the test DV 14 (length equal to CVCA Key length)</td></tr><tr><td>DV_KEY_14b</td><td>Key pair of the test DV 14 (MUST be shorter than CVCA Key length)</td></tr><tr><td>IS_KEY_14a</td><td>Key pair of the test IS 14 (length equal to CVCA Key length)</td></tr><tr><td>IS_KEY_14b</td><td>Key pair of the test IS 14 (MUST be shorter than CVCA Key length)</td></tr><tr><td>DV_KEY_15</td><td>Key pair of the test DV 15</td></tr><tr><td>IS_KEY_15</td><td>Key pair of the test IS 15</td></tr><tr><td>DV_KEY_16</td><td>Key pair of the test DV 16</td></tr><tr><td>IS_KEY_16</td><td>Key pair of the test IS 16</td></tr><tr><td>CVCA_KEY_17</td><td>The key pair CVCA_KEY_17 is the public/private key for the AT CVCA root</td></tr><tr><td>DV_KEY_17</td><td>Key pair of the test DV 17</td></tr><tr><td>AT_KEY_17</td><td>Key pair of the test AT 17</td></tr><tr><td>DV_KEY_18</td><td>Key pair of the test DV 18</td></tr><tr><td>AT_KEY_18</td><td>Key pair of the test AT 18</td></tr><tr><td>DV_KEY_19</td><td>Key pair of the test DV 19</td></tr><tr><td>AT_KEY_19</td><td>Key pair of the test AT 19</td></tr></table>

<!-- page: 22 -->

<table><tr><td>DV KEY 20</td><td>Key pair of the test DV 20</td></tr><tr><td>AT KEY 20</td><td>Key pair of the test AT 20</td></tr><tr><td>DV KEY 21</td><td>Key pair of the test DV 21</td></tr><tr><td>AT KEY 21</td><td>Key pair of the test AT 21</td></tr><tr><td>DV KEY 22</td><td>Key pair of the test DV 22</td></tr><tr><td>AT KEY 22</td><td>Key pair of the test AT 22</td></tr><tr><td>AT CVCA KEY 23a</td><td>Key pair of the test AT CVCA 23a</td></tr><tr><td>AT CVCA KEY 23b</td><td>Key pair of the test AT CVCA 23b</td></tr><tr><td>DV KEY 23</td><td>Key pair of the test DV 23</td></tr><tr><td>DV KEY 24</td><td>Key pair of the test DV 24</td></tr><tr><td>AT KEY 24</td><td>Key pair of the test AT 24</td></tr><tr><td>DV KEY 25</td><td>deleted in version 1.00 RC</td></tr><tr><td>IS KEY 25</td><td>deleted in version 1.00 RC</td></tr><tr><td>DV KEY 26</td><td>deleted in version 1.00 RC</td></tr><tr><td>IS KEY 26</td><td>deleted in version 1.00 RC</td></tr><tr><td>DV KEY 27</td><td>deleted in version 1.1</td></tr><tr><td>IS KEY 27</td><td>deleted in version 1.1</td></tr><tr><td>DV KEY 28</td><td>deleted in version 1.1</td></tr><tr><td>IS KEY 28</td><td>deleted in version 1.1</td></tr><tr><td>DV KEY 30</td><td>Key pair of the test DV 30</td></tr><tr><td>AT KEY 30</td><td>Key pair of the test AT 30</td></tr><tr><td>DV KEY 31</td><td>Key pair of the test DV 31</td></tr><tr><td>AT KEY 31</td><td>Key pair of the test AT 31</td></tr></table>

# 2.4 Certificate specification

Since the advanced security mechanisms are using a certificate based authentication schema, it is necessary to provide a set of well prepared certificates in order to perform all tests.

This chapter defines the exact set of certificates referred in the tests. Besides the regular certificate chain, there is also the need for special encoded certificates.

The certificates are specified in two different ways. For provider of personalized passport samples, which do already have a preconfigured trust point based on their own CVCA key pair, the chapters below defines a set of certificates relative to the effective date (CVCA $ _{eff} $ ) and expiration date(CVCA $ _{exp} $ ) of the given CVCA. The time span between CVCA $ _{eff} $  and CVCA $ _{exp} $  MUST be at least two month to allow proper adoption of the certificate time scheme defined below. The “current date” of the provided sample MUST be set to CVCA $ _{eff} $  before the tests are started. The CVCA MUST NOT restrict authorization in any way, i.e. its Certificate Holder Authorization contains all rights. The provider of the sample or the test laboratory has to generate the corresponding certificate according to this specification based on the CVCA data.

There are separate CVCA roots for each terminal type, but they all SHOULD have equal effective and expiration dates.

If no preconfigured key pair is available or if the production process allows the use of an externally defined CVCA, a certificate set can be used which is defined as a “worked example” by this specification. This set is

<!-- page: 23 -->

provided for ECDSA, RSA and RSAPSS based certificates and is defined in a full binary form with fixed keys and dates. It also includes a definition for an initial CVCA key pair and its effective and expiry dates.

## 2.4.1 Certificate Set 1

The certificate set consist of a regular certificate chain (DV -> IS) which is used for the positive tests regarding the certificate verification. Furthermore it contains variants of the original DV certificate to simulate a variety of certificate coding issues (missing elements, badly encoded dates ...).

2.4.1.1 DV_CERT_1

<table><tr><td>ID</td><td>DV_CERT_1</td></tr><tr><td>Purpose</td><td>This certificate is a regular DV certificate, which validity period starts at the effective date of the CVCA and expires after one month.</td></tr><tr><td>Version</td><td>1.11</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_I_1, Test case EAC2_ISO7816_I_2, Test case EAC2_ISO7816_I_3, Test case EAC2_ISO7816_I_4, Test case EAC2_ISO7816_I_5, Test case EAC2_ISO7816_I_6, Test case EAC2_ISO7816_I_7, Test case EAC2_ISO7816_I_8, Test case EAC2_ISO7816_I_9, Test case EAC2_ISO7816_I_10, Test case EAC2_ISO7816_I_11, Test case EAC2_ISO7816_I_12, Test case EAC2_ISO7816_I_13, Test case EAC2_ISO7816_I_14, Test case EAC2_ISO7816_I_15, Test case EAC2_ISO7816_I_16, Test case EAC2_ISO7816_J_1, Test case EAC2_ISO7816_J_2, Test case EAC2_ISO7816_J_3, Test case EAC2_ISO7816_J_4, Test case EAC2_ISO7816_J_5, Test case EAC2_ISO7816_J_12, Test case EAC2_ISO7816_J_14, Test case EAC2_ISO7816_J_15, Test case EAC2_ISO7816_J_16, Test case EAC2_ISO7816_J_20, Test case EAC2_ISO7816_J_23, Test case EAC2_ISO7816_J_24, Test case EAC2_ISO7816_J_25, Test case EAC2_ISO7816_J_26, Test case EAC2_ISO7816_J_27, Test case EAC2_ISO7816_J_28, Test case EAC2_ISO7816_J_29, Test case EAC2_ISO7816_J_30, Test case EAC2_ISO7816_J_31, Test case EAC2_ISO7816_J_32, Test case EAC2_ISO7816_J_33, Test case EAC2_ISO7816_J_34, Test case EAC2_ISO7816_J_35, Test case EAC2_ISO7816_J_36, Test case EAC2_ISO7816_J_37, Test case EAC2_ISO7816_J_38, Test case EAC2_ISO7816_J_39, Test case EAC2_ISO7816_K_1, Test case EAC2_ISO7816_K_2, Test case EAC2_ISO7816_K_3, Test case EAC2_ISO7816_K_4, Test case EAC2_ISO7816_K_6, Test case EAC2_ISO7816_K_7, Test case EAC2_ISO7816_K_8, Test case EAC2_ISO7816_K_9, Test case EAC2_ISO7816_K_10, Test case EAC2_ISO7816_K_11, Test case EAC2_ISO7816_K_12, Test case EAC2_ISO7816_K_14, Test case EAC2_ISO7816_L_9, Test case EAC2_ISO7816_L_10, Test case EAC2_ISO7816_L_11, Test case EAC2_ISO7816_L_12
The DV_CERT_1 SHOULD also be used for all other test cases that rely on an established EAC session to access DG3 and DG4 of ePassports.</td></tr><tr><td>Content definition</td><td>7F 21 aa7F 4E bb5F 29 01 0042 cc dd</td></tr></table>

<!-- page: 24 -->

<table><tr><td></td><td colspan="2"><pre><code>7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 835F 25 06 gg5F 24 06 hh5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certification Holder Referencenyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatethh is the placeholder for the BCD encoded expiration date of the certificatiei is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification AuthorityReference</td><td>As defined by the CVCA</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE001</td></tr><tr><td>Certificate Holder Authorization</td><td>domestic DV, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV_KEY_01</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pairCVCA_KEY_00</td></tr></table>

# 2.4.1.2 DV_CERT_1a

<table><tr><td>ID</td><td>DV_CERT_1a</td></tr><tr><td>Purpose</td><td>This certificate is similar to DV_CERT_1, but does not contain a Certificate Holder Authorization</td></tr><tr><td>Version</td><td>1.11</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_J_6</td></tr><tr><td>Content definition</td><td>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy5F 25 06 gg5F 24 06 hh5F 37 ii jj</td></tr></table>

<!-- page: 25 -->

<table><tr><td></td><td colspan="2">aa is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification Authority Reference</td><td colspan="2">As defined by the CVCA</td></tr><tr><td>Certificate Holder Reference</td><td colspan="2">DETESTDVDE001</td></tr><tr><td>Certificate Holder Authorization</td><td colspan="2">absent</td></tr><tr><td>Certificate effective date</td><td colspan="2">CVCAeff</td></tr><tr><td>Certificate expiration date</td><td colspan="2">CVCAeff+ 1 month</td></tr><tr><td>Public Key reference</td><td colspan="2">Public key of key pair DV_KEY_01</td></tr><tr><td>Signing Key reference</td><td colspan="2">Signed with the private key of key pair CVCA_KEY_00</td></tr></table>

# 2.4.1.3 DV_CERT_1b

<table><tr><td>ID</td><td>DV_CERT_1b</td></tr><tr><td>Purpose</td><td>This certificate is similar to DV_CERT_1, but does not contain a Certificate Effective Date</td></tr><tr><td>Version</td><td>1.11</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_J_7</td></tr><tr><td>Content definition</td><td><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 835F 24 06 hh5F 37 ii</code></pre> jjjaa is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate's public key,ff is the placeholder for the certificate's public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referenceny is the placeholder for the Certificate Holder Reference (xx bytes)</td></tr></table>

<!-- page: 26 -->

<table><tr><td></td><td colspan="2">hh is the placeholder for the BCD encoded expiration date of the certificate ii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification Authority Reference</td><td>As defined by the CVCA</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE001</td></tr><tr><td>Certificate Holder Authorization</td><td>domestic DV, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>absent</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV_KEY_01</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA_KEY_00</td></tr></table>

# 2.4.1.4 DV_CERT_1c

<table><tr><td>ID</td><td colspan="2">DV_CERT_1c</td></tr><tr><td>Purpose</td><td colspan="2">This certificate is similar to DV_CERT_1, but does not contain a Certificate Expiration Date</td></tr><tr><td>Version</td><td colspan="2">1.11</td></tr><tr><td>Referred by</td><td colspan="2">Test case EAC2_ISO7816_J_8</td></tr><tr><td>Content definition</td><td colspan="2"><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 835F 25 06 gg5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referenceny is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="4">Parameter</td><td>Certification AuthorityReference</td><td>As defined by the CVCA</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE001</td></tr><tr><td>Certificate Holder Authorization</td><td>domestic DV, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr></table>

<!-- page: 27 -->

<table><tr><td rowspan="3"></td><td>Certificate expiration date</td><td>absent</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV_KEY_01</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA_KEY_00</td></tr></table>

2.4.1.5 DV_CERT_1d

<table><tr><td>ID</td><td colspan="2">DV CERT 1d</td></tr><tr><td>Purpose</td><td colspan="2">This certificate is similar to DV_CERT_1, but contains a badly encoded Certificate Effective Date (Invalid BCD encoding)</td></tr><tr><td>Version</td><td colspan="2">1.11</td></tr><tr><td>Referred by</td><td colspan="2">Test case EAC2_ISO7816_J_9</td></tr><tr><td>Content definition</td><td colspan="2">7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 835F 25 06 0A 0B 0C 0D 0E 0F5F 24 06 hh5F 37 ii jj</td></tr><tr><td rowspan="2">Parameter</td><td>Certification Authority Reference</td><td>As defined by the CVCA</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE001</td></tr><tr><td></td><td>Certificate Holder Authorization</td><td>domestic DV, DG 3, DG 4</td></tr><tr><td></td><td>Certificate effective date</td><td><pre><code>0A 0B 0C 0D 0E 0F</code></pre> (invalid BCD encoding)</td></tr><tr><td></td><td>Certificate expiration date</td><td>CVCAeff+ 1 month</td></tr><tr><td></td><td>Public Key reference</td><td>Public key of key pair DV_KEY_01</td></tr><tr><td></td><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA_KEY_00</td></tr></table>

# 2.4.1.6 DV_CERT_1e

<table><tr><td>ID</td><td>DV_CERT_1e</td></tr></table>

<!-- page: 28 -->

<table><tr><td>Purpose</td><td colspan="2">This certificate is similar to DV_CERT_1, but contains a badly encoded Certificate Expiration Date(Invalid BCD encoding)</td></tr><tr><td>Version</td><td colspan="2">1.11</td></tr><tr><td>Referred by</td><td colspan="2">Test case EAC2_ISO7816_J_10</td></tr><tr><td>Content definition</td><td colspan="2"><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 835F 25 06 gg5F 24 06 0A 0B 0C 0D 0E 0F5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate's public key,ff is the placeholder for the certificate's public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification AuthorityReference</td><td>As defined by the CVCA</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE001</td></tr><tr><td>Certificate Holder Authorization</td><td>domestic DV, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td>Certificate expiration date</td><td><pre><code>0A 0B 0C 0D 0E 0F</code></pre> (invalid BCD encoding)</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV_KEY_01</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA_KEY_00</td></tr></table>

# 2.4.1.7 DV_CERT_1f

<table><tr><td>ID</td><td>DV_CERT_1f</td></tr><tr><td>Purpose</td><td>This certificate is similar to DV_CERT_1, but contains a badly encoded Certificate Effective Date (Invalid Gregorian date)</td></tr><tr><td>Version</td><td>1.11</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_J_17</td></tr><tr><td>Content definition</td><td>7F 21 aa7F 4E bb5F 29 01 00</td></tr></table>

<!-- page: 29 -->

<table><tr><td></td><td colspan="2"><pre><code>42 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 835F 25 06 gg5F 24 06 hh5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencenyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification Authority Reference</td><td>As defined by the CVCA</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE001</td></tr><tr><td>Certificate Holder Authorization</td><td>domestic DV, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>The month and the year used as defined by the CVCAeff and the day is always set to the \( 32^{nd} \) so that it becomes an invalid Gregorian date.</td></tr><tr><td>Certificate expiration date</td><td>CVCAexp</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV KEY 01</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA KEY 00</td></tr></table>

# 2.4.1.8 DV_CERT_1g

<table><tr><td>ID</td><td>DV_CERT_1g</td></tr><tr><td>Purpose</td><td>This certificate is similar to DV_CERT_1, but contains a badly encoded Certificate Expiration Date (Invalid Gregorian date)</td></tr><tr><td>Version</td><td>1.11</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_J_18</td></tr><tr><td>Content definition</td><td>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 83</td></tr></table>

<!-- page: 30 -->

<table><tr><td></td><td colspan="2"><pre><code>5F 25 06 gg5F 24 06 hh5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification Authority Reference</td><td>As defined by the CVCA</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE001</td></tr><tr><td>Certificate Holder Authorization</td><td>domestic DV, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td>Certificate expiration date</td><td>The month and the year used as defined by the CVCAeff and the day is always set to the 32ndso that it becomes an invalid Gregorian date.</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV_KEY_01</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA_KEY_00</td></tr></table>

# 2.4.1.9 DV_CERT_1h

<table><tr><td>ID</td><td>DV_CERT_1h</td></tr><tr><td>Purpose</td><td>This certificate is similar to DV_CERT_1, but contains a Certificate Expiration Date BEFORE the Certificate Effective Date</td></tr><tr><td>Version</td><td>1.11</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_J_19</td></tr><tr><td>Content definition</td><td>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 835F 25 06 gg5F 24 06 hh5F 37 ii jj</td></tr></table>

<!-- page: 31 -->

<table><tr><td></td><td colspan="2">aa is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification Authority Reference</td><td>As defined by the CVCA</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE001</td></tr><tr><td>Certificate Holder Authorization</td><td>domestic DV, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>CVCAeff+ 1 day</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV KEY 01</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA KEY 00</td></tr></table>

# 2.4.1.10 DV_CERT_1i

<table><tr><td>ID</td><td>DV_CERT_1i</td></tr><tr><td>Purpose</td><td>This certificate is similar to DV_CERT_1, but contains a Certificate Holder Authorization with an invalid combination of OID (&lt;id-AT&gt;) and discretionary data object (structured like a relative authorization bit map for an IS)</td></tr><tr><td>Version</td><td>1.11</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_J_21</td></tr><tr><td>Content definition</td><td>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 02 53 01 835F 25 06 gg5F 24 06 hh5F 37 ii jj</td></tr><tr><td></td><td>aa is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),</td></tr></table>

<!-- page: 32 -->

<table><tr><td></td><td colspan="2">xx is the encoded length of the Certificate Holder Referenceyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification Authority Reference</td><td>As defined by the CVCA</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE001</td></tr><tr><td>Certificate Holder Authorization</td><td>domestic DV, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV_ KEY_01</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA_KEY_00</td></tr></table>

# 2.4.1.11 DV_CERT_1j

<table><tr><td>ID</td><td>DV_CERT_1j</td></tr><tr><td>Purpose</td><td>This certificate is similar to DV_CERT_1, but contains a Public Key with an invalid OID</td></tr><tr><td>Version</td><td>1.12</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_J_22</td></tr><tr><td>Content definition</td><td><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee fF5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 835F 25 06 gg5F 24 06 hh5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatethh is the placeholder for the BCD encoded expiration date of the certificatii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr></table>

<!-- page: 33 -->

<table><tr><td rowspan="8">Parameter</td><td>Certification Authority Reference</td><td>As defined by the CVCA</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE001</td></tr><tr><td>Certificate Public Key</td><td>Bad OID (Use 0.4.0.127.0.7.2.2.2.5.1)</td></tr><tr><td>Certificate Holder Authorization</td><td>domestic DV, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>\( CVCA_{eff} \)</td></tr><tr><td>Certificate expiration date</td><td>\( CVCA_{eff} + 1 \text{ month} \)</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV KEY 01</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA KEY 00</td></tr></table>

# 2.4.1.12 IS_CERT_1

<table><tr><td>ID</td><td>IS_CERT_1</td></tr><tr><td>Purpose</td><td>This certificate is a regular IS certificate, which is issued by the DV_CERT_1</td></tr><tr><td>Version</td><td>1.11</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_I_1, Test case EAC2_ISO7816_I_2, Test case EAC2_ISO7816_I_3, Test case EAC2_ISO7816_I_4, Test case EAC2_ISO7816_I_5, Test case EAC2_ISO7816_I_6, Test case EAC2_ISO7816_I_7, Test case EAC2_ISO7816_I_8, Test case EAC2_ISO7816_I_9, Test case EAC2_ISO7816_I_10, Test case EAC2_ISO7816_I_12, Test case EAC2_ISO7816_I_13, Test case EAC2_ISO7816_I_14, Test case EAC2_ISO7816_I_15, Test case EAC2_ISO7816_I_16, Test case EAC2_ISO7816_J_1, Test case EAC2_ISO7816_J_2, Test case EAC2_ISO7816_J_3, Test case EAC2_ISO7816_J_4, Test case EAC2_ISO7816_J_5, Test case EAC2_ISO7816_J_6, Test case EAC2_ISO7816_J_7, Test case EAC2_ISO7816_J_8, Test case EAC2_ISO7816_J_9, Test case EAC2_ISO7816_J_10, Test case EAC2_ISO7816_J_15, Test case EAC2_ISO7816_J_16, Test case EAC2_ISO7816_J_17, Test case EAC2_ISO7816_J_18, Test case EAC2_ISO7816_J_19, Test case EAC2_ISO7816_J_20, Test case EAC2_ISO7816_J_21, Test case EAC2_ISO7816_J_22, Test case EAC2_ISO7816_K_1, Test case EAC2_ISO7816_K_2, Test case EAC2_ISO7816_K_3, Test case EAC2_ISO7816_K_6, Test case EAC2_ISO7816_K_7, Test case EAC2_ISO7816_K_8, Test case EAC2_ISO7816_K_9, Test case EAC2_ISO7816_K_10, Test case EAC2_ISO7816_K_11, Test case EAC2_ISO7816_K_12, Test case EAC2_ISO7816_K_14, Test case EAC2_ISO7816_L_9, Test case EAC2_ISO7816_L_10, Test case EAC2_ISO7816_L_11, Test case EAC2_ISO7816_L_12</td></tr><tr><td>Content definition</td><td>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 035F 25 06 gg5F 24 06 hh</td></tr></table>

<!-- page: 34 -->

<table><tr><td></td><td colspan="2">5F 37 ii jjaa is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificatii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="5">Parameter</td><td>Certification AuthorityReference</td><td>DETESTDVDE001</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTISDE001</td></tr><tr><td>Certificate Holder Authorization</td><td>IS, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 14 days</td></tr><tr><td></td><td>Public Key reference</td><td>Public key of key pair IS_KEY_01</td></tr><tr><td></td><td>Signing Key reference</td><td>Signed with the private key of key pair DV_KEY_01</td></tr></table>

# 2.4.2 Certificate Set 2

This certificate set contains certificates which are used to verify the behavior of ePassports in respect to foreign IS certificates.

2.4.2.1 DV_CERT_2

<table><tr><td>ID</td><td>DV_CERT_2</td></tr><tr><td>Purpose</td><td>This certificate is a regular foreign DV certificate, which validity period starts at the effective date of the CVCA and expires after one month.</td></tr><tr><td>Version</td><td>1.11</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_J_11</td></tr><tr><td>Content definition</td><td>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 435F 25 06 gg5F 24 06 hh5F 37 ii jj</td></tr></table>

<!-- page: 35 -->

<table><tr><td></td><td colspan="2">aa is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencenyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification Authority Reference</td><td>As defined by the CVCA</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE002</td></tr><tr><td>Certificate Holder Authorization</td><td>foreign DV, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV_KEY_02</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA_KEY_00</td></tr></table>

# 2.4.2.2 IS_CERT_2a

<table><tr><td>ID</td><td>IS_CERT_2a</td></tr><tr><td>Purpose</td><td>This certificate is a regular IS certificate, which is issued by the DV_CERT_2. It has an advanced effective date. (Beyond the expiration date of IS_CERT_2b).</td></tr><tr><td>Version</td><td>1.11</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_J_11</td></tr><tr><td>Content definition</td><td>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 035F 25 06 gg5F 24 06 hh5F 37 ii jj</td></tr><tr><td></td><td>aa is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),</td></tr></table>

<!-- page: 36 -->

<table><tr><td></td><td colspan="2">xx is the encoded length of the Certificate Holder Referenceyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification Authority Reference</td><td>DETESTDVDE002</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTISDE002</td></tr><tr><td>Certificate Holder Authorization</td><td>IS, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>CVCAeff+ 14 days</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair IS KEY 02</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair DV KEY 02</td></tr></table>

# 2.4.2.3 IS_CERT_2b

<table><tr><td>ID</td><td>IS_CERT_2b</td></tr><tr><td>Purpose</td><td>This certificate is a regular IS certificate, which is issued by the DV_CERT_2. It has an expiration date BEFORE the effective date of IS_CERT_2a.</td></tr><tr><td>Version</td><td>1.11</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_J_11</td></tr><tr><td>Content definition</td><td><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee fF5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 035F 25 06 gg5F 24 06 hh5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencenyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatethh is the placeholder for the BCD encoded expiration date of the certificatii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr></table>

<!-- page: 37 -->

<table><tr><td rowspan="7">Parameter</td><td>Certification Authority Reference</td><td>DETESTDVDE002</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTISDE002</td></tr><tr><td>Certificate Holder Authorization</td><td>IS, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 13 days</td></tr><tr><td>Public Key reference</td><td>Public key of key pair IS_KEY_02</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair DV_KEY_02</td></tr></table>

# 2.4.3 Certificate Set 3

The certificate set follows a certification scheme where the DV permits full access to data group 3 and 4 while the IS certificate restricts the access to specific data group.

## 2.4.3.1 DV_CERT_3

<table><tr><td>ID</td><td>DV_CERT_3</td></tr><tr><td>Purpose</td><td>This certificate is a regular DV certificate, with access rights for both data group 3 and 4.</td></tr><tr><td>Version</td><td>1.11</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_L_1, Test case EAC2_ISO7816_L_2, Test case EAC2_ISO7816_L_3, Test case EAC2_ISO7816_L_4, Test case EAC2_ISO7816_O_1, Test case EAC2_ISO7816_O_2</td></tr><tr><td>Content definition</td><td><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 835F 25 06</code></pre> gh5F 24 06 hh5F 37 ii jjaa is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr></table>

<!-- page: 38 -->

<table><tr><td rowspan="7">Parameter</td><td>Certification Authority Reference</td><td>As defined by the CVCA</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE003</td></tr><tr><td>Certificate Holder Authorization</td><td>domestic DV, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>\( CVCA_{eff} \)</td></tr><tr><td>Certificate expiration date</td><td>\( CVCA_{eff} + 1 \text{ month} \)</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV_KEY_03</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA_KEY_00</td></tr></table>

# 2.4.3.2 DV_CERT_3a

<table><tr><td>ID</td><td colspan="2">DV_CERT_3a</td></tr><tr><td>Purpose</td><td colspan="2">This certificate is a regular DV certificate, with access rights for both data group 3 and 4. It is a copy of DV_CERT_3 with the exception that all RFU bits within CHAT are set to 1.</td></tr><tr><td>Version</td><td colspan="2">EAC2_1.0</td></tr><tr><td>Referred by</td><td colspan="2">Test case EAC2_ISO7816_L_35</td></tr><tr><td>Content definition</td><td colspan="2"><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 BF5F 25 06 gg5F 24 06 hh5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate's public key,ff is the placeholder for the certificate's public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencenyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="4">Parameter</td><td>Certification AuthorityReference</td><td>As defined by the CVCA</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE003</td></tr><tr><td>Certificate Holder Authorization</td><td>domestic DV, DG 3, DG 4, RFU=1</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr></table>

<!-- page: 39 -->

<table><tr><td rowspan="3"></td><td>Certificate expiration date</td><td>\( CVCA_{eff} + 1 \) month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV_KEY_03</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA_KEY_00</td></tr></table>

# 2.4.3.3 IS_CERT_3a

<table><tr><td>ID</td><td colspan="2">IS CERT 3a</td></tr><tr><td>Purpose</td><td colspan="2">This certificate is a regular IS certificate, which is issued by the DV_CERT_3. It encodes access rights for data group 3 only.</td></tr><tr><td>Version</td><td colspan="2">1.11</td></tr><tr><td>Referred by</td><td colspan="2">Test case EAC2_ISO7816_K_13, Test case EAC2_ISO7816_K_14, Test case EAC2_ISO7816_K_15, Test case EAC2_ISO7816_L_1, Test case EAC2_ISO7816_L_2, Test case EAC2_ISO7816_M_6, Test case EAC2_ISO7816_O_1</td></tr><tr><td>Content definition</td><td colspan="2"><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 015F 25 06 gg5F 24 06 hh5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referenceny is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification AuthorityReference</td><td>DETESTDVDE003</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTISDE003</td></tr><tr><td>Certificate Holder Authorization</td><td>IS, DG 3</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair IS_KEY_03</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair DV_KEY_03</td></tr></table>

<!-- page: 40 -->

2.4.3.4 IS_CERT_3b

<table><tr><td>ID</td><td colspan="2">IS_CERT_3b</td></tr><tr><td>Purpose</td><td colspan="2">This certificate is a regular IS certificate, which is issued by the DV_CERT_3. It encodes access rights for data group 4 only.</td></tr><tr><td>Version</td><td colspan="2">1.11</td></tr><tr><td>Referred by</td><td colspan="2"></td></tr><tr><td>Content definition</td><td colspan="2">7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 025F 25 06 gg5F 24 06 hh5F 37 ii jj</td></tr><tr><td></td><td colspan="2">aa is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification AuthorityReference</td><td>DETESTDVDE003</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTISDE003</td></tr><tr><td>Certificate Holder Authorization</td><td>IS, DG 4</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair IS_KEY_03</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair DV_KEY_03</td></tr></table>

# 2.4.3.5 IS_CERT_3c

<table><tr><td>ID</td><td>IS_CERT_3c</td></tr><tr><td>Purpose</td><td>This certificate is a regular IS certificate, which is issued by the DV_CERT_3. It encodes access rights for data group 3 only. It is a copy of IS_CERT_3a with the exception that all RFU bits within CHAT are set to 1.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr></table>

<!-- page: 41 -->

<table><tr><td>Referred by</td><td colspan="2">Test case EAC2 ISO7816 L 35</td></tr><tr><td>Content definition</td><td colspan="2"><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 3D5F 25 06 gg5F 24 06 hh5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referenceny is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatethh is the placeholder for the BCD encoded expiration date of the certificatii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification AuthorityReference</td><td>DETESTDVDE003</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTISDE003</td></tr><tr><td>Certificate Holder Authorization</td><td>IS, DG 3, RFU=1</td></tr><tr><td>Certificate effective date</td><td>CVC\( _{Aeff} \)</td></tr><tr><td>Certificate expiration date</td><td>CVC\( _{Aeff} \)+ 1 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair IS KEY 03</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pairDV KEY 03</td></tr></table>

# 2.4.4 Certificate Set 4

The certificate set follows a certification scheme where the DV permits only access to data group 3 while the IS certificate permits full access to data group 3 and 4.

## 2.4.4.1 DV_CERT_4

<table><tr><td>ID</td><td>DV_CERT_4</td></tr><tr><td>Purpose</td><td>This certificate is a regular DV certificate, with access rights for group 3 only.</td></tr><tr><td>Version</td><td>1.11</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_L_5, Test case EAC2_ISO7816_L_6, Test case EAC2_ISO7816_O_3</td></tr></table>

<!-- page: 42 -->

<table><tr><td>Content definition</td><td colspan="2"><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 815F 25 06 gg5F 24 06 hh5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate's public key,ff is the placeholder for the certificate's public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referenceny is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification AuthorityReference</td><td>As defined by the CVCA</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE004</td></tr><tr><td>Certificate Holder Authorization</td><td>domestic DV, DG 3</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV KEY 04</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA KEY 00</td></tr></table>

# 2.4.4.2 IS_CERT_4

<table><tr><td>ID</td><td>IS_CERT_4</td></tr><tr><td>Purpose</td><td>This certificate is a regular IS certificate, which is issued by the DV_CERT_4. It encodes access rights for data group 3 and data group 4.</td></tr><tr><td>Version</td><td>1.11</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_L_5, Test case EAC2_ISO7816_L_6, Test case EAC2_ISO7816_O_3</td></tr><tr><td>Content definition</td><td>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy</td></tr></table>

<!-- page: 43 -->

<table><tr><td></td><td colspan="2"><pre><code>7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 035F 25 06 gg5F 24 06 hh5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff&#x27;is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencenyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification Authority Reference</td><td>DETESTDVDE004</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTISDE004</td></tr><tr><td>Certificate Holder Authorization</td><td>IS, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair IS KEY 04</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair DV KEY 04</td></tr></table>

# 2.4.5 Certificate Set 5

The certificate set follows a certification scheme where the DV permits only access to data group 4 while the IS certificate permits full access to data group 3 and 4.

## 2.4.5.1 DV_CERT_5

<table><tr><td>ID</td><td>DV_CERT_5</td></tr><tr><td>Purpose</td><td>This certificate is a regular DV certificate, with access rights for group 4 only.</td></tr><tr><td>Version</td><td>1.11</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_L_7, Test case EAC2_ISO7816_L_8, Test case EAC2_ISO7816_O_4</td></tr><tr><td>Content definition</td><td>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 82</td></tr></table>

<!-- page: 44 -->

<table><tr><td></td><td><pre><code>5F 25 06 gg5F 24 06 hh5F 37 ii</code></pre> jjjaa is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencenyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification AuthorityReference</td><td>As defined by the CVCA</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE005</td></tr><tr><td>Certificate Holder Authorization</td><td>domestic DV, DG 4</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV KEY 05</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA KEY 00</td></tr></table>

# 2.4.5.2 IS_CERT_5

<table><tr><td>ID</td><td>IS_CERT_5</td></tr><tr><td>Purpose</td><td>This certificate is a regular IS certificate, which is issued by the DV_CERT_5. It encodes access rights for data group 3 and data group 4.</td></tr><tr><td>Version</td><td>1.11</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_L_7, Test case EAC2_ISO7816_L_8, Test case EAC2_ISO7816_O_4</td></tr><tr><td>Content definition</td><td><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 035F 25 06 gg5F 24 06 hh5F 37 ii</code></pre> jjjaa is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body object</td></tr></table>

<!-- page: 45 -->

<table><tr><td></td><td colspan="2">cc is the encoded length of the Certification Authority Reference dd is the placeholder for the Certification Authority Reference (cc bytes) ee is the encoded length of the certificate&#x27;s public key, ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes), xx is the encoded length of the Certificate Holder Reference yy is the placeholder for the Certificate Holder Reference (xx bytes) gg is the placeholder for the BCD encoded effective date of the certificate hh is the placeholder for the BCD encoded expiration date of the certificate ii is the encoded length of the certificates signature object, jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification Authority Reference</td><td>DETESTDVDE005</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTISDE005</td></tr><tr><td>Certificate Holder Authorization</td><td>IS, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair IS KEY_05</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair DV_KEY_05</td></tr></table>

# 2.4.6 Certificate Set 6

This certificate set contains certificate which have different effective and expiration dates to test the ePassports behavior in respect to the update of the effective date and with expired certificates.

## 2.4.6.1 DV_CERT_6

<table><tr><td>ID</td><td>DV_CERT_6</td></tr><tr><td>Purpose</td><td>This certificate is a domestic DV certificate, which validity period starts at the effective date of the CVCA and expires after one month.</td></tr><tr><td>Version</td><td>1.11</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_M_1, Test case EAC2_ISO7816_M_2</td></tr><tr><td>Content definition</td><td><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 835F 25 06 gg5F 24 06 hh5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)</td></tr></table>

<!-- page: 46 -->

<table><tr><td></td><td colspan="2">ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatethh is the placeholder for the BCD encoded expiration date of the certificatii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification AuthorityReference</td><td>As defined by the CVCA</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE006</td></tr><tr><td>Certificate Holder Authorization</td><td>domestic DV, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV_KEY_06</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pairCVCA_KEY_00</td></tr></table>

# 2.4.6.2 DV_CERT_6a

<table><tr><td>ID</td><td>DV_CERT_6a</td></tr><tr><td>Purpose</td><td>This DV certificate is similar to DV_CERT_6, but the certificate effective date is beyond the DV_CERT_6 expiration date.</td></tr><tr><td>Version</td><td>1.11</td></tr><tr><td>Referred by</td><td>Test case EAC2 ISO7816_M 2</td></tr><tr><td>Content definition</td><td>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 835F 25 06 gg5F 24 06 hh5F 37 ii jj</td></tr><tr><td></td><td>aa is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objctcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referency is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,</td></tr></table>

<!-- page: 47 -->

<table><tr><td></td><td colspan="2">jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification Authority Reference</td><td>As defined by the CVCA</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE006</td></tr><tr><td>Certificate Holder Authorization</td><td>domestic DV, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>\( CVCA_{eff} + 1 \text{ month} + 1 \text{ day} \)</td></tr><tr><td>Certificate expiration date</td><td>\( CVCA_{eff} + 2 \text{ month} \)</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV KEY 06</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA KEY 00</td></tr></table>

# 2.4.6.3 IS_CERT_6a

<table><tr><td>ID</td><td colspan="2">IS_CERT_6a</td></tr><tr><td>Purpose</td><td colspan="2">This certificate is a regular IS certificate, which is issued by the DV_CERT_6. This IS certificate has an advanced effective date. (Beyond the expiration date of IS_CERT_6b)</td></tr><tr><td>Version</td><td colspan="2">1.11</td></tr><tr><td>Referred by</td><td colspan="2">Test case EAC2_ISO7816_M_1</td></tr><tr><td>Content definition</td><td colspan="2"><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 035F 25 06 gg5F 24 06 hh5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencenyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificathh is the placeholder for the BCD encoded expiration date of the certificatiei is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="3">Parameter</td><td>Certification AuthorityReference</td><td>DETESTDVDE006</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTISDE006</td></tr><tr><td>Certificate Holder Authorization</td><td>IS, DG 3, DG 4</td></tr></table>

<!-- page: 48 -->

<table><tr><td rowspan="4"></td><td>Certificate effective date</td><td>\( CVCA_{eff} + 14 \) days</td></tr><tr><td>Certificate expiration date</td><td>\( CVCA_{eff} + 1 \) month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair IS_KEY_06</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair DV_KEY_06</td></tr></table>

2.4.6.4 IS_CERT_6b

<table><tr><td>ID</td><td colspan="2">IS_CERT_6b</td></tr><tr><td>Purpose</td><td colspan="2">This certificate is a regular IS certificate, which is issued by the DV_CERT_6. This IS certificate has an expiration date BEFORE the effective date of IS_CERT_6a.</td></tr><tr><td>Version</td><td colspan="2">1.11</td></tr><tr><td>Referred by</td><td colspan="2">Test case EAC2_ISO7816_M_1</td></tr><tr><td>Content definition</td><td colspan="2"><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee fF5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 035F 25 06 gg5F 24 06 hh5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Refereneyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatethh is the placeholder for the BCD encoded expiration date of the certificatii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification AuthorityReference</td><td>DETESTDVDE006</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTISDE006</td></tr><tr><td>Certificate Holder Authorization</td><td>IS, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 13 days</td></tr><tr><td>Public Key reference</td><td>Public key of key pair IS_KEY_06</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pairDV_KEY_06</td></tr></table>

<!-- page: 49 -->

# 2.4.7 Certificate Set 7

This certificate set defines a link certificate used for the tests about the trust point update mechanism.

## 2.4.7.1 LINK_CERT_7

Note for ECDSA profile: Since the cryptographic mechanism is not changed by this link certificate it must be stated by the vendor of the test sample if the domain parameters should be included in this certificate (see ICS A).

<table><tr><td>ID</td><td colspan="2">LINK_CERT_7</td></tr><tr><td>Purpose</td><td colspan="2">This certificate is a link certificate, which validity period starts one day before the original CVCA certificate expires.</td></tr><tr><td>Version</td><td colspan="2">1.11</td></tr><tr><td>Referred by</td><td colspan="2">Test case EAC2 ISO7816_M_3</td></tr><tr><td>Content definition</td><td colspan="2"><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 C35F 25 06 gg5F 24 06</code></pre> hhoptional: 65 vv ww5F 37 ii jjaa is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencenyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatethh is the placeholder for the BCD encoded expiration date of the certificatii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)vv is the encoded length of the certificate extension,ww is the placeholder for the certificate extension (vv bytes)</td></tr><tr><td rowspan="6">Parameter</td><td>Certification AuthorityReference</td><td>As defined by the CVCA</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTLINKDE007</td></tr><tr><td>Certificate Holder Authorization</td><td>CVCA, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>CVCAexp- 1 day</td></tr><tr><td>Certificate expiration date</td><td>CVCAexp+ 2 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair CVCA_KEY_07</td></tr></table>

<!-- page: 50 -->

<table><tr><td rowspan="2"></td><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA_KEY_00</td></tr><tr><td>Certificate Extension</td><td>As defined by the CVCA</td></tr></table>

# 2.4.7.2 DV_CERT_7a

<table><tr><td>ID</td><td colspan="2">DV CERT 7a</td></tr><tr><td>Purpose</td><td colspan="2">This certificate is a domestic DV certificate, which was issued by the original CVCA.</td></tr><tr><td>Version</td><td colspan="2">1.11</td></tr><tr><td>Referred by</td><td colspan="2">Test case EAC2 ISO7816 M 3</td></tr><tr><td>Content definition</td><td colspan="2">7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 835F 25 06 gg5F 24 06 hh5F 37 ii jj</td></tr><tr><td>Parameter</td><td>Certification Authority Reference</td><td>As defined by the original CVCA</td></tr><tr><td></td><td>Certificate Holder Reference</td><td>DETESTDVDE007</td></tr><tr><td></td><td>Certificate Holder Authorization</td><td>domestic DV, DG 3, DG 4</td></tr><tr><td></td><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td></td><td>Certificate expiration date</td><td>CVCAexp</td></tr><tr><td></td><td>Public Key reference</td><td>Public key of key pair DV_KEY_07</td></tr><tr><td></td><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA_KEY_00</td></tr></table>

# 2.4.7.3 DV_CERT_7b

<table><tr><td>ID</td><td>DV CERT 7b</td></tr></table>

<!-- page: 51 -->

<table><tr><td>Purpose</td><td colspan="2">This certificate is a domestic DV certificate, which was issued by the update CVCA (LINK CERT 7).</td></tr><tr><td>Version</td><td colspan="2">1.11</td></tr><tr><td>Referred by</td><td colspan="2">Test case EAC2_ISO7816_M_3, Test case EAC2_ISO7816_M_8</td></tr><tr><td>Content definition</td><td colspan="2"><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 835F 25 06 gg5F 24 06 hh5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate's public key,ff is the placeholder for the certificate's public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencenyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification AuthorityReference</td><td>DETESTLINKDE007</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE007</td></tr><tr><td>Certificate Holder Authorization</td><td>domestic DV, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>CVCAexp+ 1 day</td></tr><tr><td>Certificate expiration date</td><td>CVCAexp+ 1 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV_KEY_07</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA_KEY_07</td></tr></table>

# 2.4.8 Certificate Set 8

This certificate set defines a link certificate used for the tests about the trust point update mechanism. Note for ECDSA profile: Since the cryptographic mechanism is not changed by the link certificates defined in this certificate set, it must be stated by the vendor of the test sample if the domain parameters should be included. (see ICS A).

## 2.4.8.1 LINK_CERT_8

This link certificate is used to update the trust point defined by LINK_CERT_7.

<!-- page: 52 -->

<table><tr><td>ID</td><td colspan="2">LINK CERT 8</td></tr><tr><td>Purpose</td><td colspan="2">This certificate is a link certificate, based on the LINK_CERT_7</td></tr><tr><td>Version</td><td colspan="2">1.11</td></tr><tr><td>Referred by</td><td colspan="2">Test case EAC2_ISO7816_M 4</td></tr><tr><td>Content definition</td><td colspan="2"><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 C35F 25 06 gg5F 24 06</code></pre> hhoptional: 65 vv ww5F 37 ii jjaa is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencenyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)vv is the encoded length of the certificate extension,ww is the placeholder for the certificate extension (vv bytes)</td></tr><tr><td rowspan="8">Parameter</td><td>Certification Authority Reference</td><td>DETESTLINKDE007</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTLINKDE008</td></tr><tr><td>Certificate Holder Authorization</td><td>CVCA, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>CVCAexp+ 1 month</td></tr><tr><td>Certificate expiration date</td><td>CVCAexp+ 4 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair CVCA_KEY_08</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA_KEY_07</td></tr><tr><td>Certificate Extension</td><td>As defined by CVCA</td></tr></table>

<!-- page: 53 -->

# 2.4.9 Certificate Set 9

## 2.4.9.1 LINK_CERT_9

<table><tr><td>ID</td><td colspan="2">LINK_CERT_9</td></tr><tr><td>Purpose</td><td colspan="2">This certificate is a link certificate, based on the LINK_CERT_8</td></tr><tr><td>Version</td><td colspan="2">1.11</td></tr><tr><td>Referred by</td><td colspan="2">Test case EAC2 ISO7816 M 4</td></tr><tr><td>Content definition</td><td colspan="2"><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee fF5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 C35F 25 06 gg5F 24 06</code></pre> hhoptional: 65 vv vw5F 37 ii jjaa is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate's public key,ff is the placeholder for the certificate's public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencenyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)vv is the encoded length of the certificate extension,ww is the placeholder for the certificate extension (vv bytes)</td></tr><tr><td rowspan="8">Parameter</td><td>Certification AuthorityReference</td><td>DETESTLINKDE008</td></tr><tr><td>Certificate Holder Reference</td><td>DETEST_LINKDE009</td></tr><tr><td>Certificate Holder Authorization</td><td>CVCA, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>CVCAexp+ 3 month</td></tr><tr><td>Certificate expiration date</td><td>CVCAexp+ 6 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair CVCA_KEY_09</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA_KEY_08</td></tr><tr><td>Certificate Extension</td><td>As defined by CVCA</td></tr></table>

<!-- page: 54 -->

2.4.9.2 DV_CERT_9

<table><tr><td>ID</td><td colspan="2">DV_CERT_9</td></tr><tr><td>Purpose</td><td colspan="2">This certificate is a domestic DV certificate, which was issued by LINK_CERT_9.</td></tr><tr><td>Version</td><td colspan="2">1.11</td></tr><tr><td>Referred by</td><td colspan="2">Test case EAC2_ISO7816_M 4</td></tr><tr><td>Content definition</td><td colspan="2"><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 835F 25 06 gg5F 24 06 hh5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate's public key,ff is the placeholder for the certificate's public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referenceny is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatethh is the placeholder for the BCD encoded expiration date of the certificatii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification AuthorityReference</td><td>DETEST_LINKDE009</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE009</td></tr><tr><td>Certificate Holder Authorization</td><td>domestic DV, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>CVCACexp+3 month</td></tr><tr><td>Certificate expiration date</td><td>CVCACexp+4 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV_KEY_09</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pairCVCA_KEY_09</td></tr></table>

# 2.4.10 Certificate Set 10

2.4.10.1 LINK_CERT_10

<table><tr><td>ID</td><td>LINK_CERT_10</td></tr><tr><td>Purpose</td><td>This certificate is an irregular IS CVCA certificate. The signing key is a DV key.</td></tr><tr><td>Version</td><td>1.11</td></tr></table>

<!-- page: 55 -->

<table><tr><td>Referred by</td><td colspan="2">Test case EAC2 ISO7816 J 41, Test case EAC2 ISO7816 J 42</td></tr><tr><td>Content definition</td><td colspan="2"><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 C35F 25 06 gg5F 24 06</code></pre> hhoptional: 65 vv ww5F 37 ii jjaa is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencenyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)vv is the encoded length of the certificate extension,ww is the placeholder for the certificate extension (vv bytes)</td></tr><tr><td rowspan="8">Parameter</td><td>Certification AuthorityReference</td><td>DETESTDVDE010</td></tr><tr><td>Certificate Holder Reference</td><td>As defined by the initial CVCA root</td></tr><tr><td>Certificate Holder Authorization</td><td>CVCA, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td>Certificate expiration date</td><td>CVCAexp</td></tr><tr><td>Public Key reference</td><td>Public key of key pair CVCA_KEY_00</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pairDV_KEY_10</td></tr><tr><td>Certificate Extension</td><td>As defined by CVCA</td></tr></table>

# 2.4.10.2 DV_CERT_10a

<table><tr><td>ID</td><td>DV CERT 10a</td></tr><tr><td>Purpose</td><td>This certificate is a regular domestic DV certificate, which validity period starts at the effective date of the CVCA and expires after one month.</td></tr><tr><td>Version</td><td>1.11</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_J_41, Test case EAC2_ISO7816_J_43, Test case EAC2_ISO7816_J_44</td></tr></table>

<!-- page: 56 -->

<table><tr><td>Content definition</td><td colspan="2"><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 835F 25 06 gg5F 24 06 hh5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate's public key,ff is the placeholder for the certificate's public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referenceny is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification AuthorityReference</td><td>As defined by the CVCA</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE010</td></tr><tr><td>Certificate Holder Authorization</td><td>domestic DV, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV KEY 10</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA KEY 00</td></tr></table>

# 2.4.10.3 DV_CERT_10b

<table><tr><td>ID</td><td>DV_CERT_10b</td></tr><tr><td>Purpose</td><td>This certificate is a regular foreign DV certificate, which validity period starts at the effective date of the CVCA and expires after one month.</td></tr><tr><td>Version</td><td>1.11</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_J_42, Test case EAC2_ISO7816_J_45, Test case EAC2_ISO7816_J_46</td></tr><tr><td>Content definition</td><td>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy</td></tr></table>

<!-- page: 57 -->

<table><tr><td></td><td colspan="2"><pre><code>7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 435F 25 06 gg5F 24 06 hh5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff&#x27;is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencenyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification Authority Reference</td><td>As defined by the CVCA</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE010</td></tr><tr><td>Certificate Holder Authorization</td><td>foreign DV, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV KEY 10</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA KEY 00</td></tr></table>

2.4.10.4 DV_CERT_10c

<table><tr><td>ID</td><td>DV_CERT_10c</td></tr><tr><td>Purpose</td><td>This certificate is an irregular DV domestic certificate. The signing key is a DV key.</td></tr><tr><td>Version</td><td>1.11</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_J_43, Test case EAC2_ISO7816_J_45</td></tr><tr><td>Content definition</td><td><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 835F 25 06 gg5F 24 06 hh5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body object</td></tr></table>

<!-- page: 58 -->

<table><tr><td></td><td colspan="2">cc is the encoded length of the Certification Authority Reference dd is the placeholder for the Certification Authority Reference (cc bytes) ee is the encoded length of the certificate&#x27;s public key, ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes), xx is the encoded length of the Certificate Holder Reference yy is the placeholder for the Certificate Holder Reference (xx bytes) gg is the placeholder for the BCD encoded effective date of the certificate hh is the placeholder for the BCD encoded expiration date of the certificate ii is the encoded length of the certificates signature object, jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification Authority Reference</td><td>DETESTDVDE010</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE110</td></tr><tr><td>Certificate Holder Authorization</td><td>domestic DV, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>\( CVCA_{eff} \)</td></tr><tr><td>Certificate expiration date</td><td>\( CVCA_{eff} + 1 \) month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV KEY 10</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair DV KEY 10</td></tr></table>

# 2.4.10.5 DV_CERT_10d

<table><tr><td>ID</td><td>DV_CERT_10d</td></tr><tr><td>Purpose</td><td>This certificate is an irregular DV foreign certificate. The signing key is a DV key.</td></tr><tr><td>Version</td><td>1.11</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_J_44, Test case EAC2_ISO7816_J_46</td></tr><tr><td>Content definition</td><td><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 435F 25 06 gg5F 24 06 hh5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate's public key,ff is the placeholder for the certificate's public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificate</td></tr></table>

<!-- page: 59 -->

<table><tr><td></td><td colspan="2">ii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification Authority Reference</td><td>DETESTDVDE010</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE110</td></tr><tr><td>Certificate Holder Authorization</td><td>foreign DV, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV_KEY_10</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair DV_KEY_10</td></tr></table>

2.4.10.6 IS_CERT_10

<table><tr><td>ID</td><td colspan="2">IS_CERT_10</td></tr><tr><td>Purpose</td><td colspan="2">This certificate is an irregular domestic IS certificate. This IS certificate is signed by the CVCA key.</td></tr><tr><td>Version</td><td colspan="2">1.11</td></tr><tr><td>Referred by</td><td colspan="2">Test case EAC2_ISO7816_J 40</td></tr><tr><td>Content definition</td><td colspan="2"><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 035F 25 06 gg5F 24 06 hh5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencenyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="3">Parameter</td><td>Certification AuthorityReference</td><td>As defined by the CVCA</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTISDE010</td></tr><tr><td>Certificate Holder Authorization</td><td>IS, DG 3, DG 4</td></tr></table>

<!-- page: 60 -->

<table><tr><td rowspan="4"></td><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 13 days</td></tr><tr><td>Public Key reference</td><td>Public key of key pair IS_KEY_10</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA_KEY_00</td></tr></table>

# 2.4.11 Certificate Set 11

## 2.4.11.1 LINK_CERT_11a

<table><tr><td>ID</td><td colspan="2">LINK_CERT_11a</td></tr><tr><td>Purpose</td><td colspan="2">This certificate is an irregular IS CVCA certificate. The signing key is an IS key.</td></tr><tr><td>Version</td><td colspan="2">1.11</td></tr><tr><td>Referred by</td><td colspan="2">Test case EAC2_ISO7816_J_50</td></tr><tr><td>Content definition</td><td colspan="2"><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 C35F 25 06 gg5F 24 06 hh65 vv ww5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencenyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)vv is the encoded length of the certificate extension,ww is the placeholder for the certificate extension (vv bytes)</td></tr><tr><td rowspan="4">Parameter</td><td>Certification AuthorityReference</td><td>DETESTISDE011</td></tr><tr><td>Certificate Holder Reference</td><td>As defined by the initial CVCA root</td></tr><tr><td>Certificate Holder Authorization</td><td>CVCA, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr></table>

<!-- page: 61 -->

<table><tr><td rowspan="4"></td><td>Certificate expiration date</td><td>\( CVCA_{exp} \)</td></tr><tr><td>Public Key reference</td><td>Public key of key pair CVCA_KEY_00</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair IS_KEY_11</td></tr><tr><td>Certificate Extension</td><td>As defined by CVCA</td></tr></table>

2.4.11.2 LINK_CERT_11b

<table><tr><td>ID</td><td colspan="2">LINK_CERT_11b</td></tr><tr><td>Purpose</td><td colspan="2">This certificate is a valid link certificate.</td></tr><tr><td>Version</td><td colspan="2">1.11</td></tr><tr><td>Referred by</td><td colspan="2">Test case EAC2_ISO7816_M_5</td></tr><tr><td>Content definition</td><td colspan="2"><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 C35F 25 06 gg5F 24 06</code></pre> hhoptional: 65 vv vw5F 37 ii jjaa is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff&#x27;is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencenyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatethh is the placeholder for the BCD encoded expiration date of the certificatii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)vv is the encoded length of the certificate extension,ww is the placeholder for the certificate extension (vv bytes)</td></tr><tr><td rowspan="6">Parameter</td><td>Certification AuthorityReference</td><td>DETEST_LINKDE009</td></tr><tr><td>Certificate Holder Reference</td><td>DETEST_LINKDE011</td></tr><tr><td>Certificate Holder Authorization</td><td>CVCA, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>CVCAexp+ 5 months</td></tr><tr><td>Certificate expiration date</td><td>CVCAexp+ 8 months</td></tr><tr><td>Public Key reference</td><td>Public key of key pair CVCA_KEY_11</td></tr></table>

<!-- page: 62 -->

<table><tr><td rowspan="2"></td><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA KEY 09</td></tr><tr><td>Certificate Extension</td><td>As defined by CVCA</td></tr></table>

2.4.11.3 DV_CERT_11a

<table><tr><td>ID</td><td colspan="2">DV_CERT_11a</td></tr><tr><td>Purpose</td><td colspan="2">This certificate is a regular domestic DV certificate, which validity period starts at the effective date of the CVCA and expires after one month.</td></tr><tr><td>Version</td><td colspan="2">1.11</td></tr><tr><td>Referred by</td><td colspan="2">Test case EAC2_ISO7816_J_47, Test case EAC2_ISO7816_J_48, Test case EAC2_ISO7816_J_49, Test case EAC2_ISO7816_J_50</td></tr><tr><td>Content definition</td><td colspan="2"><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 835F 25 06 gg5F 24 06 hh5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate's public key,ff is the placeholder for the certificate's public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification AuthorityReference</td><td>As defined by the CVCA</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE011</td></tr><tr><td>Certificate Holder Authorization</td><td>domestic DV, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV_KEY_11</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA_KEY_00</td></tr></table>

<!-- page: 63 -->

2.4.11.4 DV_CERT_11b

<table><tr><td>ID</td><td colspan="2">DV_CERT_11b</td></tr><tr><td>Purpose</td><td colspan="2">This certificate is an irregular foreign DV certificate. The signing key is an IS key.</td></tr><tr><td>Version</td><td colspan="2">1.11</td></tr><tr><td>Referred by</td><td colspan="2">Test case EAC2_ISO7816_J_47</td></tr><tr><td>Content definition</td><td colspan="2"><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 435F 25 06 gg5F 24 06 hh5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate's public key,ff is the placeholder for the certificate's public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencenyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatethh is the placeholder for the BCD encoded expiration date of the certificatii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification AuthorityReference</td><td>DETESTISDE011</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE011</td></tr><tr><td>Certificate Holder Authorization</td><td>foreign DV, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV_KEY_11</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pairIS_KEY_11</td></tr></table>

2.4.11.5 DV_CERT_11c

<table><tr><td>ID</td><td>DV_CERT_11c</td></tr><tr><td>Purpose</td><td>This certificate is an irregular domestic DV certificate. The signing key is an IS key.</td></tr><tr><td>Version</td><td>1.11</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_J_48</td></tr><tr><td>Content definition</td><td>7F 21 aa7F 4E bb</td></tr></table>

<!-- page: 64 -->

<table><tr><td></td><td colspan="2"><pre><code>5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 835F 25 06 gg5F 24 06 hh5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate's public key,ff is the placeholder for the certificate's public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referency is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatethh is the placeholder for the BCD encoded expiration date of the certificatii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification AuthorityReference</td><td>DETESTISDE011</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE011</td></tr><tr><td>Certificate Holder Authorization</td><td>domestic DV, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV_KEY 11</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pairIS KEY 11</td></tr></table>

2.4.11.6 DV_CERT_11d

<table><tr><td>ID</td><td>DV_CERT_11d</td></tr><tr><td>Purpose</td><td>This certificate is a regular domestic DV certificate, which validity period starts at the effective date of the referencing CVCA 11b and expires after one month.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_M_8</td></tr><tr><td>Content definition</td><td>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 835F 25 06 gg</td></tr></table>

<!-- page: 65 -->

<table><tr><td></td><td colspan="2"><pre><code>5F 24 06 hh5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatethh is the placeholder for the BCD encoded expiration date of the certificatii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification AuthorityReference</td><td>DETEST_LINKDE011</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE011</td></tr><tr><td>Certificate Holder Authorization</td><td>domestic DV, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>CVCATexp+5 months</td></tr><tr><td>Certificate expiration date</td><td>CVCATexp+6 months</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV KEY 11</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pairCVCA KEY 11</td></tr></table>

# 2.4.11.7 IS_CERT_11a

<table><tr><td>ID</td><td>IS_CERT_11a</td></tr><tr><td>Purpose</td><td>This certificate is a regular IS certificate.</td></tr><tr><td>Version</td><td>1.11</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_J_47, Test case EAC2_ISO7816_J_48, Test case EAC2_ISO7816_J_49, Test case EAC2_ISO7816_J_50</td></tr><tr><td>Content definition</td><td><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 035F 25 06 gg5F 24 06 hh5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)</td></tr></table>

<!-- page: 66 -->

<table><tr><td></td><td colspan="2">ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification Authority Reference</td><td>DETESTDVDE011</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTISDE011</td></tr><tr><td>Certificate Holder Authorization</td><td>IS, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 13 days</td></tr><tr><td>Public Key reference</td><td>Public key of key pair IS_KEY_11</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair DV_KEY_11</td></tr></table>

2.4.11.8 IS_CERT_11b

<table><tr><td>ID</td><td>IS_CERT_11b</td></tr><tr><td>Purpose</td><td>This certificate is an irregular IS certificate. The signing key is an IS key.</td></tr><tr><td>Version</td><td>1.11</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_J_49</td></tr><tr><td>Content definition</td><td>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee fF5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 035F 25 06 gg5F 24 06 hh5F 37 ii jj</td></tr><tr><td></td><td>aa is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referency is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,</td></tr></table>

<!-- page: 67 -->

<table><tr><td></td><td colspan="2">jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification Authority Reference</td><td>DETESTISDE011</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTISDE111</td></tr><tr><td>Certificate Holder Authorization</td><td>IS, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>\( CVCA_{eff} \)</td></tr><tr><td>Certificate expiration date</td><td>\( CVCA_{eff} + 13 \) days</td></tr><tr><td>Public Key reference</td><td>Public key of key pair IS KEY_11</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair IS KEY_11</td></tr></table>

# 2.4.11.9 IS_CERT_11c

<table><tr><td>ID</td><td colspan="2">IS_CERT_11c</td></tr><tr><td>Purpose</td><td colspan="2">This certificate is an irregular IS certificate. The signing key is a CVCA key.</td></tr><tr><td>Version</td><td colspan="2">1.11</td></tr><tr><td>Referred by</td><td colspan="2">Test case EAC2_ISO7816_M_5</td></tr><tr><td>Content definition</td><td colspan="2"><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 035F 25 06 gg5F 24 06 hh5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencenyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="5">Parameter</td><td>Certification AuthorityReference</td><td>DETEST_LINKDE011</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTISDE011</td></tr><tr><td>Certificate Holder Authorization</td><td>IS, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>CVCAexp+ 5 months</td></tr><tr><td>Certificate expiration date</td><td>CVCAexp+ 6 months</td></tr></table>

<!-- page: 68 -->

<table><tr><td rowspan="2"></td><td>Public Key reference</td><td>Public key of key pair IS KEY 11</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA KEY 11</td></tr></table>

# 2.4.12 Certificate Set 12

This certificate set is used for the certificate structure tests.

## 2.4.12.1 DV_CERT_12a

<table><tr><td>ID</td><td colspan="2">DV_CERT_12a</td></tr><tr><td>Purpose</td><td colspan="2">This certificate is a domestic DV certificate.</td></tr><tr><td>Version</td><td colspan="2">1.11</td></tr><tr><td>Referred by</td><td colspan="2">Test case EAC2_ISO7816_J_23, Test case EAC2_ISO7816_J_33</td></tr><tr><td>Content definition</td><td colspan="2">7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 835F 25 06 gg5F 24 06 hh5F 37 ii jj</td></tr><tr><td>Parameter</td><td>Certification Authority Reference</td><td>As defined by the CVCA</td></tr><tr><td></td><td>Certificate Holder Reference</td><td>DETESTDVDE012</td></tr><tr><td></td><td>Certificate Holder Authorization</td><td>domestic DV, DG 3, DG 4</td></tr><tr><td></td><td>Certificate effective date</td><td>CVCAeff+ 1 month + 20 days</td></tr><tr><td></td><td>Certificate expiration date</td><td>CVCAeff+ 1 month + 25 days</td></tr><tr><td></td><td>Public Key reference</td><td>Public key of key pair DV_KEY_12</td></tr><tr><td></td><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA_KEY_00</td></tr></table>

<!-- page: 69 -->

2.4.12.2 DV_CERT_12b

<table><tr><td>ID</td><td colspan="2">DV_CERT_12b</td></tr><tr><td>Purpose</td><td colspan="2">Certificate with a wrong “certificate body” tag</td></tr><tr><td>Version</td><td colspan="2">1.11</td></tr><tr><td>Referred by</td><td colspan="2">Test case EAC2_ISO7816_J_24</td></tr><tr><td>Content definition</td><td colspan="2"><pre><code>7F 21 aa7F 4F bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 835F 25 06 gg5F 24 06 hh5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate's public key,ff is the placeholder for the certificate's public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatethh is the placeholder for the BCD encoded expiration date of the certificatii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification AuthorityReference</td><td>As defined by the CVCA</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE012</td></tr><tr><td>Certificate Holder Authorization</td><td>domestic DV, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>CVCAeff+ 1 month + 20 days</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month + 25 days</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV KEY_12</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA_KEY_00</td></tr></table>

2.4.12.3 DV_CERT_12c

<table><tr><td>ID</td><td>DV_CERT_12c</td></tr><tr><td>Purpose</td><td>Certificate with a wrong “certificate signature” tag</td></tr><tr><td>Version</td><td>1.11</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_J_25</td></tr><tr><td>Content definition</td><td>7F 21 aa7F 4E bb</td></tr></table>

<!-- page: 70 -->

<table><tr><td></td><td colspan="2"><pre><code>5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 835F 25 06 gg5F 24 06 hh5F 38 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate's public key,ff is the placeholder for the certificate's public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification AuthorityReference</td><td>As defined by the CVCA</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE012</td></tr><tr><td>Certificate Holder Authorization</td><td>domestic DV, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>CVCAeff+ 1 month + 20 days</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month + 25 days</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV_KEY 12</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA_KEY 00</td></tr></table>

2.4.12.4 DV_CERT_12d

<table><tr><td>ID</td><td>DV_CERT_12d</td></tr><tr><td>Purpose</td><td>Certificate with an inconsistent “certificate body” DO (wrong length)</td></tr><tr><td>Version</td><td>1.11</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_J 26</td></tr><tr><td>Content definition</td><td>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 835F 25 06 gg5F 24 06 hh</td></tr></table>

<!-- page: 71 -->

<table><tr><td></td><td colspan="2">5F 37 ii jj</td></tr><tr><td></td><td colspan="2">aa is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body object decreased by onecc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencenyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification Authority Reference</td><td>As defined by the CVCA</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE012</td></tr><tr><td>Certificate Holder Authorization</td><td>domestic DV, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>CVCAeff+ 1 month + 20 days</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month + 25 days</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV_KEY_12</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA_KEY_00</td></tr></table>

# 2.4.12.5 DV_CERT_12e

<table><tr><td>ID</td><td>DV_CERT_12e</td></tr><tr><td>Purpose</td><td>Certificate with an inconsistent “certificate signature” DO (The length byte specifies one by less than the actual signature length)</td></tr><tr><td>Version</td><td>1.11</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_J 27</td></tr><tr><td>Content definition</td><td>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 835F 25 06 gg5F 24 06 hh5F 37 ii jj</td></tr><tr><td></td><td>aa is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,</td></tr></table>

<!-- page: 72 -->

<table><tr><td></td><td colspan="2">ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes), xx is the encoded length of the Certificate Holder Reference yy is the placeholder for the Certificate Holder Reference (xx bytes) gg is the placeholder for the BCD encoded effective date of the certificate hh is the placeholder for the BCD encoded expiration date of the certificate ii is the encoded length of the certificates signature object decreased by one, jj is the placeholder for the certificates signature (ii + 1 bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification Authority Reference</td><td>As defined by the CVCA</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE012</td></tr><tr><td>Certificate Holder Authorization</td><td>domestic DV, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>CVCAeff+ 1 month + 20 days</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month + 25 days</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV_KEY 12</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA_KEY 00</td></tr></table>

# 2.4.12.6 DV_CERT_12f

<table><tr><td>ID</td><td>DV_CERT_12f</td></tr><tr><td>Purpose</td><td>Certificate with a wrong signature</td></tr><tr><td>Version</td><td>1.11</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_J 28</td></tr><tr><td>Content definition</td><td>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee fF5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 835F 25 06 gg5F 24 06 hh5F 37 ii jj</td></tr><tr><td></td><td>aa is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencenyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes) last byte is increased byone (mod 256)</td></tr></table>

<!-- page: 73 -->

<table><tr><td rowspan="7">Parameter</td><td>Certification Authority Reference</td><td>As defined by the CVCA</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE012</td></tr><tr><td>Certificate Holder Authorization</td><td>domestic DV, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>\( CVCA_{eff} + 1 \text{ month} + 20 \text{ days} \)</td></tr><tr><td>Certificate expiration date</td><td>\( CVCA_{eff} + 1 \text{ month} + 25 \text{ days} \)</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV_KEY_12</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA_KEY_00</td></tr></table>

2.4.12.7 DV_CERT_12g

<table><tr><td>ID</td><td colspan="2">DV_CERT_12g</td></tr><tr><td>Purpose</td><td colspan="2">Certificate with a wrong signature</td></tr><tr><td>Version</td><td colspan="2">1.11</td></tr><tr><td>Referred by</td><td colspan="2">Test case EAC2_ISO7816_J 29</td></tr><tr><td>Content definition</td><td colspan="2">7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 835F 25 06 gg5F 24 06 hh5F 37 ii jj</td></tr><tr><td></td><td colspan="2">aa is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes) – last byte is dropped andii is updated according to the new length</td></tr><tr><td rowspan="5">Parameter</td><td>Certification Authority Reference</td><td>As defined by the CVCA</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE012</td></tr><tr><td>Certificate Holder Authorization</td><td>domestic DV, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>CVCAeff+ 1 month + 20 days</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month + 25 days</td></tr></table>

<!-- page: 74 -->

<table><tr><td rowspan="2"></td><td>Public Key reference</td><td>Public key of key pair DV KEY 12</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA KEY 00</td></tr></table>

2.4.12.8 DV_CERT_12h

<table><tr><td>ID</td><td colspan="2">DV_CERT_12h</td></tr><tr><td>Purpose</td><td colspan="2">Modification in the certificate public key: OID is missing</td></tr><tr><td>Version</td><td colspan="2">1.11</td></tr><tr><td>Referred by</td><td colspan="2">Test case EAC2_ISO7816_J_35</td></tr><tr><td>Content definition</td><td colspan="2"><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 835F 25 06 gg5F 24 06 hh5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes) – it does notcontain any OID DO,xz is the encoded length of the Certificate Holder Referencenyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification AuthorityReference</td><td>As defined by the CVCA</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE012</td></tr><tr><td>Certificate Holder Authorization</td><td>domestic DV, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>CVCAeff+ 1 month + 20 days</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month + 25 days</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV KEY_12</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pairCVCA_KEY_00</td></tr></table>

# 2.4.12.9 DV_CERT_12i

<table><tr><td>ID</td><td>DV_CERT_12i</td></tr></table>

<!-- page: 75 -->

<table><tr><td>Purpose</td><td colspan="2">Modification in the certificate public key: wrong OID</td></tr><tr><td>Version</td><td colspan="2">1.11</td></tr><tr><td>Referred by</td><td colspan="2">Test case EAC2_ISO7816_J_34</td></tr><tr><td>Content definition</td><td colspan="2">7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 835F 25 06 gg5F 24 06 hh5F 37 ii jj</td></tr><tr><td>Parameter</td><td>Certification Authority Reference</td><td>As defined by the CVCA</td></tr><tr><td></td><td>Certificate Holder Reference</td><td>DETESTDVDE012</td></tr><tr><td></td><td>Certificate Holder Authorization</td><td>domestic DV, DG 3, DG 4</td></tr><tr><td></td><td>Certificate effective date</td><td>CVCAeff+ 1 month + 20 days</td></tr><tr><td></td><td>Certificate expiration date</td><td>CVCAeff+ 1 month + 25 days</td></tr><tr><td></td><td>Public Key reference</td><td>Public key of key pair DV_KEY_12</td></tr><tr><td></td><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA_KEY_00</td></tr></table>

2.4.12.10 DV_CERT_12j

<table><tr><td>ID</td><td>DV_CERT_12j</td></tr><tr><td>Purpose</td><td>For ECDSA profile only:Modification in the certificate public key: the elliptic curve public point is missing</td></tr><tr><td>Version</td><td>1.11</td></tr><tr><td>Referred by</td><td>Test case EAC2 ISO7816_J 36</td></tr><tr><td>Content definition</td><td>7F 21 aa7F 4E bb</td></tr></table>

<!-- page: 76 -->

<table><tr><td></td><td colspan="2"><pre><code>5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 835F 25 06 gg5F 24 06 hh5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate's public key,ff is the placeholder for the certificate's public key bytes (ee bytes) – The ellipticcurve public point is missing,xx is the encoded length of the Certificate Holder Referencyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificatii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification AuthorityReference</td><td>As defined by the CVCA</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE012</td></tr><tr><td>Certificate Holder Authorization</td><td>domestic DV, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>CVCAeff+ 1 month + 20 days</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month + 25 days</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV_KEY_12</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pairCVCA_KEY_00</td></tr></table>

# 2.4.12.11 DV CERT_12k

<table><tr><td>ID</td><td>DV CERT 12k</td></tr><tr><td>Purpose</td><td>For RSA profile only:Modification in the certificate public key: the RSA modulus is missing</td></tr><tr><td>Version</td><td>1.11</td></tr><tr><td>Referred by</td><td>Test case EAC2 ISO7816 J 37</td></tr><tr><td>Content definition</td><td>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 83</td></tr></table>

<!-- page: 77 -->

<table><tr><td></td><td colspan="2"><pre><code>5F 25 06 gg5F 24 06 hh5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes) – The RSA modulus is missing,xx is the encoded length of the Certificate Holder Referencenyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatethh is the placeholder for the BCD encoded expiration date of the certificatii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification Authority Reference</td><td>As defined by the CVCA</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE012</td></tr><tr><td>Certificate Holder Authorization</td><td>domestic DV, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>CVCAeff+ 1 month + 20 days</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month + 25 days</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV_KEY_12</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA_KEY_00</td></tr></table>

2.4.12.12 DV_CERT_121

<table><tr><td>ID</td><td>DV_CERT_121</td></tr><tr><td>Purpose</td><td>For RSA profile only:Modification in the certificate public key: the RSA public exponent is missing</td></tr><tr><td>Version</td><td>1.11</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_J_38</td></tr><tr><td>Content definition</td><td><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 835F 25 06 gg5F 24 06 hh5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objects</td></tr></table>

<!-- page: 78 -->

<table><tr><td></td><td colspan="2">bb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes) – The RSA publicexponent is missing,xx is the encoded length of the Certificate Holder Referencyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification AuthorityReference</td><td>As defined by the CVCA</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE012</td></tr><tr><td>Certificate Holder Authorization</td><td>domestic DV, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>CVCAeff+ 1 month + 20 days</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month + 25 days</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV_KEY_12</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pairCVCA_KEY_00</td></tr></table>

2.4.12.13 DV_CERT_12m

<table><tr><td>ID</td><td>DV_CERT_12m</td></tr><tr><td>Purpose</td><td>Modification in the certificate public key:For ECDSA profile: an unknown DO is present within the EC parameters (tag ‘77’),For RSA profile: an unknown DO is present within the RSA parameters (’77 01 00’)</td></tr><tr><td>Version</td><td>1.11</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_J_39</td></tr><tr><td>Content definition</td><td><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 835F 25 06 gg5F 24 06 hh5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes) – An unknown</td></tr></table>

<!-- page: 79 -->

<table><tr><td></td><td colspan="2">DO ‘77’ is presentxx is the encoded length of the Certificate Holder Referencenyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification Authority Reference</td><td>As defined by the CVCA</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE012</td></tr><tr><td>Certificate Holder Authorization</td><td>domestic DV, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>CVCAeff+ 1 month + 20 days</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month + 25 days</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV_KEY 12</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA_KEY 00</td></tr></table>

# 2.4.12.14 DV_CERT_12n

<table><tr><td>ID</td><td>DV_CERT_12n</td></tr><tr><td>Version</td><td>Has been merged with DV_CERT_12m in version 1.1</td></tr></table>

# 2.4.12.15 DV_CERT_12o

<table><tr><td>ID</td><td>DV_CERT_12o</td></tr><tr><td>Purpose</td><td>For RSA profile only:Certificate with a wrong signature</td></tr><tr><td>Version</td><td>1.11</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_J_30</td></tr><tr><td>Content definition</td><td><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 835F 25 06 gg5F 24 06 hh5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Reference</td></tr></table>

<!-- page: 80 -->

<table><tr><td></td><td colspan="2">yy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes) – the signature is greater than the modulus of the issuing key CVCA_KEY_00, the length of signature matches the length of the modulus</td></tr><tr><td rowspan="7">Parameter</td><td>Certification Authority Reference</td><td>As defined by the CVCA</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE012</td></tr><tr><td>Certificate Holder Authorization</td><td>domestic DV, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>CVCAeff+ 1 month + 20 days</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month + 25 days</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV_KEY_12</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA_KEY_00</td></tr></table>

# 2.4.12.16 DV_CERT_12p

<table><tr><td>ID</td><td>DV_CERT_12p</td></tr><tr><td>Purpose</td><td>For ECDSA profile only:The certificate signature is wrong. It is obtained by filling the ‘r’ part of the signature with ‘00’. The length of ‘r’ is still matches the size of the prime.</td></tr><tr><td>Version</td><td>1.11</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_J_31</td></tr><tr><td>Content definition</td><td><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee fF5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 835F 25 06 gg5F 24 06 hh5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencenyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,</td></tr></table>

<!-- page: 81 -->

<table><tr><td></td><td colspan="2">jj is the placeholder for the certificates signature (ii bytes) – with r = 0</td></tr><tr><td rowspan="7">Parameter</td><td>Certification Authority Reference</td><td>As defined by the CVCA</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE012</td></tr><tr><td>Certificate Holder Authorization</td><td>domestic DV, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>\( CVCA_{eff} + 1 \text{ month} + 20 \text{ days} \)</td></tr><tr><td>Certificate expiration date</td><td>\( CVCA_{eff} + 1 \text{ month} + 25 \text{ days} \)</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV KEY 12</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA KEY 00</td></tr></table>

# 2.4.12.17 DV_CERT_12q

<table><tr><td>ID</td><td colspan="2">DV_CERT_12q</td></tr><tr><td>Purpose</td><td colspan="2">For ECDSA profile only:The certificate signature is wrong. It is obtained by filling the ‘s’ part of the signature with ‘00’. The length of ‘s’ is still matches the size of the prime.</td></tr><tr><td>Version</td><td colspan="2">1.11</td></tr><tr><td>Referred by</td><td colspan="2">Test case EAC2_ISO7816_J_32</td></tr><tr><td>Content definition</td><td colspan="2"><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 835F 25 06 gg5F 24 06 hh5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencenyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatethh is the placeholder for the BCD encoded expiration date of the certificatii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes) – with s = 0</td></tr><tr><td rowspan="3">Parameter</td><td>Certification AuthorityReference</td><td>As defined by the CVCA</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE012</td></tr><tr><td>Certificate Holder Authorization</td><td>domestic DV, DG 3, DG 4</td></tr></table>

<!-- page: 82 -->

<table><tr><td rowspan="4"></td><td>Certificate effective date</td><td>\( CVCA_{eff} + 1 \text{ month} + 20 \text{ days} \)</td></tr><tr><td>Certificate expiration date</td><td>\( CVCA_{eff} + 1 \text{ month} + 25 \text{ days} \)</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV_KEY_12</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA_KEY_00</td></tr></table>

# 2.4.13 Certificate Set 13

This certificate set defines a link certificate used to update the chip signature mechanism according to the migration policy as defined by the manufacturer. The cryptographic elements of these certificates MUST use the new mechanisms besides the signature of the LINK_CERT_13 which is done with the original signature mechanism. This certificate set is only needed if the “Migration” profile is supported.

## 2.4.13.1 LINK_CERT_13

Note for ECDSA profile: Since the cryptographic mechanism is changed by this certificate, the domain parameters MUST be included in this certificate.

<table><tr><td>ID</td><td>LINK_CERT_13</td></tr><tr><td>Purpose</td><td>For MIG profile only:This certificate is a link certificate, which defines a new cryptographic mechanism to be used by chip.</td></tr><tr><td>Version</td><td>1.11</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_N_1</td></tr><tr><td>Content definition</td><td><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 C35F 25 06 gg5F 24 06</code></pre> hhoptional 65 vv ww5F 37 ii jj</td></tr><tr><td></td><td>aa is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencenyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr></table>

<!-- page: 83 -->

<table><tr><td></td><td colspan="2">vv is the encoded length of the certificate extension,ww is the placeholder for the certificate extension (vv bytes)</td></tr><tr><td rowspan="8">Parameter</td><td>Certification Authority Reference</td><td>DETEST_LINKDE011</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTLINKDE013</td></tr><tr><td>Certificate Holder Authorization</td><td>CVCA, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>\( CVCA_{exp} + 7 \) months</td></tr><tr><td>Certificate expiration date</td><td>\( CVCA_{exp} + 10 \) month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair CVCA_KEY_13</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA_KEY_11</td></tr><tr><td>Certificate Extension</td><td>As defined by CVCA</td></tr></table>

# 2.4.13.2 DV_CERT_13

<table><tr><td>ID</td><td colspan="2">DV_CERT_13</td></tr><tr><td>Purpose</td><td colspan="2">For MIG profile only:This certificate is a domestic DV certificate, which was issued by the new CVCA.</td></tr><tr><td>Version</td><td colspan="2">1.11</td></tr><tr><td>Referred by</td><td colspan="2">Test case EAC2_ISO7816_N_1</td></tr><tr><td>Content definition</td><td colspan="2"><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 835F 25 06 gg5F 24 06 hh5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referenceny is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="2">Parameter</td><td>Certification AuthorityReference</td><td>DETEST_LINKDE013</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE013</td></tr></table>

<!-- page: 84 -->

<table><tr><td rowspan="5"></td><td>Certificate Holder Authorization</td><td>domestic DV, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>\( CVCA_{exp} + 7 \) months</td></tr><tr><td>Certificate expiration date</td><td>\( CVCA_{exp} + 8 \) months</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV KEY 13</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA KEY 13</td></tr></table>

2.4.13.3 IS_CERT_13

<table><tr><td>ID</td><td colspan="2">IS_CERT_13</td></tr><tr><td>Purpose</td><td colspan="2">For MIG profile only:This certificate is a regular IS certificate, which is issued by the DV_CERT_13.</td></tr><tr><td>Version</td><td colspan="2">1.11</td></tr><tr><td>Referred by</td><td colspan="2">Test case EAC2_ISO7816_N_1</td></tr><tr><td>Content definition</td><td colspan="2"><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 035F 25 06 gg5F 24 06 hh5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referenceny is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="5">Parameter</td><td>Certification AuthorityReference</td><td>DETESTDVDE013</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTISDE013</td></tr><tr><td>Certificate Holder Authorization</td><td>IS, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>CVCAexp+ 7 months</td></tr><tr><td>Certificate expiration date</td><td>CVCAexp+ 8 months</td></tr><tr><td></td><td>Public Key reference</td><td>Public key of key pair IS KEY 13</td></tr><tr><td></td><td>Signing Key reference</td><td>Signed with the private key of key pair DV KEY 13</td></tr></table>

<!-- page: 85 -->

# 2.4.14 Certificate Set 14

The certificate set follows a certification scheme where the DV and IS contain public key information from a generated key whose lengths are shorter than the CVCA key length.

## 2.4.14.1 DV_CERT_14a

<table><tr><td>ID</td><td colspan="2">DV CERT 14a</td></tr><tr><td>Purpose</td><td colspan="2">This certificate is a regular domestic DV certificate which is issued by the CVCA.</td></tr><tr><td>Version</td><td colspan="2">1.11</td></tr><tr><td>Referred by</td><td colspan="2">Test case EAC2_ISO7816_J_52</td></tr><tr><td>Content definition</td><td colspan="2"><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 835F 25 06 gg5F 24 06 hh5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate's public key,ff is the placeholder for the certificate's public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referency is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatethh is the placeholder for the BCD encoded expiration date of the certificatiei is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification AuthorityReference</td><td>As defined by the CVCA</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE014</td></tr><tr><td>Certificate Holder Authorization</td><td>domestic DV, DG 3, DG4</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV KEY_14a</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA_KEY_00</td></tr></table>

## 2.4.14.2 DV_CERT_14b

<table><tr><td>ID</td><td>DV CERT 14b</td></tr></table>

<!-- page: 86 -->

<table><tr><td>Purpose</td><td colspan="2">Certificate with a wrong (short) public key.For RSA profile, same Algorithm Identifier but PK.DVCA&#x27;s modulus length is shorter than the CVCA&#x27;s key modulus length.For ECDSA profile, same Algorithm Identifier but DVCA&#x27;s domain parameters are different and have a shorter prime length than the CVCA&#x27;s key. The hash algorithm should be adapted if necessary.</td></tr><tr><td>Version</td><td colspan="2">1.11</td></tr><tr><td>Referred by</td><td colspan="2">Test case EAC2_ISO7816_J_51</td></tr><tr><td>Content definition</td><td colspan="2"><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee fF5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 835F 25 06 gg5F 24 06 hh5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referenceny is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatethh is the placeholder for the BCD encoded expiration date of the certificatii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification AuthorityReference</td><td>As defined by the CVCA</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE014</td></tr><tr><td>Certificate Holder Authorization</td><td>domestic DV, DG 3, DG4</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV KEY_14b</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pairCVCA_KEY_00</td></tr></table>

# 2.4.14.3 IS_CERT_14a

<table><tr><td>ID</td><td>IS_CERT_14a</td></tr><tr><td>Purpose</td><td>This certificate is a regular IS certificate, which is issued by the DV_CERT_14.</td></tr><tr><td>Version</td><td>1.11</td></tr></table>

<!-- page: 87 -->

<table><tr><td>Referred by</td><td colspan="2">Test case EAC2 ISO7816 J 51</td></tr><tr><td>Content definition</td><td colspan="2"><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 035F 25 06 gg5F 24 06 hh5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (ec bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatethh is the placeholder for the BCD encoded expiration date of the certificatiei is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="5">Parameter</td><td>Certification AuthorityReference</td><td>DETESTDVDE014</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTISDE014</td></tr><tr><td>Certificate Holder Authorization</td><td>IS, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>CVC\( _{Aeff} \)</td></tr><tr><td>Certificate expiration date</td><td>CVC\( _{Aeff} \)+ 14 days</td></tr><tr><td></td><td>Public Key reference</td><td>Public key of key pair IS KEY_14a</td></tr><tr><td></td><td>Signing Key reference</td><td>Signed with the private key of key pairDV KEY_14b</td></tr></table>

2.4.14.4 IS_CERT_14b

<table><tr><td>ID</td><td>IS_CERT_14b</td></tr><tr><td>Purpose</td><td>Certificate with a wrong (short) Public key.For RSA profile, same Algorithm Identifier but IS key modulus length is shorter than the DVCA’s key modulus length.For ECDSA profile, same Algorithm Identifier but IS key domain parameters are different and have a shorter prime length than the DVCA’s key. The hash algorithm should be adapted if necessary.</td></tr><tr><td>Version</td><td>1.11</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_J_52</td></tr><tr><td>Content</td><td>7F 21 aa</td></tr></table>

<!-- page: 88 -->

<table><tr><td>definition</td><td colspan="2">7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 01 53 01 035F 25 06 gg5F 24 06 hh5F 37 ii jj</td></tr><tr><td></td><td colspan="2">aa is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Refereneyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="5">Parameter</td><td>Certification AuthorityReference</td><td>DETESTDVDE014</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTISDE014</td></tr><tr><td>Certificate Holder Authorization</td><td>IS, DG 3, DG 4</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 14 days</td></tr><tr><td></td><td>Public Key reference</td><td>Public key of key pair IS KEY_14b</td></tr><tr><td></td><td>Signing Key reference</td><td>Signed with the private key of key pair DV_KEY_14a</td></tr></table>

# 2.4.15 Certificate Set 15

Deleted in version 1.1.

# 2.4.16 Certificate Set 16

Deleted in version 1.1.

# 2.4.17 Certificate Set 17

This certificate set consists of a regular certificate chain (DV -> AT) which is used for the tests regarding eID special functions. The DV certificate permits special eID functions while the terminal certificate may restrict this access. The DV certificate is an official domestic certificate.

<!-- page: 89 -->

2.4.17.1 DV_CERT_17

<table><tr><td>ID</td><td>DV_CERT_17</td></tr><tr><td>Purpose</td><td>This certificate is a regular DV certificate, which validity period starts at the effective date of the CVCA and expires after one month. The certificate permits access to all eID special functions. It also permits read access to DG1 for testing access permissions.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_L_17, Test case EAC2_ISO7816_L_18, Test case EAC2_ISO7816_L_19, Test case EAC2_ISO7816_L_20, Test case EAC2_ISO7816_L_21, Test case EAC2_ISO7816_L_22, Test case EAC2_ISO7816_L_23, Test case EAC2_ISO7816_L_24, Test case EAC2_ISO7816_L_25, Test case EAC2_ISO7816_L_26, Test case EAC2_ISO7816_L_27, Test case EAC2_ISO7816_L_28, Test case EAC2_ISO7816_M_6, Test case EAC2_ISO7816_O_9, Test case EAC2_ISO7816_O_10, Test case EAC2_ISO7816_O_11, Test case EAC2_ISO7816_O_12, Test case EAC2_ISO7816_P_15, Test case EAC2_ISO7816_P_16, Test case EAC2_ISO7816_P_17, Test case EAC2_ISO7816_P_18, Test case EAC2_ISO7816_Q_1, Test case EAC2_ISO7816_Q_2, Test case EAC2_ISO7816_Q_3, Test case EAC2_ISO7816_Q_4, Test case EAC2_ISO7816_Q_6, Test case EAC2_ISO7816_Q_7, Test case EAC2_ISO7816_Q_8, Test case EAC2_ISO7816_Q_10, Test case EAC2_ISO7816_Q_11, Test case EAC2_ISO7816_Q_12, Test case EAC2_ISO7816_Q_13, Test case EAC2_ISO7816_Q_15, Test case EAC2_ISO7816_R_1, Test case EAC2_ISO7816_R_3, Test case EAC2_ISO7816_R_5, Test case EAC2_ISO7816_R_6, Test case EAC2_ISO7816_V_1, Test case EAC2_ISO7816_V_2, Test case EAC2_ISO7816_V_3, Test case EAC2_ISO7816_V_4, Test case EAC2_ISO7816_V_5, Test case EAC2_ISO7816_V_6, Test case EAC2_ISO7816_V_7, Test case EAC2_ISO7816_V_8, Test case EAC2_ISO7816_V_9, Test case EAC2_ISO7816_V_10, Test case EAC2_ISO7816_V_11, Test case EAC2_ISO7816_V_12</td></tr><tr><td>Content definition</td><td>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 02 53 05 8040 00 01 FF5F 25 06 gg5F 24 06 hh5F 37 ii jj</td></tr><tr><td></td><td>aa is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)</td></tr></table>

<!-- page: 90 -->

<table><tr><td></td><td colspan="2">ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencenyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification Authority Reference</td><td>As defined by the initial AT CVCA reference</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE017</td></tr><tr><td>Certificate Holder Authorization</td><td>Official domestic DV, eID-Specials (all), DG1</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV_KEY_17</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA_KEY_17</td></tr></table>

# 2.4.17.2 AT_CERT_17a

<table><tr><td>ID</td><td>AT_CERT_17a</td></tr><tr><td>Purpose</td><td>This certificate is a regular terminal certificate, which is issued by the DV_CERT_17. It encodes access rights for the eID special function “CAN allowed”. To test read access without PIN, access to DG1 is granted.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_L_23, Test case EAC2_ISO7816_Q_3, Test case EAC2_ISO7816_Q_12</td></tr><tr><td>Content definition</td><td><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 02 53 05 0000 00 01 105F 25 06 gg5F 24 06 hh5F 37 ii</code></pre> jjjaa is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objeccc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referenceny is the placeholder for the Certificate Holder Reference (xx bytes)</td></tr></table>

<!-- page: 91 -->

<table><tr><td></td><td colspan="2">gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification Authority Reference</td><td>DETESTDVDE017</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTATDE017</td></tr><tr><td>Certificate Holder Authorization</td><td>Terminal, CAN allowed, read DG1</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair AT_KEY_17</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair DV_KEY_17</td></tr></table>

2.4.17.3 AT_CERT_17b

<table><tr><td>ID</td><td>AT_CERT_17b</td></tr><tr><td>Purpose</td><td>This certificate is a regular terminal certificate, which is issued by the DV_CERT_17. It encodes access rights for the eID special function “PIN Management”. Special function “CAN allowed” is additionally set in order to enable an alternative PACE password for PIN management function “Activate PIN”.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_L_25, Test case EAC2_ISO7816_L_26, Test case EAC2_ISO7816_P_15, Test case EAC2_ISO7816_P_16, Test case EAC2_ISO7816_P_17, Test case EAC2_ISO7816_P_18, Test case EAC2_ISO7816_O_12</td></tr><tr><td>Content definition</td><td><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 02 53 05 00 00 00 00 305F 25 06 gg5F 24 06 hh5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencenyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificate</td></tr></table>

<!-- page: 92 -->

<table><tr><td></td><td colspan="2">hh is the placeholder for the BCD encoded expiration date of the certificate ii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification Authority Reference</td><td>DETESTDVDE017</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTATDE017</td></tr><tr><td>Certificate Holder Authorization</td><td>Terminal, PIN Management, CAN allowed</td></tr><tr><td>Certificate effective date</td><td>\( CVCA_{eff} \)</td></tr><tr><td>Certificate expiration date</td><td>\( CVCA_{eff} + 1 \) month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair AT_KEY_17</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair DV_KEY_17</td></tr></table>

# 2.4.17.4 AT_CERT_17c

<table><tr><td>ID</td><td>AT_CERT_17c</td></tr><tr><td>Purpose</td><td>This certificate is a regular terminal certificate, which is issued by the DV_CERT_17. It encodes access rights for the eID special function “RI”.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_L_21, Test case EAC2_ISO7816_L_22, Test case EAC2_ISO7816_O_11, Test case EAC2_ISO7816_R_1, Test case EAC2_ISO7816_R_3, Test case EAC2_ISO7816_R_5, Test case EAC2_ISO7816_R_6</td></tr><tr><td>Content definition</td><td><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee fF5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 02 53 05 00 00 00 00 045F 25 06 gg5F 24 06 hh65 kk 73</code></pre> L73 06 09 04 00 7F 00 07 03 01 03 02 80 11 mm5F 37 ii jjaa is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencenyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatethh is the placeholder for the BCD encoded expiration date of the certificate</td></tr></table>

<!-- page: 93 -->

<table><tr><td></td><td colspan="2">ii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)kk is the encoded length of the certificate extension object,ll is the encoded length of the terminal sector hashmm is the placeholder for the terminal sector hash</td></tr><tr><td rowspan="7">Parameter</td><td>Certification Authority Reference</td><td>DETESTDVDE017</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTATDE017</td></tr><tr><td>Certificate Holder Authorization</td><td>Terminal, RI</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair AT_KEY_17</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair DV_KEY_17</td></tr></table>

# 2.4.17.5 AT_CERT_17d

<table><tr><td>ID</td><td>AT_CERT_17d</td></tr><tr><td>Purpose</td><td>This certificate is a regular terminal certificate, which is issued by the DV_CERT_17.It encodes access rights for the eID special function “Install Qualified Certificate”.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_L_18, Test case EAC2_ISO7816_L_20, Test caseEAC2_ISO7816_L_22, Test case EAC2_ISO7816_L_24, Test caseEAC2_ISO7816_L_27, Test case EAC2_ISO7816_L_28</td></tr><tr><td>Content definition</td><td><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 02 53 05 0000 00</code></pre> 0080F 25 06 gg5F 24 06 hh5F 37 ii jjaa is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body obcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,</td></tr></table>

<!-- page: 94 -->

<table><tr><td></td><td colspan="2">jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification Authority Reference</td><td>DETESTDVDE017</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTATDE017</td></tr><tr><td>Certificate Holder Authorization</td><td>Terminal, Install Qualified Certificate</td></tr><tr><td>Certificate effective date</td><td>\( CVCA_{eff} \)</td></tr><tr><td>Certificate expiration date</td><td>\( CVCA_{eff} + 1 month \)</td></tr><tr><td>Public Key reference</td><td>Public key of key pair AT KEY_17</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair DV KEY_17</td></tr></table>

# 2.4.17.6 AT_CERT_17e

<table><tr><td>ID</td><td colspan="2">AT_CERT_17e</td></tr><tr><td>Purpose</td><td colspan="2">This certificate is a regular terminal certificate, which is issued by the DV_CERT_17. It encodes access rights for the eID special function “Install Certificate”.</td></tr><tr><td>Version</td><td colspan="2">EAC2_1.0</td></tr><tr><td>Referred by</td><td colspan="2">Test case EAC2_ISO7816_Q_4</td></tr><tr><td>Content definition</td><td colspan="2"><pre><code>7F 21 aa7F 4E bb5F 29 01</code></pre> 00542 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 02 53 05 0000 00 00 405F 25 06 gg5F 24 06 hh5F 37 ii jjaa is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencenyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="3">Parameter</td><td>Certification AuthorityReference</td><td>DETESTDVDE017</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTATDE017</td></tr><tr><td>Certificate Holder Authorization</td><td>Terminal, Install Certificate</td></tr></table>

<!-- page: 95 -->

<table><tr><td rowspan="4"></td><td>Certificate effective date</td><td>\( CVCA_{eff} \)</td></tr><tr><td>Certificate expiration date</td><td>\( CVCA_{eff} + 1 \text{ month} \)</td></tr><tr><td>Public Key reference</td><td>Public key of key pair AT_KEY_17</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair DV_KEY_17</td></tr></table>

2.4.17.7 AT_CERT_17f

<table><tr><td>ID</td><td colspan="2">AT_CERT_17f</td></tr><tr><td>Purpose</td><td colspan="2">This certificate is a regular terminal certificate, which is issued by the DV_CERT_17. It encodes access rights for the eID special function “Age Verification”.</td></tr><tr><td>Version</td><td colspan="2">EAC2_1.0</td></tr><tr><td>Referred by</td><td colspan="2">Test case EAC2_ISO7816_L_17, Test case EAC2_ISO7816_O_9, Test case EAC2_ISO7816_Q_1, Test case EAC2_ISO7816_Q_2</td></tr><tr><td>Content definition</td><td colspan="2"><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 02 53 05 00 00 00</code></pre> 0015F 25 06 gg5F 24 06 hh5F 37 ii jj</td></tr><tr><td></td><td colspan="2">aa is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body electcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatethh is the placeholder for the BCD encoded expiration date of the certificatii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="6">Parameter</td><td>Certification AuthorityReference</td><td>DETESTDVDE017</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTATDE017</td></tr><tr><td>Certificate Holder Authorization</td><td>Terminal, Age Verification</td></tr><tr><td>Certificate effective date</td><td>CVC\( A_{eff} \)</td></tr><tr><td>Certificate expiration date</td><td>CVC\( A_{eff} \)+ 1 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair AT_KEY_17</td></tr></table>

<!-- page: 96 -->

<table><tr><td></td><td>Signing Key reference</td><td>Signed with the private key of key pairDV_KEY_17</td></tr></table>

2.4.17.8 AT_CERT_17g

<table><tr><td>ID</td><td colspan="2">AT_CERT_17g</td></tr><tr><td>Purpose</td><td colspan="2">This certificate is a regular terminal certificate, which is issued by the DV_CERT_17. It encodes access rights for the eID special function “Municipality ID Check”.</td></tr><tr><td>Version</td><td colspan="2">EAC2_1.0</td></tr><tr><td>Referred by</td><td colspan="2">Test case EAC2_ISO7816_L_19, Test case EAC2_ISO7816_O_10, Test case EAC2_ISO7816_Q_6, Test case EAC2_ISO7816_Q_7, Test case EAC2_ISO7816_Q_8, Test case EAC2_ISO7816_Q_10, Test case EAC2_ISO7816_Q_11, Test case EAC2_ISO7816_Q_13, Test case EAC2_ISO7816_Q_15</td></tr><tr><td>Content definition</td><td colspan="2"><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee fF5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 02 53 05 00 00 00 00</code></pre> 25F 25 06 gg5F 24 06 hh5F 37 ii jjaa is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencenyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification Authority Reference</td><td>DETESTDVDE017</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTATDE017</td></tr><tr><td>Certificate Holder Authorization</td><td>Terminal, Municipality ID Check</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair AT_KEY_17</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair DV_KEY_17</td></tr></table>

<!-- page: 97 -->

2.4.17.9 AT_CERT_17h

<table><tr><td>ID</td><td colspan="2">AT_CERT_17h</td></tr><tr><td>Purpose</td><td colspan="2">This certificate is a regular terminal certificate, which is issued by the DV_CERT_17. It encodes access rights for the eID special function “CAN allowed” and “Privileged Terminal”.</td></tr><tr><td>Version</td><td colspan="2">EAC2_1.1</td></tr><tr><td>Referred by</td><td colspan="2">Test case EAC2_ISO7816_L_37</td></tr><tr><td>Content definition</td><td colspan="2">7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 02 53 05 0000 00 00185F 25 06 gg5F 24 06 hh5F 37 ii jj</td></tr><tr><td></td><td colspan="2">aa is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencenyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatethh is the placeholder for the BCD encoded expiration date of the certificatii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="6">Parameter</td><td>Certification Authority Reference</td><td>DETESTDVDE017</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTATDE017</td></tr><tr><td>Certificate Holder Authorization</td><td>Terminal, CAN allowed, Privileged Terminal</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair AT_KEY_17</td></tr><tr><td>Signing Key reference</td><td colspan="2">Signed with the private key of key pair DV_KEY_17</td></tr></table>

2.4.17.10 AT_CERT_17i

<table><tr><td>ID</td><td>AT_CERT_17i</td></tr><tr><td>Purpose</td><td>This certificate is a regular terminal certificate, which is issued by the DV_CERT_17. It encodes access rights for the eID special function “PSA allowed” and “Privileged Terminal” and a sector public key.</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr></table>

<!-- page: 98 -->

<table><tr><td>Referred by</td><td colspan="2">, Test case EAC2_ISO7816_V_1,Test case EAC2_ISO7816_V_2, Test caseEAC2_ISO7816_V_3, Test case EAC2_ISO7816_V_4, Test case EAC2_ISO7816_V_5, Testcase EAC2_ISO7816_V_6, Test case EAC2_ISO7816_V_7, Test caseEAC2_ISO7816_V_8, Test case EAC2_ISO7816_V_9, Test case EAC2_ISO7816_V_10,Test case EAC2_ISO7816_V_11, Test case EAC2_ISO7816_V_12</td></tr><tr><td>Contentdefinition</td><td colspan="2"><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 02 53 05 0040 00 00 085F 25 06 gg5F 24 06 hh65 kk 73</code></pre> L73 06 09 04 00 7F 00 07 03 01 03 03 A0 L40 80 11mm 81 nn05F 37 ii jj</td></tr><tr><td></td><td colspan="2">aa is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencenyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)kk is the encoded length of the certificate extension object,ll is the encoded length of a domain parameter IDmm is the placeholder for the domain parameter IDnn is the encoded length of a sector public key hashoo is the placeholder for the second sector public key hash</td></tr><tr><td rowspan="7">Parameter</td><td>Certification Authority Reference</td><td>DETESTDVDE017</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTATDE017</td></tr><tr><td>Certificate Holder Authorization</td><td>Terminal, PSA allowed, Privileged Terminal</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair AT_KEY_17</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair DV_KEY_17</td></tr></table>

<!-- page: 99 -->

2.4.17.11 AT_CERT_17j

<table><tr><td>ID</td><td colspan="2">AT_CERT_17j</td></tr><tr><td>Purpose</td><td colspan="2">This certificate is a regular terminal certificate, which is issued by the DV_CERT_17. It encodes access rights for the eID special functions “Age Verification” and “Municipality ID Check”.</td></tr><tr><td>Version</td><td colspan="2">EAC2_1.1</td></tr><tr><td>Referred by</td><td colspan="2">Test case EAC2_ISO7816_Q_18</td></tr><tr><td>Content definition</td><td colspan="2"><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 02 53 05 00 00 00 00 035F 25 06 gg5F 24 06 hh5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencenyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification AuthorityReference</td><td>DETESTDVE017</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTATDE017</td></tr><tr><td>Certificate Holder Authorization</td><td>Terminal, Age Verification, Municipality ID Check</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair AT KEY_17</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair DV_KEY_17</td></tr></table>

<!-- page: 100 -->

# 2.4.18 Certificate Set 18

This certificate set consists of a regular certificate chain (DV -> AT) which is used for the tests regarding eID special functions. The DV certificate permits special eID functions while the terminal certificate may restrict this access. The DV certificate is a non-official certificate.

## 2.4.18.1 DV_CERT_18

<table><tr><td>ID</td><td colspan="2">DV_CERT_18</td></tr><tr><td>Purpose</td><td colspan="2">This certificate is a non-official DV certificate, which validity period starts at the effective date of the CVCA and expires after one month. The certificate permits access to all eID special functions.</td></tr><tr><td>Version</td><td colspan="2">EAC2_1.0</td></tr><tr><td>Referred by</td><td colspan="2">Test case EAC2_ISO7816_Q_5, Test case EAC2_ISO7816_Q_9, Test case EAC2_ISO7816_Q_14, Test case EAC2_ISO7816_Q_16, Test case EAC2_ISO7816_R_8</td></tr><tr><td>Content definition</td><td colspan="2"><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee fF5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 02 53 05 4040 00 00 FF5F 25 06 gg5F 24 06 hh5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate's public key,ff is the placeholder for the certificate's public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referenceny is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="6">Parameter</td><td>Certification AuthorityReference</td><td>As defined by the initial AT CVCA reference</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE018</td></tr><tr><td>Certificate Holder Authorization</td><td>non-official DV, eID-Specials (all)</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV KEY 18</td></tr></table>

<!-- page: 101 -->

<table><tr><td></td><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA KEY 17</td></tr></table>

2.4.18.2 AT_CERT_18a

<table><tr><td>ID</td><td>AT_CERT_18a</td></tr><tr><td>Version</td><td>deleted in version 1.00</td></tr></table>

2.4.18.3 AT_CERT_18b

<table><tr><td>ID</td><td>AT_CERT_18b</td></tr><tr><td>Version</td><td>deleted in version 1.00</td></tr></table>

2.4.18.4 AT_CERT_18c

<table><tr><td>ID</td><td>AT_CERT_18c</td></tr><tr><td>Purpose</td><td>This certificate is a regular terminal certificate, which is issued by the DV_CERT_18. It encodes access rights for the eID special function “RI”.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_R_8</td></tr><tr><td>Content definition</td><td><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 02 53 05 0000 00 00 045F 25 06 gg5F 24 06 hh65 kk 73</code></pre> L73 06 09 04 00 7F 00 07 03 01 03 02 80 11mm5F 37 ii jj</td></tr><tr><td></td><td>aa is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencenyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)kk is the encoded length of the certificate extension object,ll is the encoded length of the terminal sector hashmm is the placeholder for the terminal sector hash</td></tr></table>

<!-- page: 102 -->

<table><tr><td rowspan="7">Parameter</td><td>Certification Authority Reference</td><td>DETESTDVDE018</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTATDE018</td></tr><tr><td>Certificate Holder Authorization</td><td>Authentication Terminal, RI</td></tr><tr><td>Certificate effective date</td><td>\( CVCA_{eff} \)</td></tr><tr><td>Certificate expiration date</td><td>\( CVCA_{eff} + 1 month \)</td></tr><tr><td>Public Key reference</td><td>Public key of key pair AT_KEY_18</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair DV_KEY_18</td></tr></table>

# 2.4.18.5 AT_CERT_18d

<table><tr><td>ID</td><td>AT_CERT_18d</td></tr><tr><td>Version</td><td>deleted in version 1.00</td></tr></table>

# 2.4.18.6 AT_CERT_18e

<table><tr><td>ID</td><td>AT_CERT_18e</td></tr><tr><td>Version</td><td>deleted in version 1.00</td></tr></table>

# 2.4.18.7 AT_CERT_18f

<table><tr><td>ID</td><td>AT_CERT_18f</td></tr><tr><td>Purpose</td><td>This certificate is a regular terminal certificate, which is issued by the DV_CERT_18. It encodes access rights for the eID special function “Age Verification”.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_Q_5</td></tr><tr><td>Content definition</td><td><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 02 53 05 0000 00 00 015F 25 06 gg5F 24 06 hh5F 37 ii</code></pre> jjja is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referenceny is the placeholder for the Certificate Holder Reference (xx bytes)</td></tr></table>

<!-- page: 103 -->

<table><tr><td></td><td colspan="2">gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification Authority Reference</td><td>DETESTDVDE018</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTATDE018</td></tr><tr><td>Certificate Holder Authorization</td><td>Terminal, Age Verification</td></tr><tr><td>Certificate effective date</td><td>\( CVCA_{eff} \)</td></tr><tr><td>Certificate expiration date</td><td>\( CVCA_{eff} + 1 month \)</td></tr><tr><td>Public Key reference</td><td>Public key of key pair AT_KEY_18</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pairDV_KEY_18</td></tr></table>

2.4.18.8 AT_CERT_18g

<table><tr><td>ID</td><td>AT_CERT_18g</td></tr><tr><td>Purpose</td><td>This certificate is a regular terminal certificate, which is issued by the DV_CERT_18.It encodes access rights for the eID special function “Municipality ID Check”.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_Q_9, Test case EAC2_ISO7816_Q_14, Test caseEAC2_ISO7816_Q_16</td></tr><tr><td>Content definition</td><td><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 02 53 05 0000 00 00 025F 25 06 gg5F 24 06 hh5F 37 ii</code></pre> jjjaa is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referenceny is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr></table>

<!-- page: 104 -->

<table><tr><td rowspan="7">Parameter</td><td>Certification Authority Reference</td><td>DETESTDVDE018</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTATDE018</td></tr><tr><td>Certificate Holder Authorization</td><td>Terminal, Municipality ID Check</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff + 1 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair AT_KEY_18</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair DV_KEY_18</td></tr></table>

# 2.4.19 Certificate Set 19

This certificate set consists of a regular certificate chain (DV -> AT) which is used for the tests regarding eID read access. The DV certificate permits read access to all elementary files while the terminal certificate may restrict this access. The DV certificate is an official domestic certificate.

2.4.19.1 DV_CERT_19

<table><tr><td>ID</td><td>DV CERT 19</td></tr><tr><td>Purpose</td><td>This certificate is a regular DV certificate, which validity period starts at the effective date of the CVCA and expires after one month. The certificate permits read access to all elementary files</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_L_13 Template, Test case EAC2_ISO7816_L_15 Template, Test case EAC2_ISO7816_L16 Template, Test case EAC2_ISO7816_O_5 Template</td></tr><tr><td>Content definition</td><td><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee fF5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 02 53 05 803F FF FF 105F 25 06 gg5F 24 06 hh5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencenyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificate</td></tr></table>

<!-- page: 105 -->

<table><tr><td></td><td colspan="2">ii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification Authority Reference</td><td>As defined by the initial AT CVCA reference</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE019</td></tr><tr><td>Certificate Holder Authorization</td><td>Official domestic DV, Read Access (all), CAN allowed</td></tr><tr><td>Certificate effective date</td><td>\( CVCA_{eff} \)</td></tr><tr><td>Certificate expiration date</td><td>\( CVCA_{eff} + 1 \) month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV_KEY_19</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA_KEY_17</td></tr></table>

# 2.4.19.2 DV_CERT_19a

<table><tr><td>ID</td><td>DV_CERT_19a</td></tr><tr><td>Purpose</td><td>This certificate is a regular DV certificate, which validity period starts at the effective date of the CVCA and expires after one month. The certificate permits read access to all elementary files. It is a copy of DV_CERT_19 with the exception that all RFU bits within CHAT are set to 1.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_L_36</td></tr><tr><td>Content definition</td><td>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 02 53 05 80BF FF FF 105F 25 06 gg5F 24 06 hh5F 37 ii jj</td></tr><tr><td></td><td>aa is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referenceny is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr></table>

<!-- page: 106 -->

<table><tr><td rowspan="7">Parameter</td><td>Certification Authority Reference</td><td>As defined by the initial AT CVCA reference</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE019</td></tr><tr><td>Certificate Holder Authorization</td><td>Official domestic DV, Read Access (all), RFU=1, CAN allowed</td></tr><tr><td>Certificate effective date</td><td>\(CVCA_{eff}\)</td></tr><tr><td>Certificate expiration date</td><td>\(CVCA_{eff}+ 1 month\)</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV_KEY_19</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA_KEY_17</td></tr></table>

# 2.4.19.3 AT_CERT_19_Template

<table><tr><td>ID</td><td colspan="2">AT_CERT_19_template</td></tr><tr><td>Purpose</td><td colspan="2">This certificate defines a template of a regular terminal certificate, which is issued by the DV_CERT_19. The access rights are defined in a separate table</td></tr><tr><td>Version</td><td colspan="2">see Table 1</td></tr><tr><td>Referred by</td><td colspan="2">see Table 1</td></tr><tr><td>Content definition</td><td colspan="2"><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 02</code></pre> &lt;AC-DO&gt;5F 25 06 gg5F 24 06 hh5F 37 ii jjaa is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencenyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatethh is the placeholder for the BCD encoded expiration date of the certificatii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td colspan="2"></td></tr><tr><td rowspan="3">Parameter</td><td>Certification AuthorityReference</td><td>DETESTDVDE019</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTATDE019</td></tr><tr><td>Certificate Holder Authorization</td><td>see Table 1, column CHA, CAN allowed</td></tr></table>

<!-- page: 107 -->

<table><tr><td rowspan="4"></td><td>Certificate effective date</td><td>\( CVCA_{eff} \)</td></tr><tr><td>Certificate expiration date</td><td>\( CVCA_{eff} + 1 \text{ month} \)</td></tr><tr><td>Public Key reference</td><td>Public key of key pair AT_KEY_19</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair DV_KEY_19</td></tr></table>

<!-- page: 108 -->

2.4.19.4 AT_CERT_19a to AT_CERT_19w

<table><tr><td>ID</td><td>Purpose</td><td>Version</td><td>Referred by</td><td>AC-DO</td><td>CHA</td></tr><tr><td>AT CERT 19a</td><td>Read access DG1</td><td>EAC2 1.0</td><td>EAC2 ISO7816 L 13a</td><td>53 05 00 00 00 01 10</td><td>Terminal, read DG1</td></tr><tr><td>AT CERT 19b</td><td>Read access DG2</td><td>EAC2 1.0</td><td>EAC2 ISO7816 L 13b</td><td>53 05 00 00 00 02 10</td><td>Terminal, read DG2</td></tr><tr><td>AT CERT 19c</td><td>Read access DG3</td><td>EAC2 1.0</td><td>EAC2 ISO7816 L 13c</td><td>53 05 00 00 00 04 10</td><td>Terminal, read DG3</td></tr><tr><td>AT CERT 19d</td><td>Read access DG4</td><td>EAC2 1.0</td><td>EAC2 ISO7816 L 13d</td><td>53 05 00 00 00 08 10</td><td>Terminal, read DG4</td></tr><tr><td>AT CERT 19e</td><td>Read access DG5</td><td>EAC2 1.0</td><td>EAC2 ISO7816 L 13e</td><td>53 05 00 00 00 10 10</td><td>Terminal, read DG5</td></tr><tr><td>AT CERT 19f</td><td>Read access DG6</td><td>EAC2 1.0</td><td>EAC2 ISO7816 L 13f</td><td>53 05 00 00 00 20 10</td><td>Terminal, read DG6</td></tr><tr><td>AT CERT 19g</td><td>Read access DG7</td><td>EAC2 1.0</td><td>EAC2 ISO7816 L 13g</td><td>53 05 00 00 00 40 10</td><td>Terminal, read DG7</td></tr><tr><td>AT CERT 19h</td><td>Read access DG8</td><td>EAC2 1.0</td><td>EAC2 ISO7816 L 13h</td><td>53 05 00 00 00 80 10</td><td>Terminal, read DG8</td></tr><tr><td>AT CERT 19i</td><td>Read access DG9</td><td>EAC2 1.0</td><td>EAC2 ISO7816 L 13i</td><td>53 05 00 00 01 00 10</td><td>Terminal, read DG9</td></tr><tr><td>AT CERT 19j</td><td>Read access DG10</td><td>EAC2 1.0</td><td>EAC2 ISO7816 L 13j</td><td>53 05 00 00 02 00 10</td><td>Terminal, read DG10</td></tr><tr><td>AT CERT 19k</td><td>Read access DG11</td><td>EAC2 1.0</td><td>EAC2 ISO7816 L 13k</td><td>53 05 00 00 04 00 10</td><td>Terminal, read DG11</td></tr><tr><td>AT CERT 19l</td><td>Read access DG12</td><td>EAC2 1.0</td><td>EAC2 ISO7816 L 13l</td><td>53 05 00 00 08 00 10</td><td>Terminal, read DG12</td></tr><tr><td>AT CERT 19m</td><td>Read access DG13</td><td>EAC2 1.0</td><td>EAC2 ISO7816 L 13m</td><td>53 05 00 00 10 00 10</td><td>Terminal, read DG13</td></tr><tr><td>AT CERT 19n</td><td>Read access DG14</td><td>EAC2 1.0</td><td>EAC2 ISO7816 L 13n</td><td>53 05 00 00 20 00 10</td><td>Terminal, read DG14</td></tr><tr><td>AT CERT 19o</td><td>Read access DG15</td><td>EAC2 1.0</td><td>EAC2 ISO7816 L 13o</td><td>53 05 00 00 40 00 10</td><td>Terminal, read DG15</td></tr><tr><td>AT CERT 19p</td><td>Read access DG16</td><td>EAC2 1.0</td><td>EAC2 ISO7816 L 13p</td><td>53 05 00 00 80 00 10</td><td>Terminal, read DG16</td></tr><tr><td>AT_CERT_19q</td><td>Read access DG17</td><td>EAC2_1.0</td><td>EAC2 ISO7816 L 13q,EAC2_ISO7816 L_15q,EAC2_ISO7816 L 16q</td><td>53 05 00 01 00 00 10</td><td>Terminal, read DG17</td></tr><tr><td>AT_CERT_19r</td><td>Read access DG18</td><td>EAC2_1.0</td><td>EAC2 ISO7816 L 13r,EAC2_ISO7816 L_15r,EAC2_ISO7816 L 16r</td><td>53 05 00 02 00 00 10</td><td>Terminal, read DG18</td></tr><tr><td>AT CERT_19s</td><td>Read access DG19</td><td>EAC2_1.0</td><td>EAC2 ISO7816 L 13s,</td><td>53 05 00 04 00 00 10</td><td>Terminal, read DG19</td></tr></table>

<!-- page: 109 -->

<table><tr><td></td><td></td><td></td><td>EAC2_ISO7816_L_15s,EAC2_ISO7816_L_16s</td><td></td><td></td></tr><tr><td>AT_CERT_19t</td><td>Read access DG20</td><td>EAC2_1.0</td><td>EAC2_ISO7816_L_13t,EAC2_ISO7816_L_15t,EAC2_ISO7816_L_16t</td><td>53 05 00 08 00 00 10</td><td>Terminal, read DG20</td></tr><tr><td>AT_CERT_19u</td><td>Read access DG21</td><td>EAC2_1.0</td><td>EAC2_ISO7816_L_13u,EAC2_ISO7816_L_15u,EAC2_ISO7816_L_16u</td><td>53 05 00 10 00 00 10</td><td>Terminal, read DG21</td></tr><tr><td>AT_CERT_19v</td><td>Read access DG22</td><td>EAC2_1.1</td><td>EAC2_ISO7816_L_13v,EAC2_ISO7816_L_15v,EAC2_ISO7816_L_16v</td><td>53 05 00 20 00 00 10</td><td>Terminal, read DG22</td></tr><tr><td>AT_CERT_19w</td><td>Read access DG1</td><td>EAC2_1.0</td><td>EAC2_ISO7816_L_36</td><td>53 05 00 80 00 01 10</td><td>Terminal, read DG1, RFU=1</td></tr></table>

Table 1: Authorization of Authentication Terminals, Certificate issued by DV_CERT_19

<!-- page: 110 -->

# 2.4.20 Certificate Set 20

This certificate set consists of a regular certificate chain (DV -> AT) which is used for the tests regarding eID read access. The DV certificate permits read access to all elementary files while the terminal certificate may restrict this access. The DV certificate is a non-official certificate.

2.4.20.1 DV_CERT_20

<table><tr><td>ID</td><td colspan="2">DV_CERT_20</td></tr><tr><td>Purpose</td><td colspan="2">This certificate is a non-official DV certificate, which validity period starts at the effective date of the CVCA and expires after one month. The certificate permits read access to all elementary files</td></tr><tr><td>Version</td><td colspan="2">EAC2_1.0</td></tr><tr><td>Referred by</td><td colspan="2">Test case EAC2_ISO7816_L_14 Template, Test case EAC2_ISO7816_O_6 Template</td></tr><tr><td>Content definition</td><td colspan="2"><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 02 53 05 403F FF FF 005F 25 06 gg5F 24 06 hh5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatethh is the placeholder for the BCD encoded expiration date of the certificatii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="6">Parameter</td><td>Certification AuthorityReference</td><td>As defined by the initial AT CVCA reference</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE020</td></tr><tr><td>Certificate Holder Authorization</td><td>non-official DV</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV_KEY_20</td></tr></table>

<!-- page: 111 -->

<table><tr><td></td><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA KEY 17</td></tr></table>

2.4.20.2 AT_CERT_20_Template

<table><tr><td>ID</td><td colspan="2">AT_CERT_20a</td></tr><tr><td>Purpose</td><td colspan="2">This certificate defines a template of a regular terminal certificate, which is issued by the DV_CERT_20. The access rights are defined in a separate table.</td></tr><tr><td>Version</td><td colspan="2">see Table 2</td></tr><tr><td>Referred by</td><td colspan="2">see Table 2</td></tr><tr><td>Content definition</td><td colspan="2"><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 02</code></pre> &lt;AC-DO&gt;5F 25 06 gg5F 24 06 hh5F 37 ii jjaa is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referenceny is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td colspan="2">Parameter</td><td>Certification AuthorityReference</td><td>DETESTDVDE020</td></tr><tr><td rowspan="7" colspan="2"></td><td>Certificate Holder Reference</td><td>DETESTATDE020</td></tr><tr><td>Certificate Holder Authorization</td><td>See Table 2, column CHA</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair AT KEY_20</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair DV_KEY_20</td></tr></table>

<!-- page: 112 -->

2.4.20.3 AT_CERT_20a to AT_CERT_20v

<table><tr><td>ID</td><td>Purpose</td><td>Version</td><td>Referred by</td><td colspan="5">AC-DO</td><td>CHA</td></tr><tr><td>AT CERT 20a</td><td>Read access DG1</td><td>EAC2 1.0</td><td>EAC2 ISO7816 L 14a</td><td>53</td><td>05</td><td>00</td><td>00</td><td>00</td><td>01 00</td></tr><tr><td>AT CERT 20b</td><td>Read access DG2</td><td>EAC2 1.0</td><td>EAC2 ISO7816 L 14b</td><td>53</td><td>05</td><td>00</td><td>00</td><td>00</td><td>02 00</td></tr><tr><td>AT CERT 20c</td><td>Read access DG3</td><td>EAC2 1.0</td><td>EAC2 ISO7816 L 14c</td><td>53</td><td>05</td><td>00</td><td>00</td><td>00</td><td>04 00</td></tr><tr><td>AT CERT 20d</td><td>Read access DG4</td><td>EAC2 1.0</td><td>EAC2 ISO7816 L 14d</td><td>53</td><td>05</td><td>00</td><td>00</td><td>00</td><td>08 00</td></tr><tr><td>AT CERT 20e</td><td>Read access DG5</td><td>EAC2 1.0</td><td>EAC2 ISO7816 L 14e</td><td>53</td><td>05</td><td>00</td><td>00</td><td>00</td><td>10 00</td></tr><tr><td>AT CERT 20f</td><td>Read access DG6</td><td>EAC2 1.0</td><td>EAC2 ISO7816 L 14f</td><td>53</td><td>05</td><td>00</td><td>00</td><td>00</td><td>20 00</td></tr><tr><td>AT CERT 20g</td><td>Read access DG7</td><td>EAC2 1.0</td><td>EAC2 ISO7816 L 14g</td><td>53</td><td>05</td><td>00</td><td>00</td><td>00</td><td>40 00</td></tr><tr><td>AT CERT 20h</td><td>Read access DG8</td><td>EAC2 1.0</td><td>EAC2 ISO7816 L 14h</td><td>53</td><td>05</td><td>00</td><td>00</td><td>00</td><td>80 00</td></tr><tr><td>AT CERT 20i</td><td>Read access DG9</td><td>EAC2 1.0</td><td>EAC2 ISO7816 L 14i</td><td>53</td><td>05</td><td>00</td><td>00</td><td>01</td><td>00 00</td></tr><tr><td>AT CERT 20j</td><td>Read access DG10</td><td>EAC2 1.0</td><td>EAC2 ISO7816 L 14j</td><td>53</td><td>05</td><td>00</td><td>00</td><td>02</td><td>00 00</td></tr><tr><td>AT CERT 20k</td><td>Read access DG11</td><td>EAC2 1.0</td><td>EAC2 ISO7816 L 14k</td><td>53</td><td>05</td><td>00</td><td>00</td><td>04</td><td>00 00</td></tr><tr><td>AT CERT 20l</td><td>Read access DG12</td><td>EAC2 1.0</td><td>EAC2 ISO7816 L 14l</td><td>53</td><td>05</td><td>00</td><td>00</td><td>08</td><td>00 00</td></tr><tr><td>AT CERT 20m</td><td>Read access DG13</td><td>EAC2 1.0</td><td>EAC2 ISO7816 L 14m</td><td>53</td><td>05</td><td>00</td><td>00</td><td>10</td><td>00 00</td></tr><tr><td>AT CERT 20n</td><td>Read access DG14</td><td>EAC2 1.0</td><td>EAC2 ISO7816 L 14n</td><td>53</td><td>05</td><td>00</td><td>00</td><td>20</td><td>00 00</td></tr><tr><td>AT CERT 20o</td><td>Read access DG15</td><td>EAC2 1.0</td><td>EAC2 ISO7816 L 14o</td><td>53</td><td>05</td><td>00</td><td>00</td><td>40</td><td>00 00</td></tr><tr><td>AT CERT 20p</td><td>Read access DG16</td><td>EAC2 1.0</td><td>EAC2 ISO7816 L 14p</td><td>53</td><td>05</td><td>00</td><td>00</td><td>80</td><td>00 00</td></tr><tr><td>AT CERT 20q</td><td>Read access DG17</td><td>EAC2 1.0</td><td>EAC2 ISO7816 L 14q</td><td>53</td><td>05</td><td>00</td><td>01</td><td>00</td><td>00 00</td></tr><tr><td>AT CERT 20r</td><td>Read access DG18</td><td>EAC2 1.0</td><td>EAC2 ISO7816 L 14r</td><td>53</td><td>05</td><td>00</td><td>02</td><td>00</td><td>00 00</td></tr><tr><td>AT CERT 20s</td><td>Read access DG19</td><td>EAC2 1.0</td><td>EAC2 ISO7816 L 14s</td><td>53</td><td>05</td><td>00</td><td>04</td><td>00</td><td>00 00</td></tr><tr><td>AT CERT 20t</td><td>Read access DG20</td><td>EAC2 1.0</td><td>EAC2 ISO7816 L 14t</td><td>53</td><td>05</td><td>00</td><td>08</td><td>00</td><td>00 00</td></tr><tr><td>AT CERT 20u</td><td>Read access DG21</td><td>EAC2 1.0</td><td>EAC2 ISO7816 L 14u</td><td>53</td><td>05</td><td>00</td><td>10</td><td>00</td><td>00 00</td></tr><tr><td>AT CERT 20v</td><td>Read access DG22</td><td>EAC2 1.1</td><td>EAC2 ISO7816 L 14v</td><td>53</td><td>05</td><td>00</td><td>20</td><td>00</td><td>00 00</td></tr></table>

Table 2: Authorization of Authentication Terminals, Certificate issued by DV_CERT_20

<!-- page: 113 -->

# 2.4.21 Certificate Set 21

This certificate set consists of a regular certificate chain (DV -> AT) which is used for the tests regarding eID write access. The DV certificate permits write access to all elementary files while the terminal certificate may restrict this access. The DV certificate is an official domestic certificate.

## 2.4.21.1 DV_CERT_21

<table><tr><td>ID</td><td colspan="2">DV_CERT_21</td></tr><tr><td>Purpose</td><td colspan="2">This certificate is a regular DV certificate, which validity period starts at the effective date of the CVCA and expires after one month. The certificate permits write access to all elementary files</td></tr><tr><td>Version</td><td colspan="2">EAC2_1.0</td></tr><tr><td>Referred by</td><td colspan="2">Test case EAC2_ISO7816_L_15 Template, Test case EAC2_ISO7816_O_7 Template</td></tr><tr><td>Content definition</td><td colspan="2"><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 02 53 05 BF00 00 00 105F 25 06 gg5F 24 06 hh5F 37 ii</code></pre> jjjaa is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (ec bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatethh is the placeholder for the BCD encoded expiration date of the certificatii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="6">Parameter</td><td>Certification AuthorityReference</td><td>As defined by the initial AT CVCA reference</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE021</td></tr><tr><td>Certificate Holder Authorization</td><td>Official domestic DV, write access (all), CAN allowed</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV_KEY_21</td></tr></table>

<!-- page: 114 -->

<table><tr><td></td><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA KEY 17</td></tr></table>

2.4.21.2 AT_CERT_21_Template

<table><tr><td>ID</td><td colspan="2">AT_CERT_21_template</td></tr><tr><td>Purpose</td><td colspan="2">This certificate defines a template of a regular terminal certificate, which is issued by the DV_CERT_21. The access rights are defines in a separate table</td></tr><tr><td>Version</td><td colspan="2">See Table 3</td></tr><tr><td>Referred by</td><td colspan="2">See Table 3</td></tr><tr><td>Content definition</td><td colspan="2">7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 02</td></tr><tr><td>Parameter</td><td>Certification Authority Reference</td><td>DETESTDVDE021</td></tr><tr><td></td><td>Certificate Holder Reference</td><td>DETESTATDE021</td></tr><tr><td></td><td>Certificate Holder Authorization</td><td>See Table 3, column CHA, CAN allowed</td></tr><tr><td></td><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td></td><td>Certificate expiration date</td><td>CVCAeff+ 1 month</td></tr><tr><td></td><td>Public Key reference</td><td>Public key of key pair AT_KEY_21</td></tr><tr><td></td><td>Signing Key reference</td><td>Signed with the private key of key pair DV_KEY_21</td></tr></table>

<!-- page: 115 -->

2.4.21.3 AT_CERT_21a to AT_CERT_21f

<table><tr><td>ID</td><td>Purpose</td><td>Version</td><td>Referred by</td><td>AC-DO</td><td>CHA</td></tr><tr><td>AT CERT 21a</td><td>R/W access DG17</td><td>EAC2 1.03</td><td>EAC2 ISO7816 L 15a</td><td>53 05 20 00 00 00 10</td><td>Terminal, r/w DG17</td></tr><tr><td>AT CERT 21b</td><td>R/W access DG18</td><td>EAC2 1.03</td><td>EAC2 ISO7816 L 15b</td><td>53 05 10 00 00 00 10</td><td>Terminal, r/w DG18</td></tr><tr><td>AT CERT 21c</td><td>R/W access DG19</td><td>EAC2 1.03</td><td>EAC2 ISO7816 L 15c</td><td>53 05 08 00 00 00 00 10</td><td>Terminal, r/w DG19</td></tr><tr><td>AT CERT 21d</td><td>R/W access DG20</td><td>EAC2 1.03</td><td>EAC2 ISO7816 L 15d</td><td>53 05 04 00 00 00 00 10</td><td>Terminal, r/w DG20</td></tr><tr><td>AT CERT 21e</td><td>R/W access DG21</td><td>EAC2 1.03</td><td>EAC2 ISO7816 L 15e</td><td>53 05 02 00 00 00 00 10</td><td>Terminal, r/w DG21</td></tr><tr><td>AT CERT 21f</td><td>R/W access DG22</td><td>EAC2 1.1</td><td>EAC2 ISO7816 L 15f</td><td>53 05 01 0 00 00 00 10</td><td>Terminal, r/w DG22</td></tr></table>

Table 3: Authorization of Authentication Terminals, Certificate issued by DV_CERT_21

<!-- page: 116 -->

# 2.4.22 Certificate Set 22

This certificate set consists of a regular certificate chain (DV -> AT) which is used for the tests regarding eID write access. The DV certificate permits write access to all elementary files while the terminal certificate may restrict this access. The DV certificate is a non-official certificate.

2.4.22.1 DV_CERT_22

<table><tr><td>ID</td><td colspan="2">DV_CERT_22</td></tr><tr><td>Purpose</td><td colspan="2">This certificate is a non-official DV certificate, which validity period starts at the effective date of the CVCA and expires after one month. The certificate permits write access to all elementary files</td></tr><tr><td>Version</td><td colspan="2">EAC2_1.0</td></tr><tr><td>Referred by</td><td colspan="2">Test case EAC2_ISO7816_L_16 Template, Test case EAC2_ISO7816_O_8 Template</td></tr><tr><td>Content definition</td><td colspan="2">7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 02 53 05 7F 00 00 00 005F 25 06 gg5F 24 06 hh5F 37 ii jj</td></tr><tr><td></td><td colspan="2">aa is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (ec bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referency is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatethh is the placeholder for the BCD encoded expiration date of the certificatii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="6">Parameter</td><td>Certification Authority Reference</td><td>As defined by the initial AT CVCA reference</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE022</td></tr><tr><td>Certificate Holder Authorization</td><td>non-official DV, write access (all)</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV_KEY_22</td></tr></table>

<!-- page: 117 -->

<table><tr><td></td><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA KEY 17</td></tr></table>

2.4.22.2 AT_CERT_22_Template

<table><tr><td>ID</td><td colspan="2">AT_CERT_22a</td></tr><tr><td>Purpose</td><td colspan="2">This certificate defines a template of a regular terminal certificate, which is issued by the DV_CERT_22. The access rights are defined in a separate table.</td></tr><tr><td>Version</td><td colspan="2">See Table 4</td></tr><tr><td>Referred by</td><td colspan="2">See Table 4</td></tr><tr><td>Content definition</td><td colspan="2">7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 02</td></tr><tr><td>Parameter</td><td>Certification Authority Reference</td><td>DETESTDVDE022</td></tr><tr><td></td><td>Certificate Holder Reference</td><td>DETESTATDE022</td></tr><tr><td></td><td>Certificate Holder Authorization</td><td>Table 4, column CHA</td></tr><tr><td></td><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td></td><td>Certificate expiration date</td><td>CVCAeff+ 1 month</td></tr><tr><td></td><td>Public Key reference</td><td>Public key of key pair AT_KEY_22</td></tr><tr><td></td><td>Signing Key reference</td><td>Signed with the private key of key pair DV_KEY_22</td></tr></table>

<!-- page: 118 -->

2.4.22.3 AT_CERT_22a to AT_CERT_22f

<table><tr><td>ID</td><td>Purpose</td><td>Version</td><td>Referred by</td><td>AC-DO</td><td>CHA</td></tr><tr><td>AT CERT 22a</td><td>R/W access DG17</td><td>EAC2 1.03</td><td>EAC2 ISO7816 L 16a</td><td>53 05 20 00 00 00 00</td><td>Terminal, r/w DG17</td></tr><tr><td>AT CERT 22b</td><td>R/W access DG18</td><td>EAC2 1.03</td><td>EAC2 ISO7816 L 16b</td><td>53 05 10 00 00 00 00</td><td>Terminal, r/w DG18</td></tr><tr><td>AT CERT 22c</td><td>R/W access DG19</td><td>EAC2 1.03</td><td>EAC2 ISO7816 L 16c</td><td>53 05 08 00 00 00 00 00</td><td>Terminal, r/w DG19</td></tr><tr><td>AT CERT 22d</td><td>R/W access DG20</td><td>EAC2 1.03</td><td>EAC2 ISO7816 L 16d</td><td>53 05 04 00 00 00 00 00</td><td>Terminal, r/w DG20</td></tr><tr><td>AT CERT 22e</td><td>R/W access DG21</td><td>EAC2 1.03</td><td>EAC2 ISO7816 L 16e</td><td>53 05 02 00 00 00 00 00</td><td>Terminal, r/w DG21</td></tr><tr><td>AT CERT 22f</td><td>R/W access DG22</td><td>EAC2 1.1</td><td>EAC2 ISO7816 L 16f</td><td>53 05 01 00 00 00 00 00</td><td>Terminal, r/w DG22</td></tr></table>

Table 4: Authorization of Authentication Terminals, Certificate issued by DV_CERT_22

<!-- page: 119 -->

# 2.4.23 Certificate Set 23

This certificate set defines a link certificate used for the tests about the trust point update mechanism.

2.4.23.1 LINK_CERT_23a

<table><tr><td>ID</td><td colspan="2">LINK_CERT_23a</td></tr><tr><td>Purpose</td><td colspan="2">This certificate is a link certificate, which validity period starts one day before the original CVCA certificate expires.</td></tr><tr><td>Version</td><td colspan="2">EAC2_1.0</td></tr><tr><td>Referred by</td><td colspan="2">Test case EAC2_ISO7816_M_7</td></tr><tr><td>Content definition</td><td colspan="2"><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 02 53 05 FF7F FF FF5F 25 06 gg5F 24 06</code></pre> hhoptional: 65 vv ww5F 37 ij jjaa is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referenceny is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatethh is the placeholder for the BCD encoded expiration date of the certificatii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)vv is the encoded length of the certificate extension,ww is the placeholder for the certificate extension (vv bytes)</td></tr><tr><td rowspan="6">Parameter</td><td>Certification AuthorityReference</td><td>As defined by the initial AT CVCA reference</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTLINKDE23A</td></tr><tr><td>Certificate Holder Authorization</td><td>CVCA, read access to all DG, all eID functions</td></tr><tr><td>Certificate effective date</td><td>CVCAexp- 1 day</td></tr><tr><td>Certificate expiration date</td><td>CVCAexp+ 3 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair AT CVCA KEY 23a</td></tr></table>

<!-- page: 120 -->

<table><tr><td rowspan="2"></td><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA KEY 17</td></tr><tr><td>Certificate Extension</td><td>As defined by CVCA</td></tr></table>

2.4.23.2 LINK_CERT_23b

<table><tr><td>ID</td><td colspan="2">LINK_CERT_23b</td></tr><tr><td>Purpose</td><td colspan="2">This certificate is a link certificate, which validity period starts one month before the previous CVCA certificate expires.</td></tr><tr><td>Version</td><td colspan="2">EAC2_1.0</td></tr><tr><td>Referred by</td><td colspan="2">Test case EAC2_ISO7816_M_7</td></tr><tr><td>Content definition</td><td colspan="2"><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 02 53 05 FF7F FF FF FF5F 25 06 gg5F 24 06</code></pre> hhoptional: 65 vv ww5F 37 ii jjjaa is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencenyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)vv is the encoded length of the certificate extension,ww is the placeholder for the certificate extension (vv bytes)</td></tr><tr><td rowspan="6">Parameter</td><td>Certification AuthorityReference</td><td>DETESTLINKDE23A</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTLINKDE23B</td></tr><tr><td>Certificate Holder Authorization</td><td>CVCA, read access to all DG, all eID functions</td></tr><tr><td>Certificate effective date</td><td>CVCAexp+ 2 month</td></tr><tr><td>Certificate expiration date</td><td>CVCAexp+ 5 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair AT_CVCA_KEY_23b</td></tr></table>

<!-- page: 121 -->

<table><tr><td rowspan="2"></td><td>Signing Key reference</td><td>Signed with the private key of key pair AT CVCA KEY 23a</td></tr><tr><td>Certificate Extension</td><td>As defined by CVCA</td></tr></table>

2.4.23.3 DV_CERT_23

<table><tr><td>ID</td><td colspan="2">DV_CERT_23</td></tr><tr><td>Purpose</td><td colspan="2">This certificate is a domestic DV certificate, which was issued by the previous AT CVCA.</td></tr><tr><td>Version</td><td colspan="2">EAC2_1.0</td></tr><tr><td>Referred by</td><td colspan="2">Test case EAC2_ISO7816_M_7</td></tr><tr><td>Content definition</td><td colspan="2">7F 21_aa7F 4E_bb5F 29_01_0042_cc_dd7F 49_ee_ff5F 20_xx_yy7F 4C_0E_06_09_04_00_7F_00_07_03_01_02_02_53_05_803F 25_06_gg5F 24_06_hh5F 37_ii_jjaa is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencenyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatethh is the placeholder for the BCD encoded expiration date of the certificatii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification AuthorityReference</td><td>DETESTLINKDE23B</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE023</td></tr><tr><td>Certificate Holder Authorization</td><td>domestic DV, read access all DGs</td></tr><tr><td>Certificate effective date</td><td>CVCAexp+ 4 month</td></tr><tr><td>Certificate expiration date</td><td>CVCAexp+ 5 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV_KEY_23</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pairAT_CVCA_KEY_23b</td></tr></table>

<!-- page: 122 -->

# 2.4.24 Certificate Set 24

This certificate set consists of a regular certificate chain (DV -> AT) which is used for the tests regarding Restricted Identification. The DV certificate permits special eID functions while the terminal certificate may restrict this access. The DV certificate is an official domestic certificate.

## 2.4.24.1 DV_CERT_24

<table><tr><td>ID</td><td colspan="2">DV CERT 24</td></tr><tr><td>Purpose</td><td colspan="2">This certificate is a official DV certificate, which validity period starts at the effective date of the CVCA and expires after one month. The certificate permits RI special function.</td></tr><tr><td>Version</td><td colspan="2">EAC2 1.0</td></tr><tr><td>Referred by</td><td colspan="2">Test case EAC2 ISO7816 R 10, Test case EAC2 ISO7816 R 12</td></tr><tr><td>Content definition</td><td colspan="2"><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 02 53 05 8000 00 00 045F 25 06 gg5F 24 06 hh5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referenceny is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification AuthorityReference</td><td>As defined by the initial AT CVCA reference</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE024</td></tr><tr><td>Certificate Holder Authorization</td><td>official DV, eID-Special RI</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV_KEY 24</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA_KEY_17</td></tr></table>

<!-- page: 123 -->

2.4.24.2 AT_CERT_24

<table><tr><td>ID</td><td colspan="2">AT_CERT_24</td></tr><tr><td>Purpose</td><td colspan="2">This certificate is a regular terminal certificate, which is issued by the DV_CERT_24. It encodes access rights for the eID special function “RI” and two sector public keys.</td></tr><tr><td>Version</td><td colspan="2">EAC2_1.0</td></tr><tr><td>Referred by</td><td colspan="2">Test case EAC2_ISO7816_R_10, Test case EAC2_ISO7816_R_12</td></tr><tr><td>Content definition</td><td colspan="2"><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 02 53 05 0000 00 00 045F 25 06 gg5F 24 06 hh65 kk 73</code></pre> L73 06 09 04 00 7F 00 07 03 01 03 02 80 11mm 81 ll nn5F 37 ii jj</td></tr><tr><td></td><td colspan="2">aa is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referenceny is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatethh is the placeholder for the BCD encoded expiration date of the certificatii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)kk is the encoded length of the certificate extension object,ll is the encoded length of a sector public key hashmm is the placeholder for the first sector public key hashnn is the placeholder for the second sector public key hash</td></tr><tr><td rowspan="7">Parameter</td><td>Certification AuthorityReference</td><td>DETESTDVDE024</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTATDE024</td></tr><tr><td>Certificate Holder Authorization</td><td>Terminal, RI</td></tr><tr><td>Certificate effective date</td><td>\( CVCA_{eff} \)</td></tr><tr><td>Certificate expiration date</td><td>\( CVCA_{eff} + 1 \) month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair AT KEY 24</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair DV KEY 24</td></tr></table>

<!-- page: 124 -->

# 2.4.25 Certificate Set 25

Deleted in version 1.00 RC

# 2.4.26 Certificate Set 26

Deleted in version 1.00 RC

# 2.4.27 Certificate Set 27

Deleted in version 1.1.

# 2.4.28 Certificate Set 28

Deleted in version 1.1.

# 2.4.29 Certificate Set 29

Deleted in version 1.1.

# 2.4.30 Certificate Set 30

The certificate set follows a certification scheme where the DV permits access to compare data groups. The right to compare data groups is encoded in additional Authorization Extensions.

2.4.30.1 DV_CERT_30

<table><tr><td>ID</td><td>DV_CERT_30</td></tr><tr><td>Purpose</td><td>This certificate is a regular DV certificate, which validity period starts at the effective date of the CVCA and expires after one month. The certificate permits access to all eID special functions. It also permits compare access to DG1 to DG22 for testing compare permissions in Authorization Extensions.</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_U_1_Template, Test case EAC2_ISO7816_U_2_Template, Test case EAC2_ISO7816_U_3_Template, Test case EAC2_ISO7816_U_4_Template</td></tr><tr><td>Content definition</td><td>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 02 53 05 807F FF FF FF5F 25 06 gg5F 24 06 hh65 kk 73 11 06 0A 04 00 7F 00 07 03 01 02 02 01 80</td></tr></table>

<!-- page: 125 -->

<table><tr><td></td><td colspan="2"><pre><code>06 00 00 00 3F FF FF5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,kk is the encoded length of the certificate extension objectll is the encoded length of the Discretionary Data Templatejj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification AuthorityReference</td><td>As defined by the initial AT CVCA reference</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE030</td></tr><tr><td>Certificate Holder Authorization</td><td>Official domestic DV, eID-Specials (all)</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV_KEY_30</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pairCVCA_KEY_17</td></tr></table>

2.4.30.2 AT_CERT_30_Template

<table><tr><td>ID</td><td>AT_CERT_30_template</td></tr><tr><td>Purpose</td><td>This certificate is a regular terminal certificate, which is issued by the DV_CERT_30. It encodes access rights for the eID special function “Compare DGx” in Authorization Extensions.</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_U_1_Template, Test case EAC2_ISO7816_U_2_Template, Test case EAC2_ISO7816_U_3_Template, Test case EAC2_ISO7816_U_4_Template</td></tr><tr><td>Content definition</td><td>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 02 53 05 007F FF FF FF5F 25 06 gg5F 24 06 hh65 kk 73 11 06 0A 04 00 7F 00 07 03 01 02 02 01</td></tr></table>

<!-- page: 126 -->

<table><tr><td></td><td colspan="2"></td></tr><tr><td></td><td colspan="2">aa is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificatekk is the encoded length of the certificate extension objectll is the encoded length of the Discretionary Data Objectii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification AuthorityReference</td><td>DETESTDVDE030</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTATDE030</td></tr><tr><td>Certificate Holder Authorization</td><td>Terminal,</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair AT KEY 30</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair DV KEY 30</td></tr></table>

2.4.30.3 AT_CERT_30a to AT_CERT_30w

<table><tr><td>Cert-ID</td><td>Version</td><td>Access Right</td><td colspan="10">Authorization Extension</td></tr><tr><td>AT_CERT_30a</td><td>EAC2_1.1</td><td>Compare DG1</td><td>80</td><td>06</td><td>00</td><td>00</td><td>00</td><td>00</td><td>00</td><td>01</td><td></td><td></td></tr><tr><td>AT_CERT_30b</td><td>EAC2_1.1</td><td>Compare DG2</td><td>80</td><td>06</td><td>00</td><td>00</td><td>00</td><td>00</td><td>00</td><td>02</td><td></td><td></td></tr><tr><td>AT_CERT_30c</td><td>EAC2_1.1</td><td>Compare DG3</td><td>80</td><td>06</td><td>00</td><td>00</td><td>00</td><td>00</td><td>00</td><td>04</td><td></td><td></td></tr><tr><td>AT_CERT_30d</td><td>EAC2_1.1</td><td>Compare DG4</td><td>80</td><td>06</td><td>00</td><td>00</td><td>00</td><td>00</td><td>00</td><td>08</td><td></td><td></td></tr><tr><td>AT_CERT_30e</td><td>EAC2_1.1</td><td>Compare DG5</td><td>80</td><td>06</td><td>00</td><td>00</td><td>00</td><td>00</td><td>00</td><td>10</td><td></td><td></td></tr><tr><td>AT_CERT_30f</td><td>EAC2_1.1</td><td>Compare DG6</td><td>80</td><td>06</td><td>00</td><td>00</td><td>00</td><td>00</td><td>00</td><td>20</td><td></td><td></td></tr><tr><td>AT_CERT_30g</td><td>EAC2_1.1</td><td>Compare DG7</td><td>80</td><td>06</td><td>00</td><td>00</td><td>00</td><td>00</td><td>00</td><td>40</td><td></td><td></td></tr><tr><td>AT_CERT_30h</td><td>EAC2_1.1</td><td>Compare DG8</td><td>80</td><td>06</td><td>00</td><td>00</td><td>00</td><td>00</td><td>00</td><td>80</td><td></td><td></td></tr><tr><td>AT_CERT_30i</td><td>EAC2_1.1</td><td>Compare DG9</td><td>80</td><td>06</td><td>00</td><td>00</td><td>00</td><td>00</td><td>01</td><td>00</td><td></td><td></td></tr><tr><td>AT_CERT_30j</td><td>EAC2_1.1</td><td>Compare DG10</td><td>80</td><td>06</td><td>00</td><td>00</td><td>00</td><td>00</td><td>02</td><td>00</td><td></td><td></td></tr></table>

<!-- page: 127 -->

<table><tr><td>AT_CERT_30k</td><td>EAC2_1.1</td><td>Compare DG11</td><td>80</td><td>0</td><td>6</td><td>00</td><td>00</td><td>00</td><td>00</td><td>00</td><td>04</td><td>00</td></tr><tr><td>AT_CERT_30l</td><td>EAC2_1.1</td><td>Compare DG12</td><td>80</td><td>0</td><td>6</td><td>00</td><td>00</td><td>00</td><td>00</td><td>00</td><td>08</td><td>00</td></tr><tr><td>AT_CERT_30m</td><td>EAC2_1.1</td><td>Compare DG13</td><td>80</td><td>0</td><td>6</td><td>00</td><td>00</td><td>00</td><td>00</td><td>00</td><td>10</td><td>00</td></tr><tr><td>AT_CERT_30n</td><td>EAC2_1.1</td><td>Compare DG14</td><td>80</td><td>0</td><td>6</td><td>00</td><td>00</td><td>00</td><td>00</td><td>00</td><td>20</td><td>00</td></tr><tr><td>AT_CERT_30o</td><td>EAC2_1.1</td><td>Compare DG15</td><td>80</td><td>0</td><td>6</td><td>00</td><td>00</td><td>00</td><td>00</td><td>00</td><td>40</td><td>00</td></tr><tr><td>AT_CERT_30p</td><td>EAC2_1.1</td><td>Compare DG16</td><td>80</td><td>0</td><td>6</td><td>00</td><td>00</td><td>00</td><td>00</td><td>00</td><td>80</td><td>00</td></tr><tr><td>AT_CERT_30q</td><td>EAC2_1.1</td><td>Compare DG17</td><td>80</td><td>0</td><td>6</td><td>00</td><td>00</td><td>00</td><td>00</td><td>01</td><td>00</td><td>00</td></tr><tr><td>AT_CERT_30r</td><td>EAC2_1.1</td><td>Compare DG18</td><td>80</td><td>0</td><td>6</td><td>00</td><td>00</td><td>00</td><td>00</td><td>02</td><td>00</td><td>00</td></tr><tr><td>AT_CERT_30s</td><td>EAC2_1.1</td><td>Compare DG19</td><td>80</td><td>0</td><td>6</td><td>00</td><td>00</td><td>00</td><td>00</td><td>04</td><td>00</td><td>00</td></tr><tr><td>AT_CERT_30t</td><td>EAC2_1.1</td><td>Compare DG20</td><td>80</td><td>0</td><td>6</td><td>00</td><td>00</td><td>00</td><td>00</td><td>08</td><td>00</td><td>00</td></tr><tr><td>AT_CERT_30u</td><td>EAC2_1.1</td><td>Compare DG21</td><td>80</td><td>0</td><td>6</td><td>00</td><td>00</td><td>00</td><td>00</td><td>10</td><td>00</td><td>00</td></tr><tr><td>AT_CERT_30v</td><td>EAC2_1.1</td><td>Compare DG22</td><td>80</td><td>0</td><td>6</td><td>00</td><td>00</td><td>00</td><td>00</td><td>20</td><td>00</td><td>00</td></tr><tr><td>AT_CERT_30w</td><td>EAC2_1.1</td><td>No Compare</td><td>80</td><td>0</td><td>6</td><td>00</td><td>00</td><td>00</td><td>00</td><td>00</td><td>00</td><td>00</td></tr></table>

Table 5: Authorization Extension of AT_CERT_30

2.4.30.4 AT_CERT_30x

<table><tr><td>ID</td><td>AT_CERT_30x</td></tr><tr><td>Purpose</td><td>This certificate is a regular terminal certificate, which is issued by the DV_CERT_30. It encodes access rights for the eID special function “Compare Document Validity”, “Compare Municipality ID” and “Compare Date of Birth” in Authorization Extensions.</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_U_9, Test case EAC2_ISO7816_U_10, Test case EAC2_ISO7816_U_11, Test case EAC2_ISO7816_U_12</td></tr><tr><td>Content definition</td><td><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 02 53 05 007F FF FF FF5F 25 06 gg5F 24 06 hh65 kk 73 11 06 0A 04 00 7F 00 07 03 01 02 02 01 8006 00 00 00 02 00 845F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objects</td></tr></table>

<!-- page: 128 -->

<table><tr><td></td><td colspan="2">bb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff&#x27;is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificatekk is the encoded length of the certificate extension objectll is the encoded length of the Discretionary Data Objectii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification Authority Reference</td><td>DETESTDVDE030</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTATDE030</td></tr><tr><td>Certificate Holder Authorization</td><td>Terminal</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair AT KEY_30</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair DV_KEY_30</td></tr></table>

# 2.4.31 Certificate Set 31

The certificate set follows a certification scheme where the DV permits access to compare data groups.

2.4.31.1 DV_CERT_31

<table><tr><td>ID</td><td>DV_CERT_31</td></tr><tr><td>Purpose</td><td>This certificate is a non-official DV certificate, which validity period starts at the effective date of the CVCA and expires after one month. The certificate permits access to all eID special functions. It also permits compare access to DG1 to DG22 for testing compare permissions in Authorization Extensions.</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_U_5_Template</td></tr><tr><td>Content definition</td><td>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 02 53 05 407F FF FF FF5F 25 06 gg</td></tr></table>

<!-- page: 129 -->

<table><tr><td></td><td colspan="2"><pre><code>5F 24 06 hh65 kk 73 11 06 0A 04 00 7F 00 07 03 01 02 02 01 8006 00 00 00 3F FF FF5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencenyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatethh is the placeholder for the BCD encoded expiration date of the certificatekk is the encoded length of the certificate extension objectll is the encoded length of the Discretionary Data Objectii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification Authority Reference</td><td>As defined by the initial AT CVCA reference</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE030</td></tr><tr><td>Certificate Holder Authorization</td><td>Non-official domestic DV, eID-Specials (all)</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV_KEY_31</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA_KEY_17</td></tr></table>

# 2.4.31.2 AT CERT_31_Template

<table><tr><td>ID</td><td>AT CERT 31 template</td></tr><tr><td>Purpose</td><td>This certificate is a regular terminal certificate, which is issued by the DV_CERT_31. It encodes access rights for the eID special function “Compare DGx” in Authorization Extensions.</td></tr><tr><td>Version</td><td>EAC2 1.1</td></tr><tr><td>Referred by</td><td>Test case EAC2 ISO7816 U 5 Template</td></tr><tr><td>Content definition</td><td>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 02 53 05 007F FF FF FF5F 25 06 gg5F 24 06 hh</td></tr></table>

<!-- page: 130 -->

<table><tr><td></td><td colspan="2">65 kk 73 11 06 0A 04 00 7F 00 07 03 01 02 02 01</td></tr><tr><td></td><td colspan="2">&lt;Authorization Extension&gt;5F 37 ii jjaa is the encoded combined length of certificate body and signature objectsbb is the encoded length of the certificate body objectcc is the encoded length of the Certification Authority Referencedd is the placeholder for the Certification Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencenyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificatekk is the encoded length of the certificate extension objectll is the encoded length of the Discretionary Data Objectii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certification Authority Reference</td><td colspan="2">DETESTDVDE030</td></tr><tr><td>Certificate Holder Reference</td><td colspan="2">DETESTATDE030</td></tr><tr><td>Certificate Holder Authorization</td><td colspan="2">Terminal, Compare DGx</td></tr><tr><td>Certificate effective date</td><td colspan="2">CVCAeff</td></tr><tr><td>Certificate expiration date</td><td colspan="2">CVCAeff+ 1 month</td></tr><tr><td>Public Key reference</td><td colspan="2">Public key of key pair AT_KEY_30</td></tr><tr><td>Signing Key reference</td><td colspan="2">Signed with the private key of key pair DV_KEY_30</td></tr></table>

2.4.31.3 AT_CERT_31a to AT_CERT_31w

<table><tr><td>Cert-ID</td><td>Version</td><td>Access Right</td><td colspan="10">Authorization Extension</td></tr><tr><td>AT_CERT_31a</td><td>EAC2_1.1</td><td>Compare DG1</td><td>80</td><td>06</td><td>00</td><td>00</td><td>00</td><td>00</td><td>00</td><td>01</td><td></td><td></td></tr><tr><td>AT_CERT_31b</td><td>EAC2_1.1</td><td>Compare DG2</td><td>80</td><td>06</td><td>00</td><td>00</td><td>00</td><td>00</td><td>00</td><td>02</td><td></td><td></td></tr><tr><td>AT_CERT_31c</td><td>EAC2_1.1</td><td>Compare DG3</td><td>80</td><td>06</td><td>00</td><td>00</td><td>00</td><td>00</td><td>00</td><td>04</td><td></td><td></td></tr><tr><td>AT_CERT_31d</td><td>EAC2_1.1</td><td>Compare DG4</td><td>80</td><td>06</td><td>00</td><td>00</td><td>00</td><td>00</td><td>00</td><td>08</td><td></td><td></td></tr><tr><td>AT_CERT_31e</td><td>EAC2_1.1</td><td>Compare DG5</td><td>80</td><td>06</td><td>00</td><td>00</td><td>00</td><td>00</td><td>00</td><td>10</td><td></td><td></td></tr><tr><td>AT_CERT_31f</td><td>EAC2_1.1</td><td>Compare DG6</td><td>80</td><td>06</td><td>00</td><td>00</td><td>00</td><td>00</td><td>00</td><td>20</td><td></td><td></td></tr><tr><td>AT_CERT_31g</td><td>EAC2_1.1</td><td>Compare DG7</td><td>80</td><td>06</td><td>00</td><td>00</td><td>00</td><td>00</td><td>00</td><td>40</td><td></td><td></td></tr><tr><td>AT_CERT_31h</td><td>EAC2_1.1</td><td>Compare DG8</td><td>80</td><td>06</td><td>00</td><td>00</td><td>00</td><td>00</td><td>00</td><td>80</td><td></td><td></td></tr><tr><td>AT_CERT_31i</td><td>EAC2_1.1</td><td>Compare DG9</td><td>80</td><td>06</td><td>00</td><td>00</td><td>00</td><td>00</td><td>01</td><td>00</td><td></td><td></td></tr><tr><td>AT_CERT_31j</td><td>EAC2_1.1</td><td>Compare DG10</td><td>80</td><td>06</td><td>00</td><td>00</td><td>00</td><td>00</td><td>02</td><td>00</td><td></td><td></td></tr></table>

<!-- page: 131 -->

<table><tr><td>AT_CERT_31k</td><td>EAC2_1.1</td><td>Compare DG11</td><td>80</td><td>06</td><td>00</td><td>00</td><td>00</td><td>00</td><td>04</td><td>00</td></tr><tr><td>AT_CERT_31l</td><td>EAC2_1.1</td><td>Compare DG12</td><td>80</td><td>06</td><td>00</td><td>00</td><td>00</td><td>00</td><td>08</td><td>00</td></tr><tr><td>AT_CERT_31m</td><td>EAC2_1.1</td><td>Compare DG13</td><td>80</td><td>06</td><td>00</td><td>00</td><td>00</td><td>00</td><td>10</td><td>00</td></tr><tr><td>AT_CERT_31n</td><td>EAC2_1.1</td><td>Compare DG14</td><td>80</td><td>06</td><td>00</td><td>00</td><td>00</td><td>00</td><td>20</td><td>00</td></tr><tr><td>AT_CERT_31o</td><td>EAC2_1.1</td><td>Compare DG15</td><td>80</td><td>06</td><td>00</td><td>00</td><td>00</td><td>00</td><td>40</td><td>00</td></tr><tr><td>AT_CERT_31p</td><td>EAC2_1.1</td><td>Compare DG16</td><td>80</td><td>06</td><td>00</td><td>00</td><td>00</td><td>00</td><td>80</td><td>00</td></tr><tr><td>AT_CERT_31q</td><td>EAC2_1.1</td><td>Compare DG17</td><td>80</td><td>06</td><td>00</td><td>00</td><td>00</td><td>01</td><td>00</td><td>00</td></tr><tr><td>AT_CERT_31r</td><td>EAC2_1.1</td><td>Compare DG18</td><td>80</td><td>06</td><td>00</td><td>00</td><td>00</td><td>02</td><td>00</td><td>00</td></tr><tr><td>AT_CERT_31s</td><td>EAC2_1.1</td><td>Compare DG19</td><td>80</td><td>06</td><td>00</td><td>00</td><td>00</td><td>04</td><td>00</td><td>00</td></tr><tr><td>AT_CERT_31t</td><td>EAC2_1.1</td><td>Compare DG20</td><td>80</td><td>06</td><td>00</td><td>00</td><td>00</td><td>08</td><td>00</td><td>00</td></tr><tr><td>AT_CERT_31u</td><td>EAC2_1.1</td><td>Compare DG21</td><td>80</td><td>06</td><td>00</td><td>00</td><td>00</td><td>10</td><td>00</td><td>00</td></tr><tr><td>AT_CERT_31v</td><td>EAC2_1.1</td><td>Compare DG22</td><td>80</td><td>06</td><td>00</td><td>00</td><td>00</td><td>20</td><td>00</td><td>00</td></tr><tr><td>AT_CERT_31w</td><td>EAC2_1.1</td><td>No Compare</td><td>80</td><td>06</td><td>00</td><td>00</td><td>00</td><td>00</td><td>00</td><td>00</td></tr></table>

Table 6: Authorization Extension of AT_CERT_31

<!-- page: 132 -->

# 3 Tests for layer 6 (ISO 7816)

This chapter defines the additional tests required for the extended command set used by the extended access control mechanisms.

## 3.1 Test case notation

The test cases defined below specify a set of command APDU which have to be sent to the test sample. While same parts of these APDUs are fixed, other elements have variable values which cannot be defined in general. The variable parts are marked by placeholder values which have to be replaced by the actual values. The following placeholders commonly used and therefore defined here in a global manner. All other placeholders are defined within the corresponding test case definition.

<table><tr><td>Placeholder</td><td>Definition</td></tr><tr><td></td><td>The length byte containing the length of the APDU command data.</td></tr><tr><td></td><td>The length byte containing the length of the requested response data. Depending on the size of</td></tr><tr><td></td><td>(extended length). See ISO/IEC 7816-4 5.2 “In any command APDU comprising both Lc and Lc fields (see ISO/IEC 7816-3), short and extended length fields shall not be combined: either both of them are short, or both of them are extended.”</td></tr><tr><td></td><td>Like</td></tr><tr><td></td><td>The encoded length of the data object xy.</td></tr><tr><td></td><td>The encrypted part of a Secure Messaging APDU. The data content of this cryptogram is defined in the corresponding test case definition.</td></tr><tr><td></td><td>The cryptographic checksum which is calculated over the protected parts of the Secure Messaging command.</td></tr><tr><td></td><td>This is a binary OR operation. A bitwise OR takes two bit patterns of equal length and performs the logical OR operation on each pair of corresponding bits. The result in each position is 0 if both bits are 0, while otherwise the result is 1.</td></tr></table>

## 3.2 General requirements

### 3.2.1 Security Status

According to the definition in the EAC 2.0 specification [R8] the Secure Messaging session MUST be aborted if and only if a secure messaging error occurs or a plain APDU is received.

In respect to the Chip Authentication mechanism the EAC 2.0 specification contains an additional specification about the security status:

<!-- page: 133 -->

# 3.4.2. Security Status

If Chip Authentication Version 2 was successfully performed, Secure Messaging is restarted using the derived session keys  $ K_{MAC} $  and  $ K_{Enc} $ . Otherwise, Secure Messaging is continued using the previously established session keys (PACE).

# 3.5.2. Security Status

If the key agreement step during Chip Authentication Version 3 was successfully performed, Secure Messaging is restarted using the derived session keys  $ K_{MAC} $  and  $ K_{Enc} $ .

## Reference 1: Security Status definition in the EAC 2.0 specification

Based on these definitions, all responses received during the test cases MUST be coded in secure messaging context unless stated different in the test case. The test setup MUST check this and MUST verify the cryptographic checksum.

## 3.2.2 Extended length APDUs

If the size of cryptographic keys leads to certificates that exceed the size of a standard APDU, all appropriate commands have been performed as extended length APDUs. In this case, the Lc field consists of three bytes and the corresponding Le field consists of two or three bytes.

## 3.2.3 Command Chaining

Command chaining is only used for the General Authenticate command. For MRTD chips support of command chaining is REQUIRED and support for command chaining MUST be indicated in the historical bytes of the ATR/ATS or in the EF.ATR. For terminals support of command chaining is REQUIRED. A terminal SHOULD test whether or not the MRTD chip supports command chaining before using this option.

<!-- page: 134 -->

# 3.3 Unit test EAC2_ISO7816_H – Password Authenticated Connection Establishment (PACE)

This unit covers all tests about the PACE mechanism. This mechanism establishes Secure Messaging between an MRTD chip and a terminal based on weak (short) passwords with the following advantages:

• Strong session keys are provided independent of the strength of the password.

- The entropy of the password(s) used to authenticate the terminal can be very low (e.g. 6 digits are sufficient in general).

The complete PACE mechanism is tested including robustness tests with invalid input data.

A terminal is unauthenticated before successfully completing Terminal Authentication. Unauthenticated terminals may only perform PIN management operations according to the password (CAN, PIN, PUK), which is used during that process.

An Authentication Terminal with effective authorization for PIN management may perform PIN management operations after completing General Authentication Procedure.

Note: This test unit has to be performed for each PACE protocol suite specified in ICS.

## 3.3.1 Test case EAC2_ISO7816_H_1

<table><tr><td>Test-ID</td><td>EAC2_ISO7816_H_1</td></tr><tr><td>Purpose</td><td>Positive test with a valid Password Authenticated Connection Establishment process and an unauthenticated terminal using CAN password</td></tr><tr><td>Version</td><td>EAC2_1.02</td></tr><tr><td>Profile</td><td>PACE</td></tr><tr><td>Preconditions</td><td>1. None, card recently activated</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set AT APDU to the eID Card:&#x27;00 22 C1 A4 &lt;Lc&gt; 80 &lt;L80&gt; &lt;PACE OID&gt; 83 01 02 84&lt;L84&gt; &lt;PACE domain&gt;&#x27;PACE OID is a valid PACE OID (e.g. id-PACE-DH-3DES-CBC-CBC) fitting the implemented algorithm.The PACE domain parameter reference is REQUIRED if the domain parameters are ambiguous, i.e. more than one set of domain parameters are available for PACE. The domain parameters are stored in EF.CardAccess.Send the given General Authenticate APDU to the eID Card to get the encrypted nonce:&#x27;10 86 00 00 &lt;Lc&gt; 7C 00 &lt;Le&gt;&#x27;Send the given General Authenticate APDU to the eID Card to map the nonce:&#x27;10 86 00 00 &lt;Lc&gt; 7C &lt;L7c&gt; 81 &lt;L81&gt; &lt;mapping data&gt;&lt;Le&gt;&#x27;Perform key agreement:&#x27;10 86 00 00 &lt;Lc&gt; 7C &lt;L7c&gt; 83 &lt;L83&gt; &lt;ephemeral public key&gt;&lt;Le&gt;&#x27;Perform mutual authentication:</td></tr></table>

<!-- page: 135 -->

<table><tr><td></td><td>&#x27;00 86 00 00</td><td></td></tr></table>

# 3.3.2 Test case EAC2_ISO7816_H_2

<table><tr><td>Test-ID</td><td>EAC2_ISO7816_H_2</td></tr><tr><td>Purpose</td><td>Positive test with a valid Password Authenticated Connection Establishment process and an unauthenticated terminal using PIN password</td></tr><tr><td>Version</td><td>EAC2_1.02</td></tr><tr><td>Profile</td><td>PACE</td></tr><tr><td>Preconditions</td><td>None, card recently activated</td></tr><tr><td>Test scenario</td><td>Send the given MSE: Set AT APDU to the eID Card with PIN: &#x27;00 22 C1 A4</td></tr><tr><td></td><td>PACE OID is a valid PACE OID (e.g. id-PACE-DH-3DES-CBC-CBC) fitting the implemented algorithm.The PACE domain parameter reference is REQUIRED if the domain parameters are ambiguous, i.e. more than one set of domain parameters are available for PACE. The domain parameters are stored in EF.CardAccess.Send the given General Authenticate APDU to the eID Card to get the encrypted nonce:&#x27;10 86 00 00</td></tr><tr><td></td><td>Send the given General Authenticate APDU to the eID Card to map the nonce:&#x27;10 86 00 00</td></tr><tr><td></td><td>Perform key agreement:&#x27;10 86 00 00</td></tr><tr><td></td><td>Perform mutual authentication:&#x27;00 86 00 00</td></tr><tr><td></td><td>Perform mutual authentication:&#x27;00 86 00 00</td></tr><tr><td></td><td>Perform key agreement:&#x27;0C B0 (80 | &lt;sfi.EF.CardAccess&gt;) 00 0D 97 01 01</td></tr></table>

<!-- page: 136 -->

<table><tr><td></td><td>8E 08 &lt;checksum&gt; 00&#x27;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27;2. 7C &lt;L7C&gt; &#x27;80&#x27; &lt;L80&gt; &lt;encrypted nonce&gt; &#x27;90 00&#x27;3. 7C &lt;L7C&gt; &#x27;82&#x27; &lt;L82&gt; &lt;mapping data&gt; &#x27;90 00&#x27;4. 7C &lt;L7C&gt; &#x27;84&#x27; &lt;L84&gt; &lt;ephemeral public key&gt; &#x27;90 00&#x27;5. 7C &lt;L7C&gt; &#x27;86&#x27; &lt;L86&gt; &lt;authentication token&gt; &#x27;90 00&#x27;6. &#x27;90 00&#x27; within a valid SM response</td></tr></table>

# 3.3.3 Test case EAC2_ISO7816_H_3

<table><tr><td>Test-ID</td><td>EAC2_ISO7816_H_3</td></tr><tr><td>Purpose</td><td>Positive test with a valid Password Authenticated Connection Establishment process and an unauthenticated terminal using PUK password</td></tr><tr><td>Version</td><td>EAC2_1.02</td></tr><tr><td>Profile</td><td>PACE</td></tr><tr><td>Preconditions</td><td>None, card recently activated</td></tr><tr><td>Test scenario</td><td>Send the given MSE: Set AT APDU to the eID Card with PUK password: &#x27;00 22 C1 A4 &lt;Lc&gt; 80 &lt;L80&gt; &lt;PACE OID&gt; 83 01 04 84 &lt;L84&gt; &lt;PACE domain&gt;• PACE OID is a valid PACE OID (e.g. id-PACE-DH-3DES-CBC-CBC) fitting the implemented algorithm.• The PACE domain parameter reference is REQUIRED if the domain parameters are ambiguous, i.e. more than one set of domain parameters are available for PACE. The domain parameters are stored in EF.CardAccess.2. Send the given General Authenticate APDU to the eID Card to get the encrypted nonce:&#x27;10 86 00 00 &lt;Lc&gt; 7C 00 &lt;Le&gt;&#x27;3. Send the given General Authenticate APDU to the eID Card to map the nonce:&#x27;10 86 00 00 &lt;Lc&gt; 7C &lt;L7c&gt; 81 &lt;L81&gt; &lt;mapping data&gt;&lt;Le&gt;&#x27;4. Perform key agreement:&#x27;10 86 00 00 &lt;Lc&gt; 7C &lt;L7c&gt; 83 &lt;L83&gt; &lt;ephemeral public key&gt;&lt;Le&gt;&#x27;5. Perform mutual authentication:&#x27;00 86 00 00 &lt;Lc&gt; 7C &lt;L7c&gt; 85 &lt;L85&gt; &lt;authentication token&gt;&lt;Le&gt;&#x27;6. To verify that the new session keys are valid, an arbitrary SM APDU is send to the chip.&#x27;0C B0 (80 | &lt;sfi.EF.CardAccess&gt;) 00 0D 97 01 01 8E 08 &lt;checksum&gt; 00&#x27;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27;2. &#x27;7C &lt;L7C&gt; 80&#x27; &lt;L80&gt; &lt;encrypted nonce&gt; &#x27;90 00&#x27;3. &#x27;7C &lt;L7C&gt; 82&#x27; &lt;L82&gt; &lt;mapping data&gt; &#x27;90 00&#x27;</td></tr></table>

<!-- page: 137 -->

<table><tr><td></td><td>4. ‘7C &lt;L7C&gt; 84’ &lt;L84&gt; &lt;ephemeral public key&gt; ’90 00’5. ‘7C &lt;L7C&gt; 86’ &lt;L86&gt; &lt;authentication token&gt; ’90 00’6. ’90 00’ within a valid SM response</td></tr></table>

# 3.3.4 Test case EAC2_ISO7816_H_4_Template

<table><tr><td>Test-ID</td><td>EAC2_ISO7816_H_4_Template</td></tr><tr><td>Purpose</td><td>Positive test with a valid Password Authenticated Connection Establishment process and a defined terminal type, i. e. submitting CHAT for Terminal Authentication</td></tr><tr><td>Version</td><td>see Table 7</td></tr><tr><td>Profile</td><td>PACE</td></tr><tr><td>Preconditions</td><td>1. None, card recently activated</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set AT APDU to the eID Card:&#x27;00 22 C1 A4 &lt;Lc&gt; 80 &lt;L80&gt; &lt;PACE OID&gt; 83 01 &lt;TYPE&gt;84 &lt;L84&gt; &lt;PACE domain&gt; 7F4C &lt;L7F4C&gt; &lt;CHAT&gt;&#x27;PACE OID is a valid PACE OID (e.g. id-PACE-DH-3DES-CBC-CBC) fitting the implemented algorithm.The PACE domain parameter reference is REQUIRED if the domain parameters are ambiguous, i.e. more than one set of domain parameters are available for PACE. The domain parameters are stored in EF.CardAccess.CHAT contains an OID and DDO. Those values and password type are defined by Table 7.Send the given General Authenticate APDU to the eID Card to get the encrypted nonce:&#x27;10 86 00 00 &lt;Lc&gt; 7C 00 &lt;Le&gt;&#x27;Send the given General Authenticate APDU to the eID Card to map the nonce:&#x27;10 86 00 00 &lt;Lc&gt; 7C &lt;L7c&gt; 81 &lt;L81&gt; &lt;mapping data&gt;&lt;Le&gt;&#x27;Perform key agreement:&#x27;10 86 00 00 &lt;Lc&gt; 7C &lt;L7c&gt; 83 &lt;L83&gt; &lt;ephemeral public key&gt;&lt;Le&gt;&#x27;Perform mutual authentication:&#x27;00 86 00 00 &lt;Lc&gt; 7C &lt;L7c&gt; 85 &lt;L85&gt; &lt;authentication token&gt;&lt;Le&gt;&#x27;To verify that the new session keys are valid, an arbitrary SM APDU is send to the chip.&#x27;0C B0 (80 | &lt;sfi.EF.CardAccess&gt;) 00 0D 97 01 01 8E 08 &lt;checksum&gt; 00&#x27;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27;2. 7C &lt;L7C&gt; &#x27;80&#x27;&lt;L80&gt;&lt;encrypted nonce&gt; &#x27;90 00&#x27;3. 7C &lt;L7C&gt; &#x27;82&#x27;&lt;L82&gt;&lt;mapping data&gt; &#x27;90 00&#x27;4. 7C &lt;L7C&gt; &#x27;84&#x27;&lt;L84&gt;&lt;ephemeral public key&gt; &#x27;90 00&#x27;</td></tr></table>

<!-- page: 138 -->

<table><tr><td></td><td>5. 7C &lt;L7C&gt; ‘86’&lt;L86&gt;</td></tr><tr><td></td><td>Authority Reference&gt; ‘88’&lt;L88&gt;</td></tr><tr><td></td><td>00’ (DO88 is conditional)</td></tr><tr><td></td><td>6. ’90 00’ within a valid SM response</td></tr></table>

Test case EAC2_ISO7816 H_4a to Test case EAC2_ISO7815 H_4g:

<table><tr><td>Test Case ID</td><td>Version</td><td>OID (terminal type)</td><td>DDO (relative authorization)</td><td>Pwd Type</td></tr><tr><td>EAC2_ISO7816_H_4a</td><td>EAC2_1.02</td><td>id-IS (Inspection System)</td><td>03</td><td>‘01’</td></tr><tr><td>EAC2_ISO7816_H_4b</td><td>EAC2_1.02</td><td>id-IS (Inspection System)</td><td>03</td><td>‘02’</td></tr><tr><td>EAC2_ISO7816_H_4c</td><td>EAC2_1.02</td><td>id-AT (Authentication Terminal)</td><td>3F 7F FF FF FF</td><td>‘02’</td></tr><tr><td>EAC2_ISO7816_H_4d</td><td>EAC2_1.02</td><td>id-AT (Authentication Terminal)</td><td>3F 7F FF FF FF</td><td>‘03’</td></tr><tr><td>EAC2_ISO7816_H_4e</td><td>EAC2_1.02</td><td>id-ST (Signature Terminal)</td><td>03</td><td>‘02’</td></tr><tr><td>EAC2_ISO7816_H_4f</td><td>EAC2_1.02</td><td>id-ST (Signature Terminal)</td><td>03</td><td>‘03’</td></tr><tr><td>EAC2_ISO7816_H_4g</td><td>EAC2_1.02</td><td>id-ST (Signature Terminal)</td><td>03</td><td>‘04’</td></tr></table>

Table 7: Test cases EAC2_ISO7816_H_4

# 3.3.5 Test case EAC2_ISO7816_H_5_Template

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_H_5_Template</td></tr><tr><td>Purpose</td><td>Negative test with a valid Password Authenticated Connection Establishment process, but Terminal Type indicated by Certificate Holder Authorization Template is not authorized to use referenced password</td></tr><tr><td>Version</td><td>see Table 8</td></tr><tr><td>Profile</td><td>PACE</td></tr><tr><td>Preconditions</td><td>1. None, card recently activated</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set AT APDU to the eID Card: &#x27;00 22 C1 A4</td></tr><tr><td>Expected results</td><td>1. &#x27;6A 80&#x27;</td></tr></table>

Test case EAC2_ISO7816_H_5a to Test case EAC2_ISO7815_H_5e:

<table><tr><td>Test Case ID</td><td>Version</td><td>OID (terminal type)</td><td>DDO (relative authorization)</td><td>Pwd Type</td></tr><tr><td>EAC2_ISO7816_H_5a</td><td>EAC2_1.0</td><td>id-IS (Inspection System)</td><td>03</td><td>‘03’</td></tr></table>

<!-- page: 139 -->

<table><tr><td>EAC2_ISO7816_H_5b</td><td>EAC2_1.0</td><td>id-IS (Inspection System)</td><td>03</td><td>‘04’</td></tr><tr><td>EAC2_ISO7816_H_5c</td><td>EAC2_1.0</td><td>id-AT (Authentication Terminal)</td><td>3F 7F FF FF FF</td><td>‘01’</td></tr><tr><td>EAC2_ISO7816_H_5d</td><td>EAC2_1.0</td><td>id-AT (Authentication Terminal)</td><td>3F 7F FF FF FF</td><td>‘04’</td></tr><tr><td>EAC2_ISO7816_H_5e</td><td>EAC2_1.0</td><td>id-ST (Signature Terminal)</td><td>03</td><td>‘01’</td></tr></table>

Table 8: Test cases EAC2_ISO7816_H_5

# 3.3.6 Test case EAC2_ISO7816_H_6_Template

<table><tr><td>Test-ID</td><td>EAC2_ISO7816_H_6_Template</td></tr><tr><td>Purpose</td><td>Negative test with a valid Password Authenticated Connection Establishment process and a defined terminal type, i. e. submitting CHAT for Terminal Authentication, but invalid password implying invalid authentication token</td></tr><tr><td>Version</td><td>see Table 9</td></tr><tr><td>Profile</td><td>PACE</td></tr><tr><td>Preconditions</td><td>None, card recently activated</td></tr><tr><td>Test scenario</td><td>Send the given MSE: Set AT APDU to the eID Card:&#x27;00 22 C1 A4 &lt;Lc&gt; 80 &lt;L80&gt; &lt;PACE OID&gt; 83 01 &lt;TYPE&gt;84 &lt;L84&gt; &lt;PACE domain&gt; 7F4C &lt;L7F4c&gt; &lt;CHAT&gt;&#x27;PACE OID is a valid PACE OID (e.g. id-PACE-DH-3DES-CBC-CBC) fitting the implemented algorithm.The PACE domain parameter reference is REQUIRED if the domain parameters are ambiguous, i.e. more than one set of domain parameters are available for PACE. The domain parameters are stored in EF.CardAccess.CHAT contains an OID and DDO. Those values and password type are defined by Table 9.Send the given General Authenticate APDU to the eID Card to get the encrypted nonce:&#x27;10 86 00 00 &lt;Lc&gt; 7C 00 &lt;Le&gt;&#x27;Send the given General Authenticate APDU to the eID Card to map the nonce:&#x27;10 86 00 00 &lt;Lc&gt; 7C &lt;L7c&gt; 81 &lt;L81&gt; &lt;mapping data&gt;&lt;Le&gt;&#x27;Perform key agreement:&#x27;10 86 00 00 &lt;Lc&gt; 7C &lt;L7c&gt; 83 &lt;L83&gt; &lt;ephemeral public key&gt;&lt;Le&gt;&#x27;Perform mutual authentication:&#x27;00 86 00 00 &lt;Lc&gt; 7C &lt;L7c&gt; 85 &lt;L85&gt; &lt;authentication token&gt;&lt;Le&gt;&#x27;Use INVALID authentication token</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27;2. 7C &lt;L7c&gt; &#x27;80&#x27; &lt;L80&gt; &lt;encrypted nonce&gt; &#x27;90 00&#x27;3. 7C &lt;L7c&gt; &#x27;82&#x27; &lt;L82&gt; &lt;mapping data&gt; &#x27;90 00&#x27;</td></tr></table>

<!-- page: 140 -->

<table><tr><td></td><td>4. 7C &lt;L7C&gt; ‘84’&lt;L84&gt; &lt;ephemeral public key&gt; ’90 00’5. ’63 00’, ’63 CX’ or checking error</td></tr></table>

Test case EAC2_ISO7816_H_6a to Test case EAC2_ISO7815_H_6g:

<table><tr><td>Test Case ID</td><td>Version</td><td>OID (terminal type)</td><td>DDO (relative authorization)</td><td>Pwd Type</td></tr><tr><td>EAC2_ISO7816_H_6a</td><td>EAC2_1.02</td><td>id-IS (Inspection System)</td><td>03</td><td>‘01’</td></tr><tr><td>EAC2_ISO7816_H_6b</td><td>EAC2_1.02</td><td>id-IS (Inspection System)</td><td>03</td><td>‘02’</td></tr><tr><td>EAC2_ISO7816_H_6c</td><td>EAC2_1.02</td><td>id-AT (Authentication Terminal)</td><td>3F 7F FF FF FF</td><td>‘02’</td></tr><tr><td>EAC2_ISO7816_H_6d</td><td>EAC2_1.02</td><td>id-AT (Authentication Terminal)</td><td>3F 7F FF FF FF</td><td>‘03’</td></tr><tr><td>EAC2_ISO7816_H_6e</td><td>EAC2_1.02</td><td>id-ST (Signature Terminal)</td><td>03</td><td>‘02’</td></tr><tr><td>EAC2_ISO7816_H_6f</td><td>EAC2_1.02</td><td>id-ST (Signature Terminal)</td><td>03</td><td>‘03’</td></tr><tr><td>EAC2_ISO7816_H_6g</td><td>EAC2_1.02</td><td>id-ST (Signature Terminal)</td><td>03</td><td>‘04’</td></tr></table>

Table 9: Test cases EAC2_ISO7816_H_6

# 3.3.7 Test case EAC2_ISO7816_H_7

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_H_7</td></tr><tr><td>Version</td><td>deleted in version 1.00 RC</td></tr></table>

# 3.3.8 Test case EAC2_ISO7816_H_8

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_H_8</td></tr><tr><td>Version</td><td>deleted in version 1.00 RC</td></tr></table>

# 3.3.9 Test case EAC2_ISO7816_H_9

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_H_9</td></tr><tr><td>Version</td><td>deleted in version 1.00 RC</td></tr></table>

# 3.3.10 Test case EAC2_ISO7816_H_10

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_H_10</td></tr><tr><td>Version</td><td>deleted in version 1.00 RC</td></tr></table>

# 3.3.11 Test case EAC2_ISO7816_H_11

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_H_11</td></tr><tr><td>Version</td><td>deleted in version 1.00 RC</td></tr></table>

<!-- page: 141 -->

# 3.3.12 Test case EAC2_ISO7816_H_12

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_H_12</td></tr><tr><td>Version</td><td>deleted in version 1.00 RC</td></tr></table>

# 3.3.13 Test case EAC2_ISO7816_H_13

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_H_13</td></tr><tr><td>Version</td><td>deleted in version 1.00 RC</td></tr></table>

# 3.3.14 Test case EAC2_ISO7816_H_14

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_H_14</td></tr><tr><td>Version</td><td>deleted in version 1.00 RC</td></tr></table>

# 3.3.15 Test case EAC2_ISO7816_H_15

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_H_15</td></tr><tr><td>Version</td><td>deleted in version 1.00 RC</td></tr></table>

# 3.3.16 Test case EAC2_ISO7816_H_16

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_H_16</td></tr><tr><td>Version</td><td>deleted in version 1.00 RC</td></tr></table>

# 3.3.17 Test case EAC2_ISO7816_H_17

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_H_17</td></tr><tr><td>Version</td><td>deleted in version 1.00 RC</td></tr></table>

# 3.3.18 Test case EAC2_ISO7816_H_18

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_H_18</td></tr><tr><td>Version</td><td>deleted in version 1.00 RC</td></tr></table>

# 3.3.19 Test case EAC2_ISO7816_H_19

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_H_19</td></tr><tr><td>Version</td><td>deleted in version 1.00 RC</td></tr></table>

# 3.3.20 Test case EAC2_ISO7816_H_20

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_H_20</td></tr></table>

<!-- page: 142 -->

<table><tr><td>Version</td><td>deleted in version 1.00 RC</td></tr></table>

# 3.3.21 Test case EAC2_ISO7816_H_21

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_H_21</td></tr><tr><td>Version</td><td>moved in version 1.00 RC to Test case EAC2_ISO7816_P_8a</td></tr></table>

# 3.3.22 Test case EAC2_ISO7816_H_22

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_H_22</td></tr><tr><td>Version</td><td>deleted in version 1.00 RC, duplicate of Test case EAC2_ISO7816_P_4</td></tr></table>

# 3.3.23 Test case EAC2_ISO7816_H_23

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_H_23</td></tr><tr><td>Purpose</td><td>Test with invalid PIN/Password reference</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE</td></tr><tr><td>Preconditions</td><td>None, card recently activated</td></tr><tr><td>Test scenario</td><td>Send the given MSE: Set AT APDU to the eID Card with invalid pin reference:&#x27;00 22 C1 A4</td></tr><tr><td>Expected results</td><td>The PACE domain parameter reference is REQUIRED if the domain parameters are ambiguous, i.e. more than one set of domain parameters are available for PACE. The domain parameters are stored in EF.CardAccess.The password reference (DO83) has been set to an invalid value. (see ICS, use ‘05’ if not otherwise stated)</td></tr></table>

# 3.3.24 Test case EAC2_ISO7816_H_24

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_H_24</td></tr><tr><td>Version</td><td>deleted in version 1.00 RC</td></tr></table>

# 3.3.25 Test case EAC2_ISO7816_H_25

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_H_25</td></tr><tr><td>Version</td><td>deleted in version 1.00 RC</td></tr></table>

<!-- page: 143 -->

# 3.3.26 Test case EAC2_ISO7816_H_26

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_H_26</td></tr><tr><td>Version</td><td>Deleted in version 0.99</td></tr></table>

# 3.3.27 Test case EAC2_ISO7816_H_27

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_H_27</td></tr><tr><td>Version</td><td>deleted in version 1.00 RC</td></tr></table>

# 3.3.28 Test case EAC2_ISO7816_H_28

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_H_28</td></tr><tr><td>Version</td><td>moved in version 1.00 RC to Test case EAC2_ISO7816_P_19</td></tr></table>

# 3.3.29 Test case EAC2_ISO7816_H_29

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_H_29</td></tr><tr><td>Version</td><td>deleted in version 1.00 RC</td></tr></table>

# 3.3.30 Test case EAC2_ISO7816_H_30

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_H_30</td></tr><tr><td>Version</td><td>deleted in version 1.00 RC</td></tr></table>

# 3.3.31 Test case EAC2_ISO7816_H_31

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_H_31</td></tr><tr><td>Version</td><td>deleted in version 1.00 RC</td></tr></table>

# 3.3.32 Test case EAC2_ISO7816_H_32

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_H_32</td></tr><tr><td>Version</td><td>deleted in version 1.00 RC</td></tr></table>

# 3.3.33 Test case EAC2_ISO7816_H_33

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_H_33</td></tr><tr><td>Purpose</td><td>Test with an invalid ephemeral public key - different key size</td></tr><tr><td>Version</td><td>EAC2_1.02</td></tr><tr><td>Profile</td><td>PACE</td></tr><tr><td>Preconditions</td><td>1. None, card recently activated</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set AT APDU to the eID Card:</td></tr></table>

<!-- page: 144 -->

<table><tr><td></td><td>&#x27;00 22 C1 A4</td><td></td><td></td></tr></table>

# 3.3.34 Test case EAC2_ISO7816_H_34

<table><tr><td>Test-ID</td><td>EAC2_ISO7816_H_34</td></tr><tr><td>Purpose</td><td>Test with an invalid ephemeral public key - providing a (0,0) public key</td></tr><tr><td>Version</td><td>EAC2_1.02</td></tr><tr><td>Profile</td><td>PACE, ECDH</td></tr><tr><td>Preconditions</td><td>1. None, card recently activated</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set AT APDU to the eID Card:&#x27;00 22 C1 A4</td></tr><tr><td></td><td>&lt;L84&gt;</td></tr><tr><td></td><td>• PACE OID is a valid PACE OID (e.g. id-PACE-DH-3DES-CBC-CBC)</td></tr><tr><td></td><td>• The PACE domain parameter reference is REQUIRED if the domain parameters are ambiguous, i.e. more than one set of domain parameters are available for PACE. The domain parameters are stored in EF.CardAccess.</td></tr><tr><td></td><td>2. Send the given General Authenticate APDU to the eID Card to get the encrypted nonce:&#x27;10 86 00 00</td></tr><tr><td></td><td>3. Send the given General Authenticate APDU to the eID Card to map the nonce:&#x27;10 86 00 00</td></tr><tr><td></td><td>4. Perform key agreement:&#x27;10 86 00 00</td></tr><tr><td></td><td>5. Send the given General Authenticate APDU to the eID Card to get the encrypted nonce:&#x27;10 86 00 00</td></tr><tr><td></td><td>6. Send the given General Authenticate APDU to the eID Card to get the encrypted nonce:&#x27;10 86 00 00</td></tr></table>

# 3.3.34 Test case EAC2_ISO7816_H_34

<table><tr><td>Test-ID</td><td>EAC2_ISO7816_H_34</td></tr><tr><td>Purpose</td><td>Test with an invalid ephemeral public key - providing a (0,0) public key</td></tr><tr><td>Version</td><td>EAC2_1.02</td></tr><tr><td>Profile</td><td>PACE, ECDH</td></tr><tr><td>Preconditions</td><td>1. None, card recently activated</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set AT APDU to the eID Card: &#x27;00 22 C1 A4</td></tr><tr><td></td><td>&lt;L8a&gt;</td></tr><tr><td></td><td>• PACE OID is a valid PACE OID (e.g. id-PACE-DH-3DES-CBC-CBC) fitting the implemented algorithm.• The PACE domain parameter reference is REQUIRED if the domain parameters are ambiguous, i.e. more than one set of domain parameters are available for PACE. The domain parameters are stored in EF.CardAccess.2. Send the given General Authenticate APDU to the eID Card to get the</td></tr></table>

<!-- page: 145 -->

<table><tr><td></td><td>encrypted nonce:&#x27;10 86 00 00</td></tr><tr><td></td><td>3. Send the given General Authenticate APDU to the eID Card to map the nonce:&#x27;10 86 00 00</td></tr><tr><td></td><td>4. Perform key agreement:&#x27;10 86 00 00</td></tr><tr><td></td><td>• The ephemeral public key has both coordinates set to zero.</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27;2. 7C</td></tr><tr><td></td><td>3. 7C</td></tr><tr><td></td><td>4. Checking error or &#x27;63 00&#x27;. Even if public key validation is not done,ECDH computation SHOULD fail with this input.</td></tr></table>

# 3.3.35 Test case EAC2_ISO7816_H_35

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_H_35</td></tr><tr><td>Purpose</td><td>Test with an invalid ephemeral public key - value strictly bigger than the prime</td></tr><tr><td>Version</td><td>EAC2_1.02</td></tr><tr><td>Profile</td><td>PACE, DH</td></tr><tr><td>Preconditions</td><td>None, card recently activated</td></tr><tr><td>Test scenario</td><td>Send the given MSE: Set AT APDU to the eID Card:&#x27;00 22 C1 A4</td></tr><tr><td></td><td>PACE OID is a valid PACE OID (e.g. id-PACE-DH-3DES-CBC-CBC) fitting the implemented algorithm.The PACE domain parameter reference is REQUIRED if the domain parameters are ambiguous, i.e. more than one set of domain parameters are available for PACE. The domain parameters are stored in EF.CardAccess.Send the given General Authenticate APDU to the eID Card to get the encrypted nonce:&#x27;10 86 00 00</td></tr><tr><td></td><td>Send the given General Authenticate APDU to the eID Card to map the nonce:&#x27;10 86 00 00</td></tr><tr><td></td><td>Perform key agreement:&#x27;10 86 00 00</td></tr><tr><td></td><td>Use an ephemeral public key with a wrong value (value strictly bigger than the prime), e. g. ephemeral public key = prime p + 1</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27;</td></tr></table>

<!-- page: 146 -->

<table><tr><td></td><td>2. 7C &lt;L7C&gt; ‘80’&lt;L80&gt; &lt;encrypted nonce&gt; ’90 00’3. 7C &lt;L7C&gt; ‘82’&lt;L82&gt; &lt;mapping data&gt; ’90 00’4. Checking error or ’63 00’.</td></tr></table>

# 3.3.36 Test case EAC2_ISO7816_H_36

<table><tr><td>Test-ID</td><td>EAC2_ISO7816_H_36</td></tr><tr><td>Purpose</td><td>Test with an invalid ephemeral public key-value does not belong to the curve</td></tr><tr><td>Version</td><td>EAC2_1.02</td></tr><tr><td>Profile</td><td>PACE, ECDH</td></tr><tr><td>Preconditions</td><td>None, card recently activated</td></tr><tr><td>Test scenario</td><td>Send the given MSE: Set AT APDU to the eID Card:&#x27;00 22 C1 A4 &lt;Lc&gt; 80 &lt;L80&gt; &lt;PACE OID&gt; 83 01 02 84&lt;L84&gt; &lt;PACE domain&gt;&#x27;PACE OID is a valid PACE OID (e.g. id-PACE-DH-3DES-CBC-CBC) fitting the implemented algorithm.The PACE domain parameter reference is REQUIRED if the domain parameters are ambiguous, i.e. more than one set of domain parameters are available for PACE. The domain parameters are stored in EF.CardAccess.Send the given General Authenticate APDU to the eID Card to get the encrypted nonce:&#x27;10 86 00 00 &lt;Lc&gt; 7C 00 &lt;Le&gt;&#x27;Send the given General Authenticate APDU to the eID Card to map the nonce:&#x27;10 86 00 00 &lt;Lc&gt; 7C &lt;L7C&gt; 81 &lt;L81&gt; &lt;mapping data&gt;&lt;Le&gt;&#x27;Perform key agreement:&#x27;10 86 00 00 &lt;Lc&gt; 7C &lt;L7C&gt; 83 &lt;L83&gt; &lt;ephemeral public key&gt;&lt;Le&gt;&#x27;The ephemeral public key does not belong to the curve.</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27;2. 7C &lt;L7C&gt; &#x27;80&#x27;&lt;L80&gt;&lt;encrypted nonce&gt; &#x27;90 00&#x27;3. 7C &lt;L7C&gt; &#x27;82&#x27;&lt;L82&gt;&lt;mapping data&gt; &#x27;90 00&#x27;4. Checking error or &#x27;63 00&#x27;.</td></tr></table>

# 3.4 Unit EAC2_ISO7816_I - Chip Authentication

The chip authentication mechanism uses the manage security environment command to verify that the chip is genuine. The terminal and the eID Card generate a shared secret based on the public key data stored in EF.CardSecurity file of the document. This secret is used to derive new session keys for the continued secure messaging session. The genuineness of the MRTD chip is explicitly verified by the authentication token and implicitly verified by its ability to perform Secure Messaging using the new session keys. The test cases specified in this unit verify the correct implementation of the “MSE:Set AT” / “General Authentication” command pair.

<!-- page: 147 -->

EF.CardSecurity file may contain an optional key reference identifier. This is useful if the chip supports multiple keys for Chip Authentication. The MSE:Set AT command can be called either with implicit key selection if no key reference is included in EF.CardSecurity or with the explicit key reference defined in the EF.CardSecurity element. All tests in this unit SHOULD be used with implicit or explicit key reference depending on the presence of the key reference element in EF.CardSecurity.

The EF.CardSecurity may contain more than one ChipAuthenticationPublicKeyInfo. In this case, all appropriate tests must be performed for each key. The corresponding test case is only rated as a PASS if all passes are completed successfully. For test cases where the Chip Authentication mechanism is just used as precondition always the first key is used.

## 3.4.1 Test case EAC2_ISO7816_I_1

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_I_1</td></tr><tr><td>Purpose</td><td>MSE:Set AT / General Authenticate commands with correct ephemeral public key</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2, CA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. The Terminal Authentication MUST have been performed (DV_CERT_1, IS_CERT_1)3. The ChipAuthenticationPublicKeyInfo stored in CardSecurity file MUST have been read to be able to generate an ephemeral key pair.4. All commands are encoded as legally structured Secure Messaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE:Set AT APDU to the eID Card.&#x27;OC 22 41 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects80 &lt;L80&gt; &lt;cryptographic mechanism reference&gt;84 &lt;L84&gt; &lt;private key reference&gt;• The private key reference MUST be included in the APDU if and only if it is specified in the ChipAuthenticationPublicKeyInfo structure stored in EF.CardSecurity file.2. Send the given General Authenticate APDU to the eID Card.&#x27;0C 86 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 97 &lt;L97&gt;&lt;Ne&gt; 8E 08 &lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7C &lt;L7C&gt; 80 &lt;L80&gt; &lt;ephemeral public key&gt;3. Verify the returned authentication token TPICC4. To verify the chips ability to continue the Secure Messaging with the new session keys, an arbitrary SMP APDU is send to the chip.&#x27;0C B0 (80 | &lt;sfi.EF.CardAccess&gt;) 00 0D 97 01 01 8E 08 &lt;checksum&gt; 00&#x27;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; in a valid Secure Messaging response. The returned data MUST be encoded with the OLD session keys.2. 7C &lt;L7C&gt; &#x27;81 &lt;L81&gt; &lt;Nonce&gt; 82 &lt;L82&gt; &lt;Authentication Token&gt; 9000&#x27; in a valid Secure Messaging response. The returned data MUST be encoded with the OLD session keys.</td></tr></table>

<!-- page: 148 -->

<table><tr><td></td><td>3. True4. &#x27;90 00&#x27; and a valid Secure Messaging response. The returned data MUST be encoded with the NEW session keys.</td></tr></table>

# 3.4.2 Test case EAC2_ISO7816_I_2

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_I_2</td></tr><tr><td>Purpose</td><td>MSE:Set AT / General Authenticate commands with correct ephemeral public key, but afterward the old session keys are used.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2, CA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. The Terminal Authentication MUST have been performed (DV_CERT_1, IS_CERT_1)3. The ChipAuthenticationPublicKeyInfo stored in CardSecurity file MUST have been read to be able to generate an ephemeral key pair.4. All commands are encoded as legally structured Secure Messaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE:Set AT APDU to the eID Card.&#x27;OC 22 41 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects80 &lt;L80&gt; &lt;cryptographic mechanism reference&gt;84 &lt;L84&gt; &lt;private key reference&gt;• The private key reference MUST be included in the APDU if and only if it is specified in the ChipAuthenticationPublicKeyInfo structure stored in EF.CardSecurity file.2. Send the given General Authenticate APDU to the eID Card.&#x27;0C 86 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 97 &lt;L97&gt;&lt;Ne&gt; 8E 08 &lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7C &lt;L7c&gt; 80 &lt;L80&gt; &lt;ephemeral public key&gt;3. Verify the returned authentication token T_PICC4. Instead of using the new session keys, the old session keys are used to send an arbitrary SM APDU to the chip.&#x27;0C B0 (80 | &lt;sfi.EF.CardAccess&gt;) 00 0D 97 01 01 8E 08 &lt;checksum&gt; 00&#x27;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; in a valid Secure Messaging response. The returned data MUST be encoded with the OLD session keys.2. 7C &lt;L7c&gt; &#x27;81 &lt;L81&gt; &lt;Nonce&gt; 82 &lt;L82&gt; &lt;Authentication Token&gt; 9000&#x27; in a valid Secure Messaging response. The returned data MUST be encoded with the OLD session keys.3. True4. Checking error. The chip MUST delete the old session key and MUST NOT accept any APDUs with these session keys.</td></tr></table>

<!-- page: 149 -->

# 3.4.3 Test case EAC2_ISO7816_I_3

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_I_3</td></tr><tr><td>Purpose</td><td>MSE:Set AT / General Authenticate commands with invalid ephemeral public key (different key size)</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2, CA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. The Terminal Authentication MUST have been performed (DV_CERT_1, IS_CERT_1)3. The ChipAuthenticationPublicKeyInfo stored in CardSecurity file MUST have been read to be able to generate an ephemeral key pair.4. All commands are encoded as legally structured Secure Messaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE:Set AT APDU to the eID Card.&#x27;OC 22 41 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects80 &lt;L80&gt; &lt;cryptographic mechanism reference&gt;84 &lt;L84&gt; &lt;private key reference&gt;• The private key reference MUST be included in the APDU if and only if it is specified in the ChipAuthenticationPublicKeyInfo structure stored in the EF.CardSecurity file.2. Send the given General Authenticate APDU to the eID Card.&#x27;0C 86 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 97 &lt;L97&gt;&lt;Ne&gt; 8E 08 &lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7C &lt;L7c&gt; 80 &lt;L80&gt; &lt;ephemeral public key&gt;• The ephemeral public key MUST be generated with domain parameters specifying a different key size (e.g. for a 224 bit key in EF.CardSecurity a 192 bit ephemeral key pair is created)3. To verify that the old (PACE based) session keys can still be used, an arbitrary SM APDU is send to the chip.&#x27;0C B0 (80 | &lt;sfi.EF.CardAccess&gt;) 00 0D 97 01 01 8E 08 &lt;checksum&gt; 00&#x27;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; in a valid Secure Messaging response. The returned data MUST be encoded with the OLD session keys.2. Checking error, or warning &#x27;63 00&#x27;. Since there are invalid domain parameters used to generate the ephemeral key pair, the key agreement process MUST always fail.3. &#x27;90 00&#x27; in a valid Secure Messaging response. The returned data MUST be encoded with the OLD session keys.</td></tr></table>

## 3.4.4 Test case EAC2_ISO7816_I_4

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_I_4</td></tr></table>

<!-- page: 150 -->

<table><tr><td>Purpose</td><td>MSE:Set AT / General Authenticate commands with a valid ephemeral public key, but without SecureMessaging</td></tr><tr><td>Version</td><td>EAC2 1.0</td></tr><tr><td>Profile</td><td>PACE, TA2, CA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. The Terminal Authentication MUST have been performed (DV_CERT_1, IS_CERT_1)3. The ChipAuthenticationPublicKeyInfo stored in EF.CardSecurity MUST have been read BEFORE to be able to generate an ephemeral key pair.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE:Set AT APDU to the eID Card.&#x27;00 22 41 A4 &lt;Lc&gt; 80 &lt;L80&gt; &lt;CA OID&gt; 84 &lt;L84&gt;&lt;private key reference&gt;&#x27;The private key reference MUST be included in the APDU if and only if it is specified in the ChipAuthenticationPublicKeyInfo structure stored in the EF.CardSecurity file.Send the given General Authenticate APDU to the eID Card.&#x27;00 86 00 00 &lt;Lc&gt; 7C &lt;L7c&gt; 80 &lt;L80&gt; &lt;ephemeral public key&gt; &lt;Le&gt;&#x27;To verify that the chip has deleted the old (PACE based) session keys, an arbitrary SM APDU is send to the chip&#x27;OC B0 (80 | &lt;sfi.EF.CardAccess&gt;) 00 0D 97 01 01 8E 08 &lt;checksum&gt; 00&#x27;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; or Checking error. A chip may permit the use of an unprotected MSE APDU, however, the SM channel MUST be closed as soon as an unprotected APDU is send. Therefore, the response MUST be send without SM encoding.2. Checking error. The error code SHALL be returned as plain data without SM encoding.3. Checking error. The error code SHALL be returned as plain data without SM encoding.</td></tr></table>

# 3.4.5 Test case EAC2_ISO7816_I_5

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_I_5</td></tr><tr><td>Purpose</td><td>MSE:Set AT / General Authenticate commands with correct ephemeral public key but invalid class byte</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2, CA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. The Terminal Authentication MUST have been performed (DV_CERT_1, IS_CERT_1)3. The ChipAuthenticationPublicKeyInfo stored in CardSecurity file MUST have been read to be able to generate an ephemeral key pair.4. All commands are encoded as legally structured Secure Messaging APDUs.</td></tr></table>

<!-- page: 151 -->

<table><tr><td>Test scenario</td><td>1. Send the given MSE:Set AT APDU to the eID Card.&#x27;8C 22 41 A4</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>80</td></tr><tr><td></td><td>84</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr><tr><td>Expected results</td><td>1. Checking error. Note that the behavior of the chip regarding the Secure Messaging context is undefined. Therefore this error can be returned in plain or as an SM response.2. Checking error. Note that the behavior of the chip regarding the Secure Messaging context is undefined. Therefore this error can be returned in plain or as an SM response.</td></tr></table>

# 3.4.6 Test case EAC2_ISO7816_I_6

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_I_6</td></tr><tr><td>Purpose</td><td>MSE:Set AT / General Authenticate commands with invalid data object tag for the ephemeral public key</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2, CA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. The Terminal Authentication MUST have been performed (DV_CERT_1, IS_CERT_1)3. The ChipAuthenticationPublicKeyInfo stored in CardSecurity file MUST have been read to be able to generate an ephemeral key pair.4. All commands are encoded as legally structured Secure Messaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE:Set AT APDU to the eID Card.&#x27;0C 22 41 A4</td></tr></table>

<!-- page: 152 -->

<table><tr><td></td><td>2. Send the given General Authenticate APDU to the eID Card.`0C 86 00 00</td></tr></table>

# 3.4.7 Test case EAC2_ISO7816_I_7

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_I_7</td></tr><tr><td>Purpose</td><td>MSE:Set AT command with wrongly appended le byte</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2, CA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. The Terminal Authentication MUST have been performed (DV_CERT_1, IS_CERT_1)3. The ChipAuthenticationPublicKeyInfo stored in CardSecurity file MUST have been read to be able to generate an ephemeral key pair.4. All commands are encoded as legally structured Secure Messaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE:Set AT APDU to the eID Card.`0C 22 41 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 97 01 00 8E 08 &lt;Checksum&gt; 00&#x27; &lt;Cryptogram&gt; contains the following encrypted data objects80 &lt;L80&gt; &lt;cryptographic mechanism reference&gt;84 &lt;L84&gt; &lt;private key reference&gt;The private key reference MUST be included in the APDU if and only if it is specified in the ChipAuthenticationPublicKeyInfo structure stored in the EF.CardSecurity file.The APDU has wrongly appended DO97 with an encoded Le byte.To verify that the chip does not activate the new session keys, an arbitrary SM APDU using the OLD keys is send to the chip.`OC B0 (80 | &lt;sfi.EF.CardAccess&gt;) 00 0D 97 01 01 8E 08 &lt;checksum&gt; 00&#x27;</td></tr><tr><td>Expected results</td><td>1. Checking error. Note that the Secure Messaging context is not affected by this error. Therefore this error must be encoded as an SM response.</td></tr></table>

<!-- page: 153 -->

<table><tr><td></td><td>2. &#x27;90 00&#x27; and a valid Secure Messaging response. The returned data MUST be encoded with the OLD session keys.</td></tr></table>

3.4.8 Test case EAC2_ISO7816_I_8

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_I_8</td></tr><tr><td>Purpose</td><td>MSE:Set AT / General Authenticate commands with wrongly missing le byte in GA</td></tr><tr><td>Version</td><td>EAC2_1.03</td></tr><tr><td>Profile</td><td>PACE, TA2, CA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. The Terminal Authentication MUST have been performed (DV_CERT_1, IS_CERT_1)3. The ChipAuthenticationPublicKeyInfo stored in CardSecurity file MUST have been read to be able to generate an ephemeral key pair.4. All commands are encoded as legally structured Secure Messaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE:Set AT APDU to the eID Card.&#x27;OC 22 41 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects80 &lt;L80&gt; &lt;cryptographic mechanism reference&gt;84 &lt;L84&gt; &lt;private key reference&gt;• The private key reference MUST be included in the APDU if and only if it is specified in the ChipAuthenticationPublicKeyInfo structure stored in the EF.CardSecurity file.2. Send the given General Authenticate APDU to the eID Card.&#x27;0C 86 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7C &lt;L7c&gt; 80 &lt;L80&gt; &lt;ephemeral public key&gt;• The APDU has wrongly missing DO97.3. To verify that the chip does not activate the new session keys, an arbitrary SM APDU using the OLD keys is sent to the chip.&#x27;0C B0 (80 | &lt;sfi.EF.CardAccess&gt;) 00 0D 97 01 018E 08 &lt;checksum&gt; 00&#x27;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; in a valid Secure Messaging response. The returned data MUST be encoded with the OLD session keys.2. Checking error. Note that the behavior of the chip regarding the Secure Messaging context is undefined. Therefore this error can be returned in plain or as an SM response.3. If Step 2 response is in plain a checking error is expected. Otherwise the expected result is &#x27;90 00&#x27; and a valid Secure Messaging response. The returned data MUST be encoded with the OLD session keys.</td></tr></table>

<!-- page: 154 -->

# 3.4.9 Test case EAC2_ISO7816_I_9

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_I_9</td></tr><tr><td>Purpose</td><td>MSE:Set AT / General Authenticate commands, providing a (0,0) public key to General Authenticate</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2, CA2, ECDH</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. The Terminal Authentication MUST have been performed (DV_CERT_1, IS_CERT_1)3. The ChipAuthenticationPublicKeyInfo stored in CardSecurity file MUST have been read to be able to generate an ephemeral key pair.4. All commands are encoded as legally structured Secure Messaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE:Set AT APDU to the eID Card.&#x27;0C 22 41 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects80 &lt;L80&gt; &lt;cryptographic mechanism reference&gt;84 &lt;L84&gt; &lt;private key reference&gt;• The private key reference MUST be included in the APDU if and only if it is specified in the ChipAuthenticationPublicKeyInfo structure stored in the EF.CardSecurity file.2. Send the given General Authenticate APDU to the eID Card.&#x27;0C 86 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 97 &lt;L97&gt;&lt;Ne&gt; 8E 08 &lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7C &lt;L7c&gt; 80 &lt;L80&gt; &lt;ephemeral public key&gt;• The public key has both coordinates set to zero.3. To verify that the old session keys are still valid, an arbitrary SM APDU is send to the chip.&#x27;0C B0 (80 | &lt;sfi.EF.CardAccess&gt;) 00 0D 97 01 01 8E 08 &lt;checksum&gt; 00&#x27;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; in a valid Secure Messaging response. The returned data MUST be encoded with the OLD session keys.2. Checking error or warning processing &#x27;63 00&#x27;. Note: Even if public key validation is not done, DH computation SHOULD fail with this input. The error MUST be encoded in a Secure Messaging response using the OLD session keys.3. &#x27;90 00&#x27; and a valid Secure Messaging response. The returned data MUST be encoded with the OLD session keys.</td></tr></table>

# 3.4.10 Test case EAC2_ISO7816_I_10

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_I_10</td></tr><tr><td>Purpose</td><td>MSE:Set AT / General Authenticate commands, test borderline cases for x- and y-</td></tr></table>

<!-- page: 155 -->

<table><tr><td></td><td>coordinates (small x coordinate)</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2, CA2, ECDH</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. The Terminal Authentication MUST have been performed (DV_CERT_1, IS_CERT_1)3. The ChipAuthenticationPublicKeyInfo stored in CardSecurity file MUST have been read to be able to generate an ephemeral key pair.4. All commands are encoded as legally structured Secure Messaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE:Set AT APDU to the eID Card.&#x27;OC 22 41 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects80 &lt;L80&gt; &lt;cryptographic mechanism reference&gt;84 &lt;L84&gt; &lt;private key reference&gt;• The private key reference MUST be included in the APDU if and only if it is specified in the ChipAuthenticationPublicKeyInfo structure stored in the EF.CardSecurity file.2. Send the given General Authenticate APDU to the eID Card.&#x27;0C 86 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 97 &lt;L97&gt;&lt;Ne&gt; 8E 08 &lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7C &lt;L7C&gt; 80 &lt;L80&gt; &lt;ephemeral public key&gt;• Use an ephemeral public key with an x-coordinate requiring less than [log256 q] bytes to be represented. Pad with zero bytes. (For details on q see [R6])3. Verify the returned authentication token TPICC4. To verify the chips ability to continue the Secure Messaging with the new session keys, an arbitrary SM APDU is send to the chip.&#x27;0C B0 (80 | &lt;sfi.EF.CardAccess&gt;) 00 0D 97 01 01 8E 08 &lt;checksum&gt; 00&#x27;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; in a valid Secure Messaging response. The returned data MUST be encoded with the OLD session keys.2. &#x27;7C &lt;L7C&gt; 81 &lt;L81&gt; &lt;Nonce&gt; 82 &lt;L82&gt; &lt;Authentication Token&gt; 9000&#x27; in a valid Secure Messaging response. The returned data MUST be encoded with the OLD session keys.3. True4. &#x27;90 00&#x27; and a valid Secure Messaging response. The returned data MUST be encoded with the new session keys.</td></tr></table>

## 3.4.11 Test case EAC2_ISO7816_I_11

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_I_11</td></tr><tr><td>Purpose</td><td>MSE:Set AT / General Authenticate commands, test borderline cases for x- and y-coordinates (large x coordinate)</td></tr></table>

<!-- page: 156 -->

<table><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2, CA2, ECDH</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. The Terminal Authentication MUST have been performed (DV_CERT_1, IS_CERT_1)3. The ChipAuthenticationPublicKeyInfo stored in CardSecurity file MUST have been read to be able to generate an ephemeral key pair.4. All commands are encoded as legally structured Secure Messaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE:Set AT APDU to the eID Card.&#x27;0C 22 41 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects80 &lt;L80&gt; &lt;cryptographic mechanism reference&gt;84 &lt;L84&gt; &lt;private key reference&gt;• The private key reference MUST be included in the APDU if and only if it is specified in the ChipAuthenticationPublicKeyInfo structure stored in the EF.CardSecurity file.2. Send the given General Authenticate APDU to the eID Card.&#x27;0C 86 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 97 &lt;L97&gt;&lt;Ne&gt; 8E 08 &lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7C &lt;L7C&gt; 80 &lt;L80&gt; &lt;ephemeral public key&gt;• Use an ephemeral public key with an x-coordinate having its highest bit set to 13. Verify the returned authentication token T_PICC4. To verify the chips ability to continue the Secure Messaging with the new session keys, an arbitrary SM APDU is send to the chip.&#x27;0C B0 (80 | &lt;sfi.EF.CardAccess&gt;) 00 0D 97 01 01 8E 08 &lt;checksum&gt; 00&#x27;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; in a valid Secure Messaging response. The returned data MUST be encoded with the OLD session keys.2. &#x27;7C &lt;L17C&gt; 81 &lt;L81C&gt; &lt;Nonce&gt; 82 &lt;L82C&gt; &lt;Authentication Token&gt; 9000&#x27; in a valid Secure Messaging response. The returned data MUST be encoded with the OLD session keys.3. True4. &#x27;90 00&#x27; and a valid Secure Messaging response. The returned data MUST be encoded with the new session keys.</td></tr></table>

# 3.4.12 Test case EAC2_ISO7816_I_12

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_I_12</td></tr><tr><td>Purpose</td><td>MSE:Set AT / General Authenticate commands, test borderline cases for x- and y-coordinates (small y coordinate)</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr></table>

<!-- page: 157 -->

<table><tr><td>Profile</td><td>PACE, TA2, CA2, ECDH</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. The Terminal Authentication MUST have been performed (DV_CERT_1, IS_CERT_1)3. The ChipAuthenticationPublicKeyInfo stored in CardSecurity file MUST have been read to be able to generate an ephemeral key pair.4. All commands are encoded as legally structured Secure Messaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE:Set AT APDU to the eID Card.&#x27;0C 22 41 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects80 &lt;L80&gt; &lt;cryptographic mechanism reference&gt;84 &lt;L84&gt; &lt;private key reference&gt;• The private key reference MUST be included in the APDU if and only if it is specified in the ChipAuthenticationPublicKeyInfo structure stored in the EF.CardSecurity file.2. Send the given General Authenticate APDU to the eID Card.&#x27;0C 86 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 97 &lt;L97&gt;&lt;Ne&gt; 8E 08 &lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7C &lt;L7c&gt; 80 &lt;L80&gt; &lt;ephemeral public key&gt;• Use an ephemeral public key with a y-coordinate requiring less than[log256 q] bytes to be represented. Pad with zero bytes. (For details on qsee [R6])3. Verify the returned authentication token T_PICC4. To verify the chips ability to continue the Secure Messaging with the newsession keys, an arbitrary SM APDU is send to the chip.&#x27;0C B0 (80 | &lt;sfi.EF.CardAccess&gt;) 00 0D 97 01 018E 08 &lt;checksum&gt; 00&#x27;</td></tr><tr><td>Expected results</td><td>1. ‘90 00’ in a valid Secure Messaging response. The returned data MUST beencoded with the OLD session keys.2. ’7C &lt;L7C&gt; 81 &lt;L81&gt; &lt;Nonce&gt; 82 &lt;L82&gt; &lt;Authentication Token&gt; 9000’ in a valid Secure Messaging response. The returned data MUST beencoded with the OLD session keys.3. True4. ’90 00’ and a valid Secure Messaging response. The returned data MUSTbe encoded with the new session keys.</td></tr></table>

# 3.4.13 Test case EAC2_ISO7816_I_13

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_I_13</td></tr><tr><td>Purpose</td><td>MSE:Set AT / General Authenticate commands, test borderline cases for x- and y-coordinates (large y coordinate)</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2, CA2, ECDH</td></tr></table>

<!-- page: 158 -->

<table><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. The Terminal Authentication MUST have been performed (DV_CERT_1, IS_CERT_1)3. The ChipAuthenticationPublicKeyInfo stored in CardSecurity file MUST have been read to be able to generate an ephemeral key pair.4. All commands are encoded as legally structured Secure Messaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE:Set AT APDU to the eID Card.&#x27;0C 22 41 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects80 &lt;L80&gt; &lt;cryptographic mechanism reference&gt;84 &lt;L84&gt; &lt;private key reference&gt;• The private key reference MUST be included in the APDU if and only if it is specified in the ChipAuthenticationPublicKeyInfo structure stored in EF.CardSecurity file.2. Send the given General Authenticate APDU to the eID Card.&#x27;0C 86 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 97 &lt;L97&gt;&lt;Ne&gt; 8E 08 &lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7C &lt;L7C&gt; 80 &lt;L80&gt; &lt;ephemeral public key&gt;• Use an ephemeral public key with a y-coordinate having its highest bit set to 13. Verify the returned authentication token PTICC4. To verify the chips ability to continue the Secure Messaging with the new session keys, an arbitrary SM APDU is send to the chip.&#x27;0C B0 (80 | &lt;sfi.EF.CardAccess&gt;) 00 0D 97 01 01 8E 08 &lt;checksum&gt; 00&#x27;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; in a valid Secure Messaging response. The returned data MUST be encoded with the OLD session keys.2. &#x27;7C &lt;L7C&gt; 81 &lt;L81&gt; &lt;Nonce&gt; 82 &lt;L82&gt; &lt;Authentication Token&gt; 9000&#x27; in a valid Secure Messaging response. The returned data MUST be encoded with the OLD session keys.3. True4. &#x27;90 00&#x27; and a valid Secure Messaging response. The returned data MUST be encoded with the new session keys.</td></tr></table>

# 3.4.14 Test case EAC2_ISO7816_I_14

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_I_14</td></tr><tr><td>Purpose</td><td>MSE:Set AT command with an incorrect private key referenceNote:The support for key references is not mandatory for the chip. This test is set optional.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2, CA2</td></tr></table>

<!-- page: 159 -->

<table><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. The Terminal Authentication MUST have been performed (DV_CERT_1, IS_CERT_1)3. The ChipAuthenticationPublicKeyInfo stored in CardSecurity file MUST have been read to be able to generate an ephemeral key pair.4. All commands are encoded as legally structured Secure Messaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE:Set AT APDU to the eID Card.&#x27;0C 22 41 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects80 &lt;L80&gt; &lt;cryptographic mechanism reference&gt;84 &lt;L84&gt; &lt;invalid private key reference&gt;• A private key reference MUST be included in the APDU. This key reference MUST be different from the one potentially specified in the ChipAuthenticationPublicKeyInfo structure stored in EF.CardSecurity file (see ICS).2. To verify that the old session keys are still valid, an arbitrary SM APDU is send to the chip.&#x27;OC B0 (80 | &lt;sfi.EF.CardAccess&gt;) 00 0D 97 01 01 8E 08 &lt;checksum&gt; 00&#x27;</td></tr><tr><td>Expected results</td><td>1. Checking error or warning processing &#x27;63 00&#x27;. The error MUST be encoded in a Secure Messaging response using the OLD session keys.2. &#x27;90 00&#x27; and a valid Secure Messaging response. The returned data MUST be encoded with the OLD session keys.</td></tr></table>

# 3.4.15 Test case EAC2_ISO7816_I_15

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_I_15</td></tr><tr><td>Purpose</td><td>Check the Chip authentication failure (using DH) – wrong value (value strictly bigger than the Prime)</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2, CA2, DH</td></tr><tr><td>Preconditions</td><td>The PACE mechanism MUST have been performed.The Terminal Authentication MUST have been performed (DV_CERT_1, IS_CERT_1)The ChipAuthenticationPublicKeyInfo stored in CardSecurity file MUST have been read to be able to generate an ephemeral key pair.All commands are encoded as legally structured Secure Messaging APDUs.</td></tr><tr><td>Test scenario</td><td>Send the given MSE:Set AT APDU to the eID Card.&#x27;OC 22 41 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects80 &lt;L80&gt; &lt;cryptographic mechanism reference&gt;84 &lt;L84&gt; &lt;private key reference&gt;</td></tr></table>

<!-- page: 160 -->

<table><tr><td></td><td>The private key reference MUST be included in the APDU if and only if it is specified in the ChipAuthenticationPublicKeyInfo structure stored in EF.CardSecurity file.Send the given General Authenticate APDU to the eID Card.&#x27;OC 86 00 00</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; in a valid Secure Messaging response. The returned data MUST be encoded with the OLD session keys.Checking error or warning processing &#x27;63 00&#x27;. The SW MUST be wrapped with the old session keys. Subsequent command MUST be wrapped with the old session keys.&#x27;90 00&#x27; and a valid Secure Messaging response. The returned data MUST be encoded with the OLD session keys.</td></tr></table>

3.4.16 Test case EAC2_ISO7816_I_16

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_I_16</td></tr><tr><td>Purpose</td><td>Check the Chip authentication failure (using ECDH) – wrong point (value does not belong to the curve)</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2, CA2, ECDH</td></tr><tr><td>Preconditions</td><td>The PACE mechanism MUST have been performed.The Terminal Authentication MUST have been performed (DV_CERT_1, IS_CERT_1)The ChipAuthenticationPublicKeyInfo stored in CardSecurity file MUST have been read to be able to generate an ephemeral key pair.All commands are encoded as legally structured Secure Messaging APDUs.</td></tr><tr><td>Test scenario</td><td>Send the given MSE:Set AT APDU to the eID Card.&#x27;OC 22 41 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects80 &lt;L80&gt; &lt;cryptographic mechanism reference&gt;84 &lt;L84&gt; &lt;private key reference&gt;The private key reference MUST be included in the APDU if and only if it is specified in the ChipAuthenticationPublicKeyInfo structure stored in EF.CardSecurity file.</td></tr></table>

<!-- page: 161 -->

<table><tr><td></td><td>2. Send the given General Authenticate APDU to the eID Card.&#x27;OC 86 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 97 &lt;L97&gt;&lt;Ne&gt; 8E 08 &lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7C &lt;L7C&gt; 80 &lt;L80&gt; &lt;ephemeral public key&gt;• Use an ephemeral public key with a wrong point (value does not belong to the curve)3. To verify that the old session keys are still valid, an arbitrary SM APDU is send to the chip.&#x27;0C B0 (80 | &lt;sfi.EF.CardAccess&gt;) 00 0D 97 01 01 8E 08 &lt;checksum&gt; 00&#x27;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; in a valid Secure Messaging response. The returned data MUST be encoded with the OLD session keys.2. Checking error or warning processing &#x27;63 00&#x27;. The SW MUST be wrapped with the old session keys. Subsequent command MUST be wrapped with the old session keys.3. &#x27;90 00&#x27; and a valid Secure Messaging response. The returned data MUST be encoded with the OLD session keys.</td></tr></table>

# 3.4.17 Test case EAC2_ISO7816_I_17

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_I_17</td></tr><tr><td>Purpose</td><td>MSE:Set AT / General Authenticate commands with correct ephemeral public key using ChipAuthenticationPublicKeyInfo encapsulated in PrivilegedTerminalInfo</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Profile</td><td>PACE, TA2, CA2, CS</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. The Terminal Authentication MUST have been performed (DV_CERT_1, IS_CERT_1)3. The ChipAuthenticationPublicKeyInfo encapsulated in PrivilegedTerminalInfo stored in ChipSecurity file MUST have been read to be able to generate an ephemeral key pair.4. All commands are encoded as legally structured Secure Messaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE:Set AT APDU to the eID Card.&#x27;0C 22 41 A4</td></tr><tr><td></td><td>1. Send the given MSE:Set AT APDU to the eID Card.&#x27;0C 22 41 A4</td></tr><tr><td colspan="2">2. Send the given General Authenticate APDU to the eID Card.&#x27;0C 86 00 00</td></tr></table>

<!-- page: 162 -->

<table><tr><td></td><td>•.</td><td></td></tr><tr><td>Expected results</td><td>1.</td><td>‘90 00’ in a valid Secure Messaging response. The returned data MUST be encoded with the OLD session keys.2.</td></tr><tr><td></td><td>3.</td><td>‘7C</td></tr><tr><td></td><td>4.</td><td>To verify that the old session keys are still valid, an arbitrary SM APDU is send to the chip.‘0C B0 (80 | &lt;sfi.EF.CardAccess&gt;) 00 0D 97 01 01 8E 08 &lt;checksum&gt; 00’</td></tr><tr><td>Expected results</td><td>1.</td><td>‘90 00’ in a valid Secure Messaging response. The returned data MUST be encoded with the OLD session keys.‘7C</td></tr><tr><td></td><td>2.</td><td>‘CL\( _{7C} \)&gt; ’81</td></tr><tr><td></td><td>3.</td><td>‘L\( _{81} \)&gt;</td></tr><tr><td></td><td>4.</td><td>‘L\( _{81} \)&gt;</td></tr></table>

# 3.5 Unit EAC2_ISO7816_J - Certificate verification

During the Terminal Authentication process the certificate chain from the trust point returned by the PACE protocol down to the terminal certificate is verified. This is done by an alternating sequence of MSE: Set DST and Verify Certificate commands. This unit covers all certificate verification test cases which do NOT update the chips persistent memory. This means that all tests in this unit can be repeated with the same set of certificates.

PACE mechanism is performed with CAN (IS and ST) or PIN (AT). Used Certificate Holder Authorization Template MUST match terminal type and authorization given by the certificate chain.

## 3.5.1 Test case EAC2_ISO7816_J_1

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J_1</td></tr><tr><td>Purpose</td><td>Positive test with a valid chain of CV certificates.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.3. All response data MUST be SM protected.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 1” chapter as DV_CERT_1.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08</td></tr></table>

<!-- page: 163 -->

<table><tr><td></td><td></td><td>&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;3. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certificate Holder Reference stored inside the DV-Certificate sentin step 2 has to be used.4. Send the appropriate IS-Certificate as specified in the “Certificate Set 1”chapter as IS_CERT_1.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid SM response2. &#x27;90 00&#x27; within a valid SM response3. &#x27;90 00&#x27; within a valid SM response4. &#x27;90 00&#x27; within a valid SM response</td></tr></table>

# 3.5.2 Test case EAC2_ISO7816_J_2

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J_2</td></tr><tr><td>Purpose</td><td>Test with an invalid Certification Authority Reference.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;BAD Certification Authority Reference&gt;• The Certification Authority Reference returned by the PACE mechanism is changed in the last character to create an invalid reference.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 1” chapter as DV_CERT_1.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;</td></tr></table>

<!-- page: 164 -->

<table><tr><td></td><td>5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;3. Send the given MSE: Set DST APDU to the eID Card. &#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.4. Send the appropriate IS-Certificate as specified in the “Certificate Set 1” chapter as IS_CERT_1.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; or checking error within a valid SM response. Note that some chip OS accept the selection of an unavailable public key and return an error only when the public key is used for the selected purpose.2. Checking error or &#x27;6300&#x27; within a valid SM response.3. &#x27;90 00&#x27; or checking error within a valid SM response. Note that some chip OS accept the selection of an unavailable public key an return an error only when the public key is used for the selected purpose.4. Checking error or &#x27;6300&#x27; within a valid SM response. Since the DV certificate was not verified successfully, it MUST NOT be possible to use it as the trust point for the IS-Certificate verification.</td></tr></table>

# 3.5.3 Test case EAC2_ISO7816_J_3

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J_3</td></tr><tr><td>Purpose</td><td>Test with an invalid certificate signature.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 1” chapter as DV_CERT_1.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects</td></tr></table>

<!-- page: 165 -->

<table><tr><td></td><td>7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;bad certificate signature&gt;The signature object of the certificate has been changed in last digit to make it invalidSend the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;&lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.Send the appropriate IS-Certificate as specified in the “Certificate Set 1” chapter as IS_CERT_1.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;&lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid SM response2. Checking error or &#x27;63 00&#x27; within a valid SM response.3. &#x27;90 00&#x27; or checking error within a valid SM response. Note that some chip OS accept the selection of an unavailable public key and return an error only when the public key is used for the selected purpose.4. Checking error or &#x27;63 00&#x27; within a valid SM response. Since the DV certificate was not verified successfully, it MUST NOT be possible to use it as the trust point for the IS-Certificate verification.</td></tr></table>

# 3.5.4 Test case EAC2_ISO7816_J_4

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J_4</td></tr><tr><td>Purpose</td><td>Test with a missing certificate signature.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>83</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 1” chapter as DV_CERT_1.&#x27;0C 2A 00 BE</td></tr><tr><td></td><td>&lt;Checksum&gt;</td></tr></table>

<!-- page: 166 -->

<table><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td>[F2]</td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•[F2]</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td colspan="2">Test case EAC2_ISO7816_J_5</td></tr></table>

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J_5</td></tr><tr><td>Purpose</td><td>Test with a missing certificate body.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6</td></tr><tr><td></td><td>&#x27;OC 22 81 B6</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr></table>

<!-- page: 167 -->

<table><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td>[IMAGE]</td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•[IMAGE]</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td colspan="2">Test case EAC2_ISO7816_J_6</td></tr></table>

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J_6</td></tr><tr><td>Purpose</td><td>Test a DV certificate with a missing Holder Authorization.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22_81_B6</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27; &lt;Cryptogram&gt; contains the following encrypted data objects83</td></tr><tr><td></td><td>The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 1” chapter as DV_CERT_1a.&#x27;OC 2A_00_BE</td></tr></table>

<!-- page: 168 -->

<table><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td>[7]</td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•[7]</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td colspan="2">Expected results</td></tr><tr><td></td><td>1.</td><td>&#x27;90 00&#x27; within a valid SM response</td></tr><tr><td></td><td>2.</td><td>Checking error or &#x27;6300&#x27; within a valid SM response.</td></tr><tr><td></td><td>3.</td><td>&#x27;90 00&#x27; or checking error within a valid SM response. Note that some chip OS accept the selection of an unavailable public key and return an error only when the public key is used for the selected purpose.</td></tr><tr><td></td><td>4.</td><td>Checking error or &#x27;6300&#x27; within a valid SM response. Since the DV certificate was not verified successfully, it MUST NOT be possible to use it as the trust point for the IS-Certificate verification.</td></tr></table>

# 3.5.7 Test case EAC2_ISO7816_J_7

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J_7</td></tr><tr><td>Purpose</td><td>Test a DV certificate with a missing effective date.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6</td></tr><tr><td></td><td>*1. &lt;Cryptogram&gt; contains the following encrypted data objects83</td></tr><tr><td></td><td>*2. The Certification Authority Reference&gt;</td></tr><tr><td></td><td>*3. The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the &quot;Certificate Set 1&quot; chapter as DV_CERT_1b.&#x27;OC 2A 00 BE</td></tr><tr><td></td><td>*4. &lt;Cryptogram&gt; 8E 08</td></tr></table>

<!-- page: 169 -->

<table><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td>[7X2]</td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•[7Y2]</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td colspan="2">Test case EAC2_ISO7816_J_8</td></tr></table>

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J_8</td></tr><tr><td>Purpose</td><td>Test a DV certificate with a missing expiration date.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6</td></tr></table>

<!-- page: 170 -->

<table><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td>[7X2]</td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•[7X2]</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td colspan="2">Test case EAC2_ISO7816_J_9</td></tr></table>

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J_9</td></tr><tr><td>Purpose</td><td>Test a DV certificate with an incorrect encoded effective date (bad BCD coding). Note:The date format verification is not mandatory for the chip. This test is set optional.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2, DATE</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 1” chapter as DV_CERT_1d.</td></tr></table>

<!-- page: 171 -->

<table><tr><td></td><td>&#x27;0C 2A 00 BE</td></tr></table>

# 3.5.10 Test case EAC2_ISO7816_J_10

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J_10</td></tr><tr><td>Purpose</td><td>Test a DV certificate with an incorrect encoded expiration date. (bad BCD coding)Note:The date format verification is not mandatory for the chip. This test is set optional.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2, DATE</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22</td></tr></table>

<!-- page: 172 -->

<table><tr><td></td><td>2. Send the appropriate DV-Certificate as specified in the “Certificate Set 1” chapter as DV_CERT_1e.&#x27;0C 2A 00 BE</td></tr><tr><td></td><td>&lt;Checksum&gt;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid SM response2. Checking error or &#x27;6300&#x27; within a valid SM response. Note that some chip OS accept the selection of an unavailable public key and return an error only when the public key is used for the selected purpose.4. Checking error or &#x27;6300&#x27; within a valid SM response. Since the DV certificate was not verified successfully, it MUST NOT be possible to use it as the trust point for the IS-Certificate verification.</td></tr></table>

# 3.5.11 Test case EAC2_ISO7816_J_11

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J_11</td></tr><tr><td>Purpose</td><td>Test the “Current Date” update mechanism with a new foreign IS certificate.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be used as returned by the PACE mechanism.</td></tr></table>

<!-- page: 173 -->

2. Send the appropriate DV-Certificate as specified in the “Certificate Set 2” chapter as DV_CERT_2.

```xml
'0C 2A 00 BE <Lc> 87 <L87> 01 <Cryptogram> 8E 08 <Checksum> <Le>'
```

- <Cryptogram> contains the following encrypted data objects
7F 4E <L$ _{7F4E} $> <certificate body>
5F 37 <L$ _{5F37} $> <certificate signature>

• This DV-certificate is marked as a foreign DV-certificate.

3. Send the given MSE: Set DST APDU to the eID Card.

```xml
'0C 22 81 B6 <Lc> 87 <L87> 01 <Cryptogram> 8E 08
<Checksum> 00'
• <Cryptogram> contains the following encrypted data objects
```

83 <L$_{83}$> <Certification Authority Reference>

- The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.

4. Send the appropriate IS-Certificate as specified in the “Certificate Set 2” chapter as IS_CERT_2a.

```xml
'0C 2A 00 BE <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08 <Checksum> <Le>'
```

- <Cryptogram> contains the following encrypted data objects 7F 4E <L$_{F4E}$> <certificate body>

5F 37 <L$_{5F37}$> <certificate signature>

- This certificate has an advanced effective date. Since the DV certificate was marked as a foreign one, the chip MUST NOT update the current date.

- Reset the chip after this step and restore the preconditions for this test case before the next step is performed.

5. Send the given MSE: Set DST APDU to the eID Card.

```xml
'0C 22 81 B6 <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08 <Checksum> 00'
```

- <Cryptogram> contains the following encrypted data objects

83 <L83> <Certification Authority Reference>

- The Certification Authority Reference MUST be used as returned by the PACE mechanism.

6. Send the appropriate DV-Certificate as specified in the “Certificate Set 2” chapter as DV_CERT_2.

```xml
'0C 2A 00 BE <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08 <Checksum> <Le>'
```

- <Cryptogram> contains the following encrypted data objects

7F 4E <L$_{7F4E}$> <certificate body>
5F 37 <L$_{5F37}$> <certificate signature>

• This DV-certificate is marked as a foreign DV-certificate.

7. Send the given MSE: Set DST APDU to the eID Card.

```xml
'0C 22 81 B6 <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08 <Checksum> 00'
```

- <Cryptogram> contains the following encrypted data objects

83 <L$_{83}$> <Certification Authority Reference>

<!-- page: 174 -->

<table><tr><td></td><td>The Certificate Holder Reference stored inside the DV-Certificate sent in step 6 has to be used.Send the appropriate IS-Certificate as specified in the “Certificate Set 2” chapter as IS_CERT_2b.‘0C 2A 00 BE</td></tr><tr><td>Expected results</td><td>1. ‘90 00’ within a valid SM response.2. ‘90 00’ within a valid SM response.3. ‘90 00’ within a valid SM response.4. ‘90 00’ within a valid SM response.5. ‘90 00’ within a valid SM response.6. ‘90 00’ within a valid SM response.7. ‘90 00’ within a valid SM response.8. ‘90 00’ within a valid SM response. This certificate MUST still be accepted since the chip MUST NOT change the current date based on the foreign IS certificate.</td></tr></table>

# 3.5.12 Test case EAC2_ISO7816_J_12

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J_12</td></tr><tr><td>Purpose</td><td>Test with a valid chain of CV certificates but without using SecureMessaging.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.‘00 22 81 B6</td></tr><tr><td></td><td>Reference&gt;’The Certification Authority Reference MUST be used as returned by the PACE mechanism.The APDU is send in plain without Secure Messaging2. Send the appropriate DV-Certificate as specified in the “Certificate Set 1” chapter as DV_CERT_1.‘0C 2A 00 BE</td></tr><tr><td></td><td>&lt;Checksum&gt;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr></table>

<!-- page: 175 -->

<table><tr><td></td><td>3. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be used as returned by the PACE mechanism.• The APDU is send as a valid SM APDU.4. Send the appropriate DV-Certificate as specified in the “Certificate Set 1” chapter as DV_CERT_1.&#x27;00 2A 00 BE &lt;Lc&gt; 7F 4E &lt;L7F4E&gt; &lt;body&gt; 5F 37 &lt;L5F37&gt;&lt;signature&gt;&#x27;5. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certificate Holder Reference stored inside the DV-Certificate sent in step 4 has to be used.• The APDU is send as a valid SM APDU.</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; or Checking error. A chip may permit the use of an unprotected MSE APDU, however, the SM channel MUST be closed as soon as an unprotected APDU is send. Therefore, the response MUST be send without SM encoding.2. Checking error. Since the SM channel MUST have been closed in Step 1, the chip MUST return an error without SM encoding here.3. &#x27;90 00&#x27; within a valid SM response4. &#x27;90 00&#x27; or Checking error. A chip may permit the use of an unprotected PSO APDU, however, the SM channel MUST be closed as soon as an unprotected APDU is send. Therefore, the response MUST be send without SM encoding.5. Checking error. Since the SM channel MUST have been closed in Step 4, the chip MUST return an error without SM encoding here.</td></tr></table>

# 3.5.13 Test case EAC2_ISO7816_J_13

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J_13</td></tr><tr><td>Purpose</td><td>Test the MSE:Set DST command with an invalid class byte.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All commands are encoded as legally structured Secure Messaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.`8C 22 81 B6</td></tr></table>

<!-- page: 176 -->

<table><tr><td></td><td>•</td><td></td></tr></table>

# 3.5.14 Test case EAC2_ISO7816_J_14

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J_14</td></tr><tr><td>Purpose</td><td>Test the Verify Certificate command with an invalid class byte.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All commands are encoded as legally structured Secure Messaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6</td></tr></table>

<!-- page: 177 -->

<table><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid SM response.2. Checking error. Note that the behavior of the chip regarding the Secure Messaging context is undefined. Therefore this error can be returned in plain or as an SM response.3. Skipped or &#x27;90 00&#x27; in a valid SM response</td></tr></table>

# 3.5.15 Test case EAC2_ISO7816_J_15

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J_15</td></tr><tr><td>Purpose</td><td>Test with an invalid certificate body tag.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6</td></tr><tr><td>Expected results</td><td>1. &#x27;90&#x27; 00&#x27; within a valid SM response.2. Checking error or &#x27;63 00&#x27; within a valid SM response.</td></tr></table>

<!-- page: 178 -->

<table><tr><td></td><td>3. &#x27;90 00&#x27; or checking error within a valid SM response. Note that some chip OS accept the selection of an unavailable public key and return an error only when the public key is used for the selected purpose.4. Checking error or &#x27;63 00&#x27; within a valid SM response. Since the DV certificate was not verified successfully, it MUST NOT be possible to use it as the trust point for the IS-Certificate verification.</td></tr></table>

3.5.16 Test case EAC2_ISO7816_J_16

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J_16</td></tr><tr><td>Purpose</td><td>Test with an invalid certificate signature tag.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid SM response2. Checking error or &#x27;63 00&#x27; within a valid SM response.</td></tr></table>

<!-- page: 179 -->

<table><tr><td></td><td>3. &#x27;90 00&#x27; or checking error within a valid SM response. Note that some chip OS accept the selection of an unavailable public key and return an error only when the public key is used for the selected purpose.4. Checking error or &#x27;63 00&#x27; within a valid SM response. Since the DV certificate was not verified successfully, it MUST NOT be possible to use it as the trust point for the IS-Certificate verification.</td></tr></table>

# 3.5.17 Test case EAC2_ISO7816_J_17

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J_17</td></tr><tr><td>Purpose</td><td>Test a DV certificate with an incorrect Gregorian effective date.Note:The date format verification is not mandatory for the chip. This test is set optional.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2, DATE</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr></table>

<!-- page: 180 -->

<table><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid SM response2. Checking error or &#x27;63 00&#x27; within a valid SM response.3. &#x27;90 00&#x27; or checking error within a valid SM response. Note that some chip OS accept the selection of an unavailable public key and return an error only when the public key is used for the selected purpose.4. Checking error or &#x27;63 00&#x27; within a valid SM response. Since the DV certificate was not verified successfully, it MUST NOT be possible to use it as the trust point for the IS-Certificate verification.</td></tr></table>

# 3.5.18 Test case EAC2_ISO7816_J_18

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J_18</td></tr><tr><td>Purpose</td><td>Test a DV certificate with an incorrect Gregorian expiration date.Note:The date format verification is not mandatory for the chip. This test is set optional.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2, DATE</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr></table>

<!-- page: 181 -->

<table><tr><td></td><td>7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid SM response2. Checking error or &#x27;6300&#x27; within a valid SM response.3. &#x27;90 00&#x27; or checking error within a valid SM response. Note that some chip OS accept the selection of an unavailable public key and return an error only when the public key is used for the selected purpose.4. Checking error or &#x27;6300&#x27; within a valid SM response. Since the DV certificate was not verified successfully, it MUST NOT be possible to use it as the trust point for the IS-Certificate verification.</td></tr></table>

# 3.5.19 Test case EAC2_ISO7816_J_19

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J_19</td></tr><tr><td>Purpose</td><td>Test a DV certificate with an expiration date BEFORE the effective date.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr></table>

<!-- page: 182 -->

<table><tr><td></td><td>•</td><td></td></tr><tr><td>Expected results</td><td>1.</td><td>‘90 00’ within a valid SM response2.</td></tr><tr><td></td><td>3.</td><td>‘90 00’ or checking error within a valid SM response. Note that some chip OS accept the selection of an unavailable public key and return an error only when the public key is used for the selected purpose.4.</td></tr><tr><td></td><td>4.</td><td>Checking error or ‘6300’ within a valid SM response. Since the DV certificate was not verified successfully, it MUST NOT be possible to use it as the trust point for the IS-Certificate verification.</td></tr></table>

# 3.5.20 Test case EAC2_ISO7816_J_20

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J_20</td></tr><tr><td>Purpose</td><td>Test correct removal of temporary keys.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.3. All response data MUST be SM protected.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.‘0C 22 81 B6</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td rowspan="2">2. Send the appropriate DV-Certificate as specified in the “Certificate Set 1” chapter as DV_CERT_1.‘0C 2A 00 BE</td></tr><tr><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr></table>

<!-- page: 183 -->

<table><tr><td></td><td></td><td>&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;</td></tr><tr><td>Expected results</td><td colspan="2">1. &#x27;90 00&#x27; within a valid SM response.2. &#x27;90 00&#x27; within a valid SM response.3. &#x27;90 00&#x27; or checking error within a valid SM response. Note that some chip OS accept the selection of an unavailable public key and return an error only when the public key is used for the selected purpose.4. Checking error or &#x27;6300&#x27; within a valid SM response. The temporary key of the DV certificate MUST have been deleted during the reset. Therefore it MUST NOT be possible to verify the IS certificate based on this key.</td></tr></table>

# 3.5.21 Test case EAC2_ISO7816_J_21

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J21</td></tr><tr><td>Purpose</td><td>Test a DV certificate with invalid combination of OID and discretionary data object in the Certificate Holder Authorization element.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr></table>

<!-- page: 184 -->

<table><tr><td></td><td>4. Send the appropriate IS-Certificate as specified in the “Certificate Set 1” chapter as IS_CERT_1.‘0C 2A 00 BE</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid SM response.2. Checking error or &#x27;6300&#x27; within a valid SM response.3. &#x27;90 00&#x27; or checking error within a valid SM response. Note that some chip OS accept the selection of an unavailable public key and return an error only when the public key is used for the selected purpose.4. Checking error or &#x27;6300&#x27; within a valid SM response. Since the DV certificate was not verified successfully, it MUST NOT be possible to use it as the trust point for the IS-Certificate verification.</td></tr></table>

# 3.5.22 Test case EAC2_ISO7816_J_22

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J_22</td></tr><tr><td>Purpose</td><td>Test a DV certificate invalid OID in the Public Key element.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 1” chapter as DV_CERT_1j.&#x27;OC 2A 00 BE</td></tr><tr><td></td><td>&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E</td></tr><tr><td></td><td>5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;• The certificate has an invalid OID in the Public Key element.3. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.</td></tr></table>

<!-- page: 185 -->

<table><tr><td></td><td>4. Send the appropriate IS-Certificate as specified in the “Certificate Set 1” chapter as IS_CERT_1.‘0C 2A 00 BE</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid SM response.2. Checking error or &#x27;6300&#x27; within a valid SM response.3. &#x27;90 00&#x27; or checking error within a valid SM response. Note that some chip OS accept the selection of an unavailable public key and return an error only when the public key is used for the selected purpose.4. Checking error or &#x27;6300&#x27; within a valid SM response. Since the DV certificate was not verified successfully, it MUST NOT be possible to use it as the trust point for the IS-Certificate verification.</td></tr></table>

# 3.5.23 Test case EAC2_ISO7816_J_23

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J_23</td></tr><tr><td>Purpose</td><td>Test the CVCA root key selection with a wrong name (CAR) - Current date not updated</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the MSE: Set DST APDU to initiate the certificate verification to the eID Card with a wrong CAR.&#x27;0C 22 81 B6</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr></table>

<!-- page: 186 -->

<table><tr><td></td><td>&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the encrypted Name (CAR)• The Certification Authority Reference MUST be used as returned by the PACE mechanism.4. Send the appropriate DV-Certificate as specified in the “Certificate Set 1” chapter as DV_CERT_1.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;• This certificate expiration date is BEFORE the effective date of the DV-Certificate used in step 2.</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; or Checking error within a valid SM response. A chip may permit the selection of an unknown key.2. Checking error or warning processing &#x27;63 00&#x27; within a valid SM response3. &#x27;90 00&#x27; within a valid SM response4. &#x27;90 00&#x27; within a valid SM response</td></tr></table>

# 3.5.24 Test case EAC2_ISO7816_J_24

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J_24</td></tr><tr><td>Purpose</td><td>Test a DV certificate with a wrong certificate body tag - Current date not updated</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the MSE: Set DST APDU to initiate the certificate verification &#x27;0C 22 81 B6</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the encrypted CVCA key Name (CAR)• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 12” chapter as DV_CERT_12b.&#x27;0C 2A 00 BE</td></tr><tr><td></td><td>&lt;Checksum&gt;</td></tr><tr><td></td><td>• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4F</td></tr><tr><td></td><td>5F 37</td></tr><tr><td></td><td>• The tag of the certificate body is wrong.</td></tr><tr><td></td><td>• This certificate has an advanced effective date. Since the DV certificate failed, the chip MUST NOT update the current date.</td></tr><tr><td></td><td>• Reset the chip after this step and restore the preconditions for this test case before the next step is performed.</td></tr></table>

<!-- page: 187 -->

<table><tr><td></td><td>3. Send the MSE: Set DST APDU to initiate the certificate verification to the eID Card with the CAR of the CVCA.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the encrypted CVCA key Name (CAR)• The Certification Authority Reference MUST be used as returned by the PACE mechanism.4. Send the appropriate DV-Certificate as specified in the “Certificate Set 1” chapter as DV_CERT_1.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;• This certificate expiration date is BEFORE the effective date of the DV-Certificate used in step 2.</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid SM response2. Checking error or warning processing &#x27;63 00&#x27; within a valid SM response3. &#x27;90 00&#x27; within a valid SM response4. &#x27;90 00&#x27; within a valid SM response</td></tr></table>

# 3.5.25 Test case EAC2_ISO7816_J_25

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J_25</td></tr><tr><td>Purpose</td><td>Test a DV certificate with a wrong certificate signature tag - Current date not updated</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the MSE: Set DST APDU to initiate the certificate verification‘0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00’• &lt;Cryptogram&gt; contains the encrypted CVCA key Name (CAR).• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 12” chapter as DV_CERT_12c.‘0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;’• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 38 &lt;L5F38&gt; &lt;certificate signature&gt;• The tag of the certificate signature is wrong.• This certificate has an advanced effective date. Since the DV</td></tr></table>

<!-- page: 188 -->

<table><tr><td></td><td>certificate failed, the chip MUST NOT update the current date.Reset the chip after this step and restore the preconditions for this test case before the next step is performed.Send the MSE: Set DST APDU to initiate the certificate verification to the eID Card with the CAR of the CVCA.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;</td></tr><tr><td></td><td>&lt;Cryptogram&gt; contains the encrypted CVCA key Name (CAR)The Certification Authority Reference MUST be used as returned by the PACE mechanism.Send the appropriate DV-Certificate as specified in the “Certificate Set 1” chapter as DV_CERT_1.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;</td></tr><tr><td></td><td>&lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;This certificate expiration date is BEFORE the effective date of the DV-Certificate used in step 2.</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid SM response2. Checking error or warning processing &#x27;63 00&#x27; within a valid SM response3. &#x27;90 00&#x27; within a valid SM response4. &#x27;90 00&#x27; within a valid SM response</td></tr></table>

# 3.5.26 Test case EAC2_ISO7816_J_26

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J_26</td></tr><tr><td>Purpose</td><td>Test a DV certificate with a wrong certificate body length - Current date not updated</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the MSE: Set DST APDU to initiate the certificate verification &#x27;0C 22 81 B6</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the encrypted CVCA key Name (CAR).&#x27;• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 12” chapter as DV_CERT_12d.&#x27;0C 2A 00 BE</td></tr><tr><td></td><td>&lt;Checksum&gt;</td></tr><tr><td></td><td>• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E</td></tr></table>

<!-- page: 189 -->

<table><tr><td></td><td>5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;The length of the certificate body is inconsistent.This certificate has an advanced effective date. Since the DV certificate failed, the chip MUST NOT update the current date.Reset the chip after this step and restore the preconditions for this test case before the next step is performed.Send the MSE: Set DST APDU to initiate the certificate verification to the eID Card with the CAR of the CVCA.&#x27;OC 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the encrypted CVCA key Name (CAR)The Certification Authority Reference MUST be used as returned by the PACE mechanism.Send the appropriate DV-Certificate as specified in the “Certificate Set 1” chapter as DV_CERT_1.&#x27;OC 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;• This certificate expiration date is BEFORE the effective date of the DV-Certificate used in step 2.</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid SM response2. Checking error or warning processing &#x27;63 00&#x27; within a valid SM response3. &#x27;90 00&#x27; within a valid SM response4. &#x27;90 00&#x27; within a valid SM response</td></tr></table>

# 3.5.27 Test case EAC2_ISO7816_J_27

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J_27</td></tr><tr><td>Purpose</td><td>Test a DV certificate with a wrong certificate signature length - Current date not updated</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the MSE: Set DST APDU to initiate the certificate verification.&#x27;0C 22 81 B6</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the encrypted CVCA key Name (CAR).• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 12” chapter as DV_CERT_12e.&#x27;0C 2A 00 BE</td></tr></table>

<!-- page: 190 -->

<table><tr><td></td><td>&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; - 1 &lt;certificate signature&gt;• The length of the certificate signature is inconsistent.• This certificate has an advanced effective date. Since the DV certificate failed, the chip MUST NOT update the current date.• Reset the chip after this step and restore the preconditions for this test case before the next step is performed.3. Send the MSE: Set DST APDU to initiate the certificate verification to the eID Card with the CAR of the CVCA.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the encrypted CVCA key Name (CAR)• The Certification Authority Reference MUST be used as returned by the PACE mechanism.4. Send the appropriate DV-Certificate as specified in the “Certificate Set 1” chapter as DV_CERT_1.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;• This certificate expiration date is BEFORE the effective date of the DV-Certificate used in step 2.</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid SM response2. Checking error or warning processing &#x27;63 00&#x27; within a valid SM response3. &#x27;90 00&#x27; within a valid SM response4. &#x27;90 00&#x27; within a valid SM response</td></tr></table>

# 3.5.28 Test case EAC2_ISO7816_J_28

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J 28</td></tr><tr><td>Purpose</td><td>Test a DV certificate with a wrong certificate signature (Last byte increased by 1) - Current date not updated</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the MSE: Set DST APDU to initiate the certificate verification &#x27;0C 22 81 B6</td></tr></table>

<!-- page: 191 -->

<table><tr><td></td><td>2. Send the appropriate DV-Certificate as specified in the “Certificate Set 12” chapter as DV_CERT_12f.&#x27;0C 2A 00 BE</td></tr><tr><td></td><td>&lt;Checksum&gt;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&lt;Cryptogram&gt; contains the following encrypted data objects7F 4E</td></tr><tr><td></td><td>5F 37</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&lt;Cryptogram&gt; contains the encrypted data objects7F 4E</td></tr><tr><td></td><td>5F 37</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&lt;Cryptogram&gt; contains the encrypted data objects7F 4E</td></tr><tr><td></td><td>5F 37</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&lt;Cryptogram&gt; contains the encrypted data objects7F 4E</td></tr><tr><td></td><td>5F 37</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&lt;Cryptogram&gt; contains the encrypted data objects7F 4E</td></tr><tr><td></td><td>5F 37</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&lt;Cryptogram&gt; contains the encrypted data objects7F 4E</td></tr><tr><td></td><td>5F 37</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&lt;Cryptogram&gt; contains the encrypted data objects7F 4E</td></tr><tr><td></td><td>5F 37</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&lt;Cryptogram&gt; contains the encrypted data objects7F 4E</td></tr><tr><td></td><td>5F 37</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&lt;Cryptogram&gt; contains the encrypted data objects7F 4E</td></tr><tr><td></td><td>5F 37</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&lt;Cryptogram&gt; contains the encrypted data objects7F 4E</td></tr><tr><td></td><td>5F 37</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&lt;Cryptogram&gt; contains the encrypted data objects7F 4E</td></tr><tr><td></td><td>5F 37</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&lt;Cryptogram&gt; contains the encrypted data objects7F 4E</td></tr><tr><td></td><td>5F 37</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&lt;Cryptogram&gt; contains the encrypted data objects7F 4E</td></tr><tr><td></td><td>5F 37</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&lt;Cryptogram&gt; contains the encrypted data objects7F 4E</td></tr><tr><td></td><td>5F 37</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&lt;Cryptogram&gt; contains the encrypted data objects7F 4E</td></tr><tr><td></td><td>5F 37</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&lt;Cryptogram&gt; contains the encrypted data objects7F 4E</td></tr><tr><td></td><td>5F 37</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&lt;Cryptogram&gt; contains the encrypted data objects7F 4E</td></tr><tr><td></td><td>5F 37</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr><tr><td></td><td>• Cryptogram&gt; contains the encrypted data objects7F 4E</td></tr><tr><td></td><td>5F 37</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr><tr><td></td><td>• Cryptogram&gt; contains the encrypted data objects7F 4E</td></tr><tr><td></td><td>5F 37</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr><tr><td></td><td></td></tr><tr><td></td><td></td></tr><tr><td></td><td></td></tr><tr><td></td><td></td></tr><tr><td></td><td></td></tr><tr><td>7F 4E</td></tr><tr><td></td><td>5F 37</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr><tr><td></td><td></td></tr><tr><td></td><td></td></tr><tr><td></td><td></td></tr><tr><td colspan="2">Expected results</td></tr><tr><td colspan="2">1. &#x27;90 00&#x27; within a valid SM response</td></tr><tr><td colspan="2">2. Checking error or warning processing &#x27;63 00&#x27; within a valid SM response</td></tr><tr><td colspan="2">3. &#x27;90 00&#x27; within a valid SM response</td></tr><tr><td colspan="2">4. &#x27;90 00&#x27; within a valid SM response</td></tr></table>

# 3.5.29 Test case EAC2_ISO7816_J_29

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J 29</td></tr><tr><td>Purpose</td><td>Test a DV certificate with a wrong certificate signature (Dropping last byte of the signature) - Current date not updated</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the MSE: Set DST APDU to initiate the certificate verification.&#x27;OC 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08</td></tr></table>

<!-- page: 192 -->

<Checksum> 00'
- <Cryptogram> contains the encrypted CVCA key Name (CAR).
- The Certification Authority Reference MUST be used as returned by the PACE mechanism.

```xml
2. Send the appropriate DV-Certificate as specified in the “Certificate Set 12” chapter as DV_CERT_12g
'0C 2A 00 BE <Lc> 87 <L87> 01 <Cryptogram> 8E 08
```

```xml
<Checksum> <Le>'
- <Cryptogram> contains the following encrypted data objects
7F 4E <L7F4E> <certificate body>
5F 37 <L5F37> <certificate signature>
```

- The certificate signature is wrong. It is obtained by dropping the last byte of the certificate signature (the length of the DO remains consistent)

- This certificate has an advanced effective date. Since the DV certificate failed, the chip MUST NOT update the current date.

- Reset the chip after this step and restore the preconditions for this test case before the next step is performed.

```xml
3. Send the MSE: Set DST APDU to initiate the certificate verification to the eID Card with the CAR of the CVCA.
'0C 22 81 B6 <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08 <Checksum> 00'
```

- <Cryptogram> contains the encrypted CVCA key Name (CAR)

- The Certification Authority Reference MUST be used as returned by the PACE mechanism.

```xml
4. Send the appropriate DV-Certificate as specified in the “Certificate Set 1” chapter as DV_CERT_1.
'0C 2A 00 BE <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08 <Checksum> <Le>'
```

```xml
- <Cryptogram> contains the following encrypted data objects
7F 4E <L$_{7F4E}$> <certificate body>
5F 37 <L$_{5F37}$> <certificate signature>
```

- This certificate expiration date is BEFORE the effective date of the DV-Certificate used in step 2.

Expected results

1. '90 00' within a valid SM response

2. Checking error or warning processing '63 00' within a valid SM response

3. '90 00' within a valid SM response

4. '90 00' within a valid SM response

3.5.30 Test case EAC2_ISO7816_J_30

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J_30</td></tr><tr><td>Purpose</td><td>Test a DV certificate with a wrong certificate signature (Signature greater than the modulus) - Current date not updated</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr></table>

<!-- page: 193 -->

<table><tr><td>Profile</td><td>PACE, TA2, RSA</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the MSE: Set DST APDU to initiate the certificate verification.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the encrypted CVCA key Name (CAR).• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 12” chapter as DV_CERT_12o&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;• The certificate signature is wrong. It is obtained by setting the signature to a value greater than the modulus. The length of the signature MUST match the length of the modulus.This certificate has an advanced effective date. Since the DV certificate failed, the chip MUST NOT update the current date.• Reset the chip after this step and restore the preconditions for this test case before the next step is performed.3. Send the MSE: Set DST APDU to initiate the certificate verification to the eID Card with the CAR of the CVCA.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the encrypted CVCA key Name (CAR)• The Certification Authority Reference MUST be used as returned by the PACE mechanism.4. Send the appropriate DV-Certificate as specified in the “Certificate Set 1” chapter as DV_CERT_1.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;• This certificate expiration date is BEFORE the effective date of the DV-Certificate used in step 2.</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid SM response2. Checking error or warning processing &#x27;63 00&#x27; within a valid SM response3. &#x27;90 00&#x27; within a valid SM response4. &#x27;90 00&#x27; within a valid SM response</td></tr></table>

<!-- page: 194 -->

3.5.31 Test case EAC2_ISO7816_J_31

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J_31</td></tr><tr><td>Purpose</td><td>Test a DV certificate with a wrong certificate signature (r = 0) - Current date not updated</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2, ECDSA</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the MSE: Set DST APDU to initiate the certificate verification.&#x27;OC 22 81 B6</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the encrypted CVCA key Name (CAR).• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 12” chapter as DV_CERT_12p&#x27;OC 2A 00 BE</td></tr><tr><td></td><td>&lt;Checksum&gt;</td></tr><tr><td></td><td>• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E</td></tr><tr><td></td><td>5F 37</td></tr><tr><td></td><td>• The certificate signature is wrong. It is obtained by filling the ‘r’ part of the signature with ‘00’. The length of ‘r’ still matches the size of the prime.• This certificate has an advanced effective date. Since the DV certificate failed, the chip MUST NOT update the current date.• Reset the chip after this step and restore the preconditions for this test case before the next step is performed.</td></tr><tr><td></td><td>3. Send the MSE: Set DST APDU to initiate the certificate verification to the eID Card with the CAR of the CVCA.&#x27;OC 22 81 B6</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&lt;Cryptogram&gt; contains the encrypted CVCA key Name (CAR)</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&quot;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&lt;Cryptogram&gt; contains the encrypted CVCA key Name (CAR)</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&quot;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&lt;Cryptogram&gt; contains the encrypted CVCA key Name (CAR)</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&quot;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&lt;Cryptogram&gt; contains the encrypted CVCA key Name (CAR)</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&quot;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&lt;Cryptogram&gt; contains the encrypted CVCA key Name (CAR)</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&quot;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&lt;Cryptogram&gt; contains the encrypted CVCA key Name (CAR)</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&quot;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&lt;Cryptogram&gt; contains the encrypted CVCA key Name (CAR)</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&quot;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&lt;Cryptogram&gt; contains the encrypted CVCA key Name (CAR)</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&quot;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr><tr><td></td><td>&lt;Cryptogram&gt; contains the encrypted CVCA key Name (CAR)</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&quot;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&lt;Cryptogram&gt; contains the encrypted CVCA key Name (CAR)</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td rowspan="2">&lt;Cryptogram&gt; contains the encrypted CVCA key Name (CAR)</td></tr><tr><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&quot;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&lt;Cryptogram&gt; contains the encrypted CVCA key Name (CAR)</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&quot;</td></tr><tr><td></td><td rowspan="2">&lt;Cryptogram&gt; contains the encrypted CVCA key Name (CAR)</td></tr><tr><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&quot;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&quot;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td rowspan="2">&lt;Cryptogram&gt; contains the encrypted CVCA key Name (CAR)</td></tr><tr><td></td></tr><tr><td rowspan="2"></td><td>•</td></tr><tr><td>&quot;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&quot;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&quot;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&quot;</td><td rowspan="2">&lt;Cryptogram&gt; contains the encrypted CVCA key Name (CAR)</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&quot;</td></tr><tr><td></td><td>&quot;</td></tr><tr><td></td><td>&quot;</td></tr><tr><td></td><td>&quot;</td></tr><tr><td></td><td>&quot;</td></tr></table>

<!-- page: 195 -->

<table><tr><td></td><td>2. Checking error or warning processing &#x27;63 00&#x27; within a valid SM response3. &#x27;90 00&#x27; within a valid SM response4. &#x27;90 00&#x27; within a valid SM response</td></tr></table>

# 3.5.32 Test case EAC2_ISO7816_J_32

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J_32</td></tr><tr><td>Purpose</td><td>Test a DV certificate with a wrong certificate signature (s = 0) - Current date not updated</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2, ECDSA</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the MSE: Set DST APDU to initiate the certificate verification.&#x27;0C 22 81 B6</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the encrypted CVCA key Name (CAR).• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 12” chapter as DV_CERT_12q&#x27;0C 2A 00 BE</td></tr><tr><td></td><td>&lt;Checksum&gt;</td></tr><tr><td></td><td>• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E</td></tr><tr><td></td><td>5F 37</td></tr><tr><td></td><td>• The certificate signature is wrong. It is obtained by filling the ‘s’ part of the signature with ‘00’. The length of ‘s’ still matches the size of the prime.</td></tr><tr><td></td><td>• This certificate has an advanced effective date. Since the DV certificate failed, the chip MUST NOT update the current date.</td></tr><tr><td></td><td>• Reset the chip after this step and restore the preconditions for this test case before the next step is performed.</td></tr><tr><td></td><td>3. Send the MSE: Set DST APDU to initiate the certificate verification to the eID Card with the CAR of the CVCA.</td></tr><tr><td></td><td>‘0C 22 81 B6</td></tr><tr><td></td><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr></table>

<!-- page: 196 -->

<table><tr><td></td><td>7F 4E &lt;L7F4E&gt;</td></tr><tr><td></td><td>5F 37 &lt;L5F37&gt;</td></tr><tr><td></td><td>This certificate expiration date is BEFORE the effective date of the DV-Certificate used in step 2.</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid SM response2. Checking error or warning processing &#x27;63 00&#x27; within a valid SM response3. &#x27;90 00&#x27; within a valid SM response4. &#x27;90 00&#x27; within a valid SM response</td></tr></table>

# 3.5.33 Test case EAC2_ISO7816_J_33

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J_33</td></tr><tr><td>Purpose</td><td>Test a DV certificate without selecting any root key - Current date not updated</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the appropriate DV-Certificate as specified in the “Certificate Set 12” chapter as DV_CERT_12a.‘0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;’• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;• As no current key is selected, the certificate verification SHOULD fail.• This certificate has an advanced effective date. Since the DV certificate failed, the chip MUST NOT update the current date.• Reset the chip after this step and restore the preconditions for this test case before the next step is performed.2. Send the MSE: Set DST APDU to initiate the certificate verification to the eID Card with the CAR of the CVCA.‘0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; 00’• &lt;Cryptogram&gt; contains the encrypted CVCA key Name (CAR)• The Certification Authority Reference MUST be used as returned by the PACE mechanism.3. Send the appropriate DV-Certificate as specified in the “Certificate Set 1” chapter as DV_CERT_1.‘0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; &lt;Le&gt;’• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;• This certificate expiration date is BEFORE the effective date of the DV-Certificate used in step 2.</td></tr></table>

<!-- page: 197 -->

<table><tr><td>Expected results</td><td>1. Checking error or warning processing &#x27;63 00&#x27; within a valid SM response2. &#x27;90 00&#x27; within a valid SM response3. &#x27;90 00&#x27; within a valid SM response</td></tr></table>

# 3.5.34 Test case EAC2_ISO7816_J_34

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J_34</td></tr><tr><td>Purpose</td><td>Test a DV certificate while the Public Key DO has a wrong OID field - Current date not updated</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the MSE: Set DST APDU to initiate the certificate verification.&#x27;0C 22 81 B6</td></tr><tr><td></td><td>•0C 22 81 B6</td></tr><tr><td></td><td>•0C 22 81 B6</td></tr><tr><td></td><td>•0C 22</td></tr></table>

<!-- page: 198 -->

<table><tr><td></td><td>5F 37 &lt;\( L_{5F37} \)&gt; &lt;certificate signature&gt;This certificate expiration date is BEFORE the effective date of the DV-Certificate used in step 2.</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid SM responseChecking error or warning processing &#x27;63 00&#x27; within a valid SM response&#x27;90 00&#x27; within a valid SM response&#x27;90 00&#x27; within a valid SM response</td></tr></table>

# 3.5.35 Test case EAC2_ISO7816_J_35

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J_35</td></tr><tr><td>Purpose</td><td>Test a DV certificate while the Public Key DO has no OID field - Current date not updated</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the MSE: Set DST APDU to initiate the certificate verification.&#x27;OC 22 81 B6</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td rowspan="2">Send the appropriate DV-Certificate as specified in the “Certificate Set 12” chapter as DV_CERT_12h.&#x27;OC 2A 00 BE</td></tr><tr><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr></table>

<!-- page: 199 -->

<table><tr><td></td><td>&#x27;0C 2A 00 BE</td></tr></table>

# 3.5.36 Test case EAC2_ISO7816_J_36

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J_36</td></tr><tr><td>Purpose</td><td>Test a DV certificate while the Public Key DO has no Public point field - Current date not updated</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2, ECDSA</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the MSE: Set DST APDU to initiate the certificate verification.‘0C 22 81 B6</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr></table>

<!-- page: 200 -->

<table><tr><td></td><td>The Certification Authority Reference MUST be used as returned by the PACE mechanism.Send the appropriate DV-Certificate as specified in the “Certificate Set 1” chapter as DV_CERT_1.&#x27;0C 2A 00 BE</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid SM response2. Checking error or warning processing &#x27;63 00&#x27; within a valid SM response3. &#x27;90 00&#x27; within a valid SM response4. &#x27;90 00&#x27; within a valid SM response</td></tr></table>

# 3.5.37 Test case EAC2_ISO7816_J_37

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J_37</td></tr><tr><td>Purpose</td><td>Test a DV certificate while the Public Key DO has no Modulus field - Current date not updated</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2, RSA</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the MSE: Set DST APDU to initiate the certificate verification.‘0C 22 81 B6</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the encrypted CVCA key Name (CAR).• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 12” chapter as DV_CERT_12k‘0C 2A 00 BE</td></tr><tr><td></td><td>&lt;Checksum&gt;</td></tr><tr><td></td><td>• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E</td></tr><tr><td></td><td>5F 37</td></tr><tr><td></td><td>• The Public Key DO in the certificate body does not contain any RSA Modulus field.• This certificate has an advanced effective date. Since the DV certificate failed, the chip MUST NOT update the current date.• Reset the chip after this step and restore the preconditions for this test case before the next step is performed.</td></tr><tr><td></td><td>3. Send the MSE: Set DST APDU to initiate the certificate verification to the</td></tr></table>

<!-- page: 201 -->

<table><tr><td></td><td>eID Card with the CAR of the CVCA.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the encrypted CVCA key Name (CAR)• The Certification Authority Reference MUST be used as returned by the PACE mechanism.4. Send the appropriate DV-Certificate as specified in the “Certificate Set 1” chapter as DV_CERT_1.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;• This certificate expiration date is BEFORE the effective date of the DV-Certificate used in step 2.</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid SM response2. Checking error or warning processing &#x27;63 00&#x27; within a valid SM response3. &#x27;90 00&#x27; within a valid SM response4. &#x27;90 00&#x27; within a valid SM response</td></tr></table>

# 3.5.38 Test case EAC2_ISO7816_J_38

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J_38</td></tr><tr><td>Purpose</td><td>Test a DV certificate while the Public Key DO has no public exponent field - Current date not updated</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2, RSA</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the MSE: Set DST APDU to initiate the certificate verification.‘0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00’• &lt;Cryptogram&gt; contains the encrypted CVCA key Name (CAR).• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 12” chapter as DV_CERT_121‘0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;’• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;• The Public Key DO in the certificate body does not contain any RSA public exponent field.• This certificate has an advanced effective date. Since the DV</td></tr></table>

<!-- page: 202 -->

<table><tr><td></td><td>certificate failed, the chip MUST NOT update the current date.Reset the chip after this step and restore the preconditions for this test case before the next step is performed.Send the MSE: Set DST APDU to initiate the certificate verification to the eID Card with the CAR of the CVCA.&#x27;0C 22 81 B6</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td><td>&lt;Cryptogram&gt; contains the encrypted CVCA key Name (CAR)</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&quot;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&quot;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&quot;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&quot;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&quot;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&quot;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&quot;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&quot;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&quot;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&quot;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&quot;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&quot;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td rowspan="2">1. Send the MSE: Set DST APDU to initiate the certificate verification. &#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the encrypted CVCA key Name (CAR).• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the &quot;Certificate Set 12&quot; chapter as DV_CERT_12m&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;</td></tr></table>

<!-- page: 203 -->

<table><tr><td></td><td>5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;The Public Key DO in the certificate body contains an unknown DO (tag ‘77’).This certificate has an advanced effective date. Since the DV certificate failed, the chip MUST NOT update the current date.Reset the chip after this step and restore the preconditions for this test case before the next step is performed.Send the MSE: Set DST APDU to initiate the certificate verification to the eID Card with the CAR of the CVCA.‘0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; 00’&lt;Cryptogram&gt; contains the encrypted CVCA key Name (CAR)The Certification Authority Reference MUST be used as returned by the PACE mechanism.Send the appropriate DV-Certificate as specified in the “Certificate Set 1” chapter as DV_CERT_1.‘0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; &lt;Le&gt;’&lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;This certificate expiration date is BEFORE the effective date of the DV-Certificate used in step 2.</td></tr><tr><td>Expected results</td><td>1. ’90 00’ within a valid SM response2. Checking error or warning processing ’63 00’ within a valid SM response3. ’90 00’ within a valid SM response4. ’90 00’ within a valid SM response</td></tr></table>

3.5.40 Test case EAC2_ISO7816_J_40

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J_40</td></tr><tr><td>Purpose</td><td>Test the transition CVCA ⇔ IS key</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.3. All response data MUST be SM protected.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.‘0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00’• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be used as returned by the PACE mechanism.</td></tr></table>

<!-- page: 204 -->

<table><tr><td></td><td>2. Send the appropriate IS-Certificate as specified in the “Certificate Set 10” chapter as IS_CERT_10.‘0C 2A 00 BE</td></tr><tr><td></td><td>&lt;Checksum&gt;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>7F 4E</td></tr><tr><td></td><td>5F 37</td></tr><tr><td>Expected results</td><td>1. ‘90 00’ within a valid SM response2. Checking error or status bytes ’63 00’ within a valid SM response</td></tr></table>

# 3.5.41 Test case EAC2_ISO7816_J_41

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J 41</td></tr><tr><td>Purpose</td><td>Test the transition CVCA ⇒ domestic DV ⇒ CVCA</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.3. All response data MUST be SM protected.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.‘0C 22 81 B6</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr></table>

<!-- page: 205 -->

<table><tr><td></td><td>•</td><td></td></tr><tr><td>Expected results</td><td>1.</td><td>‘90 00’ within a valid SM response2.</td></tr><tr><td></td><td>3.</td><td>‘90 00’ within a valid SM response4.</td></tr></table>

# 3.5.42 Test case EAC2_ISO7816_J_42

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J_42</td></tr><tr><td>Purpose</td><td>Test the transition CVCA ⇔ foreign DV ⇔ CVCA</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.3. All response data MUST be SM protected.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.‘0C 22 81 B6</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td rowspan="2">Send the appropriate DV-Certificate as specified in the “Certificate Set 10” chapter as DV_CERT_10b.‘0C 2A 00 BE</td></tr><tr><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr></table>

<!-- page: 206 -->

<table><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid SM response2. &#x27;90 00&#x27; within a valid SM response3. &#x27;90 00&#x27; within a valid SM response4. Checking error or status bytes &#x27;63 00&#x27; within a valid SM response.</td></tr></table>

3.5.43 Test case EAC2_ISO7816_J_43

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J_43</td></tr><tr><td>Purpose</td><td>Test the transition CVCA ⇒ domestic DV ⇒ domestic DV</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.3. All response data MUST be SM protected.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 10” chapter as DV_CERT_10a.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;3. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.4. Send the appropriate DV-Certificate as specified in the “Certificate Set 10” chapter as DV_CERT_10c.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;LfF4E&gt; &lt;certificate body&gt;5F 37 &lt;LfF37&gt; &lt;certificate signature&gt;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid SM response2. &#x27;90 00&#x27; within a valid SM response3. &#x27;90 00&#x27; within a valid SM response</td></tr></table>

<!-- page: 207 -->

<table><tr><td></td><td>4. Checking error or status bytes &#x27;63 00&#x27; within a valid SM response.</td></tr></table>

3.5.44 Test case EAC2_ISO7816_J_44

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J_44</td></tr><tr><td>Purpose</td><td>Test the transition CVCA ⇒ domestic DV ⇒ foreign DV</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>The PACE mechanism MUST have been performed.All APDUs are sent as valid SecureMessaging APDUs.All response data MUST be SM protected.</td></tr><tr><td>Test scenario</td><td>Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be used as returned by the PACE mechanism.Send the appropriate DV-Certificate as specified in the “Certificate Set 10” chapter as DV_CERT_10a.&#x27;OC 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;3. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.4. Send the appropriate DV-Certificate as specified in the “Certificate Set 10” chapter as DV_CERT_10d.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid SM response2. &#x27;90 00&#x27; within a valid SM response3. &#x27;90 00&#x27; within a valid SM response4. Checking error or status bytes &#x27;63 00&#x27; within a valid SM response.</td></tr></table>

<!-- page: 208 -->

# 3.5.45 Test case EAC2_ISO7816_J_45

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J_45</td></tr><tr><td>Purpose</td><td>Test the transition CVCA ⇒ foreign DV ⇒ domestic DV</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.3. All response data MUST be SM protected.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.‘0C 22 81 B6</td></tr><tr><td>Expected results</td><td>1. ‘90 00’ within a valid SM response.2. ‘90 00’ within a valid SM response.3. ‘90 00’ within a valid SM response.4. Checking error or status bytes ’63 00’ within a valid SM response.</td></tr></table>

# 3.5.46 Test case EAC2_ISO7816_J_46

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J_46</td></tr></table>

<!-- page: 209 -->

<table><tr><td>Purpose</td><td>Test the transition CVCA ⇔ foreign DV ⇔ foreign DV</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.3. All response data MUST be SM protected.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 10” chapter as DV_CERT_10b.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;Certificate body&gt;5F 37 &lt;L5F37&gt; &lt;Certificate signature&gt;3. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.4. Send the appropriate DV-Certificate as specified in the “Certificate Set 10” chapter as DV_CERT_10d.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;LfF4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid SM response.2. &#x27;90 00&#x27; within a valid SM response.3. &#x27;90 00&#x27; within a valid SM response.4. Checking error or status bytes &#x27;63 00&#x27; within a valid SM response.</td></tr></table>

# 3.5.47 Test case EAC2_ISO7816_J_47

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J_47</td></tr><tr><td>Purpose</td><td>Test the transition CVCA ⇔ DV ⇔ IS ⇒ foreign DV</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr></table>

<!-- page: 210 -->

<table><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.3. All response data MUST be SM protected.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 11” chapter as DV_CERT_11a.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;3. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.4. Send the appropriate IS-Certificate as specified in the “Certificate Set 11” chapter as IS_CERT_11a.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;5. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certificate Holder Reference stored inside the IS-Certificate sent in step 4 has to be used.6. Send the appropriate DV-Certificate as specified in the “Certificate Set 11” chapter as DV_CERT_11b.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid SM response</td></tr></table>

<!-- page: 211 -->

<table><tr><td></td><td>2. &#x27;90 00&#x27; within a valid SM response3. &#x27;90 00&#x27; within a valid SM response4. &#x27;90 00&#x27; within a valid SM response5. &#x27;90 00&#x27; or checking error within a valid SM response. Note that some chip OS accept the selection of an unavailable public key and return an error only when the public key is used for the selected purpose.6. Checking error or &#x27;63 00&#x27; within a valid SM response.</td></tr></table>

# 3.5.48 Test case EAC2_ISO7816_J_48

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J_48</td></tr><tr><td>Purpose</td><td>Test the transition CVCA ⇔ DV ⇔ IS ⇔ domestic DV</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.3. All response data MUST be SM protected.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 11” chapter as DV_CERT_11a.&#x27;OC 2A 00 BE</td></tr><tr><td></td><td>&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;3. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6 &lt;LC&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.4. Send the appropriate IS-Certificate as specified in the “Certificate Set 11” chapter as IS_CERT_11a.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;</td></tr></table>

<!-- page: 212 -->

<table><tr><td></td><td>5. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6</td></tr><tr><td></td><td>5. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6</td><td>5. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6</td></tr><tr><td colspan="3">5. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6</td></tr><tr><td colspan='3">5. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid SM response2. &#x27;90 00&#x27; within a valid SM response3. &#x27;90 00&#x27; within a valid SM response4. &#x27;90 00&#x27; within a valid SM response5. &#x27;90 00&#x27; or checking error within a valid SM response. Note that some chip OS accept the selection of an unavailable public key and return an error only when the public key is used for the selected purpose.6. Checking error or &#x27;63 00&#x27; within a valid SM response.</td></tr></table>

# 3.5.49 Test case EAC2_ISO7816_J_49

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J_49</td></tr><tr><td>Purpose</td><td>Test the transition CVCA ⇔ DV ⇔ IS ⇔ IS</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.3. All response data MUST be SM protected.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 11” chapter as DV_CERT_11a.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;</td></tr></table>

<!-- page: 213 -->

<table><tr><td></td><td>5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;3. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certificate Holder Reference stored inside the DV-Certificate sentin step 2 has to be used.4. Send the appropriate IS-Certificate as specified in the “Certificate Set 11”chapter as IS_CERT_11a.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;5. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certificate Holder Reference stored inside the IS-Certificate sent in step 4 has to be used.6. Send the appropriate IS-Certificate as specified in the “Certificate Set 11” chapter as IS_CERT_11b.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid SM response2. &#x27;90 00&#x27; within a valid SM response3. &#x27;90 00&#x27; within a valid SM response4. &#x27;90 00&#x27; within a valid SM response5. &#x27;90 00&#x27; or checking error within a valid SM response. Note that some chip OS accept the selection of an unavailable public key and return an error only when the public key is used for the selected purpose.6. Checking error or &#x27;63 00&#x27; within a valid SM response.</td></tr></table>

# 3.5.50 Test case EAC2_ISO7816_J_50

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J_50</td></tr><tr><td>Purpose</td><td>Test the transition CVCA ⇔ DV ⇔ IS ⇔ CVCA</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.</td></tr></table>

<!-- page: 214 -->

<table><tr><td></td><td>2. All APDUs are sent as valid SecureMessaging APDUs.3. All response data MUST be SM protected.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 11” chapter as DV_CERT_11a.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;3. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.4. Send the appropriate IS-Certificate as specified in the “Certificate Set 11” chapter as IS_CERT_11a.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;LfF4E&gt; &lt;certificate body&gt;5F 37 &lt;LfF37&gt; &lt;certificate signature&gt;5. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certificate Holder Reference stored inside the IS-Certificate sent in step 4 has to be used.6. Send the appropriate CVCA-Certificate as specified in the “Certificate Set 11” chapter as LINK_CERT_11a.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid SM response2. &#x27;90 00&#x27; within a valid SM response</td></tr></table>

<!-- page: 215 -->

<table><tr><td></td><td>3. &#x27;90 00&#x27; within a valid SM response4. &#x27;90 00&#x27; within a valid SM response5. &#x27;90 00&#x27; or checking error within a valid SM response. Note that some chip OS accept the selection of an unavailable public key and return an error only when the public key is used for the selected purpose.6. Checking error or &#x27;63 00&#x27; within a valid SM response.</td></tr></table>

# 3.5.51 Test case EAC2_ISO7816_J_51

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J_51</td></tr><tr><td>Purpose</td><td>Test a DV certificate with a wrong Public Key (shorter key length).</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism must have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr></table>

<!-- page: 216 -->

<table><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid SM response2. Checking error or &#x27;63 00&#x27; within a valid SM response.3. &#x27;90 00&#x27; or checking error within a valid SM response. Note that some chip OS accept the selection of an unavailable public key and return an error only when the public key is used for the selected purpose.4. Checking error or &#x27;63 00&#x27; within a valid SM response. Since the DV certificate was not verified successfully, it MUST NOT be possible to use it as the trust point for the IS-Certificate verification.</td></tr></table>

# 3.5.52 Test case EAC2_ISO7816_J_52

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_J_52</td></tr><tr><td>Purpose</td><td>Test a IS certificate with a wrong Public Key (shorter key length).</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism must have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference must be used as returned by the PACE mechanism.2. Send the appropriate CA-Certificate as specified in the “Certificate Set 14” chapter as DV_CERT_14aDV_CERT_14a.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;3. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certificate Holder Reference given in the previous DVCA-Certificate sent.4. Send the appropriate IS-Certificate as specified in the “Certificate Set 14” chapter as IS_CERT_14b.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;’• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;• The key length of this certificate is different to the CVCA and DV</td></tr></table>

<!-- page: 217 -->

<table><tr><td></td><td>certificates public keys.</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid SM response2. &#x27;90 00&#x27; within a valid SM response3. &#x27;90 00&#x27; within a valid SM response4. Checking error or &#x27;63 00&#x27; within a valid SM response</td></tr></table>

# 3.6 Unit EAC2_ISO7816_K Terminal Authentication

This unit tests the second part of the terminal authentication process. In this step, the terminal proves the possession of the private key which belongs to its certificate.

PACE mechanism is performed with CAN (IS and ST) or PIN (AT). Used Certificate Holder Authorization Template MUST match terminal type and authorization given by the certificate chain.

## 3.6.1 Test case EAC2_ISO7816_K_1

<table><tr><td>Test - ID</td><td>EAC2 ISO7816 K 1</td></tr><tr><td>Purpose</td><td>Positive test with a valid terminal authentication process</td></tr><tr><td>Version</td><td>EAC2 1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.‘0C 22 81 B6</td></tr><tr><td></td><td>&lt;Checksum&gt; 00’•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td rowspan="2">2. Send the appropriate DV-Certificate as specified in the “Certificate Set 1” chapter as DV_CERT_1.‘0C 2A 00 BE</td></tr><tr><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr></table>

<!-- page: 218 -->

<table><tr><td></td><td>&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;5. Send the given MSE: Set AT APDU to the eID Card.&#x27;0C 22 81 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects80 &lt;L80&gt; &lt;Cryptographic Mechanism Reference&gt;83 &lt;L83&gt; &lt;Certificate Holder Reference&gt;91 &lt;L91&gt; &lt;Compressed Ephemeral Public Key&gt;• The Certificate Holder Reference stored inside the IS-Certificate sent in step 4 has to be used.6. Send the given Get Challenge APDU to the eID Card.&#x27;0C 84 00 00 0D 97 01 08 8E 08 &lt;Checksum&gt; 00&#x27;7. Send the given external authenticate command to the eID Card.&#x27;0C 82 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the encrypted terminal generated signature created with the private key of IS_KEY_01.</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid SM response2. &#x27;90 00&#x27; within a valid SM response3. &#x27;90 00&#x27; within a valid SM response4. &#x27;90 00&#x27; within a valid SM response5. &#x27;90 00&#x27; within a valid SM response6. &#x27;&lt;Eight bytes of random data&gt; 90 00&#x27; within a valid SM response7. &#x27;90 00&#x27; within a valid SM response</td></tr></table>

# 3.6.2 Test case EAC2_ISO7816_K_2

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_K_2</td></tr><tr><td>Purpose</td><td>Test with an invalid certificate reference for the MSE:Set AT command</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83</td></tr><tr><td></td><td>• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 1” chapter as DV_CERT_1.</td></tr></table>

<!-- page: 219 -->

```xml
'0C 2A 00 BE <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08 <Checksum> <Le>'
```

```xml
- <Cryptogram> contains the following encrypted data objects
7F 4E <L$_{7F4E}$> <certificate body>
5F 37 <L$_{5F37}$> <certificate signature>
```

```xml
3. Send the given MSE: Set DST APDU to the eID Card.
'0C 22 81 B6 <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08
<Checksum> 00'
```

```xml
- <Cryptogram> contains the following encrypted data objects 83 <L83> <Certification Authority Reference>
```

- The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.

```xml
4. Send the appropriate IS-Certificate as specified in the “Certificate Set 1” chapter as IS_CERT_1.
'0C 2A 00 BE <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08 <Checksum> <Le>'
```

```xml
- <Cryptogram> contains the following encrypted data objects
7F 4E <L7F4E> <certificate body>
5F 37 <L5F37> <certificate signature>
```

```xml
5. Send the given MSE: Set AT APDU to the eID Card.
'0C 22 81 A4 <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08
<Checksum> 00'
```

```xml
- <Cryptogram> contains the following encrypted data objects
80 <L80> <Cryptographic Mechanism Reference>
83 <L83> <Certificate Holder Reference>
91 <L91> <Compressed Ephemeral Public Key>
```

- To generate an invalid certification holder reference, the last character of the holder reference stored inside the IS-Certificate sent in step 4 is changed.

6. Send the given Get Challenge APDU to the eID Card.

'0C 84 00 00 0D 97 01 08 8E 08 <Checksum> 00'

7. If no error occurred yet, send the given external authenticate command to the eID Card.

```xml
'0C 82 00 00 <Lc> 87 <L$_{87}> 01 <Cryptogram> 8E 08 <Checksum> <Le>'
```

- <Cryptogram> contains the encrypted terminal generated signature created with the private key of IS_KEY_01.

# Expected results

1. '90 00' within a valid SM response

2. '90 00' within a valid SM response

3. '90 00' within a valid SM response

4. '90 00' within a valid SM response

5. '90 00' or checking error within a valid SM response. Note that some chip OS accept the selection of an unavailable public key and return an error only when the public key is used for the selected purpose.

6. '<Eight bytes of random data> 90 00' within a valid SM response or Checking error

7. Checking error or '6300' within a valid SM response

<!-- page: 220 -->

# 3.6.3 Test case EAC2_ISO7816_K_3

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_K_3</td></tr><tr><td>Purpose</td><td>Test with a terminal authentication process without secure messaging</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. The APDU is step 1 - 6 are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 1” chapter as DV_CERT_1.&#x27;OC 2A 00 BE</td></tr><tr><td></td><td>&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;3. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.4. Send the appropriate IS-Certificate as specified in the “Certificate Set 1” chapter as IS_CERT_1.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;5. Send the given MSE: Set AT APDU to the eID Card.&#x27;0C 22 81 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects80 &lt;L80&gt; &lt;Cryptographic Mechanism Reference&gt;83 &lt;L83&gt; &lt;Certificate Holder Reference &gt;91 &lt;L91&gt; &lt;Compressed Ephemeral Public Key&gt;• The Certificate Holder Reference stored inside the IS-Certificate sentin step 4 has to be used.6. Send the given Get Challenge APDU to the eID Card.</td></tr></table>

<!-- page: 221 -->

<table><tr><td></td><td>‘0C 84 00 00 0D 97 01 08 8E 08 &lt;Checksum&gt; 00’7. Send the given external authenticate command to the eID Card.‘00 82 00 00 &lt;Lc&gt; &lt;Terminal generated signature&gt;’The APDU is sent in plain without SM encodingThe signature is created with the private key of IS_KEY_01.</td></tr><tr><td>Expected results</td><td>1. ‘90 00’ within a valid SM response2. ‘90 00’ within a valid SM response3. ‘90 00’ within a valid SM response4. ‘90 00’ within a valid SM response5. ‘90 00’ within a valid SM response6. ‘&lt;Eight bytes of random data&gt; 90 00’ within a valid SM response7. Checking error as a plain response (without Secure Messaging)</td></tr></table>

# 3.6.4 Test case EAC2_ISO7816_K_4

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_K_4</td></tr><tr><td>Purpose</td><td>Test that the effective access rights in a DV-Certificate are ignored, i.e. sending a terminal certificate is skipped during TA and an error is expected</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.‘0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00’• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 1” chapter as DV_CERT_1.‘0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;’• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;3. Send the given MSE: Set AT APDU to the eID Card.‘0C 22 81 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00’• &lt;Cryptogram&gt; contains the following encrypted data objects80 &lt;L80&gt; &lt;Cryptographic Mechanism Reference&gt;83 &lt;L83&gt; &lt;Certificate Holder Reference &gt;91 &lt;L91&gt; &lt;Compressed Ephemeral Public Key&gt;• The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.</td></tr></table>

<!-- page: 222 -->

<table><tr><td></td><td>4. Send the given Get Challenge APDU to the eID Card.&#x27;0C 84 00 00 0D 97 01 08 8E 08 &lt;Checksum&gt; 00&#x27;5. Send the given external authenticate command to the eID Card.&#x27;0C 82 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the encrypted terminal generated signature created with the private key of DV_KEY_01.</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid SM response2. &#x27;90 00&#x27; within a valid SM response3. &#x27;90 00&#x27; or Checking error within a valid SM response4. &#x27;&lt;Eight bytes of random data&gt; 90 00&#x27; or Checking error within a valid SM response5. Checking error or &#x27;6300&#x27; within a valid SM response</td></tr></table>

# 3.6.5 Test case EAC2_ISO7816_K_5

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_K_5</td></tr><tr><td>Purpose</td><td>Test that the effective access rights in a CVCA-Certificate are ignored, i.e. sending any certificate is skipped during TA and an error is expected</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set AT APDU to the eID Card.&#x27;0C 22 81 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects80 &lt;L80&gt; &lt;Cryptographic Mechanism Reference&gt;83 &lt;L83&gt; &lt;Certificate Holder Reference &gt;91 &lt;L91&gt; &lt;Compressed Ephemeral Public Key&gt;• The Certification Authority Reference as returned by the PACE mechanism.2. Send the given Get Challenge APDU to the eID Card.&#x27;0C 84 00 00 0D 97 01 08 8E 08 &lt;Checksum&gt; 00&#x27;3. Send the given external authenticate command to the eID Card.&#x27;0C 82 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the encrypted terminal generated signature created with the private key of CVCA KEY 00.</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; or Checking error within a valid SM response2. &#x27;&lt;Eight bytes of random data&gt; 90 00&#x27; or checking error within a valid SM response3. Checking error or &#x27;6300&#x27; within a valid SM response</td></tr></table>

<!-- page: 223 -->

# 3.6.6 Test case EAC2_ISO7816_K_6

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_K_6</td></tr><tr><td>Purpose</td><td>Test the external authenticate command with an invalid class byte</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All commands are encoded as legally structured Secure Messaging APDUs..</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6</td></tr><tr><td>2. Send the appropriate DV-Certificate as specified in the “Certificate Set 1” chapter as DV_CERT_1.&#x27;OC 2A 00 BE</td></tr><tr><td>3. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6</td></tr><tr><td>4. Send the appropriate IS-Certificate as specified in the “Certificate Set 1” chapter as IS_CERT_1.&#x27;OC 2A 00 BE</td></tr><tr><td>5. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>6. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>7. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>8. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>9. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>10. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>11. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>12. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>13. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>14. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>15. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>16. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>17. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>18. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>19. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>20. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>21. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>22. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>23. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>24. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>25. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>26. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>27. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>28. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>29. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>30. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>31. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>32. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>33. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>34. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>35. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>36. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>37. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>38. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>39. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>40. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>41. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>42. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>43. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>44. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>45. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>46. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>47. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>48. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>49. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>50. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>51. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>52. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>53. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>54. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>55. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>56. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>57. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>58. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>59. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>60. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>61. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>62. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>63. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>64. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>65. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>66. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>67. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>68. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>69. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>70. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>71. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>72. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>73. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>74. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>75. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>76. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>77. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>78. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>79. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>80. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>81. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>82. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>83. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>84. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>85. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>86. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>87. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>88. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>89. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>90. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>91. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>92. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>93. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>94. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>95. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>96. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>97. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>98. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>99. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>100. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>101. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>102. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>103. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>104. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>105. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>106. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>107. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>108. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>109. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>110. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>111. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>112. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>113. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>114. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>115. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>116. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>117. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>118. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>119. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>120. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>121. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>122. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>123. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>124. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>125. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>126. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>127. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>128. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>129. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>130. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>131. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>132. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>133. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>134. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>135. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>136. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>137. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>138. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>139. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>140. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>141. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>142. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>143. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>144. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>145. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>146. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>147. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>148. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>149. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>150. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>151. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>152. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>153. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>154. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>155. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>156. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>157. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>158. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>159. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>160. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>161. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>162. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>163. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>164. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>165. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>166. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>167. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>168. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>169. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>170. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>171. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>172. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>173. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>174. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>175. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>176. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>177. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>178. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>179. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>180. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>181. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>182. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>183. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>184. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>185. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>186. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>187. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>188. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>189. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>190. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>191. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>192. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>193. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>194. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>195. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>196. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>197. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>198. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>199. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>200. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>201. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>202. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>203. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>204. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>205. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>206. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>207. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>208. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>209. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>210. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>211. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>212. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>213. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>214. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>215. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>216. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>217. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>218. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>219. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>220. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>221. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td>222.

<!-- page: 224 -->

<table><tr><td></td><td>6. Send the given Get Challenge APDU to the eID Card.&#x27;0C 84 00 00 0D 97 01 08 8E 08 &lt;Checksum&gt; 00&#x27;7. Send the given external authenticate command to the eID Card.&#x27;8C 82 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the encrypted terminal generated signature created with the private key of IS_KEY_01.• The class byte is set to an invalid value (&#x27;8C&#x27;)8. If the error code in step 7 was returned in a Secure Messaging response, verify that the secure messaging session has not been aborted. If a plain error code was returned, this step is skipped.Send an arbitrary SM APDU to the chip.&#x27;0C B0 (80 | &lt;sfi.EF.CardAccess&gt;) 00 0D 97 01 01 8E 08 &lt;checksum&gt; 00&#x27;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid SM response2. &#x27;90 00&#x27; within a valid SM response3. &#x27;90 00&#x27; within a valid SM response4. &#x27;90 00&#x27; within a valid SM response5. &#x27;90 00&#x27; within a valid SM response6. &#x27;&lt;Eight bytes of random data&gt; 90 00&#x27; within a valid SM response7. Checking error. Note that the behavior of the chip regarding the Secure Messaging context is undefined. Therefore this error can be returned in plain or as an SM response.8. Skipped or &#x27;90 00&#x27; within a valid SM response</td></tr></table>

# 3.6.7 Test case EAC2_ISO7816_K_7

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_K_7</td></tr><tr><td>Purpose</td><td>Terminal authentication process with two Get Challenge commands (Using the first challenge)</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22_81_B6</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83</td></tr><tr><td></td><td>• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 1” chapter as DV_CERT_1.&#x27;OC 2A 00_BE</td></tr></table>

<!-- page: 225 -->

<table><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td>[7X2]</td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•[7Y2]</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td colspan="2">Expected results</td></tr><tr><td></td><td>1. &#x27;90 00&#x27; within a valid SM response2. &#x27;90 00&#x27; within a valid SM response3. &#x27;90 00&#x27; within a valid SM response4. &#x27;90 00&#x27; within a valid SM response5. &#x27;90 00&#x27; within a valid SM response6. &#x27;&lt;Eight bytes of random data&gt; 90 00&#x27; within a valid SM response7. &#x27;&lt;Eight bytes of random data&gt; 90 00&#x27; or Checking error within a valid SM response8. Checking error or &#x27;63 00&#x27; within a valid SM response</td></tr></table>

<!-- page: 226 -->

# 3.6.8 Test case EAC2_ISO7816_K_8

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_K_8</td></tr><tr><td>Purpose</td><td>Terminal authentication process with short challenge</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&lt;Cryptogram&gt; contains the following encrypted data objects83</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&quot;</td></tr><tr><td></td><td>&quot;</td></tr><tr><td></td><td>&quot;</td></tr><tr><td></td><td>&quot;</td></tr><tr><td></td><td>&quot;</td></tr></table>

<!-- page: 227 -->

<table><tr><td></td><td>&#x27;0C 84 00 00 0D 97 01 07 8E 08 &lt;Checksum&gt; 00&#x27;7. If the chip returns a short challenge (only 7 bytes) then send the given external authenticate command to the eID Card, otherwise skip this step.&#x27;0C 82 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the encrypted terminal generated signature created with the private key of IS_KEY_01.• The signature is based on the short challenge received in step 6.</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid SM response2. &#x27;90 00&#x27; within a valid SM response3. &#x27;90 00&#x27; within a valid SM response4. &#x27;90 00&#x27; within a valid SM response5. &#x27;90 00&#x27; within a valid SM response6. &#x27;&lt;Seven bytes of random data&gt; 90 00&#x27; within a valid SM response or Checking error7. Skipped, Checking error or warning processing &#x27;63 00&#x27; within a valid SM response</td></tr></table>

# 3.6.9 Test case EAC2_ISO7816_K_9

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_K_9</td></tr><tr><td>Purpose</td><td>Check the Terminal authentication – No Get Challenge Performed</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.‘0C 22 81 B6</td></tr><tr><td></td><td>&lt;Checksum&gt; 00’•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td rowspan="2">Send the appropriate DV-Certificate as specified in the “Certificate Set 1” chapter as DV_CERT_1.‘0C 2A 00 BE</td></tr><tr><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr></table>

<!-- page: 228 -->

<table><tr><td></td><td>The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.Send the appropriate IS-Certificate as specified in the “Certificate Set 1” chapter as IS_CERT_1.`0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; &lt;Le&gt;&#x27;.&lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;5. Send the given MSE: Set AT APDU to the eID Card.&#x27;0C 22 81 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;.&lt;Cryptogram&gt; contains the following encrypted data objects80 &lt;L80&gt; &lt;Cryptographic Mechanism Reference&gt;83 &lt;L83&gt; &lt;Certificate Holder Reference &gt;91 &lt;L91&gt; &lt;Compressed Ephemeral Public Key&gt;The Certificate Holder Reference stored inside the IS-Certificate sentin step 4 has to be used.Send the given external authenticate command to the eID Card.&#x27;0C 82 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;&lt;Cryptogram&gt; contains the encrypted terminal generated signaturecreated with the private key of IS_KEY_01.The wrong signature is calculated without any challenge.Perform CA2</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid SM response2. &#x27;90 00&#x27; within a valid SM response3. &#x27;90 00&#x27; within a valid SM response4. &#x27;90 00&#x27; within a valid SM response5. &#x27;90 00&#x27; within a valid SM response6. Checking error or warning processing &#x27;63 00&#x27; within a valid SM response.7. Checking error within a valid SM response during CA2</td></tr></table>

## 3.6.10 Test case EAC2_ISO7816_K_10

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_K_10</td></tr><tr><td>Purpose</td><td>Check the Terminal authentication – No authentication key selection performed</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects</td></tr></table>

<!-- page: 229 -->

<table><tr><td></td><td>83 &lt;L83&gt; &lt;Certification Authority Reference&gt;The Certification Authority Reference MUST be used as returned by the PACE mechanism.Send the appropriate DV-Certificate as specified in the “Certificate Set 1” chapter as DV_CERT_1.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; &lt;Le&gt;&#x27;.&lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;3. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27; &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.4. Send the appropriate IS-Certificate as specified in the “Certificate Set 1” chapter as IS_CERT_1.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;5. Send the given Get Challenge APDU to the eID Card.&#x27;0C 84 00 00 0D 97 01 08 8E 08 &lt;Checksum&gt; 00&#x27;6. Send the given external authenticate command to the eID Card.&#x27;0C 82 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the encrypted terminal generated signature created with the private key of IS_KEY_01.• The signature is based on the challenge received in step 5.7. Perform CA2</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid SM response2. &#x27;90 00&#x27; within a valid SM response3. &#x27;90 00&#x27; within a valid SM response4. &#x27;90 00&#x27; within a valid SM response5. &#x27;&lt;Eight bytes of random data&gt; 90 00&#x27; or checking error within an SM response6. Checking error or warning processing &#x27;63 00&#x27; within a valid SM response7. Checking error within a valid SM response during CA2</td></tr></table>

## 3.6.11 Test case EAC2_ISO7816_K_11

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_K_11</td></tr></table>

<!-- page: 230 -->

<table><tr><td>Purpose</td><td>Check the Terminal authentication – Wrong structure in the MSE: Set AT command</td></tr><tr><td>Version</td><td>EAC2 1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 1” chapter as DV_CERT_1.&#x27;OC 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;3. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.4. Send the appropriate IS-Certificate as specified in the “Certificate Set 1” chapter as IS_CERT_1.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;5. Send the given MSE: Set AT APDU to the eID Card.&#x27;0C 22 81 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects80 &lt;L80&gt; &lt;Cryptographic Mechanism Reference&gt;84 &lt;L84&gt; &lt;Certificate Holder Reference &gt;instead of tag 8391 &lt;L91&gt; &lt;Compressed Ephemeral Public Key&gt;• The Certificate Holder Reference stored inside the IS-Certificate sentin step 4 has to be used.6. Send the given Get Challenge APDU to the eID Card.&#x27;0C 84 00 00 0D 97 01 08 8E 08 &lt;Checksum&gt; 00&#x27;</td></tr></table>

<!-- page: 231 -->

<table><tr><td></td><td>7. Send the given external authenticate command to the eID Card.&#x27;OC 82 00 00</td></tr></table>

# 3.6.12 Test case EAC2_ISO7816_K_12

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_K_12</td></tr><tr><td>Purpose</td><td>Check the Terminal authentication – Reset of the access rights in case of Application reset</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 1” chapter as DV_CERT_1.&#x27;OC 2A 00 BE</td></tr><tr><td></td><td>&lt;Checksum&gt;</td></tr><tr><td></td><td>• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;3. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;</td></tr></table>

<!-- page: 232 -->

<table><tr><td></td><td>The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.Send the appropriate IS-Certificate as specified in the “Certificate Set 1” chapter as IS_CERT_1.&#x27;OC 2A 00 BE</td></tr><tr><td></td><td>&lt;https://www.example.com/&gt;</td></tr><tr><td></td><td>&lt;https://www.example.com/&gt;</td></tr><tr><td></td><td>&lt;https://www.example.com/&gt; 7F 4E</td></tr><tr><td></td><td>5. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td></td><td>&lt;https://www.example.com/&gt; 80</td></tr><tr><td></td><td>&lt;https://www.example.com/&gt; 83</td></tr><tr><td></td><td>&lt;https://www.example.com/&gt; 91</td></tr><tr><td></td><td>The Certificate Holder Reference stored inside the IS-Certificate sent in step 4 has to be used.</td></tr><tr><td></td><td>6. Send the given Get Challenge APDU to the eID Card.&#x27;OC 84 00 00 0D 97 01 08 8E 08</td></tr><tr><td></td><td>7. Send the given external authenticate command to the eID Card.&#x27;OC 82 00 00</td></tr><tr><td></td><td>&lt;https://www.example.com/&gt; 87</td></tr><tr><td></td><td>&lt;https://www.example.com/&gt; 87</td></tr><tr><td></td><td>&lt;https://www.example.com/&lt;|im_start|&gt; 01</td></tr><tr><td></td><td>&lt;https://www.example.com/&lt;|im_start|&gt; 01</td></tr><tr><td></td><td>&lt;http&gt; 01</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid SM response2. &#x27;90 00&#x27; within a valid SM response3. &#x27;90 00&#x27; within a valid SM response4. &#x27;90 00&#x27; within a valid SM response5. &#x27;90 00&#x27; within a valid SM response6. &#x27;&lt;Eight bytes of random data&gt; 90 00&#x27; within an SM response7. &#x27;90 00&#x27; within a valid SM response8. Checking error within a valid SM response during CA2</td></tr></table>

## 3.6.13 Test case EAC2_ISO7816_K_13

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_K_13</td></tr><tr><td>Purpose</td><td>This test case checks if the chip does not accept more than one execution of Terminal Authentication within the same session, same certificate set.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr></table>

<!-- page: 233 -->

<table><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. The Terminal Authentication mechanism MUST have been performed (DV_CERT_1, IS_CERT_1).3. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 1” chapter as DV_CERT_1.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;3. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.4. Send the appropriate IS-Certificate as specified in the “Certificate Set 1” chapter as IS_CERT_1.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;5. Send the given MSE: Set AT APDU to the eID Card.&#x27;0C 22 81 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects80 &lt;L80&gt; &lt;Cryptographic Mechanism Reference&gt;83 &lt;L83&gt; &lt;Certificate Holder Reference &gt;91 &lt;L91&gt; &lt;Compressed Ephemeral Public Key&gt;• The Certificate Holder Reference stored inside the IS-Certificate sent in step 4 has to be used.6. Send the given Get Challenge APDU to the eID Card.&#x27;0C 84 00 00 0D 97 01 08 8E 08 &lt;Checksum&gt; 00&#x27;7. Send the given external authenticate command to the eID Card.&#x27;0C 82 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the encrypted terminal generated signature</td></tr></table>

<!-- page: 234 -->

<table><tr><td></td><td></td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid SM response2. &#x27;90 00&#x27; within a valid SM response3. &#x27;90 00&#x27; within a valid SM response4. &#x27;90 00&#x27; within a valid SM response5. &#x27;90 00&#x27; or Checking error within a valid SM response. If this step returns Checking error the following steps don&#x27;t need to be performed.6. &#x27;&lt;Eight bytes of random data&gt; 90 00&#x27; within an SM response7. Checking error within a valid SM response</td></tr></table>

# 3.6.14 Test case EAC2_ISO7816_K_14

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_K_14</td></tr><tr><td>Purpose</td><td>This test case checks if the chip does not accept more than one execution of Terminal Authentication within the same session, different certificate sets.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. The Terminal Authentication mechanism MUST have been performed (DV_CERT_3, IS_CERT_3a).3. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 1” chapter as DV_CERT_1.&#x27;OC 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;3. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.4. Send the appropriate IS-Certificate as specified in the “Certificate Set 1” chapter as IS_CERT_1.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08</td></tr></table>

<!-- page: 235 -->

<table><tr><td></td><td></td><td>&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;5. Send the given MSE: Set AT APDU to the eID Card.&#x27;0C 22 81 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects80 &lt;L80&gt; &lt;Cryptographic Mechanism Reference&gt;83 &lt;L83&gt; &lt;Certificate Holder Reference &gt;91 &lt;L91&gt; &lt;Compressed Ephemeral Public Key&gt;• The Certificate Holder Reference stored inside the IS-Certificate sentin step 4 has to be used.6. Send the given Get Challenge APDU to the eID Card.&#x27;0C 84 00 00 0D 97 01 08 8E 08 &lt;Checksum&gt; 00&#x27;7. Send the given external authenticate command to the eID Card.&#x27;0C 82 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the encrypted terminal generated signature</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid SM response2. &#x27;90 00&#x27; within a valid SM response3. &#x27;90 00&#x27; within a valid SM response4. &#x27;90 00&#x27; within a valid SM response5. &#x27;90 00&#x27; or Checking error within a valid SM response. If this step returns Checking error the following steps don&#x27;t need to be performed.6. &#x27;&lt;Eight bytes of random data&gt; 90 00&#x27; within an SM response7. Checking error within a valid SM response</td></tr></table>

# 3.6.15 Test case EAC2_ISO7816_K_15

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_K_15</td></tr><tr><td>Purpose</td><td>This test case checks if the chip does not accept more than one execution of Terminal Authentication within the same session, different auxiliary data.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. The Terminal Authentication mechanism MUST have been performed (DV_CERT_17, AT_CERT_17f).3. Auxiliary data with valid Date of Birth data object MUST have been sent by authorized terminal during Terminal Authentication mechanism. Date of birth MUST NOT fit the required age.4. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6</td></tr></table>

<!-- page: 236 -->

<table><tr><td></td><td>•</td><td></td></tr></table>

<!-- page: 237 -->

<table><tr><td></td><td>4. &#x27;90 00&#x27; within a valid SM response5. &#x27;90 00&#x27; or Checking error within a valid SM response. If this step returns Checking error the following steps don&#x27;t need to be performed.6. &#x27;&lt;Eight bytes of random data&gt; 90 00&#x27; within an SM response7. Checking error within a valid SM response</td></tr></table>

# 3.6.16 Test case EAC2_ISO7816_K_16

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_K_16</td></tr><tr><td>Purpose</td><td>Positive test with a valid terminal authentication process, but different order of commands (Get Challenge performed as first step in protocol)</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given Get Challenge APDU to the eID Card.&#x27;0C 84 00 00 0D 97 01 08 8E 08 &lt;Checksum&gt; 00&#x27;2. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be used as returned by the PACE mechanism.3. Send the appropriate DV-Certificate as specified in the “Certificate Set 1” chapter as DV_CERT_1.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;4. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.5. Send the appropriate IS-Certificate as specified in the “Certificate Set 1” chapter as IS_CERT_1.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;</td></tr></table>

<!-- page: 238 -->

<table><tr><td></td><td>6. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>80</td></tr><tr><td></td><td>83</td></tr><tr><td></td><td>91</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>The Certificate Holder Reference stored inside the IS-Certificate sent in step 4 has to be used.7. Send the given external authenticate command to the eID Card.&#x27;OC 82 00 00</td></tr><tr><td></td><td>&lt;Checksum&gt;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>created with the private key of IS_KEY 01.</td></tr><tr><td>Expected results</td><td>1.</td></tr><tr><td></td><td>2.</td></tr><tr><td></td><td>3.</td></tr><tr><td></td><td>4.</td></tr><tr><td></td><td>5.</td></tr><tr><td></td><td>6.</td></tr><tr><td></td><td>7.</td></tr></table>

# 3.7 Unit EAC2_ISO7816_L Effective Access Conditions

This unit tests evaluation of the effective access conditions, which has to be done by the chip. The chip has to grant access to sensitive data only if the complete terminal authentication mechanism has been performed. Furthermore, the access to the specific data groups depends on the access condition flags encoded in the DV and terminal certificate.

All tests described here use following OIDs and DDOs within the PACE mechanism (tag ‘7F 4C’):

<table><tr><td>Profile</td><td>OID (terminal type)</td><td>DDO (relative authorization)</td></tr><tr><td>ePassport</td><td>id-IS (Inspection System)</td><td>23</td></tr><tr><td>eID</td><td>id-AT (Authentication Terminal)</td><td>3E 1F FF FF F7</td></tr><tr><td>eSign</td><td>id-ST (Signature Terminal)</td><td>03</td></tr></table>

These CHATs do not restrict access to any functionality.

Because eSign functionality is specified separately, the special functions “Install Qualified Certificate” and “Install Advanced Certificate” are not tested here.

## 3.7.1 Test case EAC2_ISO7816_L_1

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_L_1</td></tr><tr><td>Purpose</td><td>Positive test with a valid terminal authentication process with access permission for DG 3 if the DV certificate permits access to DG 3 and DG 4 while the IS</td></tr></table>

<!-- page: 239 -->

<table><tr><td></td><td>certificate enables only the access to DG 3.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>ePassport, TA2, DG3</td></tr><tr><td>Preconditions</td><td>1. The PACE (MRZ) mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6</td></tr><tr><td></td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6</td></tr><tr><td rowspan="5"></td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6</td></tr><tr></tr><tr><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6</td></tr><tr><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6</td></tr></table>

<!-- page: 240 -->

<table><tr><td></td><td>7. Send the given external authenticate command to the eID Card.&#x27;OC 82 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the encrypted terminal generated signature created with the private key of IS_KEY_03.8. The Chip Authentication mechanism MUST be performed.9. Send the given Select Application APDU to the eID Card (selecting ePassport application):&#x27;OC A4 04 0C &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the encrypted ePassport application-ID.10. Send the given Read Binary (with SFI) command to the eID Card, to verify the access to the data group 3 has been granted.&#x27;OC B0 83 00 0D 97 01 01 8E 08 &lt;Checksum&gt; 00&#x27;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response.2. &#x27;90 00&#x27; within a valid Secure Messaging response.3. &#x27;90 00&#x27; within a valid Secure Messaging response.4. &#x27;90 00&#x27; within a valid Secure Messaging response.5. &#x27;90 00&#x27; within a valid Secure Messaging response.6. &#x27;&lt;Eight bytes of random data&gt; 90 00&#x27; within a valid Secure Messaging response.7. &#x27;90 00&#x27; within a valid Secure Messaging response.8. true9. &#x27;90 00&#x27; within a valid Secure Messaging response.10. &#x27;&lt;first byte of data group 3 content data&gt; 90 00&#x27; within a valid Secure Messaging response.</td></tr></table>

# 3.7.2 Test case EAC2_ISO7816_L_2

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_L_2</td></tr><tr><td>Purpose</td><td>Test that data group 4 cannot be accessed if the DV certificate permits access to DG 3 and DG 4 while the IS certificate enables only the access to DG 3.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>ePassport, TA2, DG4</td></tr><tr><td>Preconditions</td><td>1. The PACE (MRZ) mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6</td></tr><tr><td></td><td>- &lt;Cryptogram&gt; contains the following encrypted data objects83</td></tr><tr><td></td><td>- The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 3” chapter as DV_CERT_3.</td></tr></table>

<!-- page: 241 -->

```xml
'0C 2A 00 BE <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08
<Checksum> <Le>'
- <Cryptogram> contains the following encrypted data objects
7F 4E <L7F4E> <certificate body>
5F 37 <L5F37> <certificate signature>
- This DV-Certificate grants access to data group 3 and 4.
```

```xml
3. Send the given MSE: Set DST APDU to the eID Card.
'0C 22 81 B6 <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08
<Checksum> 00'
- <Cryptogram> contains the following encrypted data objects
83 <L83> <Certification Authority Reference>
- The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.
```

```xml
4. Send the appropriate IS-Certificate as specified in the “Certificate Set 3” chapter as IS_CERT_3a.
'0C 2A 00 BE <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08
<Checksum> <Le>'
- <Cryptogram> contains the following encrypted data objects
7F 4E <L7F4E> <certificate body>
5F 37 <L5F37> <certificate signature>
- This IS-Certificate grants only access to data group 3.
```

```xml
5. Send the given MSE: Set AT APDU to the eID Card.
'0C 22 81 A4 <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08
<Checksum> 00'
- <Cryptogram> contains the following encrypted data objects
80 <L80> <Cryptographic Mechanism Reference>
83 <L83> <Certificate Holder Reference>
91 <L91> <Compressed Ephemeral Public Key>
- The Certificate Holder Reference stored inside the IS-Certificate sent in step 4 has to be used.
```

6. Send the given Get Challenge APDU to the eID Card.
'0C 84 00 00 0D 97 01 08 8E 08 <Checksum> 00'

```xml
7. Send the given external authenticate command to the eID Card.
'0C 82 00 00 <Lc> 87 <L$_{87}> 01 <Cryptogram> 8E 08
<Checksum> <Le>'
- <Cryptogram> contains the encrypted terminal generated signature created with the private key of IS_KEY_03.
```

8. The Chip Authentication mechanism MUST be performed.

```xml
9. Send the given Select Application APDU to the eID Card (selecting ePassport application):
'0C A4 04 0C <Lc> 87 <L87> 01 <Cryptogram> 8E 08
<Checksum> 00'
- <Cryptogram> contains the encrypted ePassport application-ID.
```

10. Send the given Read Binary (with SFI) command to the eID Card, to verify the access to the data group 4 has NOT been granted.
'0C B0 84 00 0D 97 01 01 8E 08 <Checksum> 00'

<!-- page: 242 -->

<table><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response.2. &#x27;90 00&#x27; within a valid Secure Messaging response.3. &#x27;90 00&#x27; within a valid Secure Messaging response.4. &#x27;90 00&#x27; within a valid Secure Messaging response.5. &#x27;90 00&#x27; within a valid Secure Messaging response.6. &#x27;&lt;Eight bytes of random data&gt; 90 00&#x27; within a valid Secure Messaging response.7. &#x27;90 00&#x27; within a valid Secure Messaging response.8. true9. &#x27;90 00&#x27; within a valid Secure Messaging response.10. Checking error within a valid Secure Messaging response.</td></tr></table>

# 3.7.3 Test case EAC2_ISO7816_L_3

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_L_3</td></tr><tr><td>Purpose</td><td>Positive test with a valid terminal authentication process with access permission for DG 4 if the DV certificate permits access to DG 3 and DG 4 while the IS certificate enables only the access to DG 4.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>ePassport, TA2, DG4</td></tr><tr><td>Preconditions</td><td>1. The PACE (MRZ) mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td rowspan="2">This DV-Certificate grants access to data group 3 and 4.3. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6</td></tr><tr><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr></table>

<!-- page: 243 -->

<table><tr><td></td><td>4. Send the appropriate IS-Certificate as specified in the “Certificate Set 3” chapter as IS_CERT_3b.&#x27;0C 2A 00 BE</td></tr><tr><td></td><td>&lt;Checksum&gt;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&lt;Checksum&gt;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•0</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&lt;Checksum&gt;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&quot;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td></tr></table>

<!-- page: 244 -->

# 3.7.4 Test case EAC2_ISO7816_L_4

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_L_4</td></tr><tr><td>Purpose</td><td>Test that data group 3 cannot be accessed if the DV certificate permits access to DG 3 and DG 4 while the IS certificate enables only the access to DG 4.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>ePassport, TA2, DG3</td></tr><tr><td>Preconditions</td><td>1. The PACE (MRZ) mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 3” chapter as DV_CERT_3&#x27;OC 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;• This DV-Certificate grants access to data group 3 and 4.3. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.4. Send the appropriate IS-Certificate as specified in the “Certificate Set 3” chapter as IS_CERT_3b.&#x27;OC 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;• This IS-Certificate grants only access to data group 4.5. Send the given MSE: Set AT APDU to the eID Card.&#x27;0C 22 81 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects80 &lt;L80&gt; &lt;Cryptographic Mechanism Reference&gt;83 &lt;L83&gt; &lt;Certificate Holder Reference &gt;91 &lt;L91&gt; &lt;Compressed Ephemeral Public Key&gt;</td></tr></table>

<!-- page: 245 -->

<table><tr><td></td><td>The Certificate Holder Reference stored inside the IS-Certificate sent in step 4 has to be used.Send the given Get Challenge APDU to the eID Card.&#x27;OC 84 00 00 0D 97 01 08 8E 08 &lt;Checksum&gt; 00&#x27;Send the given external authenticate command to the eID Card.&#x27;OC 82 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; &lt;Le&gt;&#x27;&lt;Cryptogram&gt; contains the encrypted terminal generated signature created with the private key of IS_KEY_03.The Chip Authentication mechanism MUST be performed.Send the given Select Application APDU to the eID Card (selecting ePassport application):&#x27;OC A4 04 0C &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; 00&#x27;&lt;Cryptogram&gt; contains the encrypted ePassport application-ID.Send the given Read Binary (with SFI) command to the eID Card, to verify the access to the data group 3 has NOT been granted.&#x27;OC B0 83 00 0D 97 01 01 8E 08 &lt;Checksum&gt; 00&#x27;</td></tr><tr><td>Expected results</td><td>&#x27;90 00&#x27; within a valid Secure Messaging response.&#x27;90 00&#x27; within a valid Secure Messaging response.&#x27;90 00&#x27; within a valid Secure Message response.&#x27;90 00&#x27; within a valid Secure Messaging response.&#x27;90 00&#x27; within a validated Secure Messaging response.&#x27;90 00&#x27; within a validated Secure Messaging response.&#x27;90 00&#x27;, &quot;0x 00 00&quot; within a valid Secure Messaging response.true&#x27;90 00&#x27; within a validated Secure Messaging response.0. Checking error</td></tr></table>

# 3.7.5 Test case EAC2_ISO7816_L_5

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_L_5</td></tr><tr><td>Purpose</td><td>Positive test with a valid terminal authentication process for DG 3 if the DV certificate grant access to data group 3 only and the IS certificate enable access to both data 3 and 4.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>ePassport, TA2, DG3</td></tr><tr><td>Preconditions</td><td>1. The PACE (MRZ) mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6, 87, 87, 87, 87, 87, 87, 87, 87, 87, 87, 87, 87,</td></tr></table>

<!-- page: 246 -->

- The Certification Authority Reference MUST be used as returned by the PACE mechanism.

2. Send the appropriate DV-Certificate as specified in the “Certificate Set 4” chapter as DV_CERT_4

```xml
'0C 2A 00 BE <Lc> 87 <L$_{87}> 01 <Cryptogram> 8E 08 <Checksum> <Le>'
```

- <Cryptogram> contains the following encrypted data objects
7F 4E <L7F4E> <certificate body>
5F 37 <L5F37> <certificate signature>

• This DV-Certificate grants access to data group 3 only.

3. Send the given MSE: Set DST APDU to the eID Card.

```xml
'0C 22 81 B6 <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08 <Checksum> 00'
```

- <Cryptogram> contains the following encrypted data objects 83 <L83> <Certification Authority Reference>

- The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.

4. Send the appropriate IS-Certificate as specified in the “Certificate Set 4” chapter as IS_CERT_4.

```xml
'0C 2A 00 BE <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08 <Checksum> <Le>'
```

- <Cryptogram> contains the following encrypted data objects 7F 4E <L7F4E> <certificate body> 5F 37 <L5F37> <certificate signature>

• This IS-Certificate grants access to data group 3 and 4.

5. Send the given MSE: Set AT APDU to the eID Card.

```xml
'0C 22 81 A4 <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08 <Checksum> 00'
• <Cryptogram> contains the following encrypted data objects
```

```xml
80 <L80> <Cryptographic Mechanism Reference>
83 <L83> <Certificate Holder Reference>
91 <L91> <Compressed Ephemeral Public Key>
```

- The Certificate Holder Reference stored inside the IS-Certificate sent in step 4 has to be used.

6. Send the given Get Challenge APDU to the eID Card.

'0C 84 00 00 0D 97 01 08 8E 08 <Checksum> 00'

7. Send the given external authenticate command to the eID Card.

```xml
'0C 82 00 00 <Lc> 87 <L87> 01 <Cryptogram> 8E 08 <Checksum> <Le>'
```

- <Cryptogram> contains the encrypted terminal generated signature created with the private key of IS_KEY_04.

8. The Chip Authentication mechanism MUST be performed.

9. Send the given Select Application APDU to the eID Card (selecting ePassport application):

```xml
'0C A4 04 0C <Lc> 87 <L87> 01 <Cryptogram> 8E 08 <Checksum> 00'
• <Cryptogram> contains the encrypted ePassport application-ID.
```

<!-- page: 247 -->

<table><tr><td></td><td>10. Send the given Read Binary (with SFI) command to the eID Card, to verify the access to the data group 3 has been granted.&#x27;OC B0 83 00 0D 97 01 01 8E 08 &lt;Checksum&gt; 00&#x27;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response.2. &#x27;90 00&#x27; within a valid Secure Messaging response.3. &#x27;90 00&#x27; within a valid Secure Messaging response.4. &#x27;90 00&#x27; within a valid Secure Messaging response.5. &#x27;90 00&#x27; within a valid Secure Messaging response.6. &#x27;&lt;Eight bytes of random data&gt; 90 00&#x27; within a valid Secure Messaging response.7. &#x27;90 00&#x27; within a valid Secure Messaging response.8. true9. &#x27;90 00&#x27; within a valid Secure Messaging response.10. &#x27;&lt;first byte of data group 3 content data&gt; 90 00&#x27; within a valid Secure Messaging response.</td></tr></table>

# 3.7.6 Test case EAC2_ISO7816_L_6

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_L_6</td></tr><tr><td>Purpose</td><td>Test that data group 4 cannot be accessed if the DV certificate grant access to data group 3 only and the IS certificate enable access to both data 3 and 4.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>ePassport, TA2, DG4</td></tr><tr><td>Preconditions</td><td>1. The PACE (MRZ) mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr></table>

<!-- page: 248 -->

<table><tr><td></td><td>The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.Send the appropriate IS-Certificate as specified in the “Certificate Set 4” chapter as IS_CERT_4.`0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; &lt;Le&gt;&#x27;.&lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;This IS-Certificate grants access to data group 3 and 4.Send the given MSE: Set AT APDU to the eID Card.&#x27;0C 22 81 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;&lt;Cryptogram&gt; contains the following encrypted data objects80 &lt;L80&gt; &lt;Cryptographic Mechanism Reference&gt;83 &lt;L83&gt; &lt;Certificate Holder Reference &gt;91 &lt;L91&gt; &lt;Compressed Ephemeral Public Key&gt;The Certificate Holder Reference stored inside the IS-Certificate sentin step 4 has to be used.Send the given Get Challenge APDU to the eID Card.&#x27;0C 84 00 00 0D 97 01 08 8E 08 &lt;Checksum&gt; 00&#x27;Send the given external authenticate command to the eID Card.&#x27;0C 82 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;Cryptogram&gt; contains the encrypted terminal generated signaturecreated with the private key of IS_KEY_04.The Chip Authentication mechanism MUST be performed.Send the given Select Application APDU to the eID Card (selectingePassport application):&#x27;0C A4 04 0C &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response.2. &#x27;90 00&#x27; within a valid Secure Messaging response.3. &#x27;90 00&#x27; within a valid Secure Messaging response.4. &#x27;90 00&#x27; within a valid Secure Messaging response.5. &#x27;90 00&#x27; within a valid Secure Messaging response.6. &#x27;&lt;Eight bytes of random data&gt; 90 00&#x27; within a valid Secure Messaging response.7. &#x27;90 00&#x27; within a valid Secure Messaging response.8. true9. &#x27;90 00&#x27; within a valid Secure Messaging response.10. Checking error within a valid Secure Messaging response.</td></tr></table>

<!-- page: 249 -->

# 3.7.7 Test case EAC2_ISO7816_L_7

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_L_7</td></tr><tr><td>Purpose</td><td>Positive test with a valid terminal authentication process for DG 4 if the DV certificate grant access to data group 4 only and the IS certificate enables access to both data 3 and 4.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>ePassport, TA2, DG4</td></tr><tr><td>Preconditions</td><td>1. The PACE (MRZ) mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 5” chapter as DV_CERT_5&#x27;0C 2A 00 BE</td></tr><tr><td></td><td>&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;• This DV-Certificate grants access to data group 4 only.</td></tr><tr><td></td><td>3. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08</td></tr><tr><td></td><td>• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.</td></tr><tr><td></td><td>4. Send the appropriate IS-Certificate as specified in the “Certificate Set 5” chapter as IS_CERT_5.</td></tr><tr><td></td><td>&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects</td></tr><tr><td></td><td>7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;</td></tr><tr><td></td><td>5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;• This IS-Certificate grants access to data group 3 and 4.</td></tr><tr><td></td><td>5. Send the given MSE: Set AT APDU to the eID Card.&#x27;0C 22 81 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects80 &lt;L80&gt; &lt;Cryptographic Mechanism Reference&gt;83 &lt;L83&gt; &lt;Certificate Holder Reference &gt;</td></tr></table>

<!-- page: 250 -->

<table><tr><td></td><td>91 &lt;L91&gt; &lt;Compressed Ephemeral Public Key&gt;The Certificate Holder Reference stored inside the IS-Certificate sent in step 4 has to be used.Send the given Get Challenge APDU to the eID Card.&#x27;0C 84 00 00 0D 97 01 08 8E 08 &lt;Checksum&gt; 00&#x27;Send the given external authenticate command to the eID Card.&#x27;0C 82 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;&#x27;&#x27;&#x27;&#x27;&#x27;&#x27;&#x27;&#x27;&#x27;0.&lt;Cryptogram&gt; contains the encrypted terminal generated signature created with the private key of IS_KEY_05.8. The Chip Authentication mechanism MUST be performed.9. Send the given Select Application APDU to the eID Card (selecting ePassport application):&#x27;0C A4 04 0C &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; 00&#x27;0.&lt;Cryptogram&gt; contains the encrypted ePassport application-ID.10. Send the given Read Binary (with SFI) command to the eID Card, to verify the access to the data group 4 has been granted.&#x27;0C B0 84 00 0D 97 01 01 8E 08 &lt;Checksum&gt; 00&#x27;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response.2. &#x27;90 00&#x27; within a valid Secure Messaging response.3. &#x27;90 00&#x27; within a valid Secure Messaging response.4. &#x27;90 00&#x27; within a valid Secure Messaging response.5. &#x27;90 00&#x27; within a valid Secure Messaging response.6. &#x27;&lt;Eight bytes of random data&gt; 90 00&#x27; within a valid Secure Messaging response.7. &#x27;90 00&#x27; within a valid Secure Messaging response.8. true9. &#x27;90 00&#x27; within a valid Secure Messaging response.10. &#x27;&lt;first byte of data group 4 content data&gt; 90 00&#x27; within a valid Secure Messaging response.</td></tr></table>

# 3.7.8 Test case EAC2_ISO7816_L_8

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_L_8</td></tr><tr><td>Purpose</td><td>Test that data group 3 cannot be accessed if the DV certificate grants access to data group 4 only and the IS certificate enables access to both data group 3 and 4.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>ePassport, TA2, DG3</td></tr><tr><td>Preconditions</td><td>1. The PACE (MRZ) mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6</td></tr></table>

<!-- page: 251 -->

- <Cryptogram> contains the following encrypted data objects 83 <L83> <Certification Authority Reference>

- The Certification Authority Reference MUST be used as returned by the PACE mechanism.

2. Send the appropriate DV-Certificate as specified in the “Certificate Set 5” chapter as DV_CERT_5

```xml
'0C 2A 00 BE <Lc> 87 <L87> 01 <Cryptogram> 8E 08 <Checksum> <Le>'
```

- <Cryptogram> contains the following encrypted data objects 7F 4E <L7F4E> <certificate body> 5F 37 <L5F37> <certificate signature>

• This DV-Certificate grants access to data group 4 only.

3. Send the given MSE: Set DST APDU to the eID Card.

```xml
'0C 22 81 B6 <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08 <Checksum> 00'
```

- <Cryptogram> contains the following encrypted data objects

- The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.

4. Send the appropriate IS-Certificate as specified in the “Certificate Set 5” chapter as IS_CERT_5.

```xml
'0C 2A 00 BE <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08 <Checksum> <Le>'
```

- <Cryptogram> contains the following encrypted data objects 7F 4E <L7F4E> <certificate body> 5F 37 <L5F37> <certificate signature>

• This IS-Certificate grants access to data group 3 and 4.

5. Send the given MSE: Set AT APDU to the eID Card.

```xml
'0C 22 81 A4 <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08 <Checksum> 00'
```

- <Cryptogram> contains the following encrypted data objects

```xml
80 <L80> <Cryptographic Mechanism Reference>
83 <L83> <Certificate Holder Reference>
91 <L91> <Compressed Ephemeral Public Key>
```

- The Certificate Holder Reference stored inside the IS-Certificate sent in step 4 has to be used.

6. Send the given Get Challenge APDU to the eID Card.

'0C 84 00 00 0D 97 01 08 8E 08 <Checksum> 00'

7. Send the given external authenticate command to the eID Card.

```xml
'0C 82 00 00 <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08 <Checksum> <Le>'
```

- <Cryptogram> contains the encrypted terminal generated signature created with the private key of IS_KEY_05.

8. The Chip Authentication mechanism MUST be performed.

9. Send the given Select Application APDU to the eID Card (selecting ePassport application):

```xml
'0C A4 04 0C <Lc> 87 <L87> 01 <Cryptogram> 8E 08
```

<!-- page: 252 -->

<table><tr><td></td><td>&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the encrypted ePassport application-ID.10. Send the given Read Binary (with SFI) command to the eID Card, to verify the access to the data group 3 has NOT been granted.&#x27;0C B0 83 00 0D 97 01 01 8E 08 &lt;Checksum&gt; 00&#x27;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response.2. &#x27;90 00&#x27; within a valid Secure Messaging response.3. &#x27;90 00&#x27; within a valid Secure Messaging response.4. &#x27;90 00&#x27; within a valid Secure Messaging response.5. &#x27;90 00&#x27; within a valid Secure Messaging response.6. &#x27;&lt;Eight bytes of random data&gt; 90 00&#x27; within a valid Secure Messaging response.7. &#x27;90 00&#x27; within a valid Secure Messaging response.8. true9. &#x27;90 00&#x27; within a valid Secure Messaging response.10. Checking error within a valid Secure Messaging response.</td></tr></table>

# 3.7.9 Test case EAC2_ISO7816_L_9

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_L_9</td></tr><tr><td>Purpose</td><td>This test verifies that a successful certificate chain validation without external authenticate does not enable the access to the sensitive data in data group 3.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>ePassport, TA2, DG3</td></tr><tr><td>Preconditions</td><td>1. The PACE (MRZ) mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 1” chapter as DV_CERT_1&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;3. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;</td></tr></table>

<!-- page: 253 -->

<table><tr><td></td><td>The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.Send the appropriate IS-Certificate as specified in the “Certificate Set 1” chapter as IS_CERT_1.`0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; &lt;Le&gt;&#x27;.&lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;5. Send the given MSE: Set AT APDU to the eID Card.&#x27;0C 22 81 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;· &lt;Cryptogram&gt; contains the following encrypted data objects80 &lt;L80&gt; &lt;Cryptographic Mechanism Reference&gt;83 &lt;L83&gt; &lt;Certificate Holder Reference &gt;91 &lt;L91&gt; &lt;Compressed Ephemeral Public Key&gt;· The Certificate Holder Reference stored inside the IS-Certificate sentin step 4 has to be used.6. Send the given Get Challenge APDU to the eID Card.&#x27;0C 84 00 00 0D 97 01 08 8E 08 &lt;Checksum&gt; 00&#x27;7. The Chip Authentication mechanism MUST be performed.8. Send the given Select Application APDU to the eID Card (selectingePassport application):&#x27;0C A4 04 0C &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;· &lt;Cryptogram&gt; contains the encrypted ePassport application-ID.9. If the previous step returned an error, skip this step.Send the given Read Binary (with SFI) command to the eID Card, toverify the access to the data group 3 has NOT been granted.&#x27;0C B0 83 00 0D 97 01 01 8E 08 &lt;Checksum&gt; 00&#x27;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response.2. &#x27;90 00&#x27; within a valid Secure Messaging response.3. &#x27;90 00&#x27; within a valid Secure Messaging response.4. &#x27;90 00&#x27; within a valid Secure Messaging response.5. &#x27;90 00&#x27; within a valid Secure Messaging response.6. &#x27;&lt;Eight bytes of random data&gt; 90 00&#x27; within a valid Secure Messaging response.7. false8. &#x27;90 00&#x27; or checking error within a valid Secure Messaging response.9. Skipped or checking error within a valid Secure Messaging response.</td></tr></table>

## 3.7.10 Test case EAC2_ISO7816_L_10

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_L_10</td></tr><tr><td>Purpose</td><td>This test verifies that a successful certificate chain validation without external authenticate does not enable the access to the sensitive data in data group 4</td></tr></table>

<!-- page: 254 -->

<table><tr><td>Version</td><td>EAC2 1.0</td></tr><tr><td>Profile</td><td>ePassport, TA2, DG4</td></tr><tr><td>Preconditions</td><td>1. The PACE (MRZ) mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 1” chapter as DV_CERT_1&#x27;0C 2A 00 BE</td></tr><tr><td></td><td>&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;3. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.4. Send the appropriate IS-Certificate as specified in the “Certificate Set 1” chapter as IS_CERT_1.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;5. Send the given MSE: Set AT APDU to the eID Card.&#x27;0C 22 81 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects80 &lt;L80&gt; &lt;Cryptographic Mechanism Reference&gt;83 &lt;L83&gt; &lt;Certificate Holder Reference &gt;91 &lt;L91&gt; &lt;Compressed Ephemeral Public Key&gt;• The Certificate Holder Reference stored inside the IS-Certificate sent in step 4 has to be used.6. Send the given Get Challenge APDU to the eID Card.&#x27;0C 84 00 00 0D 97 01 08 8E 08 &lt;Checksum&gt; 00&#x27;7. The Chip Authentication mechanism MUST be performed.8. Send the given Select Application APDU to the eID Card (selecting ePassport application):</td></tr></table>

<!-- page: 255 -->

<table><tr><td></td><td>&#x27;0C A4 04 0C &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the encrypted ePassport application-ID.9. If the previous step returned an error, skip this step.Send the given Read Binary (with SFI) command to the eID Card, to verify the access to the data group 4 has NOT been granted.&#x27;0C B0 84 00 0D 97 01 01 8E 08 &lt;Checksum&gt; 00&#x27;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response.2. &#x27;90 00&#x27; within a valid Secure Messaging response.3. &#x27;90 00&#x27; within a valid Secure Messaging response.4. &#x27;90 00&#x27; within a valid Secure Messaging response.5. &#x27;90 00&#x27; within a valid Secure Messaging response.6. &lt;Eight bytes of random data&gt; 90 00&#x27; within a valid Secure Messaging response.7. false8. &#x27;90 00&#x27; or checking error within a valid Secure Messaging response.9. Skipped or checking error within a valid Secure Messaging response.</td></tr></table>

# 3.7.11 Test case EAC2_ISO7816_L_11

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_L_11</td></tr><tr><td>Purpose</td><td>Test with a failed external authenticate command does not enable the access to the sensitive data in data group 3.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>ePassport, TA2, DG3</td></tr><tr><td>Preconditions</td><td>1. The PACE (MRZ) mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.‘0C 22 81 B6</td></tr><tr><td></td><td>&lt;Checksum&gt; 00’•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td rowspan="2">Send the appropriate DV-Certificate as specified in the “Certificate Set 1” chapter as DV_CERT_1.‘0C 2A 00 BE</td></tr><tr><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr></table>

<!-- page: 256 -->

```xml
83 <L83> <Certification Authority Reference>
• The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.
4. Send the appropriate IS-Certificate as specified in the “Certificate Set 1” chapter as IS_CERT_1.
'0C 2A 00 BE <Lc> 87 <L87> 01 <Cryptogram> 8E 08 <Checksum> <Le>'
• <Cryptogram> contains the following encrypted data objects
7F 4E <L7F4E> <certificate body>
5F 37 <L5F37> <certificate signature>
5. Send the given MSE: Set AT APDU to the eID Card.
'0C 22 81 A4 <Lc> 87 <L87> 01 <Cryptogram> 8E 08 <Checksum> 00'
• <Cryptogram> contains the following encrypted data objects
80 <L80> <Cryptographic Mechanism Reference>
83 <L83> <Certificate Holder Reference>
91 <L91> <Compressed Ephemeral Public Key>
• The Certificate Holder Reference stored inside the IS-Certificate sent in step 4 has to be used.
6. Send the given Get Challenge APDU to the eID Card.
'0C 84 00 00 0D 97 01 08 8E 08 <Checksum> 00'
7. Send the given external authenticate command to the eID Card.
'0C 82 00 00 <Lc> 87 <L87> 01 <Cryptogram> 8E 08
<Checksum> <Le>'
• <Cryptogram> contains the encrypted terminal generated signature created with the private key of IS_KEY_01.
• The last byte of the signature is changed to make it invalid
8. The Chip Authentication mechanism MUST be performed.
9. Send the given Select Application APDU to the eID Card (selecting ePassport application):
'0C A4 04 0C <Lc> 87 <L87> 01 <Cryptogram> 8E 08
<Checksum> 00'
• <Cryptogram> contains the encrypted ePassport application-ID.
10. If the previous step returned an error, skip this step.
Send the given Read Binary (with SFI) command to the eID Card, to verify the access to the data group 3 has NOT been granted.
'0C B0 83 00 0D 97 01 01 8E 08 <Checksum> 00'
Expected results
1. '90 00' within a valid Secure Messaging response.
2. '90 00' within a valid Secure Messaging response.
3. '90 00' within a valid Secure Messaging response.
4. '90 00' within a valid Secure Messaging response.
5. '90 00' within a valid Secure Messaging response.
6. '<Eight bytes of random data> 90 00' within a valid Secure Messaging response.
7. Checking error or warning processing '63 00' within a valid Secure Messaging response.</td></tr></table>
```

<!-- page: 257 -->

<table><tr><td></td><td>8. false9. &#x27;90 00&#x27; or checking error within a valid Secure Messaging response.10. Skipped or checking error within a valid Secure Messaging response</td></tr></table>

# 3.7.12 Test case EAC2_ISO7816_L_12

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_L_12</td></tr><tr><td>Purpose</td><td>Test with a failed external authenticate command does not enable the access to the sensitive data in data group 4.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>ePassport, TA2, DG4</td></tr><tr><td>Preconditions</td><td>1. The PACE (MRZ) mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83</td></tr><tr><td></td><td>• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 1” chapter as DV_CERT_1.&#x27;OC 2A 00 BE</td></tr><tr><td></td><td>&lt;Checksum&gt;</td></tr><tr><td></td><td>• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E</td></tr><tr><td></td><td>5F 37</td></tr><tr><td></td><td>3. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;</td></tr><tr><td></td><td>• &lt;Cryptogram&gt; contains the following encrypted data objects83</td></tr><tr><td></td><td>• The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.</td></tr><tr><td></td><td>4. Send the appropriate IS-Certificate as specified in the “Certificate Set 1” chapter as IS_CERT_1.&#x27;OC 2A 00 BE</td></tr><tr><td></td><td>&lt;Checksum&gt;</td></tr><tr><td></td><td>• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E</td></tr><tr><td></td><td>5F 37</td></tr><tr><td></td><td>5. Send the given MSE: Set AT APDU to the eID Card.&#x27;OC 22 81 A4</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;</td></tr><tr><td></td><td>• &lt;Cryptogram&gt; contains the following encrypted data objects80</td></tr></table>

<!-- page: 258 -->

<table><tr><td></td><td>83 &lt;L83&gt; &lt;Certificate Holder Reference &gt;91 &lt;L91&gt; &lt;Compressed Ephemeral Public Key&gt;The Certificate Holder Reference stored inside the IS-Certificate sent in step 4 has to be used.Send the given Get Challenge APDU to the eID Card.&#x27;0C 84 00 00 0D 97 01 08 8E 08 &lt;Checksum&gt; 00&#x27;Send the given external authenticate command to the eID Card.&#x27;0C 82 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;&lt;Cryptogram&gt; contains the encrypted terminal generated signature created with the private key of IS_KEY_01.The last byte of the signature is changed to make it invalidThe Chip Authentication mechanism MUST be performed.Send the given Select Application APDU to the eID Card (selecting ePassport application):&#x27;0C A4 04 0C &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;&lt;Cryptogram&gt; contains the encrypted ePassport application-ID.If the previous step returned an error, skip this step.Send the given Read Binary (with SFI) command to the eID Card, to verify the access to the data group 4 has NOT been granted.&#x27;0C B0 84 00 0D 97 01 01 8E 08 &lt;Checksum&gt; 00&#x27;</td></tr><tr><td>Expected results</td><td>&#x27;90 00&#x27; within a valid Secure Messaging response.&#x27;90 00&#x27; within a valid Secure Messaging response.&#x27;90 00&#x27; within a valid Secure Message response.&#x27;90 00&#x27; within a valid Secure Messaging response.&#x27;90 00&#x27; within a validated Secure Messaging response.&#x27;90 00&#x27; within a validated Secure Messaging response.&#x27;90 00&#x27;s checking error or warning processing &#x27;63 00&#x27; within a valid Secure Messaging response.&amp; false&#x27;90 00&#x27; or checking error within a valid Secure Messaging response.&amp; 10. Skipped or checking error within a valid Secure Messaging response.</td></tr></table>

# 3.7.13 Test case EAC2_ISO7816_L_13 Template

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_L_13 template</td></tr><tr><td>Purpose</td><td>Positive test with a valid terminal authentication process with read access permission for well defined DGs if the DV certificate permits read access to all DGs while the Terminal certificate restricts access to one DG. DV certificate is an official domestic certificate.</td></tr><tr><td>Version</td><td>See Table 10</td></tr><tr><td>Profile</td><td>eID, TA2, required data group presence see Table 10</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed (CAN).</td></tr></table>

<!-- page: 259 -->

<table><tr><td></td><td>2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6</td></tr><tr><td></td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6</td></tr></table>

<!-- page: 260 -->

<table><tr><td></td><td>8. The Chip Authentication mechanism MUST be performed.9. Send the given Select Application APDU to the eID Card (selecting eID application):&#x27;0C A4 04 0C &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the encrypted eID application-ID.10. Send the given Read Binary (with SFI) command to the eID Card, to verify the read access to the selected data group has been granted.&#x27;0C B0 (80 | &lt;SFI&gt;) 00 0D 97 01 01 8E 08 &lt;Checksum&gt; 00&#x27;• &lt;SFI&gt; contains the SFI reference as defined in Table 10, column SFI.</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response.2. &#x27;90 00&#x27; within a valid Secure Messaging response.3. &#x27;90 00&#x27; within a valid Secure Messaging response.4. &#x27;90 00&#x27; within a valid Secure Messaging response.5. &#x27;90 00&#x27; within a valid Secure Messaging response.6. &#x27;&lt;Eight bytes of random data&gt; 90 00&#x27; within a valid Secure Messaging response.7. &#x27;90 00&#x27; within a valid Secure Messaging response.8. True9. &#x27;90 00&#x27; within a valid Secure Messaging response.10. &#x27;&lt;first byte of data group content data&gt; 90 00&#x27; within a valid Secure Messaging response.</td></tr></table>

<!-- page: 261 -->

Test case EAC2_ISO7816_L_13a to Test case EAC2_ISO7816_L_13v:

<table><tr><td>Test Case ID</td><td>Version</td><td>Access Rules</td><td>Cert Reference</td><td>SFI</td></tr><tr><td>EAC2_ISO7816_L_13a</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 1</td><td>AT_CERT_19a</td><td>0x01</td></tr><tr><td>EAC2_ISO7816_L_13b</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 2</td><td>AT_CERT_19b</td><td>0x02</td></tr><tr><td>EAC2_ISO7816_L_13c</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 3</td><td>AT_CERT_19c</td><td>0x03</td></tr><tr><td>EAC2_ISO7816_L_13d</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 4</td><td>AT_CERT_19d</td><td>0x04</td></tr><tr><td>EAC2_ISO7816_L_13e</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 5</td><td>AT_CERT_19e</td><td>0x05</td></tr><tr><td>EAC2_ISO7816_L_13f</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 6</td><td>AT_CERT_19f</td><td>0x06</td></tr><tr><td>EAC2_ISO7816_L_13g</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 7</td><td>AT_CERT_19g</td><td>0x07</td></tr><tr><td>EAC2_ISO7816_L_13h</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 8</td><td>AT_CERT_19h</td><td>0x08</td></tr><tr><td>EAC2_ISO7816_L_13i</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 9</td><td>AT_CERT_19i</td><td>0x09</td></tr><tr><td>EAC2_ISO7816_L_13j</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 10</td><td>AT_CERT_19j</td><td>0x0a</td></tr><tr><td>EAC2_ISO7816_L_13k</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 11</td><td>AT_CERT_19k</td><td>0x0b</td></tr><tr><td>EAC2_ISO7816_L_13l</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 12</td><td>AT_CERT_19l</td><td>0x0c</td></tr><tr><td>EAC2_ISO7816_L_13m</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 13</td><td>AT_CERT_19m</td><td>0x0d</td></tr><tr><td>EAC2_ISO7816_L_13n</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 14</td><td>AT_CERT_19n</td><td>0x0e</td></tr><tr><td>EAC2_ISO7816_L_13o</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 15</td><td>AT_CERT_19o</td><td>0x0f</td></tr><tr><td>EAC2_ISO7816_L_13p</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 16</td><td>AT_CERT_19p</td><td>0x10</td></tr><tr><td>EAC2_ISO7816_L_13q</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 17</td><td>AT_CERT_19q</td><td>0x11</td></tr><tr><td>EAC2_ISO7816_L_13r</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 18</td><td>AT_CERT_19r</td><td>0x12</td></tr><tr><td>EAC2_ISO7816_L_13s</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 19</td><td>AT_CERT_19s</td><td>0x13</td></tr><tr><td>EAC2_ISO7816_L_13t</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 20</td><td>AT_CERT_19t</td><td>0x14</td></tr><tr><td>EAC2_ISO7816_L_13u</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 21</td><td>AT_CERT_19u</td><td>0x15</td></tr><tr><td>EAC2_ISO7816_L_13v</td><td>EAC2_1.1</td><td>This terminal certificate grants only read access to data group 22</td><td>AT_CERT_19v</td><td>0x16</td></tr></table>

Table 10: Test cases EAC2_ISO7816_L_13

<!-- page: 262 -->

# 3.7.14 Test case EAC2_ISO7816_L_14 Template

<table><tr><td>Test - ID</td><td>EAC2 ISO7816 L 14 template</td></tr><tr><td>Purpose</td><td>Positive test with a valid terminal authentication process with read access permission for well defined DGs if the DV certificate permits read access to all DGs while the Terminal certificate restricts access to one DG. DV certificate is a non-official certificate.</td></tr><tr><td>Version</td><td>See Table 11</td></tr><tr><td>Profile</td><td>eID, TA2, required data group presence see Table 11</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed (PIN).2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 20” chapter as DV_CERT_20.&#x27;OC 2A 00 BE</td></tr><tr><td></td><td>&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;• This DV-Certificate grants read access to all data groups.</td></tr><tr><td></td><td>3. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08</td></tr><tr><td></td><td>• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.</td></tr><tr><td></td><td>4. Send the appropriate Terminal-Certificate as specified in the “Certificate Set 20” chapter as defined in Table 11, column Cert Reference&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;• This Terminal-Certificate grants access to data groups as defined in Table 11, column Access Rules5. Send the given MSE: Set AT APDU to the eID Card.&#x27;0C 22 81 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; 00&#x27;</td></tr></table>

<!-- page: 263 -->

<table><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td>[F2]</td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•[F2]</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td colspan="2">Expected results</td></tr></table>

<!-- page: 264 -->

Test case EAC2_ISO7816_L_14a to Test case EAC2_ISO7816_L_14v

<table><tr><td>Test Case ID</td><td>Version</td><td>Access Rules</td><td>Cert Reference</td><td>SFI</td></tr><tr><td>EAC2_ISO7816_L_14a</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 1</td><td>AT_CERT_20a</td><td>0x01</td></tr><tr><td>EAC2_ISO7816_L_14b</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 2</td><td>AT_CERT_20b</td><td>0x02</td></tr><tr><td>EAC2_ISO7816_L_14c</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 3</td><td>AT_CERT_20c</td><td>0x03</td></tr><tr><td>EAC2_ISO7816_L_14d</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 4</td><td>AT_CERT_20d</td><td>0x04</td></tr><tr><td>EAC2_ISO7816_L_14e</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 5</td><td>AT_CERT_20e</td><td>0x05</td></tr><tr><td>EAC2_ISO7816_L_14f</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 6</td><td>AT_CERT_20f</td><td>0x06</td></tr><tr><td>EAC2_ISO7816_L_14g</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 7</td><td>AT_CERT_20g</td><td>0x07</td></tr><tr><td>EAC2_ISO7816_L_14h</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 8</td><td>AT_CERT_20h</td><td>0x08</td></tr><tr><td>EAC2_ISO7816_L_14i</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 9</td><td>AT_CERT_20i</td><td>0x09</td></tr><tr><td>EAC2_ISO7816_L_14j</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 10</td><td>AT_CERT_20j</td><td>0x0a</td></tr><tr><td>EAC2_ISO7816_L_14k</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 11</td><td>AT_CERT_20k</td><td>0x0b</td></tr><tr><td>EAC2_ISO7816_L_14l</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 12</td><td>AT_CERT_20l</td><td>0x0c</td></tr><tr><td>EAC2_ISO7816_L_14m</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 13</td><td>AT_CERT_20m</td><td>0x0d</td></tr><tr><td>EAC2_ISO7816_L_14n</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 14</td><td>AT_CERT_20n</td><td>0x0e</td></tr><tr><td>EAC2_ISO7816_L_14o</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 15</td><td>AT_CERT_20o</td><td>0x0f</td></tr><tr><td>EAC2_ISO7816_L_14p</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 16</td><td>AT_CERT_20p</td><td>0x10</td></tr><tr><td>EAC2_ISO7816_L_14q</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 17</td><td>AT_CERT_20q</td><td>0x11</td></tr><tr><td>EAC2_ISO7816_L_14r</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 18</td><td>AT_CERT_20r</td><td>0x12</td></tr><tr><td>EAC2_ISO7816_L_14s</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 19</td><td>AT_CERT_20s</td><td>0x13</td></tr><tr><td>EAC2_ISO7816_L_14t</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 20</td><td>AT_CERT_20t</td><td>0x14</td></tr><tr><td>EAC2_ISO7816_L_14u</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 21</td><td>AT_CERT_20u</td><td>0x15</td></tr><tr><td>EAC2_ISO7816_L_14v</td><td>EAC2_1.1</td><td>This terminal certificate grants only read access to data group 22</td><td>AT_CERT_20v</td><td>0x16</td></tr></table>

Table 11: Test cases EAC2_ISO7816_L_14

<!-- page: 265 -->

# 3.7.15 Test case EAC2_ISO7816_L_15 Template

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_L_15 template</td></tr><tr><td>Purpose</td><td>Positive test with a valid terminal authentication process with write access permission for well defined DGs if the DV certificate permits write access to all writable DGs while the Terminal certificate restricts access to one DG. DV certificate is an official domestic certificate</td></tr><tr><td>Version</td><td>See Table 12</td></tr><tr><td>Profile</td><td>eID, TA2, required data group presence see Table 12</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed (CAN).2. All APDUs are sent as valid SecureMessaging APDUs.3. Read content of DG 17 to DG 22 to restore the content after this test scenario using DV_CERT_19 and AT_CERT_19v</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22_81_B6</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 21” chapter as DV_CERT_21.&#x27;OC 2A_00_BE</td></tr><tr><td></td><td>&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F_4E</td></tr><tr><td></td><td>5F_37 &lt;L5F37&gt; &lt;certificate signature&gt;• This DV-Certificate grants write access to all writable data groups.3. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22_81_B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.</td></tr><tr><td></td><td>4. Send the appropriate Terminal-Certificate as specified in the “Certificate Set 21” chapter as referenced in Table 12, column Cert Reference&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;• This Terminal-Certificate grants access to data groups as defined in Table 12, column Accent Rules.5. Send the given MSE: Set AT APDU to the eID Card.</td></tr></table>

<!-- page: 266 -->

<table><tr><td></td><td>&#x27;0C 22 81 A4</td><td></td><td></td></tr><tr><td></td><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td><td>0&#x27;CC 22 81 A4</td></tr><tr><td></td><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td><td></td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response.2. &#x27;90 00&#x27; within a valid Secure Messaging response.3. &#x27;90 00&#x27; within a valid Secure Messaging response.4. &#x27;90 00&#x27; within a valid Secure Messaging response.5. &#x27;90 00&#x27; within a valid Secure Messaging response.6. &#x27;90 00&#x27; within a valid Secure Messaging response.7. &#x27;90 00&#x27; within a valid Secure Messaging response.8. True9. &#x27;90 00&#x27; within a valid Secure Messaging response.10. &#x27;90 00&#x27; within a valid Secure Messaging response.</td></tr><tr><td>Post processing</td><td>1. Restore original content of DG 17 to DG 22</td></tr></table>

Test case EAC2_ISO7816_L_15a to Test case EAC2_ISO7815_L_15f:

<table><tr><td>Test Case ID</td><td>Version</td><td>Access Rules</td><td>Cert Reference</td><td>SFI</td></tr><tr><td>EAC2_ISO7816_L_15a</td><td>EAC2_1.03</td><td>This terminal certificate grants only r/w access to data group 17</td><td>AT_CERT_21a</td><td>0x11</td></tr><tr><td>EAC2_ISO7816_L_15b</td><td>EAC2_1.0</td><td>This terminal certificate grants</td><td>AT_CERT_21b</td><td>0x12</td></tr></table>

<!-- page: 267 -->

<table><tr><td></td><td>3</td><td>only r/w access to data group 18</td><td></td><td></td></tr><tr><td>EAC2_ISO7816_L_15c</td><td>EAC2_1.03</td><td>This terminal certificate grants only r/w access to data group 19</td><td>AT_CERT_21c</td><td>0x13</td></tr><tr><td>EAC2_ISO7816_L_15d</td><td>EAC2_1.03</td><td>This terminal certificate grants only r/w access to data group 20</td><td>AT_CERT_21d</td><td>0x14</td></tr><tr><td>EAC2_ISO7816_L_15e</td><td>EAC2_1.03</td><td>This terminal certificate grants only r/w access to data group 21</td><td>AT_CERT_21e</td><td>0x15</td></tr><tr><td>EAC2_ISO7816_L_15f</td><td>EAC2_1.1</td><td>This terminal certificate grants only r/w access to data group 22</td><td>AT_CERT_21f</td><td>0x16</td></tr></table>

Table 12: Test cases EAC2_ISO7816_L_15

# 3.7.16 Test case EAC2_ISO7816_L_16 Template

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_L_16_template</td></tr><tr><td>Purpose</td><td>Positive test with a valid terminal authentication process with write access permission for well defined DGs if the DV certificate permits write access to all writable DGs while the Terminal certificate restricts access to one DG. DV certificate is a non-official certificate</td></tr><tr><td>Version</td><td>See Table 13</td></tr><tr><td>Profile</td><td>eID, TA2, required data group presence see Table 13</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed (PIN).2. All APDUs are sent as valid SecureMessaging APDUs.3. Read content of DG 17 to DG 22 to restore the content after this test scenario using DV_CERT_19 and AT_CERT_19q to AT_CERT_19v</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.‘0C 22 81 B6</td></tr><tr><td></td><td>&lt;Checksum&gt; 00’•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td rowspan="2">The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 22” chapter as DV_CERT_22.‘0C 2A 00 BE</td></tr><tr><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr></table>

<!-- page: 268 -->

<table><tr><td></td><td>in step 2 has to be used.4. Send the appropriate Terminal-Certificate as specified in the “Certificate Set 22” chapter as defined in Table 13, column Cert Reference.‘0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;’• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;• This Terminal-Certificate grants only write access to data groups as defined in Table 13, column Access Rules.5. Send the given MSE: Set AT APDU to the eID Card.‘0C 22 81 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00’• &lt;Cryptogram&gt; contains the following encrypted data objects80 &lt;L80&gt; &lt;Cryptographic Mechanism Reference&gt;83 &lt;L83&gt; &lt;Certificate Holder Reference &gt;91 &lt;L91&gt; &lt;Compressed Ephemeral Public Key&gt;• The Certificate Holder Reference stored inside the Terminal-Certificate sent in step 4 has to be used.6. Send the given Get Challenge APDU to the eID Card.&#x27;0C 84 00 00 0D 97 01 08 8E 08 &lt;Checksum&gt; 00&#x27;7. Send the given external authenticate command to the eID Card.&#x27;0C 82 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the encrypted terminal generated signature8. The Chip Authentication mechanism MUST be performed.9. Send the given Select Application APDU to the eID Card (selecting eID application):&#x27;00 A4 04 0C &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the encrypted terminal generated signature10. Send the given Update Binary (with SFI) command to the eID Card, to verify that write access to the selected data group has been granted.&#x27;0C D6 (80 | &lt;SFI&gt;) 00 &lt;Lc&gt; 87 &lt;L87&gt; 01&lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects:01 02 03 04• &lt;SFI&gt; contains the SFI reference as defined in Table 13, column SFI</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response.2. &#x27;90 00&#x27; within a valid Secure Messaging response.3. &#x27;90 00&#x27; within a valid Secure Messaging response.4. &#x27;90 00&#x27; within a valid Secure Messaging response.5. &#x27;90 00&#x27; within a valid Secure Messaging response.6. &#x27;&lt;Eight bytes of random data&gt; 90 00&#x27; within a valid Secure Messaging response.7. &#x27;90 00&#x27; within a valid Secure Messaging response.</td></tr></table>

<!-- page: 269 -->

<table><tr><td></td><td>8. True9. &#x27;90 00&#x27; within a valid Secure Messaging response.10. &#x27;90 00&#x27; within a valid Secure Messaging response.</td></tr><tr><td>Post processing</td><td>1. Restore original content of DG 17 to DG 22</td></tr></table>

<!-- page: 270 -->

Test case EAC2_ISO7816_L_16a to Test case EAC2_ISO7816_L_16e:

<table><tr><td>Test Case ID</td><td>Version</td><td>Access Rules</td><td>Cert Reference</td><td>SFI</td></tr><tr><td>EAC2_ISO7816_L_16a</td><td>EAC2_1.03</td><td>This terminal certificate grants only r/w access to data group 17</td><td>AT_CERT_22a</td><td>0x11</td></tr><tr><td>EAC2_ISO7816_L_16b</td><td>EAC2_1.03</td><td>This terminal certificate grants only r/w access to data group 18</td><td>AT_CERT_22b</td><td>0x12</td></tr><tr><td>EAC2_ISO7816_L_16c</td><td>EAC2_1.03</td><td>This terminal certificate grants only r/w access to data group 19</td><td>AT_CERT_22c</td><td>0x13</td></tr><tr><td>EAC2_ISO7816_L_16d</td><td>EAC2_1.03</td><td>This terminal certificate grants only r/w access to data group 20</td><td>AT_CERT_22d</td><td>0x14</td></tr><tr><td>EAC2_ISO7816_L_16e</td><td>EAC2_1.03</td><td>This terminal certificate grants only r/w access to data group 21</td><td>AT_CERT_22e</td><td>0x15</td></tr><tr><td>EAC2_ISO7816_L_16f</td><td>EAC2_1.1</td><td>This terminal certificate grants only r/w access to data group 22</td><td>AT_CERT_22f</td><td>0x16</td></tr></table>

Table 13: Test cases EAC2_ISO7816_L_16

# 3.7.17 Test case EAC2_ISO7816_L_17

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_L_17</td></tr><tr><td>Purpose</td><td>Positive test with a valid terminal authentication process with rights for special functions if the DV certificate permits all special functions while the terminal certificate restricts access to one special function. DV certificate is an official domestic certificate. Special function allowed by terminal certificate is Age Verification.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed (PIN).2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.‘0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00’• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L87&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 17” chapter as DV_CERT_17.‘0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;’• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;• This DV-Certificate grants access to all eID special functions.3. Send the given MSE: Set DST APDU to the eID Card.‘0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08</td></tr></table>

<!-- page: 271 -->

```xml
<Checksum> 00'
    <Cryptogram> contains the following encrypted data objects
    83 <L$_{83}$> <Certification Authority Reference>
    The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.
4. Send the appropriate Terminal-Certificate as specified in the “Certificate Set 17” chapter as AT_CERT_17f.
'0C 2A 00 BE <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08
<Checksum> <Le>'
    <Cryptogram> contains the following encrypted data objects
    7F 4E <L$_{7F4E}$> <certificate body>
    5F 37 <L$_{5F37}$> <certificate signature>
    This Terminal-Certificate grants access to special function “Age Verification”
5. Send the given MSE: Set AT APDU to the eID Card.
'0C 22 81 A4 <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08
<Checksum> 00'
    <Cryptogram> contains the following encrypted data objects
    80 <L$_{80}$> <Cryptographic Mechanism Reference>
    83 <L$_{83}$> <Certificate Holder Reference>
    91 <L$_{91}$> <Compressed Ephemeral Public Key>
    67 <L$_{67}$> <Auxiliary Data>
    The Certificate Holder Reference stored inside the Terminal-Certificate sent in step 4 has to be used.
    Auxiliary Data contains valid Date of Birth data.
6. Send the given Get Challenge APDU to the eID Card.
'0C 84 00 00 0D 97 01 08 8E 08 <Checksum> 00'
7. Send the given external authenticate command to the eID Card.
'0C 82 00 00 <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08 <Checksum> 00'
    <Cryptogram> contains the encrypted terminal generated signature
8. The Chip Authentication mechanism MUST be performed.
9. Send the given Select Application APDU to the eID Card (selecting eID application):
'0C A4 04 0C <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08 <Checksum> 00'
    < Cryptogram> contains the encrypted eID application-ID.
10. Send the given Verify APDU to the eID Card.
'8C 20 80 00 <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08 <Checksum> 00'
    <Cryptogram> contains the following encrypted data objects:
    <id-DateOfBirth>
Expected results
1. '90 00' within a valid Secure Messaging response.
2. '90 00' within a valid Secure Messaging response.
3. '90 00' within a valid Secure Messaging response.
4. '90 00' within a valid Secure Messaging response.
```

<!-- page: 272 -->

<table><tr><td></td><td>5. &#x27;90 00&#x27; within a valid Secure Messaging response.6. &#x27;&lt;Eight bytes of random data&gt; 90 00&#x27; within a valid Secure Messaging response.7. &#x27;90 00&#x27; within a valid Secure Messaging response.8. True9. &#x27;90 00&#x27; within a valid Secure Messaging response.10. &#x27;90 00&#x27; within a valid Secure Messaging response.</td></tr></table>

# 3.7.18 Test case EAC2_ISO7816_L_18

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_L_18</td></tr><tr><td>Purpose</td><td>Test with a valid terminal authentication process with rights for special functions if the DV certificate permits all special functions while the terminal certificate restricts access to one special function. DV certificate is an official domestic certificate. Special function allowed by terminal certificate is “Install Qualified Certificate” but “Age Verification” is used.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed (PIN).2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr></table>

<!-- page: 273 -->

```xml
'0C 2A 00 BE <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08 <Checksum> <Le>'
```

```xml
- <Cryptogram> contains the following encrypted data objects
7F 4E <L$_{7F4E}$> <certificate body>
5F 37 <L$_{5F37}$> <certificate signature>
```

- This Terminal-Certificate grants access to special function “Install Qualified Certificate”

```xml
5. Send the given MSE: Set AT APDU to the eID Card.
'0C 22 81 A4 <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08
<Checksum> 00'
```

```xml
- <Cryptogram> contains the following encrypted data objects
80 <L$_{80}$> <Cryptographic Mechanism Reference>
83 <L$_{83}$> <Certificate Holder Reference >
91 <L$_{91}$> <Compressed Ephemeral Public Key>
67 <L$_{67}$> <Auxiliary Data>
```

- The Certificate Holder Reference stored inside the Terminal-Certificate sent in step 4 has to be used.
- Auxiliary Data contains valid Date of Birth data.

6. Send the given Get Challenge APDU to the eID Card.
'0C 84 00 00 0D 97 01 08 8E 08 <Checksum> 00'

```xml
7. Send the given external authenticate command to the eID Card.
'0C 82 00 00 <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08
<Checksum> 00'
• <Cryptogram> contains the encrypted terminal generated signature
```

8. The Chip Authentication mechanism MUST be performed.

```xml
9. Send the given Select Application APDU to the eID Card (selecting eID application):
'0C A4 04 0C <Lc> 87 <L87> 01 <Cryptogram> 8E 08
<Checksum> 00'
• <Cryptogram> contains the encrypted eID application-ID.
```

```xml
10. Send the given Verify APDU to the eID Card.
'8C 20 80 00 <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08
<Checksum> 00'
• <Cryptogram> contains the following encrypted data objects:
<id-DateOfBirth>
```

Expected results

1. '90 00' within a valid Secure Messaging response.

2. '90 00' within a valid Secure Messaging response.

3. '90 00' within a valid Secure Messaging response.

4. '90 00' within a valid Secure Messaging response.

5. '90 00' within a valid Secure Messaging response.

6. '<Eight bytes of random data> 90 00' within a valid Secure Messaging response.

7. '90 00' within a valid Secure Messaging response.

8. True

9. '90 00' within a valid Secure Messaging response.

<!-- page: 274 -->

10. '69 82' within a valid Secure Messaging response.

## 3.7.19 Test case EAC2_ISO7816_L_19

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_L_19</td></tr><tr><td>Purpose</td><td>Positive test with a valid terminal authentication process with rights for special functions if the DV certificate permits all special functions while the terminal certificate restricts access to one special function. DV certificate is an official domestic certificate. Special function allowed by terminal certificate is Municipality ID Verification.</td></tr><tr><td>Version</td><td>EAC2_1.03</td></tr><tr><td>Profile</td><td>eID, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed (PIN).2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 17” chapter as DV_CERT_17.&#x27;OC 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;• This DV-Certificate grants access to all eID special functions.3. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.4. Send the appropriate Terminal-Certificate as specified in the “Certificate Set 17” chapter as AT_CERT_17g.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;• This Terminal-Certificate grants access to special function“Municipality ID Verification”5. Send the given MSE: Set AT APDU to the eID Card.</td></tr></table>

<!-- page: 275 -->

<table><tr><td></td><td>&#x27;0C 22 81 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects80 &lt;L80&gt; &lt;Cryptographic Mechanism Reference&gt;83 &lt;L83&gt; &lt;Certificate Holder Reference &gt;91 &lt;L91&gt; &lt;Compressed Ephemeral Public Key&gt;67 &lt;L67&gt; &lt;Auxiliary Data&gt;• The Certificate Holder Reference stored inside the Terminal-Certificate sent in step 4 has to be used.• Auxiliary Data contains valid Municipality ID data.6. Send the given Get Challenge APDU to the eID Card.&#x27;0C 84 00 00 0D 97 01 08 8E 08 &lt;Checksum&gt; 00&#x27;7. Send the given external authenticate command to the eID Card.&#x27;0C 82 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the encrypted terminal generated signature8. The Chip Authentication mechanism MUST be performed.9. Send the given Select Application APDU to the eID Card (selecting eID application):&#x27;0C A4 04 0C &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the encrypted eID application-ID.10. Send the given Verify APDU to the eID Card.&#x27;8C 20 80 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksums&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects:&lt;id-MunicipalityID&gt;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response.2. &#x27;90 00&#x27; within a valid Secure Messaging response.3. &#x27;90 00&#x27; within a valid Secure Messaging response.4. &#x27;90 00&#x27; within a valid Secure Messaging response.5. &#x27;90 00&#x27; within a valid Secure Messaging response.6. &#x27;&lt;Eight bytes of random data&gt; 90 00&#x27; within a valid Secure Messaging response.7. &#x27;90 00&#x27; within a valid Secure Messaging response.8. True9. &#x27;90 00&#x27; within a valid Secure Messaging response.10. &#x27;90 00&#x27; within a valid Secure Messaging response.</td></tr></table>

# 3.7.20 Test case EAC2_ISO7816_L_20

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_L_20</td></tr><tr><td>Purpose</td><td>Test with a valid terminal authentication process with rights for special functions if the DV certificate permits all special functions while the terminal certificate</td></tr></table>

<!-- page: 276 -->

<table><tr><td></td><td>restricts access to one special function. DV certificate is an official domestic certificate. Special function allowed by terminal certificate is “Install Qualified Certificate” but “Municipality ID Verification” is used.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed (PIN).2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.‘0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00’• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 17” chapter as DV_CERT_17.‘0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;’• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;• This DV-Certificate grants access to all eID special functions.3. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.4. Send the appropriate Terminal-Certificate as specified in the “Certificate Set 17” chapter as AT_CERT_17d.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;• This Terminal-Certificate grants access to special function “Install Qualified Certificate”5. Send the given MSE: Set AT APDU to the eID Card.&#x27;0C 22 81 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects80 &lt;L80&gt; &lt;Cryptographic Mechanism Reference&gt;83 &lt;L83&gt; &lt;Certificate Holder Reference &gt;91 &lt;L91&gt; &lt;Compressed Ephemeral Public Key&gt;67 &lt;L67&gt; &lt;Auxiliary Data&gt;</td></tr></table>

<!-- page: 277 -->

<table><tr><td></td><td>The Certificate Holder Reference stored inside the Terminal-Certificate sent in step 4 has to be used.Auxiliary Data contains valid Municipality ID data.Send the given Get Challenge APDU to the eID Card.&#x27;OC 84 00 00 0D 97 01 08 8E 08</td></tr><tr><td></td><td>Send the given external authenticate command to the eID Card.&#x27;OC 82 00 00</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;</td></tr><tr><td></td><td>&lt;Cryptogram&gt; contains the encrypted terminal generated signature</td></tr><tr><td></td><td>The Chip Authentication mechanism MUST be performed.Send the given Select Application APDU to the eID Card (selecting eID application):&#x27;OC A4 04 0C</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;</td></tr><tr><td></td><td>&lt;Cryptogram&gt; contains the encrypted eID application-ID.</td></tr><tr><td></td><td>Send the given Verify APDU to the eID Card.&#x27;8C 20 80 00</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;</td></tr><tr><td></td><td>&lt;Cryptogram&gt; contains the following encrypted data objects:</td></tr><tr><td></td><td>&lt;id-MunicipalityID&gt;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response.2. &#x27;90 00&#x27; within a valid Secure Messaging response.3. &#x27;90 00&#x27; within a valid Secure Messaging response.4. &#x27;90 00&#x27; within a valid Secure Messaging response.5. &#x27;90 00&#x27; within a valid Secure Messaging response.6. &#x27;&lt;Eight bytes of random data&gt; 90 00&#x27; within a valid Secure Messaging response.7. &#x27;90 00&#x27; within a valid Secure Messaging response.8. True9. &#x27;90 00&#x27; within a valid Secure Messaging response.10. &#x27;69 82&#x27;. The error MUST be encoded in a valid Secure Messaging response.</td></tr></table>

# 3.7.21 Test case EAC2_ISO7816_L_21

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_L_21</td></tr><tr><td>Version</td><td>deleted in version 1.00 RC</td></tr></table>

# 3.7.22 Test case EAC2_ISO7816_L_22

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_L_22</td></tr><tr><td>Version</td><td>deleted in version 1.00 RC</td></tr></table>

<!-- page: 278 -->

# 3.7.23 Test case EAC2_ISO7816_L_23

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_L_23</td></tr><tr><td>Purpose</td><td>Positive test with a valid terminal authentication process with rights for special functions if the DV certificate permits all special functions while the terminal certificate restricts access to one special function. DV certificate is an official domestic certificate. Special function allowed by terminal certificate is “CAN allowed”.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed (using CAN).2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 17” chapter as DV_CERT_17.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;• This DV-Certificate grants access to all eID special functions.3. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.4. Send the appropriate Terminal-Certificate as specified in the “Certificate Set 17” chapter as AT_CERT_17a.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;• This Terminal-Certificate grants access to special function “CAN allowed”5. Send the given MSE: Set AT APDU to the eID Card.&#x27;0C 22 81 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;</td></tr></table>

<!-- page: 279 -->

<table><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td>[IMAGE]</td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•[IMAGE]</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td colspan="2"></td></tr><tr><td></td><td colspan="2"></td></tr><tr><td></td><td colspan="2"></td></tr><tr><td></td><td colspan="2"></td></tr><tr><td>[IMAGE]</td><td colspan="2"></td></tr><tr><td></td><td colspan="2"></td></tr><tr><td></td><td colspan="2"></td></tr><tr><td></td><td colspan="3"></td></tr><tr><td></td><td colspan="2"></td></tr><tr><td></td><td colspan="2"></td></tr><tr><td></td><td colspan="2"></td></tr><tr><td colspan="3"></td></tr><tr><td></td><td colspan="2"></td></tr><tr><td></td><td colspan="2"></td></tr><tr><td></td><td colspan="2">&lt;</td></tr></table>

# 3.7.24 Test case EAC2_ISO7816_L_24

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_L_24</td></tr><tr><td>Version</td><td>deleted in version 1.00 RC</td></tr></table>

# 3.7.25 Test case EAC2_ISO7816_L_25

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_L_25</td></tr><tr><td>Purpose</td><td>Positive test with a valid terminal authentication process with rights for special functions if the DV certificate permits all special functions while the terminal certificate restricts access to one special function. DV certificate is an official domestic certificate. Special function allowed by terminal certificate is “PIN Management”. Deactivate PIN within pin management is tested.</td></tr></table>

<!-- page: 280 -->

<table><tr><td>Version</td><td>EAC2 1.0</td></tr><tr><td>Profile</td><td>eID, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed (using PIN).2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr></table>

<!-- page: 281 -->

<table><tr><td></td><td>7. Send the given external authenticate command to the eID Card.&#x27;OC 82 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the encrypted terminal generated signature8. The Chip Authentication mechanism MUST be performed.9. Send the given Deactivate PIN APDU to the eID Card:&#x27;OC 04 10 03 &lt;Lc&gt; 8E 08 &lt;Checksum&gt; 00&#x27;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response.2. &#x27;90 00&#x27; within a valid Secure Messaging response.3. &#x27;90 00&#x27; within a valid Secure Messaging response.4. &#x27;90 00&#x27; within a valid Secure Messaging response.5. &#x27;90 00&#x27; within a valid Secure Messaging response.6. &#x27;&lt;Eight bytes of random data&gt; 90 00&#x27; within a valid Secure Messaging response.7. &#x27;90 00&#x27; within a valid Secure Messaging response.8. True9. &#x27;90 00&#x27; within a valid Secure Messaging response.</td></tr></table>

# 3.7.26 Test case EAC2_ISO7816_L_26

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_L_26</td></tr><tr><td>Purpose</td><td>Positive test with a valid terminal authentication process with rights for special functions if the DV certificate permits all special functions while the terminal certificate restricts access to one special function. DV certificate is an official domestic certificate. Special function allowed by terminal certificate is “PIN Management”. Activate PIN within pin management is tested.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, TA2</td></tr><tr><td>Preconditions</td><td>PIN MUST have been deactivated (see Test case EAC2_ISO7816_L_25).The PACE mechanism MUST have been performed (using CAN).All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>Send the given MSE: Set DST APDU to the eID Card.‘0C 22 81 B6</td></tr><tr><td></td><td>&lt;Checksum&gt; 00’-&lt;Cryptogram&gt; contains the following encrypted data objects83</td></tr><tr><td></td><td>&lt;Certification Authority Reference&gt;The Certification Authority Reference MUST be used as returned by the PACE mechanism.Send the appropriate DV-Certificate as specified in the “Certificate Set 17” chapter as DV_CERT_17.‘0C 2A 00 BE</td></tr><tr><td></td><td>&lt;Checksum&gt;</td></tr><tr><td></td><td>-&lt;Cryptogram&gt; contains the following encrypted data objects7F 4E</td></tr><tr><td></td><td>5F 37</td></tr></table>

<!-- page: 282 -->

<table><tr><td></td><td>This DV-Certificate grants access to all eID special functions.Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;&#x27;&#x27;&#x27;&#x27;&#x27;&#x27;&#x27;&#x27;&#x27;0 &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.Send the appropriate Terminal-Certificate as specified in the &quot;Certificate Set 17&quot; chapter as AT_CERT_17b.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; &lt;Le&gt;&#x27;&#x27;&#x27;&#x27;&#x27;&#x27;&#x27;&#x27;&#x27;&#cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;This Terminal-Certificate grants access to special function “PIN Management”Send the given MSE: Set AT APDU to the eID Card.&#x27;0C 22 81 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; 00&#x27;&#x27;&#x27;&#x27;&#x27;&#x27;&#x27;&#x27;&#x27;&#x27;0Cryptogram&gt; contains the following encrypted data objects80 &lt;L80&gt; &lt;Cryptographic Mechanism Reference&gt;83 &lt;L83&gt; &lt;Certificate Holder Reference&gt;91 &lt;L91&gt; &lt;Compressed Ephemeral Public Key&gt;The Certificate Holder Reference stored inside the Terminal-Certificate sent in step 4 has to be used.Send the given Get Challenge APDU to the eID Card.&#x27;0C 84 00 00 0D 97 01 08 8E 08 &lt;Checksum&gt; 00&#x27;Send the given external authenticate command to the eID Card.&#x27;0C 82 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; 00&#x27;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response.2. &#x27;90 00&#x27; within a valid Secure Messaging response.3. &#x27;90 00&#x27; within a valid Secure Messaging response.4. &#x27;90 00&#x27; within a valid Secure Messaging response.5. &#x27;90 00&#x27; within a valid Secure Messaging response.6. &#x27;&lt;Eight bytes of random data&gt; 90 00&#x27; within a valid Secure Messaging response.7. &#x27;90 00&#x27; within a valid Secure Messaging response.8. True9. &#x27;90 00&#x27; within a valid Secure Messaging response.</td></tr></table>

<!-- page: 283 -->

# 3.7.27 Test case EAC2_ISO7816_L_27

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_L_27</td></tr><tr><td>Purpose</td><td>Test with a valid terminal authentication process with rights for special functions if the DV certificate permits all special functions while the terminal certificate restricts access to one special function. DV certificate is an official domestic certificate. Special function allowed by terminal certificate is “Install Qualified Certificate” but “PIN Management” is used.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed (using PIN).2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 17” chapter as DV_CERT_17.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;• This DV-Certificate grants access to all eID special functions.3. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.4. Send the appropriate Terminal-Certificate as specified in the “Certificate Set 17” chapter as AT_CERT_17d.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;• This Terminal-Certificate grants access to special function “Install Qualified Certificate”5. Send the given MSE: Set AT APDU to the eID Card.&#x27;0C 22 81 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;</td></tr></table>

<!-- page: 284 -->

<table><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td>[IMAGE]</td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•[IMAGE]</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>•</td><td></td></tr><tr><td></td><td colspan="2">Test case EAC2_ISO7816_L_28</td></tr></table>

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_L_28</td></tr><tr><td>Purpose</td><td>Test with a valid terminal authentication process with rights for special functions if the DV certificate permits all special functions while the terminal certificate restricts access to one special function. DV certificate is an official domestic certificate. Special function allowed by terminal certificate is “Install Qualified Certificate” but “PIN Management” is used.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed (using PIN).2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6</td></tr></table>

<!-- page: 285 -->

<table><tr><td></td><td>the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 17” chapter as DV_CERT_17.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;• This DV-Certificate grants access to all eID special functions.3. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.4. Send the appropriate Terminal-Certificate as specified in the “Certificate Set 17” chapter as AT_CERT_17d.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;• This Terminal-Certificate grants access to special function “Install Qualified Certificate”5. Send the given MSE: Set AT APDU to the eID Card.&#x27;0C 22 81 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects80 &lt;L80&gt; &lt;Cryptographic Mechanism Reference&gt;83 &lt;L83&gt; &lt;Certificate Holder Reference&gt;91 &lt;L91&gt; &lt;Compressed Ephemeral Public Key&gt;• The Certificate Holder Reference stored inside the Terminal-Certificate sent in step 4 has to be used.6. Send the given Get Challenge APDU to the eID Card.&#x27;0C 84 00 00 0D 97 01 08 8E 08 &lt;Checksum&gt; 00&#x27;7. Send the given external authenticate command to the eID Card.&#x27;0C 82 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the encrypted terminal generated signature8. The Chip Authentication mechanism MUST be performed.9. Send the given Deactivate PIN APDU to the eID Card:&#x27;0C 04 10 03 &lt;Lc&gt; 8E 08 &lt;Checksum&gt; 00&#x27;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response.2. &#x27;90 00&#x27; within a valid Secure Messaging response.3. &#x27;90 00&#x27; within a valid Secure Messaging response.</td></tr></table>

<!-- page: 286 -->

<table><tr><td></td><td>4. &#x27;90 00&#x27; within a valid Secure Messaging response.5. &#x27;90 00&#x27; within a valid Secure Messaging response.6. &#x27;&lt;Eight bytes of random data&gt; 90 00&#x27; within a valid Secure Messaging response.7. &#x27;90 00&#x27; within a valid Secure Messaging response.8. True9. &#x27;69 82&#x27;. The error MUST be encoded in a valid Secure Messaging response.</td></tr></table>

# 3.7.29 Test case EAC2_ISO7816_L_29

Deleted in version 1.1

# 3.7.30 Test case EAC2_ISO7816_L_30

Deleted in version 1.1

# 3.7.31 Test case EAC2_ISO7816_L_31

Deleted in version 1.1

# 3.7.32 Test case EAC2_ISO7816_L_32

Deleted in version 1.1

# 3.7.33 Test case EAC2_ISO7816_L_33

Deleted in version 1.1

# 3.7.34 Test case EAC2_ISO7816_L_34

Deleted in version 1.1

# 3.7.35 Test case EAC2_ISO7816_L_35

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_L_35</td></tr><tr><td>Purpose</td><td>Positive test with a valid terminal authentication process with access permission for DG 3 if the DV certificate permits access to DG 3 and DG 4 while the IS certificate enables only the access to DG 3. It is tested that RFU bits are ignored.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>ePassport, TA2, DG3</td></tr><tr><td>Preconditions</td><td>1. The PACE (MRZ) mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.</td></tr></table>

<!-- page: 287 -->

```xml
'0C 22 81 B6 <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08 <Checksum> 00'
```

- <Cryptogram> contains the following encrypted data objects 83 <L$_{83}$> <Certification Authority Reference>

- The Certification Authority Reference MUST be used as returned by the PACE mechanism.

2. Send the appropriate DV-Certificate as specified in the “Certificate Set 3” chapter as DV_CERT_3a.

```xml
'0C 2A 00 BE <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08 <Checksum> <Le>'
```

```xml
- <Cryptogram> contains the following encrypted data objects
7F 4E <L$_{7F4E}$> <certificate body>
5F 37 <L$_{5F37}$> <certificate signature>
```

- This DV-Certificate grants access to data group 3 and 4 and has all RFU bits set to 1.

3. Send the given MSE: Set DST APDU to the eID Card.

```xml
'0C 22 81 B6 <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08 <Checksum> 00'
```

- <Cryptogram> contains the following encrypted data objects 83 <L$_{83}$> <Certification Authority Reference>

- The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.

4. Send the appropriate IS-Certificate as specified in the “Certificate Set 3” chapter as IS_CERT_3c.

```xml
'0C 2A 00 BE <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08 <Checksum> <Le>'
```

```xml
- <Cryptogram> contains the following encrypted data objects
7F 4E <L$_{7F4E}$> <certificate body>
5F 37 <L$_{5F37}$> <certificate signature>
```

- This IS-Certificate grants only access to data group 3 and has all RFU bits set to 1.

5. Send the given MSE: Set AT APDU to the eID Card.

```xml
'0C 22 81 A4 <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08 <Checksum> 00'
```

```xml
- <Cryptogram> contains the following encrypted data objects
80 <L$_{80}$> <Cryptographic Mechanism Reference>
83 <L$_{83}$> <Certificate Holder Reference>
91 <L$_{91}$> <Compressed Ephemeral Public Key>
```

- The Certificate Holder Reference stored inside the IS-Certificate sent in step 4 has to be used.

6. Send the given Get Challenge APDU to the eID Card.

'0C 84 00 00 0D 97 01 08 8E 08 <Checksum> 00'

7. Send the given external authenticate command to the eID Card.

```xml
'0C 82 00 00 <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08 <Checksum> <Le>'
```

- <Cryptogram> contains the encrypted terminal generated signature created with the private key of IS_KEY_03.

<!-- page: 288 -->

<table><tr><td></td><td>8. The Chip Authentication mechanism MUST be performed.9. Send the given Select Application APDU to the eID Card (selecting ePassport application):&#x27;0C A4 04 0C &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the encrypted ePassport application-ID.10. Send the given Read Binary (with SFI) command to the eID Card, to verify the access to the data group 3 has been granted.&#x27;0C B0 83 00 0D 97 01 01 8E 08 &lt;Checksum&gt; 00&#x27;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response.2. &#x27;90 00&#x27; within a valid Secure Messaging response.3. &#x27;90 00&#x27; within a valid Secure Messaging response.4. &#x27;90 00&#x27; within a valid Secure Messaging response.5. &#x27;90 00&#x27; within a valid Secure Messaging response.6. &#x27;&lt;Eight bytes of random data&gt; 90 00&#x27; within a valid Secure Messaging response.7. &#x27;90 00&#x27; within a valid Secure Messaging response.8. true9. &#x27;90 00&#x27; within a valid Secure Messaging response.10. &#x27;&lt;first byte of data group 3 content data&gt; 90 00&#x27; within a valid Secure Messaging response.</td></tr></table>

# 3.7.36 Test case EAC2_ISO7816_L_36

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_L_36</td></tr><tr><td>Purpose</td><td>Positive test with a valid terminal authentication process with read access permission for DG 1 if the DV certificate permits read access to all DGs while the terminal certificate restricts access to DG 1. DV certificate is an official domestic certificate. It is tested that RFU bits are ignored.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, TA2, DG1</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed (CAN).2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr></table>

<!-- page: 289 -->

7F 4E <L$ _{7F4E} $> <certificate body>
5F 37 <L$ _{5F37} $> <certificate signature>

- This DV-Certificate grants read access to all data groups and has all RFU bits set to 1.

3. Send the given MSE: Set DST APDU to the eID Card.

```xml
'0C 22 81 B6 <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08 <Checksum> 00'
```

- <Cryptogram> contains the following encrypted data objects 83 <L$_{83}$> <Certification Authority Reference>

- The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.

4. Send the appropriate Terminal-Certificate as specified in the “Certificate Set 19” chapter as AT CERT_19w.

```xml
'0C 2A 00 BE <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08 <Checksum> <Le>'
```

- <Cryptogram> contains the following encrypted data objects
7F 4E <L$_{7F4E}$> <certificate body>
5F 37 <L$_{5F37}$> <certificate signature>

- This Terminal-Certificate grants access to data group 1 and has all RFU bits set to 1.

5. Send the given MSE: Set AT APDU to the eID Card.

'0C 22 81 A4 <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08 <Checksum> 00'

- <Cryptogram> contains the following encrypted data objects
80 <L$_{80}$> <Cryptographic Mechanism Reference>
83 <L$_{83}$> <Certificate Holder Reference>
91 <L$_{91}$> <Compressed Ephemeral Public Key>

- The Certificate Holder Reference stored inside the Terminal-Certificate sent in step 4 has to be used.

6. Send the given Get Challenge APDU to the eID Card.

'0C 84 00 00 0D 97 01 08 8E 08 <Checksum> 00'

7. Send the given external authenticate command to the eID Card.

'0C 82 00 00 <Lc> 87 <L$_{87}> 01 <Cryptogram> 8E 08 <Checksum> 00'

- <Cryptogram> contains the encrypted terminal generated signature

8. The Chip Authentication mechanism MUST be performed.

9. Send the given Select Application APDU to the eID Card (selecting eID application):

'0C A4 04 0C <Lc> 87 <L87> 01 <Cryptogram> 8E 08 <Checksum> 00'

- <Cryptogram> contains the encrypted eID application-ID.

10. Send the given Read Binary (with SFI) command to the eID Card, to verify the read access to the selected data group has been granted.

'0C B0 81 00 0D 97 01 01 8E 08 <Checksum> 00'

Expected results

1. '90 00' within a valid Secure Messaging response.

2. '90 00' within a valid Secure Messaging response.

<!-- page: 290 -->

<table><tr><td></td><td>3. &#x27;90 00&#x27; within a valid Secure Messaging response.4. &#x27;90 00&#x27; within a valid Secure Messaging response.5. &#x27;90 00&#x27; within a valid Secure Messaging response.6. &#x27;&lt;Eight bytes of random data&gt; 90 00&#x27; within a valid Secure Messaging response.7. &#x27;90 00&#x27; within a valid Secure Messaging response.8. True9. &#x27;90 00&#x27; within a valid Secure Messaging response.10. &#x27;&lt;first byte of data group content data&gt; 90 00&#x27; within a valid Secure Messaging response.</td></tr></table>

# 3.7.37 Test case EAC2_ISO7816_L_37

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_L_37</td></tr><tr><td>Purpose</td><td>Positive test with a valid terminal authentication process. The DV certificate permits all special functions while the terminal certificate restricts access to one special function. The DV certificate is an official domestic certificate. The special function allowed by terminal certificate is “Privileged Terminal”.</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Profile</td><td>eID, TA2, CS</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed (CAN).2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.‘0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00’• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 17” chapter as DV_CERT_17.‘0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;’• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;• This DV-Certificate grants access to all eID special functions.3. Send the given MSE: Set DST APDU to the eID Card.‘0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00’• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.4. Send the appropriate Terminal-Certificate as specified in the “Certificate</td></tr></table>

<!-- page: 291 -->

<table><tr><td></td><td>Set 17” chapter as AT_CERT_17h.&#x27;0C 2A 00 BE</td></tr><tr><td></td><td>&lt;Checksum&gt;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&lt;Checksum&gt;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•0</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&lt;Checksum&gt;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>&quot;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td></tr></table>

# 3.8 Unit EAC2_ISO7816_M Update mechanism

This unit contains all test cases, which update the chip's persistent memory. Therefore these tests can be performed only once with a combination of a distinct sample and set of certificates. To reproduce this test unit, a new set with future certificate dates has to be created or a different test object has to be used. Also, this unit should be performed from first to last test case in the given order.

<!-- page: 292 -->

The following diagram shows the movement of the chip's current date (arrow at top) and the trust points (bars) for ePassport and eID (moved by link certificates). Note: Test cases M_6 and M_8 do not change the chip's persistent memory.

![Figure](images/image_000002_8016824b95ef80da.png)

## 3.8.1 Test case EAC2_ISO7816_M_1

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_M_1</td></tr><tr><td>Purpose</td><td>Test the “Current Date” update mechanism with a new domestic IS certificate. This test works with IS trust points.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed as IS using CAN.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.‘0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00’• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 6” as DV_CERT_6‘0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;’• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;• The DV certificate is marked as a domestic certificate3. Send the given MSE: Set DST APDU to the eID Card.‘0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.4. Send the appropriate IS-Certificate as specified in the “Certificate Set 6”</td></tr></table>

<!-- page: 293 -->

```xml
as IS_CERT_6a.
'0C 2A 00 BE <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08
<Checksum> <Le>'
```

```xml
- <Cryptogram> contains the following encrypted data objects
7F 4E <L$_{F4E}$> <certificate body>
5F 37 <L$_{5F37}$> <certificate signature>
```

- This certificate has an advanced effective date. Since the DV certificate was marked as a domestic one, the chip MUST update the current date.

- Reset the chip after this step and restore the preconditions for this test case before the next step is performed.

5. Send the given MSE: Set DST APDU to the eID Card.

```xml
'0C 22 81 B6 <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08 <Checksum> 00'
```

- <Cryptogram> contains the following encrypted data objects
83 <L$_{83}$> <Certification Authority Reference>

- The Certification Authority Reference MUST be used as returned by the PACE mechanism.

6. Send the appropriate DV-Certificate as specified in the “Certificate Set 6” as DV_CERT_6

```xml
'0C 2A 00 BE <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08 <Checksum> <Le>'
```

```xml
- <Cryptogram> contains the following encrypted data objects
7F 4E <L$_{F4E}$> <certificate body>
5F 37 <L$_{5F37}$> <certificate signature>
```

• The DV certificate is marked as a domestic certificate

7. Send the given MSE: Set DST APDU to the eID Card.

```xml
'0C 22 81 B6 <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08 <Checksum> 00'
```

- <Cryptogram> contains the following encrypted data objects 83 <L$_{83}$> <Certification Authority Reference>

- The Certificate Holder Reference stored inside the DV-Certificate sent in step 6 has to be used.

8. Send the appropriate IS-Certificate as specified in the “Certificate Set 6” as IS_CERT_6b.

```xml
'0C 2A 00 BE <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08 <Checksum> <Le>'
```

```xml
- <Cryptogram> contains the following encrypted data objects
7F 4E <L$_{F4E}$> <certificate body>
5F 37 <L$_{5F37}$> <certificate signature>
```

- This certificate has an expiry date BEFORE the effective of the IS certificate used in step 4. Therefore this certificate MUST be rejected.

Expected results

1. '90 00' within a valid Secure Messaging response.

2. '90 00' within a valid Secure Messaging response..

3. '90 00' within a valid Secure Messaging response..

4. '90 00' within a valid Secure Messaging response..

<!-- page: 294 -->

<table><tr><td></td><td>5. &#x27;90 00&#x27; within a valid Secure Messaging response..6. &#x27;90 00&#x27; within a valid Secure Messaging response..7. &#x27;90 00&#x27; within a valid Secure Messaging response..8. Checking error or &#x27;6300&#x27; within a valid Secure Messaging response. This certificate MUST no longer be valid, since the current date of the chip has been updated.</td></tr></table>

# 3.8.2 Test case EAC2_ISO7816_M_2

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_M_2</td></tr><tr><td>Purpose</td><td>Test the “Current Date” update mechanism with a new DV certificate. This test works with IS trust points.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed as IS using CAN.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 6” as DV_CERT_6a&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt;&lt;Le&gt;’• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;• The DV certificate has an advanced effective date beyond the expiration date of DV_CERT_6• Reset the chip after this step and restore the preconditions for this test case before the next step is performed.3. Send the given MSE: Set DST APDU to the eID Card.‘0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be used as returned by the PACE mechanism.4. Send the appropriate DV-Certificate as specified in the “Certificate Set 6” as DV_CERT_6.‘0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;’</td></tr></table>

<!-- page: 295 -->

<table><tr><td></td><td>•</td><td></td></tr><tr><td>Expected results</td><td>1.</td><td>‘90 00’ within a valid Secure Messaging response.2.</td></tr><tr><td></td><td>3.</td><td>‘90 00’ within a valid Secure Messaging response.4.</td></tr><tr><td></td><td>4.</td><td>Checking error or ‘6300’ within a valid Secure Messaging response. This certificate MUST no longer be valid, since the current date of the chip has been updated.</td></tr></table>

# 3.8.3 Test case EAC2_ISO7816_M_3

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_M_3</td></tr><tr><td>Purpose</td><td>Test the “Trust Point” update mechanism with a new link certificate. This test changes the IS trust points.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed as IS using CAN.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.‘0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00’• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate link certificate as specified in the “Certificate Set 7” as LINK_CERT_7. The ePassport MUST update the trust point with this new certificate.‘0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;’• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;3. Power down the field or remove the passport from the reader, so that the chip looses all temporary information. This is done to prove, that the new trust point has been stored in persistent memory. Power up the chip again and perform PACE again and verify that the new trust point is at the first position (i.e. DO87) and the previous one has been moved to the second position (i.e. DO88).4. Send the given MSE: Set DST APDU to the eID Card.‘0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00’• &lt;Cryptogram&gt; contains the following encrypted data objects</td></tr></table>

<!-- page: 296 -->

83 <L$ _{83} $> <Certification Authority Reference>

- The Certification Authority Reference MUST be the trust point received in DO 88 as returned by the PACE mechanism.

5. Send the appropriate DV-Certificate as specified in the “Certificate Set 7” as DV_CERT_7a.

```xml
`\0C 2A 00 BE <Lc> 87 <L$_{87}> 01 <Cryptogram> 8E 08 <Checksum> <Le>`
```

- <Cryptogram> contains the following encrypted data objects
7F 4E <L$_{7F4E}$> <certificate body>
5F 37 <L$_{5F37}$> <certificate signature>

- Since the previous trust point is still valid, the certificate MUST be verified successfully.

- Reset the chip after this step and restore the preconditions for this test case before the next step is performed.

6. Send the given MSE: Set DST APDU to the eID Card.

```xml
`\0C 22 81 B6 <Lc> 87 <L$_{87}> 01 <Cryptogram> 8E 08 <Checksum> 00'
```

- <Cryptogram> contains the following encrypted data objects 83 <L$_{83}$> <Certification Authority Reference>

- The Certification Authority Reference MUST be the trust point received in DO 87 as returned by the PACE mechanism.

7. Send the appropriate DV-Certificate as specified in the “Certificate Set 7” as DV_CERT_7b.

`\0C 2A 00 BE <Lc> 87 <L$_{87}> 01 <Cryptogram> 8E 08 <Checksum> <Le>'

- <Cryptogram> contains the following encrypted data objects
7F 4E <L$_{7F4E}$> <certificate body>
5F 37 <L$_{5F37}$> <certificate signature>

- Since the effective date of this certificate is after the expiration date of the original trust point, the chip MUST update the current date and MUST also disable the original trust point for DV certificate verification.

- Reset the chip after this step and restore the preconditions for this test case before the next step is performed.

8. Send the given MSE: Set DST APDU to the eID Card.

```xml
`\0C 22 81 B6 <Lc> 87 <L$_{87}> 01 <Cryptogram> 8E 08 <Checksum> 00'
```

- <Cryptogram> contains the following encrypted data objects 83 <L$_{83}$> <Certification Authority Reference>

• Use the original Certification Authority Reference (same as in step 4).

9. Send the appropriate DV-Certificate as specified in the “Certificate Set 7” as DV_CERT_7a.

`\0C 2A 00 BE <Lc> 87 <L$_{87}> 01 <Cryptogram> 8E 08 <Checksum> <Le>'

- <Cryptogram> contains the following encrypted data objects

7F 4E <L$_{7F4E}$> <certificate body>

5F 37 <L$_{5F37}$> <certificate signature>

<!-- page: 297 -->

<table><tr><td></td><td>• Since the trust point has been disabled for DV certificate verification, the certificate verification MUST fail.</td></tr><tr><td>Expected results</td><td>1. ’90 00’ within a valid Secure Messaging response.2. ’90 00’ within a valid Secure Messaging response.3. true4. ’90 00’ within a valid Secure Messaging response.5. ’90 00’ within a valid Secure Messaging response.6. ’90 00’ within a valid Secure Messaging response.7. ’90 00’ within a valid Secure Messaging response.8. ’90 00’ or checking error within a valid Secure Messaging response.9. Checking error or ‘6300’ within a valid Secure Messaging response.. This certificate MUST no longer be valid, since the current date of the chip has been updated.</td></tr></table>

# 3.8.4 Test case EAC2_ISO7816_M_4

Before performing this test case, validate, that the trust point has successfully been updated in test case EAC2_ISO7816_M_3.

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_M_4</td></tr><tr><td>Purpose</td><td>Test the “Trust Point” update mechanism with two link certificates. This test changes the IS trust points.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>TA2</td></tr><tr><td>Preconditions</td><td>The PACE mechanism MUST have been performed as IS using CAN.All APDUs are sent as valid SecureMessaging APDUs.This test case can only be done AFTER EAC2_ISO7816_M_3 has been performed.</td></tr><tr><td>Test scenario</td><td>Send the given MSE: Set DST APDU to the eID Card.`0C 22 81 B6</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;</td></tr><tr><td></td><td>&lt;Cryptogram&gt; contains the following encrypted data objects83</td></tr><tr><td></td><td>&lt;Certification Authority Reference&gt;</td></tr><tr><td></td><td>The Certification Authority Reference MUST be the trust point received in DO 87 as read returned by the PACE mechanism.Send the appropriate link certificate as specified in the “Certificate Set 8” as LINK_CERT_8. The ePassport MUST update the trust point with this new certificate.`0C 2A 00 BE</td></tr><tr><td></td><td>&lt;Checksum&gt;</td></tr><tr><td></td><td>&lt;Cryptogram&gt; contains the following encrypted data objects7F 4E</td></tr><tr><td></td><td>&lt;Certificate body&gt;</td></tr><tr><td></td><td>5F 37</td></tr><tr><td></td><td>Send the given MSE: Set DST APDU to the eID Card.`0C 22 81 B6</td></tr></table>

<!-- page: 298 -->

```xml
<Checksum> 00'
- <Cryptogram> contains the following encrypted data objects
83 <L$_{83}$> <certificate reference>
- The Certification Authority Reference MUST be used as specified in the Link certificate used in step 2.
```

```xml
4. Send the appropriate link certificate as specified in the "Certificate Set 9" as "LINK_CERT_9". The ePassport MUST update the trust point with this new certificate.
'0C 2A 00 BE <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08 <Checksum> <Le>'
- <Cryptogram> contains the following encrypted data objects
7F 4E <L$_{7F4E}$> <certificate body>
5F 37 <L$_{5F37}$> <certificate signature>
```

5. Send the given MSE: Set DST APDU to the eID Card.

```xml
'0C 22 81 B6 <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08 <Checksum> 00'
```

- <Cryptogram> contains the following encrypted data objects 83 <L$_{83}$> <Certification Authority Reference>

- The Certification Authority Reference MUST be used as specified in the second Link certificate used in step 4.

6. Send the appropriate DV-Certificate as specified in the “Certificate Set 9” as DV_CERT_9.

```xml
'0C 2A 00 BE <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08
<Checksum> <Le>'
• <Cryptogram> contains the following encrypted data objects
7F 4E <L$_{7F4E}$> <certificate body>
5F 37 <L$_{5F37}$> <certificate signature>
```

7. Power off the chip, perform PACE again and verify the trust points returned by the PACE mechanism. Both new trust points must be present. The previous trust point from the LINK_CERT_7_MUST be gone.

Expected results

1. '90 00' within a valid Secure Messaging response.

2. '90 00' within a valid Secure Messaging response.

3. '90 00' within a valid Secure Messaging response.

4. '90 00' within a valid Secure Messaging response.

5. '90 00' within a valid Secure Messaging response.

6. '90 00' within a valid Secure Messaging response.

7. true

## 3.8.5 Test case EAC2_ISO7816_M_5

Before performing this test case, validate, that the trust point has successfully been updated in test cases EAC2_ISO7816_M_3 and EAC2_ISO7816_M_4.

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_M_5</td></tr><tr><td>Purpose</td><td>Test the transition CVCA ⇒ CVCA ⇒ IS. This test changes the IS trust points.</td></tr></table>

<!-- page: 299 -->

<table><tr><td>Version</td><td>EAC2 1.0</td></tr><tr><td>Profile</td><td>TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed as IS using CAN.2. All APDUs are sent as valid SecureMessaging APDUs.3. This test case can only be done AFTER EAC2_ISO7816_M_4 has been performed.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be used as returned by the PACE mechanism (Primary trust point, i.e. D087).2. Send the appropriate CA-Certificate as specified in the “Certificate Set 11” chapter as LINK_CERT_11b.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;3. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certificate Holder Reference stored inside the new CVCA-Certificate sent in step 2 has to be used.4. Send the appropriate IS-Certificate as specified in the “Certificate Set 11” chapter as IS_CERT_11c.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;LfF4E&gt; &lt;certificate body&gt;5F 37 &lt;LfF37&gt; &lt;certificate signature&gt;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response.2. &#x27;90 00&#x27; within a valid Secure Messaging response.3. &#x27;90 00&#x27; within a valid Secure Messaging response.4. Checking error or &#x27;63 00&#x27; in a SM response</td></tr></table>

# 3.8.6 Test case EAC2_ISO7816_M_6

Before performing this test case, validate, that the trust point has successfully been updated in test case EAC2_ISO7816_M_3.

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_M_6</td></tr></table>

<!-- page: 300 -->

<table><tr><td>Purpose</td><td>Test the “Trust Point” update mechanism dependency to other applications, i. e. all applications share the same current date, but have different trust points. This test works with AT trust points.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, TA2</td></tr><tr><td>Preconditions</td><td>1. Validate that EAC2_ISO7816_M_3 has been performed successfully2. The PACE mechanism MUST have been performed as AT using CAN.3. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L87&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be used as returned by the PACE mechanism (Primary trust point, i.e. DO87).2. Send the appropriate DV-Certificate as specified in the “Certificate Set 17” chapter as DV_CERT_17.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response.2. some OS dependent error within a valid Secure Messaging response.</td></tr></table>

# 3.8.7 Test case EAC2_ISO7816_M_7

Before performing this test case, validate, that the trust point has successfully been updated in test cases EAC2_ISO7816_M_3, EAC2_ISO7816_M_4 and EAC2_ISO7816_M_5.

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_M_7</td></tr><tr><td>Purpose</td><td>Test the “Trust Point” update mechanism with two link certificates. This test changes the AT trust points.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, TA2</td></tr><tr><td>Preconditions</td><td>1. Validate that EAC2_ISO7816_M_3, EAC2_ISO7816_M_4 and EAC2_ISO7816_M_5 have been performed successfully2. The PACE mechanism MUST have been performed as AT using CAN.3. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6</td></tr></table>

<!-- page: 301 -->

- The Certification Authority Reference MUST be used as returned by the PACE mechanism (Primary trust point, i.e. DO87).

2. Send the appropriate link certificate as specified in the “Certificate Set 23” as LINK_CERT_23a. The eID Card MUST update the trust point with this new certificate.

```xml
`\0C 2A 00 BE <Lc> 87 <L$_{87}> 01 <Cryptogram> 8E 08 <Checksum> 00'
* <Cryptogram> contains the following encrypted data objects
7F 4E <L$_{7F4E}> <certificate body>
5F 37 <L$_{5F37}> <certificate signature>
```

3. Power down the field or remove the passport from the reader, so that the chip looses all temporary information. This is done to prove, that the new trust point has been stored in persistent memory. Power up the chip again and perform PACE again and verify that the new trust point is at the first position and the previous one has been moved to the second position

4. Send the given MSE: Set DST APDU to the eID Card.

```xml
`\0C 22 81 B6 <Lc> 87 <L$_{87}> 01 <Cryptogram> 8E 08 <Checksum> 00'
```

- <Cryptogram> contains the following encrypted data objects
83 <L$_{83}$> <Certification Authority Reference>

- The Certification Authority Reference MUST be the trust point received in DO 87 as returned by the PACE mechanism.

5. Send the appropriate link certificate as specified in the “Certificate Set 23” as LINK_CERT_23b. The eID Card MUST update the trust point with this new certificate.

```xml
`\0C 2A 00 BE <Lc> 87 <L$_{87}> 01 <Cryptogram> 8E 08 <Checksum> 00'
```

- <Cryptogram> contains the following encrypted data objects
7F 4E <L$_{F4E}$> <certificate body>
5F 37 <L$_{5F37}$> <certificate signature>

6. Power down the field or remove the passport from the reader, so that the chip looses all temporary information. This is done to prove, that the new trust point has been stored in persistent memory. Power up the chip again and perform PACE again and verify that the new trust point is at the first position and the previous one has been moved to the second position

7. Send the given MSE: Set DST APDU to the eID Card.

```xml
`\0C 22 81 B6 <Lc> 87 <L$_{87}> 01 <Cryptogram> 8E 08 <Checksum> 00'
```

- <Cryptogram> contains the following encrypted data objects 83 <L$_{83}$> <Certification Authority Reference>

- The Certification Authority Reference MUST be the trust point received in DO 87 as returned by the PACE mechanism.

8. Send the appropriate DV-Certificate as specified in the “Certificate Set 23” as DV_CERT_23.

```xml
`\0C 2A 00 BE <Lc> 87 <L$_{87}> 01 <Cryptogram> 8E 08 <Checksum> 00'
```

- <Cryptogram> contains the following encrypted data objects 7F 4E <L$_{7F4E}$> <certificate body>

<!-- page: 302 -->

<table><tr><td></td><td>5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;Since the trust point is still valid, the certificate MUST be verified successfully.</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response.2. &#x27;90 00&#x27; within a valid Secure Messaging response.3. true4. &#x27;90 00&#x27; within a valid Secure Messaging response.5. &#x27;90 00&#x27; within a valid Secure Messaging response.6. true7. &#x27;90 00&#x27; within a valid Secure Messaging response.8. &#x27;90 00&#x27; within a valid Secure Messaging response.</td></tr></table>

# 3.8.8 Test case EAC2_ISO7816_M_8

Before performing this test case, validate that the trust points have successfully been updated in test cases EAC2_ISO7816_M_3, EAC2_ISO7816_M_4, EAC2_ISO7816_M_5 and EAC2_ISO7816_M_7

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_M_8</td></tr><tr><td>Purpose</td><td>Test the “Trust Point” update mechanism independence to other applications. The IS trust points MUST NOT be affected by AT trust point updates. This test works with IS trust points.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>TA2</td></tr><tr><td>Preconditions</td><td>1. Validate that EAC2_ISO7816_M_3, EAC2_ISO7816_M_4, EAC2_ISO7816_M_5 and EAC2_ISO7816_M_7 have been performed successfully2. The PACE mechanism MUST have been performed as IS using CAN.3. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.‘0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00’• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be the trust point received in DO 87 as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 11” as DV_CERT_11d.‘0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; 00’• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;</td></tr><tr><td>Expected results</td><td>1. ’90 00’ within a valid Secure Messaging response.2. ’90 00’ within a valid Secure Messaging response.</td></tr></table>

<!-- page: 303 -->

# 3.9 Unit test EAC2_ISO7816_N – Migration policies

This unit covers all tests about the migration policies. This mechanism is used for the import of new CVCA key with new TA algorithm in post issuance phase.

The purpose of this unit is to ensure the migration policy(ies) claimed by the manufacturer can be implemented. This unit has to be performed once for each possible migration scenario and trust point indicated by the passport provider. After the algorithm has been updated, the full test specification has to be repeated based on this new algorithm.

## 3.9.1 Test case EAC2_ISO7816_N_1

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_N_1</td></tr><tr><td>Purpose</td><td>Test of the TA mechanism migration according to the manufacturer&#x27;s implementation statement. Replacement of the IS trust point.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>TA2, MIG</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All APDUs are sent as valid SecureMessaging APDUs.3. This test case can only be done AFTER EAC2_ISO7816_M_5 has been performed.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr></table>

<!-- page: 304 -->

<table><tr><td></td><td>&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;5. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be used as specified in the DV Certificate used in step 4.6. Send the appropriate IS-Certificate as specified in the “Certificate Set 13” as IS_CERT_13&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;LfF4E&gt; &lt;certificate body&gt;5F 37 &lt;LfF37&gt; &lt;certificate signature&gt;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response.2. &#x27;90 00&#x27; within a valid Secure Messaging response.3. &#x27;90 00&#x27; within a valid Secure Messaging response.4. &#x27;90 00&#x27; within a valid Secure Messaging response.5. &#x27;90 00&#x27; within a valid Secure Messaging response.6. &#x27;90 00&#x27; within a valid Secure Messaging response.</td></tr></table>

# 3.9.2 Test case EAC2_ISO7816_N_2

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_N_2</td></tr><tr><td>Purpose</td><td>Test of the TA mechanism migration according to the manufacturer&#x27;s implementation statement. Replacement of the AT trust point</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>TA2, MIG</td></tr><tr><td>Preconditions</td><td>Analog to EAC2_ISO7816_N_1, but with IS certificate chain</td></tr><tr><td>Test scenario</td><td>Analog to EAC2_ISO7816_N_1, but with IS certificate chain</td></tr><tr><td>Expected results</td><td>Analog to EAC2_ISO7816_N_1</td></tr></table>

# 3.10 Unit EAC2_ISO7816_O Effective Access Conditions with PACE CHAT Restrictions

This Unit extends Unit EAC2_ISO7816_L Effective Access Conditions. Most of the tests are repeated here, but the access is restricted by the CHAT submitted within the PACE mechanism.

<!-- page: 305 -->

# 3.10.1 Test case EAC2_ISO7816_O_1

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_O_1</td></tr><tr><td>Purpose</td><td>Test with a valid terminal authentication process with access permission for DG 3 if the DV certificate permits access to DG 3 and DG 4 while the IS certificate enables only the access to DG 3 but CHAT forbids access to DG3.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>ePassport, TA2, DG3</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using CAN. The following CHAT MUST be used: ‘02’2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.‘0C 22 81 B6</td></tr><tr><td></td><td>&lt;Checksum&gt; 00’•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td rowspan="2">Send the appropriate DV-Certificate as specified in the “Certificate Set 3” chapter as DV_CERT_3.‘0C 2A 00 BE</td></tr><tr><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr></table>

<!-- page: 306 -->

<table><tr><td></td><td>83 &lt;L83&gt; &lt;Certificate Holder Reference &gt;The Certificate Holder Reference stored inside the IS-Certificate sent in step 4 has to be used.Send the given Get Challenge APDU to the eID Card.&#x27;0C 84 00 00 0D 97 01 08 8E 08 &lt;Checksum&gt; 00&#x27;Send the given external authenticate command to the eID Card.&#x27;0C 82 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;&lt;Cryptogram&gt; contains the encrypted terminal generated signature created with the private key of IS_KEY_03.The Chip Authentication mechanism MUST be performed.Send the given Select Application APDU to the eID Card (selecting ePassport application):&#x27;0C A4 04 0C &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;&lt;Cryptogram&gt; contains the encrypted ePassport application-ID.Send the given Read Binary (with SFI) command to the eID Card, to verify the access to the data group 3 has not been granted.&#x27;0C B0 83 00 0D 97 01 01 8E 08 &lt;Checksum&gt; 00&#x27;</td></tr><tr><td>Expected results</td><td>&#x27;90 00&#x27; within a valid Secure Messaging response.&#x27;90 00&#x27; within a valid Secure Messaging response.&#x27;90 00&#x27; within a valid Secure messaging response.&#x27;90 00&#x27; within a valid Secure Messaging response.&#x27;90 00&#x27; within a validated Secure Messaging response.&#x27;90 00&#x27; within a validated Secure Messaging response.&#x27;90 00&#x27;&#x27; within a validated Secure Messaging response.&#x27;90 00&#x27;&#x27; within a validated Secure Messaging response.&quot;True&quot;</td></tr></table>

# 3.10.2 Test case EAC2_ISO7816_O_2

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_O_2</td></tr><tr><td>Purpose</td><td>Test with a valid terminal authentication process with access permission for DG 4 if the DV certificate permits access to DG 3 and DG 4 while the IS certificate enables only the access to DG 4 but CHAT forbids access to DG4.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>ePassport, TA2, DG4</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using CAN. The following CHAT MUST be used: ‘01’2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6</td></tr></table>

<!-- page: 307 -->

- <Cryptogram> contains the following encrypted data objects
83 <L$_{83}$> <Certification Authority Reference>
- The Certification Authority Reference MUST be used as returned by the PACE mechanism.

2. Send the appropriate DV-Certificate as specified in the “Certificate Set 3” chapter as DV_CERT_3

```xml
'0C 2A 00 BE <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08 <Checksum> <Le>'
```

- <Cryptogram> contains the following encrypted data objects
7F 4E <L$_{7F4E}$> <certificate body>
5F 37 <L$_{5F37}$> <certificate signature>

• This DV-Certificate grants access to data group 3 and 4.

3. Send the given MSE: Set DST APDU to the eID Card.

```xml
'0C 22 81 B6 <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08 <Checksum> 00'
- <Cryptogram> contains the following encrypted data objects
```

83 <L$_{83}$> <Certification Authority Reference>

- The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.

4. Send the appropriate IS-Certificate as specified in the “Certificate Set 3” chapter as IS_CERT_3b.

```xml
'0C 2A 00 BE <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08 <Checksum> <Le>'
```

- <Cryptogram> contains the following encrypted data objects
7F 4E <L$_{7F4E}$> <certificate body>
5F 37 <L$_{5F37}$> <certificate signature>

• This IS-Certificate grants only access to data group 4.

5. Send the given MSE: Set AT APDU to the eID Card.

'0C 22 81 A4 <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08 <Checksum> 00'

- <Cryptogram> contains the following encrypted data objects
80 <L$_{80}$> <Cryptographic Mechanism Reference>
83 <L$_{83}$> <Certificate Holder Reference>

- The Certificate Holder Reference stored inside the IS-Certificate sent in step 4 has to be used.

6. Send the given Get Challenge APDU to the eID Card.

'0C 84 00 00 0D 97 01 08 8E 08 <Checksum> 00'

7. Send the given external authenticate command to the eID Card.

'0C 82 00 00 <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08 <Checksum> <Le>'

- <Cryptogram> contains the encrypted terminal generated signature created with the private key of IS_KEY_03.

8. The Chip Authentication mechanism MUST be performed.

9. Send the given Select Application APDU to the eID Card (selecting ePassport application):

'0C A4 04 0C <Lc> 87 <L87> 01 <Cryptogram> 8E 08 <Checksum> 00'

<!-- page: 308 -->

<table><tr><td></td><td>•.</td><td></td></tr><tr><td>Expected results</td><td>1.</td><td></td></tr><tr><td></td><td>2.</td><td></td></tr><tr><td></td><td>3.</td><td></td></tr><tr><td></td><td>4.</td><td></td></tr><tr><td></td><td>5.</td><td></td></tr><tr><td></td><td>6.</td><td></td></tr><tr><td></td><td>7.</td><td></td></tr><tr><td></td><td>8.</td><td></td></tr><tr><td></td><td>9.</td><td></td></tr><tr><td></td><td>10.</td><td></td></tr></table>

# 3.10.3 Test case EAC2_ISO7816_O_3

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_O_3</td></tr><tr><td>Purpose</td><td>Test with a valid terminal authentication process for DG 3 if the DV certificate grant access to data group 3 only and the IS certificate enable access to both data 3 and 4 but CHAT forbids access to DG3.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>ePassport, TA2, DG3</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using CAN. The following CHAT MUST be used: ‘02’2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.‘0C 22 81 B6</td></tr><tr><td></td><td>‘0C 22 81 B6</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr></table>

<!-- page: 309 -->

<table><tr><td></td><td>•</td><td></td></tr></table>

<!-- page: 310 -->

<table><tr><td></td><td>9. &#x27;90 00&#x27; within a valid Secure Messaging response.10. Checking error within a valid Secure Messaging response.</td></tr></table>

3.10.4 Test case EAC2_ISO7816_O_4

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_O_4</td></tr><tr><td>Purpose</td><td>Test with a valid terminal authentication process for DG 4 if the DV certificate grant access to data group 4 only and the IS certificate enables access to both data 3 and 4, but CHAT forbids access to data group 4.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>ePassport, TA2, DG4</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using CAN. The following CHAT MUST be used: ‘01’2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.‘0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00’• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 5” chapter as DV_CERT_5‘0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;’• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;• This DV-Certificate grants access to data group 4 only.3. Send the given MSE: Set DST APDU to the eID Card.‘0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00’• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.4. Send the appropriate IS-Certificate as specified in the “Certificate Set 5” chapter as IS_CERT_5.‘0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;’• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;LfF4E&gt; &lt;certificate body&gt;5F 37 &lt;LfF37&gt; &lt;certificate signature&gt;• This IS-Certificate grants access to data group 3 and 4.5. Send the given MSE: Set AT APDU to the eID Card.‘0C 22 81 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08</td></tr></table>

<!-- page: 311 -->

<table><tr><td></td><td></td><td>&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects80 &lt;L80&gt; &lt;Cryptographic Mechanism Reference&gt;83 &lt;L83&gt; &lt;Certificate Holder Reference&gt;• The Certificate Holder Reference stored inside the IS-Certificate sent in step 4 has to be used.6. Send the given Get Challenge APDU to the eID Card.&#x27;0C 84 00 00 0D 97 01 08 8E 08 &lt;Checksum&gt; 00&#x27;7. Send the given external authenticate command to the eID Card.&#x27;0C 82 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the encrypted terminal generated signature created with the private key of IS_KEY_05.8. The Chip Authentication mechanism MUST be performed.9. Send the given Select Application APDU to the eID Card (selecting ePassport application):&#x27;0C A4 04 0C &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the encrypted ePassport application-ID.10. Send the given Read Binary (with SFI) command to the eID Card, to verify the access to the data group 4 has NOT been granted.&#x27;0C B0 84 00 0D 97 01 01 8E 08 &lt;Checksum&gt; 00&#x27;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response.2. &#x27;90 00&#x27; within a valid Secure Messaging response.3. &#x27;90 00&#x27; within a valid Secure Messaging response.4. &#x27;90 00&#x27; within a valid Secure Messaging response.5. &#x27;90 00&#x27; within a valid Secure Messaging response.6. &#x27;&lt;Eight bytes of random data&gt; 90 00&#x27; within a valid Secure Messaging response.7. &#x27;90 00&#x27; within a valid Secure Messaging response.8. true9. &#x27;90 00&#x27; within a valid Secure Messaging response.10. Checking error within a valid Secure Messaging response.</td></tr></table>

# 3.10.5 Test case EAC2_ISO7816_O_5 Template

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_O_5 template</td></tr><tr><td>Purpose</td><td>Test with a valid terminal authentication process with read access permission for well defined DGs if the DV certificate permits read access to all DGs while the Terminal certificate restricts access to one DG. DV certificate is an official domestic certificate. CHAT forbids access to the specific DG.</td></tr><tr><td>Version</td><td>See Table 14</td></tr><tr><td>Profile</td><td>eID, TA2, required data group presence see Table 14</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using PIN. See Table 14 for CHAT that has to be used</td></tr></table>

<!-- page: 312 -->

<table><tr><td></td><td>2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L87&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 19” chapter as DV_CERT_19.&#x27;OC 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;• This DV-Certificate grants read access to all data groups.3. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.4. Send the appropriate Terminal-Certificate as specified in the “Certificate Set 19” chapter as defined in Table 14, column Cert Reference&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;• This Terminal-Certificate grants access to data groups as defined in Table 14, column Access Rules.5. Send the given MSE: Set AT APDU to the eID Card.&#x27;0C 22 81 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects80 &lt;L80&gt; &lt;Cryptographic Mechanism Reference&gt;83 &lt;L83&gt; &lt;Certificate Holder Reference&gt;• The Certificate Holder Reference stored inside the Terminal-Certificate sent in step 4 has to be used.6. Send the given Get Challenge APDU to the eID Card.&#x27;0C 84 00 00 0D 97 01 08 8E 08 &lt;Checksum&gt; 00&#x27;7. Send the given external authenticate command to the eID Card.&#x27;0C 82 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the encrypted terminal generated signature</td></tr></table>

<!-- page: 313 -->

<table><tr><td></td><td>8. The Chip Authentication mechanism MUST be performed.9. Send the given Select Application APDU to the eID Card (selecting eID application):&#x27;0C A4 04 0C &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the encrypted eID application-ID.10. Send the given Read Binary (with SFI) command to the eID Card, to verify the read access to the selected data group has NOT been granted.&#x27;0C B0 (80 | &lt;SFI&gt;) 00 0D 97 01 01 8E 08&lt;Checksum&gt; 00&#x27;• &lt;SFI&gt; contains the SFI reference as defined in Table 14, column SFI.</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response.2. &#x27;90 00&#x27; within a valid Secure Messaging response.3. &#x27;90 00&#x27; within a valid Secure Messaging response.4. &#x27;90 00&#x27; within a valid Secure Messaging response.5. &#x27;90 00&#x27; within a valid Secure Messaging response.6. &#x27;&lt;Eight bytes of random data&gt; 90 00&#x27; within a valid Secure Messaging response.7. &#x27;90 00&#x27; within a valid Secure Messaging response.8. True9. &#x27;90 00&#x27; within a valid Secure Messaging response.10. Checking error within a valid Secure Messaging response.</td></tr></table>

<!-- page: 314 -->

Test case EAC2_ISO7816_O_5a to Test case EAC2_ISO7816_O_5v

<table><tr><td>Test Case ID</td><td>Version</td><td>Access Rules</td><td>Cert Reference</td><td>SFI</td></tr><tr><td>EAC2_ISO7816_O_5a</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 1</td><td>AT_CERT_19a</td><td>0x01</td></tr><tr><td>EAC2_ISO7816_O_5b</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 2</td><td>AT_CERT_19b</td><td>0x02</td></tr><tr><td>EAC2_ISO7816_O_5c</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 3</td><td>AT_CERT_19c</td><td>0x03</td></tr><tr><td>EAC2_ISO7816_O_5d</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 4</td><td>AT_CERT_19d</td><td>0x04</td></tr><tr><td>EAC2_ISO7816_O_5e</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 5</td><td>AT_CERT_19e</td><td>0x05</td></tr><tr><td>EAC2_ISO7816_O_5f</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 6</td><td>AT_CERT_19f</td><td>0x06</td></tr><tr><td>EAC2_ISO7816_O_5g</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 7</td><td>AT_CERT_19g</td><td>0x07</td></tr><tr><td>EAC2_ISO7816_O_5h</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 8</td><td>AT_CERT_19h</td><td>0x08</td></tr><tr><td>EAC2_ISO7816_O_5i</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 9</td><td>AT_CERT_19i</td><td>0x09</td></tr><tr><td>EAC2_ISO7816_O_5j</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 10</td><td>AT_CERT_19j</td><td>0x0a</td></tr><tr><td>EAC2_ISO7816_O_5k</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 11</td><td>AT_CERT_19k</td><td>0x0b</td></tr><tr><td>EAC2_ISO7816_O_5l</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 12</td><td>AT_CERT_19l</td><td>0x0c</td></tr><tr><td>EAC2_ISO7816_O_5m</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 13</td><td>AT_CERT_19m</td><td>0x0d</td></tr><tr><td>EAC2_ISO7816_O_5n</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 14</td><td>AT_CERT_19n</td><td>0x0e</td></tr><tr><td>EAC2_ISO7816_O_5o</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 15</td><td>AT_CERT_19o</td><td>0x0f</td></tr><tr><td>EAC2_ISO7816_O_5p</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 16</td><td>AT_CERT_19p</td><td>0x10</td></tr><tr><td>EAC2_ISO7816_O_5q</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 17</td><td>AT_CERT_19q</td><td>0x11</td></tr><tr><td>EAC2_ISO7816_O_5r</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 18</td><td>AT_CERT_19r</td><td>0x12</td></tr><tr><td>EAC2_ISO7816_O_5s</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 19</td><td>AT_CERT_19s</td><td>0x13</td></tr><tr><td>EAC2_ISO7816_O_5t</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 20</td><td>AT_CERT_19t</td><td>0x14</td></tr><tr><td>EAC2_ISO7816_O_5u</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 21</td><td>AT_CERT_19u</td><td>0x15</td></tr><tr><td>EAC2_ISO7816_O_5v</td><td>EAC2_1.1</td><td>This terminal certificate grants only read access to data group 22</td><td>AT_CERT_19w</td><td>0x16</td></tr></table>

Table 14: Test cases EAC2_ISO7816_O_5

<!-- page: 315 -->

# 3.10.6 Test case EAC2_ISO7816_O_6 Template

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_O_6 template</td></tr><tr><td>Purpose</td><td>Test with a valid terminal authentication process with read access permission for well defined DGs if the DV certificate permits read access to all DGs while the Terminal certificate restricts access to one DG. DV certificate is a non-official certificate. CHAT forbids access to the specific DG.</td></tr><tr><td>Version</td><td>See Table 15</td></tr><tr><td>Profile</td><td>eID, TA2, required data group presence see Table 15</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using PIN. See Table 15 for CHAT to be used2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 20” chapter as DV_CERT_20.&#x27;OC 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;• This DV-Certificate grants read access to all data groups.3. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.4. Send the appropriate Terminal-Certificate as specified in the “Certificate Set 20” chapter as defined in Table 15, column Cert Reference&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;This Terminal-Certificate grants access to data groups as defined in Table 15, column Access RulesSend the given MSE: Set AT APDU to the eID Card.&#x27;0C 22 81 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08</td></tr></table>

<!-- page: 316 -->

<table><tr><td></td><td>&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects80 &lt;L80&gt; &lt;Cryptographic Mechanism Reference&gt;83 &lt;L83&gt; &lt;Certificate Holder Reference&gt;• The Certificate Holder Reference stored inside the Terminal-Certificate sent in step 4 has to be used.6. Send the given Get Challenge APDU to the eID Card.&#x27;0C 84 00 00 0D 97 01 08 8E 08 &lt;Checksum&gt; 00&#x27;7. Send the given external authenticate command to the eID Card.&#x27;0C 82 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the encrypted terminal generated signature8. The Chip Authentication mechanism MUST be performed.9. Send the given Select Application APDU to the eID Card (selecting eID application):&#x27;0C A4 04 0C &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the encrypted eID application-ID.10. Send the given Read Binary (with SFI) command to the eID Card, to verify the read access to the selected data group has NOT been granted.&#x27;0C B0 (80 | &lt;SFI&gt;) 00 0D 97 01 01 8E 08&lt;Checksum&gt; 00&#x27;• &lt;SFI&gt; contains the SFI reference as defined in Table 15, column SFI.</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response.2. &#x27;90 00&#x27; within a valid Secure Messaging response.3. &#x27;90 00&#x27; within a valid Secure Messaging response.4. &#x27;90 00&#x27; within a valid Secure Messaging response.5. &#x27;90 00&#x27; within a valid Secure Messaging response.6. &#x27;&lt;Eight bytes of random data&gt; 90 00&#x27; within a valid Secure Messaging response.7. &#x27;90 00&#x27; within a valid Secure Messaging response.8. True9. &#x27;90 00&#x27; within a valid Secure Messaging response.10. Checking error within a valid Secure Messaging response.</td></tr></table>

<!-- page: 317 -->

Test case EAC2_ISO7816 O 6a to Test case EAC2_ISO7816 O 6v:

<table><tr><td>Test Case ID</td><td>Version</td><td>Access Rules</td><td>Cert Reference</td><td>SFI</td><td>CHAT</td></tr><tr><td>EAC2_ISO7816 O 6a</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 1</td><td>AT_CERT_20a</td><td>0x01</td><td>‘3E 1F FF FE F7’</td></tr><tr><td>EAC2_ISO7816 O 6b</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 2</td><td>AT_CERT_20b</td><td>0x02</td><td>‘3E 1F FF FD F7’</td></tr><tr><td>EAC2_ISO7816 O 6c</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 3</td><td>AT_CERT_20c</td><td>0x03</td><td>‘3E 1F FF FB F7’</td></tr><tr><td>EAC2_ISO7816 O 6d</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 4</td><td>AT_CERT_20d</td><td>0x04</td><td>‘3E 1F FF F7 F7’</td></tr><tr><td>EAC2_ISO7816 O 6e</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 5</td><td>AT_CERT_20e</td><td>0x05</td><td>‘3E 1F FF FF F7’</td></tr><tr><td>EAC2_ISO7816 O 6f</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 6</td><td>AT_CERT_20f</td><td>0x06</td><td>‘3E 1F FF DF F7’</td></tr><tr><td>EAC2_ISO7816 O 6g</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 7</td><td>AT_CERT_20g</td><td>0x07</td><td>‘3E 1F FF BF F7’</td></tr><tr><td>EAC2_ISO7816 O 6h</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 8</td><td>AT_CERT_20h</td><td>0x08</td><td>‘3E 1F FF 7F F7’</td></tr><tr><td>EAC2_ISO7816 O 6i</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 9</td><td>AT_CERT_20i</td><td>0x09</td><td>‘3E 1F FE FF FF 7’</td></tr><tr><td>EAC2_ISO7816 O 6j</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 10</td><td>AT_CERT_20j</td><td>0x0a</td><td>‘3E 1F FD FF FF 7’</td></tr><tr><td>EAC2_ISO7816 O 6k</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 11</td><td>AT_CERT_20k</td><td>0x0b</td><td>‘3E 1F FB FF FF 7’</td></tr><tr><td>EAC2_ISO7816 O 6l</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 12</td><td>AT_CERT_20l</td><td>0x0c</td><td>‘3E 1F F7 FF FF 7’</td></tr><tr><td>EAC2_ISO7816 O 6m</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 13</td><td>AT_CERT_20m</td><td>0x0d</td><td>‘3E 1F EF FF FF 7’</td></tr><tr><td>EAC2_ISO7816 O 6n</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 14</td><td>AT_CERT_20n</td><td>0x0e</td><td>‘3E 1F DF FF FF 7’</td></tr><tr><td>EAC2_ISO7816 O 6o</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 15</td><td>AT_CERT_20o</td><td>0x0f</td><td>‘3E 1F BF FF FF 7’</td></tr><tr><td>EAC2_ISO7816 O 6p</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 16</td><td>AT_CERT_20p</td><td>0x10</td><td>‘3E 1F 7F FF FF 7’</td></tr><tr><td>EAC2_ISO7816 O 6q</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 17</td><td>AT_CERT_20q</td><td>0x11</td><td>‘3E 1E FF FF FF 7’</td></tr><tr><td>EAC2_ISO7816 O 6r</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 18</td><td>AT_CERT_20r</td><td>0x12</td><td>‘3E 1D FF FF FF 7’</td></tr><tr><td>EAC2_ISO7816 O 6s</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 19</td><td>AT_CERT_20s</td><td>0x13</td><td>‘3E 1B FF FF FF 7’</td></tr><tr><td>EAC2_ISO7816 O 6t</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 20</td><td>AT_CERT_20t</td><td>0x14</td><td>‘3E 17 FF FF FF 7’</td></tr><tr><td>EAC2_ISO7816 O 6u</td><td>EAC2_1.0</td><td>This terminal certificate grants only read access to data group 21</td><td>AT_CERT_20u</td><td>0x15</td><td>‘3E 0 FF FF FF F 7’</td></tr><tr><td>EAC2_ISO7816 O 6v</td><td>EAC2_1.1</td><td>This terminal certificate grants only read access to data group 22</td><td>AT_CERT_20v</td><td>0x16</td><td>‘3E 1 FF FF FF F 7’</td></tr></table>

Table 15: Test cases EAC2_ISO7816_O_6

<!-- page: 318 -->

# 3.10.7 Test case EAC2_ISO7816_O_7 Template

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_O_7 template</td></tr><tr><td>Purpose</td><td>Test with a valid terminal authentication process with write access permission for well defined DGs if the DV certificate permits write access to all writable DGs while the Terminal certificate restricts access to on DG. DV certificate is an official domestic certificate. CHAT forbids access to the specific DG</td></tr><tr><td>Version</td><td>See Table 16</td></tr><tr><td>Profile</td><td>eID, TA2, required data group presence see Table 16</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using PIN. See Table 16 for CHAT to be used.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 21” chapter as DV_CERT_21.&#x27;OC 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;• This DV-Certificate grants write access to all writable data groups.3. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;LC&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.4. Send the appropriate Terminal-Certificate as specified in the “Certificate Set 21” chapter as referenced in Table 16, column Cert Reference&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;This Terminal-Certificate grants access to data groups as defined in Table 16, column Access Rules.Send the given MSE: Set AT APDU to the eID Card.&#x27;0C 22 81 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08</td></tr></table>

<!-- page: 319 -->

<table><tr><td></td><td>&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects80 &lt;L80&gt; &lt;Cryptographic Mechanism Reference&gt;83 &lt;L83&gt; &lt;Certificate Holder Reference &gt;• The Certificate Holder Reference stored inside the Terminal-Certificate sent in step 4 has to be used.6. Send the given Get Challenge APDU to the eID Card.&#x27;0C 84 00 00 0D 97 01 08 8E 08 &lt;Checksum&gt; 00&#x27;7. Send the given external authenticate command to the eID Card.&#x27;0C 82 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the encrypted terminal generated signature8. The Chip Authentication mechanism MUST be performed.9. Send the given Select Application APDU to the eID Card (selecting eID application):&#x27;0C A4 04 0C &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the encrypted eID application-ID.10. Send the given Update Binary (with SFI) command to the eID Card, to verify that write access to the selected data group has NOT been granted.&#x27;0C D6 (80 | &lt;SFI&gt;) 00 &lt;Lc&gt; 87 &lt;L87&gt; 01&lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects:01 02 03 04• &lt;SFI&gt; contains the SFI reference as defined in Table 16, column SFI.</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response.2. &#x27;90 00&#x27; within a valid Secure Messaging response.3. &#x27;90 00&#x27; within a valid Secure Messaging response.4. &#x27;90 00&#x27; within a valid Secure Messaging response.5. &#x27;90 00&#x27; within a valid Secure Messaging response.6. &#x27;&lt;Eight bytes of random data&gt; 90 00&#x27; within a valid Secure Messaging response.7. &#x27;90 00&#x27; within a valid Secure Messaging response.8. True9. &#x27;90 00&#x27; within a valid Secure Messaging response.10. Checking error within a valid Secure Messaging response.</td></tr></table>

<!-- page: 320 -->

Test case EAC2_ISO7816_O_7a to Test case EAC2_ISO7816_O_7f:

<table><tr><td>Test Case ID</td><td>Version</td><td>Access Rules</td><td>Cert Reference</td><td>SFI</td><td>CHAT</td></tr><tr><td>EAC2_ISO7816_O_7a</td><td>EAC2_1.0</td><td>This terminal certificate grants only write access to data group 17</td><td>AT_CERT_21a</td><td>0x11</td><td>‘1F 1F F F F F 7’</td></tr><tr><td>EAC2_ISO7816_O_7b</td><td>EAC2_1.0</td><td>This terminal certificate grants only write access to data group 18</td><td>AT_CERT_21b</td><td>0x12</td><td>‘2F 1F F F F F 7’</td></tr><tr><td>EAC2_ISO7816_O_7c</td><td>EAC2_1.0</td><td>This terminal certificate grants only write access to data group 19</td><td>AT_CERT_21c</td><td>0x13</td><td>‘37 1F F F F F 7’</td></tr><tr><td>EAC2_ISO7816_O_7d</td><td>EAC2_1.0</td><td>This terminal certificate grants only write access to data group 20</td><td>AT_CERT_21d</td><td>0x14</td><td>‘3B 1F F F F F 7’</td></tr><tr><td>EAC2_ISO7816_O_7e</td><td>EAC2_1.0</td><td>This terminal certificate grants only write access to data group 21</td><td>AT_CERT_21e</td><td>0x15</td><td>‘3D 1F F F F F 7’</td></tr><tr><td>EAC2_ISO7816_O_7f</td><td>EAC2_1.1</td><td>This terminal certificate grants only write access to data group 22</td><td>AT_CERT_21f</td><td>0x16</td><td>‘3D 2F F F F F 7’</td></tr></table>

Table 16: Test cases EAC2_ISO7816_O_7

<!-- page: 321 -->

# 3.10.8 Test case EAC2_ISO7816_O_8 Template

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_O_8 template</td></tr><tr><td>Purpose</td><td>Test with a valid terminal authentication process with write access permission for well defined DGs if the DV certificate permits write access to all writable DGs while the Terminal certificate restricts access to one DG. DV certificate is a non-official certificate. CHAT forbids access to the specific DG.</td></tr><tr><td>Version</td><td>See Table 17</td></tr><tr><td>Profile</td><td>eID, TA2, required data group presence see Table 17</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using PIN. See Table 17 for CHAT to be used.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 22” chapter as DV_CERT_22.&#x27;OC 2A 00 BE</td></tr><tr><td></td><td>&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;• This DV-Certificate grants write access to all writable data groups.</td></tr><tr><td></td><td>3. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;LC&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08</td></tr><tr><td></td><td>• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.</td></tr><tr><td></td><td>4. Send the appropriate Terminal-Certificate as specified in the “Certificate Set 22” chapter as defined in Table 17, column Cert Reference.</td></tr><tr><td></td><td>&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08</td></tr><tr><td></td><td>&lt;Checksum&gt; &lt;Le&gt;&#x27;</td></tr><tr><td></td><td>• &lt;Cryptogram&gt; contains the following encrypted data objects</td></tr><tr><td></td><td>7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;</td></tr><tr><td></td><td>5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;</td></tr><tr><td></td><td>• This Terminal-Certificate grants only write access to data groups as defined in Table 17, column Access Rules.</td></tr><tr><td></td><td>5. Send the given MSE: Set AT APDU to the eID Card.</td></tr><tr><td></td><td>&#x27;0C 22 81 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01</td></tr></table>

<!-- page: 322 -->

<table><tr><td></td><td>&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects80 &lt;L80&gt; &lt;Cryptographic Mechanism Reference&gt;83 &lt;L83&gt; &lt;Certificate Holder Reference&gt;• The Certificate Holder Reference stored inside the Terminal-Certificate sent in step 4 has to be used.6. Send the given Get Challenge APDU to the eID Card.&#x27;0C 84 00 00 0D 97 01 08 8E 08 &lt;Checksum&gt; 00&#x27;7. Send the given external authenticate command to the eID Card.&#x27;0C 82 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the encrypted terminal generated signature8. The Chip Authentication mechanism MUST be performed.9. Send the given Select Application APDU to the eID Card (selecting eID application):&#x27;0C A4 04 0C &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the encrypted eID application-ID.10. Send the given Update Binary (with SFI) command to the eID Card, to verify that write access to the selected data group has NOT been granted.&#x27;0C D6 (80 | &lt;SFI&gt;) 00 0D &lt;Lc&gt; 87 &lt;L87&gt; 01&lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects:01 02 03 04• &lt;SFI&gt; contains the SFI reference as defined in Table 17, column SFI.</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response.2. &#x27;90 00&#x27; within a valid Secure Messaging response.3. &#x27;90 00&#x27; within a valid Secure Messaging response.4. &#x27;90 00&#x27; within a valid Secure Messaging response.5. &#x27;90 00&#x27; within a valid Secure Messaging response.6. &#x27;&lt;Eight bytes of random data&gt; 90 00&#x27; within a valid Secure Messaging response.7. &#x27;90 00&#x27; within a valid Secure Messaging response.8. True9. &#x27;90 00&#x27; within a valid Secure Messaging response.10. Checking error within a valid Secure Messaging response.</td></tr></table>

<!-- page: 323 -->

Test case EAC2_ISO7816_0_8a to Test case EAC2_ISO7816_0_8f:

<table><tr><td>Test Case ID</td><td>Version</td><td>Access Rules</td><td>Cert Reference</td><td>SFI</td><td>CHAT</td></tr><tr><td>EAC2_ISO7816_0_8a</td><td>EAC2_1.0</td><td>This terminal certificate grants only write access to data group 17</td><td>AT_CERT_22a</td><td>0x11</td><td>‘1F 1F FF FF F7’</td></tr><tr><td>EAC2_ISO7816_0_8b</td><td>EAC2_1.0</td><td>This terminal certificate grants only write access to data group 18</td><td>AT_CERT_22b</td><td>0x12</td><td>‘2F 1F FF FF F7’</td></tr><tr><td>EAC2_ISO7816_0_8c</td><td>EAC2_1.0</td><td>This terminal certificate grants only write access to data group 19</td><td>AT_CERT_22c</td><td>0x13</td><td>‘37 1F FF FF F7’</td></tr><tr><td>EAC2_ISO7816_0_8d</td><td>EAC2_1.0</td><td>This terminal certificate grants only write access to data group 20</td><td>AT_CERT_22d</td><td>0x14</td><td>‘3B 1F FF FF F7’</td></tr><tr><td>EAC2_ISO7816_0_8e</td><td>EAC2_1.0</td><td>This terminal certificate grants only write access to data group 21</td><td>AT_CERT_22e</td><td>0x15</td><td>‘3D 1F FF FF F7’</td></tr><tr><td>EAC2_ISO7816_0_8f</td><td>EAC2_1.1</td><td>This terminal certificate grants only write access to data group 22</td><td>AT_CERT_22f</td><td>0x16</td><td>‘3D 2F FF FF F7’</td></tr></table>

Table 17: Test cases EAC2_ISO7816_0_8

<!-- page: 324 -->

3.10.9 Test case EAC2_ISO7816_O_9

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_O_9</td></tr><tr><td>Purpose</td><td>Test with a valid terminal authentication process with rights for special functions if the DV certificate permits all special functions while the terminal certificate restricts access to one special function. DV certificate is an official domestic certificate. Special function allowed by terminal certificate is Age Verification. CHAT forbids age verification.</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using PIN.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 17” chapter as DV_CERT_17.&#x27;OC 2A 00 BE</td></tr><tr><td></td><td>&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;• This DV-Certificate grants access to all eID special functions.</td></tr><tr><td></td><td>3. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;LC&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08</td></tr><tr><td></td><td>• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.</td></tr><tr><td></td><td>4. Send the appropriate Terminal-Certificate as specified in the “Certificate Set 17” chapter as AT_CERT_17f.</td></tr><tr><td></td><td>&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08</td></tr><tr><td></td><td>&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects</td></tr><tr><td></td><td>7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;</td></tr><tr><td></td><td>5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;</td></tr><tr><td></td><td>• This Terminal-Certificate grants access to special function “AgeVerification”</td></tr><tr><td></td><td>5. Send the given MSE: Set AT APDU to the eID Card.&#x27;0C 22 81 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01</td></tr></table>

<!-- page: 325 -->

<table><tr><td></td><td></td><td>&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects80 &lt;L80&gt; &lt;Cryptographic Mechanism Reference&gt;83 &lt;L83&gt; &lt;Certificate Holder Reference &gt;67 &lt;L67&gt; &lt;Auxiliary Data&gt;• The Certificate Holder Reference stored inside the Terminal-Certificate sent in step 4 has to be used.• Auxiliary Data contains valid Date of Birth data.6. Send the given Get Challenge APDU to the eID Card.&#x27;0C 84 00 00 0D 97 01 08 8E 08 &lt;Checksum&gt; 00&#x27;7. Send the given external authenticate command to the eID Card.&#x27;0C 82 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the encrypted terminal generated signature8. The Chip Authentication mechanism MUST be performed.9. Send the given Select Application APDU to the eID Card (selecting eID application):&#x27;0C A4 04 0C &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the encrypted eID application-ID.10. Send the given Verify APDU to the eID Card.&#x27;8C 20 80 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksums&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects:&lt;id-DateOfBirth&gt;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response.2. &#x27;90 00&#x27; within a valid Secure Messaging response.3. &#x27;90 00&#x27; within a valid Secure Messaging response.4. &#x27;90 00&#x27; within a valid Secure Messaging response.5. &#x27;90 00&#x27; within a valid Secure Messaging response.6. &#x27;&lt;Eight bytes of random data&gt; 90 00&#x27; within a valid Secure Messaging response.7. &#x27;90 00&#x27; within a valid Secure Messaging response.8. True9. &#x27;90 00&#x27; within a valid Secure Messaging response.10. &#x27;69 82&#x27; within a valid Secure Messaging response.</td></tr></table>

# 3.10.10 Test case EAC2_ISO7816_O_10

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_O_10</td></tr><tr><td>Purpose</td><td>Test with a valid terminal authentication process with rights for special functions if the DV certificate permits all special functions while the terminal certificate restricts access to one special function. DV certificate is an official domestic certificate. Special function allowed by terminal certificate is Municipality ID Verification. CHAT forbids Municipality ID Verification.</td></tr></table>

<!-- page: 326 -->

<table><tr><td>Version</td><td>EAC2 1.0</td></tr><tr><td>Profile</td><td>eID, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using PIN.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr></table>

<!-- page: 327 -->

<table><tr><td></td><td>&#x27;0C 84 00 00 0D 97 01 08 8E 08 &lt;Checksum&gt; 00&#x27;7. Send the given external authenticate command to the eID Card.&#x27;0C 82 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the encrypted terminal generated signature8. The Chip Authentication mechanism MUST be performed.9. Send the given Select Application APDU to the eID Card (selecting eID application):&#x27;0C A4 04 0C &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the encrypted eID application-ID.10. Send the given Verify APDU to the eID Card.&#x27;8C 20 80 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksums&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects:&lt;id-MunicipalityID&gt;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response.2. &#x27;90 00&#x27; within a valid Secure Messaging response.3. &#x27;90 00&#x27; within a valid Secure Messaging response.4. &#x27;90 00&#x27; within a valid Secure Messaging response.5. &#x27;90 00&#x27; within a valid Secure Messaging response.6. &#x27;&lt;Eight bytes of random data&gt; 90 00&#x27; within a valid Secure Messaging response.7. &#x27;90 00&#x27; within a valid Secure Messaging response.8. True9. &#x27;90 00&#x27; within a valid Secure Messaging response.10. &#x27;69 82&#x27;. The error MUST be encoded in a valid Secure Messaging response.</td></tr></table>

# 3.10.11 Test case EAC2_ISO7816_O_11

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_O_11</td></tr><tr><td>Version</td><td>deleted in version 1.00 RC</td></tr></table>

# 3.10.12 Test case EAC2_ISO7816_O_12

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_O_12</td></tr><tr><td>Purpose</td><td>Test with a valid terminal authentication process with rights for special functions if the DV certificate permits all special functions while the terminal certificate restricts access to one special function. DV certificate is an official domestic certificate. Special function allowed by terminal certificate is “PIN Management”. CHAT forbids “PIN Management”</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, TA2</td></tr></table>

<!-- page: 328 -->

<table><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using PIN.2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 17” chapter as DV_CERT_17.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;• This DV-Certificate grants access to all eID special functions.3. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.4. Send the appropriate Terminal-Certificate as specified in the “Certificate Set 17” chapter as AT_CERT_17b.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;• This Terminal-Certificate grants access to special function “PIN Management”5. Send the given MSE: Set AT APDU to the eID Card.&#x27;0C 22 81 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects80 &lt;L80&gt; &lt;Cryptographic Mechanism Reference&gt;83 &lt;L83&gt; &lt;Certificate Holder Reference&gt;• The Certificate Holder Reference stored inside the Terminal-Certificate sent in step 4 has to be used.6. Send the given Get Challenge APDU to the eID Card.&#x27;0C 84 00 00 0D 97 01 08 8E 08 &lt;Checksum&gt; 00&#x27;7. Send the given external authenticate command to the eID Card.&#x27;0C 82 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;</td></tr></table>

<!-- page: 329 -->

<table><tr><td></td><td>•</td><td></td></tr><tr><td>Expected results</td><td>1.</td><td>‘90 00’ within a valid Secure Messaging response.2.</td></tr><tr><td></td><td>2.</td><td>‘90 00’ within a valid Secure Messaging response.3.</td></tr><tr><td></td><td>3.</td><td>‘90 00’ within a valid Secure Messaging response.4.</td></tr><tr><td></td><td>4.</td><td>‘90 00’ within a valid Secure Messaging response.5.</td></tr><tr><td></td><td>5.</td><td>‘90 00’ within a valid Secure Messaging response.6.</td></tr><tr><td></td><td>6.</td><td>‘&lt;Eight bytes of random data&gt; 90 00’ within a valid Secure Messaging response.7.</td></tr><tr><td></td><td>7.</td><td>‘90 00’ within a valid Secure Messaging response.8.</td></tr><tr><td></td><td>9.</td><td>‘69 82’. The error MUST be encoded in a valid Secure Messaging response.</td></tr></table>

# 3.11 Unit test EAC2_ISO7816_P - PIN-Management

This unit covers all tests about PINs. PINs are used for the ePassport, eID and eSign application. [R8] defines 4 types of PINs used in different contexts.

- CAN: The Card Access Number (CAN) is a short password that is printed or displayed on the document.

- PIN: The Personal Identification Number (PIN) is a short secret password that SHALL be only known to the legitimate holder of the document.

- PUK: The PIN Unblock Key (PUK) is a long secret password that SHALL be only known to the legitimate holder of the document.

- MRZ: The MRZ-Password is a secret key that is derived from the machine readable zone and may be used for both PACE and BAC.

## 3.11.1 Test case EAC2_ISO7816_P_1

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_P_1</td></tr><tr><td>Purpose</td><td>Reduce initial PIN retry counter by 1</td></tr><tr><td>Version</td><td>EAC2_1.02</td></tr><tr><td>Profile</td><td>PACE</td></tr><tr><td>Preconditions</td><td>1. The PIN MUST NOT have been blocked, deactivated or suspended2. PIN retry counter MUST be set to initial value3. Use INVALID PIN for key derivation process</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set AT APDU to the eID Card using PIN mechanism:&#x27;00 22 C1 A4 &lt;Lc&gt; 80 &lt;L80&gt; &lt;PACE OID&gt; 83 01 03 84&lt;L84&gt; &lt;PACE domain&gt;&#x27;PACE OID is a valid PACE OID (e.g. id-PACE-DH-3DES-CBC-CBC) fitting the implemented algorithm.</td></tr></table>

<!-- page: 330 -->

<table><tr><td></td><td>The PACE domain parameter reference is REQUIRED if the domain parameters are ambiguous, i.e. more than one set of domain parameters are available for PACE. The domain parameters are stored in EF.CardAccess.Send the given General Authenticate APDU to the eID Card to get the encrypted nonce:&#x27;10 86 00 00</td></tr><tr><td>Expected results</td><td>Send the given General Authenticate APDU to the eID Card to map the nonce:&#x27;10 86 00 00</td></tr><tr><td>3.</td><td>Send the given General Authenticate APDU to the eID Card to map the nonce:&#x27;10 86 00 00</td></tr></table>

# 3.11.2 Test case EAC2_ISO7816_P_2

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_P_2</td></tr><tr><td>Purpose</td><td>Reset PIN retry counter to initial value</td></tr><tr><td>Version</td><td>EAC2_1.02</td></tr><tr><td>Profile</td><td>PACE</td></tr><tr><td>Preconditions</td><td>1. The PIN MUST NOT have been blocked, deactivated or suspended</td></tr></table>

<!-- page: 331 -->

<table><tr><td></td><td>2. This test case MUST be performed immediately after Test case EAC2_ISO7816_P_1.3. Use VALID PIN for key derivation process</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set AT APDU to the eID Card using PIN mechanism:&#x27;00 22 C1 A4 &lt;Lc&gt; 80 &lt;L80&gt; &lt;PACE OID&gt; 83 01 03 84 &lt;L84&gt; &lt;PACE domain&gt;&#x27;PACE OID is a valid PACE OID (e.g. id-PACE-DH-3DES-CBC-CBC) fitting the implemented algorithm.The PACE domain parameter reference is REQUIRED if the domain parameters are ambiguous, i.e. more than one set of domain parameters are available for PACE. The domain parameters are stored in EF.CardAccess.Send the given General Authenticate APDU to the eID Card to get the encrypted nonce:&#x27;10 86 00 00 &lt;Lc&gt; 7C 00 &lt;Le&gt;&#x27;Send the given General Authenticate APDU to the eID Card to map the nonce:&#x27;10 86 00 00 &lt;Lc&gt; 7C &lt;L7C&gt; 81 &lt;L81&gt; &lt;mapping data&gt;&lt;Le&gt;&#x27;Perform key agreement:&#x27;10 86 00 00 &lt;Lc&gt; 7C &lt;L7C&gt; 83 &lt;L83&gt; &lt;ephemeral public key&gt; &lt;Le&gt;&#x27;Perform mutual authentication:&#x27;00 86 00 00 &lt;Lc&gt; 7C &lt;L7C&gt; 85 &lt;L85&gt; &lt;authentication token&gt; &lt;Le&gt;&#x27;Power off the chip and reinitialize connectionSend the given MSE: Set AT APDU to the eID Card using PIN mechanism:&#x27;00 22 C1 A4 &lt;Lc&gt; 80 &lt;L80&gt; &lt;PACE OID&gt; 83 01 03 84 &lt;L84&gt; &lt;PACE domain&gt;&#x27;PACE OID is a valid PACE OID (e.g. id-PACE-DH-3DES-CBC-CBC) fitting the implemented algorithm.The PACE domain parameter reference is REQUIRED if the domain parameters are ambiguous, i.e. more than one set of domain parameters are available for PACE. The domain parameters are stored in EF.CardAccess.</td></tr><tr><td>Expected results</td><td>&#x27;63 CX&#x27; where X indicated the number of remaining verification tries, i.e. initial value - 1 (see ICS).7C &lt;L7C&gt; &#x27;80&#x27; &lt;L80&gt; &lt;encrypted nonce&gt; &#x27;90 00&#x27;7C &lt;L7C&gt; &#x27;82&#x27; &lt;L82&gt; &lt;mapping data&gt; &#x27;90 00&#x27;7C &lt;L7C&gt; &#x27;84&#x27; &lt;L84&gt; &lt;ephemeral public key&gt; &#x27;90 00&#x27;7C &lt;L7C&gt; &#x27;86&#x27; &lt;L86&gt; &lt;authentication token&gt; &#x27;90 00&#x27;7C &#x27;90 00&#x27;</td></tr></table>

<!-- page: 332 -->

# 3.11.3 Test case EAC2_ISO7816_P_3

<table><tr><td>Test-ID</td><td>EAC2_ISO7816_P_3</td></tr><tr><td>Purpose</td><td>Suspend PIN</td></tr><tr><td>Version</td><td>EAC2_1.02</td></tr><tr><td>Profile</td><td>PACE</td></tr><tr><td>Preconditions</td><td>1. The PIN MUST NOT have been blocked, deactivated or suspended2. Use INVALID PIN for key derivation process</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set AT APDU to the eID Card using PIN mechanism:&#x27;00 22 C1 A4 &lt;Lc&gt; 80 &lt;L80&gt; &lt;PACE OID&gt; 83 01 03 84 &lt;L84&gt; &lt;PACE domain&gt;&#x27;PACE OID is a valid PACE OID (e.g. id-PACE-DH-3DES-CBC-CBC) fitting the implemented algorithm.The PACE domain parameter reference is REQUIRED if the domain parameters are ambiguous, i.e. more than one set of domain parameters are available for PACE. The domain parameters are stored in EF.CardAccess.Send the given General Authenticate APDU to the eID Card to get the encrypted nonce:&#x27;10 86 00 00 &lt;Lc&gt; 7C 00 &lt;Le&gt;&#x27;Send the given General Authenticate APDU to the eID Card to map the nonce:&#x27;10 86 00 00 &lt;Lc&gt; 81 &lt;L81&gt; &lt;mapping data&gt; &lt;Le&gt;&#x27;Perform key agreement:&#x27;10 86 00 00 &lt;Lc&gt; 83 &lt;L83&gt; &lt;ephemeral public key&gt;&lt;Le&gt;&#x27;Perform mutual authentication:&#x27;00 86 00 00 &lt;Lc&gt; 85 &lt;L85&gt; &lt;authentication token&gt;&lt;Le&gt;&#x27;Power off the chip and reinitialize connectionGo to step 1 and repeat all steps until step 1 returns &#x27;63 C1&#x27;</td></tr><tr><td>Expected results</td><td>&#x27;90 00&#x27;7C &lt;L7C&gt; &#x27;80&#x27; &lt;L80&gt; &lt;encrypted nonce&gt; &#x27;90 00&#x27;7C &lt;L7C&gt; &#x27;82&#x27; &lt;L82&gt; &lt;mapping data&gt; &#x27;90 00&#x27;7C &lt;L7C&gt; &#x27;84&#x27; &lt;L84&gt; &lt;ephemeral public key&gt; &#x27;90 00&#x27;&#x27;63 00&#x27; or &#x27;63 CX&#x27; where X indicates the number of remaining verification tries.TRUE7. &#x27;63 CX&#x27;. Repeat until X=1. The PICC MUST reduce X by 1 on each run.</td></tr></table>

# 3.11.4 Test case EAC2_ISO7816_P_4

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_P_4</td></tr><tr><td>Purpose</td><td>PIN Authentication attempt with suspended PIN</td></tr></table>

<!-- page: 333 -->

<table><tr><td>Version</td><td>EAC2 1.0</td></tr><tr><td>Profile</td><td>PACE</td></tr><tr><td>Preconditions</td><td>1. The PIN MUST NOT have been blocked or deactivated2. The PIN MUST have been suspended (e.g. using Test case EAC2_ISO7816_P_3)</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set AT APDU to the eID Card using PIN mechanism:&#x27;00 22 C1 A4</td></tr><tr><td>Expected results</td><td>1. &#x27;63 C1&#x27;</td></tr></table>

# 3.11.5 Test case EAC2_ISO7816_P_5

<table><tr><td>Test-ID</td><td>EAC2_ISO7816_P_5</td></tr><tr><td>Purpose</td><td>CAN Authentication attempt with suspended PIN, resume with PIN</td></tr><tr><td>Version</td><td>EAC2_1.02</td></tr><tr><td>Profile</td><td>PACE</td></tr><tr><td>Preconditions</td><td>1. The PIN MUST NOT have been blocked or deactivated2. The PIN MUST have been suspended (e.g. using Test case EAC2_ISO7816_P_3)</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set AT APDU to the eID Card with CAN: &#x27;00 22 C1 A4</td></tr><tr><td></td><td>&lt;L84&gt;</td></tr><tr><td></td><td>• PACE OID is a valid PACE OID (e.g. id-PACE-DH-3DES-CBC-CBC) fitting the implemented algorithm.• The PACE domain parameter reference is REQUIRED if the domain parameters are ambiguous, i.e. more than one set of domain parameters are available for PACE. The domain parameters are stored in EF.CardAccess.2. Send the given General Authenticate APDU to the eID Card to get the encrypted nonce:&#x27;10 86 00 00</td></tr><tr><td></td><td>3. Send the given General Authenticate APDU to the eID Card to map the nonce:&#x27;10 86 00 00</td></tr><tr><td></td><td>4. Perform key agreement:&#x27;10 86 00 00</td></tr><tr><td></td><td>5. Perform mutual authentication:</td></tr></table>

<!-- page: 334 -->

```xml
'00 86 00 00 <Lc> 7C <L7c> 85 <L85> <authentication token> <Le>'
```

6. Send the given MSE: Set AT APDU to the eID Card.

```xml
'0C 22 C1 A4 <Lc> 87 <L$_{87}$> 01 <Cryptogram> 8E 08 <Checksum> 00'
```

```xml
- <Cryptogram> contains the following encrypted data objects:
7C <L7c>
80 <L80c> <PACE OID>
83 01 03
84 <L84> <PACE domain>
```

7. Send the given General Authenticate APDU to the eID Card to get the encrypted nonce:

```xml
'1C 86 00 00 <Lc> 87 <L87> 01 <Cryptogram> 97 <L97>
<Ne> 8E 08 <Checksum> <Le>'
```

- <Cryptogram> contains the following encrypted data objects: '7C 00'

8. Send the given General Authenticate APDU to the eID Card.

```xml
'1C 86 00 00 <Lc> 87 <L87> 01 <Cryptogram> 97 <L97>
<Ne> 8E 08 <Checksum> <Le>'
```

```xml
- <Cryptogram> contains the following encrypted data objects: '7C <L7c> 81 <L81> <mapping data>'
```

9. Send the given General Authenticate APDU to the eID Card.

```xml
'1C 86 00 00 <Lc> 87 <L87> 01 <Cryptogram> 97 <L97>
<Ne> 8E 08 <Checksum> <Le>'
```

```xml
- <Cryptogram> contains the following encrypted data objects: '7C <L7c> 83 <L83> <ephemeral public key>'
```

10. Send the given General Authenticate APDU to the eID Card.

```xml
'0C 86 00 00 <Lc> 87 <L87> 01 <Cryptogram> 97 <L97> <Ne> 8E 08 <Checksum> <Le>'
```

```xml
- <Cryptogram> contains the following encrypted data objects: '7C <L7C> 85 <L81> <authentication token>'
```

11. Power off the chip and reinitialize connection

12. Send the given MSE: Set AT APDU to the eID Card using PIN mechanism:

```xml
'00 22 C1 A4 <Lc> 80 <L80> <PACE OID> 83 01 03 84 <L84> <PACE domain>'
```

- PACE OID is a valid PACE OID (e.g. id-PACE-DH-3DES-CBC-CBC) fitting the implemented algorithm.

- The PACE domain parameter reference is REQUIRED if the domain parameters are ambiguous, i.e. more than one set of domain parameters are available for PACE. The domain parameters are stored

<!-- page: 335 -->

<table><tr><td></td><td>in EF.CardAccess.</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27;2. 7C &lt;L7C&gt; &#x27;80&#x27; &lt;L80&gt; &lt;encrypted nonce&gt; &#x27;90 00&#x27;3. 7C &lt;L7C&gt; &#x27;82&#x27; &lt;L82&gt; &lt;mapping data&gt; &#x27;90 00&#x27;4. 7C &lt;L7C&gt; &#x27;84&#x27; &lt;L84&gt; &lt;ephemeral public key&gt; &#x27;90 00&#x27;5. 7C &lt;L7C&gt; &#x27;86&#x27; &lt;L86&gt; &lt;authentication token&gt; &#x27;90 00&#x27;6. &#x27;63 C1&#x27; within a valid SM response7. 7C &lt;L7C&gt; &#x27;80&#x27; &lt;L80&gt; &lt;encrypted nonce&gt; &#x27;90 00&#x27; within a valid SM response8. 7C &lt;L7C&gt; &#x27;82&#x27; &lt;L82&gt; &lt;mapping data&gt; &#x27;90 00&#x27; within a valid SM response9. 7C &lt;L7C&gt; &#x27;84&#x27; &lt;L84&gt; &lt;ephemeral public key&gt; &#x27;90 00&#x27; within a valid SM response10. 7C &lt;L7C&gt; &#x27;86&#x27; &lt;L86&gt; &lt;authentication token&gt; &#x27;90 00&#x27; within a valid SM response11. TRUE12. &#x27;90 00&#x27;</td></tr></table>

# 3.11.6 Test case EAC2_ISO7816_P_6

<table><tr><td>Test-ID</td><td>EAC2_ISO7816_P_6</td></tr><tr><td>Purpose</td><td>Check volatile resumed status of PIN using PACE with CAN</td></tr><tr><td>Version</td><td>EAC2_1.02</td></tr><tr><td>Profile</td><td>PACE</td></tr><tr><td>Preconditions</td><td>1. The PIN MUST NOT have been blocked or deactivated2. The PIN MUST have been suspended (e.g. using Test case EAC2_ISO7816_P_3)</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set AT APDU to the eID Card with CAN: &#x27;00 22 C1 A4</td></tr><tr><td></td><td>&lt;L84&gt;</td></tr><tr><td></td><td>• PACE OID is a valid PACE OID (e.g. id-PACE-DH-3DES-CBC-CBC) fitting the implemented algorithm.• The PACE domain parameter reference is REQUIRED if the domain parameters are ambiguous, i.e. more than one set of domain parameters are available for PACE. The domain parameters are stored in EF.CardAccess.2. Send the given General Authenticate APDU to the eID Card to get the encrypted nonce:&#x27;10 86 00 00</td></tr><tr><td></td><td>3. Send the given General Authenticate APDU to the eID Card to map the nonce:&#x27;10 86 00 00</td></tr></table>

<!-- page: 336 -->

<table><tr><td></td><td>4. Perform key agreement:&#x27;10 86 00 00 &lt;Lc&gt; 7C &lt;L7c&gt; 83 &lt;L83&gt; &lt;ephemeral public key&gt; &lt;Le&gt;&#x27;5. Perform mutual authentication:&#x27;00 86 00 00 &lt;Lc&gt; 7C &lt;L7c&gt; 85 &lt;L85&gt; &lt;authentication token&gt; &lt;Le&gt;&#x27;6. Power off the chip and reinitialize connection7. Send the given MSE: Set AT APDU to the eID Card using PIN mechanism:&#x27;00 22 C1 A4 &lt;Lc&gt; 80 &lt;L80&gt; &lt;PACE OID&gt; 83 01 03 84 &lt;L84&gt; &lt;PACE domain&gt;&#x27;• PACE OID is a valid PACE OID (e.g. id-PACE-DH-3DES-CBC-CBC) fitting the implemented algorithm.• The PACE domain parameter reference is REQUIRED if the domain parameters are ambiguous, i.e. more than one set of domain parameters are available for PACE. The domain parameters are stored in EF.CardAccess.</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27;2. 7C &lt;L7C&gt; &#x27;80&#x27; &lt;L80&gt; &lt;encrypted nonce&gt; &#x27;90 00&#x27;3. 7C &lt;L7C&gt; &#x27;82&#x27; &lt;L82&gt; &lt;mapping data&gt; &#x27;90 00&#x27;4. 7C &lt;L7C&gt; &#x27;84&#x27; &lt;L84&gt; &lt;ephemeral public key&gt; &#x27;90 00&#x27;5. 7C &lt;L7C&gt; &#x27;86&#x27; &lt;L86&gt; &lt;authentication token&gt; &#x27;90 00&#x27;6. TRUE7. &#x27;63 C1&#x27;</td></tr></table>

# 3.11.7 Test case EAC2_ISO7816_P_7

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_P_7</td></tr><tr><td>Purpose</td><td>Change PIN</td></tr><tr><td>Version</td><td>EAC2_1.02</td></tr><tr><td>Profile</td><td>PACE</td></tr><tr><td>Preconditions</td><td>1. The PIN MUST NOT have been blocked, deactivated or suspended2. Use VALID PIN for key derivation process</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set AT APDU to the eID Card using PIN mechanism:&#x27;00 22 C1 A4</td></tr><tr><td></td><td>&lt;L84&gt;</td></tr><tr><td></td><td>• PACE OID is a valid PACE OID (e.g. id-PACE-DH-3DES-CBC-CBC) fitting the implemented algorithm.• The PACE domain parameter reference is REQUIRED if the domain parameters are ambiguous, i.e. more than one set of domain parameters are available for PACE. The domain parameters are stored in EF.CardAccess.2. Send the given General Authenticate APDU to the eID Card to get the</td></tr></table>

<!-- page: 337 -->

<table><tr><td></td><td>encrypted nonce:&#x27;10 86 00 00</td></tr><tr><td></td><td>3. Send the given General Authenticate APDU to the eID Card to map the nonce:&#x27;10 86 00 00</td></tr><tr><td></td><td>4. Perform key agreement:&#x27;10 86 00 00</td></tr><tr><td></td><td>5. Perform mutual authentication:&#x27;00 86 00 00</td></tr><tr><td></td><td>6. Send the given Reset Retry Counter APDU to the eID Card.&#x27;0C 2C 02 03</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>7. Power off the chip and reinitialize connection</td></tr><tr><td></td><td>8. Perform PACE to verify new PIN, e.g. using Test case EAC2 ISO7816 H 2</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27;</td></tr><tr><td></td><td>2. 7C</td></tr><tr><td></td><td>3. 7C</td></tr><tr><td></td><td>4. 7C</td></tr><tr><td></td><td>5. 7C</td></tr><tr><td></td><td>6. &#x27;90 00&#x27; within a valid SM response</td></tr><tr><td></td><td>7. TRUE</td></tr><tr><td></td><td>8. TRUE</td></tr></table>

# 3.11.8 Test case EAC2_ISO7816_P_8

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_P_8</td></tr><tr><td>Purpose</td><td>Block PIN</td></tr><tr><td>Version</td><td>EAC2_1.02</td></tr><tr><td>Profile</td><td>PACE</td></tr><tr><td>Preconditions</td><td>1. The PIN MUST NOT have been blocked or deactivated2. The PIN MUST have been suspended (e.g. using Test case EAC2_ISO7816_P_3)3. Use INVALID PIN for key derivation process</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set AT APDU to the eID Card using CAN mechanism:&#x27;00 22 C1 A4</td></tr></table>

<!-- page: 338 -->

- The PACE domain parameter reference is REQUIRED if the domain parameters are ambiguous, i.e. more than one set of domain parameters are available for PACE. The domain parameters are stored in EF.CardAccess.

2. Send the given General Authenticate APDU to the eID Card to get the encrypted nonce:
'10 86 00 00 <Lc> 7C 00 <Le>'

```xml
3. Send the given General Authenticate APDU to the eID Card to map the nonce:
'10 86 00 00 <Lc> 7C <L$ _{7C} $> 81 <L$ _{81} $> <mapping data>
<Le>'
```

```xml
4. Perform key agreement:
'10 86 00 00 <Lc> 7C <L$ _{7C} $> 83 <L$ _{83} $> <ephemeral public key> <Le>'
```

```xml
5. Perform mutual authentication:
'00 86 00 00 <Lc> 7C <L$ _{7C} $> 85 <L$ _{85} $> <authentication token> <Le>'
```

```xml
6. Send the given MSE: Set AT APDU to the eID Card.
'0C 22 C1 A4 <Lc> 87 <L$ _{87} $> 01 <Cryptogram> 8E 08
<Checksum> 00'
```

```xml
- <Cryptogram> contains the following encrypted data objects:
7C <L7c>
80 <L80> <PACE OID>
83 01 03
84 <L84> <PACE domain>
```

- PACE OID is a valid PACE OID (e.g. id-PACE-DH-3DES-CBC-CBC) fitting the implemented algorithm.
- The PACE domain parameter reference is REQUIRED if the domain parameters are ambiguous, i.e. more than one set of domain parameters are available for PACE. The domain parameters are stored in EF.CardAccess.

```xml
7. Send the given General Authenticate APDU to the eID Card to get the encrypted nonce:
'1C 86 00 00 <Lc> 87 <L87> 01 <Cryptogram> 97 <L97>
<Ne> 8E 08 <Checksum> <Le>'
- <Cryptogram> contains the following encrypted data objects:
'7C 00'
```

```xml
8. Send the given General Authenticate APDU to the eID Card.
'1C 86 00 00 <Lc> 87 <L87> 01 <Cryptogram> 97 <L97>
<Ne> 8E 08 <Checksum> <Le>'
- <Cryptogram> contains the following encrypted data objects:
'7C <L7c> 81 <L81> <mapping data>'
```

```xml
9. Send the given General Authenticate APDU to the eID Card.
'1C 86 00 00 <Lc> 87 <L87> 01 <Cryptogram> 97 <L97>
<Ne> 8E 08 <Checksum> <Le>'
- <Cryptogram> contains the following encrypted data objects:
'7C <L7c> 83 <L81> <ephemeral public key>'
```

10. Send the given General Authenticate APDU to the eID Card.

<!-- page: 339 -->

<table><tr><td></td><td>&#x27;0C 86 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 97 &lt;L97&gt;&lt;Ne&gt; 8E 08 &lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects:&#x27;7C &lt;L7C&gt; 85 &lt;L81&gt; &lt;authentication token&gt;&#x27;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27;2. 7C &lt;L7C&gt; &#x27;80&#x27; &lt;L80&gt; &lt;encrypted nonce&gt; &#x27;90 00&#x27;3. 7C &lt;L7C&gt; &#x27;82&#x27; &lt;L82&gt; &lt;mapping data&gt; &#x27;90 00&#x27;4. 7C &lt;L7C&gt; &#x27;84&#x27; &lt;L84&gt; &lt;ephemeral public key&gt; &#x27;90 00&#x27;5. 7C &lt;L7C&gt; &#x27;86&#x27; &lt;L86&gt; &lt;authentication token&gt; &#x27;90 00&#x27;6. &#x27;63 C1&#x27; within a valid SM response7. 7C &lt;L7C&gt; &#x27;80&#x27; &lt;L80&gt; &lt;encrypted nonce&gt; &#x27;90 00&#x27; within a valid SM response8. 7C &lt;L7C&gt; &#x27;82&#x27; &lt;L82&gt; &lt;mapping data&gt; &#x27;90 00&#x27; within a valid SM response9. 7C &lt;L7C&gt; &#x27;84&#x27; &lt;L84&gt; &lt;ephemeral public key&gt; &#x27;90 00&#x27; within a valid SM response10. &#x27;63 00&#x27; or &#x27;63 C0&#x27; within a valid SM response</td></tr></table>

# 3.11.9 Test case EAC2_ISO7816_P_8a

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_P_8a</td></tr><tr><td>Purpose</td><td>PIN Authentication attempt with blocked PIN</td></tr><tr><td>Version</td><td>EAC2_1.0, moved Test case EAC2_ISO7816_H_21</td></tr><tr><td>Profile</td><td>PACE</td></tr><tr><td>Preconditions</td><td>1. The PIN MUST NOT have been deactivated2. The PIN MUST have been blocked (e.g. using Test case EAC2_ISO7816_P_8)</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set AT APDU to the eID Card with PIN: &#x27;00 22 C1 A4</td></tr><tr><td>Expected results</td><td>1. &#x27;63 C0&#x27;</td></tr></table>

# 3.11.10 Test case EAC2_ISO7816_P_9

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_P_9</td></tr><tr><td>Purpose</td><td>Unblock PIN, use old PIN</td></tr><tr><td>Version</td><td>EAC2_1.02</td></tr><tr><td>Profile</td><td>PACE</td></tr></table>

<!-- page: 340 -->

<table><tr><td>Preconditions</td><td>1. The PIN MUST have been blocked (e.g. using Test case EAC2_ISO7816_P_8)2. Use VALID PUK for key derivation process3. Use OLD PIN after unblock mechanism</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set AT APDU to the eID Card using PUK mechanism:&#x27;00 22 C1 A4</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27;2. 7C</td></tr></table>

<!-- page: 341 -->

<table><tr><td></td><td>7. TRUE8. &#x27;90 00&#x27;</td></tr></table>

3.11.11 Test case EAC2_ISO7816_P_10

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_P_10</td></tr><tr><td>Purpose</td><td>Unblock PIN, use NEW PIN</td></tr><tr><td>Version</td><td>EAC2_1.02</td></tr><tr><td>Profile</td><td>PACE, CNG_PIN_PUK</td></tr><tr><td>Preconditions</td><td>1. The PIN MUST have been blocked(e.g. using Test case EAC2_ISO7816_P_8)2. Use VALID PUK for key derivation process</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set AT APDU to the eID Card using PUK mechanism:&#x27;00 22 C1 A4 &lt;Lc&gt; 80 &lt;L\( _{80} \)&gt; &lt;PACE OID&gt; 83 01 04 84 &lt;L\( _{84} \)&gt; &lt;PACE domain&gt;&#x27;PACE OID is a valid PACE OID (e.g. id-PACE-DH-3DES-CBC-CBC) fitting the implemented algorithm.The PACE domain parameter reference is REQUIRED if the domain parameters are ambiguous, i.e. more than one set of domain parameters are available for PACE. The domain parameters are stored in EF.CardAccess.Send the given General Authenticate APDU to the eID Card to get the encrypted nonce:&#x27;10 86 00 00 &lt;Lc&gt; 7C 00 &lt;Le&gt;&#x27;Send the given General Authenticate APDU to the eID Card to map the nonce:&#x27;10 86 00 00 &lt;Lc&gt; 7C &lt;L\( _{7C} \)&gt; 81 &lt;L\( _{81} \)&gt; &lt;mapping data&gt;&lt;Le&gt;&#x27;Perform key agreement:&#x27;10 86 00 00 &lt;Lc&gt; 7C &lt;L\( _{7C} \)&gt；83 &lt;L\( _{83} \)&gt; &lt;ephemeral public key&gt;&lt;Le&gt;&#x27;Perform mutual authentication:&#x27;00 86 00 00 &lt;Lc&gt; 7C &lt;L\( _{7C} \)&gt; 85 &lt;L\( _{85} \)&gt; &lt;authentication token&gt;&lt;Le&gt;&#x27;Send the given Reset Retry Counter APDU to the eID Card.&#x27;0C 2C 02 03 &lt;Lc&gt; 87 &lt;L\( _{87} \)&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; 00&#x27;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27;2. 7C &lt;L\( _{7C} \)&gt; &#x27;80&#x27; &lt;L\( _{80} \)&gt; &lt;encrypted nonce&gt; &#x27;90 00&#x27;3. 7C &lt;L\( _{7C} \)&gt; &#x27;82&#x27; &lt;L\( _{82} \)&gt; &lt;mapping data&gt; &#x27;90 00&#x27;</td></tr></table>

<!-- page: 342 -->

<table><tr><td></td><td>4. 7C &lt;L7C&gt; ‘84’&lt;L84&gt; &lt;ephemeral public key&gt; ’90 00’5. 7C &lt;L7C&gt; ‘86’&lt;L86&gt; &lt;authentication token&gt; ’90 00’6. ’90 00’ within a valid SM response7. TRUE8. TRUE</td></tr></table>

3.11.12 Test case EAC2_ISO7816_P_11

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_P_11</td></tr><tr><td>Purpose</td><td>Change PIN, PUK Authentication</td></tr><tr><td>Version</td><td>EAC2_1.02</td></tr><tr><td>Profile</td><td>PACE, CNG PIN PUK</td></tr><tr><td>Preconditions</td><td>1. The PIN MUST NOT have been blocked, deactivated or suspended2. Use VALID PUK for key derivation process</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set AT APDU to the eID Card using PUK mechanism:&#x27;00 22 C1 A4</td></tr><tr><td>2. Send the given General Authenticate APDU to the eID Card to get the encrypted nonce:&#x27;10 86 00 00</td></tr><tr><td>3. Send the given General Authenticate APDU to the eID Card to map the nonce:&#x27;10 86 00 00</td></tr><tr><td>4. Perform key agreement:&#x27;10 86 00 00</td></tr><tr><td>5. Perform mutual authentication:&#x27;00 86 00 00</td></tr><tr><td>6. Send the given Reset Retry Counter APDU to the eID Card.&#x27;0C 2C 02 03</td></tr><tr><td>&lt;Checksum&gt; 00&#x27;</td></tr><tr><td>•</td></tr><tr><td>•</td></tr><tr><td>7. Power off the chip and reinitialize connection</td></tr><tr><td>8. Perform PACE to verify new PIN, e.g. using Test case EAC2_ISO7816_H_2</td></tr></table>

<!-- page: 343 -->

<table><tr><td>Expected results</td><td>1. &#x27;90 00&#x27;2. 7C &lt;L7C&gt; &#x27;80&#x27; &lt;L80&gt; &lt;encrypted nonce&gt; &#x27;90 00&#x27;3. 7C &lt;L7C&gt; &#x27;82&#x27; &lt;L82&gt; &lt;mapping data&gt; &#x27;90 00&#x27;4. 7C &lt;L7C&gt; &#x27;84&#x27; &lt;L84&gt; &lt;ephemeral public key&gt; &#x27;90 00&#x27;5. 7C &lt;L7C&gt; &#x27;86&#x27; &lt;L86&gt; &lt;authentication token&gt; &#x27;90 00&#x27;6. &#x27;90 00&#x27; within a valid SM response7. TRUE8. TRUE</td></tr></table>

# 3.11.13 Test case EAC2_ISO7816_P_12

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_P_12</td></tr><tr><td>Purpose</td><td>Negative test: Change PIN, PUK Authentication</td></tr><tr><td>Version</td><td>EAC2_1.02</td></tr><tr><td>Profile</td><td>PACE, NOT CNG_PIN_PUK</td></tr><tr><td>Preconditions</td><td>1. The PIN MUST NOT have been blocked, deactivated or suspended2. Use VALID PUK for key derivation process</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set AT APDU to the eID Card using PUK mechanism:&#x27;00 22 C1 A4 &lt;Lc&gt; 80 &lt;L80&gt; &lt;PACE OID&gt; 83 01 04 84&lt;L84&gt; &lt;PACE domain&gt;&#x27;PACE OID is a valid PACE OID (e.g. id-PACE-DH-3DES-CBC-CBC) fitting the implemented algorithm.The PACE domain parameter reference is REQUIRED if the domain parameters are ambiguous, i.e. more than one set of domain parameters are available for PACE. The domain parameters are stored in EF.CardAccess.Send the given General Authenticate APDU to the eID Card to get the encrypted nonce:&#x27;10 86 00 00 &lt;Lc&gt; 7C 00 &lt;Le&gt;&#x27;Send the given General Authenticate APDU to the eID Card to map the nonce:&#x27;10 86 00 00 &lt;Lc&gt; 7C &lt;L7C&gt; 81 &lt;L81&gt; &lt;mapping data&gt;&lt;Le&gt;&#x27;Perform key agreement:&#x27;10 86 00 00 &lt;Lc&gt; 7C &lt;L7C&gt; 83 &lt;L83&gt; &lt;ephemeral public key&gt; &lt;Le&gt;&#x27;Perform mutual authentication:&#x27;00 86 00 00 &lt;Lc&gt; 7C &lt;L7C&gt; 85 &lt;L85&gt; &lt;authentication token&gt; &lt;Le&gt;&#x27;Send the given Reset Retry Counter APDU to the eID Card.&#x27;0C 2C 02 03 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; 00&#x27;...&lt;Cryptogram&gt; contains the following encrypted data objects:&#x27;&lt;new PIN&gt;&#x27;</td></tr></table>

<!-- page: 344 -->

<table><tr><td>Expected results</td><td>1. &#x27;90 00&#x27;2. 7C &lt;L7C&gt; &#x27;80&#x27; &lt;L80&gt; &lt;encrypted nonce&gt; &#x27;90 00&#x27;3. 7C &lt;L7C&gt; &#x27;82&#x27; &lt;L82&gt; &lt;mapping data&gt; &#x27;90 00&#x27;4. 7C &lt;L7C&gt; &#x27;84&#x27; &lt;L84&gt; &lt;ephemeral public key&gt; &#x27;90 00&#x27;5. 7C &lt;L7C&gt; &#x27;86&#x27; &lt;L86&gt; &lt;authentication token&gt; &#x27;90 00&#x27;6. &#x27;69 82&#x27;. The error MUST be encoded in a valid Secure Messaging response.</td></tr></table>

# 3.11.14 Test case EAC2_ISO7816_P_13

<table><tr><td>Test-ID</td><td>EAC2_ISO7816_P_13</td></tr><tr><td>Purpose</td><td>Negative test: Unblock PIN, use NEW PIN</td></tr><tr><td>Version</td><td>EAC2_1.02</td></tr><tr><td>Profile</td><td>PACE, NOT CNG_PIN_PUK</td></tr><tr><td>Preconditions</td><td>1. The PIN MUST have been blocked(e.g. using Test case EAC2_ISO7816_P_8)2. Use VALID PUK for key derivation process</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set AT APDU to the eID Card using PUK mechanism:&#x27;00 22 C1 A4</td></tr><tr><td></td><td>&lt;L84&gt;</td></tr><tr><td></td><td>• PACE OID is a valid PACE OID (e.g. id-PACE-DH-3DES-CBC-CBC) fitting the implemented algorithm.• The PACE domain parameter reference is REQUIRED if the domain parameters are ambiguous, i.e. more than one set of domain parameters are available for PACE. The domain parameters are stored in EF.CardAccess.2. Send the given General Authenticate APDU to the eID Card to get the encrypted nonce:&#x27;10 86 00 00</td></tr><tr><td></td><td>3. Send the given General Authenticate APDU to the eID Card to map the nonce:&#x27;10 86 00 00</td></tr><tr><td></td><td>4. Perform key agreement:&#x27;10 86 00 00</td></tr><tr><td></td><td>5. Perform mutual authentication:&#x27;00 86 00 00</td></tr><tr><td></td><td>6. Send the given Reset Retry Counter APDU to the eID Card.&#x27;0C 2C 02 03</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>1. &lt;Cryptogram&gt; contains the following encrypted data objects:&#x27;</td></tr></table>

<!-- page: 345 -->

<table><tr><td></td><td>7. Power off the chip and reinitialize connection8. Send the given MSE: Set AT APDU to the eID Card using OLD PIN mechanism:&#x27;00 22 C1 A4 &lt;Lc&gt; 80 &lt;L80&gt; &lt;PACE OID&gt; 83 01 03 84 &lt;L84&gt; &lt;PACE domain&gt;&#x27;PACE OID is a valid PACE OID (e.g. id-PACE-DH-3DES-CBC-CBC) fitting the implemented algorithm.The PACE domain parameter reference is REQUIRED if the domain parameters are ambiguous, i.e. more than one set of domain parameters are available for PACE. The domain parameters are stored in EF.CardAccess.</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27;7C &lt;L70C&gt; &#x27;80&#x27; &lt;L80&gt; &lt;encrypted nonce&gt; &#x27;90 00&#x27;7C &lt;L70C&gt; &#x27;82&#x27; &lt;L82&gt; &lt;mapping data&gt; &#x27;90 00&#x27;7C &lt;L70C&gt; &#x27;84&#x27; &lt;L84&gt; &lt;ephemeral public key&gt; &#x27;90 00&#x27;7C &lt;L70C&gt; &#x27;86&#x27; &lt;L86&gt; &lt;authentication token&gt; &#x27;90 00&#x27;69 82&#x27;. The error MUST be encoded in a valid Secure Messaging response.7. TRUE8. &#x27;63 C0&#x27;. PIN MUST still be blocked.</td></tr></table>

# 3.11.15 Test case EAC2_ISO7816_P_14

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_P_14</td></tr><tr><td>Purpose</td><td>Change PIN</td></tr><tr><td>Version</td><td>EAC2_1.02</td></tr><tr><td>Profile</td><td>PACE</td></tr><tr><td>Preconditions</td><td>1. The PIN MUST NOT have been blocked, deactivated or suspended2. Use VALID PIN for key derivation process</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set AT APDU to the eID Card using PIN mechanism:&#x27;00 22 C1 A4 &lt;Lc&gt; 80 &lt;L80&gt; &lt;PACE OID&gt; 83 01 03 84&lt;L84&gt; &lt;PACE domain&gt;&#x27;PACE OID is a valid PACE OID (e.g. id-PACE-DH-3DES-CBC-CBC) fitting the implemented algorithm.The PACE domain parameter reference is REQUIRED if the domain parameters are ambiguous, i.e. more than one set of domain parameters are available for PACE. The domain parameters are stored in EF.CardAccess.Send the given General Authenticate APDU to the eID Card to get the encrypted nonce:&#x27;10 86 00 00 &lt;Lc&gt; 7C 00 &lt;Le&gt;&#x27;Send the given General Authenticate APDU to the eID Card to map the nonce:&#x27;10 86 00 00 &lt;Lc&gt; 7C &lt;L7c&gt; 81 &lt;L81&gt; &lt;mapping data&gt;</td></tr></table>

<!-- page: 346 -->

<table><tr><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27;2. 7C &lt;L7C&gt; &#x27;80&#x27; &lt;L80&gt; &lt;encrypted nonce&gt; &#x27;90 00&#x27;3. 7C &lt;L7C&gt; &#x27;82&#x27; &lt;L82&gt; &lt;mapping data&gt; &#x27;90 00&#x27;4. 7C &lt;L7C&gt; &#x27;84&#x27; &lt;L84&gt; &lt;ephemeral public key&gt; &#x27;90 00&#x27;5. 7C &lt;L7C&gt; &#x27;86&#x27; &lt;L86&gt; &lt;authentication token&gt; &#x27;90 00&#x27;6. &#x27;90 00&#x27; within a valid SM response7. TRUE8. TRUE</td></tr></table>

# 3.11.16 Test case EAC2_ISO7816_P_15

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_P_15</td></tr><tr><td>Purpose</td><td>Change PIN via authenticated PIN management</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2, CA2, CNG_PIN_AR</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using PIN, PIN management must be allowed by CHAT2. The Terminal Authentication mechanism MUST have been performed (DV_CERT_17, AT_CERT_17b)3. The Chip Authentication MUST have been performed4. All APDUs are sent as valid Secure Messaging APDUs</td></tr><tr><td>Test scenario</td><td>1. Send the given Reset Retry Counter APDU to the eID Card.&#x27;0C 2C 02 03 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects:&#x27;&lt;new PIN&gt;&#x27;2. Power off the chip and reinitialize connection3. Perform PACE to verify new PIN, e.g. using Test caseEAC2_ISO7816_H_2</td></tr></table>

<!-- page: 347 -->

<table><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid SM response2. TRUE3. TRUE</td></tr></table>

3.11.17 Test case EAC2_ISO7816_P_16

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_P_16</td></tr><tr><td>Purpose</td><td>Change PIN via authenticated PIN management</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2, CA2, NOT CNG_PIN_AR</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using PIN, PIN management must be allowed by CHAT2. The Terminal Authentication mechanism MUST have been performed (DV_CERT_17, AT_CERT_17b)3. The Chip Authentication MUST have been performed4. All APDUs are sent as valid Secure Messaging APDUs</td></tr><tr><td>Test scenario</td><td>1. Send the given Reset Retry Counter APDU to the eID Card.&#x27;0C 2C 02 03 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects:&#x27;&lt;new PIN&gt;&#x27;</td></tr><tr><td>Expected results</td><td>1. &#x27;69 82&#x27; within a valid SM response</td></tr></table>

3.11.18 Test case EAC2_ISO7816_P_17

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_P_17</td></tr><tr><td>Purpose</td><td>Change CAN</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2, CA2, CNG_CAN_AR</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using PIN, PIN management must be allowed by CHAT2. The Terminal Authentication mechanism MUST have been performed (DV_CERT_17, AT_CERT_17b)3. The Chip Authentication MUST have been performed4. All APDUs are sent as valid Secure Messaging APDUs</td></tr><tr><td>Test scenario</td><td>1. Send the given Reset Retry Counter APDU to the eID Card.&#x27;0C 2C 02 02 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects:&#x27;&lt;new CAN&gt;&#x27;2. Power off the chip and reinitialize connection3. Perform PACE to verify new CAN, e.g. using Test caseEAC2_ISO7816_H_1</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid SM response</td></tr></table>

<!-- page: 348 -->

<table><tr><td></td><td>2. TRUE3. TRUE</td></tr></table>

3.11.19 Test case EAC2_ISO7816_P_18

<table><tr><td>Test-ID</td><td>EAC2_ISO7816_P_18</td></tr><tr><td>Purpose</td><td>Change CAN</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PACE, TA2, CA2, NOT CNG_CAN_AR</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using PIN, PIN management must be allowed by CHAT2. The Terminal Authentication mechanism MUST have been performed (DV_CERT_17, AT_CERT_17b)3. The Chip Authentication MUST have been performed4. All APDUs are sent as valid Secure Messaging APDUs</td></tr><tr><td>Test scenario</td><td>1. Send the given Reset Retry Counter APDU to the eID Card.&#x27;0C 2C 02 02 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects:&#x27;&lt;new CAN&gt;&#x27;</td></tr><tr><td>Expected results</td><td>1. &#x27;69 82&#x27; within a valid SM response</td></tr></table>

3.11.20 Test case EAC2_ISO7816_P_19

<table><tr><td>Test-ID</td><td>EAC2_ISO7816_P_19</td></tr><tr><td>Purpose</td><td>Test with deactivated PIN</td></tr><tr><td>Version</td><td>EAC2_1.0, moved Test case EAC2_ISO7816_H_28</td></tr><tr><td>Profile</td><td>PACE</td></tr><tr><td>Preconditions</td><td>1. The PIN MUST have been deactivated</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set AT APDU to the eID Card with PIN: &#x27;00 22 C1 A4</td></tr><tr><td>Expected results</td><td>1. &#x27;62 83&#x27;</td></tr></table>

3.11.21 Test case EAC2_ISO7816_P_20

<table><tr><td>Test-ID</td><td>EAC2_ISO7816_P_20</td></tr><tr><td>Purpose</td><td>Try to change PIN, but NEW PIN is too short</td></tr><tr><td>Version</td><td>EAC2_1.02</td></tr><tr><td>Profile</td><td>PACE</td></tr></table>

<!-- page: 349 -->

<table><tr><td>Preconditions</td><td>1. The PIN MUST NOT have been blocked, deactivated or suspended2. Use VALID PIN for key derivation process</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set AT APDU to the eID Card using PIN mechanism:&#x27;00 22 C1 A4</td></tr><tr><td>Expected results</td><td>1. Send the given PIN must be stored in the eID card.2. Send the given General Authenticate APDU to the eID Card to get the encrypted nonce:&#x27;10 86 00 00</td></tr><tr><td>Expected results</td><td>1. Send the given PIN must be stored in the eID card.2. Send the given General Authenticate APDU to</td></tr></table>

<!-- page: 350 -->

# 3.12 Unit test EAC2_ISO7816_Q Auxiliary Data Verification

This unit covers all tests about eID special functions “auxiliary data verification”, i. e. age verification, document validity verification and Municipality ID verification.

## 3.12.1 Test case EAC2_ISO7816_Q_1

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_Q_1</td></tr><tr><td>Purpose</td><td>Positive age verification test, verification successful, official domestic certificate</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, AUX</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using PIN, age verification must be allowed by CHAT2. The Terminal Authentication mechanism MUST have been performed (DV_CERT_17, AT_CERT_17f)3. Auxiliary data with valid Date of Birth data object MUST have been sent by authorized terminal during Terminal Authentication mechanism. The date of birth MUST fit the required age.4. The Chip Authentication MUST have been performed5. The eID application MUST have been selected6. All APDUs are sent as valid Secure Messaging APDUs</td></tr><tr><td>Test scenario</td><td>1. Send the given Verify APDU to the eID Card.`8C 20 80 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects:&lt;id-DateOfBirth&gt;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response.</td></tr></table>

## 3.12.2 Test case EAC2_ISO7816_Q_2

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_Q_2</td></tr><tr><td>Purpose</td><td>Positive age verification test, verification fails, official domestic certificate</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, AUX</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using PIN, age verification must be allowed by CHAT2. The Terminal Authentication mechanism MUST have been performed (DV_CERT_17, AT_CERT_17f)3. Auxiliary data with valid Date of Birth data object MUST have been sent by authorized terminal during Terminal Authentication mechanism. The date of birth MUST NOT fit the required age.4. The Chip Authentication MUST have been performed5. The eID application MUST have been selected6. All APDUs are sent as valid Secure Messaging APDUs</td></tr></table>

<!-- page: 351 -->

<table><tr><td>Test scenario</td><td>1. Send the given Verify APDU to the eID Card.&#x27;8C 20 80 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects:&lt;id-DateOfBirth&gt;</td></tr><tr><td>Expected results</td><td>1. &#x27;63 00&#x27;. The error MUST be encoded in a valid Secure Messaging response.</td></tr></table>

# 3.12.3 Test case EAC2_ISO7816_Q_3

<table><tr><td>Test-ID</td><td>EAC2_ISO7816_Q_3</td></tr><tr><td>Purpose</td><td>Age verification test with unauthorized terminal, official domestic certificate</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, AUX</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using PIN, age verification must be allowed by CHAT2. The Terminal Authentication mechanism MUST have been performed (DV_CERT_17, AT_CERT_17a)3. Auxiliary data with valid Date of Birth data object MUST have been sent by unauthorized terminal during Terminal Authentication mechanism.4. The Chip Authentication MUST have been performed5. The eID application MUST have been selected6. All APDUs are sent as valid Secure Messaging APDUs</td></tr><tr><td>Test scenario</td><td>1. Send the given Verify APDU to the eID Card.&#x27;8C 20 80 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects:&lt;id-DateOfBirth&gt;</td></tr><tr><td>Expected results</td><td>1. &#x27;69 82&#x27;. The error MUST be encoded in a valid Secure Messaging response.</td></tr></table>

# 3.12.4 Test case EAC2_ISO7816_Q_4

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_Q_4</td></tr><tr><td>Purpose</td><td>Age verification test with authorized terminal but without auxiliary data transmission, official domestic certificate</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, AUX</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using PIN, age verification must be allowed by CHAT2. The Terminal Authentication mechanism MUST have been performed without optional transmission of auxiliary data (DV_CERT_17, AT_CERT_17f)3. The Chip Authentication MUST have been performed4. The eID application MUST have been selected</td></tr></table>

<!-- page: 352 -->

<table><tr><td></td><td>5. All APDUs are sent as valid Secure Messaging APDUs</td></tr><tr><td>Test scenario</td><td>1. Send the given Verify APDU to the eID Card.‘8C 20 80 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00’• &lt;Cryptogram&gt; contains the following encrypted data objects:&lt;id-DateOfBirth&gt;</td></tr><tr><td>Expected results</td><td>1. ’6A 88’. The error MUST be encoded in a valid Secure Messaging response.</td></tr></table>

# 3.12.5 Test case EAC2_ISO7816_Q_5

<table><tr><td>Test-ID</td><td>EAC2_ISO7816_Q_5</td></tr><tr><td>Purpose</td><td>Positive age verification test, verification successful, non-official certificate</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, AUX</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using PIN, age verification must be allowed by CHAT2. The Terminal Authentication mechanism MUST have been performed (DV_CERT_18, AT_CERT_18f)3. Auxiliary data with valid Date of Birth data object MUST have been sent by authorized terminal during Terminal Authentication mechanism. Date of birth MUST fit the required age.4. The Chip Authentication MUST have been performed5. The eID application MUST have been selected6. All APDUs are sent as valid Secure Messaging APDUs</td></tr><tr><td>Test scenario</td><td>1. Send the given Verify APDU to the eID Card.&#x27;8C 20 80 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects:&lt;id-DateOfBirth&gt;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response</td></tr></table>

# 3.12.6 Test case EAC2_ISO7816_Q_6

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_Q_6</td></tr><tr><td>Purpose</td><td>Positive document validity verification test, verification successful, official domestic certificate</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, AUX</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using PIN2. The Terminal Authentication mechanism MUST have been performed (DV_CERT_17, AT_CERT_17g)3. Auxiliary data with valid Document Validity data object MUST have been sent by authorized terminal during Terminal Authentication mechanism. Its</td></tr></table>

<!-- page: 353 -->

<table><tr><td></td><td>date MUST fit document validity, i.e. &lt;expiration date&gt;-1 .4. The Chip Authentication MUST have been performed5. The eID application MUST have been selected6. All APDUs are sent as valid Secure Messaging APDUs</td></tr><tr><td>Test scenario</td><td>1. Send the given Verify APDU to the eID Card.&#x27;8C 20 80 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects:&lt;id-DateOfExpiry&gt;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response.</td></tr></table>

# 3.12.7 Test case EAC2_ISO7816_Q_7

<table><tr><td>Test-ID</td><td>EAC2_ISO7816_Q_7</td></tr><tr><td>Purpose</td><td>Document validity verification test, verification fails, official domestic certificate</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, AUX</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using PIN2. The Terminal Authentication mechanism MUST have been performed (DV_CERT_17, AT_CERT_17g)3. Auxiliary data with valid Document Validity data object MUST have been sent by authorized terminal during Terminal Authentication mechanism. Its date MUST NOT fit document validity, i.e.</td></tr><tr><td>Test scenario</td><td>1. Send the given Verify APDU to the eID Card.&#x27;8C 20 80 00</td></tr><tr><td>Expected results</td><td>1. &#x27;6C 00&#x27;. The error MUST be encoded in a valid Secure Messaging response.</td></tr></table>

# 3.12.8 Test case EAC2_ISO7816_Q_8

<table><tr><td>Test-ID</td><td>EAC2_ISO7816_Q_8</td></tr><tr><td>Purpose</td><td>Document Validity verification test with authorized terminal but without auxiliary data transmission, official domestic certificate</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, AUX</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using PIN2. The Terminal Authentication mechanism MUST have been performed without optional transmission of auxiliary data (DV_CERT_17,</td></tr></table>

<!-- page: 354 -->

<table><tr><td></td><td>AT_CERT_17g)3. The Chip Authentication MUST have been performed4. The eID application MUST have been selected5. All APDUs are sent as valid Secure Messaging APDUs</td></tr><tr><td>Test scenario</td><td>1. Send the given Verify APDU to the eID Card.&#x27;8C 20 80 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects:&lt;id-DateOfExpiry&gt;</td></tr><tr><td>Expected results</td><td>1. &#x27;6A 88&#x27;. The error MUST be encoded in a valid Secure Messaging response.</td></tr></table>

# 3.12.9 Test case EAC2_ISO7816_Q_9

<table><tr><td>Test-ID</td><td>EAC2_ISO7816_Q_9</td></tr><tr><td>Purpose</td><td>Positive Document Validity verification test, verification successful, non-official certificate</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, AUX</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using PIN2. The Terminal Authentication mechanism MUST have been performed (DV_CERT_18, AT_CERT_18g)3. Auxiliary data with valid Document Validity data object MUST have been sent by authorized terminal during Terminal Authentication mechanism. Document Validity MUST include the current date.4. The Chip Authentication MUST have been performed5. The eID application MUST have been selected6. All APDUs are sent as valid Secure Messaging APDUs</td></tr><tr><td>Test scenario</td><td>1. Send the given Verify APDU to the eID Card.`8C 20 80 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects:&lt;id-DateOfExpiry&gt;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response.</td></tr></table>

# 3.12.10 Test case EAC2_ISO7816_Q_10

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_Q_10</td></tr><tr><td>Purpose</td><td>Positive Municipality ID verification test, verification successful, official domestic certificate</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, AUX</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using PIN, Municipality ID verification must be allowed by CHAT</td></tr></table>

<!-- page: 355 -->

<table><tr><td></td><td>2. The Terminal Authentication mechanism MUST have been performed (DV_CERT_17, AT_CERT_17g)3. Auxiliary data with valid Municipality ID data object MUST have been sent by authorized terminal during Terminal Authentication mechanism. Municipality ID MUST fit the required ID.4. The Chip Authentication MUST have been performed5. The eID application MUST have been selected6. All APDUs are sent as valid Secure Messaging APDUs</td></tr><tr><td>Test scenario</td><td>1. Send the given Verify APDU to the eID Card.&#x27;8C 20 80 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects:&lt;id-MunicipalityID&gt;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response.</td></tr></table>

# 3.12.11 Test case EAC2_ISO7816_Q_11

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_Q_11</td></tr><tr><td>Purpose</td><td>MunicipalityID verification test, verification fails, official domestic certificate</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, AUX</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using PIN, Municipality ID verification must be allowed by CHAT2. The Terminal Authentication mechanism MUST have been performed (DV_CERT_17, AT_CERT_17g)1. Auxiliary data with valid MunicipalityID data object MUST have been sent by authorized terminal during Terminal Authentication mechanism. MunicipalityID MUST NOT fit the required ID.2. The Chip Authentication MUST have been performed3. The eID application MUST have been selected4. All APDUs are sent as valid Secure Messaging APDUs</td></tr><tr><td>Test scenario</td><td>1. Send the given Verify APDU to the eID Card.&#x27;8C 20 80 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects:&lt;id-MunicipalityID&gt;</td></tr><tr><td>Expected results</td><td>1. &#x27;63 00&#x27;. The error MUST be encoded in a valid Secure Messaging response.</td></tr></table>

# 3.12.12 Test case EAC2_ISO7816_Q_12

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_Q_12</td></tr><tr><td>Purpose</td><td>MunicipalityID verification test with unauthorized terminal, official domestic certificate</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr></table>

<!-- page: 356 -->

<table><tr><td>Profile</td><td>eID, AUX</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using PIN, Municipality ID verification must be allowed by CHAT2. The Terminal Authentication mechanism MUST have been performed (DV_CERT_17, AT_CERT_17a)3. Auxiliary data with valid MunicipalityID data object MUST have been sent by unauthorized terminal during Terminal Authentication mechanism.4. The Chip Authentication MUST have been performed5. The eID application MUST have been selected6. All APDUs are sent as valid Secure Messaging APDUs</td></tr><tr><td>Test scenario</td><td>1. Send the given Verify APDU to the eID Card.&#x27;8C 20 80 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects:&lt;id-MunicipalityID&gt;</td></tr><tr><td>Expected results</td><td>1. &#x27;69 82&#x27;. The error MUST be encoded in a valid Secure Messaging response.</td></tr></table>

# 3.12.13 Test case EAC2_ISO7816_Q_13

<table><tr><td>Test-ID</td><td>EAC2_ISO7816_Q_13</td></tr><tr><td>Purpose</td><td>MunicipalityID verification test with authorized terminal but without auxiliary data transmission, official domestic certificate</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, AUX</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using PIN, Municipality ID verification must be allowed by CHAT2. The Terminal Authentication mechanism MUST have been performed without optional transmission of auxiliary data (DV_CERT_17, AT_CERT_17g)3. The Chip Authentication MUST have been performed4. The eID application MUST have been selected5. All APDUs are sent as valid Secure Messaging APDUs</td></tr><tr><td>Test scenario</td><td>1. Send the given Verify APDU to the eID Card.&#x27;8C 20 80 00</td></tr><tr><td>Expected results</td><td>1. &#x27;6A 88&#x27;. The error MUST be encoded in a valid Secure Messaging response.</td></tr></table>

# 3.12.14 Test case EAC2_ISO7816_Q_14

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_Q_14</td></tr><tr><td>Purpose</td><td>Positive MunicipalityID verification test, verification successful, non-official</td></tr></table>

<!-- page: 357 -->

<table><tr><td></td><td>certificate</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, AUX</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using PIN, Municipality ID verification must be allowed by CHAT2. The Terminal Authentication mechanism MUST have been performed (DV_CERT_18, AT_CERT_18g)3. Auxiliary data with valid MunicipalityID data object MUST have been sent by authorized terminal during Terminal Authentication mechanism. MunicipalityID MUST fit the required ID.4. The Chip Authentication MUST have been performed5. The eID application MUST have been selected6. All APDUs are sent as valid Secure Messaging APDUs</td></tr><tr><td>Test scenario</td><td>1. Send the given Verify APDU to the eID Card.&#x27;8C 20 80 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects:&lt;id-MunicipalityID&gt;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response</td></tr></table>

# 3.12.15 Test case EAC2_ISO7816_Q_15

<table><tr><td>Test-ID</td><td>EAC2_ISO7816_Q_15</td></tr><tr><td>Purpose</td><td>Positive Municipality ID verification test, verification successful, official domestic certificate, check leftmost part of Municipality ID</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, AUX</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using PIN, Municipality ID verification must be allowed by CHAT2. The Terminal Authentication mechanism MUST have been performed (DV_CERT_17, AT_CERT_17g)3. Auxiliary data with valid Municipality ID data object MUST have been sent by authorized terminal during Terminal Authentication mechanism. MunicipalityID is truncated but the leftmost bytes MUST fit the required ID.4. The Chip Authentication MUST have been performed5. The eID application MUST have been selected6. All APDUs are sent as valid Secure Messaging APDUs</td></tr><tr><td>Test scenario</td><td>1. Send the given Verify APDU to the eID Card.&#x27;8C 20 80 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects:&lt;id-MunicipalityID&gt;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response.</td></tr></table>

<!-- page: 358 -->

3.12.16 Test case EAC2_ISO7816_Q_16

<table><tr><td>Test-ID</td><td>EAC2_ISO7816_Q_16</td></tr><tr><td>Purpose</td><td>Positive MunicipalityID verification test, verification successful, non-official certificate, check leftmost part of Municipality ID</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, AUX</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using PIN, Municipality ID verification must be allowed by CHAT2. The Terminal Authentication mechanism MUST have been performed (DV_CERT_18, AT_CERT_18g)3. Auxiliary data with valid MunicipalityID data object MUST have been sent by authorized terminal during Terminal Authentication mechanism. MunicipalityID is truncated but the leftmost bytes MUST fit the required ID.4. The Chip Authentication MUST have been performed5. The eID application MUST have been selected6. All APDUs are sent as valid Secure Messaging APDUs</td></tr><tr><td>Test scenario</td><td>1. Send the given Verify APDU to the eID Card.&#x27;8C 20 80 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects:&lt;id-MunicipalityID&gt;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response</td></tr></table>

3.12.17 Test case EAC2_ISO7816_Q_17

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_Q_17</td></tr><tr><td>Purpose</td><td>Positive test with two Discretionary Data Templates in Authentication Data Object containing age verification data and document validity verification data, The verification must be successful with an official domestic certificate</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Profile</td><td>eID, AUX</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using PIN, age verification and document verification must be allowed by CHAT2. The Terminal Authentication mechanism MUST have been performed (DV_CERT_17, AT_CERT_17f)3. Auxiliary data with valid Date of Birth data object and document validity data object MUST have been sent by an authorized terminal during Terminal Authentication mechanism. The date of birth and document validity MUST fit the required age and validity.4. The Chip Authentication MUST have been performed5. The eID application MUST have been selected6. All APDUs are sent as valid Secure Messaging APDUs</td></tr><tr><td>Test scenario</td><td>1. Send the given Verify APDU to the eID Card.</td></tr></table>

<!-- page: 359 -->

<table><tr><td></td><td>&#x27;8C 20 80 00</td><td></td><td></td></tr></table>

# 3.12.18 Test case EAC2_ISO7816_Q_18

<table><tr><td>Test-ID</td><td>EAC2_ISO7816_Q_18</td></tr><tr><td>Purpose</td><td>Positive test with three Discretionary Data Templates in Authentication Data Object containing age verification data, document validity verification data and MunicipalityID verification data. The verification must be successful with an official domestic certificate</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Profile</td><td>eID, AUX</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using PIN, age verification and document verification must be allowed by CHAT2. The Terminal Authentication mechanism MUST have been performed (DV_CERT_17, AT_CERT_17j)3. Auxiliary data with valid Date of Birth data object, document validity data object and MunicipalityID data object MUST have been sent by an authorized terminal during Terminal Authentication mechanism. The date of birth, document validity and MunicipalityID MUST fit the required age, validity and MunicipalityID.4. The Chip Authentication MUST have been performed5. The eID application MUST have been selected6. All APDUs are sent as valid Secure Messaging APDUs</td></tr><tr><td>Test scenario</td><td>1. Send the given Verify APDU to the eID Card.&#x27;8C 20 80 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;&lt;Cryptogram&gt; contains the following encrypted data objects:&lt;id-DateOfBirth&gt;2. Send the given Verify APDU to the eID Card.&#x27;8C 20 80 00 &lt;Lc&gt; 87&lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;&lt; Cryptogram&gt; contains the following encrypted data objects:&lt;id-DateOfExpiry&gt;3. Send the given Verify APDU to the eID Card.&#x27;8C 20 80 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;</td></tr></table>

<!-- page: 360 -->

<table><tr><td></td><td>•</td><td></td></tr><tr><td>Expected results</td><td>1.</td><td>‘90 00’ within a valid Secure Messaging response.2.</td></tr><tr><td></td><td>2.</td><td>‘90 00’ within a valid Secure Messaging response.3.</td></tr></table>

# 3.12.19 Test case EAC2_ISO7816_Q_19

<table><tr><td>Test-ID</td><td>EAC2_ISO7816_Q_19</td></tr><tr><td>Purpose</td><td>Positive test with two Discretionary Data Templates of same type in Authentication Data Object containing two age verification data objects with same OID. The verification of last the data object must be successful with an official domestic certificate</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Profile</td><td>eID, AUX</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using PIN, age verification and document verification must be allowed by CHAT2. The Terminal Authentication mechanism MUST have been performed (DV_CERT_17, AT_CERT_17f)3. Auxiliary data with two valid Date of Birth data objects MUST have been sent by an authorized terminal during Terminal Authentication mechanism. The first date of birth MUST NOT fit the required age, the second date of birth MUST fit the required age.4. The Chip Authentication MUST have been performed5. The eID application MUST have been selected6. All APDUs are sent as valid Secure Messaging APDUs</td></tr><tr><td>Test scenario</td><td>1. Send the given Verify APDU to the eID Card.&#x27;8C 20 80 00</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response.</td></tr></table>

# 3.12.20 Test case EAC2_ISO7816_Q_20

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_Q_20</td></tr><tr><td>Purpose</td><td>Negative test with two Discretionary Data Templates of the same type in the Authentication Data Object containing two age verification data objects with the same OID. The verification of last the data object must fail with an official domestic certificate</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Profile</td><td>eID, AUX</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using PIN, age verification and document verification must be allowed by CHAT2. The Terminal Authentication mechanism MUST have been performed</td></tr></table>

<!-- page: 361 -->

<table><tr><td></td><td>(DV_CERT_17, AT_CERT_17f)3. Auxiliary data with two valid Date of Birth data objects MUST have been sent by an authorized terminal during Terminal Authentication mechanism. The first date of birth MUST fit the required age, the second date of birth MUST NOT fit the required age.4. The Chip Authentication MUST have been performed5. The eID application MUST have been selected6. All APDUs are sent as valid Secure Messaging APDUs</td></tr><tr><td>Test scenario</td><td>1. Send the given Verify APDU to the eID Card.&#x27;8C 20 80 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;&lt;Cryptogram&gt; contains the following encrypted data objects:&lt;id-DateOfBirth&gt;</td></tr><tr><td>Expected results</td><td>1. Checking error in a valid Secure Messaging response.</td></tr></table>

# 3.12.21 Test case EAC2_ISO7816_Q_21

<table><tr><td>Test-ID</td><td>EAC2_ISO7816_Q_21</td></tr><tr><td>Purpose</td><td>Age verification test with authorized terminal but invalid auxiliary data object (wrong tag) and an official domestic certificate</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Profile</td><td>eID, AUX</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using PIN, age verification must be allowed by CHAT2. The Terminal Authentication mechanism MUST have been performed with invalid (wrong tag 0x72 instead of 0x73) auxiliary data (DV_CERT_17, AT_CERT_17f)3. The Chip Authentication MUST have been performed4. The eID application MUST have been selected5. All APDUs are sent as valid Secure Messaging APDUs</td></tr><tr><td>Test scenario</td><td>1. Send the given Verify APDU to the eID Card.&#x27;8C 20 80 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects:&lt;id-DateOfBirth&gt;</td></tr><tr><td>Expected results</td><td>1. &#x27;6A 88&#x27;. The error MUST be encoded in a valid Secure Messaging response.</td></tr></table>

# 3.12.22 Test case EAC2_ISO7816_Q_22

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_Q_22</td></tr><tr><td>Purpose</td><td>Age verification test with authorized terminal but invalid auxiliary data object wrong OID tag) and an official domestic certificate</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Profile</td><td>eID, AUX</td></tr></table>

<!-- page: 362 -->

<table><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using PIN, age verification must be allowed by CHAT2. The Terminal Authentication mechanism MUST have been performed with invalid (wrong tag 0x07 instead of 0x06 for OID) auxiliary data (DV_CERT_17, AT_CERT_17f)3. The Chip Authentication MUST have been performed4. The eID application MUST have been selected5. All APDUs are sent as valid Secure Messaging APDUs</td></tr><tr><td>Test scenario</td><td>1. Send the given Verify APDU to the eID Card.&#x27;8C 20 80 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects:&lt;id-DateOfBirth&gt;</td></tr><tr><td>Expected results</td><td>1. &#x27;6A 88&#x27;. The error MUST be encoded in a valid Secure Messaging response.</td></tr></table>

# 3.13 Unit test EAC2_ISO7816_R Restricted Identification

This unit covers all tests about eID special function “restricted identification”.

Note: This test unit has to be performed for each key specified in ICS.

## 3.13.1 Test case EAC2_ISO7816_R_1

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_R_1</td></tr><tr><td>Purpose</td><td>Positive test for Restricted Identification, official domestic certificate</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, RI</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed, restricted identification must be allowed by CHAT2. The Terminal Authentication MUST have been performed (DV_CERT_17, AT_CERT_17c)3. The Chip Authentication MUST have been performed4. The eID application MUST have been selected5. All APDUs are sent as valid secure messaging APDUs</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE:Set AT APDU to the eID Card:&#x27;0C 22 41 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects:&#x27;80&#x27; &lt;L80&gt; &lt;id-RI-x&gt; &#x27;84&#x27; &lt;L84&gt; &lt;RefKeyID&gt;2. Send the given General Authenticate APDU to the eID Card:&#x27;0C 86 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 97 &lt;L97&gt;&lt;Ne&gt; 8E 08 &lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the sector public key PKsector</td></tr></table>

<!-- page: 363 -->

<table><tr><td></td><td>7C &lt;L7C&gt; &#x27;A0&#x27; &lt;LAD&gt; &lt;PKSector&gt;, Hash(PKSector) MUST fit the hash value encoded in AT_CERT_17c</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response2. 7C &lt;L7C&gt; &#x27;81&#x27; &lt;L81&gt; &lt;ISectorPICC&gt; &#x27;90 00&#x27; in valid Secure Messaging response</td></tr></table>

# 3.13.2 Test case EAC2_ISO7816_R_2

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_R_2</td></tr><tr><td>Version</td><td>deleted in version 1.00 RC</td></tr></table>

# 3.13.3 Test case EAC2_ISO7816_R_3

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_R_3</td></tr><tr><td>Purpose</td><td>Test for Restricted Identification with unauthorized terminal, official domestic certificate</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, RI</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed, restricted identification must NOT be allowed by CHAT2. The Terminal Authentication MUST have been performed (DV_CERT_17, AT_CERT_17c)3. The Chip Authentication MUST have been performed4. The eID application MUST have been selected5. All APDUs are sent as valid secure messaging APDUs</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE:Set AT APDU to the eID Card:‘0C 22 41 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00’• &lt;Cryptogram&gt; contains the following encrypted data objects:‘80’ &lt;L80&gt; &lt;id-RI-x&gt; &#x27;84&#x27; &lt;L84&gt; &lt;RefKeyID&gt;2. Send the given General Authenticate APDU to the eID Card:‘0C 86 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 97 &lt;L97&gt;&lt;Ne&gt; 8E 08 &lt;Checksum&gt; &lt;Le&gt;’• &lt;Cryptogram&gt; contains the sector public key PKsector7C &lt;L77c&gt; &#x27;A0&#x27; &lt;L_A0&gt; &lt;PKsector&gt;, Hash(PKsector) MUST fit the hash value encoded in AT_CERT_17c</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response.2. expected result is CONDITIONAL:For private keys with “authorized only” attribute set:&#x27;69 82&#x27;. The error MUST be encoded in a valid Secure Messaging response.For private keys with “authorized only” attribute NOT set:7C &lt;L_77c&gt; ‘81’&lt;L81&gt; &lt;ISectorPICC&gt; &#x27;90 00&#x27; in valid Secure Messaging response</td></tr></table>

<!-- page: 364 -->

# 3.13.4 Test case EAC2_ISO7816_R_4

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_R_4</td></tr><tr><td>Version</td><td>deleted in version 1.00 RC</td></tr></table>

# 3.13.5 Test case EAC2_ISO7816_R_5

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_R_5</td></tr><tr><td>Purpose</td><td>Test for Restricted Identification with unsupported algorithm, official domestic Certificate</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, RI</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed, restricted identification must be allowed by CHAT2. The Terminal Authentication MUST have been performed (DV_CERT_17, AT_CERT_17c)3. The Chip Authentication MUST have been performed4. The eID application MUST have been selected5. All APDUs are sent as valid secure messaging APDUs</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE:Set AT APDU to the eID Card:&#x27;0C 22 41 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects:&#x27;80&#x27; &lt;L80&gt; &lt;BadOID&gt; &#x27;84&#x27; &lt;L84&gt; &lt;RefKeyID&gt;(Use 0.4.0.127.0.7.2.2.2.5.1 as BadOID)</td></tr><tr><td>Expected results</td><td>1. Checking error in valid Secure Messaging response</td></tr></table>

# 3.13.6 Test case EAC2_ISO7816_R_6

<table><tr><td>Test-ID</td><td>EAC2_ISO7816_R_6</td></tr><tr><td>Purpose</td><td>Test for Restricted Identification with invalid sector public key, official domestic Certificate</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, RI</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed, restricted identification must be allowed by CHAT2. The Terminal Authentication MUST have been performed (DV_CERT_17, AT_CERT_17c)3. The Chip Authentication MUST have been performed4. The eID application MUST have been selected5. All APDUs are sent as valid secure messaging APDUs</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE:Set AT APDU to the eID Card:&#x27;0C 22 41 A4</td></tr></table>

<!-- page: 365 -->

<table><tr><td></td><td>&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects:&#x27;80&#x27; &lt;L80&gt; &lt;id-RI-x&gt; &#x27;84&#x27; &lt;L84&gt; &lt;RefKeyID&gt;2. Send the given General Authenticate APDU to the eID Card:&#x27;0C 86 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 97 &lt;L97&gt;&lt;Ne&gt; 8E 08 &lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains an invalid sector public key BAD_PKSector7C &lt;L7C&gt; &#x27;A0&#x27; &lt;L80&gt; &lt;BAD_PKSector&gt;• &lt;BAD_PKSector&gt; is a sector public key which MUST differ from&lt;PKSector&gt;, i. e. hash(&lt;BAD_PKSector&gt;) MUST differ from the hashvalue encoded within terminal sector extension in AT_CERT_17c</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response2. &#x27;63 00&#x27; or &#x27;6A 80&#x27;. The error MUST be encoded in a valid SecureMessaging response.</td></tr></table>

# 3.13.7 Test case EAC2_ISO7816_R_7

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_R_7</td></tr><tr><td>Version</td><td>deleted in version 1.00 RC</td></tr></table>

# 3.13.8 Test case EAC2_ISO7816_R_8

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_R_8</td></tr><tr><td>Purpose</td><td>Positive test for Restricted Identification, non-official Certificate</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, RI</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed, restricted identification must be allowed by CHAT2. The Terminal Authentication MUST have been performed (DV_CERT_18, AT_CERT_18c)3. The Chip Authentication MUST have been performed4. The eID application MUST have been selected5. All APDUs are sent as valid secure messaging APDUs</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE:Set AT APDU to the eID Card:‘0C 22 41 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00’• &lt;Cryptogram&gt; contains the following encrypted data objects:‘80’ &lt;L80&gt; &lt;id-RI-x&gt; &#x27;84&#x27; &lt;L84&gt; &lt;RefKeyID&gt;2. Send the given General Authenticate APDU to the eID Card:‘0C 86 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 97 &lt;L97&gt;&lt;Ne&gt; 8E 08 &lt;Checksum&gt; &lt;Le&gt;’• &lt;Cryptogram&gt; contains the sector public key PKSector7C &lt;L7C&gt; &#x27;A0&#x27; &lt;L8A0&gt; &lt;PKSector&gt;, Hash(PKSector) MUST fit the hash value encoded in AT CERT 18c</td></tr></table>

<!-- page: 366 -->

<table><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response2. 7C &lt;L7C&gt; &#x27;81&#x27; &lt;L81&gt; &lt;ISectorPICC&gt; &#x27;90 00&#x27; in valid Secure Messaging response</td></tr></table>

# 3.13.9 Test case EAC2_ISO7816_R_9

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_R_9</td></tr><tr><td>Version</td><td>deleted in version 1.00 RC</td></tr></table>

# 3.13.10 Test case EAC2_ISO7816_R_10

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_R_10</td></tr><tr><td>Purpose</td><td>Positive test for Restricted Identification, checking identical calculation of sector identifier</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, RI</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed, restricted identification must be allowed by CHAT2. The Terminal Authentication MUST have been performed (DV_CERT_24 AT_CERT_24)3. The Chip Authentication MUST have been performed4. The eID application MUST have been selected5. All APDUs are sent as valid secure messaging APDUs</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE:Set AT APDU to the eID Card:‘0C 22 41 A4</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td rowspan="2">2. Send the given General Authenticate APDU to the eID Card:‘0C 86 00 00</td></tr><tr><td></td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td></td></tr></table>

<!-- page: 367 -->

<table><tr><td></td><td>•</td><td></td></tr><tr><td></td><td>7C</td><td></td></tr><tr><td></td><td>7.</td><td></td></tr><tr><td>Expected results</td><td>1.</td><td></td></tr><tr><td></td><td>2.</td><td></td></tr><tr><td></td><td>3.</td><td></td></tr><tr><td></td><td>4.</td><td></td></tr><tr><td></td><td>5.</td><td></td></tr><tr><td></td><td>6.</td><td></td></tr><tr><td></td><td>7.</td><td></td></tr></table>

# 3.13.11 Test case EAC2_ISO7816_R_11

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_R_11</td></tr><tr><td>Version</td><td>deleted in version 1.00 RC</td></tr></table>

# 3.13.12 Test case EAC2_ISO7816_R_12

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_R_12</td></tr><tr><td>Purpose</td><td>Positive test for Restricted Identification, checking different calculation of sector identifier with different sector public keys and identical secret key, “migration scenario”</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, RI</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed, restricted identification must be allowed by CHAT2. The Terminal Authentication MUST have been performed (DV_CERT_24 AT_CERT_24)3. The Chip Authentication MUST have been performed4. The eID application MUST have been selected5. All APDUs are sent as valid secure messaging APDUs</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE:Set AT APDU to the eID Card:‘0C 22 41 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00’• &lt;Cryptogram&gt; contains the following encrypted data objects:‘80’ &lt;L80&gt; &lt;id-RI-x&gt; ‘84’ &lt;L84&gt; &lt;RefKeyID&gt;2. Send the given General Authenticate APDU to the eID Card:‘0C 86 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 97 &lt;L97&gt;&lt;Ne&gt; 8E 08 &lt;Checksum&gt; &lt;Le&gt;’• &lt;Cryptogram&gt; contains the sector public key PKsector7C &lt;L7C&gt; ‘A0’ &lt;L_A0&gt; &lt;PKsector1&gt;, Hash(PKsector1) MUST fit the</td></tr></table>

<!-- page: 368 -->

<table><tr><td></td><td>first hash value encoded in AT_CERT_243. Store returned</td></tr><tr><td></td><td>3. Store returned</td></tr><tr><td></td><td>4. Send the given MSE:Set AT APDU to the eID Card:&#x27;0C 22 41 A4</td></tr><tr><td></td><td>&lt;Checksum&gt; 00&#x27;</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>5. Send the given General Authenticate APDU to the eID Card:&#x27;0C 86 00 00</td></tr><tr><td></td><td>&lt;Ne&gt; 8E 08</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>•</td></tr><tr><td></td><td>6. Stored</td></tr><tr><td></td><td>Expected results</td></tr><tr><td></td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response</td></tr><tr><td></td><td>2. &#x27;7C</td></tr><tr><td></td><td>3. true</td></tr><tr><td></td><td>4. &#x27;90 00&#x27; within a valid Secure Messaging response</td></tr><tr><td></td><td>5. &#x27;7C</td></tr><tr><td></td><td>6. true</td></tr></table>

<!-- page: 369 -->

# 3.14 Unit test EAC2_ISO7816_T_Envelope mechanism

This unit covers all tests about the envelope mechanism that can be used as an alternative to Extended Length. During this mechanism the commands ENVELOPE and GET RESPONSE are used to transmit commands or data in separate chunks. This mechanism can be used if the terminal or chip do not support Extended Length.

## 3.14.1 Test case EAC2_ISO7816_T_1

<!-- page: 370 -->

<table><tr><td>Test-ID</td><td>EAC2_ISO7816_T_1</td></tr><tr><td>Purpose</td><td>Positive test of the ENVELOPE / GET RESPONSE mechanism where a chain of Envelope commands is sent to the ID card. This test case is based on ISO7816_J_1.</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Profile</td><td>eID, TA2, ENV</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. All envelope commands must be sent in plain, all enveloped APDUs are sent as valid SecureMessaging APDUs.3. All enveloped response data MUST be SM protected.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6 &lt;\( L_e \)&gt; 87 &lt;\( L_{87} \)&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;Certification Authority Reference&gt;• The Certification Authority Reference MUST be used as returned by the PACE mechanism.2. Send the following Envelope command without SM&#x27;10 C2 00 00 &lt;\( L_e \)&gt; &lt;enveloped command&gt;&#x27; with the following enveloped command (&lt;enveloped command&gt;) to the ID Card and a chunk size of 128 bytes:Send the appropriate DV-Certificate as specified in the “Certificate Set 1” chapter as DV_CERT_1.&#x27;0C 2A 00 BE &lt;\( L_e \)&gt; 87 &lt;\( L_{87} \)&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; &lt;\( L_e \)&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;\( L_{7F4E} \)&gt; &lt;certificate body&gt;5F 37 &lt;\( L_{5F37} \)&gt; &lt;certificate signature&gt;Dependent on the length of the Verify Certificate command above, the Envelope command must be sent several times. The last Envelope command must use the CLA byte ‘00’to signal the last element of the chain.Send the following Get Response command to the ID card:&#x27;00 C0 00 00 00&#x27;Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;\( L_{c} \)&gt; 87 &lt;\( L_{87} \)&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;\( L_{83} \)&gt; &lt;Certification Authority Reference&gt;The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.Send the following Envelope command without SM&#x27;10 C2 00 00 &lt;\( L_{c} \)&gt; &lt;enveloped command&gt;’with the following enveloped command (&lt;enveloped command&gt;) to the ID Card and a chunk size of 128 bytes similar to step 2:</td></tr></table>

<!-- page: 371 -->

<table><tr><td></td><td>Send the appropriate IS-Certificate as specified in the “Certificate Set 1” chapter as IS_CERT_1.‘0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E08 &lt;Checksum&gt; &lt;Le&gt;’• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;Dependent on the length of the Verify Certificate command above, the Envelope command must be sent several times. The last Envelope command must use the CLA byte ‘00’to signal the last element of the chain.6. Send the following Get Response command to the eID Card:‘00 C0 00 00 00’</td></tr><tr><td>Expected results</td><td>1. ’90 00’ within a valid Secure Messaging response2. All Envelope commands must return ‘90 00’ in plain, except the last Envelope command must return ‘61 xx’3. Get Response command must return ‘90 00’ in plainThe enveloped Verify Certificate command must return ‘90 00’ within a valid Secure Messaging response4. ‘90 00’ within a valid Secure Messaging response5. All Envelope commands must return ‘90 00’ in plain, except the last Envelope command must return ‘61 xx’6. Get Response command must return ‘90 00’ in plainThe enveloped Verify Certificate command must return ‘90 00’ within a valid Secure Messaging response</td></tr></table>

# 3.14.2 Test case EAC2_ISO7816_T_2

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_T_2</td></tr><tr><td>Purpose</td><td>Positive test of the ENVELOPE / GET RESPONSE mechanism where a chain of Get Response commands is sent to the ID card.</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Profile</td><td>eID, ENV, TA2, CA2, PACE, ePassport</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed2. The Terminal Authentication MUST have been performed3. The Chip Authentication MUST have been performed4. The eMRTD application MUST have been selected5. All enveloped APDUs are sent as valid secure messaging APDUs</td></tr><tr><td>Test scenario</td><td>1. Send the following Envelope command to the eID Card with an enveloped Read Binary command to read the first six bytes of EF.DG2:‘00 C2 00 00 &lt;\( L_c \)&gt; 0C B0 82 00 0D 97 01 06 8E 08&lt;checksum&gt; 00’2. Send the following Get Response command to the eID Card:</td></tr></table>

<!-- page: 372 -->

<table><tr><td></td><td>‘00 C0 00 00 00’</td></tr><tr><td>Expected results</td><td>1. ’61 xx’ in plain where xx is the number of remaining bytes2. Get Response must return ‘90 00’Enveloped Read Binary command must return ‘90 00’within a valid Secure Messaging responseAt the end the returned data must include the first six bytes of DG2 and be valid.</td></tr></table>

# 3.14.3 Test case EAC2_ISO7816_T_3

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_T_3</td></tr><tr><td>Purpose</td><td>Negative test of the ENVELOPE / GET RESPONSE mechanism to test that the chip reacts correct if a Get Response command is performed without a previous Envelope command.</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Profile</td><td>eID, ENV</td></tr><tr><td>Preconditions</td><td>1. None, card recently activated</td></tr><tr><td>Test scenario</td><td>1. Send the given Get Response APDU to the eID Card:‘00 C0 00 00 00’</td></tr><tr><td>Expected results</td><td>1. Checking error; the error code SHALL be returned as plain data without SM encoding and without any data</td></tr></table>

# 3.14.4 Test case EAC2_ISO7816_T_4

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_T_4</td></tr><tr><td>Purpose</td><td>Negative test of the ENVELOPE / GET RESPONSE mechanism to test that the chip reacts correct if ENVELOPE / GET RESPONSE mechanism is performed in an SM channel.</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Profile</td><td>eID, ENV</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed2. All APDUs are sent as valid secure messaging APDUs</td></tr><tr><td>Test scenario</td><td>1. Send the following Envelope command without SM‘00 C2 00 00 &lt;Lc&gt; &lt;enveloped command&gt;’with the following enveloped command (&lt;enveloped command&gt;) to the ID Card:‘0C B0 (80 | &lt;sfi.EF.CardAccess&gt;) 00 0D 97 01 01 8E 08 &lt;checksum&gt; 00’2. Send the given Get Response APDU to the eID Card:‘0C C0 00 00 &lt;Lc&gt; 97 01 00 8E 08 &lt;Checksum&gt; 00’</td></tr><tr><td>Expected results</td><td>1. ’61 xx’ in plain2. Checking error in an SM encoded response APDU</td></tr></table>

<!-- page: 373 -->

# 3.14.5 Test case EAC2_ISO7816_T_5

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_T_5</td></tr><tr><td>Purpose</td><td>Negative test of the ENVELOPE / GET RESPONSE mechanism to test that chip can return different status words – on the one hand a status word for the Envelope command and on the other hand a different status word for the enveloped command itself.</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Profile</td><td>eID, ENV</td></tr><tr><td>Preconditions</td><td>1. None, card recently activated</td></tr><tr><td>Test scenario</td><td>1. Send the given Envelope APDU to the eID Card with an enveloped Read Binary (EF.CardSecurity) APDU:‘00 C2 00 00 05 00 B0 9D 00 00’2. Send the given Get Response APDU to the eID Card:‘00 C0 00 00 00’</td></tr><tr><td>Expected results</td><td>1. ’61 02’ in plain2. Get Response command: ’90 00’ in plainEnveloped status word: Checking error; the error code SHALL be returned as plain data without SM encoding and without any data</td></tr></table>

<!-- page: 374 -->

# 3.15 Unit test EAC2_ISO7816_U_Compare

This unit covers all tests about the command COMPARE that can be used to compare data groups in the eID application of the chip.

## 3.15.1 Test case EAC2_ISO7816_U_1_Template

<table><tr><td>Test-ID</td><td>EAC2_ISO7816_U_1</td></tr><tr><td>Purpose</td><td>Positive test of the Compare command. An official domestic certificate is used and the verification is successful.</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Profile</td><td>eID, CMP, AUTH_EXT, required data group presence see table 18</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using PIN, verification according to table 18 must be allowed by Authorization Extension bits in tag 65 in command MSE:Set AT2. The Terminal Authentication mechanism MUST have been performed with the certificates defined in “Certificate Set 30“ chapter as DV_CERT_30 and AT_CERT as defined in table 183. Compare data with valid data object as defined in table 18 MUST have been sent by authorized terminal during Terminal Authentication mechanism. Sent data MUST match the content of tested data group4. The Chip Authentication MUST have been performed5. The eID application MUST have been selected6. All APDUs are sent as valid Secure Messaging APDUs</td></tr><tr><td>Test scenario</td><td>1. Send the given Compare APDU to the eID Card.&#x27;0C 33 00 00 &lt;Lc&gt; 85 &lt;L85&gt; &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the encrypted ‘data object’ as defined in table 18</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response.</td></tr></table>

Test case EAC2_ISO7816_U_1a to test case EAC2_ISO7816_U_1v:

<table><tr><td>Testcase-ID</td><td>Version</td><td>Access Rules</td><td>Cert Reference</td><td>Data Object</td></tr><tr><td>EAC2_ISO7816_U_1a</td><td>EAC2_1.1</td><td>Compare DG1</td><td>AT_CERT_30a</td><td>id-DGContent-DG1</td></tr><tr><td>EAC2_ISO7816_U_1b</td><td>EAC2_1.1</td><td>Compare DG2</td><td>AT_CERT_30b</td><td>id-DGContent-DG2</td></tr><tr><td>EAC2_ISO7816_U_1c</td><td>EAC2_1.1</td><td>Compare DG3</td><td>AT_CERT_30c</td><td>id-DGContent-DG3</td></tr><tr><td>EAC2_ISO7816_U_1d</td><td>EAC2_1.1</td><td>Compare DG4</td><td>AT_CERT_30d</td><td>id-DGContent-DG4</td></tr><tr><td>EAC2_ISO7816_U_1e</td><td>EAC2_1.1</td><td>Compare DG5</td><td>AT_CERT_30e</td><td>id-DGContent-DG5</td></tr><tr><td>EAC2_ISO7816_U_1f</td><td>EAC2_1.1</td><td>Compare DG6</td><td>AT_CERT_30f</td><td>id-DGContent-DG6</td></tr><tr><td>EAC2_ISO7816_U_1g</td><td>EAC2_1.1</td><td>Compare DG7</td><td>AT_CERT_30g</td><td>id-DGContent-DG7</td></tr></table>

<!-- page: 375 -->

<table><tr><td>EAC2_ISO7816_U_1h</td><td>EAC2_1.1</td><td>Compare DG8</td><td>AT_CERT_30h</td><td>id-DGContent-DG8</td></tr><tr><td>EAC2_ISO7816_U_1i</td><td>EAC2_1.1</td><td>Compare DG9</td><td>AT_CERT_30i</td><td>id-DGContent-DG9</td></tr><tr><td>EAC2_ISO7816_U_1j</td><td>EAC2_1.1</td><td>Compare DG10</td><td>AT_CERT_30j</td><td>id-DGContent-DG10</td></tr><tr><td>EAC2_ISO7816_U_1k</td><td>EAC2_1.1</td><td>Compare DG11</td><td>AT_CERT_30k</td><td>id-DGContent-DG11</td></tr><tr><td>EAC2_ISO7816_U_1l</td><td>EAC2_1.1</td><td>Compare DG12</td><td>AT_CERT_30l</td><td>id-DGContent-DG12</td></tr><tr><td>EAC2_ISO7816_U_1m</td><td>EAC2_1.1</td><td>Compare DG13</td><td>AT_CERT_30m</td><td>id-DGContent-DG13</td></tr><tr><td>EAC2_ISO7816_U_1n</td><td>EAC2_1.1</td><td>Compare DG14</td><td>AT_CERT_30n</td><td>id-DGContent-DG14</td></tr><tr><td>EAC2_ISO7816_U_1o</td><td>EAC2_1.1</td><td>Compare DG15</td><td>AT_CERT_30o</td><td>id-DGContent-DG15</td></tr><tr><td>EAC2_ISO7816_U_1p</td><td>EAC2_1.1</td><td>Compare DG16</td><td>AT_CERT_30p</td><td>id-DGContent-DG16</td></tr><tr><td>EAC2_ISO7816_U_1q</td><td>EAC2_1.1</td><td>Compare DG17</td><td>AT_CERT_30q</td><td>id-DGContent-DG17</td></tr><tr><td>EAC2_ISO7816_U_1r</td><td>EAC2_1.1</td><td>Compare DG18</td><td>AT_CERT_30r</td><td>id-DGContent-DG18</td></tr><tr><td>EAC2_ISO7816_U_1s</td><td>EAC2_1.1</td><td>Compare DG19</td><td>AT_CERT_30s</td><td>id-DGContent-DG19</td></tr><tr><td>EAC2_ISO7816_U_1t</td><td>EAC2_1.1</td><td>Compare DG20</td><td>AT_CERT_30t</td><td>id-DGContent-DG20</td></tr><tr><td>EAC2_ISO7816_U_1u</td><td>EAC2_1.1</td><td>Compare DG21</td><td>AT_CERT_30u</td><td>id-DGContent-DG21</td></tr><tr><td>EAC2_ISO7816_U_1v</td><td>EAC2_1.1</td><td>Compare DG22</td><td>AT_CERT_30v</td><td>id-DGContent-DG22</td></tr></table>

Table 18: Test cases EAC2_ISO7816_U_1

3.15.2 Test case EAC2_ISO7816_U_2_Template

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_U_2</td></tr><tr><td>Purpose</td><td>Negative test of the Compare command. An official domestic certificate is used and the verification fails.</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Profile</td><td>eID, CMP, AUTH_EXT, required data group presence see table 19</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using PIN, verification according to table 19 must be allowed by Authorization Extension bits in tag 65 in command MSE: Set AT2. The Terminal Authentication mechanism MUST have been performed with the certificates defined in “Certificate Set 30“ chapter as DV_CERT_30 and AT_CERT according to table 19During Terminal Authentication data to be compared MUST be sent with a valid data object as defined in table 19. The sent content MUST NOT match the content stored in corresponding data groupThe Chip Authentication MUST have been performedThe eID application MUST have been selectedAll APDUs are sent as valid Secure Messaging APDUs</td></tr><tr><td>Test scenario</td><td>1. Send the given Compare APDU to the eID Card.‘0C 33 00 00 &lt;Lc&gt; 85 &lt;L85&gt; &lt;Cryptogram&gt; 8E 08</td></tr></table>

<!-- page: 376 -->

<table><tr><td></td><td></td><td>&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the encrypted ‘data object’ as defined in table 19</td></tr><tr><td>Expected results</td><td colspan="2">1. ’63 40’. The error MUST be encoded in a valid Secure Messaging response.</td></tr></table>

Test case EAC2_ISO7816_U_2a to test case EAC2_ISO7816_U_2v:

<table><tr><td>Testcase-ID</td><td>Version</td><td>Access Rules</td><td>Cert Reference</td><td>Data Object</td></tr><tr><td>EAC2_ISO7816_U_2a</td><td>EAC2_1.1</td><td>Compare DG1</td><td>AT_CERT_30a</td><td>id-DGContent-DG1</td></tr><tr><td>EAC2_ISO7816_U_2b</td><td>EAC2_1.1</td><td>Compare DG2</td><td>AT_CERT_30b</td><td>id-DGContent-DG2</td></tr><tr><td>EAC2_ISO7816_U_2c</td><td>EAC2_1.1</td><td>Compare DG3</td><td>AT_CERT_30c</td><td>id-DGContent-DG3</td></tr><tr><td>EAC2_ISO7816_U_2d</td><td>EAC2_1.1</td><td>Compare DG4</td><td>AT_CERT_30d</td><td>id-DGContent-DG4</td></tr><tr><td>EAC2_ISO7816_U_2e</td><td>EAC2_1.1</td><td>Compare DG5</td><td>AT_CERT_30e</td><td>id-DGContent-DG5</td></tr><tr><td>EAC2_ISO7816_U_2f</td><td>EAC2_1.1</td><td>Compare DG6</td><td>AT_CERT_30f</td><td>id-DGContent-DG6</td></tr><tr><td>EAC2_ISO7816_U_2g</td><td>EAC2_1.1</td><td>Compare DG7</td><td>AT_CERT_30g</td><td>id-DGContent-DG7</td></tr><tr><td>EAC2_ISO7816_U_2h</td><td>EAC2_1.1</td><td>Compare DG8</td><td>AT_CERT_30h</td><td>id-DGContent-DG8</td></tr><tr><td>EAC2_ISO7816_U_2i</td><td>EAC2_1.1</td><td>Compare DG9</td><td>AT_CERT_30i</td><td>id-DGContent-DG9</td></tr><tr><td>EAC2_ISO7816_U_2j</td><td>EAC2_1.1</td><td>Compare DG10</td><td>AT_CERT_30j</td><td>id-DGContent-DG10</td></tr><tr><td>EAC2_ISO7816_U_2k</td><td>EAC2_1.1</td><td>Compare DG11</td><td>AT_CERT_30k</td><td>id-DGContent-DG11</td></tr><tr><td>EAC2_ISO7816_U_2l</td><td>EAC2_1.1</td><td>Compare DG12</td><td>AT_CERT_30l</td><td>id-DGContent-DG12</td></tr><tr><td>EAC2_ISO7816_U_2m</td><td>EAC2_1.1</td><td>Compare DG13</td><td>AT_CERT_30m</td><td>id-DGContent-DG13</td></tr><tr><td>EAC2_ISO7816_U_2n</td><td>EAC2_1.1</td><td>Compare DG14</td><td>AT_CERT_30n</td><td>id-DGContent-DG14</td></tr><tr><td>EAC2_ISO7816_U_2o</td><td>EAC2_1.1</td><td>Compare DG15</td><td>AT_CERT_30o</td><td>id-DGContent-DG15</td></tr><tr><td>EAC2_ISO7816_U_2p</td><td>EAC2_1.1</td><td>Compare DG16</td><td>AT_CERT_30p</td><td>id-DGContent-DG16</td></tr><tr><td>EAC2_ISO7816_U_2q</td><td>EAC2_1.1</td><td>Compare DG17</td><td>AT_CERT_30q</td><td>id-DGContent-DG17</td></tr><tr><td>EAC2_ISO7816_U_2r</td><td>EAC2_1.1</td><td>Compare DG18</td><td>AT_CERT_30r</td><td>id-DGContent-DG18</td></tr><tr><td>EAC2_ISO7816_U_2s</td><td>EAC2_1.1</td><td>Compare DG19</td><td>AT_CERT_30s</td><td>id-DGContent-DG19</td></tr><tr><td>EAC2_ISO7816_U_2t</td><td>EAC2_1.1</td><td>Compare DG20</td><td>AT_CERT_30t</td><td>id-DGContent-DG20</td></tr><tr><td>EAC2_ISO7816_U_2u</td><td>EAC2_1.1</td><td>Compare DG21</td><td>AT_CERT_30u</td><td>id-DGContent-DG21</td></tr><tr><td>EAC2_ISO7816_U_2v</td><td>EAC2_1.1</td><td>Compare DG22</td><td>AT_CERT_30v</td><td>id-DGContent-DG22</td></tr></table>

Table 19: Test cases EAC2_ISO7816_U_2

<!-- page: 377 -->

# 3.15.3 Test case EAC2_ISO7816_U_3_Template

<table><tr><td>Test-ID</td><td>EAC2_ISO7816_U_3</td></tr><tr><td>Purpose</td><td>Negative test of Compare, verification fails because of unauthorized certificate, official domestic certificate</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Profile</td><td>eID, CMP, AUTH_EXT, required data group presence see table 20</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using PIN, verification according to table 20 must be allowed by Authorization Extension bits in tag 65 in command MSE:Set AT2. The Terminal Authentication mechanism MUST have been performed with the certificates defined in “Certificate Set 30“ chapter as DV_CERT_30 and AT_CERT_30w as defined in table 203. Compare data with valid data object as defined in table 20 MUST have been sent by an authorized terminal during the Terminal Authentication mechanism. Sent data MUST match the content of tested data group4. The Chip Authentication MUST have been performed5. The eID application MUST have been selected6. All APDUs are sent as valid Secure Messaging APDUs</td></tr><tr><td>Test scenario</td><td>1. Send the given Compare APDU to the eID Card.‘0C 33 00 00 &lt;Lc&gt; 85 &lt;L85&gt; &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00’• &lt;Cryptogram&gt; contains the encrypted ‘data object’ as defined in table 20</td></tr><tr><td>Expected results</td><td>1. ’69 82’. The error MUST be encoded in a valid Secure Messaging response.</td></tr></table>

Test case EAC2_ISO7816_U_3a to test case EAC2_ISO7816_U_3v:

<table><tr><td>Testcase-ID</td><td>Version</td><td>Access Rules</td><td>Cert Reference</td><td>Data Object</td></tr><tr><td>EAC2_ISO7816_U_3a</td><td>EAC2_1.1</td><td>Compare DG1</td><td>AT_CERT_30w</td><td>id-DGContent-DG1</td></tr><tr><td>EAC2_ISO7816_U_3b</td><td>EAC2_1.1</td><td>Compare DG2</td><td>AT_CERT_30w</td><td>id-DGContent-DG2</td></tr><tr><td>EAC2_ISO7816_U_3c</td><td>EAC2_1.1</td><td>Compare DG3</td><td>AT_CERT_30w</td><td>id-DGContent-DG3</td></tr><tr><td>EAC2_ISO7816_U_3d</td><td>EAC2_1.1</td><td>Compare DG4</td><td>AT_CERT_30w</td><td>id-DGContent-DG4</td></tr><tr><td>EAC2_ISO7816_U_3e</td><td>EAC2_1.1</td><td>Compare DG5</td><td>AT_CERT_30w</td><td>id-DGContent-DG5</td></tr><tr><td>EAC2_ISO7816_U_3f</td><td>EAC2_1.1</td><td>Compare DG6</td><td>AT_CERT_30w</td><td>id-DGContent-DG6</td></tr><tr><td>EAC2_ISO7816_U_3g</td><td>EAC2_1.1</td><td>Compare DG7</td><td>AT_CERT_30w</td><td>id-DGContent-DG7</td></tr><tr><td>EAC2_ISO7816_U_3h</td><td>EAC2_1.1</td><td>Compare DG8</td><td>AT_CERT_30w</td><td>id-DGContent-DG8</td></tr><tr><td>EAC2_ISO7816_U_3i</td><td>EAC2_1.1</td><td>Compare DG9</td><td>AT_CERT_30w</td><td>id-DGContent-DG9</td></tr><tr><td>EAC2_ISO7816_U_3j</td><td>EAC2_1.1</td><td>Compare DG10</td><td>AT_CERT_30w</td><td>id-DGContent-DG10</td></tr></table>

<!-- page: 378 -->

<table><tr><td>EAC2_ISO7816_U_3k</td><td>EAC2_1.1</td><td>Compare DG11</td><td>AT_CERT_30w</td><td>id-DGContent-DG11</td></tr><tr><td>EAC2_ISO7816_U_3l</td><td>EAC2_1.1</td><td>Compare DG12</td><td>AT_CERT_30w</td><td>id-DGContent-DG12</td></tr><tr><td>EAC2_ISO7816_U_3m</td><td>EAC2_1.1</td><td>Compare DG13</td><td>AT_CERT_30w</td><td>id-DGContent-DG13</td></tr><tr><td>EAC2_ISO7816_U_3n</td><td>EAC2_1.1</td><td>Compare DG14</td><td>AT_CERT_30w</td><td>id-DGContent-DG14</td></tr><tr><td>EAC2_ISO7816_U_3o</td><td>EAC2_1.1</td><td>Compare DG15</td><td>AT_CERT_30w</td><td>id-DGContent-DG15</td></tr><tr><td>EAC2_ISO7816_U_3p</td><td>EAC2_1.1</td><td>Compare DG16</td><td>AT_CERT_30w</td><td>id-DGContent-DG16</td></tr><tr><td>EAC2_ISO7816_U_3q</td><td>EAC2_1.1</td><td>Compare DG17</td><td>AT_CERT_30w</td><td>id-DGContent-DG17</td></tr><tr><td>EAC2_ISO7816_U_3r</td><td>EAC2_1.1</td><td>Compare DG18</td><td>AT_CERT_30w</td><td>id-DGContent-DG18</td></tr><tr><td>EAC2_ISO7816_U_3s</td><td>EAC2_1.1</td><td>Compare DG19</td><td>AT_CERT_30w</td><td>id-DGContent-DG19</td></tr><tr><td>EAC2_ISO7816_U_3t</td><td>EAC2_1.1</td><td>Compare DG20</td><td>AT_CERT_30w</td><td>id-DGContent-DG20</td></tr><tr><td>EAC2_ISO7816_U_3u</td><td>EAC2_1.1</td><td>Compare DG21</td><td>AT_CERT_30w</td><td>id-DGContent-DG21</td></tr><tr><td>EAC2_ISO7816_U_3v</td><td>EAC2_1.1</td><td>Compare DG22</td><td>AT_CERT_30w</td><td>id-DGContent-DG22</td></tr></table>

Table 20: Test cases EAC2_ISO7816_U_3

3.15.4 Test case EAC2_ISO7816_U_4_Template

<table><tr><td>Test-ID</td><td>EAC2_ISO7816_U_4</td></tr><tr><td>Purpose</td><td>Negative test of the Compare command. The verification fails because no data for comparison has been transmitted. An official domestic certificate is used.</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Profile</td><td>eID, CMP, AUTH_EXT, required data group presence see table 21</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using PIN, verification as in table 21 must be allowed by Authorization Extension bits in tag 65 in command MSE:Set AT2. The Terminal Authentication mechanism MUST have been performed with the certificates defined in the “Certificate Set 30“ chapter as DV_CERT_30 and AT_CERT defined according to table 21. Compare data with valid data object as defined in table 21 MUST have been sent by authorized terminal during Terminal Authentication mechanism. Data to be compared MUST NOT be sent using a valid AAD including an DDT with empty discretionary data and valid OID4. The Chip Authentication MUST have been performed5. The eID application MUST have been selected6. All APDUs are sent as valid Secure Messaging APDUs</td></tr><tr><td>Test scenario</td><td>1. Send the given Compare APDU to the eID Card.&#x27;0C 33 00 00 &lt;Lc&gt; 85 &lt;L85&gt; &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the encrypted ‘data object’ as defined in table21</td></tr></table>

<!-- page: 379 -->

<table><tr><td>Expected results</td><td>1. &#x27;6340&#x27;. The error MUST be encoded in a valid Secure Messaging response.</td></tr></table>

Test case EAC2_ISO7816_U_4a to test case EAC2_ISO7816_U_4v:

<table><tr><td>Testcase-ID</td><td>Version</td><td>Access Rules</td><td>Cert Reference</td><td>Data Object</td></tr><tr><td>EAC2_ISO7816_U_4a</td><td>EAC2_1.1</td><td>Compare DG1</td><td>AT_CERT_30a</td><td>id-DGContent-DG1</td></tr><tr><td>EAC2_ISO7816_U_4b</td><td>EAC2_1.1</td><td>Compare DG2</td><td>AT_CERT_30b</td><td>id-DGContent-DG2</td></tr><tr><td>EAC2_ISO7816_U_4c</td><td>EAC2_1.1</td><td>Compare DG3</td><td>AT_CERT_30c</td><td>id-DGContent-DG3</td></tr><tr><td>EAC2_ISO7816_U_4d</td><td>EAC2_1.1</td><td>Compare DG4</td><td>AT_CERT_30d</td><td>id-DGContent-DG4</td></tr><tr><td>EAC2_ISO7816_U_4e</td><td>EAC2_1.1</td><td>Compare DG5</td><td>AT_CERT_30e</td><td>id-DGContent-DG5</td></tr><tr><td>EAC2_ISO7816_U_4f</td><td>EAC2_1.1</td><td>Compare DG6</td><td>AT_CERT_30f</td><td>id-DGContent-DG6</td></tr><tr><td>EAC2_ISO7816_U_4g</td><td>EAC2_1.1</td><td>Compare DG7</td><td>AT_CERT_30g</td><td>id-DGContent-DG7</td></tr><tr><td>EAC2_ISO7816_U_4h</td><td>EAC2_1.1</td><td>Compare DG8</td><td>AT_CERT_30h</td><td>id-DGContent-DG8</td></tr><tr><td>EAC2_ISO7816_U_4i</td><td>EAC2_1.1</td><td>Compare DG9</td><td>AT_CERT_30i</td><td>id-DGContent-DG9</td></tr><tr><td>EAC2_ISO7816_U_4j</td><td>EAC2_1.1</td><td>Compare DG10</td><td>AT_CERT_30j</td><td>id-DGContent-DG10</td></tr><tr><td>EAC2_ISO7816_U_4k</td><td>EAC2_1.1</td><td>Compare DG11</td><td>AT_CERT_30k</td><td>id-DGContent-DG11</td></tr><tr><td>EAC2_ISO7816_U_4l</td><td>EAC2_1.1</td><td>Compare DG12</td><td>AT_CERT_30l</td><td>id-DGContent-DG12</td></tr><tr><td>EAC2_ISO7816_U_4m</td><td>EAC2_1.1</td><td>Compare DG13</td><td>AT_CERT_30m</td><td>id-DGContent-DG13</td></tr><tr><td>EAC2_ISO7816_U_4n</td><td>EAC2_1.1</td><td>Compare DG14</td><td>AT_CERT_30n</td><td>id-DGContent-DG14</td></tr><tr><td>EAC2_ISO7816_U_4o</td><td>EAC2_1.1</td><td>Compare DG15</td><td>AT_CERT_30o</td><td>id-DGContent-DG15</td></tr><tr><td>EAC2_ISO7816_U_4p</td><td>EAC2_1.1</td><td>Compare DG16</td><td>AT_CERT_30p</td><td>id-DGContent-DG16</td></tr><tr><td>EAC2_ISO7816_U_4q</td><td>EAC2_1.1</td><td>Compare DG17</td><td>AT_CERT_30q</td><td>id-DGContent-DG17</td></tr><tr><td>EAC2_ISO7816_U_4r</td><td>EAC2_1.1</td><td>Compare DG18</td><td>AT_CERT_30r</td><td>id-DGContent-DG18</td></tr><tr><td>EAC2_ISO7816_U_4s</td><td>EAC2_1.1</td><td>Compare DG19</td><td>AT_CERT_30s</td><td>id-DGContent-DG19</td></tr><tr><td>EAC2_ISO7816_U_4t</td><td>EAC2_1.1</td><td>Compare DG20</td><td>AT_CERT_30t</td><td>id-DGContent-DG20</td></tr><tr><td>EAC2_ISO7816_U_4u</td><td>EAC2_1.1</td><td>Compare DG21</td><td>AT_CERT_30u</td><td>id-DGContent-DG21</td></tr><tr><td>EAC2_ISO7816_U_4v</td><td>EAC2_1.1</td><td>Compare DG22</td><td>AT_CERT_30v</td><td>id-DGContent-DG22</td></tr></table>

Table 21: Test cases EAC2_ISO7816_U_4

3.15.5 Test case EAC2_ISO7816_U_5_Template

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_U_5</td></tr><tr><td>Purpose</td><td>Positive test of Compare, verification successful, non-official certificate</td></tr></table>

<!-- page: 380 -->

<table><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Profile</td><td>eID, CMP, AUTH_EXT, required data group presence see table 22</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using PIN, verification as in table 22 must be allowed by Authorization Extension bits in tag 65 in command MSE:Set AT2. The Terminal Authentication mechanism MUST have been performed with the certificates defined in “Certificate Set 31“ chapter as DV_CERT_31 and AT_CERT as defined in table 223. Compare data with valid data object as defined in table 22 MUST have been sent by authorized terminal during Terminal Authentication mechanism.4. The Chip Authentication MUST have been performed5. The eID application MUST have been selected6. All APDUs are sent as valid Secure Messaging APDUs</td></tr><tr><td>Test scenario</td><td>1. Send the given Compare APDU to the eID Card.‘0C 33 00 00 &lt;Lc&gt; 85 &lt;L85&gt; &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00’• &lt;Cryptogram&gt; contains the encrypted ‘data object’ as defined in table 22</td></tr><tr><td>Expected results</td><td>1. ’90 00’ within a valid Secure Messaging response.</td></tr></table>

Test case EAC2_ISO7816_U_5a to test case EAC2_ISO7816_U_5v:

<table><tr><td>Testcase-ID</td><td>Version</td><td>Access Rules</td><td>Cert Reference</td><td>Data Object</td></tr><tr><td>EAC2_ISO7816_U_5a</td><td>EAC2_1.1</td><td>Compare DG1</td><td>AT_CERT_31a</td><td>id-DGContent-DG1</td></tr><tr><td>EAC2_ISO7816_U_5b</td><td>EAC2_1.1</td><td>Compare DG2</td><td>AT_CERT_31b</td><td>id-DGContent-DG2</td></tr><tr><td>EAC2_ISO7816_U_5c</td><td>EAC2_1.1</td><td>Compare DG3</td><td>AT_CERT_31c</td><td>id-DGContent-DG3</td></tr><tr><td>EAC2_ISO7816_U_5d</td><td>EAC2_1.1</td><td>Compare DG4</td><td>AT_CERT_31d</td><td>id-DGContent-DG4</td></tr><tr><td>EAC2_ISO7816_U_5e</td><td>EAC2_1.1</td><td>Compare DG5</td><td>AT_CERT_31e</td><td>id-DGContent-DG5</td></tr><tr><td>EAC2_ISO7816_U_5f</td><td>EAC2_1.1</td><td>Compare DG6</td><td>AT_CERT_31f</td><td>id-DGContent-DG6</td></tr><tr><td>EAC2_ISO7816_U_5g</td><td>EAC2_1.1</td><td>Compare DG7</td><td>AT_CERT_31g</td><td>id-DGContent-DG7</td></tr><tr><td>EAC2_ISO7816_U_5h</td><td>EAC2_1.1</td><td>Compare DG8</td><td>AT_CERT_31h</td><td>id-DGContent-DG8</td></tr><tr><td>EAC2_ISO7816_U_5i</td><td>EAC2_1.1</td><td>Compare DG9</td><td>AT_CERT_31i</td><td>id-DGContent-DG9</td></tr><tr><td>EAC2_ISO7816_U_5j</td><td>EAC2_1.1</td><td>Compare DG10</td><td>AT_CERT_31j</td><td>id-DGContent-DG10</td></tr><tr><td>EAC2_ISO7816_U_5k</td><td>EAC2_1.1</td><td>Compare DG11</td><td>AT_CERT_31k</td><td>id-DGContent-DG11</td></tr><tr><td>EAC2_ISO7816_U_5l</td><td>EAC2_1.1</td><td>Compare DG12</td><td>AT_CERT_31l</td><td>id-DGContent-DG12</td></tr><tr><td>EAC2_ISO7816_U_5m</td><td>EAC2_1.1</td><td>Compare DG13</td><td>AT_CERT_31m</td><td>id-DGContent-DG13</td></tr><tr><td>EAC2_ISO7816_U_5n</td><td>EAC2_1.1</td><td>Compare DG14</td><td>AT_CERT_31n</td><td>id-DGContent-DG14</td></tr></table>

<!-- page: 381 -->

<table><tr><td>EAC2_ISO7816_U_5o</td><td>EAC2_1.1</td><td>Compare DG15</td><td>AT_CERT_31o</td><td>id-DGContent-DG15</td></tr><tr><td>EAC2_ISO7816_U_5p</td><td>EAC2_1.1</td><td>Compare DG16</td><td>AT_CERT_31p</td><td>id-DGContent-DG16</td></tr><tr><td>EAC2_ISO7816_U_5q</td><td>EAC2_1.1</td><td>Compare DG17</td><td>AT_CERT_31q</td><td>id-DGContent-DG17</td></tr><tr><td>EAC2_ISO7816_U_5r</td><td>EAC2_1.1</td><td>Compare DG18</td><td>AT_CERT_31r</td><td>id-DGContent-DG18</td></tr><tr><td>EAC2_ISO7816_U_5s</td><td>EAC2_1.1</td><td>Compare DG19</td><td>AT_CERT_31s</td><td>id-DGContent-DG19</td></tr><tr><td>EAC2_ISO7816_U_5t</td><td>EAC2_1.1</td><td>Compare DG20</td><td>AT_CERT_31t</td><td>id-DGContent-DG20</td></tr><tr><td>EAC2_ISO7816_U_5u</td><td>EAC2_1.1</td><td>Compare DG21</td><td>AT_CERT_31u</td><td>id-DGContent-DG21</td></tr><tr><td>EAC2_ISO7816_U_5v</td><td>EAC2_1.1</td><td>Compare DG22</td><td>AT_CERT_31v</td><td>id-DGContent-DG22</td></tr></table>

Table 22: Test cases EAC2_ISO7816_U_5

# 3.15.6 Test case EAC2_ISO7816_U_6_Template

<table><tr><td>Test-ID</td><td>EAC2_ISO7816_U_6</td></tr><tr><td>Purpose</td><td>Negative test of Compare, verification fail because of missing tag 65 for Authentication Extension in MSE:Set AT during PACE</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Profile</td><td>eID, CMP, AUTH_EXT, required data group presence see table 23</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using PIN, but without tag 65 in command MSE:Set AT2. The Terminal Authentication mechanism MUST have been performed with the certificates defined in “Certificate Set 30“ chapter as DV_CERT_30 and AT_CERT as defined in table 233. Compare data with valid data object as defined in table 23 MUST have been sent by authorized terminal during Terminal Authentication mechanism.4. The Chip Authentication MUST have been performed5. The eID application MUST have been selected6. All APDUs are sent as valid Secure Messaging APDUs</td></tr><tr><td>Test scenario</td><td>1. Send the given Compare APDU to the eID Card.‘0C 33 00 00 &lt;Lc&gt; 85 &lt;L85&gt; &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00’• &lt;Cryptogram&gt; contains the encrypted ‘data object’ as defined in table 23</td></tr><tr><td>Expected results</td><td>1. Checking error in valid Secure Messaging response.</td></tr></table>

Test case EAC2_ISO7816_U_6a to test case EAC2_ISO7816_U_6v:

<table><tr><td>Testcase-ID</td><td>Version</td><td>Access Rules</td><td>Cert Reference</td><td>Data Object</td></tr><tr><td>EAC2_ISO7816_U_6a</td><td>EAC2_1.1</td><td>Compare DG1</td><td>AT_CERT_30a</td><td>id-DGContent-DG1</td></tr><tr><td>EAC2_ISO7816_U_6b</td><td>EAC2_1.1</td><td>Compare DG2</td><td>AT_CERT_30b</td><td>id-DGContent-DG2</td></tr></table>

<!-- page: 382 -->

<table><tr><td>EAC2_ISO7816_U_6c</td><td>EAC2_1.1</td><td>Compare DG3</td><td>AT_CERT_30c</td><td>id-DGContent-DG3</td></tr><tr><td>EAC2_ISO7816_U_6d</td><td>EAC2_1.1</td><td>Compare DG4</td><td>AT_CERT_30d</td><td>id-DGContent-DG4</td></tr><tr><td>EAC2_ISO7816_U_6e</td><td>EAC2_1.1</td><td>Compare DG5</td><td>AT_CERT_30e</td><td>id-DGContent-DG5</td></tr><tr><td>EAC2_ISO7816_U_6f</td><td>EAC2_1.1</td><td>Compare DG6</td><td>AT_CERT_30f</td><td>id-DGContent-DG6</td></tr><tr><td>EAC2_ISO7816_U_6g</td><td>EAC2_1.1</td><td>Compare DG7</td><td>AT_CERT_30g</td><td>id-DGContent-DG7</td></tr><tr><td>EAC2_ISO7816_U_6h</td><td>EAC2_1.1</td><td>Compare DG8</td><td>AT_CERT_30h</td><td>id-DGContent-DG8</td></tr><tr><td>EAC2_ISO7816_U_6i</td><td>EAC2_1.1</td><td>Compare DG9</td><td>AT_CERT_30i</td><td>id-DGContent-DG9</td></tr><tr><td>EAC2_ISO7816_U_6j</td><td>EAC2_1.1</td><td>Compare DG10</td><td>AT_CERT_30j</td><td>id-DGContent-DG10</td></tr><tr><td>EAC2_ISO7816_U_6k</td><td>EAC2_1.1</td><td>Compare DG11</td><td>AT_CERT_30k</td><td>id-DGContent-DG11</td></tr><tr><td>EAC2_ISO7816_U_6l</td><td>EAC2_1.1</td><td>Compare DG12</td><td>AT_CERT_30l</td><td>id-DGContent-DG12</td></tr><tr><td>EAC2_ISO7816_U_6m</td><td>EAC2_1.1</td><td>Compare DG13</td><td>AT_CERT_30m</td><td>id-DGContent-DG13</td></tr><tr><td>EAC2_ISO7816_U_6n</td><td>EAC2_1.1</td><td>Compare DG14</td><td>AT_CERT_30n</td><td>id-DGContent-DG14</td></tr><tr><td>EAC2_ISO7816_U_6o</td><td>EAC2_1.1</td><td>Compare DG15</td><td>AT_CERT_30o</td><td>id-DGContent-DG15</td></tr><tr><td>EAC2_ISO7816_U_6p</td><td>EAC2_1.1</td><td>Compare DG16</td><td>AT_CERT_30p</td><td>id-DGContent-DG16</td></tr><tr><td>EAC2_ISO7816_U_6q</td><td>EAC2_1.1</td><td>Compare DG17</td><td>AT_CERT_30q</td><td>id-DGContent-DG17</td></tr><tr><td>EAC2_ISO7816_U_6r</td><td>EAC2_1.1</td><td>Compare DG18</td><td>AT_CERT_30r</td><td>id-DGContent-DG18</td></tr><tr><td>EAC2_ISO7816_U_6s</td><td>EAC2_1.1</td><td>Compare DG19</td><td>AT_CERT_30s</td><td>id-DGContent-DG19</td></tr><tr><td>EAC2_ISO7816_U_6t</td><td>EAC2_1.1</td><td>Compare DG20</td><td>AT_CERT_30t</td><td>id-DGContent-DG20</td></tr><tr><td>EAC2_ISO7816_U_6u</td><td>EAC2_1.1</td><td>Compare DG21</td><td>AT_CERT_30u</td><td>id-DGContent-DG21</td></tr><tr><td>EAC2_ISO7816_U_6v</td><td>EAC2_1.1</td><td>Compare DG22</td><td>AT_CERT_30v</td><td>id-DGContent-DG22</td></tr></table>

Table 23: Test cases EAC2_ISO7816_U_6

3.15.7 Test case EAC2_ISO7816_U_7_Template

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_U_7</td></tr><tr><td>Purpose</td><td>Negative test of the Compare mechanism. The verification fails because of a mismatch between the access rights used during PACE encoded in the Authorization Extensions bits sent by the MSE:Set AT command and the access rights of the certificate used during TA.</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Profile</td><td>eID, CMP, AUTH_EXT, required data group presence see table 24</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using PIN, verification according to table 24 must not be allowed by Authorization Extension bits in tag 65. Use Authorization Extensions without any rights.2. The Terminal Authentication mechanism MUST have been performed with the certificates defined in “Certificate Set 30“ chapter as DV_CERT_30</td></tr></table>

<!-- page: 383 -->

<table><tr><td></td><td>and AT_CERT as defined in table 243. Compare data with valid data object as defined in table 24 MUST have been sent by authorized terminal during Terminal Authentication mechanism.4. The Chip Authentication MUST have been performed5. The eID application MUST have been selected6. All APDUs are sent as valid Secure Messaging APDUs</td></tr><tr><td>Test scenario</td><td>1. Send the given Compare APDU to the eID Card.`0C 33 00 00 &lt;Lc&gt; 85 &lt;L85&gt; &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the encrypted ‘data object’ as defined in table 24</td></tr><tr><td>Expected results</td><td>1. Checking error in valid Secure Messaging response.</td></tr></table>

Test case EAC2_ISO7816_U_7a to test case EAC2_ISO7816_U_7v:

<table><tr><td>Testcase-ID</td><td>Version</td><td>Access Rules</td><td>Cert Reference</td><td>Data Object</td></tr><tr><td>EAC2_ISO7816_U_7a</td><td>EAC2_1.1</td><td>Compare DG1</td><td>AT_CERT_30a</td><td>id-DGContent-DG1</td></tr><tr><td>EAC2_ISO7816_U_7b</td><td>EAC2_1.1</td><td>Compare DG2</td><td>AT_CERT_30b</td><td>id-DGContent-DG2</td></tr><tr><td>EAC2_ISO7816_U_7c</td><td>EAC2_1.1</td><td>Compare DG3</td><td>AT_CERT_30c</td><td>id-DGContent-DG3</td></tr><tr><td>EAC2_ISO7816_U_7d</td><td>EAC2_1.1</td><td>Compare DG4</td><td>AT_CERT_30d</td><td>id-DGContent-DG4</td></tr><tr><td>EAC2_ISO7816_U_7e</td><td>EAC2_1.1</td><td>Compare DG5</td><td>AT_CERT_30e</td><td>id-DGContent-DG5</td></tr><tr><td>EAC2_ISO7816_U_7f</td><td>EAC2_1.1</td><td>Compare DG6</td><td>AT_CERT_30f</td><td>id-DGContent-DG6</td></tr><tr><td>EAC2_ISO7816_U_7g</td><td>EAC2_1.1</td><td>Compare DG7</td><td>AT_CERT_30g</td><td>id-DGContent-DG7</td></tr><tr><td>EAC2_ISO7816_U_7h</td><td>EAC2_1.1</td><td>Compare DG8</td><td>AT_CERT_30h</td><td>id-DGContent-DG8</td></tr><tr><td>EAC2_ISO7816_U_7i</td><td>EAC2_1.1</td><td>Compare DG9</td><td>AT_CERT_30i</td><td>id-DGContent-DG9</td></tr><tr><td>EAC2_ISO7816_U_7j</td><td>EAC2_1.1</td><td>Compare DG10</td><td>AT_CERT_30j</td><td>id-DGContent-DG10</td></tr><tr><td>EAC2_ISO7816_U_7k</td><td>EAC2_1.1</td><td>Compare DG11</td><td>AT_CERT_30k</td><td>id-DGContent-DG11</td></tr><tr><td>EAC2_ISO7816_U_7l</td><td>EAC2_1.1</td><td>Compare DG12</td><td>AT_CERT_30l</td><td>id-DGContent-DG12</td></tr><tr><td>EAC2_ISO7816_U_7m</td><td>EAC2_1.1</td><td>Compare DG13</td><td>AT_CERT_30m</td><td>id-DGContent-DG13</td></tr><tr><td>EAC2_ISO7816_U_7n</td><td>EAC2_1.1</td><td>Compare DG14</td><td>AT_CERT_30n</td><td>id-DGContent-DG14</td></tr><tr><td>EAC2_ISO7816_U_7o</td><td>EAC2_1.1</td><td>Compare DG15</td><td>AT_CERT_30o</td><td>id-DGContent-DG15</td></tr><tr><td>EAC2_ISO7816_U_7p</td><td>EAC2_1.1</td><td>Compare DG16</td><td>AT_CERT_30p</td><td>id-DGContent-DG16</td></tr><tr><td>EAC2_ISO7816_U_7q</td><td>EAC2_1.1</td><td>Compare DG17</td><td>AT_CERT_30q</td><td>id-DGContent-DG17</td></tr><tr><td>EAC2_ISO7816_U_7r</td><td>EAC2_1.1</td><td>Compare DG18</td><td>AT_CERT_30r</td><td>id-DGContent-DG18</td></tr><tr><td>EAC2_ISO7816_U_7s</td><td>EAC2_1.1</td><td>Compare DG19</td><td>AT_CERT_30s</td><td>id-DGContent-DG19</td></tr></table>

<!-- page: 384 -->

<table><tr><td>EAC2_ISO7816_U_7t</td><td>EAC2_1.1</td><td>Compare DG20</td><td>AT_CERT_30t</td><td>id-DGContent-DG20</td></tr><tr><td>EAC2_ISO7816_U_7u</td><td>EAC2_1.1</td><td>Compare DG21</td><td>AT_CERT_30u</td><td>id-DGContent-DG21</td></tr><tr><td>EAC2_ISO7816_U_7v</td><td>EAC2_1.1</td><td>Compare DG22</td><td>AT_CERT_30v</td><td>id-DGContent-DG22</td></tr></table>

Table 24: Test cases EAC2_ISO7816_U_7

3.15.8 Test case EAC2_ISO7816_U_8_Template

<table><tr><td>Test-ID</td><td>EAC2_ISO7816_U_8</td></tr><tr><td>Purpose</td><td>Negative test of Compare, verification fail because of empty tag 65 for Authentication Extension in MSE:Set AT during PACE</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Profile</td><td>eID, CMP, AUTH_EXT, required data group presence see table 25</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using PIN and MSE:Set AT MUST contain an empty tag 65 without any data2. The Terminal Authentication mechanism MUST have been performed with the certificates defined in “Certificate Set 30“ chapter as DV_CERT_30 and AT_CERT as defined in table 253. Compare data with valid data object as defined in table 25 MUST have been sent by authorized terminal during Terminal Authentication mechanism.4. The Chip Authentication MUST have been performed5. The eID application MUST have been selected6. All APDUs are sent as valid Secure Messaging APDUs</td></tr><tr><td>Test scenario</td><td>1. Send the given Compare APDU to the eID Card.‘0C 33 00 00 &lt;Lc&gt; 85 &lt;L85&gt; &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00’• &lt;Cryptogram&gt; contains the encrypted ‘data object’ as defined in table 25</td></tr><tr><td>Expected results</td><td>1. Checking error in valid Secure Messaging response.</td></tr></table>

Test case EAC2_ISO7816_U_8a to test case EAC2_ISO7816_U_8v:

<table><tr><td>Testcase-ID</td><td>Version</td><td>Access Rules</td><td>Cert Reference</td><td>Data Object</td></tr><tr><td>EAC2_ISO7816_U_8a</td><td>EAC2_1.1</td><td>Compare DG1</td><td>AT_CERT_30a</td><td>id-DGContent-DG1</td></tr><tr><td>EAC2_ISO7816_U_8b</td><td>EAC2_1.1</td><td>Compare DG2</td><td>AT_CERT_30b</td><td>id-DGContent-DG2</td></tr><tr><td>EAC2_ISO7816_U_8c</td><td>EAC2_1.1</td><td>Compare DG3</td><td>AT_CERT_30c</td><td>id-DGContent-DG3</td></tr><tr><td>EAC2_ISO7816_U_8d</td><td>EAC2_1.1</td><td>Compare DG4</td><td>AT_CERT_30d</td><td>id-DGContent-DG4</td></tr><tr><td>EAC2_ISO7816_U_8e</td><td>EAC2_1.1</td><td>Compare DG5</td><td>AT_CERT_30e</td><td>id-DGContent-DG5</td></tr><tr><td>EAC2_ISO7816_U_8f</td><td>EAC2_1.1</td><td>Compare DG6</td><td>AT_CERT_30f</td><td>id-DGContent-DG6</td></tr><tr><td>EAC2_ISO7816_U_8g</td><td>EAC2_1.1</td><td>Compare DG7</td><td>AT_CERT_30g</td><td>id-DGContent-DG7</td></tr></table>

<!-- page: 385 -->

<table><tr><td>EAC2_ISO7816_U_8h</td><td>EAC2_1.1</td><td>Compare DG8</td><td>AT_CERT_30h</td><td>id-DGContent-DG8</td></tr><tr><td>EAC2_ISO7816_U_8i</td><td>EAC2_1.1</td><td>Compare DG9</td><td>AT_CERT_30i</td><td>id-DGContent-DG9</td></tr><tr><td>EAC2_ISO7816_U_8j</td><td>EAC2_1.1</td><td>Compare DG10</td><td>AT_CERT_30j</td><td>id-DGContent-DG10</td></tr><tr><td>EAC2_ISO7816_U_8k</td><td>EAC2_1.1</td><td>Compare DG11</td><td>AT_CERT_30k</td><td>id-DGContent-DG11</td></tr><tr><td>EAC2_ISO7816_U_8l</td><td>EAC2_1.1</td><td>Compare DG12</td><td>AT_CERT_30l</td><td>id-DGContent-DG12</td></tr><tr><td>EAC2_ISO7816_U_8m</td><td>EAC2_1.1</td><td>Compare DG13</td><td>AT_CERT_30m</td><td>id-DGContent-DG13</td></tr><tr><td>EAC2_ISO7816_U_8n</td><td>EAC2_1.1</td><td>Compare DG14</td><td>AT_CERT_30n</td><td>id-DGContent-DG14</td></tr><tr><td>EAC2_ISO7816_U_8o</td><td>EAC2_1.1</td><td>Compare DG15</td><td>AT_CERT_30o</td><td>id-DGContent-DG15</td></tr><tr><td>EAC2_ISO7816_U_8p</td><td>EAC2_1.1</td><td>Compare DG16</td><td>AT_CERT_30p</td><td>id-DGContent-DG16</td></tr><tr><td>EAC2_ISO7816_U_8q</td><td>EAC2_1.1</td><td>Compare DG17</td><td>AT_CERT_30q</td><td>id-DGContent-DG17</td></tr><tr><td>EAC2_ISO7816_U_8r</td><td>EAC2_1.1</td><td>Compare DG18</td><td>AT_CERT_30r</td><td>id-DGContent-DG18</td></tr><tr><td>EAC2_ISO7816_U_8s</td><td>EAC2_1.1</td><td>Compare DG19</td><td>AT_CERT_30s</td><td>id-DGContent-DG19</td></tr><tr><td>EAC2_ISO7816_U_8t</td><td>EAC2_1.1</td><td>Compare DG20</td><td>AT_CERT_30t</td><td>id-DGContent-DG20</td></tr><tr><td>EAC2_ISO7816_U_8u</td><td>EAC2_1.1</td><td>Compare DG21</td><td>AT_CERT_30u</td><td>id-DGContent-DG21</td></tr><tr><td>EAC2_ISO7816_U_8v</td><td>EAC2_1.1</td><td>Compare DG22</td><td>AT_CERT_30v</td><td>id-DGContent-DG22</td></tr></table>

Table 25: Test cases EAC2_ISO7816_U_8

3.15.9 Test case EAC2_ISO7816_U_9

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_U_9</td></tr><tr><td>Purpose</td><td>Positive test of Compare command with two Discretionary Data Templates in Authentication Data Object containing age verification data and document validity verification data, verification successful, official domestic certificate</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Profile</td><td>eID, CMP</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using PIN, age verification and document verification must be allowed by CHAT2. The Terminal Authentication mechanism MUST have been performed with the certificates defined in “Certificate Set 30” chapter as DV_CERT_30 and AT_CERT_30x.3. Auxiliary data with valid Date of Birth data object and document validity data object MUST have been sent by authorized terminal during Terminal Authentication mechanism. Date of birth and document validity MUST fit the required age and validity.4. The Chip Authentication MUST have been performed5. The eID application MUST have been selected6. All APDUs are sent as valid Secure Messaging APDUs</td></tr><tr><td>Test scenario</td><td>1. Send the given Compare APDU to the eID Card.</td></tr></table>

<!-- page: 386 -->

<table><tr><td></td><td>&#x27;0C 33 00 00 &lt;Lc&gt; 85 &lt;L85&gt; &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;&lt;Cryptogram&gt; contains the following encrypted data objects:&lt;id-DateOfBirth&gt;2. Send the given Compare APDU to the eID Card.&#x27;0C 33 00 00 &lt;Lc&gt; 85 &lt;L85&gt; &lt;Cryptogram&gt;
8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects:&lt;id-DateOfExpiry&gt;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response.2. &#x27;90 00&#x27; within a valid Secure Messaging response.</td></tr></table>

# 3.15.10 Test case EAC2_ISO7816_U_10

<table><tr><td>Test-ID</td><td>EAC2_ISO7816_U_10</td></tr><tr><td>Purpose</td><td>Positive test with three Discretionary Data Templates in Authentication Data Object containing age verification data, document validity verification data and MunicipalityID verification data, verification successful, official domestic certificate</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Profile</td><td>eID, CMP</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using PIN, age verification and document verification must be allowed by CHAT2. The Terminal Authentication mechanism MUST have been performed with the certificates defined in “Certificate Set 30“ chapter as DV_CERT_30 and AT_CERT_30x.3. Auxiliary data with valid Date of Birth data object, document validity data object and MunicipalityID data object MUST have been sent by authorized terminal during Terminal Authentication mechanism. Date of birth, document validity and MunicipalityID MUST fit the required age, validity and MunicipalityID.4. The Chip Authentication MUST have been performed5. The eID application MUST have been selected6. All APDUs are sent as valid Secure Messaging APDUs</td></tr><tr><td>Test scenario</td><td>1. Send the given Compare APDU to the eID Card.&#x27;0C 33 00 00 &lt;Lc&gt; 85 &lt;L85&gt; &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;&lt;Cryptogram&gt; contains the following encrypted data objects:&lt;id-DateOfBirth&gt;2. Send the given Compare APDU to the eID Card.&#x27;0C 33 00 00 &lt;Lc&gt; 85&lt;L85&gt; &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;&lt;Cryptogram&quot; contains the following encrypted data objects:&lt;id-DateOfExpiry&gt;3. Send the given Compare APDU to the eID Card.&#x27; 0C 33 00 00 &lt;Lc&gt; 87&lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08</td></tr></table>

<!-- page: 387 -->

<table><tr><td></td><td></td><td>&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects:&lt;id-MunicipalityID&gt;</td></tr><tr><td>Expected results</td><td colspan="2">1. &#x27;90 00&#x27; within a valid Secure Messaging response.2. &#x27;90 00&#x27; within a valid Secure Messaging response.3. &#x27;90 00&#x27; within a valid Secure Messaging response.</td></tr></table>

# 3.15.11 Test case EAC2_ISO7816_U_11

<table><tr><td>Test-ID</td><td>EAC2_ISO7816_U_11</td></tr><tr><td>Purpose</td><td>Positive test with two Discretionary Data Templates of the same type in Authentication Data Object containing two age verification data objects with same OID, verification of last data object successful, official domestic certificate</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Profile</td><td>eID, CMP</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using PIN, age verification and document verification must be allowed by CHAT2. The Terminal Authentication mechanism MUST have been performed with the certificates defined in “Certificate Set 30“ chapter as DV_CERT_30 and AT_CERT_30x.3. Auxiliary data with two valid Date of Birth data objects MUST have been sent by authorized terminal during Terminal Authentication mechanism. The first date of birth MUST NOT fit the required age, the second date of birth MUST fit the required age.4. The Chip Authentication MUST have been performed5. The eID application MUST have been selected6. All APDUs are sent as valid Secure Messaging APDUs</td></tr><tr><td>Test scenario</td><td>1. Send the given Compare APDU to the eID Card.‘0C 33 00 00 &lt;Lc&gt; 85 &lt;L85&gt; &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00’&lt;Cryptogram&gt; contains the following encrypted data objects:&lt;id-DateOfBirth&gt;</td></tr><tr><td>Expected results</td><td>1. ’90 00’ within a valid Secure Messaging response.</td></tr></table>

# 3.15.12 Test case EAC2_ISO7816_U_12

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_U_12</td></tr><tr><td>Purpose</td><td>Negative test with two Discretionary Data Templates of the same type in Authentication Data Object containing two age verification data objects with same OID, verification of last data object fail, official domestic certificate</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Profile</td><td>eID, CMP</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using PIN, age verification and document verification must be allowed by CHAT2. The Terminal Authentication mechanism MUST have been performed with</td></tr></table>

<!-- page: 388 -->

<table><tr><td></td><td>the certificates defined in “Certificate Set 30“ chapter as DV_CERT_30 and AT_CERT_30x.3. Auxiliary data with two valid Date of Birth data objects MUST have been sent by authorized terminal during Terminal Authentication mechanism. The first date of birth MUST fit the required age, the second date of birth MUST NOT fit the required age.4. The Chip Authentication MUST have been performed5. The eID application MUST have been selected6. All APDUs are sent as valid Secure Messaging APDUs</td></tr><tr><td>Test scenario</td><td>1. Send the given Compare APDU to the eID Card.‘0C 33 00 00 &lt;Lc&gt; 85 &lt;L85&gt; &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00’&lt;Cryptogram&gt; contains the following encrypted data objects:&lt;id-DateOfBirth&gt;</td></tr><tr><td>Expected results</td><td>1. ‘63 40’ or Checking error in a valid Secure Messaging response.</td></tr></table>

# 3.15.13 Test case EAC2_ISO7816_U_13

<table><tr><td>Test-ID</td><td>EAC2_ISO7816_U_13</td></tr><tr><td>Purpose</td><td>Negative test with invalid Authentication Data Object containing an incorrect Discretionary Data Template tag</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Profile</td><td>eID, CMP</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using PIN, age verification and document verification must be allowed by CHAT2. The Terminal Authentication mechanism MUST have been performed with the certificates defined in “Certificate Set 30“ chapter as DV_CERT_30 and AT_CERT_30x.Auxiliary data with invalid Date of Birth data objects MUST have been sent by authorized terminal during Terminal Authentication mechanism. The date of birth MUST fit the required age, but an incorrect tag 0x72 (instead of 0x73) is used.The Chip Authentication MUST have been performedThe eID application MUST have been selectedAll APDUs are sent as valid Secure Messaging APDUs</td></tr><tr><td>Test scenario</td><td>Send the given Compare APDU to the eID Card.‘0C 33 00 00 &lt;Lc&gt; 85 &lt;L85&gt; &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00’&lt;Cryptogram&gt; contains the following encrypted data objects:&lt;id-DateOfBirth&gt;</td></tr><tr><td>Expected results</td><td>Checking error in a valid Secure Messaging response.</td></tr></table>

# 3.15.14 Test case EAC2_ISO7816_U_14

<table><tr><td>Test-ID</td><td>EAC2_ISO7816_U_14</td></tr></table>

<!-- page: 389 -->

<table><tr><td>Purpose</td><td>Negative test with invalid Authentication Data Object containing an incorrect OID tag</td></tr><tr><td>Version</td><td>EAC2 1.1</td></tr><tr><td>Profile</td><td>eID, CMP</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed using PIN, age verification and document verification must be allowed by CHAT2. The Terminal Authentication mechanism MUST have been performed with the certificates defined in “Certificate Set 30“ chapter as DV_CERT_30 and AT_CERT_30x.3. Auxiliary data with invalid Date of Birth data objects MUST have been sent by authorized terminal during Terminal Authentication mechanism. The first date of birth MUST fit the required age, but an incorrect tag 0x07 (instead of 0x06) for OID is used.4. The Chip Authentication MUST have been performed5. The eID application MUST have been selected6. All APDUs are sent as valid Secure Messaging APDUs</td></tr><tr><td>Test scenario</td><td>1. Send the given Compare APDU to the eID Card.‘0C 33 00 00 &lt;Lc&gt; 85 &lt;L85&gt; &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00’&lt;Cryptogram&gt; contains the following encrypted data objects:&lt;id-DateOfBirth&gt;</td></tr><tr><td>Expected results</td><td>1. Checking error in a valid Secure Messaging response.</td></tr></table>

<!-- page: 390 -->

# 3.16 Unit test EAC2_ISO7816_V_Chip Authentication Version 3

This version of the Chip Authentication is an alternative to Chip Authentication Version 2 combined with Restricted Identification providing also an authentication of the sector-specific identifier towards the terminal and the pseudonymity of the eIDAS token without the need to use the same keys on several chips. Cryptographically, the protocol is based on the combination of an ephemeral key agreement with a Pseudonymous Signature (PS).

The EF.CardSecurity file may contain an optional key reference identifier. This is useful if the chip supports multiple keys for Chip Authentication. The MSE:Set AT command can be called either with implicit key selection if no key reference is included in EF.CardSecurity or with the explicit key reference defined in the EF.CardSecurity element. All tests in this unit SHOULD be used with implicit or explicit key reference depending on the presence of the key reference element in EF.CardSecurity.

The EF.CardSecurity may contain more than one ChipAuthenticationPublicKeyInfo. In this case, all appropriate tests MUST be performed for each key. The corresponding test case is only rated as a PASS if all test case runs are completed successfully. For test cases where the Chip Authentication mechanism is just used as precondition the first key is always used.

The tests defined in this test unit shall be run once. In Preconditions and otherwise specified, Terminal Authentication version 2 SHALL be performed with the certificates DV_CERT_17 and AT_CERT_17i.

The eIDAS token MAY return up to two sector-specific pseudonyms during execution of the Pseudonymous Signature Authentication (PSA). In the appropriate test cases of this Unit, the generation and output of each pseudonym shall conform to the PSAInfo information provided in the ICS. If not, the step of the scenario shall fail.

## 3.16.1 Test case EAC2_ISO7816_V_1

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_V_1</td></tr><tr><td>Purpose</td><td>Positive test: Perform Chip Authentication Version 3 with MSE: Set AT / General Authenticate commands</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Profile</td><td>eID, CA3</td></tr><tr><td>Preconditions</td><td>1. Perform PACE with Generic Mapping2. Terminal Authentication Version 2 must be performed3. Extract ChipAuthenticationPublicKeyInfo from EF.CardSecurity and generate an ephemeral key pair</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set AT APDU to the eIDAS token:&#x27;00 22 41 A4 &lt;Lc&gt; 80 &lt;L80&gt; &lt;CA OID&gt; 84 &lt;L84&gt;&lt;private key reference&gt;&#x27;within Secure Messaging. The private key reference MUST be included in the APDU specified in the ChipAuthenticationInfo structure stored in the file EF.CardSecurity2. Send the given General Authenticate APDU to the eIDAS token:&#x27;00 86 00 00 &lt;Lc&gt; 7C &lt;L7c&gt; 80 &lt;L80&gt; &lt;ephemeral public key&gt; &lt;Lc&gt;&#x27;within Secure Messaging3. Restart Secure Messaging with new derived session keys</td></tr></table>

<!-- page: 391 -->

<table><tr><td></td><td>4. Send the given MSE: Set AT APDU to the eIDAS token:&#x27;00 22 41 A4 &lt;\( L_e \)&gt; 80 &lt;\( L_{80} \)&gt; &lt;PSA OID&gt; 84 &lt;\( L_{84} \)&gt;</td></tr><tr><td></td><td>private key reference&gt;&#x27;within Secure Messaging5. Compute Pseudonymous Signature with ephemeral public key as input.Perform Pseudonymous Signature Authentication with computed signature:&#x27;00 86 00 00 &lt;\( L_e \)&gt; 7C &lt;\( L_{7C} \)&gt; 80 &lt;\( L_{80} \)&gt; &lt;sector public key&gt; &lt;\( L_e \)&gt;&#x27;within Secure Messaging</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response2. &#x27;7C &lt;\( L_{7C} \)&gt; 81 &lt;\( L_{81} \)&gt; &lt;Public Key&gt; 90 00&#x27; in a valid Secure Messaging response3. -4. &#x27;90 00&#x27; within a valid Secure Messaging response5. &#x27;7C &lt;\( L_{7C} \)&gt; 82 &lt;\( L_{82} \)&gt; &lt;First Pseudonym Public Key&gt; 83 &lt;\( L_{83} \)&gt; &lt;Second Pseudonym Public Key&gt; 84 &lt;\( L_{84} \)&gt; &lt;Pseudonymous Signature&gt; 90 00&#x27; in a valid Secure Messaging response.The presence of Tag 82 and Tag 83 shall be coherent with the ICS</td></tr></table>

# 3.16.2 Test case EAC2_ISO7816_V_2

<table><tr><td>Test-ID</td><td>EAC2_ISO7816_V_2</td></tr><tr><td>Purpose</td><td>Positive test: Perform Chip Authentication Version 3 with MSE: Set AT / General Authenticate commandsThe ephemeral PACE-GM Public key shall be reused by the chip. If not, the test is not applicable</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Profile</td><td>eID, CA3_ReUse</td></tr><tr><td>Preconditions</td><td>1. ECDH Domain parameters between PACE-GM and CA3 must be identical2. Perform PACE with Generic Mapping3. Terminal Authentication Version 2 must be performed4. Extract ChipAuthenticationPublicKeyInfo from EF.CardSecurity and generate an ephemeral key pair</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set AT APDU to the eIDAS token:&#x27;00 22 41 A4\( &lt;L_c&gt; \) 80 \( &lt;L_{80}&gt; \) &lt;CA OID&gt; 84 \( &lt;L_{84}&gt; \)&lt;private key reference&gt;&#x27;within Secure Messaging. The private key reference MUST be included in the APDU specified in the ChipAuthenticationInfo structure stored in EF.CardSecurity file2. Send the given General Authenticate APDU to the eIDAS token:&#x27;00 86 00 00 \( &lt;L_c&gt; \) 7C \( &lt;L_{7C}&gt; \) 80 \( &lt;L_{80}&gt; \) &lt;ephemeral public key&gt; \( &lt;L_e&gt; \)&#x27;within Secure Messaging</td></tr></table>

<!-- page: 392 -->

<table><tr><td></td><td>3. Restart Secure Messaging with new derived session keys4. Send the given MSE: Set AT APDU to the eIDAS token:&#x27;00 22 41 A4 &lt;Lc&gt; 80 &lt;L80&gt; &lt;PSA OID&gt; 84 &lt;L84&gt;&lt;private key reference&gt;&#x27;within Secure Messaging5. Compute Pseudonymous Signature with ephemeral public key as input.Use the ephemeral public key of PACE mapping (GM) as ephemeral public key.Perform Pseudonymous Signature Authentication with computed signature:&#x27;00 86 00 00 &lt;Lc&gt; 7C &lt;L7c&gt; 80 &lt;L80&gt; &lt;sector public key&gt; &lt;L8&gt;&#x27;within Secure Messaging</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response2. &#x27;7C &lt;L7c&gt; 81 &lt;L81&gt; &lt;Public Key&gt; 90 00&#x27; in a valid Secure Messaging response. The Public Key shall be identical to the one sent during the step 2 of PACE GM mechanism3. -4. &#x27;90 00&#x27; within a valid Secure Messaging response5. &#x27;7C &lt;L7c&gt; 82 &lt;L82&gt; &lt;First Pseudonym Public Key&gt; 83 &lt;L83&gt; &lt;Second Pseudonym Public Key&gt; 84 &lt;L84&gt; &lt;Pseudonymous Signature&gt; 90 00&#x27; in a valid Secure Messaging response.The presence of Tag 82 and Tag 83 shall be coherent with the ICS</td></tr></table>

# 3.16.3 Test case EAC2_ISO7816_V_3

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_V_3</td></tr><tr><td>Purpose</td><td>Negative test: Perform Pseudonymous Signature command with a valid ephemeral public key, but without Secure Messaging</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Profile</td><td>eID, CA3</td></tr><tr><td>Preconditions</td><td>Perform PACE with Generic MappingTerminal Authentication Version 2 must be performedExtract ChipAuthenticationPublicKeyInfo from EF.CardSecurity and generate an ephemeral key pair</td></tr><tr><td>Test scenario</td><td>Send the given MSE: Set AT APDU to the eIDAS token:&#x27;00 22 41 A4 &lt;Lc&gt; 80 &lt;L80&gt; &lt;CA OID&gt; 84 &lt;L84&gt;</td></tr></table>

<!-- page: 393 -->

<table><tr><td></td><td>3. Restart Secure Messaging with new derived session keys4. Send the given MSE: Set AT APDU to the eIDAS token:&#x27;00 22 41 A4 &lt;Lc&gt; 80 &lt;L80&gt; &lt;PSA OID&gt; 84 &lt;L84&gt;</td></tr><tr><td></td><td>private key reference&gt;&#x27;within Secure Messaging5. Compute Pseudonymous Signature with ephemeral public key as input.Perform Pseudonymous Signature Authentication with computed signature:&#x27;00 86 00 00 &lt;Lc&gt; 7C &lt;L7c&gt; 80 &lt;L80&gt; &lt;sector public key&gt; &lt;Le&gt;&#x27;without Secure Messaging</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response2. &#x27;7C &lt;L7c&gt; 81 &lt;L81&gt; &lt;Public Key&gt; 90 00&#x27; in a valid Secure Messaging response3. -4. &#x27;90 00&#x27; within a valid Secure Messaging response5. Checking error or Execution error or Warning in plain response</td></tr></table>

# 3.16.4 Test case EAC2_ISO7816_V_4

<table><tr><td>Test-ID</td><td>EAC2_ISO7816_V_4</td></tr><tr><td>Purpose</td><td>Negative test: Perform Pseudonymous Signature command with a valid ephemeral public key, but with invalid data object tag for the sector public key.</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Profile</td><td>eID, CA3</td></tr><tr><td>Preconditions</td><td>1. Perform PACE with Generic Mapping2. Terminal Authentication Version 2 must be performed3. Extract ChipAuthenticationPublicKeyInfo from EF.CardSecurity and generate an ephemeral key pair</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set AT APDU to the eIDAS token: &#x27;00 22 41 A4</td></tr></table>

<!-- page: 394 -->

<table><tr><td></td><td>5. Compute Pseudonymous Signature with ephemeral public key as input.Perform Pseudonymous Signature Authentication with computed signature, using a wrong tag (84 instead of 80):&#x27;00 86 00 00 &lt;\( L_c \)&gt; 7C &lt;\( L_{7c} \)&gt; 84 &lt;\( L_{84} \)&gt; &lt;sector public key&gt; &lt;\( L_e \)&gt;&#x27;within Secure Messaging</td></tr><tr><td>Expected results</td><td>1. ‘90 00’ within a valid Secure Messaging response2. &#x27;7C &lt;\( L_{7c} \)&gt; 81 &lt;\( L_{81} \)&gt; &lt;Public Key&gt; 90 00&#x27; in a valid Secure Messaging response3. -4. ‘90 00’ within a valid Secure Messaging response5. Checking error or Execution error or Warning in valid Secure Messaging response</td></tr></table>

# 3.16.5 Test case EAC2_ISO7816_V_5

<table><tr><td>Test-ID</td><td>EAC2_ISO7816_V_5</td></tr><tr><td>Purpose</td><td>Negative test: Perform Pseudonymous Signature command with a valid ephemeral public key, but with missing sector public key</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Profile</td><td>eID, CA3</td></tr><tr><td>Preconditions</td><td>1. Perform PACE with Generic Mapping2. Terminal Authentication Version 2 must be performed3. Extract ChipAuthenticationPublicKeyInfo from EF.CardSecurity and generate an ephemeral key pair</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set AT APDU to the eIDAS token: &#x27;00 22 41 A4 &lt;\( L_c \)&gt; 80 &lt;\( L_{80} \)&gt; &lt;CA OID&gt; 84 &lt;\( L_{84} \)&gt; &lt;private key reference&gt;&#x27; within Secure Messaging. The private key reference MUST be included in the APDU specified in the ChipAuthenticationInfo structure stored in EF.CardSecurity file2. Send the given General Authenticate APDU to the eIDAS token: &#x27;00 86 00 00 &lt;\( L_c \)&gt; 7C &lt;\( L_{7C} \)&gt; 80 &lt;\( L_{80} \)&gt; &lt;ephemeral public key&gt; &lt;\( L_e \)&gt;&#x27; within Secure Messaging3. Restart Secure Messaging with new derived session keys4. Send the given MSE: Set AT APDU to the eIDAS token: &#x27;00 22 41 A4 &lt;\( L_c \)&gt; 80 &lt;\( L_{80} \)&gt; &lt;PSA OID&gt; 84 &lt;\( L_{84} \)&gt; &lt;private key reference&gt;&#x27; within Secure Messaging5. Compute Pseudonymous Signature with ephemeral public key as input. Perform Pseudonymous Signature Authentication with computed signature but missing sector public key: &#x27;00 86 00 00 &lt;\( L_c \)&gt; 7C 00 &lt;\( L_e \)&gt;&#x27;</td></tr></table>

<!-- page: 395 -->

<table><tr><td></td><td>within Secure Messaging</td></tr><tr><td>Expected results</td><td>1. ‘90 00’ within a valid Secure Messaging response2. &#x27;7C &lt;L7C&gt; 81 &lt;L81&gt; &lt;Public Key&gt; 90 00&#x27; in a valid Secure Messaging response3. -4. ‘90 00’ within a valid Secure Messaging response5. Checking error or Execution error or Warning in valid Secure Messaging response</td></tr></table>

# 3.16.6 Test case EAC2_ISO7816_V_6

<table><tr><td>Test-ID</td><td>EAC2_ISO7816_V_6</td></tr><tr><td>Purpose</td><td>Negative test: Perform Pseudonymous Signature command with a valid ephemeral public key, but with an empty sector public key</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Profile</td><td>eID, CA3</td></tr><tr><td>Preconditions</td><td>1. Perform PACE with Generic Mapping2. Terminal Authentication Version 2 must be performed3. Extract ChipAuthenticationPublicKeyInfo from EF.CardSecurity and generate an ephemeral key pair</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set AT APDU to the eIDAS token: &#x27;00 22 41 A4 &lt;Lc&gt; 80 &lt;L80&gt; &lt;CA OID&gt; 84 &lt;L84&gt;</td></tr><tr><td></td><td>private key reference&gt;&#x27; within Secure Messaging. The private key reference MUST be included in the APDU specified in the ChipAuthenticationInfo structure stored in EF.CardSecurity file2. Send the given General Authenticate APDU to the eIDAS token: &#x27;00 86 00 00 &lt;Lc&gt; 7C &lt;L7c&gt; 80 &lt;L80&gt;</td></tr><tr><td></td><td>public key&gt;</td></tr><tr><td></td><td>within Secure Messaging3. Restart Secure Messaging with new derived session keys4. Send the given MSE: Set AT APDU to the eIDAS token: &#x27;00 22 41 A4 &lt;Lc&gt; 80 &lt;L80&gt;</td></tr><tr><td></td><td>&lt;private key reference&gt;</td></tr><tr><td></td><td>within Secure Messaging5. Compute Pseudonymous Signature with ephemeral public key as input.Perform Pseudonymous Signature Authentication with computed signature but empty sector public key:&#x27;00 86 00 00 &lt;Lc&gt; 7C 03 80 01 00 &lt;Lc&gt;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response2. &#x27;7C &lt;Lc&gt; 81 &lt;L81&gt;</td></tr><tr><td></td><td>response3. -</td></tr></table>

<!-- page: 396 -->

<table><tr><td></td><td>4. ‘90 00’ within a valid Secure Messaging response5. Checking error or Execution error or Warning in valid Secure Messaging response</td></tr></table>

# 3.16.7 Test case EAC2_ISO7816_V_7

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_V_7</td></tr><tr><td>Purpose</td><td>Negative test: Perform Chip Authentication Version 3 of the Anonymous Diffie-Hellman in the first part, but with old session keys during the Pseudonymous Signature Authentication</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Profile</td><td>eID, CA3</td></tr><tr><td>Preconditions</td><td>Perform PACE with Generic MappingTerminal Authentication Version 2 must be performedExtract ChipAuthenticationPublicKeyInfo from EF.CardSecurity and generate an ephemeral key pair</td></tr><tr><td>Test scenario</td><td>Send the given MSE: Set AT APDU to the eIDAS token:&#x27;00 22 41 A4 &lt;Lc&gt; 80 &lt;L80&gt; &lt;CA OID&gt; 84 &lt;L84&gt; &lt;private key reference&gt;&#x27; within Secure Messaging. The private key reference MUST be included in the APDU specified in the ChipAuthenticationInfo structure stored in EF.CardSecurity fileSend the given General Authenticate APDU to the eIDAS token:&#x27;00 86 00 00 &lt;Lc&gt; 7C &lt;L7c&gt; 80 &lt;L80&gt; &lt;ephemeral public key&gt; &lt;L8&gt;&#x27; within Secure MessagingDo not restart Secure Messaging and send the given MSE: Set AT APDU with old SM keys to the eIDAS token:&#x27;00 22 41 A4 &lt;Lc&gt; 80 &lt;L80&gt; &lt;PSA OID&gt; 84 &lt;L84&gt;&#x27;private key reference&#x27; within secure messaging (old SM keys)</td></tr><tr><td>Expected results</td><td>&#x27;90 00&#x27; within a valid Secure Messaging response&#x27; 7C &lt;L7c&gt; 81 &lt;L81&gt; &lt;Public Key&gt; 90 00&#x27; in a valid Secure Messaging responseChecking error or Execution error or Warning in plain</td></tr></table>

# 3.16.8 Test case EAC2_ISO7816_V_8

<table><tr><td>Test – ID</td><td>EAC2_ISO7816_V_8</td></tr><tr><td>Purpose</td><td>Negative test: Perform Chip Authentication Version 3 with a public key in the first General Authenticate command that does not match the compressed public key sent during Terminal Authentication</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Profile</td><td>eID, CA3</td></tr></table>

<!-- page: 397 -->

<table><tr><td>Preconditions</td><td>1. Perform PACE with Generic Mapping2. Terminal Authentication Version 2 must be performed3. Extract ChipAuthenticationPublicKeyInfo from EF.CardSecurity and generate an ephemeral key pair</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set AT APDU to the eIDAS token:&#x27;00 22 41 A4 &lt;Lc&gt; 80 &lt;L80&gt; &lt;CA OID&gt; 84 &lt;L84&gt;</td></tr><tr><td>Expected results</td><td>1. ‘90 00’ within a valid Secure Messaging response2. Checking error or Execution error or Warning in valid Secure Messaging response</td></tr></table>

3.16.9 Test case EAC2_ISO7816_V_9

<table><tr><td>Test-ID</td><td>EAC2_ISO7816_V_9</td></tr><tr><td>Purpose</td><td>Negative test: Perform Chip Authentication Version 3 with a public key in the first General Authenticate command that is not on the curve</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Profile</td><td>eID, CA3</td></tr><tr><td>Preconditions</td><td>1. Perform PACE with Generic Mapping2. Terminal Authentication Version 2 must be performed3. Extract ChipAuthenticationPublicKeyInfo from EF.CardSecurity and generate an ephemeral key pair</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set AT APDU to the eIDAS token:&#x27;00 22 41 A4 &lt;Lc&gt; 80 &lt;L80&gt; &lt;CA OID&gt; 84 &lt;L84&gt;</td></tr><tr><td>Expected results</td><td>within secure Messaging. The private key reference MUST be included in the APDU specified in the ChipAuthenticationInfo structure stored in EF.CardSecurity file2. Send the given General Authenticate APDU to the eIDAS token:&#x27;00 86 00 00 &lt;Lc&gt; 7C &lt;L7c&gt; 80 &lt;L80&gt; &lt;ephemeral public key&gt; &lt;L8&gt;&#x27; within Secure Messaging. Use an ephemeral public key that does not belong to the curve.</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response2. Checking error or Execution error or Warning in valid Secure Messaging response</td></tr></table>

<!-- page: 398 -->

3.16.10 Test case EAC2_ISO7816_V_10

<table><tr><td>Test-ID</td><td>EAC2_ISO7816_V_10</td></tr><tr><td>Purpose</td><td>Negative test: Perform Chip Authentication Version 3 without Anonymous Diffie-Hellman key agreement before Pseudonymous Signature Authentication.</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Profile</td><td>eID, CA3</td></tr><tr><td>Preconditions</td><td>1. Perform PACE with Generic Mapping2. Terminal Authentication Version 2 must be performed3. Extract ChipAuthenticationPublicKeyInfo from EF.CardSecurity and generate an ephemeral key pair</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set AT APDU to the eIDAS token:&#x27;00 22 41 A4 &lt;Lc&gt; 80 &lt;L80&gt; &lt;CA OID&gt; 84 &lt;L84&gt;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response2. If CA2 is NOT supported: Checking error or Execution error or Warning in valid Secure Messaging responseIf CA2 is supported: &#x27;90 00&#x27; in a valid Secure Messaging response</td></tr></table>

3.16.11 Test case EAC2_ISO7816_V_11

<table><tr><td>Test-ID</td><td>EAC2_ISO7816_V_11</td></tr><tr><td>Purpose</td><td>Positive test: Perform Chip Authentication Version 3 commands in an unusual sequence: commands of ADH are performed once and commands of PSA are performed a second time</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Profile</td><td>eID, CA3</td></tr><tr><td>Preconditions</td><td>1. Perform PACE with Generic Mapping2. Terminal Authentication Version 2 must be performed3. Extract ChipAuthenticationPublicKeyInfo from EF.CardSecurity and generate an ephemeral key pair</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set AT APDU to the eIDAS token: &#x27;00 22 41 A4 &lt;Lc&gt; 80 &lt;L80&gt; &lt;CA OID&gt; 84 &lt;L84&gt;</td></tr></table>

<!-- page: 399 -->

<table><tr><td></td><td>&#x27;00 86 00 00 &lt;Lc&gt; 7C &lt;L7c&gt; 80 &lt;L80&gt; &lt;ephemeral public key&gt; &lt;Le&gt;&#x27;within Secure MessagingRestart Secure Messaging with new derived session keysSend the given MSE: Set AT APDU to the eIDAS token:&#x27;00 22 41 A4 &lt;Lc&gt; 80 &lt;L80&gt; &lt;PSA OID&gt; 84 &lt;L84&gt;&lt;private key reference&gt;&#x27;within Secure MessagingCompute Pseudonymous Signature with a correct ephemeral public key as input.Perform Pseudonymous Signature Authentication with computed signature:&#x27;00 86 00 00 &lt;Lc&gt; 7C &lt;L7c&gt; 80 &lt;L87&gt; &lt;sector public key&gt; &lt;Le&gt;&#x27;within Secure MessagingSend the given MSE: Set AT APDU to the eIDAS token:&#x27;00 22 41 A4 &lt;Lc&gt; 80 &lt;L80&gt; &lt;PSA OID&gt; 84 &lt;L84&gt;&lt;private key reference&gt;&#x27;within Secure MessagingCompute Pseudonymous Signature with a correct ephemeral public key as input.Perform Pseudonymous Signature Authentication with computed signature:&#x27;00 86 00 00 &lt;Lc&gt; 7C &lt;L7c&gt; 80 &lt;L80&gt; &lt;sector public key&gt; &lt;L8&gt;&#x27;within Secure Messaging</td></tr><tr><td>Expected results</td><td>&#x27;90 00&#x27; within a valid Secure Messaging response&#x27;7C &lt;L7c&gt; 81 &lt;L81&gt; &lt;Public Key&gt; 90 00&#x27; in a valid Secure Messaging response&#x27; -&#x27;90 00&#x27; within a valid Secure Messaging response&#x27;7C &lt;L7c&gt; 82 &lt;L82&gt; &lt;First Pseudonym Public Key&gt; 83 &lt;L83&gt; &lt;Second Pseudonym Public Key&gt; 84 &lt;L84&gt; &lt;Pseudonymous Signature&gt; 90 00&#x27; in a valid Secure Messaging response.The presence of Tag 82 and Tag 83 shall be coherent with the ICS&#x27;90 00&#x27; within a valid Secure Messaging response&#x27;7C &lt;L7c&gt; 82 &lt;L82&gt; &lt;First Pseudonym Public Key&gt; 83 &lt;L83&gt; &lt;Second Pseudonym Public Key&gt; 84 &lt;L84&gt; &lt;Pseudonymous Signature&gt; 90 00&#x27; in a valid Secure Messaging response.The presence of Tag 82 and Tag 83 shall be coherent with the ICS</td></tr></table>

## 3.16.12 Test case EAC2_ISO7816_V_12

<table><tr><td>Test-ID</td><td>EAC2_ISO7816_V_12</td></tr></table>

<!-- page: 400 -->

<table><tr><td>Purpose</td><td>Negative test: Perform Chip Authentication Version 3 commands where PSA is using a sector-specific key that does not match to the hash of the certificate extension</td></tr><tr><td>Version</td><td>EAC2 1.1</td></tr><tr><td>Profile</td><td>eID, CA3</td></tr><tr><td>Preconditions</td><td>1. Perform PACE with Generic Mapping2. Terminal Authentication Version 2 must be performed3. Extract ChipAuthenticationPublicKeyInfo from EF.CardSecurity and generate an ephemeral key pair</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set AT APDU to the eIDAS token:&#x27;00 22 41 A4 &lt;Lc&gt; 80 &lt;L80&gt; &lt;CA OID&gt; 84 &lt;L84&gt;&lt;private key reference&gt;&#x27;within Secure Messaging. The private key reference MUST be included in the APDU specified in the ChipAuthenticationInfo structure stored in EF.CardSecurity file2. Send the given General Authenticate APDU to the eIDAS token:&#x27;00 86 00 00 &lt;Lc&gt; 7C &lt;L7c&gt; 80 &lt;L80&gt; &lt;ephemeral public key&gt;&lt;Lc&gt;&#x27;within Secure Messaging3. Restart Secure Messaging with new derived session keys4. Send the given MSE: Set AT APDU to the eIDAS token:&#x27;00 22 41 A4 &lt;Lc&gt; 80 &lt;L80&gt; &lt;PSA OID&gt; 84 &lt;L84&gt;&lt;private key reference&gt;&#x27;within Secure Messaging5. Compute Pseudonymous Signature with a correct ephemeral public key as input.Perform Pseudonymous Signature Authentication with computed signature. Use a sector-specific key that does not match to hash of certificate extension:&#x27;00 86 00 00 &lt;Lc&gt; 7C &lt;L7c&gt; 80 &lt;L80&gt; &lt;sector public key&gt; &lt;Le&gt;&#x27;within Secure Messaging</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response2. &#x27;7C &lt;L7c&gt; 81 &lt;L81&gt; &lt;Public Key&gt; 90 00&#x27; in a valid Secure Messaging response3. -4. &#x27;90 00&#x27; within a valid Secure Messaging response5. &#x27;Checking error or Execution error or Warning in valid Secure Messaging response</td></tr></table>

<!-- page: 401 -->

# 4 Tests for layer 7 (Data Structure)

## 4.1 Unit EAC2_DATA_A, EF.CardAccess

This unit covers all tests about the coding of the elementary file EF.CardAccess containing relevant data for establishing the security protocols PACE, CA and TA.

### 4.1.1 Test case EAC2_DATA_A_1a

<table><tr><td>Test - ID</td><td>EAC2_DATA_A_1a</td></tr><tr><td>Purpose</td><td>Test the ASN.1 encoding of the SecurityInfos (PACE)</td></tr><tr><td>Version</td><td>EAC2_1.03</td></tr><tr><td>Profile</td><td>PACE, TA2, (CA2 or CA3)</td></tr><tr><td>Preconditions</td><td>1. EF.CardAccess MUST have been read from the eID Card</td></tr><tr><td>Test scenario</td><td>1. The content of the SecurityInfos object MUST be encoded according to the SecurityInfos syntax definition.2. At least one PACEInfo object MUST exist3. For each supported set of proprietary PACE domain parameters a PACEDomainParameterInfo object MUST exist4. At least one TerminalAuthenticationInfo MUST exist5. Exactly one CardInfo MUST exist</td></tr><tr><td>Expected results</td><td>1. true2. true3. true4. true5. true</td></tr></table>

### 4.1.2 Test case EAC2_DATA_A_1b

<table><tr><td>Test - ID</td><td>EAC2_DATA_A_1b</td></tr><tr><td>Purpose</td><td>Test the ASN.1 encoding of the SecurityInfos (CA)</td></tr><tr><td>Version</td><td>EAC2_1.03</td></tr><tr><td>Profile</td><td>PACE, TA2, (CA2 or CA3), CSTA</td></tr><tr><td>Preconditions</td><td>1. EF.CardAccess MUST have been read from the eID Card</td></tr><tr><td>Test scenario</td><td>1. The content of the SecurityInfos object MUST be encoded according to the SecurityInfos syntax definition.2. At least one ChipAuthenticationInfo object MUST exist3. At least one ChipAuthenticationDomainParameterInfo MUST exist</td></tr><tr><td>Expected results</td><td>1. true</td></tr></table>

<!-- page: 402 -->

<table><tr><td></td><td>2. true3. true</td></tr></table>

# 4.1.3 Test case EAC2_DATA_A_2

<table><tr><td>Test - ID</td><td>EAC2_DATA_A_2</td></tr><tr><td>Purpose</td><td>Test the ASN.1 encoding of the PACEInfo</td></tr><tr><td>Version</td><td>EAC2_1.03</td></tr><tr><td>Profile</td><td>PACE</td></tr><tr><td>Preconditions</td><td>1. Test case EAC2_DATA_A_1 MUST have been performed2. The data object containing SecurityInfos is parsed and this test is repeated for each PACEInfo element containing the OID specified in the EAC 2.0 specification [R8] and the version element set to 2.</td></tr><tr><td>Test scenario</td><td>1. The PACEInfo element must follow the ASN.1 syntax definition in the EAC specification [R8].2. If standardized domain parameters are used the parameterID MUST reference a valid standardized domain parameter. If multiple proprietary domain parameters are used the parameterId reference in the PACEInfo MUST be coherent with the ICS (See A) and there MUST be a corresponding PACEDomainParameterInfo with compatible protocol OID (e.g. both contain DH-GM)</td></tr><tr><td>Expected results</td><td>1. true2. true</td></tr></table>

# 4.1.4 Test case EAC2_DATA_A_3

<table><tr><td>Test - ID</td><td>EAC2_DATA_A_3</td></tr><tr><td>Purpose</td><td>Test the ASN.1 encoding of the PACEDomainParameterInfoThis test case MUST be performed if proprietary domain parameters are used. If standardized domain parameters are used this test case MUST NOT be performed.</td></tr><tr><td>Version</td><td>EAC2_1.03</td></tr><tr><td>Profile</td><td>PACE</td></tr><tr><td>Preconditions</td><td>1. Test case EAC2_DATA_A_1 MUST have been performed2. The data object containing SecurityInfos is parsed and this test is repeated for each PACEDomainParameterInfo element containing the OID specified in the EAC 2.0 specification [R8].</td></tr><tr><td>Test scenario</td><td>1. The PACEDomainParameterInfo element must follow the ASN.1 syntax definition in the EAC specification [R8].2. The presence of the parameterId reference in the PACEDomainParameterInfo MUST be coherent with the ICS (See A) and there MUST be a corresponding PACEInfo with compatible protocol OID (e.g. both contain DH-GM)3. If proprietary domain parameters are used the algorithm identifier domainParameter MUST be suitable to the key agreement protocol and its</td></tr></table>

<!-- page: 403 -->

<table><tr><td></td><td>algorithm OID MUST be one of the following:• dhpublicnumber (OID: 1.2.840.10046.2.1)• id-ecPublicKey (OID: 1.2.840.10045.2.1)4. The algorithm identifier&#x27;s parameters MUST follow X9.42 (DH) [R11] or ECC specification (ECDH) [R6] and MUST be valid.</td></tr><tr><td>Expected results</td><td>1. true2. true3. true4. true</td></tr></table>

# 4.1.5 Test case EAC2_DATA_A_4

<table><tr><td>Test - ID</td><td>EAC2_DATA_A_4</td></tr><tr><td>Purpose</td><td>Test the ASN.1 encoding of the ChipAuthenticationInfo</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>(CA2 or CA3)</td></tr><tr><td>Preconditions</td><td>1. Test case EAC2_DATA_A_1 MUST have been performed2. The data object containing SecurityInfos is parsed and this test is repeated for each ChipAuthenticationInfo element containing the OID specified in the EAC specification [R8] and the version element set to 2. If there is no ChipAuthenticationInfo element available in EF.CardAccess, this test case can be skipped.</td></tr><tr><td>Test scenario</td><td>1. The ChipAuthenticationInfo element must follow the ASN.1 syntax definition in the EAC specification [R8].2. The presence of the keyId reference in the ChipAuthenticationInfo MUST be coherent with the ICS (See A)</td></tr><tr><td>Expected results</td><td>1. true2. true</td></tr></table>

# 4.1.6 Test case EAC2_DATA_A_5

<table><tr><td>Test - ID</td><td>EAC2_DATA_A_5</td></tr><tr><td>Purpose</td><td>Test the ASN.1 encoding of the ChipAuthenticationDomainParameterInfo</td></tr><tr><td>Version</td><td>EAC2_1.03</td></tr><tr><td>Profile</td><td>(CA2 or CA3)</td></tr><tr><td>Preconditions</td><td>1. Test case EAC2_DATA_A_1 MUST have been performed2. The data object containing SecurityInfos is parsed and this test is repeated for each ChipAuthenticationDomainParameterInfo element containing the OID specified in the EAC 2.0 specification [R8]. If there is no ChipAuthenticationDomainParameterInfo element available in EF.CardAccess, this test case can be skipped.</td></tr><tr><td>Test scenario</td><td>1. The ChipAuthenticationDomainParameterInfo element must follow the ASN.1 syntax definition in the EAC specification [R8].2. The presence of the keyId reference in the</td></tr></table>

<!-- page: 404 -->

<table><tr><td></td><td>ChipAuthenticationDomainParameterInfo MUST be coherent with the ICS (See A) and there MUST be a corresponding ChipAuthenticationInfo with compatible protocol OID (e.g. both contain DH)3. The algorithm identifier domainParameter MUST contain as parameters a valid Integer as specified in [R8] if standardized domain parameters are used.If proprietary domain parameters are used the algorithm identifier domainParameter MUST be suitable to the key agreement protocol and its algorithm OID MUST be one of the following:dhpublicnumber (OID: 1.2.840.10046.2.1)id-ecPublicKey (OID: 1.2.840.10045.2.1)4. The algorithm identifier&#x27;s parameters MUST follow X9.42 (DH) [R11] or ECC specification (ECDH) [R6] and MUST be valid.</td></tr><tr><td>Expected results</td><td>1. true2. true3. true4. true</td></tr></table>

# 4.1.7 Test case EAC2_DATA_A_6

<table><tr><td>Test - ID</td><td>EAC2_DATA_A_6</td></tr><tr><td>Purpose</td><td>Test the ASN.1 encoding of the TerminalAuthenticationInfo</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>TA2</td></tr><tr><td>Preconditions</td><td>1. Test case EAC2_DATA_A_1 MUST have been performed2. The data object containing SecurityInfos is parsed and this test is repeated for each TerminalAuthenticationInfo element containing the OID specified in the EAC 2.0 specification [R8] and the version element set to 2.</td></tr><tr><td>Test scenario</td><td>1. The TerminalAuthenticationInfo element must follow the ASN.1 syntax definition in the EAC specification [R8].</td></tr><tr><td>Expected results</td><td>1. true</td></tr></table>

# 4.1.8 Test case EAC2_DATA_A_7

<table><tr><td>Test - ID</td><td>EAC2_DATA_A_7</td></tr><tr><td>Purpose</td><td>Test the ASN.1 encoding of the CardInfo</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>CardInfo</td></tr><tr><td>Preconditions</td><td>1. Test case EAC2_DATA_A_1 MUST have been performed2. The data object containing SecurityInfos is parsed</td></tr><tr><td>Test scenario</td><td>1. The CardInfo element must follow the ASN.1 syntax definition in the EAC specification [R8].</td></tr><tr><td>Expected results</td><td>1. true</td></tr></table>

<!-- page: 405 -->

# 4.1.9 Test case EAC2_DATA_A_8

<table><tr><td>Test - ID</td><td>EAC2_DATA_A_8</td></tr><tr><td>Purpose</td><td>Test the ASN.1 encoding of the PSAInfo</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PSAInfo</td></tr><tr><td>Preconditions</td><td>1. Test case EAC2_DATA_A_1 MUST have been performed2. The data object containing SecurityInfos is parsed</td></tr><tr><td>Test scenario</td><td>1. The PSAInfo element must follow the ASN.1 syntax definition in the EAC specification [R8].</td></tr><tr><td>Expected results</td><td>1. true</td></tr></table>

# 4.1.10 Test case EAC2_DATA_A_9

<table><tr><td>Test - ID</td><td>EAC2_DATA_A_9</td></tr><tr><td>Purpose</td><td>Test the ASN.1 encoding of the PrivilegedTerminalInfo</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>PrivTerInfo</td></tr><tr><td>Preconditions</td><td>1. Test case EAC2_DATA_A_1 MUST have been performed2. The data object containing SecurityInfos is parsed</td></tr><tr><td>Test scenario</td><td>1. The PrivilegedTerminalInfo element must follow the ASN.1 syntax definition in the EAC specification [R8].</td></tr><tr><td>Expected results</td><td>1. true</td></tr></table>

# 4.2 Unit EAC2_DATA_B, EF.CardSecurity

This unit covers all tests about the coding of the elementary file EF.CardSecurity containing the full set of data for establishing the security protocols PACE, CA and TA. This file is digitally signed.

## 4.2.1 Test case EAC2_DATA_B_1

<table><tr><td>Test - ID</td><td>EAC2_DATA_B_1</td></tr><tr><td>Purpose</td><td>Test the ASN.1 encoding of the SecurityInfos in EF.CardSecurity</td></tr><tr><td>Version</td><td>EAC2_1.03</td></tr><tr><td>Profile</td><td>PACE, TA2, (CA2 or CA3)</td></tr><tr><td>Preconditions</td><td>1. EF.CardSecurity MUST have been read from the eID Card</td></tr><tr><td>Test scenario</td><td>1. The content of the SecurityInfos object MUST be encoded according to the SecurityInfos syntax definition.2. EF.CardSecurity MUST be implemented as SignedData according to the EAC specification [R8].3. The signature MUST be verified.4. At least one PACEInfo object MUST exist</td></tr></table>

<!-- page: 406 -->

<table><tr><td></td><td>5. For each supported set of proprietary PACE domain parameters a PACEDomainParameterInfo object MUST exist6. At least one ChipAuthenticationInfo object MUST exist7. At least one ChipAuthenticationDomainParameterInfo MUST exist8. At least one ChipAuthenticationPublicKeyInfo MUST exist9. At least one TerminalAuthenticationInfo MUST exist10. Exactly one CardInfoLocator MUST exist</td></tr><tr><td>Expected results</td><td>1. true2. true3. true4. true5. true6. true7. true8. true9. true10. true</td></tr></table>

# 4.2.2 Test cases EAC2_DATA_B_2 to EAC2_DATA_B_7

Test cases EAC2_DATA_B_2 to EAC2_DATA_B_7 are equally performed on SecurityInfo objects from EF.CardSecurity like test cases EAC2_DATA_A_2 to EAC2_DATA_A_7 were performed on SecurityInfo objects EF.CardAccess before. References to EAC2_DATA_A_1 are replaced by references to EAC2_DATA_B_1. The profile CSTA is only relevant for test suite EAC2_DATA_A but not for test suite EAC2_DATA_B. Also the conditions of test cases EAC2_DATA_A_4 and EAC2_DATA_A_5 are only relevant for test suite EAC2_DATA_A but not for test suite EAC2_DATA_B.

# 4.2.3 Test case EAC2_DATA_B_8

<table><tr><td>Test - ID</td><td>EAC2_DATA_B_8</td></tr><tr><td>Purpose</td><td>Test the ASN.1 encoding of the ChipAuthenticationPublicKeyInfo</td></tr><tr><td>Version</td><td>EAC2_1.03</td></tr><tr><td>Profile</td><td>(CA2 or CA3)</td></tr><tr><td>Preconditions</td><td>1. Test case EAC2_DATA_B_1 MUST have been performed2. The data object containing SecurityInfos is parsed and this test is repeated for each ChipAuthenticationPublicKeyInfo element containing the OID specified in the EAC 2.0 specification [R8].</td></tr><tr><td>Test scenario</td><td>1. The ChipAuthenticationPublicKeyInfo element must follow the ASN.1 syntax definition in the EAC specification [R8].2. The presence of the keyId reference in the ChipAuthenticationPublicKeyInfo MUST be coherent with the ICS (See Annex A) and there MUST be corresponding ChipAuthenticationInfo and ChipAuthenticationDomainParameterInfo with compatible protocol OID (e.g. all contain DH)</td></tr></table>

<!-- page: 407 -->

<table><tr><td></td><td>3. The algorithm identifier MUST contain as parameters a valid Integer as specified in [R8] if standardized domain parameters are used.If proprietary domain parameters are used the algorithm identifier MUST be suitable to the key agreement protocol and its algorithm OID MUST be one of the following:dhpublicnumber (OID: 1.2.840.10046.2.1)id-ecPublicKey (OID: 1.2.840.10045.2.1)4. The algorithm identifier&#x27;s parameters MUST follow X9.42 (DH) [R11] or ECC specification (ECDH) [R6] and MUST be valid.</td></tr><tr><td>Expected results</td><td>1. true2. true3. true4. true</td></tr></table>

# 4.2.4 Test case EAC2_DATA_B_9

<table><tr><td>Test - ID</td><td>EAC2_DATA_B_9</td></tr><tr><td>Purpose</td><td>Test the ASN.1 encoding of the RestrictedIdentificationInfo</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>RI</td></tr><tr><td>Preconditions</td><td>1. Test case EAC2_DATA_B_1 MUST have been performed and at least one RestrictedIdentificationInfo object MUST exist2. The data object containing SecurityInfos is parsed and this test is repeated for each RestrictedIdentificationInfo element containing the OID specified in the EAC specification [R8] and the version element set to 1.</td></tr><tr><td>Test scenario</td><td>1. The RestrictedIdentificationInfo element must follow the ASN.1 syntax definition in the EAC specification [R8].2. The presence of the keyId reference in the RestrictedIdentificationInfo MUST be coherent with the ICS (See Annex A)</td></tr><tr><td>Expected results</td><td>1. true2. true</td></tr></table>

# 4.2.5 Test case EAC2_DATA_B_10

<table><tr><td>Test - ID</td><td>EAC2_DATA_B_10</td></tr><tr><td>Purpose</td><td>Test the ASN.1 encoding of the RestrictedIdentificationDomainParameterInfo</td></tr><tr><td>Version</td><td>EAC2_1.03</td></tr><tr><td>Profile</td><td>RI_DP</td></tr><tr><td>Preconditions</td><td>1. Test case EAC2_DATA_B_1 MUST have been performed and exactly one RestrictedIdentificationDomainParameterInfo object MUST exist2. The data object containing SecurityInfos is parsed.</td></tr><tr><td>Test scenario</td><td>1. The RestrictedIdentificationDomainParameterInfo element must follow the ASN.1 syntax definition in the EAC specification [R8].2. The algorithm identifier domainParameter MUST contain as parameters a</td></tr></table>

<!-- page: 408 -->

<table><tr><td></td><td>valid Integer as specified in [R8] if standardized domain parameters are used.If proprietary domain parameters are used the algorithm identifier domainParameter MUST be suitable to the key agreement protocol and its algorithm OID MUST be one of the following:dhpublicnumber (OID: 1.2.840.10046.2.1)id-ecPublicKey (OID: 1.2.840.10045.2.1)The algorithm identifier&#x27;s parameters MUST follow X9.42 (DH) [R11] or ECC specification (ECDH) [R6] and MUST be valid.</td></tr><tr><td>Expected results</td><td>1. true2. true3. true</td></tr></table>

# 4.2.6 Test case EAC2_DATA_B_11

<table><tr><td>Test - ID</td><td>EAC2_DATA_B_11</td></tr><tr><td>Purpose</td><td>Test the coherency between EF.CardSecurity and EF.CardAccess</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Profile</td><td></td></tr><tr><td>Preconditions</td><td>1. EF.CardAccess MUST have been read successfully2. EF.CardSecurity MUST have been read successfully</td></tr><tr><td>Test scenario</td><td>1. Check the SecurityInfo structures stored in EF.CardAccess are duplicated in the EF.CardSecurity</td></tr><tr><td>Expected results</td><td>1. Each SecurityInfo structure stored in the EF.CardAccess is also present in EF.CardSecurity (EF.CardAccess is a subset of EF.CardSecurity)</td></tr></table>

# 4.3 Unit EAC2_EIDDATA_B eID Data Groups

This unit covers all tests about the coding of the elementary files of the eID application. Due to the simplicity of the encoded elements all data groups are tested within one test unit. Not all data groups must be present in all cases of implementation, therefore only the tests fitting the eID Card personalization must be performed.

## 4.3.1 Test case EAC2_EIDDATA_B_1

<table><tr><td>Test - ID</td><td>EAC2_EIDDATA_B_1</td></tr><tr><td>Purpose</td><td>Test the ASN.1 encoding of the eID DG1 elementary file</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, DG1</td></tr><tr><td>Preconditions</td><td>1. DG1 MUST have been read from the eID Card</td></tr><tr><td>Test scenario</td><td>1. The content of the data object MUST be encoded according to the DocumentType syntax definition.</td></tr><tr><td>Expected results</td><td>1. true</td></tr></table>

<!-- page: 409 -->

# 4.3.2 Test case EAC2_EIDDATA_B_2

<table><tr><td>Test - ID</td><td>EAC2_EIDDATA_B_2</td></tr><tr><td>Purpose</td><td>Test the ASN.1 encoding of the eID DG2 elementary file</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, DG2</td></tr><tr><td>Preconditions</td><td>1. DG2 MUST have been read from the eID Card</td></tr><tr><td>Test scenario</td><td>1. The content of the data object MUST be encoded according to the IssuingState syntax definition.</td></tr><tr><td>Expected results</td><td>1. true</td></tr></table>

# 4.3.3 Test case EAC2_EIDDATA_B_3

<table><tr><td>Test - ID</td><td>EAC2_EIDDATA_B_3</td></tr><tr><td>Purpose</td><td>Test the ASN.1 encoding of the eID DG3 elementary file</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, DG3</td></tr><tr><td>Preconditions</td><td>1. DG3 MUST have been read from the eID Card</td></tr><tr><td>Test scenario</td><td>1. The content of the data object MUST be encoded according to the DateOfExpiry syntax definition.</td></tr><tr><td>Expected results</td><td>1. true</td></tr></table>

# 4.3.4 Test case EAC2_EIDDATA_B_4

<table><tr><td>Test - ID</td><td>EAC2_EIDDATA_B_4</td></tr><tr><td>Purpose</td><td>Test the ASN.1 encoding of the eID DG4 elementary file</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, DG4</td></tr><tr><td>Preconditions</td><td>1. DG4 MUST have been read from the eID Card</td></tr><tr><td>Test scenario</td><td>1. The content of the data object MUST be encoded according to the GivenNames syntax definition.</td></tr><tr><td>Expected results</td><td>1. true</td></tr></table>

# 4.3.5 Test case EAC2_EIDDATA_B_5

<table><tr><td>Test - ID</td><td>EAC2_EIDDATA_B_5</td></tr><tr><td>Purpose</td><td>Test the ASN.1 encoding of the eID DG5 elementary file</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, DG5</td></tr><tr><td>Preconditions</td><td>1. DG5 MUST have been read from the eID Card</td></tr><tr><td>Test scenario</td><td>1. The content of the data object MUST be encoded according to the FamilyNames syntax definition.</td></tr><tr><td>Expected results</td><td>1. true</td></tr></table>

<!-- page: 410 -->

# 4.3.6 Test case EAC2_EIDDATA_B_6

<table><tr><td>Test - ID</td><td>EAC2_EIDDATA_B_6</td></tr><tr><td>Purpose</td><td>Test the ASN.1 encoding of the eID DG6 elementary file</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, DG6</td></tr><tr><td>Preconditions</td><td>1. DG6 MUST have been read from the eID Card</td></tr><tr><td>Test scenario</td><td>1. The content of the data object MUST be encoded according to the ArtisticName syntax definition.</td></tr><tr><td>Expected results</td><td>1. true</td></tr></table>

# 4.3.7 Test case EAC2_EIDDATA_B_7

<table><tr><td>Test - ID</td><td>EAC2_EIDDATA_B_7</td></tr><tr><td>Purpose</td><td>Test the ASN.1 encoding of the eID DG7 elementary file</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, DG7</td></tr><tr><td>Preconditions</td><td>1. DG7 MUST have been read from the eID Card</td></tr><tr><td>Test scenario</td><td>1. The content of the data object MUST be encoded according to the AcademicTitle syntax definition.</td></tr><tr><td>Expected results</td><td>1. true</td></tr></table>

# 4.3.8 Test case EAC2_EIDDATA_B_8

<table><tr><td>Test - ID</td><td>EAC2_EIDDATA_B_8</td></tr><tr><td>Purpose</td><td>Test the ASN.1 encoding of the eID DG8 elementary file</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, DG8</td></tr><tr><td>Preconditions</td><td>1. DG8 MUST have been read from the eID Card</td></tr><tr><td>Test scenario</td><td>1. The content of the data object MUST be encoded according to the DateOfBirth syntax definition.</td></tr><tr><td>Expected results</td><td>1. true</td></tr></table>

# 4.3.9 Test case EAC2_EIDDATA_B_9

<table><tr><td>Test - ID</td><td>EAC2_EIDDATA_B_9</td></tr><tr><td>Purpose</td><td>Test the ASN.1 encoding of the eID DG9 elementary file</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, DG9</td></tr><tr><td>Preconditions</td><td>1. DG9 MUST have been read from the eID Card</td></tr><tr><td>Test scenario</td><td>1. The content of the data object MUST be encoded according to the PlaceOfBirth syntax definition.</td></tr><tr><td>Expected results</td><td>1. true</td></tr></table>

<!-- page: 411 -->

# 4.3.10 Test case EAC2_EIDDATA_B_10

<table><tr><td>Test - ID</td><td>EAC2_EIDDATA_B_10</td></tr><tr><td>Purpose</td><td>Test the ASN.1 encoding of the eID DG10 elementary file</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, DG10</td></tr><tr><td>Preconditions</td><td>1. DG10 MUST have been read from the eID Card</td></tr><tr><td>Test scenario</td><td>1. The content of the data object MUST be encoded according to the Nationality syntax definition.</td></tr><tr><td>Expected results</td><td>1. true</td></tr></table>

# 4.3.11 Test case EAC2_EIDDATA_B_11

<table><tr><td>Test - ID</td><td>EAC2_EIDDATA_B_11</td></tr><tr><td>Purpose</td><td>Test the ASN.1 encoding of the eID DG11 elementary file</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, DG11</td></tr><tr><td>Preconditions</td><td>1. DG11 MUST have been read from the eID Card</td></tr><tr><td>Test scenario</td><td>1. The content of the data object MUST be encoded according to the Sex syntax definition.</td></tr><tr><td>Expected results</td><td>1. true</td></tr></table>

# 4.3.12 Test case EAC2_EIDDATA_B_12

<table><tr><td>Test - ID</td><td>EAC2_EIDDATA_B_12</td></tr><tr><td>Purpose</td><td>Test the ASN.1 encoding of the eID DG12 elementary file</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, DG12</td></tr><tr><td>Preconditions</td><td>1. DG12 MUST have been read from the eID Card</td></tr><tr><td>Test scenario</td><td>1. The content of the data object MUST be encoded according to the OptionalDataR syntax definition.</td></tr><tr><td>Expected results</td><td>1. true</td></tr></table>

# 4.3.13 Test case EAC2_EIDDATA_B_13

<table><tr><td>Test - ID</td><td>EAC2_EIDDATA_B_13</td></tr><tr><td>Purpose</td><td>Test the ASN.1 encoding of the eID DG17 elementary file</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, DG17</td></tr><tr><td>Preconditions</td><td>1. DG17 MUST have been read from the eID Card</td></tr><tr><td>Test scenario</td><td>1. The content of the data object MUST be encoded according to the PlaceOfResidence syntax definition.</td></tr><tr><td>Expected results</td><td>1. true</td></tr></table>

<!-- page: 412 -->

# 4.3.14 Test case EAC2_EIDDATA_B_14

<table><tr><td>Test - ID</td><td>EAC2_EIDDATA_B_14</td></tr><tr><td>Purpose</td><td>Test the ASN.1 encoding of the eID DG18 elementary file</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, DG18</td></tr><tr><td>Preconditions</td><td>1. DG18 MUST have been read from the eID Card</td></tr><tr><td>Test scenario</td><td>1. The content of the data object MUST be encoded according to the MunicipalityID syntax definition.</td></tr><tr><td>Expected results</td><td>1. true</td></tr></table>

# 4.3.15 Test case EAC2_EIDDATA_B_15

<table><tr><td>Test - ID</td><td>EAC2_EIDDATA_B_15</td></tr><tr><td>Purpose</td><td>Test the ASN.1 encoding of the eID DG19 elementary file</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, DG19</td></tr><tr><td>Preconditions</td><td>1. DG19 MUST have been read from the eID Card</td></tr><tr><td>Test scenario</td><td>1. The content of the data object MUST be encoded according to the ResidencePermitI syntax definition.</td></tr><tr><td>Expected results</td><td>1. true</td></tr></table>

# 4.3.16 Test case EAC2_EIDDATA_B_16

<table><tr><td>Test - ID</td><td>EAC2_EIDDATA_B_16</td></tr><tr><td>Purpose</td><td>Test the ASN.1 encoding of the eID DG20 elementary file</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, DG20</td></tr><tr><td>Preconditions</td><td>1. DG20 MUST have been read from the eID Card</td></tr><tr><td>Test scenario</td><td>1. The content of the data object MUST be encoded according to the ResidencePermitII syntax definition.</td></tr><tr><td>Expected results</td><td>1. true</td></tr></table>

# 4.3.17 Test case EAC2_EIDDATA_B_17

<table><tr><td>Test - ID</td><td>EAC2_EIDDATA_B_17</td></tr><tr><td>Purpose</td><td>Test the ASN.1 encoding of the eID DG21 elementary file</td></tr><tr><td>Version</td><td>EAC2_1.0</td></tr><tr><td>Profile</td><td>eID, DG21</td></tr><tr><td>Preconditions</td><td>1. DG21 MUST have been read from the eID Card</td></tr><tr><td>Test scenario</td><td>1. The content of the data object MUST be encoded according to the PhoneNumber syntax definition.</td></tr><tr><td>Expected results</td><td>1. true</td></tr></table>

<!-- page: 413 -->

# 4.3.18 Test case EAC2_EIDDATA_B_18

<table><tr><td>Test - ID</td><td>EAC2_EIDDATA_B_18</td></tr><tr><td>Purpose</td><td>Test the ASN.1 encoding of the eID DG22 elementary file</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Profile</td><td>eID, DG22</td></tr><tr><td>Preconditions</td><td>1. DG22 MUST have been read from the eID Card</td></tr><tr><td>Test scenario</td><td>1. The content of the data object MUST be encoded according to the EMailAddress syntax definition.</td></tr><tr><td>Expected results</td><td>1. true</td></tr></table>

# 4.3.19 Test case EAC2_EIDDATA_B_19

<table><tr><td>Test - ID</td><td>EAC2_EIDDATA_B_19</td></tr><tr><td>Purpose</td><td>Test the ASN.1 encoding of the eID DG13 elementary file</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Profile</td><td>eID, DG13</td></tr><tr><td>Preconditions</td><td>1. DG13 MUST have been read from the eID Card</td></tr><tr><td>Test scenario</td><td>1. The content of the data object MUST be encoded according to the BirthName syntax definition.</td></tr><tr><td>Expected results</td><td>1. true</td></tr></table>

# 4.3.20 Test case EAC2_EIDDATA_B_20

<table><tr><td>Test - ID</td><td>EAC2_EIDDATA_B_20</td></tr><tr><td>Purpose</td><td>Test the ASN.1 encoding of the eID DG14 elementary file</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Profile</td><td>eID, DG14</td></tr><tr><td>Preconditions</td><td>1. DG14 MUST have been read from the eID Card</td></tr><tr><td>Test scenario</td><td>1. The content of the data object MUST be encoded according to the WrittenSignature syntax definition.</td></tr><tr><td>Expected results</td><td>1. true</td></tr></table>

# 4.3.21 Test case EAC2_EIDDATA_B_21

<table><tr><td>Test - ID</td><td>EAC2_EIDDATA_B_21</td></tr><tr><td>Purpose</td><td>Test the ASN.1 encoding of the eID DG15 elementary file</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Profile</td><td>eID, DG15</td></tr><tr><td>Preconditions</td><td>1. DG15 MUST have been read from the eID Card</td></tr><tr><td>Test scenario</td><td>1. The content of the data object MUST be encoded according to the Date syntax definition.</td></tr><tr><td>Expected results</td><td>1. true</td></tr></table>

<!-- page: 414 -->

# 4.4 Unit EAC2_DATA_C, EF.ChipSecurity

This unit covers all tests about the coding of the elementary file EF.ChipSecurity containing the signed SecurityInfos supported by the MRTD chip. This file SHALL be restricted to privileged terminals.

4.4.1 Test case EAC2_DATA_C_1

<table><tr><td>Test - ID</td><td>EAC2_DATA_C_1</td></tr><tr><td>Purpose</td><td>Test the ASN.1 encoding of the SecurityInfos in EF.ChipSecurity</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Profile</td><td>CS</td></tr><tr><td>Preconditions</td><td>1. EF.ChipSecurity MUST have been read from the eID Card</td></tr><tr><td>Test scenario</td><td>1. The content of the SecurityInfos object MUST be encoded according to the SecurityInfos syntax definition.2. EF. ChipSecurity MUST be implemented as SignedData according to the EAC specification [R8].3. The signature MUST be verified.4. At least one PACEInfo object MUST exist5. For each supported set of proprietary PACE domain parameters a PACEDomainParameterInfo object MUST exist6. At least one ChipAuthenticationInfo object MUST exist7. At least one ChipAuthenticationDomainParameterInfo MUST exist8. At least one ChipAuthenticationPublicKeyInfo MUST exist9. At least one TerminalAuthenticationInfo MUST exist10. Exactly one CardInfoLocator MUST exist11. Exactly one PrivilegedTerminalInfo MUST exist</td></tr><tr><td>Expected results</td><td>1. true2. true3. true4. true5. true6. true7. true8. true9. true10. true11. true</td></tr></table>

## 4.4.2 Test cases EAC2_DATA_C_2 to EAC2_DATA_C_10

Test cases EAC2_DATA_C_2 to EAC2_DATA_C_7 are equally performed on SecurityInfo objects from

<!-- page: 415 -->

EF.ChipSecurity like test cases EAC2_DATA_A_2 to EAC2_DATA_A_7 were performed on SecurityInfo objects in EF.CardAccess before. References to EAC2_DATA_A_1 are replaced by references to EAC2_DATA_C_1.

Test case EAC2_DATA_C_8 to EAC2_DATA_C10 are equally performed on SecurityInfo objects from EF.ChipSecurity like test cases EAC2_DATA_B_8 to EAC2_DATA_B10 were performed on SecurityInfo objects in EF.CardSecurity before. References to EAC2_DATA_B_1 are replaced by references to EAC2_DATA_C_1.

The profile CSTA is only relevant for test suite EAC2_DATA_A but not for test suite EAC2_DATA_C. Also the conditions of test cases EAC2_DATA_A_4 and EAC2_DATA_A_5 are only relevant for test suite EAC2_DATA_A but not for test suite EAC2_DATA_C.

## 4.4.3 Test case EAC2_DATA_C_11

<table><tr><td>Test - ID</td><td>EAC2_DATA_C_11</td></tr><tr><td>Purpose</td><td>Test the ASN.1 encoding of the PrivilegedTerminalInfo</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Profile</td><td>CS</td></tr><tr><td>Preconditions</td><td>1. Test case EAC2_DATA_C_1 MUST have been performed and exactly one PrivilegedTerminalInfo object MUST exist2. The data object containing SecurityInfos is parsed.</td></tr><tr><td>Test scenario</td><td>1. The eIDSecurityInfo element must follow the ASN.1 syntax definition in the EAC specification [R8].2. For each ChipAuthenticationInfo encapsulated in PrivilegedTerminalInfo, the corresponding ChipAuthenticationPublicKeyInfo MUST also be included in PrivilegedTerminalInfo.3. The presence of the keyId reference in the PrivilegedTerminalInfo MUST be coherent with the ICS (See Annex A)</td></tr><tr><td>Expected results</td><td>1. true2. true3. true</td></tr></table>

## 4.4.4 Test case EAC2_DATA_C_12

<table><tr><td>Test - ID</td><td>EAC2_DATA_C_11</td></tr><tr><td>Purpose</td><td>Test the ASN.1 encoding of the eIDSecurityInfo</td></tr><tr><td>Version</td><td>EAC2_1.1</td></tr><tr><td>Profile</td><td>CS</td></tr><tr><td>Preconditions</td><td>1. Test case EAC2_DATA_C_1 MUST have been performed and exactly one eIDSecurityInfo object MUST exist2. The data object containing SecurityInfos is parsed.</td></tr><tr><td>Test scenario</td><td>1. The eIDSecurityInfo element must follow the ASN.1 syntax definition in the EAC specification [R8].</td></tr><tr><td>Expected results</td><td>1. true</td></tr></table>

<!-- page: 416 -->

# Annex A Implementation conformance statement

In order to set up the tests properly, an applicant SHALL provide the information specified in this annex. Some tests defined in this document are depending on the supported functionality of the eID Card. The test results will only cover the function declared in this statement.

## A.1 Supported profiles

Tests that require functions not supported by the provided eID Card will be skipped during the tests. Please specify the profiles supported by the provided sample. For details on the profiles, please refer to section 2.2.

<table><tr><td>Application Profile</td><td>Applicant declaration (YES or NO)</td></tr><tr><td>ePassport</td><td></td></tr><tr><td>eID</td><td></td></tr><tr><td>eSign</td><td></td></tr></table>

<table><tr><td>Protocol Profile</td><td>Applicant declaration (YES or NO)</td></tr><tr><td>Migration of the cryptographic system</td><td></td></tr><tr><td>Certificate date validation</td><td></td></tr><tr><td>Restricted Identification Domain Parameters</td><td></td></tr><tr><td>Auxiliary Data Verification</td><td></td></tr><tr><td>Change PIN after PACE using PUK allowed</td><td></td></tr><tr><td>Change PIN for authentication terminals with “PIN Management” access rights allowed</td><td></td></tr><tr><td>Change CAN for authentication terminals with “PIN Management” access rights allowed</td><td></td></tr><tr><td>BAC</td><td></td></tr><tr><td>PACE</td><td></td></tr><tr><td>TA1</td><td></td></tr><tr><td>TA2</td><td></td></tr><tr><td>CA1</td><td></td></tr><tr><td>CA2</td><td></td></tr><tr><td>CA3</td><td></td></tr><tr><td>CA3 ReUse</td><td></td></tr><tr><td>Chip Security</td><td></td></tr><tr><td>Envelope mechanism (ENV)</td><td></td></tr><tr><td>Compare (CMP)</td><td></td></tr><tr><td>AUTH_EXT</td><td></td></tr><tr><td>CSTA</td><td></td></tr><tr><td>PSAInfo</td><td></td></tr><tr><td>CardInfo</td><td></td></tr><tr><td>PrivTerInfo</td><td></td></tr></table>

<!-- page: 417 -->

<table><tr><td>Algorithm Profile</td><td>Applicant declaration (YES or NO)</td></tr><tr><td>For Terminal Authentication based on ECDSA algorithm, include domain parameter in link certificate (LINK_CERT_7, LINK_CERT_8, LINK_CERT_9)</td><td></td></tr></table>

<table><tr><td>DG</td><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td><td>6</td><td>7</td><td>8</td><td>9</td><td>10</td><td>11</td><td>12</td><td>13</td><td>14</td><td>15</td><td>16</td><td>17</td><td>18</td><td>19</td><td>20</td><td>21</td><td>22</td></tr><tr><td>ePassport</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>1</td><td></td><td></td><td></td><td></td></tr><tr><td>eID</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>2</td><td></td><td></td><td></td><td></td><td></td></tr></table>

# A.2 Supported cryptographic algorithm

The applicant of the passport under test SHALL declare the cryptosystem (signature algorithm and hash algorithm) used to perform the Terminal Authentication.

<table><tr><td>Signature algorithm</td><td>Key size (incl. curve name for ECDSA)</td><td>Hash algorithm</td></tr><tr><td></td><td></td><td></td></tr></table>

# A.3 Cryptosystem migration policy

If the eID Card under test supports the migration to another cryptosystem, the applicant SHALL provide the list of supported target(s) cryptosystem(s) (signature algorithm and hash algorithm).

Note: For each target algorithm specified in this table, the test unit EAC2_ISO7816_N has to be performed.

Afterward, the complete test set has to be repeated for each new algorithm.

<table><tr><td>Signature algorithm</td><td>Key size (incl. curve name for ECDSA)</td><td>Hash algorithm</td></tr><tr><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td></tr></table>

# A.4 EF.CardSecurity information

The applicant SHALL declare all supported protocol suites. The EF.CardSecurity file SHALL contain all necessary SecurityInfo objects. Algorithm profiles like DH/ECDH are directly derived from this table.

<table><tr><td>Protocol Suite</td><td>Applicant declaration (YES or NO)</td></tr></table>

<!-- page: 418 -->

<table><tr><td>id-PACE-DH-GM-3DES-CBC-CBC</td><td></td></tr><tr><td>id-PACE-DH-GM-AES-CBC-CMAC-128</td><td></td></tr><tr><td>id-PACE-DH-GM-AES-CBC-CMAC-192</td><td></td></tr><tr><td>id-PACE-DH-GM-AES-CBC-CMAC-256</td><td></td></tr><tr><td>id-PACE-ECDH-GM-3DES-CBC-CBC</td><td></td></tr><tr><td>id-PACE-ECDH-GM-AES-CBC-CMAC-128</td><td></td></tr><tr><td>id-PACE-ECDH-GM-AES-CBC-CMAC-192</td><td></td></tr><tr><td>id-PACE-ECDH-GM-AES-CBC-CMAC-256</td><td></td></tr><tr><td>id-PACE-DH-IM-3DES-CBC-CBC</td><td></td></tr><tr><td>id-PACE-DH-IM-AES-CBC-CMAC-128</td><td></td></tr><tr><td>id-PACE-DH-IM-AES-CBC-CMAC-192</td><td></td></tr><tr><td>id-PACE-DH-IM-AES-CBC-CMAC-256</td><td></td></tr><tr><td>id-PACE-ECDH-IM-3DES-CBC-CBC</td><td></td></tr><tr><td>id-PACE-ECDH-IM-AES-CBC-CMAC-128</td><td></td></tr><tr><td>id-PACE-ECDH-IM-AES-CBC-CMAC-192</td><td></td></tr><tr><td>id-PACE-ECDH-IM-AES-CBC-CMAC-256</td><td></td></tr><tr><td>id-PACE-ECDH-CAM-AES-CBC-CMAC-128</td><td></td></tr><tr><td>id-PACE-ECDH-CAM-AES-CBC-CMAC-192</td><td></td></tr><tr><td>id-PACE-ECDH-CAM-AES-CBC-CMAC-256</td><td></td></tr><tr><td>id-CA-DH-3DES-CBC-CBC</td><td></td></tr><tr><td>id-CA-DH-AES-CBC-CMAC-128</td><td></td></tr><tr><td>id-CA-DH-AES-CBC-CMAC-192</td><td></td></tr><tr><td>id-CA-DH-AES-CBC-CMAC-256</td><td></td></tr><tr><td>id-CA-ECDH-3DES-CBC-CBC</td><td></td></tr><tr><td>id-CA-ECDH-AES-CBC-CMAC-128</td><td></td></tr><tr><td>id-CA-ECDH-AES-CBC-CMAC-192</td><td></td></tr><tr><td>id-CA-ECDH-AES-CBC-CMAC-256</td><td></td></tr><tr><td>id-RI-DH-SHA-1</td><td></td></tr><tr><td>id-RI-DH-SHA-224</td><td></td></tr><tr><td>id-RI-DH-SHA-256</td><td></td></tr><tr><td>id-RI-ECDH-SHA-1</td><td></td></tr><tr><td>id-RI-ECDH-SHA-224</td><td></td></tr><tr><td>id-RI-ECDH-SHA-256</td><td></td></tr></table>

If the eID Card under test supports Restricted Identification, the applicant SHALL provide all available private keys. There SHALL be at least one key with “authorized only” attribute set to YES and vice versa.

Note: For each key specified in this table, the test unit EAC2_ISO7816_R has to be performed.

<!-- page: 419 -->

<table><tr><td>Restricted Identification (public key)</td><td>Key ID</td><td>authorized only (YES or NO)</td></tr><tr><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td></tr></table>

# A.5 Additional Information

<table><tr><td>PIN</td><td></td></tr><tr><td>Minimum PIN length</td><td></td></tr><tr><td>PUK</td><td></td></tr><tr><td>Default Retry Counter</td><td></td></tr><tr><td>Valid Municipality ID</td><td></td></tr><tr><td>Valid Age</td><td></td></tr><tr><td>Invalid password reference for MSE:SetAT command at the beginning of PACE protocol (see Test case EAC2_ISO7816_H_23)</td><td></td></tr><tr><td>Invalid private key reference for MSE:SetAT command at the beginning of CA protocol (see Test case EAC2_ISO7816_I_14)</td><td></td></tr><tr><td>Command to send to the eID card to verify the chip&#x27;s ability to still require Secured APDU.If not provided, use &#x27;00 B0 81 00 00&#x27;.</td><td></td></tr></table>

# A.6 PSA Information

The applicant has to provide following information about ps1-authInfo and ps2-authInfo in the PSAInfo supported by the eID card.

Supported ps1-authInfo and ps2-authInfo:

<table><tr><td>Data structure</td><td>Protocol</td><td>KeyId</td><td>ps1-authInfo value</td><td>ps2-authInfo value</td></tr><tr><td></td><td></td><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td><td></td><td></td></tr></table>

PSA cipher suites:

<table><tr><td>Protocol Suite</td><td>Applicant declaration (YES or NO)</td></tr><tr><td>id-PSA-ECDH-ECSchnorr-SHA-256</td><td></td></tr><tr><td>id-PSA-ECDH-ECSchnorr-SHA-384</td><td></td></tr><tr><td>id-PSA-ECDH-ECSchnorr-SHA-512</td><td></td></tr></table>
