---
source: "tr/Amendment_to_BSI_TR-03105_Part_3.3.pdf"
doc: "Amendment_to_BSI_TR-03105_Part_3.3"
pages: 22
sha256: "8c63e981abf7d54e7e4481bd3a65edcdd3eb79bdb4d1273c8ac41e7885ed7a14"
converter: "baidu/Unlimited-OCR-2 (transformers 4.57.1, revision 5632329a32e1)"
figures: 0
converted: 2026-12-06
---

## Inhaltsverzeichnis

- [Content](#content)
- [Amendment to BSI TR-03105 Part 3.3....1](#amendment-to-bsi-tr-03105-part-3-3-1)
- [1 Introduction......4](#1-introduction-4)
- [2 Profiles....5](#2-profiles-5)
- [3 Certificates....6](#3-certificates-6)
- [4 Test cases....13](#4-test-cases-13)
- [2.1 Protocol profiles](#2-1-protocol-profiles)
- [3.1 Certificate Set 17](#3-1-certificate-set-17)
- [3.2.1 DV_CERT_21](#3-2-1-dv-cert-21)
- [3.3.1 DV_CERT_22](#3-3-1-dv-cert-22)
- [3.4.1 LINK_CERT_23a](#3-4-1-link-cert-23a)
- [4.1 Unit EAC2_ISO7816_I Chip Authentication](#4-1-unit-eac2-iso7816-i-chip-authentication)
- [4.2.1 Test case EAC2_ISO7816_K_13](#4-2-1-test-case-eac2-iso7816-k-13)
- [4.3.1 Test case EAC2_ISO7816_L_29](#4-3-1-test-case-eac2-iso7816-l-29)
- [4.3.2 Test case EAC2_ISO7816_L_30](#4-3-2-test-case-eac2-iso7816-l-30)
- [4.3.3 Test case EAC2_ISO7816_L_31](#4-3-3-test-case-eac2-iso7816-l-31)
- [4.3.4 Test case EAC2_ISO7816_L_32](#4-3-4-test-case-eac2-iso7816-l-32)
- [4.3.5 Test case EAC2_ISO7816_L_33](#4-3-5-test-case-eac2-iso7816-l-33)
- [4.3.6 Test case EAC2_ISO7816_L_34](#4-3-6-test-case-eac2-iso7816-l-34)
- [4.3.7 Test case EAC2_ISO7816_L_37](#4-3-7-test-case-eac2-iso7816-l-37)
- [4.4.1 Test case EAC2_EIDDATA_B_18](#4-4-1-test-case-eac2-eiddata-b-18)
- [4.5.1 Test case EAC2_DATA_C_1](#4-5-1-test-case-eac2-data-c-1)

<!-- page: 0 -->

# Amendment to BSI TR-03105 Part 3.3

Version: Release 3

Status: final

Date: 04.06.2012

<!-- page: 1 -->

Bundesamt für Sicherheit in der Informationstechnik

Postfach 20 03 63

53133 Bonn

Internet: https://www.bsi.bund.de

© Bundesamt für Sicherheit in der Informationstechnik 2012

<!-- page: 2 -->

## Content

## Amendment to BSI TR-03105 Part 3.3....1

## 1 Introduction......4

## 2 Profiles....5

2.1 Protocol profiles....5

## 3 Certificates....6

3.1 Certificate Set 17....6

3.1.1 DV CERT 17....6

3.1.2 AT CERT 17h....7

3.2 Certificate Set 21....8

3.2.1 DV CERT 21....8

3.3 Certificate Set 22....9

3.3.1 DV CERT 22....9

3.4 Certificate Set 23....10

3.4.1 LINK CERT 23a....10

3.4.2 LINK CERT 23b....11

## 4 Test cases....13

4.1 Unit EAC2_ISO7816_I Chip Authentication....13

4.1.1 Test case EAC2_ISO7816_I_17....13

4.2 Unit EAC2_ISO7816_K Terminal Authentication....14

4.2.1 Test case EAC2_ISO7816_K_13....14

4.2.2 Test case EAC2_ISO7816_K_14....15

4.2.3 Test case EAC2_ISO7816_K_15....16

4.3 Unit EAC2_ISO7816_L Effective Access Conditions....18

4.3.1 Test case EAC2_ISO7816_L_29....18

4.3.2 Test case EAC2_ISO7816_L_30....18

4.3.3 Test case EAC2_ISO7816_L_31....18

4.3.4 Test case EAC2_ISO7816_L_32....18

4.3.5 Test case EAC2_ISO7816_L_33....18

4.3.6 Test case EAC2_ISO7816_L_34....18

4.3.7 Test case EAC2_ISO7816_L_37....18

4.4 Unit EAC2_EIDDATA_B eID Data Groups....20

4.4.1 Test case EAC2_EIDDATA_B_18....20

4.5 Unit EAC2_DATA_C EF.ChipSecurity....20

4.5.1 Test case EAC2_DATA_C_1....20

4.5.2 Test cases EAC2_DATA_C_2 to EAC2_DATA_C_7....21

4.5.3 Test case EAC2_DATA_C_8....21

4.5.4 Test case EAC2_DATA_C_9....22

<!-- page: 3 -->

# 1 Introduction

This amendment defines changes of test cases and certificate descriptions of BSI TR-03105 Part 3.3 Version 1.03. The amendment does add or replace the herein described test case and certificates. The purpose of this amendment is to collect corrections and clarifications of the TR-03105 Part 3.3 to provide a systematic and formal document in addition. The changes defined in this document will be taken as comments and eventually be adopted to a new version of the TR-03105 Part 3.3.

<!-- page: 4 -->

# 2 Profiles

## 2.1 Protocol profiles

Add the following profile to the protocol profile table (chapter 2.2.2 in TR-03105 Part 3.3):

<table><tr><td>Profile-ID</td><td>Profile</td><td>Remark</td></tr><tr><td>CS</td><td>Chip Security</td><td>A MRTD which which stores a ChipSecurity file containing PrivilegedTerminalInfo with chip-individual keys and eIDSecurityInfo.</td></tr></table>

Annex A shall be extended in order to declare the support of this new profile.

<!-- page: 5 -->

# 3 Certificates

All certificates described in this chapter replace the certificates with the same ID in the BSI TR-03105 Part 3.3.

## 3.1 Certificate Set 17

3.1.1 DV_CERT_17

<table><tr><td>ID</td><td>DV_CERT_17</td></tr><tr><td>Purpose</td><td>This certificate is a regular DV certificate, which validity period starts at the effective date of the CVCA and expires after one month. The certificate permits access to all eID special functions. It also permits read access to DG1 for testing access permissions.</td></tr><tr><td>Version</td><td>Am 3</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_L_17, Test case EAC2_ISO7816_L_18, Test case EAC2_ISO7816_L_19, Test case EAC2_ISO7816_L_20, Test case EAC2_ISO7816_L_21, Test case EAC2_ISO7816_L_22, Test case EAC2_ISO7816_L_23, Test case EAC2_ISO7816_L_24, Test case EAC2_ISO7816_L_25, Test case EAC2_ISO7816_L_26, Test case EAC2_ISO7816_L_27, Test case EAC2_ISO7816_L_28, Test case EAC2_ISO7816_M_6, Test case EAC2_ISO7816_O_9, Test case EAC2_ISO7816_O_10, Test case EAC2_ISO7816_O_11, Test case EAC2_ISO7816_O_12, Test case EAC2_ISO7816_P_15, Test case EAC2_ISO7816_P_16, Test case EAC2_ISO7816_P_17, Test case EAC2_ISO7816_P_18, Test case EAC2_ISO7816_Q_1, Test case EAC2_ISO7816_Q_2, Test case EAC2_ISO7816_Q_3, Test case EAC2_ISO7816_Q_4, Test case EAC2_ISO7816_Q_6, Test case EAC2_ISO7816_Q_7, Test case EAC2_ISO7816_Q_8, Test case EAC2_ISO7816_Q_10, Test case EAC2_ISO7816_Q_11, Test case EAC2_ISO7816_Q_12, Test case EAC2_ISO7816_Q_13, Test case EAC2_ISO7816_Q_15, Test case EAC2_ISO7816_R_1, Test case EAC2_ISO7816_R_3, Test case EAC2_ISO7816_R_5, Test case EAC2_ISO7816_R_6</td></tr><tr><td>Content definition</td><td><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 02 53 05 8000 00 01 FF5F 25 06 gg5F 24 06 hh5F 37 ii</code></pre> jjjaa is the encoded combined length of certificate body and signature objectsbb is the encoded length the certificate body objectcc is the encoded length of the Certificate Authority Reference</td></tr></table>

<!-- page: 6 -->

<table><tr><td></td><td colspan="2">dd is the placeholder for the Certificate Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certificate Authority Reference</td><td>As defined by the initial AT CVCA reference</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE017</td></tr><tr><td>Certificate Holder Authorization</td><td>Official domestic DV, read DG1, eID-Specials (all)</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV_KEY_17</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA_KEY_17</td></tr></table>

# 3.1.2 AT_CERT_17h

This certificate was added in release 3 of this amendment.

<table><tr><td>ID</td><td>AT_CERT_17h</td></tr><tr><td>Purpose</td><td>This certificate is a regular terminal certificate, which is issued by the DV_CERT_17. It encodes access rights for the eID special function “CAN allowed” and “Privileged Terminal”.</td></tr><tr><td>Version</td><td>Am_3</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_L_37</td></tr><tr><td>Content definition</td><td>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 02 53 05 00 00 00 00 185F 25 06 gg5F 24 06 hh5F 37 ii jj</td></tr><tr><td></td><td>aa is the encoded combined length of certificate body and signature objectsbb is the encoded length the certificate body objectcc is the encoded length of the Certificate Authority Referencedd is the placeholder for the Certificate Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Reference</td></tr></table>

<!-- page: 7 -->

<table><tr><td></td><td colspan="2">yy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certificate Authority Reference</td><td>DETESTDVDE017</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTATDE017</td></tr><tr><td>Certificate Holder Authorization</td><td>Terminal, CAN allowed, Privileged Terminal</td></tr><tr><td>Certificate effective date</td><td>\( CVCA_{eff} \)</td></tr><tr><td>Certificate expiration date</td><td>\( CVCA_{eff} + 1 \) month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair AT_KEY_17</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair DV_KEY_17</td></tr></table>

# 3.2 Certificate Set 21

## 3.2.1 DV_CERT_21

<table><tr><td>ID</td><td>DV_CERT_21</td></tr><tr><td>Purpose</td><td>This certificate is a regular DV certificate, which validity period starts at the effective date of the CVCA and expires after one month. The certificate permits write access to all elementary files</td></tr><tr><td>Version</td><td>Am_1</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_L_15 Template, Test case EAC2_ISO7816_O_7 Template</td></tr><tr><td>Content definition</td><td>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 02 53 05 BE1F FF FF 105F 25 06 gg5F 24 06 hh5F 37 ii jj</td></tr><tr><td></td><td>aa is the encoded combined length of certificate body and signature objectsbb is the encoded length the certificate body objectcc is the encoded length of the Certificate Authority Referencedd is the placeholder for the Certificate Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referenceyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,</td></tr></table>

<!-- page: 8 -->

<table><tr><td></td><td colspan="2">jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="7">Parameter</td><td>Certificate Authority Reference</td><td>As defined by the initial AT CVCA reference</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE021</td></tr><tr><td>Certificate Holder Authorization</td><td>Official domestic DV, write access (all), CAN allowed</td></tr><tr><td>Certificate effective date</td><td>\( CVCA_{eff} \)</td></tr><tr><td>Certificate expiration date</td><td>\( CVCA_{eff} + 1 month \)</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV_KEY 21</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA_KEY_17</td></tr></table>

# 3.3 Certificate Set 22

## 3.3.1 DV_CERT_22

<table><tr><td>ID</td><td>DV_CERT_22</td></tr><tr><td>Purpose</td><td>This certificate is a regular DV certificate, which validity period starts at the effective date of the CVCA and expires after one month. The certificate permits write access to all elementary files</td></tr><tr><td>Version</td><td>Am_1</td></tr><tr><td>Referred by</td><td>Test case EAC2_ISO7816_L_16 Template, Test case EAC2_ISO7816_O_8 Template</td></tr><tr><td>Content definition</td><td>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 02 53 05 7E1F FF FF 105F 25 06 gg5F 24 06 hh5F 37 ii jj</td></tr><tr><td></td><td>aa is the encoded combined length of certificate body and signature objectsbb is the encoded length the certificate body objectcc is the encoded length of the Certificate Authority Referencedd is the placeholder for the Certificate Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencseyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatelhh is the placeholder for the BCD encoded expiration date of the certificatiii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr></table>

<!-- page: 9 -->

<table><tr><td rowspan="7">Parameter</td><td>Certificate Authority Reference</td><td>As defined by the initial AT CVCA reference</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTDVDE022</td></tr><tr><td>Certificate Holder Authorization</td><td>Commercial DV, write access (all), CAN allowed</td></tr><tr><td>Certificate effective date</td><td>CVCAeff</td></tr><tr><td>Certificate expiration date</td><td>CVCAeff+ 1 month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair DV_KEY_22</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair CVCA_KEY_17</td></tr></table>

# 3.4 Certificate Set 23

## 3.4.1 LINK_CERT_23a

<table><tr><td>ID</td><td colspan="2">LINK_CERT_23a</td></tr><tr><td>Purpose</td><td colspan="2">This certificate is a link certificate, which validity period starts one day before the original CVCA certificate expires.</td></tr><tr><td>Version</td><td colspan="2">Am_3</td></tr><tr><td>Referred by</td><td colspan="2">Test case EAC2_ISO7816_M_7</td></tr><tr><td>Content definition</td><td colspan="2"><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 02 53 05 FE1F FF FF FF5F 25 06 gg5F 24 06 hh5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length the certificate body objectcc is the encoded length of the Certificate Authority Referencedd is the placeholder for the Certificate Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referenceny is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td>Parameter</td><td>Certificate AuthorityReference</td><td>As defined by the initial AT CVCA reference</td></tr></table>

<!-- page: 10 -->

<table><tr><td rowspan="6"></td><td>Certificate Holder Reference</td><td>DETESTLINKDE23A</td></tr><tr><td>Certificate Holder Authorization</td><td>CVCA, Unrestricted rights</td></tr><tr><td>Certificate effective date</td><td>\( CVCA_{exp} - 1 \text{ day} \)</td></tr><tr><td>Certificate expiration date</td><td>\( CVCA_{exp} + 3 \text{ month} \)</td></tr><tr><td>Public Key reference</td><td>Public key of key pair AT_CVCA_KEY_23a</td></tr><tr><td>Signing Key reference</td><td>Signed with the private key of key pair AT_CVCA_KEY_17</td></tr></table>

# 3.4.2 LINK_CERT_23b

<table><tr><td>ID</td><td colspan="2">LINK_CERT_23b</td></tr><tr><td>Purpose</td><td colspan="2">This certificate is a link certificate, which validity period starts one month before the previous CVCA certificate expires.</td></tr><tr><td>Version</td><td colspan="2">Am 3</td></tr><tr><td>Referred by</td><td colspan="2">Test case EAC2_ISO7816_M_7</td></tr><tr><td>Content definition</td><td colspan="2"><pre><code>7F 21 aa7F 4E bb5F 29 01 0042 cc dd7F 49 ee ff5F 20 xx yy7F 4C 0E 06 09 04 00 7F 00 07 03 01 02 02 53 05 FE1F FF FF5F 25 06 gg5F 24 06 hh5F 37 ii jjaa</code></pre> is the encoded combined length of certificate body and signature objectsbb is the encoded length the certificate body objectcc is the encoded length of the Certificate Authority Referencedd is the placeholder for the Certificate Authority Reference (cc bytes)ee is the encoded length of the certificate&#x27;s public key,ff is the placeholder for the certificate&#x27;s public key bytes (ee bytes),xx is the encoded length of the Certificate Holder Referencyy is the placeholder for the Certificate Holder Reference (xx bytes)gg is the placeholder for the BCD encoded effective date of the certificatehh is the placeholder for the BCD encoded expiration date of the certificateii is the encoded length of the certificates signature object,jj is the placeholder for the certificates signature (ii bytes)</td></tr><tr><td rowspan="6">Parameter</td><td>Certificate Authority Reference</td><td>DETESTLINKDE23A</td></tr><tr><td>Certificate Holder Reference</td><td>DETESTLINKDE23B</td></tr><tr><td>Certificate Holder Authorization</td><td>CVCA, Unrestricted rights</td></tr><tr><td>Certificate effective date</td><td>\( CVCA_{exp} + 2 \) month</td></tr><tr><td>Certificate expiration date</td><td>\( CVCA_{exp} + 5 \) month</td></tr><tr><td>Public Key reference</td><td>Public key of key pair AT CVCA KEY 23b</td></tr></table>

<!-- page: 11 -->

<table><tr><td></td><td>Signing Key reference</td><td>Signed with the private key of key pair AT_CVCA_KEY_23a</td></tr></table>

<!-- page: 12 -->

# 4 Test cases

All test cases described in this chapter replace the test cases with the same Test-ID in the BSI TR-03105 Part 3.3. Test cases with new Test-ID have to be performed in addition.

## 4.1 Unit EAC2_ISO7816_I Chip Authentication

### 4.1.1 Test case EAC2_ISO7816_I_17

This test case was added in release 3 of this amendment.

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_I_17</td></tr><tr><td>Purpose</td><td>MSE:Set AT / General Authenticate commands with correct ephemeral public key using ChipAuthenticationPublicKeyInfo encapsulate in PrivilegedTerminalInfo</td></tr><tr><td>Version</td><td>Am_3</td></tr><tr><td>Profile</td><td>PACE, TA2, CA2, CS</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. The Terminal Authentication MUST have been performed (DV_CERT_1, IS_CERT_1)3. The ChipAuthenticationPublicKeyInfo encapsulated in PrivilegedTerminalInfo stored in ChipSecurity file MUST have been read to be able to generate an ephemeral key pair.4. All commands are encoded as legally structured Secure Messaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE:Set AT APDU to the eID Card.&#x27;0C 22 41 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects80 &lt;L80&gt; &lt;cryptographic mechanism reference&gt;84 &lt;L84&gt; &lt;private key reference&gt;• The private key reference MUST be included in the APDU if and only if it is specified in the ChipAuthenticationPublicKeyInfo structure encapsulated in the PriviledTerminalInfo stored in EF.ChipSecurity file.2. Send the given General Authenticate APDU to the eID Card.&#x27;0C 86 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 97&lt;L97&gt; &lt;Ne&gt; 8E 08 &lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7C &lt;L7C&gt; 80 &lt;L80&gt; &lt;ephemeral public key&gt;3. Verify the returned authentication token TPICC4. To verify the chips ability to continue the Secure Messaging with the new session keys, an arbitrary SM APDU is send to the chip.&#x27;OC B0 (80 || | &lt;sfi.EF.CardAccess&gt;) 00 0D 97 0101 8E 08 &lt;checksum&gt; 00&#x27;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; in a valid Secure Messaging response. The returned data MUST be encoded with the OLD session keys.</td></tr></table>

<!-- page: 13 -->

<table><tr><td></td><td>2. 7C &lt;L7C&gt; &#x27;81 &lt;L81&gt; &lt;Nonce&gt; 82 &lt;L82&gt; &lt;Authentication Token&gt; 9000&#x27; in a valid Secure Messaging response. The returned data MUST be encoded with the OLD session keys.3. True4. &#x27;90 00&#x27; and a valid Secure Messaging response. The returned data MUST be encoded with the NEW session keys.</td></tr></table>

# 4.2 Unit EAC2_ISO7816_K Terminal Authentication

## 4.2.1 Test case EAC2_ISO7816_K_13

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_K_13</td></tr><tr><td>Purpose</td><td>This test case checks if the eID card does not accept more than one execution of Terminal Authentication within the same session, same certificate set.</td></tr><tr><td>Version</td><td>Am_2</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. The Terminal Authentication mechanism MUST have been performed (DV_CERT_15, IS_CERT_15a).3. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;certificate authority reference&gt;• The Certificate Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 15” chapter as DV_CERT_15.&#x27;OC 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;3. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;certificate authority reference&gt;• The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.4. Send the appropriate IS-Certificate as specified in the “Certificate Set 15” chapter as IS_CERT_15.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;</td></tr></table>

<!-- page: 14 -->

<table><tr><td></td><td>5. Send the given MSE: Set AT APDU to the eID Card.`0C 22 81 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;* &lt;Cryptogram&gt; contains the following encrypted data objects80 &lt;L80&gt; &lt;Cryptographic Mechanism Reference&gt;83 &lt;L83&gt; &lt;Certificate Holder Reference &gt;91 &lt;L91&gt; &lt;Compressed Ephemeral Public Key&gt;The Certificate Holder Reference stored inside the IS-Certificate sent in step 4 has to be used.Send the given Get Challenge APDU to the eID Card.&#x27;0C 84 00 00 0D 97 01 08 8E 08 &lt;Checksum&gt; 00&#x27;Send the given external authenticate command to the eID Card.&#x27;0C 82 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the encrypted terminal generated signature</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid SM response2. &#x27;90 00&#x27; within a valid SM response3. &#x27;90 00&#x27; within a valid SM response4. &#x27;90 00&#x27; within a valid SM response5. &#x27;90 00&#x27; or Checking error within a valid SM response. If this step returns Checking error the following steps don&#x27;t need to be performed.6. &#x27;&lt;Eight bytes of random data&gt; 90 00&#x27; within an SM response7. Checking error within a valid SM response</td></tr></table>

# 4.2.2 Test case EAC2_ISO7816_K_14

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_K_14</td></tr><tr><td>Purpose</td><td>This test case checks if the eID card does not accept more than one execution of Terminal Authentication within the same session, different certificate sets.</td></tr><tr><td>Version</td><td>Am_2</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.2. The Terminal Authentication mechanism MUST have been performed (DV_CERT_1, IS_CERT_1).3. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;certificate authority reference&gt;• The Certificate Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 15” chapter as DV_CERT_15.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects</td></tr></table>

<!-- page: 15 -->

<table><tr><td></td><td>7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;3. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;certificate authority reference&gt;• The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.4. Send the appropriate IS-Certificate as specified in the “Certificate Set 15” chapter as IS_CERT_15b.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;5. Send the given MSE: Set AT APDU to the eID Card.&#x27;0C 22 81 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects80 &lt;L80&gt; &lt;Cryptographic Mechanism Reference&gt;83 &lt;L83&gt; &lt;Certificate Holder Reference &gt;91 &lt;L91&gt; &lt;Compressed Ephemeral Public Key&gt;• The Certificate Holder Reference stored inside the IS-Certificate sent in step 4 has to be used.6. Send the given Get Challenge APDU to the eID Card.&#x27;0C 84 00 00 0D 97 01 08 8E 08 &lt;Checksum&gt; 00&#x27;7. Send the given external authenticate command to the eID Card.&#x27;0C 82 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the encrypted terminal generated signature</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid SM response2. &#x27;90 00&#x27; within a valid SM response3. &#x27;90 00&#x27; within a valid SM response4. &#x27;90 00&#x27; within a valid SM response5. &#x27;90 00&#x27; or Checking error within a valid SM response. If this step returns Checking error the following steps don&#x27;t need to be performed.6. &#x27;&lt;Eight bytes of random data&gt; 90 00&#x27; within an SM response7. Checking error within a valid SM response</td></tr></table>

# 4.2.3 Test case EAC2_ISO7816_K_15

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_K_15</td></tr><tr><td>Purpose</td><td>This test case checks if the eID card does not accept more than one execution of Terminal Authentication within the same session, different auxiliary data.</td></tr><tr><td>Version</td><td>Am 2</td></tr><tr><td>Profile</td><td>PACE, TA2</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed.</td></tr></table>

<!-- page: 16 -->

<table><tr><td></td><td>2. The Terminal Authentication mechanism MUST have been performed (DV_CERT_15, IS_CERT_15b).3. Auxiliary data with valid Date of Birth data object MUST have been sent by authorized terminal during Terminal Authentication mechanism. DOB MUST NOT fit the required age.4. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;certificate authority reference&gt;• The Certificate Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 15” chapter as DV_CERT_15.&#x27;OC 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;3. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;certificate authority reference&gt;• The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.4. Send the appropriate IS-Certificate as specified in the “Certificate Set 15” chapter as IS_CERT_15b.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08 &lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;5. Send the given MSE: Set AT APDU to the eID Card.&#x27;0C 22 81 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects80 &lt;L80&gt; &lt;Cryptographic Mechanism Reference&gt;83 &lt;L83&gt; &lt;Certificate Holder Reference&gt;91 &lt;L91&gt; &lt;Compressed Ephemeral Public Key&gt;67 &lt;L67&gt; &lt;Auxiliary Data&gt;• The Certificate Holder Reference stored inside the IS-Certificate sent in step 4 has to be used.• Auxiliary data with valid Date of Birth data object DOB MUST fit the required age.6. Send the given Get Challenge APDU to the eID Card.&#x27;OC 84 00 00 0D 97 01 08 8E 08 &lt;Checksum&gt; 00&#x27;7. Send the given external authenticate command to the eID Card.&#x27;OC 82 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08</td></tr></table>

<!-- page: 17 -->

<table><tr><td></td><td></td><td>&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the encrypted terminal generated signature</td></tr><tr><td>Expected results</td><td>1.</td><td>&#x27;90 00&#x27; within a valid SM response2. &#x27;90 00&#x27; within a valid SM response3. &#x27;90 00&#x27; within a valid SM response4. &#x27;90 00&#x27; within a valid SM response5. &#x27;90 00&#x27; or Checking error within a valid SM response. If this step returns Checking error the following steps don&#x27;t need to be performed.6. &#x27;&lt;Eight bytes of random data&gt; 90 00&#x27; within an SM response7. Checking error within a valid SM response</td></tr></table>

# 4.3 Unit EAC2_ISO7816_L Effective Access Conditions

## 4.3.1 Test case EAC2_ISO7816_L_29

Deleted in Amendment Release 1

## 4.3.2 Test case EAC2_ISO7816_L_30

Deleted in Amendment Release 1

## 4.3.3 Test case EAC2_ISO7816_L_31

Deleted in Amendment Release 1

## 4.3.4 Test case EAC2_ISO7816_L_32

Deleted in Amendment Release 1

## 4.3.5 Test case EAC2_ISO7816_L_33

Deleted in Amendment Release 1

## 4.3.6 Test case EAC2_ISO7816_L_34

Deleted in Amendment Release 1

## 4.3.7 Test case EAC2_ISO7816_L_37

This test case was added in release 3 of this amendment.

<table><tr><td>Test - ID</td><td>EAC2_ISO7816_L_37</td></tr><tr><td>Purpose</td><td>Positive test with a valid terminal authentication process with rights for special functions if the DV certificate permits all special functions while the terminal certificate restricts access to one special function. DV certificate is an official domestic certificate. Special function allowed by terminal certificate is “Privileged Terminal”.</td></tr></table>

<!-- page: 18 -->

<table><tr><td>Version</td><td>Am_3</td></tr><tr><td>Profile</td><td>eID, TA2, CS</td></tr><tr><td>Preconditions</td><td>1. The PACE mechanism MUST have been performed (CAN).2. All APDUs are sent as valid SecureMessaging APDUs.</td></tr><tr><td>Test scenario</td><td>1. Send the given MSE: Set DST APDU to the eID Card.&#x27;OC 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;certificate authority reference&gt;• The Certificate Authority Reference MUST be used as returned by the PACE mechanism.2. Send the appropriate DV-Certificate as specified in the “Certificate Set 17” chapter as DV_CERT_17.&#x27;OC 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;• This DV-Certificate grants access to all eID special functions.3. Send the given MSE: Set DST APDU to the eID Card.&#x27;0C 22 81 B6 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects83 &lt;L83&gt; &lt;certificate authority reference&gt;• The Certificate Holder Reference stored inside the DV-Certificate sent in step 2 has to be used.4. Send the appropriate Terminal-Certificate as specified in the “Certificate Set 17” chapter as AT_CERT_17h.&#x27;0C 2A 00 BE &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; &lt;Le&gt;&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects7F 4E &lt;L7F4E&gt; &lt;certificate body&gt;5F 37 &lt;L5F37&gt; &lt;certificate signature&gt;• This Terminal-Certificate grants access to special function“Privileged Terminal”5. Send the given MSE: Set AT APDU to the eID Card.&#x27;0C 22 81 A4 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;• &lt;Cryptogram&gt; contains the following encrypted data objects80 &lt;L80&gt; &lt;Cryptographic Mechanism Reference&gt;83 &lt;L83&gt; &lt;Certificate Holder Reference &gt;91 &lt;L91&gt; &lt;Compressed Ephemeral Public Key&gt;• The Certificate Holder Reference stored inside the Terminal-Certificate sent in step 4 has to be used.6. Send the given Get Challenge APDU to the eID Card.&#x27;0C 84 00 00 0D 97 01 08 8E 08 &lt;Checksum&gt; 00&#x27;7. Send the given external authenticate command to the eID Card.&#x27;0C 82 00 00 &lt;Lc&gt; 87 &lt;L87&gt; 01 &lt;Cryptogram&gt; 8E 08&lt;Checksum&gt; 00&#x27;</td></tr></table>

<!-- page: 19 -->

<table><tr><td></td><td>• &lt;Cryptogram&gt; contains the encrypted terminal generated signature8. Send the given Read Binary APDU to the eID Card.&#x27;OC B0 (80 || &lt;sfi.EF.ChipSecurity&gt;) 00 0D 97 0101 8E 08 &lt;checksum&gt; 00&#x27;</td></tr><tr><td>Expected results</td><td>1. &#x27;90 00&#x27; within a valid Secure Messaging response.2. &#x27;90 00&#x27; within a valid Secure Messaging response.3. &#x27;90 00&#x27; within a valid Secure Messaging response.4. &#x27;90 00&#x27; within a valid Secure Messaging response.5. &#x27;90 00&#x27; within a valid Secure Messaging response.6. &#x27;&lt;Eight bytes of random data&gt; 90 00&#x27; within a valid Secure Messaging response.7. &#x27;90 00&#x27; within a valid Secure Messaging response.8. &#x27;&lt;One byte content of EF.ChipSecurity&gt; 90 00&#x27; within a valid Secure Messaging response.</td></tr></table>

# 4.4 Unit EAC2_EIDDATA_B eID Data Groups

## 4.4.1 Test case EAC2_EIDDATA_B_18

This test cases was added in release 3 of this amendment.

<table><tr><td>Test - ID</td><td>EAC2_EIDDATA_B_18</td></tr><tr><td>Purpose</td><td>Test the ASN.1 encoding of the eID DG13 elementary file</td></tr><tr><td>Version</td><td>Am_3</td></tr><tr><td>Profile</td><td>eID, DG13</td></tr><tr><td>Preconditions</td><td>1. DG13 MUST have been read from the eID Card</td></tr><tr><td>Test scenario</td><td>1. The content of the data object MUST be encoded according to the BirthName syntax definition.</td></tr><tr><td>Expected results</td><td>1. true</td></tr></table>

# 4.5 Unit EAC2_DATA_C EF.ChipSecurity

This test unit was added in release 3 of this amendment.

This unit covers all tests about the coding of the optional file EF.ChipSecurity containing the signed SecurityInfos supported by the chip.

## 4.5.1 Test case EAC2_DATA_C_1

<table><tr><td>Test - ID</td><td>EAC2_DATA_C_1</td></tr><tr><td>Purpose</td><td>Test the ASN.1 encoding of the SecurityInfos in EF.ChipSecurity</td></tr><tr><td>Version</td><td>Am_3</td></tr><tr><td>Profile</td><td>PACE, TA2, CA2, CS</td></tr><tr><td>Preconditions</td><td>1. EF.ChipSecurity MUST have been read from the eID Card</td></tr></table>

<!-- page: 20 -->

<table><tr><td>Test scenario</td><td>1. The content of the SecurityInfos object MUST be encoded according to the SecurityInfos syntax definition.2. EF.ChipSecurity MUST be implemented as SignedData according to the EAC specification [R9].3. The signature MUST be verified.4. At least one PACEInfo object MUST exist5. For each supported set of proprietary PACE domain parameters a PACEDomainParameterInfo object MUST exist6. At least one ChipAuthenticationInfo object MUST exist7. At least one ChipAuthenticationDomainParameterInfo MUST exist8. At least one ChipAuthenticationPublicKeyInfo MUST exist9. At least one TerminalAuthenticationInfo MUST exist10. Exactly one CardInfoLocator SHOULD be present.</td></tr><tr><td>Expected results</td><td>1. true2. true3. true4. true5. true6. true7. true8. true9. true10. true</td></tr></table>

# 4.5.2 Test cases EAC2_DATA_C_2 to EAC2_DATA_C_7

Test cases EAC2_DATA_C_2 to EAC2_DATA_C_7 are equally performed on SecurityInfo objects from EF.CardSecurity like test cases EAC2_DATA_A_2 to EAC2_DATA_A_7 were performed on SecurityInfo objects EF.CardAccess before. References to EAC2_DATA_A_1 are replaced by references to EAC2_DATA_C_1.

# 4.5.3 Test case EAC2_DATA_C_8

<table><tr><td>Test - ID</td><td>EAC2_DATA_C_8</td></tr><tr><td>Purpose</td><td>Test the ASN.1 encoding of the PrivilegedTerminalInfo</td></tr><tr><td>Version</td><td>Am_3</td></tr><tr><td>Profile</td><td>CS</td></tr><tr><td>Preconditions</td><td>1. Test case EAC2_DATA_C_1 MUST have been performed and exactly one PrivilegedTerminalInfo object MUST exist.2. The data object containing SecurityInfos is parsed.</td></tr><tr><td>Test scenario</td><td>1. The PrivilegedTerminalInfo element must follow the ASN.1 syntax definition in the EAC specification [R9].2. For each ChipAuthenticationInfo encapsulated in PrivilegedTerminalInfo, the corresponding ChipAuthenticationPublicKeyInfo MUST be also included in PrivilegedTerminalInfo.</td></tr><tr><td>Expected</td><td>1. true</td></tr></table>

<!-- page: 21 -->

<table><tr><td>results</td><td>2. true</td></tr></table>

4.5.4 Test case EAC2_DATA_C_9

<table><tr><td>Test - ID</td><td>EAC2_DATA_C_9</td></tr><tr><td>Purpose</td><td>Test the ASN.1 encoding of the eIDSecurityInfo</td></tr><tr><td>Version</td><td>Am_3</td></tr><tr><td>Profile</td><td>CS</td></tr><tr><td>Preconditions</td><td>1. Test case EAC2_DATA_C_1 MUST have been performed and exactly one eIDSecurityInfo object MUST exist2. The data object containing SecurityInfos is parsed</td></tr><tr><td>Test scenario</td><td>1. The eIDSecurityInfo element must follow the ASN.1 syntax definition in the EAC specification [R9].</td></tr><tr><td>Expected results</td><td>1. true</td></tr></table>
