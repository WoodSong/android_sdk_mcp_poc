//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.text.ui](../index.md)/[FioriTextFieldTextStyles](index.md)

# FioriTextFieldTextStyles

[JVM]\
@Stable

interface [FioriTextFieldTextStyles](index.md)

Represents the text style used by a [FioriSimpleTextField](../-fiori-simple-text-field.md) or [FioriNoteTextField](../-fiori-note-text-field.md) and its parts in different states See [FioriTextFieldDefaults.textStyles()](../-fiori-text-field-defaults/index.md) for the default implementation that follows Material specifications.

## Functions

| Name | Summary |
|---|---|
| [characterCounterTextStyle](character-counter-text-style.md) | [JVM]<br>@Composable<br>abstract fun [characterCounterTextStyle](character-counter-text-style.md)(): State&lt;TextStyle&gt;<br>Represents the text style used for the character counter of [FioriSimpleTextField](../-fiori-simple-text-field.md) |
| [helperTextTextStyle](helper-text-text-style.md) | [JVM]<br>@Composable<br>abstract fun [helperTextTextStyle](helper-text-text-style.md)(): State&lt;TextStyle&gt;<br>Represents the text style used for the text field's helper text |
| [inlineNoticeTextStyles](inline-notice-text-styles.md) | [JVM]<br>@Composable<br>abstract fun [inlineNoticeTextStyles](inline-notice-text-styles.md)(): State&lt;[InlineNoticeTextStyles](../../com.sap.cloud.mobile.fiori.compose.inlinenotice.ui/-inline-notice-text-styles/index.md)&gt;<br>Represents the text style used for the inline notice text |
| [labelTextStyle](label-text-style.md) | [JVM]<br>@Composable<br>abstract fun [labelTextStyle](label-text-style.md)(enabled: Boolean, isFocused: Boolean, readOnly: Boolean): State&lt;TextStyle&gt;<br>Represents the text style used for the text field's label text, depending on enabled, focused, readonly. |
| [placeholderTextStyle](placeholder-text-style.md) | [JVM]<br>@Composable<br>abstract fun [placeholderTextStyle](placeholder-text-style.md)(): State&lt;TextStyle&gt;<br>Represents the text style used for the text field's placeholder text |
| [prefixTextStyle](prefix-text-style.md) | [JVM]<br>@Composable<br>abstract fun [prefixTextStyle](prefix-text-style.md)(): State&lt;TextStyle&gt;<br>Represents the text style used for the prefix text of [FioriSimpleTextField](../-fiori-simple-text-field.md) |
| [suffixTextStyle](suffix-text-style.md) | [JVM]<br>@Composable<br>abstract fun [suffixTextStyle](suffix-text-style.md)(): State&lt;TextStyle&gt;<br>Represents the text style used for the suffix text of [FioriSimpleTextField](../-fiori-simple-text-field.md) |
| [textInputTextStyle](text-input-text-style.md) | [JVM]<br>@Composable<br>abstract fun [textInputTextStyle](text-input-text-style.md)(): State&lt;TextStyle&gt;<br>Represents the text style used for the text field's text |
