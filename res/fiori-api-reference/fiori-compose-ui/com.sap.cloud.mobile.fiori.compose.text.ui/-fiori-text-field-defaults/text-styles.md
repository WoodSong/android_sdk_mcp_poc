//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.text.ui](../index.md)/[FioriTextFieldDefaults](index.md)/[textStyles](text-styles.md)

# textStyles

[JVM]\

@Composable

fun [textStyles](text-styles.md)(labelTextStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceSubtitle2, focusedLabelTextStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceSubtitle2, readOnlyLabelTextStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceSubtitle2, disabledLabelTextStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceSubtitle2, placeholderTextStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceSubtitle1.copy(
            fontStyle = FontStyle.Italic,
            letterSpacing = 0.2.sp
        ), textInputTextStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceBody1, helperTextTextStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.sapFioriTextAppearanceCaption1, prefixTextStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceSubtitle1, suffixTextStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceSubtitle1, characterCounterTextStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.sapFioriTextAppearanceCaption1, inlineNoticeTextStyles: [InlineNoticeTextStyles](../../com.sap.cloud.mobile.fiori.compose.inlinenotice.ui/-inline-notice-text-styles/index.md) = InlineNoticeDefaults.textStyles()): [FioriTextFieldTextStyles](../-fiori-text-field-text-styles/index.md)

Creates a [FioriTextFieldTextStyles](../-fiori-text-field-text-styles/index.md) that represents the different text style used in parts of the text field in different states.

#### Parameters

JVM

| | |
|---|---|
| labelTextStyle | label text style when enabled |
| focusedLabelTextStyle | label text style when focused |
| readOnlyLabelTextStyle | label text style when it was in readonly state |
| disabledLabelTextStyle | label text style when disabled |
| placeholderTextStyle | placeholder text style |
| textInputTextStyle | text input text style |
| helperTextTextStyle | helper text text style |
| prefixTextStyle | prefix text text style |
| suffixTextStyle | suffix text text style |
| characterCounterTextStyle | character counter text style |
| inlineNoticeTextStyles | the text styles used in the inline notice |
