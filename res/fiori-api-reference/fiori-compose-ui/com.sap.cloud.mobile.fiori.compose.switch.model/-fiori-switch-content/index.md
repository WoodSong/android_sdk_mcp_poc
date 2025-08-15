//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.switch.model](../index.md)/[FioriSwitchContent](index.md)

# FioriSwitchContent

[JVM]\
data class [FioriSwitchContent](index.md)(val label: [ToggleLabel](../-toggle-label/index.md) = ToggleLabel(checkedLabel = &quot;&quot;, uncheckedLabel = &quot;&quot;), val message: [StateMessage](../-state-message/index.md)? = null, val helperText: String? = null, val inlineNoticeData: [InlineNoticeData](../../com.sap.cloud.mobile.fiori.compose.inlinenotice.model/-inline-notice-data/index.md) = InlineNoticeData()) : Parcelable

Fiori switch content.

## Constructors

| | |
|---|---|
| [FioriSwitchContent](-fiori-switch-content.md) | [JVM]<br>constructor(label: [ToggleLabel](../-toggle-label/index.md) = ToggleLabel(checkedLabel = &quot;&quot;, uncheckedLabel = &quot;&quot;), message: [StateMessage](../-state-message/index.md)? = null, helperText: String? = null, inlineNoticeData: [InlineNoticeData](../../com.sap.cloud.mobile.fiori.compose.inlinenotice.model/-inline-notice-data/index.md) = InlineNoticeData())<br>Create [FioriSwitchContent](index.md) |

## Functions

| Name | Summary |
|---|---|
| [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859)(): Int |
| [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859)(p0: Parcel, p1: Int) |

## Properties

| Name | Summary |
|---|---|
| [helperText](helper-text.md) | [JVM]<br>val [helperText](helper-text.md): String? = null<br>Text to be displayed at left bottom of the switch if it is not null and [message](message.md) is null |
| [inlineNoticeData](inline-notice-data.md) | [JVM]<br>val [inlineNoticeData](inline-notice-data.md): [InlineNoticeData](../../com.sap.cloud.mobile.fiori.compose.inlinenotice.model/-inline-notice-data/index.md)<br>[InlineNoticeData](../../com.sap.cloud.mobile.fiori.compose.inlinenotice.model/-inline-notice-data/index.md) to be displayed at the right bottom of the switch |
| [label](label.md) | [JVM]<br>val [label](label.md): [ToggleLabel](../-toggle-label/index.md)<br>Text to be displayed at the top left of the switch |
| [message](message.md) | [JVM]<br>val [message](message.md): [StateMessage](../-state-message/index.md)? = null<br>[StateMessage](../-state-message/index.md) to be displayed at left bottom of the switch. If it is null, message will not be displayed |
