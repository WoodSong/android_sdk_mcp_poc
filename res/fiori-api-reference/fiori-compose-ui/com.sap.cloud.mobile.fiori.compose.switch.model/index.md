//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.switch.model](index.md)

# Package-level declarations

## Types

| Name | Summary |
|---|---|
| [FioriSwitchContent](-fiori-switch-content/index.md) | [JVM]<br>data class [FioriSwitchContent](-fiori-switch-content/index.md)(val label: [ToggleLabel](-toggle-label/index.md) = ToggleLabel(checkedLabel = &quot;&quot;, uncheckedLabel = &quot;&quot;), val message: [StateMessage](-state-message/index.md)? = null, val helperText: String? = null, val inlineNoticeData: [InlineNoticeData](../com.sap.cloud.mobile.fiori.compose.inlinenotice.model/-inline-notice-data/index.md) = InlineNoticeData()) : Parcelable<br>Fiori switch content. |
| [StateMessage](-state-message/index.md) | [JVM]<br>data class [StateMessage](-state-message/index.md)(val successMessage: String? = null, val errorMessage: String? = null) : Parcelable |
| [ToggleLabel](-toggle-label/index.md) | [JVM]<br>data class [ToggleLabel](-toggle-label/index.md)(val checkedLabel: String = &quot;&quot;, val uncheckedLabel: String = &quot;&quot;) : Parcelable<br>Class to hold message that to be displayed under label. Each message is displayed under different toggle state |
