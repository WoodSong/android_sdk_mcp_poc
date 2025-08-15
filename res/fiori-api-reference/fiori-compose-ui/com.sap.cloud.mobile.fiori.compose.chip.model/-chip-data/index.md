//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.chip.model](../index.md)/[ChipData](index.md)

# ChipData

data class [ChipData](index.md)(val id: Int, var text: String, var isSelected: Boolean = false, val leadingIcon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null, val contentDescription: String? = null) : Parcelable

#### Parameters

JVM

| | |
|---|---|
| id | the id of a chip in fiori chip cell |
| text | The value displayed in the chip |
| isSelected | presents if the chip was selected or not |
| leadingIcon | displayed in the chip. it can be null |
| contentDescription | if the contentDescription string is null, TalkBack will read the text of this chip. |

## Constructors

| | |
|---|---|
| [ChipData](-chip-data.md) | [JVM]<br>constructor(id: Int, text: String, isSelected: Boolean = false, leadingIcon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null, contentDescription: String? = null) |

## Functions

| Name | Summary |
|---|---|
| [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859)(): Int |
| [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859)(p0: Parcel, p1: Int) |

## Properties

| Name | Summary |
|---|---|
| [contentDescription](content-description.md) | [JVM]<br>val [contentDescription](content-description.md): String? = null |
| [id](id.md) | [JVM]<br>val [id](id.md): Int |
| [isSelected](is-selected.md) | [JVM]<br>var [isSelected](is-selected.md): Boolean |
| [leadingIcon](leading-icon.md) | [JVM]<br>val [leadingIcon](leading-icon.md): [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null |
| [text](text.md) | [JVM]<br>var [text](text.md): String |
