//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.text.model](../index.md)/[FioriTextFieldContent](index.md)

# FioriTextFieldContent

data class [FioriTextFieldContent](index.md)(var label: String = &quot;&quot;, var required: Boolean = false, var placeholder: String? = null, var helperText: String? = null, var errorMessage: String? = null, var prefixText: String? = null, var suffixText: String? = null, var contentDesc: String? = null, var editTextContentDesc: String? = null, var maxCharacterCounter: Int? = null, var allowAlwaysTyping: Boolean = true, val inlineNoticeData: [InlineNoticeData](../../com.sap.cloud.mobile.fiori.compose.inlinenotice.model/-inline-notice-data/index.md) = InlineNoticeData()) : Parcelable

Data class for the trailing icon of the text field.

#### Parameters

JVM

| | |
|---|---|
| label | a String value for the label. |
| required | a Boolean determines if the text field is mandatory, default is false. With true value, the label was followed by a character &quot;*&quot; and the text field was in error status if there is no any input value |
| placeholder | an optional String value for the placeholder. |
| helperText | an optional String value for the helper text |
| errorMessage | an optional String value for error message |
| prefixText | an optional String value for prefix text. It wasn't available for [FioriNoteTextField](../../com.sap.cloud.mobile.fiori.compose.text.ui/-fiori-note-text-field.md) |
| suffixText | an optional String value for suffix text. It wasn't available for [FioriNoteTextField](../../com.sap.cloud.mobile.fiori.compose.text.ui/-fiori-note-text-field.md). |
| contentDesc | an optional String value for whole text field content description. This was for accessibility of the text field. |
| editTextContentDesc | an optional String value for edit text value content description. This was for accessibility of the text field value. E,g, to specify the valid condition for the value and let talkback read out it when editing the value. |
| maxCharacterCounter | an optional Int value for the maximum character counter. It should be less than 9999. Otherwise it will be ignored and always use 9999. |
| allowAlwaysTyping | a Boolean determines if the text field support continue typing over the character maximum. The default value was true and user can mark the text field as error state in onValueChange event when the text over the character maximum. |
| inlineNoticeData | the optional [InlineNoticeData](../../com.sap.cloud.mobile.fiori.compose.inlinenotice.model/-inline-notice-data/index.md) object to be displayed in the text field. It can be used to show an inline notice message below the text field and helper text. |

## Constructors

| | |
|---|---|
| [FioriTextFieldContent](-fiori-text-field-content.md) | [JVM]<br>constructor(label: String = &quot;&quot;, required: Boolean = false, placeholder: String? = null, helperText: String? = null, errorMessage: String? = null, prefixText: String? = null, suffixText: String? = null, contentDesc: String? = null, editTextContentDesc: String? = null, maxCharacterCounter: Int? = null, allowAlwaysTyping: Boolean = true, inlineNoticeData: [InlineNoticeData](../../com.sap.cloud.mobile.fiori.compose.inlinenotice.model/-inline-notice-data/index.md) = InlineNoticeData()) |

## Functions

| Name | Summary |
|---|---|
| [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859)(): Int |
| [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859)(p0: Parcel, p1: Int) |

## Properties

| Name | Summary |
|---|---|
| [allowAlwaysTyping](allow-always-typing.md) | [JVM]<br>var [allowAlwaysTyping](allow-always-typing.md): Boolean |
| [contentDesc](content-desc.md) | [JVM]<br>var [contentDesc](content-desc.md): String? |
| [editTextContentDesc](edit-text-content-desc.md) | [JVM]<br>var [editTextContentDesc](edit-text-content-desc.md): String? |
| [errorMessage](error-message.md) | [JVM]<br>var [errorMessage](error-message.md): String? |
| [helperText](helper-text.md) | [JVM]<br>var [helperText](helper-text.md): String? |
| [inlineNoticeData](inline-notice-data.md) | [JVM]<br>val [inlineNoticeData](inline-notice-data.md): [InlineNoticeData](../../com.sap.cloud.mobile.fiori.compose.inlinenotice.model/-inline-notice-data/index.md) |
| [label](label.md) | [JVM]<br>var [label](label.md): String |
| [maxCharacterCounter](max-character-counter.md) | [JVM]<br>var [maxCharacterCounter](max-character-counter.md): Int? |
| [placeholder](placeholder.md) | [JVM]<br>var [placeholder](placeholder.md): String? |
| [prefixText](prefix-text.md) | [JVM]<br>var [prefixText](prefix-text.md): String? |
| [required](required.md) | [JVM]<br>var [required](required.md): Boolean |
| [suffixText](suffix-text.md) | [JVM]<br>var [suffixText](suffix-text.md): String? |
