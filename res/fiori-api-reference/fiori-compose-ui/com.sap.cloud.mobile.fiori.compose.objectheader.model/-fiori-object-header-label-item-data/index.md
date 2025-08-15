//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.objectheader.model](../index.md)/[FioriObjectHeaderLabelItemData](index.md)

# FioriObjectHeaderLabelItemData

data class [FioriObjectHeaderLabelItemData](index.md)(val label: String, val icon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null, val isIconAtStart: Boolean = true, val labelColor: Color? = null)

Data content of a label item in [FioriObjectHeader](../../com.sap.cloud.mobile.fiori.compose.objectheader.ui/-fiori-object-header.md).

#### Parameters

JVM

| | |
|---|---|
| label | The text shown on the label item. |
| icon | A [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md) to define the icon of the label item. |
| isIconAtStart | Defines the position of icon. If true, the icon will be placed at the start of the label; else the icon will be placed at the end of the label. |
| labelColor | The color of the label text. If it is null, the default [FioriObjectHeaderColors.attributeColor](../../com.sap.cloud.mobile.fiori.compose.objectheader.ui/-fiori-object-header-colors/attribute-color.md) will be used. |

## Constructors

| | |
|---|---|
| [FioriObjectHeaderLabelItemData](-fiori-object-header-label-item-data.md) | [JVM]<br>constructor(label: String, icon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null, isIconAtStart: Boolean = true, labelColor: Color? = null) |

## Properties

| Name | Summary |
|---|---|
| [icon](icon.md) | [JVM]<br>val [icon](icon.md): [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null |
| [isIconAtStart](is-icon-at-start.md) | [JVM]<br>val [isIconAtStart](is-icon-at-start.md): Boolean = true |
| [label](label.md) | [JVM]<br>val [label](label.md): String |
| [labelColor](label-color.md) | [JVM]<br>val [labelColor](label-color.md): Color? = null |
