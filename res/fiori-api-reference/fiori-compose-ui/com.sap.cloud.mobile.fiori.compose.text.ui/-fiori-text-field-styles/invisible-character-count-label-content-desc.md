//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.text.ui](../index.md)/[FioriTextFieldStyles](index.md)/[invisibleCharacterCountLabelContentDesc](invisible-character-count-label-content-desc.md)

# invisibleCharacterCountLabelContentDesc

[JVM]\

@Composable

abstract fun [invisibleCharacterCountLabelContentDesc](invisible-character-count-label-content-desc.md)(): State&lt;String?&gt;

Represents optional content description for the accessibility of the invisible character count. It will be used when the `FioriSimpleTextField` or `FioriNoteTextField` is focused. The default content description for characters count with a non-null `maxCharacterCounter` in `FioriTextFieldContent` will be ignored when this is set. Typically, its value should be something like '100 of 300 characters entered' or 'end of input count reached'.
