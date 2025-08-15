//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.keyvaluecell.model](../index.md)/[FioriKeyValueCellContent](index.md)

# FioriKeyValueCellContent

data class [FioriKeyValueCellContent](index.md)(val key: String = &quot;&quot;, val value: String = &quot;&quot;) : Parcelable

Key value pair to be displayed on cell

#### Parameters

JVM

| | |
|---|---|
| valueMarkdownData | an object of [MarkdownData](../../com.sap.cloud.mobile.fiori.compose.mdtext/-markdown-data/index.md) which configures markdown functionalities for the value. |

## Constructors

| | |
|---|---|
| [FioriKeyValueCellContent](-fiori-key-value-cell-content.md) | [JVM]<br>constructor(key: String = &quot;&quot;, value: String = &quot;&quot;, valueMarkdownData: [MarkdownData](../../com.sap.cloud.mobile.fiori.compose.mdtext/-markdown-data/index.md) = MarkdownData())constructor(key: String = &quot;&quot;, value: String = &quot;&quot;, valueMarkdownAttributes: [MarkdownAttributes](../../com.sap.cloud.mobile.fiori.compose.mdtext/-markdown-attributes/index.md) = MarkdownAttributes())<br>constructor(key: String = &quot;&quot;, value: String = &quot;&quot;)<br>Create empty Key value pair |

## Functions

| Name | Summary |
|---|---|
| [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859)(): Int |
| [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859)(p0: Parcel, p1: Int) |

## Properties

| Name | Summary |
|---|---|
| [key](key.md) | [JVM]<br>val [key](key.md): String<br>key to be displayed on key row |
| [value](value.md) | [JVM]<br>val [value](value.md): String<br>value to be displayed on value row |
| [valueMarkdownAttributes](value-markdown-attributes.md) | [JVM]<br>var [valueMarkdownAttributes](value-markdown-attributes.md): [MarkdownAttributes](../../com.sap.cloud.mobile.fiori.compose.mdtext/-markdown-attributes/index.md) |
| [valueMarkdownData](value-markdown-data.md) | [JVM]<br>var [valueMarkdownData](value-markdown-data.md): [MarkdownData](../../com.sap.cloud.mobile.fiori.compose.mdtext/-markdown-data/index.md) |
