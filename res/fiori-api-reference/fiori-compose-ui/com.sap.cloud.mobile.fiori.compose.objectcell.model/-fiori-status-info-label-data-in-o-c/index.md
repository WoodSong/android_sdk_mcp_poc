//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.objectcell.model](../index.md)/[FioriStatusInfoLabelDataInOC](index.md)

# FioriStatusInfoLabelDataInOC

data class [FioriStatusInfoLabelDataInOC](index.md)(val items: List&lt;[FioriLabelItemData](../../com.sap.cloud.mobile.fiori.compose.labels.model/-fiori-label-item-data/index.md)&gt;, val hasSeparator: Boolean = false, val separator: String? = null)

A data class representing the status information labels within an ObjectCell. It can display labels either in a row or column format, with optional separators in the row format.

#### Parameters

JVM

| | |
|---|---|
| items | a list of [FioriLabelItemData](../../com.sap.cloud.mobile.fiori.compose.labels.model/-fiori-label-item-data/index.md) objects that defines each label in the row or column. |
| hasSeparator | a Boolean value, default is false, determining if a separator should be displayed between labels in the row layout. No separator is displayed in column layout. |
| separator | an optional String value that can be used to customize the separator string used in the row layout. |

## Constructors

| | |
|---|---|
| [FioriStatusInfoLabelDataInOC](-fiori-status-info-label-data-in-o-c.md) | [JVM]<br>constructor(items: List&lt;[FioriLabelItemData](../../com.sap.cloud.mobile.fiori.compose.labels.model/-fiori-label-item-data/index.md)&gt;, hasSeparator: Boolean = false, separator: String? = null) |

## Properties

| Name | Summary |
|---|---|
| [hasSeparator](has-separator.md) | [JVM]<br>val [hasSeparator](has-separator.md): Boolean = false |
| [items](items.md) | [JVM]<br>val [items](items.md): List&lt;[FioriLabelItemData](../../com.sap.cloud.mobile.fiori.compose.labels.model/-fiori-label-item-data/index.md)&gt; |
| [separator](separator.md) | [JVM]<br>val [separator](separator.md): String? = null |
