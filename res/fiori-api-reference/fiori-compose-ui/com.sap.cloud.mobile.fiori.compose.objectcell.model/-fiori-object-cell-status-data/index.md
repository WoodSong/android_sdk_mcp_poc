//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.objectcell.model](../index.md)/[FioriObjectCellStatusData](index.md)

# FioriObjectCellStatusData

data class [FioriObjectCellStatusData](index.md)(val label: String? = null, val icon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null, val type: [FioriObjectCellStatusType](../-fiori-object-cell-status-type/index.md) = FioriObjectCellStatusType.Neutral, val isIconAtStart: Boolean = true) : Parcelable

Data content of [FioriObjectCellData](../-fiori-object-cell-data/index.md) status.

#### Parameters

JVM

| | |
|---|---|
| label | A label to describe the status. |
| icon | A [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md) to define the icon of the status. |
| type | Status type: Neutral, Positive, Critical, Negative |
| isIconAtStart | Defines the position of icon. If true, the icon will be placed at the start of the label; else the icon will be placed at the end of the label. |

## Constructors

| | |
|---|---|
| [FioriObjectCellStatusData](-fiori-object-cell-status-data.md) | [JVM]<br>constructor(label: String? = null, icon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null, type: [FioriObjectCellStatusType](../-fiori-object-cell-status-type/index.md) = FioriObjectCellStatusType.Neutral, isIconAtStart: Boolean = true) |

## Functions

| Name | Summary |
|---|---|
| [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859)(): Int |
| [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859)(p0: Parcel, p1: Int) |

## Properties

| Name | Summary |
|---|---|
| [icon](icon.md) | [JVM]<br>val [icon](icon.md): [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null |
| [isIconAtStart](is-icon-at-start.md) | [JVM]<br>val [isIconAtStart](is-icon-at-start.md): Boolean = true |
| [label](label.md) | [JVM]<br>val [label](label.md): String? = null |
| [type](type.md) | [JVM]<br>val [type](type.md): [FioriObjectCellStatusType](../-fiori-object-cell-status-type/index.md) |
