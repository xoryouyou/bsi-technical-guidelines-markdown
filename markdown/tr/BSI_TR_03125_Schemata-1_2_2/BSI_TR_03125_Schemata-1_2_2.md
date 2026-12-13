---
source: "tr/BSI_TR_03125_Schemata-1_2_2.pdf"
doc: "BSI_TR_03125_Schemata-1_2_2"
pages: 5
sha256: "74569777e63350fc874c5f2ae3d9a777a647141be2ca618c3112e6690f5b6a7d"
converter: "baidu/Unlimited-OCR-2 (transformers 4.57.1, revision 5632329a32e1)"
figures: 4
converted: 2026-12-06
---

## Inhaltsverzeichnis

- [1 Änderungen gegenüber TR-ESOR V 1.2](#1-nderungen-gegen-ber-tr-esor-v-1-2)
- [2 Hinweis zum Punkt 5.](#2-hinweis-zum-punkt-5)

<!-- page: 0 -->

# Standalone Schemata: TR-ESOR V 1.2.2 (+xmlmime)

Datum: 04.07.2019

Version: 1.2.2

Status: Final

## 1 Änderungen gegenüber TR-ESOR V 1.2

Es haben sich folgende Änderungen am XML-Schema gegenüber der Version 1.2 der TR-ESOR ergeben:

<table><tr><td>1</td><td>tr-esor-interfaces-v1.2.xsd → tr-esor-interfaces-v1.2+xmlmime.xsd</td></tr><tr><td colspan="2"></td></tr><tr><td>2</td><td>tr-esor-S-4-v1.2.wsdl → tr-esor-S-4-v1.2+xmlmime.wsdl</td></tr></table>

<!-- page: 1 -->

![Figure](images/image_000000_bb9690ffde43bcbc.png)

<!-- page: 2 -->

![Figure](images/image_000001_7109e1582acc58df.png)

![Figure](images/image_000002_51c955d4e71f51ee.png)

<!-- page: 3 -->

![Figure](images/image_000003_160680350a6a0d91.png)

<!-- page: 4 -->

```sql
96: <xs:element name="metaDataObject" type="xaip:metaDataObjectType"/>
97: <xs:complexType name="metaDataObjectType">
98: <xs:complexContent>
99: <xs:extension base="xs:anyType">
100: <xs:attribute name="metaDataID" type="xs:ID" use="required"/>
101: <xs:attribute name="dataObjectID" type="xs:IDREF" use="required"/>
102: <xs:attribute name="category" type="xs:string"/>
103: <xs:attribute name="classification" type="xs:string"/>
104: <xs:attribute name="type" type="xs:string"/>
105: </xs:extension>
106: </xs:complexContent>
107: </xs:complexType>
108: <xs:element name="dataObjectCheckSum" type="xaip:checkSumType"/>
```

```xml
96: <xs:element name="metaDataObject" type="xaip:metaDataObjectType"/>
97: <xs:complexType name="metaDataObjectType">
98: <xs:complexContent>
99: <xs:extension base="xs:anyType">
100: <xs:attribute name="metaDataID" type="xs:ID" use="required"/>
101: <xs:attribute name="dataObjectID" type="xs:IDREFS" use="required"/>
102: <xs:attribute name="category" type="xs:string"/>
103: <xs:attribute name="classification" type="xs:string"/>
104: <xs:attribute name="type" type="xs:string"/>
105: </xs:extension>
106: </xs:complexContent>
107: </xs:complexType>
108: <xs:element name="dataObjectCheckSum" type="xaip:checkSumType"/>
```

## 2 Hinweis zum Punkt 5.

Die Änderung des Typs des Attributes „dataObjectID“ von „xs:IDREF“ in „xs:IDREFS“ lässt die Gültigkeit der bereits bestehenden Instanzen von XAIP (bis die Version 1.2.1 von TR-ESOR) unberührt, daher wird als unkritisch angesehen.
