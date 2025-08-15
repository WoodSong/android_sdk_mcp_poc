//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.text.model](../index.md)/[FioriTextFieldContent](index.md)/[FioriTextFieldContent](-fiori-text-field-content.md)

# FioriTextFieldContent

[JVM]\
constructor(label: String = &quot;&quot;, required: Boolean = false, placeholder: String? = null, helperText: String? = null, errorMessage: String? = null, prefixText: String? = null, suffixText: String? = null, contentDesc: String? = null, editTextContentDesc: String? = null, maxCharacterCounter: Int? = null, allowAlwaysTyping: Boolean = true, inlineNoticeData: [InlineNoticeData](../../com.sap.cloud.mobile.fiori.compose.inlinenotice.model/-inline-notice-data/index.md) = InlineNoticeData())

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
