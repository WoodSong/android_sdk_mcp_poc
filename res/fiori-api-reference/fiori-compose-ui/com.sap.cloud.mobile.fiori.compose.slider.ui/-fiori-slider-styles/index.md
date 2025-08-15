//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.slider.ui](../index.md)/[FioriSliderStyles](index.md)

# FioriSliderStyles

[JVM]\
@Stable

interface [FioriSliderStyles](index.md)

Represents the styles used by a [FioriSlider](../-fiori-slider.md),[FioriIconSlider](../-fiori-icon-slider.md) and [FioriEditableSlider](../-fiori-editable-slider.md) and its parts in different states See [FioriSliderDefaults.styles](../-fiori-slider-defaults/styles.md) for the default implementation that follows Material specifications.

## Functions

| Name | Summary |
|---|---|
| [alpha](alpha.md) | [JVM]<br>@Composable<br>abstract fun [alpha](alpha.md)(enabled: Boolean): State&lt;Float&gt;<br>Represents the alpha used for the slider, depends on enabled. |
| [bottomSpaceHeight](bottom-space-height.md) | [JVM]<br>@Composable<br>abstract fun [bottomSpaceHeight](bottom-space-height.md)(): State&lt;Dp&gt;<br>Represents the bottom space height below the inner slider or helper text |
| [containerBorderWidth](container-border-width.md) | [JVM]<br>@Composable<br>abstract fun [containerBorderWidth](container-border-width.md)(): State&lt;Dp&gt;<br>Represents the slider's container border width when the container get focus |
| [containerPadding](container-padding.md) | [JVM]<br>@Composable<br>abstract fun [containerPadding](container-padding.md)(): State&lt;PaddingValues&gt;<br>Represents the padding used for the slider container. |
| [endLabelIconBackgroundShape](end-label-icon-background-shape.md) | [JVM]<br>@Composable<br>abstract fun [endLabelIconBackgroundShape](end-label-icon-background-shape.md)(): State&lt;Shape&gt;<br>Represents the shape of the end label icon background |
| [endLabelMaxLines](end-label-max-lines.md) | [JVM]<br>@Composable<br>abstract fun [endLabelMaxLines](end-label-max-lines.md)(): State&lt;Int&gt;<br>Represents the max lines for the end label |
| [errorIconHeight](error-icon-height.md) | [JVM]<br>@Composable<br>abstract fun [errorIconHeight](error-icon-height.md)(): State&lt;Dp&gt;<br>Represents the height for the error icon. |
| [errorIconWidth](error-icon-width.md) | [JVM]<br>@Composable<br>abstract fun [errorIconWidth](error-icon-width.md)(): State&lt;Dp&gt;<br>Represents the width for the error icon. |
| [errorMessageHeight](error-message-height.md) | [JVM]<br>@Composable<br>abstract fun [errorMessageHeight](error-message-height.md)(): State&lt;Dp&gt;<br>Represents the height for error message. |
| [helperTextContainerPadding](helper-text-container-padding.md) | [JVM]<br>@Composable<br>abstract fun [helperTextContainerPadding](helper-text-container-padding.md)(): State&lt;PaddingValues&gt;<br>Represents the padding used for the helper text |
| [iconHeight](icon-height.md) | [JVM]<br>@Composable<br>abstract fun [iconHeight](icon-height.md)(): State&lt;Dp&gt;<br>Represents the height for the start/end icon. |
| [iconTouchHeight](icon-touch-height.md) | [JVM]<br>@Composable<br>abstract fun [iconTouchHeight](icon-touch-height.md)(): State&lt;Dp&gt;<br>Represents the touch height for the start/end icon. |
| [iconTouchWidth](icon-touch-width.md) | [JVM]<br>@Composable<br>abstract fun [iconTouchWidth](icon-touch-width.md)(): State&lt;Dp&gt;<br>Represents the touch width for the start/end icon. |
| [iconWidth](icon-width.md) | [JVM]<br>@Composable<br>abstract fun [iconWidth](icon-width.md)(): State&lt;Dp&gt;<br>Represents the width for the start/end icon. |
| [inlineNoticeStyles](inline-notice-styles.md) | [JVM]<br>@Composable<br>abstract fun [inlineNoticeStyles](inline-notice-styles.md)(): State&lt;[InlineNoticeStyles](../../com.sap.cloud.mobile.fiori.compose.inlinenotice.ui/-inline-notice-styles/index.md)&gt;<br>Represents the [InlineNoticeStyles](../../com.sap.cloud.mobile.fiori.compose.inlinenotice.ui/-inline-notice-styles/index.md) used for the styles of the inline notice in the slider form cell. |
| [labelHeight](label-height.md) | [JVM]<br>@Composable<br>abstract fun [labelHeight](label-height.md)(): State&lt;Dp&gt;<br>Represents the height used for the slider label. |
| [labelPadding](label-padding.md) | [JVM]<br>@Composable<br>abstract fun [labelPadding](label-padding.md)(): State&lt;PaddingValues&gt;<br>Represents the label paddings |
| [sliderContainerPadding](slider-container-padding.md) | [JVM]<br>@Composable<br>abstract fun [sliderContainerPadding](slider-container-padding.md)(): State&lt;PaddingValues&gt;<br>Represents the padding used for the slider field. |
| [sliderHeight](slider-height.md) | [JVM]<br>@Composable<br>abstract fun [sliderHeight](slider-height.md)(): State&lt;Dp&gt;<br>Represents the height used for the slider. |
| [startLabelIconBackgroundShape](start-label-icon-background-shape.md) | [JVM]<br>@Composable<br>abstract fun [startLabelIconBackgroundShape](start-label-icon-background-shape.md)(): State&lt;Shape&gt;<br>Represents the shape of the start label icon background |
| [startLabelMaxLines](start-label-max-lines.md) | [JVM]<br>@Composable<br>abstract fun [startLabelMaxLines](start-label-max-lines.md)(): State&lt;Int&gt;<br>Represents the max lines for the start label |
| [textFieldMinWidth](text-field-min-width.md) | [JVM]<br>@Composable<br>abstract fun [textFieldMinWidth](text-field-min-width.md)(): State&lt;Dp&gt;<br>Represents the min width for the edit text field |
| [textInputFieldStyle](text-input-field-style.md) | [JVM]<br>@Composable<br>abstract fun [textInputFieldStyle](text-input-field-style.md)(): [FioriTextFieldStyles](../../com.sap.cloud.mobile.fiori.compose.text.ui/-fiori-text-field-styles/index.md)<br>Represents the [FioriTextFieldStyles](../../com.sap.cloud.mobile.fiori.compose.text.ui/-fiori-text-field-styles/index.md) instance for styles used by edit text field |
| [topSpaceHeight](top-space-height.md) | [JVM]<br>@Composable<br>abstract fun [topSpaceHeight](top-space-height.md)(): State&lt;Dp&gt;<br>Represents the top space height above the label |
