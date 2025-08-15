//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.button.model](../index.md)/[FioriButtonContent](index.md)

# FioriButtonContent

@Immutable

data class [FioriButtonContent](index.md)(val title: String = &quot;&quot;, val description: String = &quot;&quot;, val icon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null, val displayIconAtStart: Boolean = true, val tooltip: String? = null, val onClickLabel: String = &quot;&quot;) : Parcelable

Data class to hold content that will be displayed on fiori-button.

#### Parameters

JVM

| | |
|---|---|
| title | The title to be displayed on button. |
| description | The description that will be played by Accessibility service. |
| icon | The icon that will be displayed on the button. |
| displayIconAtStart | Set true to display icon at start position; set false to display icon at end position. |
| tooltip | The tooltip to be displayed above the button. Title will be displayed on button if tooltip not set and title is truncated. |
| onClickLabel | Semantic / accessibility label for the onClick action. |

## Constructors

| | |
|---|---|
| [FioriButtonContent](-fiori-button-content.md) | [JVM]<br>constructor(title: String = &quot;&quot;, description: String = &quot;&quot;, icon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null, displayIconAtStart: Boolean = true, tooltip: String? = null, onClickLabel: String = &quot;&quot;) |

## Functions

| Name | Summary |
|---|---|
| [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859)(): Int |
| [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859)(p0: Parcel, p1: Int) |

## Properties

| Name | Summary |
|---|---|
| [description](description.md) | [JVM]<br>val [description](description.md): String |
| [displayIconAtStart](display-icon-at-start.md) | [JVM]<br>val [displayIconAtStart](display-icon-at-start.md): Boolean = true |
| [icon](icon.md) | [JVM]<br>val [icon](icon.md): [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null |
| [onClickLabel](on-click-label.md) | [JVM]<br>val [onClickLabel](on-click-label.md): String |
| [title](title.md) | [JVM]<br>val [title](title.md): String |
| [tooltip](tooltip.md) | [JVM]<br>val [tooltip](tooltip.md): String? = null |
