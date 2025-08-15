//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.labels.model](../index.md)/[FioriStatusInfoLabelData](index.md)

# FioriStatusInfoLabelData

data class [FioriStatusInfoLabelData](index.md)(val orientation: [FioriLayoutOrientation](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-layout-orientation/index.md) = FioriLayoutOrientation.Horizontal, val items: List&lt;[FioriLabelItemData](../-fiori-label-item-data/index.md)&gt;, val hasSeparator: Boolean = false, val separator: String? = null, val horizontalAlignment: Alignment.Horizontal? = null)

Data class for FioriStatusInfoLabel component

#### Parameters

JVM

| | |
|---|---|
| orientation | an enum determining the layout orientation of the labels, default is Horizontal. |
| items | a list of FioriStatusInfoLabelItemData objects that defines each label in the row or column. |
| hasSeparator | a Boolean value, default is false, determining if a separator should be displayed between labels in the row layout. No separator is displayed in column layout. |
| separator | an optional String value that can be used to customize the separator string used in the row layout. |
| horizontalAlignment | , optional Alignment.Horizontal, defining the horizontal alignment in Vertical orientation. |

## Constructors

| | |
|---|---|
| [FioriStatusInfoLabelData](-fiori-status-info-label-data.md) | [JVM]<br>constructor(orientation: [FioriLayoutOrientation](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-layout-orientation/index.md) = FioriLayoutOrientation.Horizontal, items: List&lt;[FioriLabelItemData](../-fiori-label-item-data/index.md)&gt;, hasSeparator: Boolean = false, separator: String? = null, horizontalAlignment: Alignment.Horizontal? = null) |

## Properties

| Name | Summary |
|---|---|
| [hasSeparator](has-separator.md) | [JVM]<br>val [hasSeparator](has-separator.md): Boolean = false |
| [horizontalAlignment](horizontal-alignment.md) | [JVM]<br>val [horizontalAlignment](horizontal-alignment.md): Alignment.Horizontal? = null |
| [items](items.md) | [JVM]<br>val [items](items.md): List&lt;[FioriLabelItemData](../-fiori-label-item-data/index.md)&gt; |
| [orientation](orientation.md) | [JVM]<br>val [orientation](orientation.md): [FioriLayoutOrientation](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-layout-orientation/index.md) |
| [separator](separator.md) | [JVM]<br>val [separator](separator.md): String? = null |
