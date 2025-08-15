//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.slider.ui](../index.md)/[FioriSliderColors](index.md)

# FioriSliderColors

[JVM]\
@Stable

interface [FioriSliderColors](index.md)

Represents the colors used by a [FioriSlider](../-fiori-slider.md),[FioriIconSlider](../-fiori-icon-slider.md) and [FioriEditableSlider](../-fiori-editable-slider.md) and its parts in different states See [FioriSliderDefaults.colors](../-fiori-slider-defaults/colors.md) for the default implementation that follows Material specifications.

## Functions

| Name | Summary |
|---|---|
| [endLabelColor](end-label-color.md) | [JVM]<br>@Composable<br>abstract fun [endLabelColor](end-label-color.md)(enabled: Boolean): State&lt;Color&gt;<br>Represents the color used for the end label, depending on enabled. |
| [endLabelIconBackgroundColor](end-label-icon-background-color.md) | [JVM]<br>@Composable<br>abstract fun [endLabelIconBackgroundColor](end-label-icon-background-color.md)(): State&lt;Color&gt;<br>Represents the background color used for the end label icon |
| [endLabelIconColor](end-label-icon-color.md) | [JVM]<br>@Composable<br>abstract fun [endLabelIconColor](end-label-icon-color.md)(enabled: Boolean, isFocused: Boolean, isError: Boolean): State&lt;Color&gt;<br>Represents the color used for the end icon, depending on enabled, focused and error. |
| [errorMessageColor](error-message-color.md) | [JVM]<br>@Composable<br>abstract fun [errorMessageColor](error-message-color.md)(enabled: Boolean): State&lt;Color&gt;<br>Represents the color used for the error message, depending on enabled. |
| [helperTextColor](helper-text-color.md) | [JVM]<br>@Composable<br>abstract fun [helperTextColor](helper-text-color.md)(enabled: Boolean): State&lt;Color&gt;<br>Represents the color used for the helper text, depending on enabled. |
| [inlineNoticeColors](inline-notice-colors.md) | [JVM]<br>@Composable<br>abstract fun [inlineNoticeColors](inline-notice-colors.md)(): State&lt;[InlineNoticeColors](../../com.sap.cloud.mobile.fiori.compose.inlinenotice.ui/-inline-notice-colors/index.md)&gt;<br>Represents the [InlineNoticeColors](../../com.sap.cloud.mobile.fiori.compose.inlinenotice.ui/-inline-notice-colors/index.md) used for the inline notice in the slider form cell. |
| [labelColor](label-color.md) | [JVM]<br>@Composable<br>abstract fun [labelColor](label-color.md)(enabled: Boolean, isError: Boolean): State&lt;Color&gt;<br>Represents the color used for the slider's label, depending on enabled and error. |
| [selectedValueColor](selected-value-color.md) | [JVM]<br>@Composable<br>abstract fun [selectedValueColor](selected-value-color.md)(enabled: Boolean): State&lt;Color&gt;<br>Represents the color used for the selected slider value, depending on enabled. |
| [sliderColor](slider-color.md) | [JVM]<br>@Composable<br>abstract fun [sliderColor](slider-color.md)(): SliderColors<br>Represents the color used for the slider. |
| [startLabelColor](start-label-color.md) | [JVM]<br>@Composable<br>abstract fun [startLabelColor](start-label-color.md)(enabled: Boolean): State&lt;Color&gt;<br>Represents the color used for the start label, depending on enabled. |
| [startLabelIconBackgroundColor](start-label-icon-background-color.md) | [JVM]<br>@Composable<br>abstract fun [startLabelIconBackgroundColor](start-label-icon-background-color.md)(): State&lt;Color&gt;<br>Represents the background color used for the start label icon |
| [startLabelIconColor](start-label-icon-color.md) | [JVM]<br>@Composable<br>abstract fun [startLabelIconColor](start-label-icon-color.md)(enabled: Boolean, isFocused: Boolean, isError: Boolean): State&lt;Color&gt;<br>Represents the color used for the start icon, depending on enabled, focused and error. |
| [textInputFiledColor](text-input-filed-color.md) | [JVM]<br>@Composable<br>abstract fun [textInputFiledColor](text-input-filed-color.md)(): [FioriTextFieldColors](../../com.sap.cloud.mobile.fiori.compose.text.ui/-fiori-text-field-colors/index.md)<br>Represents the [FioriTextFieldColors](../../com.sap.cloud.mobile.fiori.compose.text.ui/-fiori-text-field-colors/index.md) used for the edit text input. |
