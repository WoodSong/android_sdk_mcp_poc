//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.stepper.ui](../index.md)/[FioriStepperDefaults](index.md)/[textStyles](text-styles.md)

# textStyles

[JVM]\

@Composable

fun [textStyles](text-styles.md)(labelTextStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceSubtitle2, focusedLabelTextStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceSubtitle2, readOnlyLabelTextStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceSubtitle2, disabledLabelTextStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceSubtitle2, textInputTextStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceBody1, helperTextTextStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.sapFioriTextAppearanceCaption1, inlineNoticeTextStyles: [InlineNoticeTextStyles](../../com.sap.cloud.mobile.fiori.compose.inlinenotice.ui/-inline-notice-text-styles/index.md) = InlineNoticeDefaults.textStyles()): [FioriStepperTextStyles](../-fiori-stepper-text-styles/index.md)

Creates a [FioriStepperTextStyles](../-fiori-stepper-text-styles/index.md) that represents the different text style used in parts of the stepper in different states.

#### Parameters

JVM

| | |
|---|---|
| labelTextStyle | label text style when enabled |
| focusedLabelTextStyle | label text style when focused |
| readOnlyLabelTextStyle | label text style when it was in readonly state |
| disabledLabelTextStyle | label text style when disabled |
| textInputTextStyle | text input text style |
| helperTextTextStyle | helper text text style |
| inlineNoticeTextStyles | the text styles used in the inline notice |
