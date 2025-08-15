//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.listpicker.model](../index.md)/[FooterData](index.md)

# FooterData

data class [FooterData](index.md)(val enabled: Boolean = true, val buttonText: CharSequence? = null, val showPrompt: Boolean = false, val promptText: CharSequence? = null) : Parcelable

Data class for the List Picker footer. Setting the [enabled](enabled.md) parameter to false is only effective if [ListPickerData.autoSaveSelection](../-list-picker-data/auto-save-selection.md) is set to true. In every other case, the footer is always shown.

#### Parameters

JVM

| | |
|---|---|
| enabled | whether the footer is enabled or not when [ListPickerData.autoSaveSelection](../-list-picker-data/auto-save-selection.md) is enabled. |
| buttonText | the text to be displayed on the footer button. The default text is provided if none is supplied. |
| showPrompt | whether to display the prompt text or not on the footer. |
| promptText | the prompt text to be displayed on the footer |

## Constructors

| | |
|---|---|
| [FooterData](-footer-data.md) | [JVM]<br>constructor(enabled: Boolean = true, buttonText: CharSequence? = null, showPrompt: Boolean = false, promptText: CharSequence? = null) |

## Functions

| Name | Summary |
|---|---|
| [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859)(): Int |
| [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859)(p0: Parcel, p1: Int) |

## Properties

| Name | Summary |
|---|---|
| [buttonText](button-text.md) | [JVM]<br>val [buttonText](button-text.md): CharSequence? = null |
| [enabled](enabled.md) | [JVM]<br>val [enabled](enabled.md): Boolean = true |
| [promptText](prompt-text.md) | [JVM]<br>val [promptText](prompt-text.md): CharSequence? = null |
| [showPrompt](show-prompt.md) | [JVM]<br>val [showPrompt](show-prompt.md): Boolean = false |
