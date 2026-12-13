---
source: "tr/BSI-TR-03137_Part2.pdf"
doc: "BSI-TR-03137_Part2"
pages: 64
sha256: "e42af15c78cea0030dfb402dcec1b6f442ef496a6178108b14c7b685c9e6515e"
converter: "baidu/Unlimited-OCR-2 (transformers 4.57.1, revision 5632329a32e1)"
figures: 28
converted: 2026-12-06
---

## Inhaltsverzeichnis

- [JAB Code (Just Another Bar Code)](#jab-code-just-another-bar-code)
- [Figure](#figure)
- [2.1 Terms and definitions](#2-1-terms-and-definitions)
- [3.1 Basic characteristics](#3-1-basic-characteristics)
- [3.2 Summary of additional features](#3-2-summary-of-additional-features)
- [3.3 Symbol structure](#3-3-symbol-structure)
- [3.3.4 Rectangle secondary symbol](#3-3-4-rectangle-secondary-symbol)
- [3.3.5 Symbol side size](#3-3-5-symbol-side-size)
- [3.3.8 Color palette](#3-3-8-color-palette)
- [3.3.9 Metadata](#3-3-9-metadata)
- [3.3.10 Encoded data](#3-3-10-encoded-data)
- [3.4.1 Metadata of primary symbol](#3-4-1-metadata-of-primary-symbol)
- [3.4.4 Reserved modules for metadata and color palette](#3-4-4-reserved-modules-for-metadata-and-color-palette)
- [3.5.1 Symbol docking rules](#3-5-1-symbol-docking-rules)
- [3.5.2 Symbol decoding order](#3-5-2-symbol-decoding-order)
- [4.1 Encode procedure overview](#4-1-encode-procedure-overview)
- [4.2 Data analysis](#4-2-data-analysis)
- [4.3 Encoding modes](#4-3-encoding-modes)
- [4.3.1 Uppercase mode](#4-3-1-uppercase-mode)
- [4.3.2 Lowercase mode](#4-3-2-lowercase-mode)
- [4.3.9 FNC1 mode](#4-3-9-fnc1-mode)
- [4.5 Data interleaving](#4-5-data-interleaving)
- [4.6 Metadata module reservation](#4-6-metadata-module-reservation)
- [4.7 Data module encoding and placement](#4-7-data-module-encoding-and-placement)
- [4.8.1 Data mask patterns](#4-8-1-data-mask-patterns)
- [4.9 Metadata generation and module placement](#4-9-metadata-generation-and-module-placement)
- [5.1 Dimensions](#5-1-dimensions)
- [5.2 User selection of module color](#5-2-user-selection-of-module-color)
- [5.3 User selection of error correction level](#5-3-user-selection-of-error-correction-level)
- [5.4 User selection of symbol and code shape](#5-4-user-selection-of-symbol-and-code-shape)
- [5.5 Guidelines for symbol print and scan](#5-5-guidelines-for-symbol-print-and-scan)
- [6.1 Decoding procedure overview](#6-1-decoding-procedure-overview)
- [6.2 Locating the finder patterns](#6-2-locating-the-finder-patterns)
- [6.3 Decoding the metadata](#6-3-decoding-the-metadata)
- [6.4 Locating the alignment patterns and establishing the sampling grid](#6-4-locating-the-alignment-patterns-and-establishing-the-sampling-grid)
- [6.7 Locating and decoding secondary symbols](#6-7-locating-and-decoding-secondary-symbols)
- [A.1 Error encoding](#a-1-error-encoding)
- [Example:](#example)
- [A.2.2 Error detection and correction with hard decision](#a-2-2-error-detection-and-correction-with-hard-decision)
- [Annex B: Matrix generation for metadata](#annex-b-matrix-generation-for-metadata)
- [C.1 Creating the message bit stream](#c-1-creating-the-message-bit-stream)
- [C.2 Selecting symbol](#c-2-selecting-symbol)
- [C.3 Assembling the Metadata](#c-3-assembling-the-metadata)
- [F.1 Module color selection](#f-1-module-color-selection)

<!-- page: 0 -->

# BSI TR 03137 – Part 2

## JAB Code (Just Another Bar Code)

### Color Bar Code Symbology Specification

Version 1.0

<!-- page: 1 -->

Document history

<table><tr><td>Version</td><td>Date</td><td>Description</td></tr><tr><td>1.0</td><td>30thJuly 2020</td><td>Renaming of master and slave to primary and secondary symbol and correction of some typos in the text</td></tr></table>

Federal Office for Information Security

Post Box 20 03 63

D-53133 Bonn

Phone: +49 22899 9582-0

E-Mail: eid@bsi.bund.de

Internet: https://www.bsi.bund.de

© Federal Office for Information Security 2020

<!-- page: 2 -->

# Table of Contents

Document history....2

1 Introduction and Scope....7

2 Terms and definitions, abbreviations and symbols, mathematical and logical operations......8

2.1 Terms and definitions....8

2.1.1 Module....8

2.1.2 Finder pattern....8

2.1.3 Alignment pattern....8

2.1.4 Data interleaving....8

2.1.5 Color palette....8

2.1.6 Padding bit / Stuffing bit....8

2.1.7 Primary symbol....8

2.1.8 Secondary symbol....8

2.1.9 Host symbol....8

2.2 Abbreviations....9

2.3 Mathematical symbols....9

2.4 Mathematical and logical operations....9

3 Symbol description....10

3.1 Basic characteristics....10

3.2 Summary of additional features.... 11

3.3 Symbol structure....11

3.3.1 Square primary symbol....11

3.3.2 Rectangle primary symbol....12

3.3.3 Square secondary symbol....12

3.3.4 Rectangle secondary symbol....13

3.3.5 Symbol side size....13

3.3.6 Finder pattern....16

3.3.7 Alignment pattern....16

3.3.8 Color palette....20

3.3.9 Metadata....20

3.3.10 Encoded data....20

3.4 Metadata structure....21

3.4.1 Metadata of primary symbol....21

3.4.2 Metadata of secondary symbol....24

3.4.3 Metadata error correction encoding....26

3.4.4 Reserved modules for metadata and color palette....27

3.5 Symbol Cascading....33

3.5.1 Symbol docking rules....33

3.5.2 Symbol decoding order....33

4 Symbol generation....37

4.1 Encode procedure overview....37

4.2 Data analysis....37

4.3 Encoding modes....39

4.3.1 Uppercase mode....39

4.3.2 Lowercase mode....39

4.3.3 Numeric mode....40

4.3.4 Punctuation mode....40

<!-- page: 3 -->

4.3.5 Mixed mode....41

4.3.6 Alphanumeric mode....41

4.3.7 Byte mode....41

4.3.8 Extended Channel Interpretation (ECI) mode....41

4.3.9 FNC1 mode....42

4.4 Error correction....42

4.4.1 Selectable error correction levels....43

4.4.2 Stuffing Bits....43

4.4.3 Generating the error correction stream....43

4.5 Data interleaving....44

4.6 Metadata module reservation....44

4.7 Data module encoding and placement....45

4.8 Data masking....46

4.8.1 Data mask patterns....46

4.8.2 Evaluation of data masking results....47

4.9 Metadata generation and module placement....48

5 User Guidelines....49

5.1 Dimensions....49

5.2 User selection of module color....49

5.3 User selection of error correction level....49

5.4 User selection of symbol and code shape....49

5.5 Guidelines for symbol print and scan....50

6 Reference decode algorithm....51

6.1 Decoding procedure overview....51

6.2 Locating the finder patterns....51

6.3 Decoding the metadata....52

6.4 Locating the alignment patterns and establishing the sampling grid....53

6.5 Constructing the color palettes....54

6.6 Decoding the data message....54

6.7 Locating and decoding secondary symbols....55

Annex A: Error detection and correction....56

Annex B: Matrix generation for metadata....58

Annex C: JAB Code symbol encoding example....59

Annex D: Optimization of bit stream length....61

Annex E: Interleaving algorithm....63

Annex F: Guidelines for module color selection and color palette construction....64

## Figure

Figure 1: Structure of a square primary symbol....11

Figure 2: Structure of a rectangle primary symbol.... 12

Figure 3: Structure of a square secondary symbol....12

Figure 4: Structure of a rectangle secondary symbol.... 13

Figure 5: Finder patterns....16

Figure 6: Alignment patterns (left: Alignment Pattern UL, right: Alignment Pattern LR)....17

<!-- page: 4 -->

Figure 7: Placement of alignment patterns.... 18

Figure 8: Metadata and color palette module placement in primary symbol....28

Figure 9: Metadata and color palette module placement in secondary symbols with left side docked to the host symbol....29

Figure 10: Metadata and color palette module placement in secondary symbol with right side docked to the host symbol....30

Figure 11: Metadata and color palette module placement in secondary symbol with top side docked to the host symbol....31

Figure 12: Metadata and color palette module placement in secondary symbol with bottom side docked to the host symbol....32

Figure 13: JAB Code with one square primary and two square secondary symbols....34

Figure 14: JAB Code with one rectangle primary symbol and two square secondary symbols....34

Figure 15: JAB Code with one rectangle primary symbol and multiple square and rectangle secondary symbols...35

Figure 16: Decoding order of cascaded primary and secondary symbols....35

Figure 17: Example of decoding order of cascaded primary and secondary symbols....36

Figure 18: Data module placement....46

Figure 19: Scanlines in finder pattern....52

Figure 20: Finder patterns and guide lines....53

Figure 21: Finder patterns and alignment patterns with guide lines....54

Figure 22: Sample symbol....60

Figure 23: RGB color space cube....64

# Tables

Table 1: Symbol side versions and square symbol capacity of JAB Code....15

Table 2: Positions of alignment patterns....19

Table 3: Color palette for 8-color symbols....20

Table 4: Metadata structure of primary symbol....21

Table 5: Module color modes in Part I of metadata of primary symbol....22

Table 6: Flag values in Part II of metadata of primary symbol....23

Table 7: Variable length in Part III of metadata of primary symbol....24

Table 8: Metadata structure of secondary symbol....25

Table 9: Flag values in Part I and variable length in Part II and Part III of metadata of secondary symbol.....26

Table 10: Length of variable E in Part III of metadata of secondary symbol....26

Table 11: Lengths of encoded metadata parts....26

Table 12: JAB Code character encoding modes....38

Table 13: Mode switch in uppercase mode....39

Table 14: Mode switch in lowercase mode....40

Table 15: Mode switch in numeric mode....40

Table 16: Mode switch in alphanumeric mode....41

Table 17: Encoding ECI assignment number....42

Table 18: The approximated amount of bit error recovery capacity in %....43

Table 19: Bit encoding using eight module colors....45

Table 20: Data mask pattern generation conditions....47

Table 21: Scoring of data masking results....47

Table 22: Message encoding for "JAB Code 2016!"....59

Table 23: Used colors in 16-color mode....65

<!-- page: 5 -->

# 1 Introduction and Scope

JAB Code is a color two-dimensional matrix symbology whose basic symbols are made of colorful square modules arranged in either square or rectangle grids. JAB Code has two types of basic symbols, named as primary symbol and secondary symbol. A JAB Code contains one primary symbol and optionally multiple secondary symbols. The primary symbol contains four finder patterns located at the corners of the symbol, while a secondary symbol contains no finder pattern. A secondary symbol can be docked to a primary symbol or another docked secondary symbol in either horizontal or vertical direction. JAB Code can encode from small to large amount of data correlated to user-specified percentages of error correction.

This specification defines the requirements for the symbology known as JAB Code. It specifies the JAB Code symbology characteristics, symbol structure, symbol dimensions, symbol cascading rules, data character encoding, error correction rules, user-selectable application parameters, print quality requirements and a reference decode algorithm.

<!-- page: 6 -->

# 2 Terms and definitions, abbreviations and symbols, mathematical and logical operations

## 2.1 Terms and definitions

### 2.1.1 Module

A module is a single cell in a matrix symbology which is elemental entity used to encode data. In JAB Code a module is the basic encoding entity which is a square in one color.

### 2.1.2 Finder pattern

Finder pattern is a fixed reference pattern at predefined positions in a matrix symbology, which enables the decode software to locate the JAB symbol in an image.

### 2.1.3 Alignment pattern

Alignment pattern is a fixed reference pattern at predefined positions in a matrix symbology, which enables the decode software to resynchronize the coordinate mapping of the modules in the event of moderate amounts of distortion of the image.

### 2.1.4 Data interleaving

Data interleaving is a procedure which pseudo-randomly arranges the data in a matrix symbology.

### 2.1.5 Color palette

Color palette is a set of reference modules of used colors in the symbol, which is located at predefined positions in a matrix symbology.

### 2.1.6 Padding bit / Stuffing bit

Padding/stuffing bits are the bits which are used to fill empty positions of the available encoding capacity after the final bit of the encoded data. Padding/stuffing bits do not represent data.

### 2.1.7 Primary symbol

Primary symbol in JAB Code is the main symbol which contains finder patterns and is used to locate the whole JAB code.

### 2.1.8 Secondary symbol

Secondary symbol in JAB Code is appending symbols which may be used to encode more data with a lower overhead in terms of auxiliary modules.

### 2.1.9 Host symbol

Host symbol is the symbol in a JAB Code which docks secondary symbols on its horizontal or vertical sides. Either primary symbol or secondary symbol may be a host symbol.

<!-- page: 7 -->

# 2.2 Abbreviations

JAB Just Another Bar code

LDPC Low-Density Parity-Check code

SS in primary symbol: symbol shape flag / in secondary symbol: same shape and size flag

VF side-version fag

MSK masking reference

SF secondary position flag

SE same error correction level

V side-version

E error correction parameter

S secondary positions

m the raw data bits

c transmitted codeword

r received codeword

L number of iterations

# 2.3 Mathematical symbols

For the purposes of this document, the following mathematical symbols apply:

$ N_{c} $  the module color mode indicating the number of module colors in the symbol

C the symbol capacity in number of bits

$ P_{n} $  the symbol net payload (the number of raw data bits)

$ P_{g} $  the symbol gross payload (the number of encoded data bits)

K the number of error correction bits in the symbol, equal to  $ P_{g}-P_{n} $

H the parity check matrix of LDPC code

$ w_{r} $  the number of 1's in each row in H

$ w_{c} $  the number of 1's in each column in H

# 2.4 Mathematical and logical operations

For the purposes of this document, the following mathematical and logic operations apply.

max(x,y) is the greater of x and y

div is the integer division operator

mod is the remainder after division

XOR is the exclusive-or logic function that outputs one only when the two inputs differ.

<!-- page: 8 -->

# 3 Symbol description

## 3.1 Basic characteristics

### a. Codable character set

(1) numeric data (digits 0 - 9; space, two punctuation characters: , .);

(2) uppercase letters (A - Z; space);

(3) lowercase letters (a - z; space);

(4) punctuation marks (32 characters, see Table 12);

(5) mixed characters (seven Germanic umlauts Ä Ö Ü ä ö ü β; two other marks; control characters and combinations, see Table 12);

(6) alphanumeric data (digits 0 - 9; uppercase letters A - Z; lowercase letters a - z; space);

(7) byte data (default interpretation: ISO/IEC 8859-15, corresponding to ECI 000017).

### b. Symbol type

(1) In JAB Code there are two types of symbols: primary symbol and secondary symbol.

(2) A JAB Code may contain one primary symbol and optionally multiple secondary symbols.

### c. Symbol shape

(1) Primary symbol and secondary symbol can be of either square or rectangle form.

(2) Primary symbol and secondary symbol in a JAB Code may be of different shapes.

### d. Symbol size

(1) The smallest size of JAB Code symbol side (primary or secondary) is 21 and the largest is 145, namely minimal 21×21 modules square and the maximal 145×145 modules.

(2) No quiet zone is required outside the bounds of the symbol.

### e. Module color

(1) The number of module colors is configurable in eight modes.

(2) The minimal number of module colors is 4 and the maximal number of colors is 256.

(3) Guidelines for color selection are given in Annex F.

### f. Representation of data

(1) A module represents  $ \log_{2}(N_{c}) $  binary bits. See Section 4.7.

(2) The binary bits that a module represents correspond to the index value of the module color in the color palette.

### g. Data capacity

(1) The data capacity of JAB Code depends on the symbol size, the number of module colors, and the error correction level.

(2) The capacity of a single-symbol square code is listed in Table 1.

### h. Selectable error correction

(1) User-selectable error correction levels are supported.

(2) In one JAB code, different error correction levels may be configured in each symbol.

<!-- page: 9 -->

i. Symbol cascading

(1) Secondary symbols can be docked to the side of a primary symbol or to other secondary symbols.

(2) JAB Code may have an arbitrary form by cascading primary and secondary symbols in horizontal and vertical directions.

j. Code type: Matrix

k. Orientation independent: Yes

## 3.2 Summary of additional features

The use of the following additional features is optional in JAB Code:

a. Mirror Imaging: When JAB Code is obtained in mirror reversal, it is still possible to achieve a valid decode of a symbol with the standard reader. Refer to Section 6.3.

b. Extended Channel Interpretation: The ECI mechanism enables data using character sets other than the default encodable set (e.g. Arabic, Chinese, Cyrillic, Greek, Hebrew, etc.) and other data interpretations or industry-specific requirements to be represented.

## 3.3 Symbol structure

### 3.3.1 Square primary symbol

The structure of a square JAB Code primary symbol is shown in Figure 1. A square primary symbol shall consist of function patterns including finder pattern, alignment pattern (from Side-Version 6), color palette, metadata and encoded data region. Four finder patterns are located at the four symbol corners respectively, with one module between the outermost layer and the border. No quiet zone surrounding the symbol is required. The primary symbol illustrated in Figure 1 is a square symbol of Side-Version 2, whose width and height are 25 modules.

![Figure](images/image_000000_d1a860ad4e3c0148.png)

<!-- page: 10 -->

# 3.3.2 Rectangle primary symbol

The structure of a rectangle JAB Code primary symbol is shown in Figure 2. The structure of a rectangle primary symbol is the same as a square primary symbol, except that the horizontal and vertical distance between the finder patterns are not equal. Like square symbols, no quiet zone is required for rectangle primary symbols. The primary symbol illustrated in Figure 2 is a rectangle symbol of combination of Side-Version 5 and 2, of which the width is 37 modules and the height is 25 modules.

![Figure](images/image_000001_037a854181f4e1ba.png)

# 3.3.3 Square secondary symbol

![Figure 2: Structure of a rectangle primary symbol](images/image_000002_79beb3720b34d5b2.png)

*Figure 2: Structure of a rectangle primary symbol*

The structure of a square JAB Code secondary symbol is shown in Figure 3. Except finder patterns, secondary symbols contain the same function patterns as the primary symbol, including alignment patterns, metadata regions and encoded data region. In secondary symbols, the four finder patterns are

<!-- page: 11 -->

replaced by four alignment patterns. Like the primary symbol, no quiet zone is required for secondary symbols in the surrounding. The secondary symbol illustrated in Figure 3 is a square symbol of Side-Version 2, whose width and height are 25 modules.

## 3.3.4 Rectangle secondary symbol

![Figure](images/image_000003_802651e49341057e.png)

The structure of a rectangle JAB Code secondary symbol is shown in Figure 4. The structure of the rectangle secondary symbol is the same as the rectangle primary symbol, except that the finder patterns are replaced by four alignment patterns. Similarly, no quiet zone is required for rectangle secondary symbols. The secondary symbol illustrated in Figure 4 is a rectangle symbol of combination of Side-Version 5 and 2, of which the width is 37 modules and the height is 25 modules.

## 3.3.5 Symbol side size

The side of a JAB Code symbol may have 32 different sizes referred to as Side-Version 1, Side-Version 2, ... Side-Version 32, as listed in Table 1. The side size increases in step of 4 modules from 21 modules in Side-Version 1 to 145 modules in Side-Version 32. A square symbol has the same Side-Version for both the horizontal and vertical sides, while a rectangle symbol may have any combination of two different side-versions for the horizontal and vertical sides. The smallest square symbol measures 21×21 modules and the largest square symbol measures 145×145 modules. The smallest rectangle symbol measures 21×25 modules and the largest rectangle symbol measures 141×145 modules. The rectangle symbol of 21×145 or 145×21 modules has the maximal proportion between the horizontal and vertical sides.

The capacities listed in Table 1 are based on the recommended error correction level 6 for square symbols. In codes with 8 colors, the metadata take 15 modules for version 1 to 4, 16 modules for version 5 to 8, 17 modules for version 9 to 16 and 20 modules for version 17 to 32 for the primary symbol. The metadata take 2 modules for secondary symbols with the same configuration as the primary symbol. The number of data modules can be calculated as follows:

Distance of Finder pattern Center to Border: DFCB=4

Minimum Distance Between Alignment pattern: MDBA=16

<!-- page: 12 -->

Number of alignment pattern modules:  $ a_{x}=MAX(0,\left|\left(SideSize_{x}-DFCB\times2+1\right)/MDBA-1\right|) $
 $ a_{y}=MAX(0,\left|\left(SideSize_{y}-DFCB\times2+1\right)/MDBA-1\right|) $
 $ a=((a_{x}+2)\times(a_{y}+2)-4)\times7 $

Number of color palette modules:  $ C_{Palette}=MIN(64,NumberOfModuleColor)\times2 $

Number of finder pattern modules:  $ F_{Master}=4\times17 $ ;  $ F_{Slave}=4\times7 $

Number of data modules in primary:  $ SideSize_{x} \times SideSize_{y} - a - C_{Palette} - F_{Master} - Metadata $

Number of data modules in secondary:  $ SideSize_{x} \times SideSize_{y} - a - C_{Palette} - F_{Slave} - Metadata $

where MAX(.,.) and MIN(.,.) are the maximum and minimum function.

<!-- page: 13 -->

Table 1: Symbol side versions and square symbol capacity of JAB Code

$ (N_{c}=001,010(=4/8\ colors),w_{c}=4,w_{r}=7) $

<table><tr><td rowspan="2">Side-Version</td><td rowspan="2">Side size (in modules)</td><td colspan="4">Number of data modules</td><td colspan="4">Symbol net payload \( P_n \)(in bits)</td></tr><tr><td colspan="2">Square primary 4 8</td><td colspan="2">Square secondary 4 8</td><td colspan="2">Square primary 4 8</td><td colspan="2">Square secondary 4 8</td></tr><tr><td>1</td><td>21</td><td>364</td><td>363</td><td>423</td><td>416</td><td>312</td><td>466</td><td>362</td><td>534</td></tr><tr><td>2</td><td>25</td><td>548</td><td>547</td><td>607</td><td>600</td><td>469</td><td>703</td><td>520</td><td>771</td></tr><tr><td>3</td><td>29</td><td>764</td><td>763</td><td>823</td><td>816</td><td>654</td><td>981</td><td>705</td><td>1049</td></tr><tr><td>4</td><td>33</td><td>1012</td><td>1011</td><td>1071</td><td>1064</td><td>867</td><td>1299</td><td>918</td><td>1368</td></tr><tr><td>5</td><td>37</td><td>1290</td><td>1290</td><td>1351</td><td>1344</td><td>1105</td><td>1658</td><td>1158</td><td>1728</td></tr><tr><td>6</td><td>41</td><td>1602</td><td>1602</td><td>1663</td><td>1656</td><td>1373</td><td>2059</td><td>1425</td><td>2129</td></tr><tr><td>7</td><td>45</td><td>1946</td><td>1946</td><td>2007</td><td>2000</td><td>1668</td><td>2502</td><td>1720</td><td>2571</td></tr><tr><td>8</td><td>49</td><td>2322</td><td>2322</td><td>2383</td><td>2376</td><td>1990</td><td>2985</td><td>2042</td><td>3054</td></tr><tr><td>9</td><td>53</td><td>2727</td><td>2728</td><td>2791</td><td>2784</td><td>2337</td><td>3507</td><td>2392</td><td>3579</td></tr><tr><td>10</td><td>57</td><td>3167</td><td>3168</td><td>3231</td><td>3224</td><td>2714</td><td>4073</td><td>2769</td><td>4145</td></tr><tr><td>11</td><td>61</td><td>3639</td><td>3640</td><td>3703</td><td>3696</td><td>3119</td><td>4680</td><td>3174</td><td>4752</td></tr><tr><td>12</td><td>65</td><td>4143</td><td>4144</td><td>4207</td><td>4200</td><td>3551</td><td>5328</td><td>3606</td><td>5400</td></tr><tr><td>13</td><td>69</td><td>4679</td><td>4680</td><td>4743</td><td>4736</td><td>4010</td><td>6017</td><td>4065</td><td>6089</td></tr><tr><td>14</td><td>73</td><td>5247</td><td>5248</td><td>5311</td><td>5304</td><td>4497</td><td>6747</td><td>4552</td><td>6819</td></tr><tr><td>15</td><td>77</td><td>5847</td><td>5848</td><td>5911</td><td>5904</td><td>5011</td><td>7518</td><td>5066</td><td>7590</td></tr><tr><td>16</td><td>81</td><td>6479</td><td>6480</td><td>6543</td><td>6536</td><td>5553</td><td>8331</td><td>5608</td><td>8403</td></tr><tr><td>17</td><td>85</td><td>7140</td><td>7142</td><td>7207</td><td>7200</td><td>6120</td><td>9182</td><td>6177</td><td>9257</td></tr><tr><td>18</td><td>89</td><td>7836</td><td>7838</td><td>7903</td><td>7896</td><td>6716</td><td>10077</td><td>6774</td><td>10152</td></tr><tr><td>19</td><td>93</td><td>8564</td><td>8566</td><td>8631</td><td>8624</td><td>7340</td><td>11013</td><td>7398</td><td>11088</td></tr><tr><td>20</td><td>97</td><td>9324</td><td>9326</td><td>9391</td><td>9384</td><td>7992</td><td>11990</td><td>8049</td><td>12065</td></tr><tr><td>21</td><td>101</td><td>10116</td><td>10118</td><td>10183</td><td>10176</td><td>8670</td><td>13008</td><td>8728</td><td>13083</td></tr><tr><td>22</td><td>105</td><td>10940</td><td>10942</td><td>11007</td><td>11000</td><td>9377</td><td>14068</td><td>9434</td><td>14142</td></tr><tr><td>23</td><td>109</td><td>11796</td><td>11798</td><td>11863</td><td>11856</td><td>10110</td><td>15168</td><td>10168</td><td>15243</td></tr><tr><td>24</td><td>113</td><td>12684</td><td>12686</td><td>12751</td><td>12744</td><td>10872</td><td>16310</td><td>10929</td><td>16385</td></tr><tr><td>25</td><td>117</td><td>13604</td><td>13606</td><td>13671</td><td>13664</td><td>11660</td><td>17493</td><td>11718</td><td>17568</td></tr><tr><td>26</td><td>121</td><td>14556</td><td>14558</td><td>14623</td><td>14616</td><td>12476</td><td>18717</td><td>12534</td><td>18792</td></tr><tr><td>27</td><td>125</td><td>15540</td><td>15542</td><td>15607</td><td>15600</td><td>13320</td><td>19982</td><td>13377</td><td>20057</td></tr><tr><td>28</td><td>129</td><td>16556</td><td>16558</td><td>16623</td><td>16616</td><td>14190</td><td>21288</td><td>14248</td><td>21363</td></tr><tr><td>29</td><td>133</td><td>17604</td><td>17606</td><td>17671</td><td>17664</td><td>15089</td><td>22636</td><td>15146</td><td>22710</td></tr><tr><td>30</td><td>137</td><td>18684</td><td>18686</td><td>18751</td><td>18744</td><td>16014</td><td>24024</td><td>16072</td><td>24099</td></tr><tr><td>31</td><td>141</td><td>19796</td><td>19798</td><td>19863</td><td>19856</td><td>16968</td><td>25454</td><td>17025</td><td>25529</td></tr><tr><td>32</td><td>145</td><td>20940</td><td>20942</td><td>21007</td><td>21000</td><td>17948</td><td>26925</td><td>18006</td><td>27000</td></tr></table>

<!-- page: 14 -->

# 3.3.6 Finder pattern

There are four types of finder patterns in JAB Code, i.e. Finder Pattern UL, Finder Pattern UR, Finder Pattern LR, Finder Pattern LL, located at the upper left, the upper right, the lower right and lower left corners respectively as illustrated in Figure 5. Each finder pattern contains two square references made up of  $ 3 \times 3 $  modules, connected with each other by an overlapping module (core module).

The finder patterns have different orientations. The core module of Finder Pattern UL and Finder Pattern UR shall be the lower right module of the upper reference and the upper left module of the lower reference respectively. In Finder Pattern LR and Finder Pattern LL, the core shall be the lower left module of the upper reference and the upper right module of the lower reference.

Each square reference in a finder pattern is constructed of three layers, which are of the same width of one module. The layers in the two references are symmetric with respect to the core module, as illustrated in Figure 5. Finder Pattern UL and Finder Pattern LL consist of blue and yellow layers, while Finder Pattern UR and Finder Pattern LR are made up of green and magenta layers. The color of each layer is different from its adjacent layers and the core module of each type of finder pattern is in a unique color, i.e. Finder Pattern UL has a blue core, Finder Pattern UR has a green core, Finder Pattern LR has a magenta core and Finder Pattern LL has a yellow core.

![Figure](images/image_000004_b9b9b79d74626959.png)

![Figure](images/image_000005_94069e8e10bb2239.png)

![Figure](images/image_000006_e5b66fb285679fe0.png)

![Figure](images/image_000007_dd109db6a7e90eea.png)

# 3.3.7 Alignment pattern

There are four types of alignment patterns in JAB Code, i.e. Alignment Pattern U, Alignment Pattern L, Alignment Pattern X0 and Alignment Pattern X1, as illustrated in Figure 6. Each alignment pattern is constructed of two square references (2×2 modules) consisting of two layers, connected by an overlapping core module. Alignment Pattern U and Alignment Pattern L have white outer layer and black core, while Alignment Pattern X0 and Alignment Pattern X1 have black outer layer and white core.

<!-- page: 15 -->

Alignment Pattern U shall be placed in secondary symbols at the same positions as Finder Pattern UL and Finder Pattern UR in primary symbols. Alignment Pattern L shall be placed in secondary symbols at the same positions as Finder Pattern LR and Finder Pattern LL in primary symbols. Alignment Pattern X0 and X1 shall be placed between finder patterns in primary symbols and between Alignment Pattern U and Alignment Pattern L in secondary symbols.

![Figure](images/image_000008_b7feaf3b536d4c47.png)

![Figure](images/image_000009_19639e4cbd491a9e.png)

![Figure](images/image_000010_c524403d5e66513d.png)

![Figure](images/image_000011_eaa5161f3ec8a5ef.png)

Alignment Pattern X0 and Alignment Pattern X1 are present only in JAB Code symbols which has Side-Version 6 or larger. The number of alignment patterns depends on the side-version of each symbol side and the alignment patterns are spaced as evenly as possible. For each side-version, the number of alignment patterns and the column/row coordinates of the core module of each alignment pattern are specified in Table 2, where the coordinate of the top-left module in the symbol is defined as (1, 1).

In either primary or secondary symbols, alignment patterns shall be placed on the intersections of columns and rows of the coordinates listed in Table 2 except the positions where a finder pattern is located. For example, Table 2 indicates the coordinates 4, 20, 37 and 54 for Side-Version 10. Therefore, in a square primary symbol of Side-Version 10, the 12 alignment patterns are centered at (column, row) positions (4, 20), (4, 37), (20, 4), (20, 20), (20, 37), (20, 54), (37, 4), (37, 20), (37, 37), (37, 54), (54, 20), (54, 37).

The first alignment pattern, which is located next to Finder Pattern UL in primary symbols or next to Alignment Pattern U at the top-left corner in secondary symbols in either horizontal or vertical direction, shall be Alignment X1. At the following placement positions of alignment patterns, Alignment Pattern X0 and Alignment Pattern X1 shall be placed alternatively in both horizontal and vertical directions, as illustrated in Figure 7.

<!-- page: 16 -->

![Figure](images/image_000012_494ab9e0e32f3d5c.png)

<!-- page: 17 -->

Table 2: Positions of alignment patterns

<table><tr><td>Side-Version</td><td>Side size (in modules)</td><td>Number of alignment patterns</td><td colspan="8">Column/Row (x/y) coordinates of core module</td></tr><tr><td>1</td><td>21</td><td>0</td><td>-</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>2</td><td>25</td><td>0</td><td>-</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>3</td><td>29</td><td>0</td><td>-</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>4</td><td>33</td><td>0</td><td>-</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>5</td><td>37</td><td>0</td><td>-</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>6</td><td>41</td><td>5</td><td>4</td><td>21</td><td>38</td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>7</td><td>45</td><td>5</td><td>4</td><td>23</td><td>42</td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>8</td><td>49</td><td>5</td><td>4</td><td>25</td><td>46</td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>9</td><td>53</td><td>5</td><td>4</td><td>27</td><td>50</td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>10</td><td>57</td><td>12</td><td>4</td><td>20</td><td>37</td><td>54</td><td></td><td></td><td></td><td></td></tr><tr><td>11</td><td>61</td><td>12</td><td>4</td><td>22</td><td>40</td><td>58</td><td></td><td></td><td></td><td></td></tr><tr><td>12</td><td>65</td><td>12</td><td>4</td><td>23</td><td>42</td><td>62</td><td></td><td></td><td></td><td></td></tr><tr><td>13</td><td>69</td><td>12</td><td>4</td><td>24</td><td>45</td><td>66</td><td></td><td></td><td></td><td></td></tr><tr><td>14</td><td>73</td><td>21</td><td>4</td><td>20</td><td>37</td><td>53</td><td>70</td><td></td><td></td><td></td></tr><tr><td>15</td><td>77</td><td>21</td><td>4</td><td>21</td><td>39</td><td>56</td><td>74</td><td></td><td></td><td></td></tr><tr><td>16</td><td>81</td><td>21</td><td>4</td><td>22</td><td>41</td><td>59</td><td>78</td><td></td><td></td><td></td></tr><tr><td>17</td><td>85</td><td>21</td><td>4</td><td>23</td><td>43</td><td>62</td><td>82</td><td></td><td></td><td></td></tr><tr><td>18</td><td>89</td><td>32</td><td>4</td><td>20</td><td>36</td><td>53</td><td>69</td><td>86</td><td></td><td></td></tr><tr><td>19</td><td>93</td><td>32</td><td>4</td><td>21</td><td>38</td><td>55</td><td>72</td><td>90</td><td></td><td></td></tr><tr><td>20</td><td>97</td><td>32</td><td>4</td><td>22</td><td>40</td><td>58</td><td>76</td><td>94</td><td></td><td></td></tr><tr><td>21</td><td>101</td><td>32</td><td>4</td><td>22</td><td>41</td><td>60</td><td>79</td><td>98</td><td></td><td></td></tr><tr><td>22</td><td>105</td><td>45</td><td>4</td><td>20</td><td>36</td><td>53</td><td>69</td><td>85</td><td>102</td><td></td></tr><tr><td>23</td><td>109</td><td>45</td><td>4</td><td>21</td><td>38</td><td>55</td><td>72</td><td>89</td><td>106</td><td></td></tr><tr><td>24</td><td>113</td><td>45</td><td>4</td><td>21</td><td>39</td><td>57</td><td>74</td><td>92</td><td>110</td><td></td></tr><tr><td>25</td><td>117</td><td>45</td><td>4</td><td>22</td><td>40</td><td>59</td><td>77</td><td>95</td><td>114</td><td></td></tr><tr><td>26</td><td>121</td><td>60</td><td>4</td><td>20</td><td>36</td><td>52</td><td>69</td><td>85</td><td>101</td><td>118</td></tr><tr><td>27</td><td>125</td><td>60</td><td>4</td><td>20</td><td>37</td><td>54</td><td>71</td><td>88</td><td>105</td><td>122</td></tr><tr><td>28</td><td>129</td><td>60</td><td>4</td><td>21</td><td>38</td><td>56</td><td>73</td><td>91</td><td>108</td><td>126</td></tr><tr><td>29</td><td>133</td><td>60</td><td>4</td><td>22</td><td>40</td><td>58</td><td>76</td><td>94</td><td>112</td><td>130</td></tr><tr><td>30</td><td>137</td><td>77</td><td>4</td><td>20</td><td>36</td><td>52</td><td>69</td><td>85</td><td>101</td><td>117</td></tr><tr><td>31</td><td>141</td><td>77</td><td>4</td><td>20</td><td>37</td><td>54</td><td>71</td><td>87</td><td>104</td><td>121</td></tr><tr><td>32</td><td>145</td><td>77</td><td>4</td><td>21</td><td>38</td><td>55</td><td>73</td><td>90</td><td>107</td><td>124</td></tr></table>

<!-- page: 18 -->

## 3.3.8 Color palette

The color palette provides reference module color values for symbol decoding. As listed in Table 5, JAB Code supports 8 module color modes, allowing minimally 4 and maximally 256 colors to be used in a symbol, hence the color palette has a minimal size of 4 and maximal size of 256, containing up to 256 colors indexed from 0 to 255. Table 3 shows an example of 8-color palette, corresponding to module color mode 2.

However, in either primary or secondary symbols, the color palettes embedded in the symbol contains only up to 64 colors indexed from 0 to 63. If there are less than or equal to 64 module colors in the symbol, all available colors shall be included in the embedded color palette. If there are more than 64 module colors, the embedded color palette shall contain only 64 selected colors. In addition, for metadata decoding the 8 colors available in module color mode 2 shall be always placed in the first 8 entries in the embedded color palette. Refer to Annex F for guidelines for module color specifications and color palette construction.

In either primary or secondary symbols, two color palettes shall be placed, which are located in different reserved regions. The module placement of color palettes is specified in Section 3.4.4.

Table 3: Color palette for 8-color symbols

<table><tr><td>Index</td><td>0</td><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td><td>6</td><td>7</td></tr><tr><td>Color</td><td>Black</td><td>Blue</td><td>Green</td><td>Cyan</td><td>Red</td><td>Magenta</td><td>Yellow</td><td>White</td></tr></table>

## 3.3.9 Metadata

The metadata defines the symbol properties, which provide necessary parameters for symbol decoding, including the number of module colors, the symbol shape and size, the error correction parameters, the masking type and the code structure. The metadata structure and placement is defined in Section 3.4, which is different for primary and secondary symbols.

The metadata of either primary or secondary symbols are encoded in specific reserved regions which are defined in Section 3.4.4. The metadata in primary symbols are encoded in the modules around the four finder patterns, as illustrated in Figure 8, while the metadata in secondary symbols are encoded along the side docked to the host symbol, as illustrated in Figure 9 and Figure 15. Because the length of metadata in both primary and secondary symbols is variable, the number of modules that are used to encode these metadata also varies.

Metadata are secured by error correction codes. See Section 3.4.3.

## 3.3.10 Encoded data

Except the modules used for finder patterns, alignment patterns, color palette and metadata, all the remaining modules shall be used to encode data, including the error correction codewords.

The placement of encoded data is specified in Section 4.7.

<!-- page: 19 -->

# 3.4 Metadata structure

The metadata of a JAB Code symbol defines the number of module colors, the symbol shape, the symbol size, the error correction level, the positions of docked secondary symbols and the masking type. The metadata is divided into three parts: Part I, Part II and Part III. The data in the preceding parts determine the encoding modes and the length of variables in the following parts.

Dividing metadata into parts enables customizable metadata requirements in different symbol sizes. To maximize the data capacity in small symbols, less metadata is required, while in large symbols, more metadata can be specified to achieve high encoding flexibility. The total length of primary symbol metadata varies from 22 to 40 bits, while it varies from 3 to 27 bits in secondary symbols.

Table 4: Metadata structure of primary symbol

<table><tr><td colspan="6">Metadata</td></tr><tr><td colspan="2">Part I</td><td colspan="2">Part II</td><td colspan="2">Part III</td></tr><tr><td>Variable</td><td>Length (Bits)</td><td>Variable</td><td>Length (Bits)</td><td>Variable</td><td>Length (Bits)</td></tr><tr><td rowspan="4">\( N_c \)</td><td rowspan="4">3</td><td>SS</td><td>1</td><td rowspan="2">V</td><td rowspan="2">variable (2-10), depending on SS and VF</td></tr><tr><td>VF</td><td>2</td></tr><tr><td>MSK</td><td>3</td><td>E</td><td>variable (10-16), depending on VF</td></tr><tr><td>SF</td><td>1</td><td>S</td><td>variable (0 or 4), depending on SF</td></tr><tr><td>Sum</td><td>3</td><td>Sum</td><td>7</td><td>Sum</td><td>12 to 30</td></tr><tr><td colspan="6">Total length: variable from 14 to 42 bits</td></tr><tr><td colspan="2">\( N_c \) - module color mode</td><td colspan="3">SS - symbol shape flag</td><td>VF - side-version flag</td></tr><tr><td colspan="2">MSK - masking reference</td><td colspan="3">SF - secondary flag</td><td>V - symbol side-version</td></tr><tr><td colspan="2">E - error correction parameters</td><td colspan="3">S - positions of docked secondary symbols</td><td></td></tr></table>

## 3.4.1 Metadata of primary symbol

The metadata structure of primary symbol is shown in Table 4. Part I defines the module color mode ( $ N_{c} $ ) indicating the number of module colors, Part II defines a series of flags, including symbol shape flag (SS), side-version flag (VF), masking reference (MSK) and secondary flag (SF), and Part III defines symbol side-version (V), error correction parameters (E) and positions of docked secondary symbols (S).

Part I, Part II and Part III are concatenated to form the final metadata in the following order. The bit length of variables in Part I and Part II is fixed and the bit-length of variables in Part III is determined by the flag values in Part II.

<table><tr><td>Part I</td><td colspan="5">Part II</td><td colspan="5">Part III</td></tr><tr><td>\( N_c \)</td><td>SS</td><td>VF</td><td>MSK</td><td>SF</td><td>V</td><td>E</td><td>S</td><td></td><td></td><td></td></tr><tr><td>3 bits</td><td>1 bit</td><td>2 bits</td><td>3 bits</td><td>1 bit</td><td>2-10 bits</td><td>10-16 bits</td><td>0-4 bits</td><td></td><td></td><td></td></tr></table>

<!-- page: 20 -->

# 3.4.1.1 Module color mode

The variable  $ N_{c} $  in Part I defines the module color mode which indicates the number of available module colors in the symbol, whose possible values are listed in Table 5. It takes 3 bits and defines 8 color modes.  $ N_{c} $  shall be encoded in two-color mode which uses only the first module color and the last module color in the color palette, namely black and white in all color modes except mode 001. In mode 001, blue and yellow shall be used. A black/blue module represents a binary zero and a white/yellow module represents a binary one. Except  $ N_{c} $  other metadata shall be encoded in multi-color mode using up to 8 colors. In the color modes containing more than 8 colors, the metadata shall be encoded using the colors available in color mode 2, namely only the first 8 colors in the placed color palette shall be used to encode the metadata. Refer to Annex F for the specification of color palette construction.

Color mode 0 is reserved for future extensions, which can also be used for user-defined color modes.

Table 5: Module color modes in Part I of metadata of primary symbol

<table><tr><td>Variable</td><td>Value (binary)</td><td>Color mode</td><td>Number of module colors</td></tr><tr><td rowspan="8">\( N_c \)</td><td>000</td><td>0</td><td>reserved</td></tr><tr><td>001</td><td>1</td><td>4 module colors</td></tr><tr><td>010</td><td>2</td><td>8 module colors</td></tr><tr><td>011</td><td>3</td><td>16 module colors</td></tr><tr><td>100</td><td>4</td><td>32 module colors</td></tr><tr><td>101</td><td>5</td><td>64 module colors</td></tr><tr><td>110</td><td>6</td><td>128 module colors</td></tr><tr><td>111</td><td>7</td><td>256 module colors</td></tr></table>

# 3.4.1.2 Symbol shape

The symbol shape flag (SS) in Part II indicates whether the symbol is square or rectangle. As shown in Table 6, a binary zero stands for a square symbol and a binary one for a rectangle symbol.

# 3.4.1.3 Symbol size

The symbol size is specified by a combination of two variables: the side-version flag VF and the side-version value V. As shown in Table 6, VF indicates the range of the side-version and V gives the version number. The length of V is determined by SS and VF, varying from 2 to 10 as shown in Table 7. For square symbols, only one side-version needs to be encoded in V. The side-version is encoded in the segments defined by VF. For rectangle symbols, the horizontal and vertical side-versions have to be encoded respectively. In addition, the horizontal and vertical side-versions may lie in different segments, therefore full encoding is required for each side-version. Table 7 lists the required bit length for all cases.

# 3.4.1.4 Error correction level

The error correction level is determined by the variable E, which specifies the error correction parameters. The length of E is determined by the maximal symbol size in each side-version segment indicated by VF, varying from 10 to 16 bits as shown in Table 7. The first half part of E stores the parameter  $ w_{c} $ -3 and the second half stores the parameter  $ w_{r} $ -4 as defined in Section 4.4.1. The variable length of E enables customizable error correction in corresponding symbol sizes.

<!-- page: 21 -->

# 3.4.1.5 Positions of docked secondary symbols

The flag SF in Part II indicates whether there are docked secondary symbols as shown in Table 6. If there are docked secondary symbols, the four bits in variable S in part III represent the positions of the docked secondary symbols. The first to the fourth bits of S stand for the upper side, the right side, the lower side and the left side of the primary symbol, respectively. A binary one indicates there is a docked secondary symbol on the corresponding side, while a binary zero indicates there is no docked symbol.

# 3.4.1.6 Masking type

The flag MSK in Part II contains the data mask pattern reference from Table 20.

This flag exists only in primary symbols and all the secondary symbols in a JAB Code share the same mask type as the primary symbol.

Table 6: Flag values in Part II of metadata of primary symbol

<table><tr><td>Flag</td><td colspan="2">Value (binary)</td><td>Description</td></tr><tr><td rowspan="2">SS</td><td colspan="2">0</td><td>Square symbol</td></tr><tr><td colspan="2">1</td><td>Rectangle symbol</td></tr><tr><td rowspan="8">VF</td><td rowspan="4">SS=0</td><td>00</td><td>Side-Version 1-4</td></tr><tr><td>01</td><td>Side-Version 5-8</td></tr><tr><td>10</td><td>Side-Version 9-16</td></tr><tr><td>11</td><td>Side-Version 17-32</td></tr><tr><td rowspan="4">SS=1</td><td>00</td><td>Side-Version 1-4</td></tr><tr><td>01</td><td>Side-Version 1-8</td></tr><tr><td>10</td><td>Side-Version 1-16</td></tr><tr><td>11</td><td>Side-Version 1-32</td></tr><tr><td>MSK</td><td colspan="2">000 - 111</td><td>Mask pattern reference. See 20.</td></tr><tr><td rowspan="2">SF</td><td colspan="2">0</td><td>No docked secondary symbol</td></tr><tr><td colspan="2">1</td><td>Positions of docked secondary symbols are specified by S.</td></tr></table>

<!-- page: 22 -->

Table 7: Variable length in Part III of metadata of primary symbol

<table><tr><td rowspan="2">Flag</td><td rowspan="2" colspan="2">Value (binary)</td><td colspan="3">Length (Bits)</td></tr><tr><td>V</td><td>E</td><td rowspan="10">S</td></tr><tr><td rowspan="8">VF</td><td rowspan="4">SS=0</td><td>00</td><td>2</td><td>10</td></tr><tr><td>01</td><td>2</td><td>12</td></tr><tr><td>10</td><td>3</td><td>14</td></tr><tr><td>11</td><td>4</td><td>16</td></tr><tr><td rowspan="4">SS=1</td><td>00</td><td>4</td><td>10</td></tr><tr><td>01</td><td>6</td><td>12</td></tr><tr><td>10</td><td>8</td><td>14</td></tr><tr><td>11</td><td>10</td><td>16</td></tr><tr><td rowspan="2">SF</td><td colspan="3">0</td><td>0</td></tr><tr><td colspan="3">1</td><td>4</td></tr></table>

# 3.4.2 Metadata of secondary symbol

The metadata structure of secondary symbol is shown in Table 8. Part I defines three variables. The first one (SS) indicates whether the symbol shape and size are identical to the host symbol. The second one (SE) indicates whether the secondary symbol shares the same error correction level as the host symbol. The third one (SF) indicates whether there are further docked secondary symbols. Part II defines two flags, including symbol side-version (V) and positions of docked secondary symbols (S). Part III contains only one variable, defining error correction level (E).

Part I, Part II and Part III are concatenated to form the final metadata in the following order. The bit length of variables in Part I is fixed and the bit-length of variables in Part II and Part III is determined by the variable values in Part I.

<table><tr><td colspan="3">Part I</td><td colspan="3">Part II</td><td>Part III</td></tr><tr><td>SS</td><td>|</td><td>SE</td><td>|</td><td>SF</td><td>V</td><td>| S</td></tr><tr><td>1 bit</td><td>1 bit</td><td>1 bit</td><td>0 or 5 bits</td><td>0 or 3 bits</td><td></td><td>0-16 bits</td></tr></table>

As shown in Table 8, the metadata in a secondary symbol may have a minimal length of bits, which provides additional encoding space with low overhead.

<!-- page: 23 -->

Table 8: Metadata structure of secondary symbol

<table><tr><td colspan="6">Metadata</td></tr><tr><td colspan="2">Part I</td><td colspan="2">Part II</td><td colspan="2">Part III</td></tr><tr><td>Variable</td><td>Length (Bits)</td><td>Variable</td><td>Length (Bits)</td><td>Variable</td><td>Length (Bits)</td></tr><tr><td>SS</td><td>1</td><td>V</td><td>variable (0 or 5), depending on SS</td><td rowspan="3">E</td><td rowspan="3">variable (0 or 10-16), depending on SE and V</td></tr><tr><td>SE</td><td>1</td><td rowspan="2">S</td><td rowspan="2">variable (0 or 3), depending on SF</td></tr><tr><td>SF</td><td>1</td></tr><tr><td>Sum</td><td>3</td><td>Sum</td><td>0 to 8</td><td>Sum</td><td>0 to 16</td></tr><tr><td colspan="6">Total length: variable from 3 to 30 bits</td></tr><tr><td colspan="2">SS – same shape and size flag</td><td colspan="2">SE – same error correction level flag</td><td colspan="2">SF – secondary position flag</td></tr><tr><td colspan="2">V – symbol side-version</td><td colspan="2">S – positions of docked secondary symbols</td><td colspan="2">E – error correction parameters</td></tr></table>

# 3.4.2.1 Symbol shape and size

The secondary symbol may have a different shape from the host symbol. However, the docking side, which is docked to the host symbol, must have the same size as the corresponding side of the host symbol. In other words, the secondary symbol has only one customizable side.

The symbol shape and size flag (SS) in Part I indicates whether the shape and the size of the secondary symbol is identical to the host symbol. As shown in Table 9, SS takes 1 bit and when SS is binary zero, no further data is required to specify the symbol shape and size, therefore the length of V is 0. The corresponding metadata from the host symbol shall be used in the decoding. When SS is binary one, the variable V takes 5 bits to specify the side-version of the customizable side.

# 3.4.2.2 Error correction level

The secondary symbol may either share the same error correction level as the host symbol or use its own error correction level to encode data. The flag SE in Part I indicates whether a different error correction level is specified in the secondary symbol, as shown in Table 9.

If a different error correction level is specified, similar to the definition of error correction level in primary symbol, the variable E in Part III defines the error correction parameters. The length of E is determined by the larger side version between the side versions in x and y directions as listed in Table 10.

# 3.4.2.3 Positions of docked secondary symbols

Secondary symbols may dock further secondary symbols at the three free sides. The flag SF in Part I indicates whether there are further docked secondary symbols. As shown in Table 9, if there are further docked secondary symbols, the variable S in Part III contains 3 bits which represent the positions of docked secondary symbols. The first to the third bits stand for the three free sides in the same order as defined in Section 3.4.1.5, skipping the docking side to the host symbol.

<!-- page: 24 -->

Table 9: Flag values in Part I and variable length in Part II and Part III of metadata of secondary symbol

<table><tr><td>Flag</td><td>Value</td><td>Length (Bits)</td><td>Description</td></tr><tr><td rowspan="2">SS</td><td>0</td><td>V: 0</td><td>The secondary symbol has the identical shape and size to the host symbol.</td></tr><tr><td>1</td><td>V: 5</td><td>The side of the secondary symbol that is not docked to the primary has different side-version specified by V.</td></tr><tr><td rowspan="2">SE</td><td>0</td><td>E: 0</td><td>The secondary symbol shares the same error correction level as the primary.</td></tr><tr><td>1</td><td>E: 10 - 16</td><td>The secondary symbol uses a different error correction level specified by E.</td></tr><tr><td rowspan="2">SF</td><td>0</td><td>S: 0</td><td>No docked secondary symbol.</td></tr><tr><td>1</td><td>S: 3</td><td>Positions of docked secondary symbols are specified by S.</td></tr></table>

Table 10: Length of variable E in Part III of metadata of secondary symbol

<table><tr><td>Side-Version</td><td>Value</td><td>Length of E (Bits)</td></tr><tr><td rowspan="4">max(side_version_x, side_version_y)</td><td>1-4</td><td>10</td></tr><tr><td>5-8</td><td>12</td></tr><tr><td>9-16</td><td>14</td></tr><tr><td>17-32</td><td>16</td></tr></table>

# 3.4.3 Metadata error correction encoding

Each part of the metadata is encoded using the LDPC code separately, which results in a doubled bit length. Refer to Annex B for more details of error correction encoding of each part of the metadata.

The error correction bits for each metadata part shall be calculated as described in Annex B and appended to the metadata bits. Table 11 lists the possible bit length for each metadata part in primary and secondary symbols. In primary symbols, the total length of the final encoded metadata varies from 44 to 80 bits, while in secondary symbols, it varies from 6 to 54 bits.

Table 11: Lengths of encoded metadata parts

<table><tr><td>Symbol type</td><td>Metadata part</td><td>Original length (Bits)</td><td>Encoded length (Bits)</td><td>Sum</td></tr><tr><td rowspan="3">Primary</td><td>Part I</td><td>3</td><td>6</td><td rowspan="3">44 - 80</td></tr><tr><td>Part II</td><td>7</td><td>14</td></tr><tr><td>Part III</td><td>12 - 30</td><td>24 - 60</td></tr><tr><td rowspan="3">Secondary</td><td>Part I</td><td>3</td><td>6</td><td rowspan="3">6 - 54</td></tr><tr><td>Part II</td><td>0, 3, 5, 8</td><td>0, 6, 10, 16</td></tr><tr><td>Part III</td><td>0, 10, 12, 14, 16</td><td>0, 20, 24, 28, 32</td></tr></table>

<!-- page: 25 -->

## 3.4.4 Reserved modules for metadata and color palette

The metadata and the color palette shall be encoded using the modules at predefined positions. If the metadata are encoded using only two colors, which have the lowest encoding capacity per module, up to 80 modules are needed to encode the metadata in primary symbols and up to 54 modules are needed in secondary symbols. In addition, up to 128 modules are needed to store the two color palettes in either primary and secondary symbols. Therefore, totally up to 208 modules in primary symbols and 182 modules in secondary symbols shall be reserved for metadata and color palettes.

The placement order for the maximal metadata and color palettes in primary and secondary symbols is defined in Figure 8 and in Figures 9-12, where the modules with a black index number are reserved for metadata, while the modules with a red number are for color palettes. The metadata placement position in secondary symbols depends on the position of the host symbol. As shown in Figures 9-12, the metadata in secondary symbols are placed along the side which is docked to the host symbol.

Since the metadata length and the palette size are both variable and the encoding capacity of each module is determined by the number of available module colors, the actually required modules for metadata and color palettes in a specific symbol may vary greatly. As the metadata can be encoded using up to 8 colors, in symbols with more than 8 module colors, the maximal number of required modules for metadata in primary symbols are reduced to 31 and in secondary symbols to 18.

The string of metadata bits including the error correction bits, from the most significant bit to the least significant bit, shall be encoded into the reserved modules in primary or secondary symbols following the placement order shown in Figure 8 and Figure 9. Each module contains one or more bits. The remaining bits in the last used module shall be filled with binary zeros. If the number of required modules are less than the reserved ones, in primary symbols the unused modules shall be used for color palette placement or data encoding. In secondary symbols the unused modules shall be used for data encoding.

In either primary or secondary symbols, two color palettes shall be placed. In primary symbols, the first 16 colors shall be placed in the modules next to the finder patterns, numbered from 0 to 15, and the other 48 colors, when available, shall be placed in the regions around finder patterns following the last used metadata module, as shown in Figure 8. The position of the last used metadata module may be located in any of the four metadata regions around finder patterns, depending on the actual metadata length. For example, if the metadata encoding ends at the reserved module with index number 50, the color palette placement shall start from the reserved module with index number 51 with the $16^{\text{th}}$ color in the color palette. Each color in the palette shall be placed twice in the two diagonally opposite regions.

In salve symbols, the color palette shall be placed in the reserved modules close to Alignment Patter U and Alignment Pattern L as shown in Figure 9. The first 8 colors in the color palette shall be placed in the reserved modules close to the metadata (denoted as region A) and in the diagonally opposite reserved modules (denoted as region B), following the placement order indicated by the index numbers. If there are more than 8 module colors, the colors in the first half of the palette shall be placed in region A and region B, while the colors in the second half of the palette shall be placed in the other two regions, following the placement order indicated by the index numbers in each region, respectively.

In case there are less available module colors than the reserved modules, the unused modules shall be used for data encoding.

<!-- page: 26 -->

![Figure](images/image_000013_734e622e75e95a02.png)

<!-- page: 27 -->

![Figure](images/image_000014_dc47ec27a83618bf.png)

<!-- page: 28 -->

![Figure](images/image_000015_80115dc802702c4b.png)

<!-- page: 29 -->

![Figure](images/image_000016_246b7ed70e9650fe.png)

<!-- page: 30 -->

![Figure](images/image_000017_1796d9736f26dd7b.png)

<!-- page: 31 -->

# 3.5 Symbol Cascading

## 3.5.1 Symbol docking rules

JAB Code may have arbitrary forms by cascading primary and secondary symbols in horizontal and vertical directions. A JAB Code shall contain one and only one primary symbol and may optionally have multiple secondary symbols. Secondary symbols shall be docked to the primary symbol or the other secondary symbols.

The primary and secondary symbols in a JAB Code may be of different shapes, square or rectangle, namely, they may have different Side-Versions for horizontal and vertical sides. Nevertheless, the docking side between two adjacent symbols must share the same Side-Version. It is recommended that the primary symbol in a JAB Code possesses the largest symbol size.

Figure 13, Figure 14 and Figure 15 illustrate three examples of JAB Code with cascaded symbols. The primary and secondary symbols in Figure 13 have the same shape and size. Figure 14 shows a code containing primary and secondary symbols of different shapes and sizes. Figure 15 gives an example code with recursive symbol docking, in which the secondary symbol docked to the primary has a further docked secondary symbol.

## 3.5.2 Symbol decoding order

The JAB Code decoding shall always start from the primary symbol. If more than one secondary symbol is docked to the primary symbol, the decoding shall follow the order: top-bottom-left-right. If the secondary symbols docked to the primary have further docked secondary symbols, the decoding shall follow the order defined below.

1. The secondary symbols that are directly docked to the primary symbol shall be first decoded according to the top-bottom-left-right order, which are denoted as the first layer.

2. According to the top-bottom-left-right order, the secondary symbols in the first layer shall be checked in turn. If there are further docked secondary symbols, they shall be decoded according to the top-bottom-left-right order. These secondary symbols are denoted as the second layer.

3. Apply the same order to the other docked secondary symbols in further layers until all the secondary symbols are decoded.

According to the decoding order defined by the rules above, the positions of the first 60 secondary symbols are defined in Figure 16. The secondary symbols with smaller position numbers shall be decoded first.

Figure 17 illustrates an example of the decoding order of cascaded symbols. The symbols indices indicate the decoding order. The symbols with a smaller index number shall be decoded first.

<!-- page: 32 -->

![Figure](images/image_000018_aea78123baf588b0.png)

![Figure 13: JAB Code with one square primary and two square secondary symbols](images/image_000019_ac8d9ea021c56350.png)

*Figure 13: JAB Code with one square primary and two square secondary symbols*

<!-- page: 33 -->

![Figure](images/image_000020_aa3c6ed3c8ecaf51.png)

![Figure 15: JAB Code with one rectangle primary symbol and multiple square and rectangle secondary symbols](images/image_000021_0d94785388aa80af.png)

*Figure 15: JAB Code with one rectangle primary symbol and multiple square and rectangle secondary symbols*

<!-- page: 34 -->

<table><tr><td>Slave 4(position: 6)</td><td>Slave 1(position: 1)</td><td></td></tr><tr><td></td><td>Master(position: 0)</td><td>Slave 3(position: 3)</td></tr><tr><td>Slave 5(position: 9)</td><td>Slave 2(position: 2)</td><td></td></tr></table>

Figure 17: Example of decoding order of cascaded primary and secondary symbols

<!-- page: 35 -->

# 4 Symbol generation

## 4.1 Encode procedure overview

The following steps are required to convert input data to a JAB Code symbol.

### (1) Data analysis

Analyze the input data to identify the most efficient modes to encode the characters. JAB Code supports seven default encoding modes to convert input data into a binary string, which can be switched to each other as needed by intermediary mode switch. Further character sets are enabled by supporting Extended Channel Interpretation (ECI) and FNC1 encoding. See Section 4.3.

### (2) Data encoding

Convert the data characters into a binary stream using selected encoding modes as specified in Section 4.3.

### (3) Error correction coding

Encode the binary stream using systematic LDPC for error correction and append the parity data to the end of the source binary stream, as specified in Section 4.4.

### (4) Data interleaving

Interleave the encoded data in each symbol as specified in Section 4.5 and add padding bits if necessary.

### (5) Metadata module reservation

Based on the code parameters, including the number of module colors, symbol shape, symbol size, error correction level and code structure, calculate the actual metadata size and reserve the modules which are required to accommodate the metadata, following the sequence specified in Section 3.4.4.

### (6) Data module placement

First, place the finder patterns, the alignment patterns and the color palettes in the matrix. Second, place the data modules (including the modules for error correction bits) in the remaining area of the matrix (skipping the reserved modules for metadata) according to the interleaved data stream as specified in Section 4.7.

### (7) Data masking

Apply every available data mask pattern on the data modules and evaluate the masking results. Select the most appropriate masking pattern which results in the most balanced module color distribution and minimizes the occurrence of undesirable patterns, as specified in Section 4.8.

### (8) Metadata generation and module placement

According to the code parameters, including the number of module colors, symbol shape, symbol size, error correction level, masking type and code structure, generate the metadata information for each symbol as defined in Section 3.4.1 and 3.4.2 and encode the generated metadata as specified in Section 3.4.3. Finally, place the encoded metadata information into the reserved modules, following the sequence specified in Section 3.4.4.

## 4.2 Data analysis

Analyze the character types of the input data and choose appropriate encoding modes in order to encode the input data with the shortest bit stream. Annex D presents an algorithm for selecting the most appropriate encoding modes to minimize the bit stream length.

<!-- page: 36 -->

Table 12: JAB Code character encoding modes

<table><tr><td></td><td colspan="2">Upper</td><td colspan="2">Lower</td><td colspan="2">Numeric</td><td colspan="2">Punct</td><td colspan="2">Mixed</td><td></td><td colspan="5">Alphanumeric</td></tr><tr><td>Value</td><td>Char</td><td>ISO</td><td>Char</td><td>ISO</td><td>Char</td><td>ISO</td><td>Char</td><td>ISO</td><td>Char</td><td>ISO</td><td>Value</td><td>Char</td><td>ISO</td><td>Value</td><td>Char</td><td>ISO</td></tr><tr><td>0</td><td>SP</td><td>32</td><td>SP</td><td>32</td><td>SP</td><td>32</td><td>!</td><td>33</td><td>#</td><td>35</td><td>0</td><td>SP</td><td>32</td><td>32</td><td>V</td><td>86</td></tr><tr><td>1</td><td>A</td><td>65</td><td>a</td><td>97</td><td>0</td><td>48</td><td>&quot;</td><td>34</td><td>*</td><td>42</td><td>1</td><td>0</td><td>48</td><td>33</td><td>W</td><td>87</td></tr><tr><td>2</td><td>B</td><td>66</td><td>b</td><td>98</td><td>1</td><td>49</td><td>$</td><td>36</td><td>+</td><td>43</td><td>2</td><td>1</td><td>49</td><td>34</td><td>X</td><td>88</td></tr><tr><td>3</td><td>C</td><td>67</td><td>c</td><td>99</td><td>2</td><td>50</td><td>%</td><td>37</td><td>&lt;</td><td>60</td><td>3</td><td>2</td><td>50</td><td>35</td><td>Y</td><td>89</td></tr><tr><td>4</td><td>D</td><td>68</td><td>d</td><td>100</td><td>3</td><td>51</td><td>&amp;</td><td>38</td><td>=</td><td>61</td><td>4</td><td>3</td><td>51</td><td>36</td><td>Z</td><td>90</td></tr><tr><td>5</td><td>E</td><td>69</td><td>e</td><td>101</td><td>4</td><td>52</td><td>&#x27;</td><td>39</td><td>&gt;</td><td>62</td><td>5</td><td>4</td><td>52</td><td>37</td><td>a</td><td>97</td></tr><tr><td>6</td><td>F</td><td>70</td><td>f</td><td>102</td><td>5</td><td>53</td><td>(</td><td>40</td><td>[</td><td>91</td><td>6</td><td>5</td><td>53</td><td>38</td><td>b</td><td>98</td></tr><tr><td>7</td><td>G</td><td>71</td><td>g</td><td>103</td><td>6</td><td>54</td><td>)</td><td>41</td><td>\</td><td>92</td><td>7</td><td>6</td><td>54</td><td>39</td><td>c</td><td>99</td></tr><tr><td>8</td><td>H</td><td>72</td><td>h</td><td>104</td><td>7</td><td>55</td><td>,</td><td>44</td><td>]</td><td>93</td><td>8</td><td>7</td><td>55</td><td>40</td><td>d</td><td>100</td></tr><tr><td>9</td><td>I</td><td>73</td><td>i</td><td>105</td><td>8</td><td>56</td><td>-</td><td>45</td><td>^</td><td>94</td><td>9</td><td>8</td><td>56</td><td>41</td><td>e</td><td>101</td></tr><tr><td>10</td><td>J</td><td>74</td><td>j</td><td>106</td><td>9</td><td>57</td><td>.</td><td>46</td><td>_</td><td>95</td><td>10</td><td>9</td><td>57</td><td>42</td><td>f</td><td>102</td></tr><tr><td>11</td><td>K</td><td>75</td><td>k</td><td>107</td><td>,</td><td>44</td><td>/</td><td>47</td><td>`</td><td>96</td><td>11</td><td>A</td><td>65</td><td>43</td><td>g</td><td>103</td></tr><tr><td>12</td><td>L</td><td>76</td><td>l</td><td>108</td><td>.</td><td>46</td><td>:</td><td>58</td><td>{</td><td>123</td><td>12</td><td>B</td><td>66</td><td>44</td><td>h</td><td>104</td></tr><tr><td>13</td><td>M</td><td>77</td><td>m</td><td>109</td><td>P/S</td><td></td><td>;</td><td>59</td><td>|</td><td>124</td><td>13</td><td>C</td><td>67</td><td>45</td><td>i</td><td>105</td></tr><tr><td>14</td><td>N</td><td>78</td><td>n</td><td>110</td><td>U/L</td><td></td><td>?</td><td>63</td><td>}</td><td>125</td><td>14</td><td>D</td><td>68</td><td>46</td><td>j</td><td>106</td></tr><tr><td>15</td><td>O</td><td>79</td><td>o</td><td>111</td><td>MS</td><td></td><td>@</td><td>64</td><td>~</td><td>126</td><td>15</td><td>E</td><td>69</td><td>47</td><td>k</td><td>107</td></tr><tr><td>16</td><td>P</td><td>80</td><td>p</td><td>112</td><td></td><td></td><td></td><td></td><td>HT</td><td>9</td><td>16</td><td>F</td><td>70</td><td>48</td><td>l</td><td>108</td></tr><tr><td>17</td><td>Q</td><td>81</td><td>q</td><td>113</td><td></td><td></td><td></td><td></td><td>LF</td><td>10</td><td>17</td><td>G</td><td>71</td><td>49</td><td>m</td><td>109</td></tr><tr><td>18</td><td>R</td><td>82</td><td>r</td><td>114</td><td></td><td></td><td></td><td></td><td>CR</td><td>13</td><td>18</td><td>H</td><td>72</td><td>50</td><td>n</td><td>110</td></tr><tr><td>19</td><td>S</td><td>83</td><td>s</td><td>115</td><td></td><td></td><td></td><td></td><td>CRLF</td><td>10,13</td><td>19</td><td>I</td><td>73</td><td>51</td><td>o</td><td>111</td></tr><tr><td>20</td><td>T</td><td>84</td><td>t</td><td>116</td><td></td><td></td><td></td><td></td><td>,SP</td><td>44,32</td><td>20</td><td>J</td><td>74</td><td>52</td><td>p</td><td>112</td></tr><tr><td>21</td><td>U</td><td>85</td><td>u</td><td>117</td><td></td><td></td><td></td><td></td><td>.SP</td><td>46,32</td><td>21</td><td>K</td><td>75</td><td>53</td><td>q</td><td>113</td></tr><tr><td>22</td><td>V</td><td>86</td><td>v</td><td>118</td><td></td><td></td><td></td><td></td><td>:SP</td><td>58,32</td><td>22</td><td>L</td><td>76</td><td>54</td><td>r</td><td>114</td></tr><tr><td>23</td><td>W</td><td>87</td><td>w</td><td>119</td><td></td><td></td><td></td><td></td><td>€</td><td>164</td><td>23</td><td>M</td><td>77</td><td>55</td><td>s</td><td>115</td></tr><tr><td>24</td><td>X</td><td>88</td><td>x</td><td>120</td><td></td><td></td><td></td><td></td><td>§</td><td>167</td><td>24</td><td>N</td><td>78</td><td>56</td><td>t</td><td>116</td></tr><tr><td>25</td><td>Y</td><td>89</td><td>y</td><td>121</td><td></td><td></td><td></td><td></td><td>Ä</td><td>196</td><td>25</td><td>O</td><td>79</td><td>57</td><td>u</td><td>117</td></tr><tr><td>26</td><td>Z</td><td>90</td><td>z</td><td>122</td><td></td><td></td><td></td><td></td><td>Ö</td><td>214</td><td>26</td><td>P</td><td>80</td><td>58</td><td>v</td><td>118</td></tr><tr><td>27</td><td>P/S</td><td></td><td>P/S</td><td></td><td></td><td></td><td></td><td></td><td>Ü</td><td>220</td><td>27</td><td>Q</td><td>81</td><td>59</td><td>w</td><td>119</td></tr><tr><td>28</td><td>L/L</td><td></td><td>U/S</td><td></td><td></td><td></td><td></td><td></td><td>ß</td><td>223</td><td>28</td><td>R</td><td>82</td><td>60</td><td>x</td><td>120</td></tr><tr><td>29</td><td>N/L</td><td></td><td>N/L</td><td></td><td></td><td></td><td></td><td></td><td>ä</td><td>228</td><td>29</td><td>S</td><td>83</td><td>61</td><td>y</td><td>121</td></tr><tr><td>30</td><td>A/L</td><td></td><td>A/L</td><td></td><td></td><td></td><td></td><td></td><td>ö</td><td>246</td><td>30</td><td>T</td><td>84</td><td>62</td><td>z</td><td>122</td></tr><tr><td>31</td><td>MS</td><td></td><td>MS</td><td></td><td></td><td></td><td></td><td></td><td>ü</td><td>252</td><td>31</td><td>U</td><td>85</td><td>63</td><td>MS</td><td></td></tr></table>

<!-- page: 37 -->

## 4.3 Encoding modes

There are nine encoding modes in JAB Code: uppercase mode, lowercase mode, numeric mode, punctuation mode, mixed mode, alphanumeric mode, byte mode, ECI mode and FNC1 mode. The first six character encoding modes are defined in Table 12. In JAB Code, the default interpretation for values 0 to 31 (control characters) is in accordance with the U.S. national version of ISO 646 and for values 32 to 255 in accordance with the ISO/IEC 8859-15 character set, corresponding to ECI 000017.

Encoding can switched from one mode to another mode as often as needed in two ways: shift and latch. Shift indicates a temporary switch only for the next character, e.g. shift to punctuation mode (P/S) and shift to uppercase mode (U/S), while latch indicates a permanent switch for the following characters until another switch is encountered, e.g. latch to lowercase mode (L/L), latch to numeric mode (N/L).

## 4.3.1 Uppercase mode

Uppercase mode encodes 27 characters, including 26 capital letters (A-Z) and SPACE, at 5 bits per character. Each character is assigned a character value from 0 to 26 according to Table 12.

The remaining five values are used for mode switch, as defined in Table 13. The first four values from 27 to 30 define direct switch to punctuation, lowercase, numeric and alphanumeric modes. The last value 31 defines an extension of more switches, which indicates four more mode switches by appending two bits at the end of  $ (11111)_{\mathrm{BIN}} $ , for example,  $ (1111100)_{\mathrm{BIN}} $  indicates shifting into byte mode and  $ (1111101)_{\mathrm{BIN}} $  indicates shifting into mixed mode.

Data encoding starts by default in uppercase mode.

Table 13: Mode switch in uppercase mode

<table><tr><td></td><td>Value</td><td>Char</td><td colspan="3">Mode Switch</td></tr><tr><td rowspan="4">Direct</td><td>27</td><td>P/S</td><td colspan="3">shift to punctuation mode for the next character</td></tr><tr><td>28</td><td>L/L</td><td colspan="3">latch to lowercase mode for the following characters</td></tr><tr><td>29</td><td>N/L</td><td colspan="3">latch to numeric mode for the following characters</td></tr><tr><td>30</td><td>A/L</td><td colspan="3">latch to Alphanumeric mode for the following characters</td></tr><tr><td rowspan="4">Extended</td><td rowspan="4">31</td><td rowspan="4">MS</td><td rowspan="4">more switches by appending bits</td><td>00</td><td>shift to byte mode</td></tr><tr><td>01</td><td>shift to mixed mode</td></tr><tr><td>10</td><td>latch to ECI mode</td></tr><tr><td>11</td><td>latch to FNC1 mode</td></tr></table>

## 4.3.2 Lowercase mode

Lowercase mode encodes 27 characters, including 26 small letters (a-z) and SPACE, at 5 bits per character. Each character is assigned a character value from 0 to 26 according to Table 12.

The remaining five values are used for mode switch, as defined in Table 14. The first four values from 27 to 30 define direct switch to punctuation, uppercase, numeric and alphanumeric modes. The last value 31 defines an extension of more switches, which indicates three more mode switches and an end-of-message flag (EOM) by appending two bits at the end of  $ (11111)_{\mathrm{BIN}} $ , for example,  $ (1111100)_{\mathrm{BIN}} $  indicates shifting into byte mode and  $ (1111111)_{\mathrm{BIN}} $  indicates the end of message bits.

<!-- page: 38 -->

Table 14: Mode switch in lowercase mode

<table><tr><td></td><td>Value</td><td>Char</td><td colspan="2">Mode Switch</td></tr><tr><td rowspan="4">Direct</td><td>27</td><td>P/S</td><td colspan="2">shift to punctuation mode for the next character</td></tr><tr><td>28</td><td>U/S</td><td colspan="2">shift to uppercase mode for the next character</td></tr><tr><td>29</td><td>N/L</td><td colspan="2">latch to numeric mode for the following characters</td></tr><tr><td>30</td><td>A/L</td><td colspan="2">latch to Alphanumeric mode for the following characters</td></tr><tr><td rowspan="4">Extended</td><td rowspan="4">31</td><td rowspan="4">MS</td><td rowspan="4">more switches by appending bits</td><td>00 shift to byte mode</td></tr><tr><td>01 shift to mixed mode</td></tr><tr><td>10 latch to uppercase mode</td></tr><tr><td>11 End of message (EOM)</td></tr></table>

# 4.3.3 Numeric mode

Numeric mode encodes 13 characters, including 10 digits (0-9), SPACE and two punctuation marks, at 4 bits per character. Each character is assigned a character value from 0 to 12 according to Table 12.

The remaining three values are used for mode switch, as defined in Table 15. The first two values from 13 to 14 define direct switch to punctuation and uppercase modes. The last value 15 defines an extension of more switches, which indicates four more mode switches by appending two bits at the end of  $ (1111)_{BIN} $ , for example,  $ (111100)_{BIN} $  indicates shifting into byte mode and  $ (111101)_{BIN} $  indicates shifting into mixed mode.

Table 15: Mode switch in numeric mode

<table><tr><td></td><td>Value</td><td>Char</td><td colspan="2">Mode Switch</td></tr><tr><td rowspan="2">Direct</td><td>13</td><td>P/S</td><td colspan="2">shift to punctuation mode for the next character</td></tr><tr><td>14</td><td>U/L</td><td colspan="2">latch to uppercase mode for the following characters</td></tr><tr><td rowspan="4">Extended</td><td rowspan="4">15</td><td rowspan="4">MS</td><td rowspan="4">more switches by appending bits</td><td>00 shift to byte mode</td></tr><tr><td>01 shift to mixed mode</td></tr><tr><td>10 shift to uppercase mode</td></tr><tr><td>11 latch to lowercase mode</td></tr></table>

# 4.3.4 Punctuation mode

Punctuation mode encodes 16 commonly used punctuation characters, at 4 bits per character. Each character is assigned a character value from 0 to 15 according to Table 12.

Punctuation mode has a fixed run-length of one character, after which encoding reverts to the mode from which punctuation mode was invoked.

<!-- page: 39 -->

# 4.3.5 Mixed mode

Mixed mode encodes Germanic umlauts, more punctuation characters and other marks, control characters and combinations, at 5 bits per character. Each character is assigned a character value from 0 to 31 according to Table 12.

Like punctuation mode, mixed mode also has a fixed run-length of one character, after which encoding reverts to the mode from which punctuation mode was invoked.

# 4.3.6 Alphanumeric mode

Alphanumeric mode encodes 63 characters, including 26 capital letters (A-Z), 26 small letters (a-z), 10 digits (0-9) and SPACE, at 6 bits per character. Each character is assigned a character value from 0 to 62 according to Table 12.

The remaining value 63 is used for mode switch, as defined in Table 16, which defines an extension of four mode switches by appending two bits at the end of  $ (111111)_{BIN} $ , for example,  $ (11111100)_{BIN} $  indicates shifting into byte mode and  $ (11111110)_{BIN} $  indicates shifting into punctuation mode.

Table 16: Mode switch in alphanumeric mode

<table><tr><td></td><td>Value</td><td>Char</td><td colspan="2">Mode Switch</td></tr><tr><td rowspan="4">Extended</td><td rowspan="4">15</td><td rowspan="4">MS</td><td rowspan="4">more switches by appending bits</td><td>00 shift to byte mode</td></tr><tr><td>01 shift to mixed mode</td></tr><tr><td>10 shift to punctuation mode</td></tr><tr><td>11 latch to uppercase mode</td></tr></table>

# 4.3.7 Byte mode

Byte mode encodes any 8-bit characters at 8 bits per character. Byte mode starts with a 4-bit binary value, which, if non-zero, encodes the number of bytes (1-15) that follow, but if zero then the next 13 bits encode the number of bytes less 15. Thus, byte mode can encode any ASCII characters that are not included in Table 12 and long strings of binary data, possibly filling the whole symbol. At the end of the byte string, encoding returns to the mode from which byte mode was invoked.

# 4.3.8 Extended Channel Interpretation (ECI) mode

ECI mode enables data interpretation different from the default character set. ECI mode starts with a 6-digit ECI assignment number which is encoded as an 8-bit, 16-bit or 22-bit binary string, as defined in Table 17. The preceding indicating bits determines the length of the binary string.

• If it begins with a 0 bit, it contains 8 bits.

• If it begins with “10”, it contains 16 bits.

• If it begins with “11”, it contains 22 bits.

In each case, the following bits after the indicating bits are the binary representation of the ECI assignment number, after which encoding returns to the mode from which ECI mode was invoked.

<!-- page: 40 -->

In the input data to be encoded, the ECI assignment number is represented as a backslash character, (5C) $ _{HEX} $ , followed by a 6-digit number, i.e. "\nnnnnn". When ECI protocol applies, if the input data contains a backslash character, it shall be doubled as two (5C) $ _{HEX} $  characters.

Data in an ECI sequence shall be handled as 8-bit byte values, which can be encoded using any encoding modes irrespective of their significance. For example, a sequence of bytes in the range (30) $ _{HEX} $ to (57) $ _{HEX} $ would be most efficiently encoded in the Numeric mode even if the sequence might not actually represent numeric data.

Any ECI invoked shall apply until the end of the encoded data, or until another ECI is encountered.

Table 17: Encoding ECI assignment number

<table><tr><td>ECI Assignment Number</td><td>Encoded value</td></tr><tr><td>000000 to 000127</td><td>0bbbbbbb</td></tr><tr><td>000000 to 016383</td><td>10bbbbbb bbbbbbbb</td></tr><tr><td>000000 to 999999</td><td>11bbbbbb bbbbbbbb bbbbbb</td></tr><tr><td colspan="2">where b...b is the binary value of the ECI assignment number</td></tr></table>

## 4.3.9 FNC1 mode

FNC1 mode is used for messages containing specific data formats. When FNC1 precedes the first message character, it designates data formatted in accordance with GS1 General Specifications. When FNC1 immediately follows a single upper or lower case letter or two digits at the beginning of the message, it designates data formatted in accordance with a specific industry application previously agreed with AIM Inc., identified by the preceding data. FNC1 mode applies to the entire symbol. When FNC1 occurs at any other location in the data stream, it serves as a field separator and causes an ASCII 29 (<GS>) to be inserted in its place in the output data string.

# 4.4 Error correction

The error correction coding is performed by the LDPC code and operates on binary data. After encoding the message data to a binary stream as specified in Section 4.3, the LDPC code adds check bits to the binary stream in order to enable the symbol to to remain decodable in case of damage. The LDPC code can correct codewords with misdecoded bits caused by damage. The error correction level shall be selectable between 0 and 10. The default error correction level shall be 6.

Table 18 shows the recovery capability of the bit errors in more than 95% of cases. More errors can be detected by the error correction code but with a probability less than 95%. The error correction level shall be determined by the application requirements and expected symbol quality. The higher error recovery capacity is achieved at the cost of larger stream size, leading to larger symbol size. The increase of the stream size is indicated by the code rate R, which is defined as  $ R=P_{n}/P_{g} $ .

<!-- page: 41 -->

Table 18: The approximated amount of bit error recovery capacity in %

<table><tr><td>Level</td><td>Recovery capacity in %</td><td>Code rate R</td></tr><tr><td>0</td><td>3</td><td>0.67</td></tr><tr><td>1</td><td>4</td><td>0.63</td></tr><tr><td>2</td><td>5</td><td>0.57</td></tr><tr><td>3</td><td>6</td><td>0.55</td></tr><tr><td>4</td><td>7</td><td>0.50</td></tr><tr><td>5</td><td>8</td><td>0.43</td></tr><tr><td>6</td><td>9</td><td>0.34</td></tr><tr><td>7</td><td>10</td><td>0.25</td></tr><tr><td>8</td><td>11</td><td>0.20</td></tr><tr><td>9</td><td>12</td><td>0.17</td></tr><tr><td>10</td><td>14</td><td>0.14</td></tr></table>

# 4.4.1 Selectable error correction levels

In JAB Code, 11 error correction levels are defined as listed in Table 18. Based on the input data and the symbol capacity, the best combination of the two parameters  $ w_{c} $  and  $ w_{r} $  shall be determined. The value of  $ w_{c} $  shall be an integer between 3 and 8,  $ w_{r} $  an integer between 4 and 9.

Given the symbol capacity and the net payload, the relation  $ w_{r}/w_{c}=C/(C-P_{n}) $  holds. The parameters,  $ w_{c} $  and  $ w_{r} $ , shall be determined by the code rate  $ R=1-w_{c}/w_{r} $  which is closest to but smaller than the corresponding code rate of the specified error correction level.

With these two parameters  $ w_{c} $  and  $ w_{r} $  the number of error correction bits and the gross payload are specified by

$$
K = \left\lfloor \frac {C \times w _ {c}}{w _ {r}} \right\rfloor \quad \text { and } \quad P _ {g} = P _ {n} + K.
$$

With Pg and K the size of the matrix H is determined and the matrix H shall be generated as defined in Section 4.4.3.

# 4.4.2 Stuffing Bits

The number of stuffing bits  $ S_{Bit} $  is  $ S_{bit}=C-P_{g} $ . The stuffing bits are a sequence consisting of alternate '0's and '1's starting with '0', filling up the unused capacity at the end of the error correction stream.

# 4.4.3 Generating the error correction stream

The error correction stream c is generated by multiplying the message m with the generator matrix G in the GF(2) with  $ c=m\otimes G $ . There are four steps to obtain the generator matrix:

Step 1: Construct a matrix  $ A_{0} $  with  $ K/w_{c} $  rows and  $ P_{g} $  columns:

<!-- page: 42 -->

$$
A _ {0} = \left[ \begin{array}{c c c c} \frac {1 1 1 1}{w _ {r}} & \dots 0 \dots & \dots 0 \dots \\ \dots 0 \dots & \frac {1 1 1 1}{w _ {r}} & \dots 0 \dots \\ \dots 0 \dots & \dots 0 \dots & \frac {1 1 1 1}{w _ {r}} \end{array} \right]
$$

Step 2: Form the matrix A with K rows and  $ P_{g} $  columns by stacking  $ w_{c} $  permutations:

$$
A = \left[ \begin{array}{c} \pi_ {1} (A _ {0}) \\ \pi_ {2} (A _ {0}) \\ \pi_ {3} (A _ {0}) \\ \cdot \\ \cdot \\ \cdot \end{array} \right]
$$

where  $ \pi $  is the permutation. The permutation is performed by using the random number generator R(seed,  $ A_{0} $ ) as defined in Annex E with the initial seed 785465 for the message data and the seed 38545 for the metadata with  $ \pi_{1}=R(\text{seed}, A_{0}), \pi_{2}=R(\text{seed}, \pi_{1}), \pi_{3}=R(\text{seed}, \pi_{2}), \ldots $

Step 3: Generate the matrix H by using the Gauss-Jordan elimination for the matrix A to obtain  $ H(C^{T}|I)\in(K \times P_{g}) $ .

Step 4: The generator matrix is created by  $ G(I|C) \in (P_{n} \times P_{g}) $ .

An example is given in Annex A.1.

## 4.5 Data interleaving

The final sequence of encoded data shall be constructed following the steps below.

1. Calculate the remaining capacity in the selected symbol, which is equal to  $ C-P_{g} $ .

2. Fill the unused capacity with stuffing bits to get the final sequence. The stuffing bits shall be a binary string containing alternating 0 and 1 and starting with 0, e.g. 0101010...

3. Interleave all bits in the final sequence using the random permutation algorithm with an initial seed of 226759 as defined in Annex E.

## 4.6 Metadata module reservation

In JAB Code, the metadata in primary and secondary symbols are variable-length data. The actual metadata length and the number of modules required to accommodate the metadata are determined by the following five code parameters which shall be specified by user input:

• the number of module colors

- symbol shape

- symbol size

• error correction level

- code structure

If the number of module colors is not specified by user input, the color mode “010” (8 module colors) shall be used.

<!-- page: 43 -->

If no symbol shape is specified by user input, square symbols shall be used.

If no symbol size is specified by the user input, the smallest square symbol, which will accommodate the encoded data with the given error correction level, shall be used. However, in case of rectangle symbols, the horizontal and vertical symbol sizes must be specified by user input, respectively.

If error correction level is not specified by user input, the error correction level, which will achieve the highest error correction rate with the input data in the symbol in use, shall be used.

If neither symbol size nor error correction level is specified by user input, the smallest square symbol, which will accommodate the input data encoded with the default error correction level, shall be used.

If no code structure is specified by user input, one single primary symbol without docking secondary symbols shall be used.

Based on the length of the final metadata information and the error correction encodation, the number of required metadata modules shall be determined and reserved in each symbol, following the placement order defined in Section 3.4.4.

## 4.7 Data module encoding and placement

Before placing the modules for data message, the modules for finder patterns, alignment patterns and color palettes shall be first placed in the matrix.

The bits of encoded data message, including the error correction bits, are graphically encoded using each color module in the color palette to represent  $ \log_{2}(N_{c}) $  bits. The  $ \log_{2}(N_{c}) $  binary bits are encoded using the index value of module color in the palette. For example, if there are eight module colors in a symbol, i.e.  $ \log_{2}(N_{c})=3 $ , the first module color in the color palette represents 000, the second one represents 001, and so forth, as defined in Table 19.

The interleaved final sequence of encoded data shall be placed in the remaining modules, starting from the most upper left available module, running downwards from left to right, to the most lower right available module, skipping over the modules occupied by finder patterns, alignment patterns, metadata and color palettes, as shown in Figure 18. The data module placement in secondary symbols follows the same way as in primary symbols.

Table 19: Bit encoding using eight module colors

<table><tr><td>Module color</td><td>Color index</td><td>Binary bits</td></tr><tr><td>black</td><td>0</td><td>000</td></tr><tr><td>magenta</td><td>1</td><td>001</td></tr><tr><td>yellow</td><td>2</td><td>010</td></tr><tr><td>cyan</td><td>3</td><td>011</td></tr><tr><td>red</td><td>4</td><td>100</td></tr><tr><td>green</td><td>5</td><td>101</td></tr><tr><td>blue</td><td>6</td><td>110</td></tr><tr><td>white</td><td>7</td><td>111</td></tr></table>

<!-- page: 44 -->

![Figure](images/image_000022_f599406780caece6.png)

# 4.8 Data masking

For reliable JAB Code reading, the distribution of color modules shall preferably meet the following two conditions:

1. The color modules should be arranged in a well-balanced manner in the symbol.

2. The occurrences of patterns similar to finder patterns and alignment patterns in other regions of the symbol should be avoided as much as possible.

In order to meet the above conditions, data masking shall be applied as following.

1. Data masking is only applied to data modules, not to modules for finder pattern, alignment patterns, metadata and color palettes.

2. Apply each data mask pattern to data modules in turn. The masking result of each module is calculated by the XOR operation between the module color and the mask pattern color, as defined in Section 4.8.1.

3. Evaluate the masking results by charging penalties for undesirable features.

4. Select the data mask pattern with the lowest penalty point score.

## 4.8.1 Data mask patterns

JAB Code has eight data mask patterns as listed in Table 20. The binary reference values are used in metadata to identify the masking type. Each data pattern covers only the modules in the data encoding region in a symbol, excluding modules for finder pattern, alignment patterns, metadata and color palettes. The color of each module in a data mask pattern is determined by the pattern module color generators as defined in Table 20. The result of each generator indicates the index in the color palette of the symbol. In the generators, x refers to the horizontal position of the module and y refers to its vertical position, with  $ (x, y) = (0, 0) $  for the upper left module in the symbol.

<!-- page: 45 -->

The data masking is applied to a data module through the bitwise XOR operation between the color index of the data module and the color index of the corresponding module in the mask pattern. For example, in case of  $ N_{c}=3 $ , if the module has the color index of 5,  $ (101)_{\mathrm{BIN}} $ , and the corresponding module in the mask pattern has the color index 3,  $ (011)_{\mathrm{BIN}} $ , then the resulting module has the color index 6,  $ (110)_{\mathrm{BIN}} $ .

Table 20: Data mask pattern generation conditions

<table><tr><td>Data mask pattern reference</td><td>Pattern module color generator</td></tr><tr><td>000</td><td>(x+y) mod 2Nc+1</td></tr><tr><td>001</td><td>x mod 2Nc+1</td></tr><tr><td>010</td><td>y mod 2Nc+1</td></tr><tr><td>011</td><td>((x div 2) + (y div 3)) mod 2Nc+1</td></tr><tr><td>100</td><td>((x div 3) + (y div 2)) mod 2Nc+1</td></tr><tr><td>101</td><td>((x+y) div 2 + (x+y) div 3) mod 2Nc+1</td></tr><tr><td>110</td><td>((((x×x×y) mod 7) + ((2×x×x + 2×y) mod 19)) mod 2Nc+1</td></tr><tr><td>111</td><td>((((x×y×y) mod 5) + ((2×x + y×y) mod 13)) mod 2Nc+1</td></tr></table>

# 4.8.2 Evaluation of data masking results

The masking results using each data mask pattern listed in Table 20 shall be evaluated by scoring penalty points for each occurrence of the following undesirable features listed in Table 21. The higher the penalty points, the less acceptable the masking result. In Table 21, each undesirable feature is scored by a weighting factor, which is defined as W1=100, W2=3 and W3=3.

In the evaluation, all the modules are taken into account although the data masking shall be only applied to the data modules. Furthermore, all the symbols in JAB Code, including the primary symbol and the secondary symbols (if exist), shall be evaluated together.

After result evaluation according to Table 21, the data mask pattern that results in the lowest penalty score shall be selected for the code.

Table 21: Scoring of data masking results

<table><tr><td>Feature</td><td>Scoring condition</td><td>Penalty points</td></tr><tr><td>Pattern with the same color and structure as any finder pattern in row/column</td><td>Existence of the pattern</td><td>W1</td></tr><tr><td>Block of modules in same color</td><td>block_size = m × n</td><td>W2 × (m - 1) × (n - 1)</td></tr><tr><td>Adjacent modules in row/column in same color</td><td>Number of modules = (5+k), k&gt;0</td><td>W3 + k</td></tr></table>

<!-- page: 46 -->

## 4.9 Metadata generation and module placement

The final metadata information shall be constructed for each symbol as defined in Section 3.4.1 and 3.4.2 and encoded using LDPC as specified in Section 3.4.3, including the number of module colors, symbol shape, symbol size, data mask pattern type, error correction parameters and the code structure.

The bits of metadata including the error correction bits are graphically encoded into the reserved modules. As defined in Section 3.4.1.1, up to 8 module colors shall be used to encode metadata, except the first part of metadata in primary symbols, which shall be encoded in two-color mode.

•  $ N_{c} $  shall be encoded in two-color mode.

- In case of module color modes 1 and 2, corresponding to 4 and 8 module colors, the metadata shall be encoded using all available colors.

- In case of other module color modes, which contain more than 8 modules colors, only the colors available in color mode 2 shall be used to encode the metadata.

The encoded metadata bit stream shall be placed into the modules which are reserved in Section 4.6, following the placement order specified in Section 3.4.4. If the length of metadata is not an exact multiple of N, where N is the number of bits a metadata module represents, up to N-1 padding bits (all zeros) shall be appended to the metadata bit stream to fill up the final used module.

<!-- page: 47 -->

# 5 User Guidelines

## 5.1 Dimensions

JAB Code symbols (both primary and secondary symbols) shall conform to the following dimensions:

X dimension: the width of a module shall be specified by the application, taking into account the technologies used to produce and scan the symbol;

Y dimension: the height of a module shall be equal to the X dimension.

No limit is placed on the module size in this specification. However, all modules in the symbols of a JAB Code shall be of the same size.

## 5.2 User selection of module color

In JAB Code, eight module color modes are specified, which allow a symbol to contain up to 256 different module colors. Using more module colors in a symbol allows higher data capacity, but it also puts higher requirements upon the technologies used to produce and read the symbol. The selection of module colors should be determined in relation to:

• the required data payload according to the application requirements;

• the expected symbol size according to the application requirements;

• the capability of the technologies used to produce and scan the symbol.

See Annex F for guidelines for module color specifications.

## 5.3 User selection of error correction level

An appropriate error correction level should be defined by the user according to the application requirements. As specified in Section 3.4.1.4, JAB Code allows customizable error correction levels. For a given message length, a higher level of error correction will lead to some increase in symbol size. The recommended error correction level for normal use should be enforced as the default level in the encoder and decoder.

If the symbol size is fixed in the application regardless of the message length, the highest possible error correction level shall be used, with which the whole encoded data can be hold by the symbol, in order to achieve the best robustness.

## 5.4 User selection of symbol and code shape

JAB Code allows square, rectangle symbols and arbitrary code shapes by symbol cascading. The user should define the appropriate symbol shape and code structure to suit the application requirements.

The symbol shape should be determined by the shape of the space to place the symbol. In case of non-square placing space, rectangle symbols can be used to accommodate more data than square symbols by making the most of the available space.

With the same symbol size, secondary symbols may accommodate more data than primary symbols, as they have lower overhead thanks to absence of finder patterns and shorter metadata. However, symbol cascading increases the reading complexity of JAB Code and may consequently decrease decoding reliability. Therefore, symbol cascading should only be used in the following cases:

• the data message can not be accommodated by a single primary symbol;

<!-- page: 48 -->

- the available space to place the code has an irregular shape, which can not be fully utilized by a single square or rectangle symbol.

- small symbols (small side-version) are preferred due to the application requirements.

## 5.5 Guidelines for symbol print and scan

Any JAB Code application must be viewed as a total system solution. All the symbology encoding/decoding components (surface marker or printer, labels, readers) making up an application need to operate together as a system. A failure in any link of the chain, or a mismatch between them, could compromise the performance of the overall system.

While compliance with the specifications is one key to assuring overall system success, other considerations come into play which may influence performance as well. The following guidelines suggest some factors to keep in mind when specifying or implementing bar code systems:

- Select a print density which will yield tolerance values that can be achieved by the marking or printing technology being used. Ensure that the module dimension is an integer multiple of the print head pixel dimension.

- Choose a reader with a resolution suitable for the symbol density and quality produced by the printing technology.

- Ensure that the optical properties of the printed symbol are compatible with the wavelength of the scanner light source or sensor.

- Ensure that the lighting condition is consistent over the whole symbol when scanning the printed symbol.

- Verify symbol compliance in the final label or package configuration. Overlays, show-through, and curved or irregular surfaces can all affect symbol readability.

<!-- page: 49 -->

# 6 Reference decode algorithm

This reference decode algorithm finds the symbols in an image and decodes them. This algorithm may be used by practical reader implementations.

## 6.1 Decoding procedure overview

Decoding JAB Code from a captured image involves the following steps:

1. Preprocess the image which contains a JAB Code. When necessary, the captured image containing the symbols should be denoised to remove isolated pixels which have colors greatly differing from their neighbors.

2. Locate the primary symbol within the image by finding the finder patterns.

3. Decode the metadata of primary symbol and determine the code parameters, including module color mode, side-versions, error correction parameters, mask pattern reference and docking positions of secondary symbols.

4. Locate the alignment patterns and establish the sampling grid.

5. Extract and construct the color palettes.

6. Decode the data modules by determining their color index in the color palette.

7. Release the data masking using the mask pattern corresponding to the decoded mask pattern reference.

8. Deinterleave the data stream.

9. Detect and correct errors in the data stream.

10. Decode the data stream into the original message in accordance with the encoding modes in use.

11. If exist, locate the secondary symbols docked to the primary symbol and decode the metadata and the data stream in the secondary symbols.

12. If exist, locate and decode further docked secondary symbols recursively, according to the symbol decoding order.

## 6.2 Locating the finder patterns

The four finder patterns in JAB Code, Finder Pattern UL, Finder Pattern UR, Finder Pattern LR and Finder Pattern LL, consist of five layers with a core module in unique color, located at the four corners of the primary symbol as described in Section 3.3.6. All of them have a distinct characteristic which may make them easy to be identified in the image: layer widths in each finder pattern form a pC1-C2-C1-C2-qC1 sequence, where C1 and C2 represent the layer colors and the relative widths of each layer are p:1:1:1:q in all scanlines running through the center of the core module. In this reference algorithm, the tolerance for each of these widths is 50%, corresponding to a range of 0.5 to 1.5).

When a candidate scanline with the above-mentioned characteristic is detected, note the position A where the scanline intersects the border between the first and the second layer and the position B where the scanline intersects the border between the fourth layer and the fifth layer, as shown in Figure 19. Repeat this by scanning the adjacent pixel lines in the image until all pixel lines crossing the core module in the horizontal direction have been identified.

Apply the last step on pixel columns to identify the pixel lines crossing the core module in the vertical direction. Locate the center of the finder pattern by finding the midpoint between A and B in horizontal

<!-- page: 50 -->

direction and between C and D in vertical direction, which is shown as point E in Figure 19. The orientation of the finder pattern can be determined by repeating the line scanning step in diagonal directions.

All of the four finder patterns can be located by repeating these steps. After all finder patterns are located, identify the type of each finder pattern by the detected core module color C1. Subsequently, determine the rotational orientation of the symbol and possible mirroring by analyzing the coordinates of the four finder patterns.

The horizontal and vertical module size in each finder pattern can be calculated by the distance between A and B as below.

$$
\mathrm{M} _ {\mathrm{x}} = \mathrm{d} _ {\mathrm{AB}} / 3
$$

$$
\mathrm{M} _ {\mathrm{Y}} = \mathrm{d} _ {\mathrm{CD}} / 3
$$

![Figure](images/image_000023_5131f261e35e9136.png)

## 6.3 Decoding the metadata

After the finder patterns are identified, find the guide lines AB, CD, EF and GH, which pass through the centers of the core modules of the four finder patterns as shown in Figure 20. The guide lines AB and CD are perpendicular to EF and GH.

The sampling grid for each module center in the reserved metadata area around the finder patterns can be determined based on the lines parallel to the guide lines, the central coordinates of each finder pattern and the module size  $ M_{x} $  and  $ M_{y} $  of each finder pattern.

The modules that encode the metadata Part I shall be first decoded which are located at the reserved positions as defined in Section 3.4.4. These modules are encoded in two-color mode as described in Section 3.4.1.1. The modules with lower luminance are decoded as dark modules, representing binary zero, and the modules with higher luminance are decoded as light modules, representing binary one. Detect and correct errors in the extracted 6-bit metadata to get the module color mode  $ N_{c} $ .

After the used module color mode is identified, the reference colors used for metadata can be sampled in the same way as metadata at the predefined positions. In this step, up to 8 colors in the color palette shall be decoded. Based on the sampled reference colors, decode other parts of the metadata step by step as defined

<!-- page: 51 -->

in Section 3.4.1 to determine the code parameters, including the side-versions, the error correction parameters, the masking pattern reference and the docking positions of secondary symbols.

![Figure](images/image_000024_7f025df2ccb50c78.png)

## 6.4 Locating the alignment patterns and establishing the sampling grid

For Side-Version 6 or larger symbols, determine the provisional central coordinate of each alignment pattern, Alignment Pattern X0 or X1, from the coordinates defined in Table 2, based on the central coordinate of each finder pattern, the module size and the lines parallel to the guide lines AB, CD, EF and GH, i.e. the lines A1B1, A2B2, C1D1, E1F1, E2F2 and G1H1 as shown in Figure 21. Scan the pixel lines around the provisional central coordinate to find the actual central coordinate of each alignment pattern.

The sampling grid for each area surrounded by four alignment patterns in the symbol can be determined based on the central coordinates of the four alignment patterns, the lines parallel to the guide lines connecting the alignment pattern centers and the average module size. The average module size can be calculated by the center-to-center distance of the alignment patterns and the number of modules between the alignment pattern centers as defined in Table 2. Thus, the sampling grind can be established with lines equidistantly spaced between the centers of the alignment patterns. In the areas at the four corners of the symbol, one alignment pattern shall be replaced by the finder pattern at the corresponding coordinate to determine the sampling grid.

For the symbols with side-version less than 6, in which there exists no alignment pattern, the sampling grid is established solely based on the centers of the four finder patterns and the lines parallel to the guide lines AB, CD, EF and GH.

<!-- page: 52 -->

![Figure](images/image_000025_c158b77f8fccde27.png)

# 6.5 Constructing the color palettes

After the sampling grid is established, the modules which encode the reference colors can be sampled to obtain the reference colors. For each reference color module located at the reserved positions as defined in Section 3.4.4, sample an area of  $ 3 \times 3 $  image pixels centered on the intersection of the grid lines and store the sampled color into the corresponding color palette. Repeat this step until the two embedded color palettes are assembled.

For symbols that contain more than 8 module colors, rearrange the color entries in the two assembled color palettes to obtain the original color palette. For symbols that contain more than 64 module colors, after entry rearrangement, interpolate the assembled palettes to restore the absent reference colors and obtain the original full-size color palettes. Refer to Annex F for the specification of color palette interpolation and construction.

# 6.6 Decoding the data message

First, based on the sampling grids, sample an area of  $ 3 \times 3 $  image pixels centered on each intersection of the grid lines and determine the color of the module based on the nearest color palette in the symbol. Map the module color into the corresponding bit string according to its index in the color palette.

<!-- page: 53 -->

Second, based on the decoded mark reference from the metadata, apply the used masking pattern to the decoded data modules to release the data masking and restore the original encoded bit strings. Sequentially assemble the bit string of each data module to get the data stream. Subsequently deinterleave the data stream to obtain the encoded data in the original sequence.

Third, based on the decoded error correction parameters from the metadata, detect errors in the data stream and correct them if there exist errors using the LDPC decoder.

Finally, decode the data message into the original message in accordance with the encoding mode in use, as described in Section 4.3.

## 6.7 Locating and decoding secondary symbols

Based on the decoded metadata, if there exist secondary symbols docked to the primary symbol, locate and decode them according to the symbol decoding order defined in Section 3.5.2.

1. Determine the provisional central coordinates of the two Alignment Pattern U or Alignment L close to the docking side of the primary symbol based on the central coordinates of the two finder patterns at the docking side, the corresponding guide lines and the distance between the two finder patterns and the two adjacent alignment patterns in the secondary symbol which is fixed at 7 modules. For horizontally docked secondary symbols, the two Alignment Pattern U or L are located on the extension lines of AB and CD. For vertically docked secondary symbols, they are located on the extension lines of EF and GH. Scan the pixel lines around the provisional central coordinate to find the actual central coordinate of each alignment pattern.

2. Determine the sampling grid for the metadata and the color palette in the secondary symbol based on the central coordinates of the two finder patterns and the detected alignment patterns, the lines parallel to the guide lines connecting the finder pattern and alignment pattern centers and the side-version of the docking side.

3. Sample the modules for the reference colors used for secondary symbol metadata at the reserved positions as defined in Section 3.4.4. Decode the metadata in the secondary symbol at the reserved positions step by step as defined in Section 3.4.2 to determine the secondary symbol parameters, including the side-version of the other side, the error correction parameters and the docking positions of further secondary symbols.

4. Determine the provisional central coordinates of the other two Alignment Pattern U or Alignment L far from the docking side based on the central coordinates of the two detected Alignment Pattern U or L, the extension lines of the guide lines connecting the finder patterns at the docking side and the adjacent Alignment Pattern U or L and the side-version of the non-docking side of the secondary symbol. Scan the pixel lines around the provisional central coordinate to find the actual central coordinate of each alignment pattern.

5. Locate the other alignment patterns, Alignment Pattern X0 and X1, if exist, establish the sampling grid, construct the color palettes and decode the data in the same way as the primary symbol.

Repeat step 1-5 until all the secondary symbols docked to the primary symbol are decoded. If there exist further docked symbols to the decoded secondary symbols, locate and decode all the symbols recursively according to the decoding order defined in Section 3.5.2.

<!-- page: 54 -->

# Annex A: Error detection and correction

## A.1 Error encoding

The Low-Density Parity Check Code (LDPC) shall be used for error correction. The parity check matrix  $ H_{P_{n}}(C^{T}|I)\in(K \times P_{g}) $  in systematic form for each length of the message length  $ P_{n} $  is defined by the three parameter  $ w_{c} $  and  $ w_{r} $  and K. The parameter  $ w_{c} $  describes the number of '1's in each column and  $ w_{r} $  the number of '1's in each rows. With  $ w_{c} $  and  $ w_{r} $  the rate R of the code is determinable with  $ R=1-w_{c}/w_{r} $ . One way to generate the matrix H is to randomly fill the columns with  $ w_{c} $ '1's such that  $ w_{r} $  holds and it comprise the identity matrix I. It is recommended to select  $ w_{c}\geq3 $  and  $ w_{r}\geq w_{c}+1 $ .

The generator matrix  $  G_{P_{0}}(I|C) \in (P_{n} \times P_{g})  $  is obtained by the matrix H and only shown for the first two metadata length. The Codeword c is obtained by matrix multiplication in the  $  \mathrm{GF}(2)  $   $ c = m \otimes G $ .

### Example:

Given the parameters  $ w_{c}=3, w_{r}=6, K=5 $ , the message  $ m=\begin{bmatrix}1 & 0 & 1 & 0 & 1\end{bmatrix} $ , the generated matrix H and G are as follows:

$$
H _ {5} = \left[ \begin{array}{c c c c c c c c c} 1 & 0 & 1 & 1 & 0 & 1 & 0 & 0 & 0 & 0 \\ 1 & 1 & 0 & 0 & 1 & 0 & 1 & 0 & 0 & 0 \\ 0 & 1 & 1 & 1 & 0 & 0 & 0 & 1 & 0 & 0 \\ 0 & 1 & 1 & 0 & 1 & 0 & 0 & 0 & 1 & 0 \\ 1 & 0 & 0 & 1 & 1 & 0 & 0 & 0 & 0 & 1 \end{array} \right] \rightarrow G _ {5} = \left[ \begin{array}{c c c c c c c c c} 1 & 0 & 0 & 0 & 0 & 1 & 1 & 0 & 1 & 0 \\ 0 & 1 & 0 & 0 & 0 & 1 & 0 & 1 & 0 & 1 \\ 0 & 0 & 1 & 0 & 0 & 0 & 1 & 1 & 0 & 1 \\ 0 & 0 & 0 & 1 & 0 & 0 & 1 & 1 & 1 & 0 \\ 0 & 0 & 0 & 0 & 1 & 1 & 0 & 0 & 1 & 1 \end{array} \right]
$$

The final codeword is obtained by  $ c=m\otimes G=\begin{bmatrix}1&0&1&0&1&0&0&1&0&0\end{bmatrix} $ .

### A.2.1 Error detection and correction with soft decision

The error correction for the metadata in JAB Code shall be computed using iterative Log Likelihood decoding algorithm for binary LDPC Codes. After releasing the masking the error correction shall be performed.

The Log Likelihood decoding requires the matrix  $ H_{p_{n}}(C^{T}|I)\in(K\times P_{g}) $  used for encoding, the received codeword r (after releasing the masking) and the maximum number of iterations L.

The minimal Hamming distance  $ d_{min} $  induced by the used H matrix gives the number of detectable errors and  $ \left|\left(d_{min}-1\right)/2\right| $  the number of correctable errors.

The decoding algorithm requires initializing the parameter  $ \eta_{u,v}^{[0]}=0 $  for all  $ (u,v) $  with  $ H(u,v)=1 $ ,  $ \lambda_{v}^{[0]}=r_{v} $  and the loop counter l=1.

For each  $ (u,v) $  with  $ H(u,v)=1 $  the algorithm computes  $ \eta_{u,v}^{[l]}=-2\tanh^{-1}\left(\prod_{j\in V_{u,v}}\tanh\left(\frac{-\lambda_{j}^{[l-1]}-\eta_{u,j}^{[l-1]}}{2}\right)\right) $  and  $ \lambda_{v}^{[l]}=r_{v}+\sum_{u\in U_{v}}\eta_{u,v}^{[l]} $ . The algorithm makes a tentative decision with  $ \hat{c}_{v}=1 $  if  $ \lambda_{v}^{[l]}>0 $ , else  $ \hat{c}_{v}=0 $ .

<!-- page: 55 -->

If  $ \hat{H}\hat{c}=0 $ , the algorithm found the correct codeword, else the algorithm update the loop counter l,  $ \eta_{u,v}^{[l]} $  and  $ \lambda_{v}^{[l]} $  as long as l<L. If l=L and  $ \hat{H}\hat{c}\neq0 $  the decoder declares a decoding failure and stops. It is recommended to use L=25.

## Example:

Use matrix H from Annex A.1. Received vector  $ \lambda^{[0]} $  is:

$$
\lambda^ {[ 0 ]} = \left[ \begin{array}{c c c c c c c c c} 1. 2 & - 1. 1 & 1. 3 & - 1. 5 & 1. 9 & 0. 2 & - 1. 5 & - 0. 0 8 & - 1. 7 & - 1. 3 \end{array} \right]
$$

$$
\eta^ {[ 1 ]} = \left[ \begin{array}{c c c c c c c c c} - 0. 2 1 & - 0. 1 7 & - 0. 1 9 & 0 & 0 & 0. 1 6 & - 0. 1 8 & 0 & 0 & 0. 2 2 \\ 0. 0 2 7 & 0 & 0. 0 2 4 & 0 & - 0. 1 5 & - 0. 0 2 & 0 & - 0. 0 2 6 & 0. 0 3 & 0 \\ 0 & 0 & - 0. 0 0 1 3 & - 0. 0 2 1 & 0. 0 0 8 3 & 0 & - 0. 0 0 1 3 & 0 & - 0. 0 0 1 7 & 0. 0 0 1 6 \\ 0 & - 0. 0 0 1 8 & 0 & - 0. 0 3 & 0. 0 1 2 & 0. 0 0 1 6 & 0 & 0. 0 0 2 1 & 0 & 0. 0 0 2 3 \\ 0. 0 1 & 0. 0 0 8 3 & 0 & 0. 1 4 & 0 & 0 & 0. 0 0 8 8 & - 0. 0 0 9 7 & 0. 0 1 1 & 0 \end{array} \right]
$$

and

$$
\hat {\lambda} ^ {[ 1 ]} = \left[ \begin{array}{l l l l l l l l l} 1. 4 & - 1. 1 & 1. 3 & - 1. 7 & 2 & 0. 0 7 2 & - 1. 6 & 0. 0 1 1 & - 1. 8 - 1. 4 \end{array} \right]
$$

$$
\hat {c} = \left[ \begin{array}{c c c c c c c c c} 1 & 0 & 1 & 0 & 1 & 1 & 0 & 1 & 0 & 0 \end{array} \right], H \hat {c} \neq 0
$$

One further iteration brings the decoder to the result such that  $ \hat{H}\hat{c}=0 $ .

## A.2.2 Error detection and correction with hard decision

The error correction for the message data in JAB Code shall be computed using hard decision decoding algorithm for binary LDPC Codes. After releasing the masking the error correction shall be performed.

The decoding algorithm requires initializing the parameter  $ \eta_{u,v}^{[0]}=0 $  for all  $ (u,v) $  with  $ H(u,v)=1 $ ,  $ \lambda_{v}^{[0]}=0 $  and the loop counter l=1.

For each  $ (u,v) $  with  $ H(u,v)=1 $  the algorithm computes  $ \eta_{u,v}^{[l]}=\left(\hat{C}\wedge\eta_{u,j}^{[l-1]}\right) $  for  $ j\in V_{u,v} $  and  $ \lambda_{v}^{[l]}=\sum_{u\in U_{v}}\eta_{u,v}^{[l]} $ . The algorithm flip those bits with the maximum  $ \lambda_{v}^{[l]}>0 $  in each iteration step l.

If  $ \hat{H}\hat{c}=0 $ , the algorithm found the correct codeword, else the algorithm update the loop counter l,  $ \eta_{u,v}^{[l]} $  and  $ \lambda_{v}^{[l]} $  as long as l<L. If l=L and  $ \hat{H}\hat{c}\neq0 $  the decoder declares a decoding failure and stops. It is recommended to use L=25.

<!-- page: 56 -->

## Annex B: Matrix generation for metadata

The Low-Density Parity Check Code (LDPC) shall be used for error correction of metadata. The parity check matrix  $ H_{P_{n}}(C^{T}|I)\in(K\times P_{g}) $  in is generated with  $ P_{n} $  as the metadata length. The generator matrix  $ G_{P_{n}}(I|C)\in(P_{n}\times P_{g}) $  is obtained by the matrix H and only shown for the first two metadata length. The Codeword c is obtained by matrix multiplication in the GF(2)  $ c=m\otimes G $  (see Annex A). The algorithm shall create the matrix H as follows:

1. Set  $ w_{c} = 2 $  if the metadata length is shorter than 36 bits, else  $ w_{c} = 3 $ .

2. Set the number of '1' in each row of matrix H to:  $ |C \times K / w_{c} + 3| / K $ .

3. The '1's in each row shall be equal distributed. Matrix H will be obtained by using the interleaving algorithm listed in Annex E to specify the position of the '1's in each row of the matrix.

<!-- page: 57 -->

# Annex C: JAB Code symbol encoding example

For instance the message “JAB Code 2016!” shall be encoded into the JAB Code symbol.

## C.1 Creating the message bit stream

The characters are taken one after each other and processed according to Annex D. The output is shown in Table 22:

Table 22: Message encoding for "JAB Code 2016!"

<table><tr><td>Input Message</td><td>Encoding mode</td><td>Value</td><td>Binary Stream</td></tr><tr><td>J</td><td>Uppercase</td><td>10</td><td>01010</td></tr><tr><td>A</td><td>Uppercase</td><td>1</td><td>00001</td></tr><tr><td>B</td><td>Uppercase</td><td>2</td><td>00010</td></tr><tr><td>SP</td><td>Uppercase</td><td>0</td><td>00000</td></tr><tr><td>C</td><td>Uppercase</td><td>3</td><td>00011</td></tr><tr><td>L/L</td><td>Uppercase</td><td>28</td><td>11100</td></tr><tr><td>o</td><td>Lowercase</td><td>15</td><td>01111</td></tr><tr><td>d</td><td>Lowercase</td><td>4</td><td>00100</td></tr><tr><td>e</td><td>Lowercase</td><td>5</td><td>00101</td></tr><tr><td>N/L</td><td>Lowercase</td><td>29</td><td>11101</td></tr><tr><td>SP</td><td>Numeric</td><td>0</td><td>0000</td></tr><tr><td>2</td><td>Numeric</td><td>3</td><td>0011</td></tr><tr><td>0</td><td>Numeric</td><td>1</td><td>0001</td></tr><tr><td>1</td><td>Numeric</td><td>2</td><td>0010</td></tr><tr><td>6</td><td>Numeric</td><td>5</td><td>0101</td></tr><tr><td>P/S</td><td>Numeric</td><td>13</td><td>1101</td></tr><tr><td>!</td><td>Punctuation</td><td>0</td><td>0000</td></tr></table>

## C.2 Selecting symbol

The resulting binary message length is 78 bits. Using the default error correction level 2 and 8 colors the metadata length is 10 modules. The gross message length  $ P_{g} $  and the required error correction bits K are obtained according to Section 4.4.1,  $ P_{g}=182 $  and K=104. According to Table 1 the symbol Side-Version 1 is selected with the side size 21. According to Section 4.4.2 and 4.4.3 the stuffing bits and the error correction bits are added. Afterward the interleaving for the Side-Version 1 is applied according to Section 4.5 and the masking according to Section 4.8.

## C.3 Assembling the Metadata

The metadata are selected according to Section 3.4.1. The first part of the metadata is 010 and encoded separately by LDPC according to Annex B and requires 6 modules. Part II of the metadata is SS=0, VF=00,

<!-- page: 58 -->

MSK=000 and SF=0, together 0000000. Part II is also encoded into 14 bits according Annex B. Part III is V=00, E=0010100101 and encoded according Annex B. After encoding the length of part III is 24 bits. Part II and Part III together require 13 modules.

# C.4 Assembling the Symbol

The assembled symbol is shown in Figure 22.

![Figure](images/image_000026_44022c71f73e7151.png)

<!-- page: 59 -->

# Annex D: Optimization of bit stream length

As described in Section 4.3, JAB Code offers various encoding modes. The modes differs in the number of required bits to represent given data characters. Since there is an overlap between the character sets of the modes, it is necessary to choose the most appropriate mode to encode this data in the shortest sequence of bits possible. The algorithm described in the following processes the input data characters one after each other and output a trellis graph. After the last character is processed, the shortest sequence is known.

First some tables are set up to show the length of bits required to latch or shift from one mode to another. The seven encoding modes are abbreviated by:

<table><tr><td>Encoding Mode</td><td>Abbreviation</td><td>Character Size in Bit per Character</td></tr><tr><td>Uppercase</td><td>U</td><td>5</td></tr><tr><td>Lowercase</td><td>L</td><td>5</td></tr><tr><td>Numeric</td><td>N</td><td>4</td></tr><tr><td>Punctuation</td><td>P</td><td>4</td></tr><tr><td>Mixed</td><td>M</td><td>5</td></tr><tr><td>Alphanumeric</td><td>A</td><td>6</td></tr><tr><td>Byte</td><td>B</td><td>8</td></tr></table>

The following table present the length of bits required to shift from one to another mode, where  $ 10^{6} $  indicates a not possible shift.

<table><tr><td>To From</td><td>U</td><td>L</td><td>N</td><td>P</td><td>M</td><td>A</td><td>B</td></tr><tr><td>U</td><td>\( 10^6 \)</td><td>\( 10^6 \)</td><td>\( 10^6 \)</td><td>5</td><td>7</td><td>\( 10^6 \)</td><td>11</td></tr><tr><td>L</td><td>5</td><td>\( 10^6 \)</td><td>7</td><td>5</td><td>7</td><td>\( 10^6 \)</td><td>11</td></tr><tr><td>N</td><td>6</td><td>\( 10^6 \)</td><td>\( 10^6 \)</td><td>4</td><td>6</td><td>\( 10^6 \)</td><td>10</td></tr><tr><td>P</td><td>0</td><td>0</td><td>0</td><td>\( 10^6 \)</td><td>\( 10^6 \)</td><td>0</td><td>\( 10^6 \)</td></tr><tr><td>M</td><td>0</td><td>0</td><td>0</td><td>\( 10^6 \)</td><td>\( 10^6 \)</td><td>0</td><td>\( 10^5 \)</td></tr><tr><td>A</td><td>\( 10^6 \)</td><td>\( 10^6 \)</td><td>\( 10^6 \)</td><td>8</td><td>8</td><td>\( 10^6 \)</td><td>12</td></tr><tr><td>B</td><td>0</td><td>0</td><td>0</td><td>\( 10^6 \)</td><td>\( 10^6 \)</td><td>0</td><td>\( 10^6 \)</td></tr></table>

The following table present the length of bits required to latch from one to another mode, where  $ 10^{6} $  indicates a not possible latch.

<!-- page: 60 -->

<table><tr><td>From\To</td><td>U</td><td>L</td><td>N</td><td>P</td><td>M</td><td>A</td><td>B</td></tr><tr><td>U</td><td>0</td><td>5</td><td>5</td><td>\( 10^6 \)</td><td>\( 10^6 \)</td><td>5</td><td>\( 10^6 \)</td></tr><tr><td>L</td><td>7</td><td>0</td><td>5</td><td>\( 10^6 \)</td><td>\( 10^6 \)</td><td>5</td><td>\( 10^6 \)</td></tr><tr><td>N</td><td>4</td><td>6</td><td>0</td><td>\( 10^6 \)</td><td>\( 10^6 \)</td><td>\( 10^6 \)</td><td>\( 10^6 \)</td></tr><tr><td>P</td><td>\( 10^6 \)</td><td>\( 10^6 \)</td><td>\( 10^6 \)</td><td>\( 10^6 \)</td><td>\( 10^6 \)</td><td>10</td><td>\( 10^6 \)</td></tr><tr><td>M</td><td>\( 10^6 \)</td><td>\( 10^6 \)</td><td>\( 10^6 \)</td><td>\( 10^6 \)</td><td>$ 10^6 \)</td><td>$ 10^6 \)</td><td>$ 10^6 \)</td></tr><tr><td>A</td><td>8</td><td>\( 10^6 \)</td><td>\( 10^6 \)</td><td>\( 10^6 \)</td><td>0</td><td>0</td><td>\( 10^6 \)</td></tr><tr><td>B</td><td>\( 10^6 \)</td><td>\( 10^6 \)</td><td>\( 10^6 \)</td><td>\( 10^6 \)</td><td>\( 10^6 \)</td><td>0</td><td>0</td></tr></table>

To optimize the bit stream length the algorithm use four variables. One variable with 14 integers CharSize:[EncodingMode(Latch), EncodingMode(Shift)] for each character and set the character size according to the first table in this Annex if the character is encoded by the appropriate encoding mode (See Table 12), otherwise set the value to $10^{6}$. A further variable SwitchMode contain all the bit length to latch or switch from one into another mode (see the second and third table of this Annex). The third variable contains also 14 integer values and hold the information of the current binary sequence length CurrSeqLen[EncodingMode(Latch), EncodingMode(Shift)]. The fourth variable is 14-character long for each character and keep the information about the previous mode PrevMode, which induce the shortest length for each mode.

Step 1. Initialize CharSize $ _{0} $ [0 10 $ ^{6} $ 10 $ ^{6} $ 10 $ ^{6} $ 10 $ ^{6} $ 10 $ ^{6} $ 0 10 $ ^{6} $ 10 $ ^{6} $ 10 $ ^{6} $ 10 $ ^{6} $ 10 $ ^{6}] $ because the initial mode is the Uppercase mode.

Step 2. Accept the first character.

Step 3. Set CurrSeqLen to the number of bits required to encode this character according to the encoding mode.

Step 4. Use the CharSize $ _{c} $ and SwitchMode variable to update the CurrSeqLen variable with the minimum length. Set the previous mode which induce the shortest length to PrevMode.

Step 5. Accept the next character and move on with Step 3 while no character remains.

Step 6. The shortest path through the trellis graph is known by picking the smallest number in CurrSeqLen and go the whole graph back by means of PrevMode. Set all unused values in CharSize $ _{c} $ to 10 $ ^{6} $ .

<!-- page: 61 -->

# Annex E: Interleaving algorithm

The following in-place random permutation algorithm is used to interleave a bit sequence in JAB Code.

Denote a bit sequence as  $ S=\{b_{0}, b_{1}, b_{2}, \ldots, b_{N-1}\} $  containing N bits.

1. Give an initial seed for the random number generator.

2. Set the variable L=N.

3. Generate a random number R between 0 and L-1.

4. Swap the bit  $ b_{R} $  at index R and the bit  $ b_{L-1} $  at index L-1.

5. Update L=L-1.

6. Repeat the steps 3-5 until L=0.

The following C routine is used to generate random numbers in step 3.

#include <inttypes.h>
uint32_t temper(uint32_t x)
{
    x ^= x>>11;
    x ^= x<<7 & 0x9D2C5680;
    x ^= x<<15 & 0xEFC60000;
    x ^= x>>18;
    return x;
}
uint32_t lcg64_temper(uint64_t* seed)
{
    *seed = 6364136223846793005ULL * *seed + 1;
    return temper(*seed >> 32);
}

<!-- page: 62 -->

# Annex F: Guidelines for module color selection and color palette construction

## F.1 Module color selection

JAB Code supports eight color modes and up to 256 module colors are allowed to use in a symbol. In order to optimize the decoding of JAB Code, the used colors shall be so distinguishable as possible. Therefore, the used colors shall keep a distance from each other in the RGB color space cube as shown in Figure 23.

(a) In case of 4-color mode, blue, green, magenta and yellow shall be used.

(b) In case of 8-color mode, each color channel of R, G and B takes two values, 0 and 255, which will generate the 8 colors at the vertexes of the cube, i.e. black, blue, green, cyan, red, magenta, yellow and white. These 8 colors are included in all the following color modes.

(c) In case of 16-color mode, the color channel R takes 4 values, 0, 85, 170 and 255, and the channel G and B take two values, 0 and 255, which will totally generate 16 colors as listed in Table 23.

(d) In case of 32-color mode, the color channel R and G take four values, 0, 85, 170 and 255, and the color channel B takes two values, 0 and 255, which will totally generate 32 colors.

(e) In case of 64-color mode, each color channel of R, G and B takes four values, 0, 85, 170 and 255, which will totally generate 64 colors.

(f) In case of 128-color mode, the color channel R takes eight values, 0, 36, 73, 109, 146, 182, 219 and 255, and the color channel G and B take four values, 0, 85, 170 and 255, which will totally generate 128 colors.

(g) In case of 256-color-mode, the color channel R and G take eight values, 0, 36, 73, 109, 146, 182, 219 and 255, and the color channel B takes four values, 0, 85, 170 and 255, which will totally generate 256 colors.

![Figure](images/image_000027_3c9af57c8fe6abef.png)

<!-- page: 63 -->

Table 23: Used colors in 16-color mode

<table><tr><td>Color index</td><td>R</td><td>G</td><td>B</td><td>Binary bits</td></tr><tr><td>0</td><td>0</td><td>0</td><td>0</td><td>0000</td></tr><tr><td>1</td><td>0</td><td>0</td><td>255</td><td>0001</td></tr><tr><td>2</td><td>0</td><td>255</td><td>0</td><td>0010</td></tr><tr><td>3</td><td>0</td><td>255</td><td>255</td><td>0011</td></tr><tr><td>4</td><td>85</td><td>0</td><td>0</td><td>0100</td></tr><tr><td>5</td><td>85</td><td>0</td><td>255</td><td>0101</td></tr><tr><td>6</td><td>85</td><td>255</td><td>0</td><td>0110</td></tr><tr><td>7</td><td>85</td><td>255</td><td>255</td><td>0111</td></tr><tr><td>8</td><td>170</td><td>0</td><td>0</td><td>1000</td></tr><tr><td>9</td><td>170</td><td>0</td><td>255</td><td>1001</td></tr><tr><td>10</td><td>170</td><td>255</td><td>0</td><td>1010</td></tr><tr><td>11</td><td>170</td><td>255</td><td>255</td><td>1011</td></tr><tr><td>12</td><td>255</td><td>0</td><td>0</td><td>1100</td></tr><tr><td>13</td><td>255</td><td>0</td><td>255</td><td>1101</td></tr><tr><td>14</td><td>255</td><td>255</td><td>0</td><td>1110</td></tr><tr><td>15</td><td>255</td><td>255</td><td>255</td><td>1111</td></tr></table>

# F.2 Construction of the embedded color palette in the symbol

In either primary and secondary symbols, there are 128 modules reserved for two color palettes. Therefore, each color palette can contain up to 64 colors.

(a) In case of 4-color to 64-color modes, all available colors shall be included in the embedded color palettes.

(b) In case of 128-color mode, the colors whose R channel values are 0, 73, 182 or 255 shall be included in the embedded color palettes.

(c) In case of 256-color mode, the colors whose R and G channel values are 0, 73, 182 or 255 shall be included in the embedded color palettes.

In symbols containing more than 8 colors, the metadata are encoded using only the 8 colors available in the 8-color mode, namely the 8 colors at the vertexes of the RGB color cube. In order to enable metadata decoding in early decoding steps, in which only the first part of the color palette is decoded, the color entries in the embedded color palette containing more than 8 colors shall be rearranged. The 8 colors at the vertexes shall be always moved to the first 8 entries, followed by the other selected colors in their original sequence.

In the symbol decoding, the extracted color palettes shall be first inversely arranged into their original sequence. For symbols containing 128 and 256 colors, the original full-size color palette shall be reconstructed by interpolating each color channel of the colors in the extracted color palettes. For example, the colors whose original R channel value is 36 shall be restored by interpolating the colors whose original R channel value is 0 and 73.
