//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.slider.ui](../index.md)/[FioriSliderDefaults](index.md)/[colors](colors.md)

# colors

[JVM]\

@Composable

fun [colors](colors.md)(labelColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT2, errorLabelColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorSemanticNegative, disabledLabelColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT2, selectedValueColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT1, disabledSelectedValueColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT1, startLabelColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT2, disabledStartLabelColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT2, endLabelColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT2, disabledEndLabelColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT2, helperTextColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT2, disabledHelperTextColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT2, sliderColor: SliderColors = SliderDefaults.colors(
            thumbColor = MaterialTheme.fioriHorizonAttributes.SapFioriColorBorderSelected,  // B3
            disabledThumbColor = MaterialTheme.fioriHorizonAttributes.SapFioriColorBorderDefault,   //B2
            activeTrackColor = MaterialTheme.fioriHorizonAttributes.SapFioriColorBorderSelected,    //B3
            inactiveTrackColor = MaterialTheme.fioriHorizonAttributes.SapFioriColorBorderSelectedLight, //B4
            disabledActiveTrackColor = MaterialTheme.fioriHorizonAttributes.SapFioriColorBorderDefault, //B2
            disabledInactiveTrackColor = MaterialTheme.fioriHorizonAttributes.SapFioriColorSectionDivider   //B1
        ), errorMessageColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorSemanticNegative, disabledErrorMessageColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorSemanticNegative, startLabelIconColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT2, disabledStartLabelIconColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT2, focusedStartLabelIconColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT2, errorStartLabelIconColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT2, endLabelIconColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT2, disabledEndLabelIconColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT2, focusedEndLabelIconColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT2, errorEndLabelIconColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT2, startLabelIconBackgroundColor: Color = Color.Unspecified, endLabelIconBackgroundColor: Color = Color.Unspecified, textInputFieldColor: [FioriTextFieldColors](../../com.sap.cloud.mobile.fiori.compose.text.ui/-fiori-text-field-colors/index.md) = FioriTextFieldDefaults.colors(), inlineNoticeColors: [InlineNoticeColors](../../com.sap.cloud.mobile.fiori.compose.inlinenotice.ui/-inline-notice-colors/index.md) = InlineNoticeDefaults.colors()): [FioriSliderColors](../-fiori-slider-colors/index.md)

Creates a [FioriSliderColors](../-fiori-slider-colors/index.md) that represents the different colors used in parts of the slider in different states.

#### Parameters

JVM

| | |
|---|---|
| labelColor | label color when enabled |
| errorLabelColor | label color when the slider was in error state |
| disabledLabelColor | label color when disabled |
| selectedValueColor | slider value color when enabled |
| disabledSelectedValueColor | slider value color when disabled |
| startLabelColor | start label color when enabled |
| disabledStartLabelColor | start label color when disabled |
| endLabelColor | end label color when enabled |
| disabledEndLabelColor | end label color when disabled |
| helperTextColor | helper text color when enabled |
| disabledHelperTextColor | helper text color when disabled |
| sliderColor | a SliderColors instance to represent the colors used for androidx.compose.material.Slider and its parts in different states |
| errorMessageColor | error message color when the slider was in error state |
| disabledErrorMessageColor | error message color when disabled |
| startLabelIconColor | slider start label icon color |
| disabledStartLabelIconColor | slider start label icon color when disabled |
| focusedStartLabelIconColor | slider start label icon color when focused |
| errorStartLabelIconColor | slider start label icon color when it was in error state |
| endLabelIconColor | slider end label icon color |
| disabledEndLabelIconColor | slider end label icon color when disabled |
| focusedEndLabelIconColor | slider end label icon color when focused |
| errorEndLabelIconColor | slider end label icon color when it was in error state |
| startLabelIconBackgroundColor | the background color of the start label icon |
| endLabelIconBackgroundColor | the background color of the end label icon |
| textInputFieldColor | a [FioriTextFieldColors](../../com.sap.cloud.mobile.fiori.compose.text.ui/-fiori-text-field-colors/index.md) instance to represent the colors used by a text input and its parts in different states |
| inlineNoticeColors | an [InlineNoticeColors](../../com.sap.cloud.mobile.fiori.compose.inlinenotice.ui/-inline-notice-colors/index.md) instance to represent the colors used by the inline notice in the slider form cell |
