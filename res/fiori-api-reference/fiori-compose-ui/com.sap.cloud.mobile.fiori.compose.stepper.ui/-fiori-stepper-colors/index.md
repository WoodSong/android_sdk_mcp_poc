//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.stepper.ui](../index.md)/[FioriStepperColors](index.md)

# FioriStepperColors

[JVM]\
@Stable

interface [FioriStepperColors](index.md)

Represents the colors used by a [FioriSimpleTextField](../../com.sap.cloud.mobile.fiori.compose.text.ui/-fiori-simple-text-field.md) or [FioriNoteTextField](../../com.sap.cloud.mobile.fiori.compose.text.ui/-fiori-note-text-field.md) and its parts in different states See [FioriStepperDefaults.colors](../-fiori-stepper-defaults/colors.md) for the default implementation that follows Material specifications.

## Functions

| Name | Summary |
|---|---|
| [cursorColor](cursor-color.md) | [JVM]<br>@Composable<br>abstract fun [cursorColor](cursor-color.md)(isError: Boolean, isFocused: Boolean): State&lt;Color&gt;<br>Represents the color used for the stepper's cursor, depending on error and focused. |
| [helperTextColor](helper-text-color.md) | [JVM]<br>@Composable<br>abstract fun [helperTextColor](helper-text-color.md)(enabled: Boolean, readOnly: Boolean, isError: Boolean): State&lt;Color&gt;<br>Represents the color used for the stepper's helper text, depending on enabled, readonly and error. |
| [inlineNoticeColors](inline-notice-colors.md) | [JVM]<br>@Composable<br>abstract fun [inlineNoticeColors](inline-notice-colors.md)(): State&lt;[InlineNoticeColors](../../com.sap.cloud.mobile.fiori.compose.inlinenotice.ui/-inline-notice-colors/index.md)&gt;<br>Represents the colors used in the inline notice |
| [labelColor](label-color.md) | [JVM]<br>@Composable<br>abstract fun [labelColor](label-color.md)(enabled: Boolean, isFocused: Boolean, readOnly: Boolean, isError: Boolean): State&lt;Color&gt;<br>Represents the color used for the stepper's label, depending on enabled, focused, readonly and error. |
| [leadingIconColor](leading-icon-color.md) | [JVM]<br>@Composable<br>abstract fun [leadingIconColor](leading-icon-color.md)(enabled: Boolean, isError: Boolean, readOnly: Boolean): State&lt;Color&gt;<br>Represents the color used for the stepper's leading icon, depending on enabled, error and readOnly. |
| [textFieldBackgroundColor](text-field-background-color.md) | [JVM]<br>@Composable<br>abstract fun [textFieldBackgroundColor](text-field-background-color.md)(enabled: Boolean, readOnly: Boolean): State&lt;Color&gt;<br>Represents the color used for the background of the stepper's stepper, depending on enabled and readonly. |
| [textFieldBorderColor](text-field-border-color.md) | [JVM]<br>@Composable<br>abstract fun [textFieldBorderColor](text-field-border-color.md)(enabled: Boolean, isFocused: Boolean, readOnly: Boolean, isError: Boolean): State&lt;Color&gt;<br>Represents the color used for the border of the stepper's stepper, depending on enabled, focused, readonly and error. |
| [textInputColor](text-input-color.md) | [JVM]<br>@Composable<br>abstract fun [textInputColor](text-input-color.md)(enabled: Boolean, isFocused: Boolean, readOnly: Boolean, isError: Boolean): State&lt;Color&gt;<br>Represents the color used for the stepper's text input, depending on enabled, focused, readonly and error. |
| [textSelectionBackgroundColor](text-selection-background-color.md) | [JVM]<br>@Composable<br>abstract fun [textSelectionBackgroundColor](text-selection-background-color.md)(isError: Boolean): State&lt;Color&gt;<br>Represents the color used for text selection background color for stepper |
| [textSelectionHandleColor](text-selection-handle-color.md) | [JVM]<br>@Composable<br>abstract fun [textSelectionHandleColor](text-selection-handle-color.md)(isError: Boolean): State&lt;Color&gt;<br>Represents the color used for text selection handle color for stepper |
| [trailingIconBackgroundColor](trailing-icon-background-color.md) | [JVM]<br>@Composable<br>abstract fun [trailingIconBackgroundColor](trailing-icon-background-color.md)(isFocused: Boolean): State&lt;Color&gt;<br>Represents the color used for trailing icon's background |
| [trailingIconColor](trailing-icon-color.md) | [JVM]<br>@Composable<br>abstract fun [trailingIconColor](trailing-icon-color.md)(enabled: Boolean, isError: Boolean, readOnly: Boolean): State&lt;Color&gt;<br>Represents the color used for the stepper's trailing icon, depending on enabled, error and readOnly. |
