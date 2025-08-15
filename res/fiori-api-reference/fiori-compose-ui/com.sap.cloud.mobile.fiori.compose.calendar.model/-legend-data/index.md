//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.calendar.model](../index.md)/[LegendData](index.md)

# LegendData

data class [LegendData](index.md)(val icon: Int = 0, val label: String, val iconContentDesc: String = &quot;&quot;, val statusContentDesc: String = &quot;&quot;, val fioriIcon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null) : Parcelable

Data class to create status indicator icons, labels, and content descriptions.

#### Parameters

JVM

| | |
|---|---|
| icon | the drawable ID used for the icon in the legend and status indicators accompanying the dates. |
| label | the text label accompanying the icon in the legend. |
| iconContentDesc | the content description for the icons in the legend. |
| statusContentDesc | the content description for the status indicators accompanying the dates. |
| fioriIcon | the [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md) to be used for the icon in the legend and status indicators accompanying the dates. This parameter takes priority over the icon and iconContentDesc parameters. |

## Constructors

| | |
|---|---|
| [LegendData](-legend-data.md) | [JVM]<br>constructor(icon: Int = 0, label: String, iconContentDesc: String = &quot;&quot;, statusContentDesc: String = &quot;&quot;, fioriIcon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null) |

## Functions

| Name | Summary |
|---|---|
| [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859)(): Int |
| [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859)(p0: Parcel, p1: Int) |

## Properties

| Name | Summary |
|---|---|
| [fioriIcon](fiori-icon.md) | [JVM]<br>val [fioriIcon](fiori-icon.md): [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null |
| [icon](icon.md) | [JVM]<br>val [icon](icon.md): Int = 0 |
| [iconContentDesc](icon-content-desc.md) | [JVM]<br>val [iconContentDesc](icon-content-desc.md): String |
| [label](label.md) | [JVM]<br>val [label](label.md): String |
| [statusContentDesc](status-content-desc.md) | [JVM]<br>val [statusContentDesc](status-content-desc.md): String |
