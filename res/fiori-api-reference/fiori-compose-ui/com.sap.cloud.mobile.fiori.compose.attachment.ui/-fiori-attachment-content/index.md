//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.attachment.ui](../index.md)/[FioriAttachmentContent](index.md)

# FioriAttachmentContent

data class [FioriAttachmentContent](index.md)(var required: Boolean = false, var displayPlaceholder: Boolean = false, var placeholder: String? = null, var helperText: String? = null, var errorMessage: String? = null)

#### Parameters

JVM

| | |
|---|---|
| required | a Boolean determines if the text field is mandatory, default is false. With true value, the label was followed by a character &quot;*&quot; |
| displayPlaceholder | a Boolean determines if the placeholder is display,default is false. the default placeholder will be displayed when 'displayPlaceholder' was true and 'placeholder' was empty |
| placeholder | an optional String value for the placeholder. the default placeholder will be displayed when 'displayPlaceholder' was true and 'placeholder' was empty |
| helperText | an optional String value for the helper text.the default helperText will be displayed when 'helperText' was empty and ‘required’ was true |
| errorMessage | an optional String value for error message |

## Constructors

| | |
|---|---|
| [FioriAttachmentContent](-fiori-attachment-content.md) | [JVM]<br>constructor(required: Boolean = false, displayPlaceholder: Boolean = false, placeholder: String? = null, helperText: String? = null, errorMessage: String? = null) |

## Properties

| Name | Summary |
|---|---|
| [displayPlaceholder](display-placeholder.md) | [JVM]<br>var [displayPlaceholder](display-placeholder.md): Boolean |
| [errorMessage](error-message.md) | [JVM]<br>var [errorMessage](error-message.md): String? |
| [helperText](helper-text.md) | [JVM]<br>var [helperText](helper-text.md): String? |
| [placeholder](placeholder.md) | [JVM]<br>var [placeholder](placeholder.md): String? |
| [required](required.md) | [JVM]<br>var [required](required.md): Boolean |
