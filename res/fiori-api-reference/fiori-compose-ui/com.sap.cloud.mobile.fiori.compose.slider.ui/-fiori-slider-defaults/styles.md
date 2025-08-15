//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.slider.ui](../index.md)/[FioriSliderDefaults](index.md)/[styles](styles.md)

# styles

[JVM]\

@Composable

fun [styles](styles.md)(topPadding: Dp = 0.dp, bottomPadding: Dp = 0.dp, startPaddingOnPhone: Dp = 0.dp, endPaddingOnPhone: Dp = 0.dp, startPaddingOnTablet: Dp = 0.dp, endPaddingOnTablet: Dp = 0.dp, topSpaceHeight: Dp = 12.dp, bottomSpaceHeight: Dp = 12.dp, labelHeight: Dp = 24.dp, labelPaddingValues: PaddingValues = PaddingValues(
            start = getHorizontalPaddingBasedOnWindowWidthSize(),
            end = getHorizontalPaddingBasedOnWindowWidthSize()
        ), sliderHeight: Dp = 48.dp, sliderContainerPaddingValues: PaddingValues = PaddingValues(
            start = getHorizontalPaddingBasedOnWindowWidthSize(),
            end = getHorizontalPaddingBasedOnWindowWidthSize()
        ), helperTextContainerPaddingValues: PaddingValues = PaddingValues(
            start = getHorizontalPaddingBasedOnWindowWidthSize(),
            end = getHorizontalPaddingBasedOnWindowWidthSize()
        ), errorMessageHeight: Dp = 20.dp, errorIconHeight: Dp = 16.dp, errorIconWidth: Dp = 16.dp, iconHeight: Dp = 24.dp, iconWidth: Dp = 24.dp, iconTouchHeight: Dp = 48.dp, iconTouchWidth: Dp = 48.dp, textFieldMinWidth: Dp = 48.dp, textInputFieldStyles: [FioriTextFieldStyles](../../com.sap.cloud.mobile.fiori.compose.text.ui/-fiori-text-field-styles/index.md) = FioriTextFieldDefaults.styles(
            innerTextFieldHeight = 40.dp
        ), startLabelMaxLines: Int = Int.MAX_VALUE, endLabelMaxLines: Int = Int.MAX_VALUE, startLabelIconBackgroundShape: Shape = RectangleShape, endLabelIconBackgroundShape: Shape = RectangleShape, focusedContainerBorderWidth: Dp = 0.dp, inlineNoticeStyles: [InlineNoticeStyles](../../com.sap.cloud.mobile.fiori.compose.inlinenotice.ui/-inline-notice-styles/index.md) = InlineNoticeDefaults.styles()): [FioriSliderStyles](../-fiori-slider-styles/index.md)

Creates a [FioriSliderStyles](../-fiori-slider-styles/index.md) that represents the different padding, height and weight used in parts of the slider form cell.

#### Parameters

JVM

| | |
|---|---|
| topPadding | top padding of the slider |
| bottomPadding | bottom padding of the slider |
| startPaddingOnPhone | start padding of the slider on the phone |
| endPaddingOnPhone | end padding of the slider on the phone |
| startPaddingOnTablet | start padding of the slider on the tablet |
| endPaddingOnTablet | end padding of the slider on the tablet |
| topSpaceHeight | the height of space above label |
| bottomSpaceHeight | the height of space below the text field or helper text |
| labelHeight | slider label height |
| labelPaddingValues | paddings of the label |
| sliderHeight | slider field height |
| sliderContainerPaddingValues | paddings of the slider field |
| helperTextContainerPaddingValues | paddings of the helper text container which contains the helper text or error message. |
| errorMessageHeight | error message field height |
| errorIconHeight | error icon height |
| errorIconWidth | error icon width |
| iconHeight | start/end icon height |
| iconWidth | start/end icon width |
| iconTouchHeight | actionable start/end icon touch height |
| iconTouchWidth | actionable start/end icon touch width |
| textFieldMinWidth | edit text field min width |
| textInputFieldStyles | a [FioriTextFieldStyles](../../com.sap.cloud.mobile.fiori.compose.text.ui/-fiori-text-field-styles/index.md) instance to represent the styles used by a text input form cell and its parts in different states |
| focusedContainerBorderWidth | the width of slider container border when the slider get focus in enabled or readonly state |
| inlineNoticeStyles | an [InlineNoticeStyles](../../com.sap.cloud.mobile.fiori.compose.inlinenotice.ui/-inline-notice-styles/index.md) instance to represent the styles used by the inline notice in the slider form cell |
