//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.stepper.ui](../index.md)/[FioriStepperTextStyles](index.md)

# FioriStepperTextStyles

[JVM]\
@Stable

interface [FioriStepperTextStyles](index.md)

Represents the text style used by a [FioriSimpleTextField](../../com.sap.cloud.mobile.fiori.compose.text.ui/-fiori-simple-text-field.md) or [FioriNoteTextField](../../com.sap.cloud.mobile.fiori.compose.text.ui/-fiori-note-text-field.md) and its parts in different states See [FioriStepperDefaults.textStyles()](../-fiori-stepper-defaults/index.md) for the default implementation that follows Material specifications.

## Functions

| Name | Summary |
|---|---|
| [helperTextTextStyle](helper-text-text-style.md) | [JVM]<br>@Composable<br>abstract fun [helperTextTextStyle](helper-text-text-style.md)(): State&lt;TextStyle&gt;<br>Represents the text style used for the stepper's helper text |
| [inlineNoticeTextStyles](inline-notice-text-styles.md) | [JVM]<br>@Composable<br>abstract fun [inlineNoticeTextStyles](inline-notice-text-styles.md)(): State&lt;[InlineNoticeTextStyles](../../com.sap.cloud.mobile.fiori.compose.inlinenotice.ui/-inline-notice-text-styles/index.md)&gt;<br>Represents the text style used for the inline notice text |
| [labelTextStyle](label-text-style.md) | [JVM]<br>@Composable<br>abstract fun [labelTextStyle](label-text-style.md)(enabled: Boolean, isFocused: Boolean, readOnly: Boolean): State&lt;TextStyle&gt;<br>Represents the text style used for the stepper's label text, depending on enabled, focused, readonly. |
| [textInputTextStyle](text-input-text-style.md) | [JVM]<br>@Composable<br>abstract fun [textInputTextStyle](text-input-text-style.md)(): State&lt;TextStyle&gt;<br>Represents the text style used for the stepper's text |
