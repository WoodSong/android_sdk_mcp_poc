//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.text.ui](../index.md)/[FioriTextFieldColors](index.md)

# FioriTextFieldColors

[JVM]\
@Stable

interface [FioriTextFieldColors](index.md)

Represents the colors used by a [FioriSimpleTextField](../-fiori-simple-text-field.md) or [FioriNoteTextField](../-fiori-note-text-field.md) and its parts in different states See [FioriTextFieldDefaults.colors](../-fiori-text-field-defaults/colors.md) for the default implementation that follows Material specifications.

## Functions

| Name | Summary |
|---|---|
| [characterCounterColor](character-counter-color.md) | [JVM]<br>@Composable<br>abstract fun [characterCounterColor](character-counter-color.md)(enabled: Boolean, readOnly: Boolean, isError: Boolean): State&lt;Color&gt;<br>Represents the color used for the text field's character counter, depending on enabled, readonly and error. |
| [cursorColor](cursor-color.md) | [JVM]<br>@Composable<br>abstract fun [cursorColor](cursor-color.md)(isError: Boolean, isFocused: Boolean): State&lt;Color&gt;<br>Represents the color used for the text field's cursor, depending on error and focused. |
| [helperTextColor](helper-text-color.md) | [JVM]<br>@Composable<br>abstract fun [helperTextColor](helper-text-color.md)(enabled: Boolean, readOnly: Boolean, isError: Boolean): State&lt;Color&gt;<br>Represents the color used for the text field's helper text, depending on enabled, readonly and error. |
| [inlineNoticeColors](inline-notice-colors.md) | [JVM]<br>@Composable<br>abstract fun [inlineNoticeColors](inline-notice-colors.md)(): State&lt;[InlineNoticeColors](../../com.sap.cloud.mobile.fiori.compose.inlinenotice.ui/-inline-notice-colors/index.md)&gt;<br>Represents the colors used in the inline notice |
| [labelColor](label-color.md) | [JVM]<br>@Composable<br>abstract fun [labelColor](label-color.md)(enabled: Boolean, isFocused: Boolean, readOnly: Boolean, isError: Boolean): State&lt;Color&gt;<br>Represents the color used for the text field's label, depending on enabled, focused, readonly and error. |
| [leadingIconColor](leading-icon-color.md) | [JVM]<br>@Composable<br>abstract fun [leadingIconColor](leading-icon-color.md)(enabled: Boolean, isError: Boolean, readOnly: Boolean): State&lt;Color&gt;<br>Represents the color used for the text field's leading icon, depending on enabled, error and readOnly. |
| [placeholderTextColor](placeholder-text-color.md) | [JVM]<br>@Composable<br>abstract fun [placeholderTextColor](placeholder-text-color.md)(enabled: Boolean, isFocused: Boolean, readOnly: Boolean, isError: Boolean): State&lt;Color&gt;<br>Represents the color used for the text field's placeholder, depending on enabled, focused, readonly and error. |
| [prefixTextColor](prefix-text-color.md) | [JVM]<br>@Composable<br>abstract fun [prefixTextColor](prefix-text-color.md)(enabled: Boolean, isFocused: Boolean, readOnly: Boolean, isError: Boolean): State&lt;Color&gt;<br>Represents the color used for the prefix text of [FioriSimpleTextField](../-fiori-simple-text-field.md), depending on enabled, focused, readonly and error. |
| [suffixTextColor](suffix-text-color.md) | [JVM]<br>@Composable<br>abstract fun [suffixTextColor](suffix-text-color.md)(enabled: Boolean, isFocused: Boolean, readOnly: Boolean, isError: Boolean): State&lt;Color&gt;<br>Represents the color used for the suffix text of [FioriSimpleTextField](../-fiori-simple-text-field.md), depending on enabled, focused, readonly and error. |
| [textFieldBackgroundColor](text-field-background-color.md) | [JVM]<br>@Composable<br>abstract fun [textFieldBackgroundColor](text-field-background-color.md)(enabled: Boolean, readOnly: Boolean): State&lt;Color&gt;<br>Represents the color used for the background of the text field's text field, depending on enabled and readonly. |
| [textFieldBorderColor](text-field-border-color.md) | [JVM]<br>@Composable<br>abstract fun [textFieldBorderColor](text-field-border-color.md)(enabled: Boolean, isFocused: Boolean, readOnly: Boolean, isError: Boolean): State&lt;Color&gt;<br>Represents the color used for the border of the text field's text field, depending on enabled, focused, readonly and error. |
| [textInputColor](text-input-color.md) | [JVM]<br>@Composable<br>abstract fun [textInputColor](text-input-color.md)(enabled: Boolean, isFocused: Boolean, readOnly: Boolean, isError: Boolean): State&lt;Color&gt;<br>Represents the color used for the text field's text input, depending on enabled, focused, readonly and error. |
| [textSelectionBackgroundColor](text-selection-background-color.md) | [JVM]<br>@Composable<br>abstract fun [textSelectionBackgroundColor](text-selection-background-color.md)(isError: Boolean): State&lt;Color&gt;<br>Represents the color used for text selection background color for text filed |
| [textSelectionHandleColor](text-selection-handle-color.md) | [JVM]<br>@Composable<br>abstract fun [textSelectionHandleColor](text-selection-handle-color.md)(isError: Boolean): State&lt;Color&gt;<br>Represents the color used for text selection handle color for text filed |
| [trailingIconBackgroundColor](trailing-icon-background-color.md) | [JVM]<br>@Composable<br>abstract fun [trailingIconBackgroundColor](trailing-icon-background-color.md)(isFocused: Boolean): State&lt;Color&gt;<br>Represents the color used for trailing icon's background |
| [trailingIconColor](trailing-icon-color.md) | [JVM]<br>@Composable<br>abstract fun [trailingIconColor](trailing-icon-color.md)(enabled: Boolean, isError: Boolean, readOnly: Boolean): State&lt;Color&gt;<br>Represents the color used for the text field's trailing icon, depending on enabled, error and readOnly. |
