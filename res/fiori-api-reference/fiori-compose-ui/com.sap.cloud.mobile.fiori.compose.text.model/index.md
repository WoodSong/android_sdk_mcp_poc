//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.text.model](index.md)

# Package-level declarations

## Types

| Name | Summary |
|---|---|
| [FioriTextFieldContent](-fiori-text-field-content/index.md) | [JVM]<br>data class [FioriTextFieldContent](-fiori-text-field-content/index.md)(var label: String = &quot;&quot;, var required: Boolean = false, var placeholder: String? = null, var helperText: String? = null, var errorMessage: String? = null, var prefixText: String? = null, var suffixText: String? = null, var contentDesc: String? = null, var editTextContentDesc: String? = null, var maxCharacterCounter: Int? = null, var allowAlwaysTyping: Boolean = true, val inlineNoticeData: [InlineNoticeData](../com.sap.cloud.mobile.fiori.compose.inlinenotice.model/-inline-notice-data/index.md) = InlineNoticeData()) : Parcelable<br>Data class for the trailing icon of the text field. |
| [FioriTextFieldIcon](-fiori-text-field-icon/index.md) | [JVM]<br>data class [FioriTextFieldIcon](-fiori-text-field-icon/index.md)(val data: [FioriIcon](../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md), var onClick: () -&gt; Unit? = null)<br>Data class for the trailing/leading icon of the fiori text field. |
| [FioriTextFieldSupplier](-fiori-text-field-supplier/index.md) | [JVM]<br>data class [FioriTextFieldSupplier](-fiori-text-field-supplier/index.md)(var errorTrailingIcon: [FioriTextFieldIcon](-fiori-text-field-icon/index.md)? = null, var cancelTrailingIcon: [FioriTextFieldIcon](-fiori-text-field-icon/index.md)? = null, var passwordVisibilityTrailingIcon: [FioriTextFieldIcon](-fiori-text-field-icon/index.md)? = null, var passwordVisibilityOffTrailingIcon: [FioriTextFieldIcon](-fiori-text-field-icon/index.md)? = null, var helperText: @Composable() -&gt; Unit? = null)<br>Data class that supplies the content for fiori text field with custom data from application. |
