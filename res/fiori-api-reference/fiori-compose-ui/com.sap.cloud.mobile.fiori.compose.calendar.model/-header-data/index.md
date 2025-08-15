//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.calendar.model](../index.md)/[HeaderData](index.md)

# HeaderData

data class [HeaderData](index.md)(val enabled: Boolean = true, val title: String? = null, val subtitle: String? = null, val headerType: [HeaderType](../-header-type/index.md) = HeaderType.START, val useDateAsSubtitle: Boolean = false) : Parcelable

Data class to be used to configure the header of the [FioriCalendar](../../com.sap.cloud.mobile.fiori.compose.calendar.ui/-fiori-calendar.md).

#### Parameters

JVM

| | |
|---|---|
| enabled | whether the header is enabled or not. The default value is true. |
| title | the title to display in the header. By default, it shows the visible month and year. |
| subtitle | the subtitle to display in the header. |
| headerType | the [HeaderType](../-header-type/index.md) which configures the style of [title](title.md) and [subtitle](subtitle.md). The default value is [HeaderType.START](../-header-type/-s-t-a-r-t/index.md). |
| useDateAsSubtitle | whether the visible month and year are to be displayed as [subtitle](subtitle.md). This can be used to display a custom [title](title.md) and the month and year as the [subtitle](subtitle.md). The default value is false. |

## Constructors

| | |
|---|---|
| [HeaderData](-header-data.md) | [JVM]<br>constructor(enabled: Boolean = true, title: String? = null, subtitle: String? = null, headerType: [HeaderType](../-header-type/index.md) = HeaderType.START, useDateAsSubtitle: Boolean = false) |

## Functions

| Name | Summary |
|---|---|
| [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859)(): Int |
| [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859)(p0: Parcel, p1: Int) |

## Properties

| Name | Summary |
|---|---|
| [enabled](enabled.md) | [JVM]<br>val [enabled](enabled.md): Boolean = true |
| [headerType](header-type.md) | [JVM]<br>val [headerType](header-type.md): [HeaderType](../-header-type/index.md) |
| [subtitle](subtitle.md) | [JVM]<br>val [subtitle](subtitle.md): String? = null |
| [title](title.md) | [JVM]<br>val [title](title.md): String? = null |
| [useDateAsSubtitle](use-date-as-subtitle.md) | [JVM]<br>val [useDateAsSubtitle](use-date-as-subtitle.md): Boolean = false |
