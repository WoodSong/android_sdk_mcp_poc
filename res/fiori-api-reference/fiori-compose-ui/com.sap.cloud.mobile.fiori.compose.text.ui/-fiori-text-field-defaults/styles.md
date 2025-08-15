//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.text.ui](../index.md)/[FioriTextFieldDefaults](index.md)/[styles](styles.md)

# styles

[JVM]\

@Composable

fun [styles](styles.md)(topPadding: Dp = 0.dp, bottomPadding: Dp = 0.dp, startPaddingOnPhone: Dp = 0.dp, endPaddingOnPhone: Dp = 0.dp, startPaddingOnTablet: Dp = 0.dp, endPaddingOnTablet: Dp = 0.dp, topSpaceHeight: Dp = 12.dp, bottomSpaceHeight: Dp = 12.dp, labelHeight: Dp = 24.dp, labelTextFieldGapHeight: Dp = 4.dp, labelPaddingValues: PaddingValues = PaddingValues(
            start = getHorizontalPaddingBasedOnWindowWidthSize(),
            end = getHorizontalPaddingBasedOnWindowWidthSize()
        ), isLabelVisible: Boolean = true, helperTextFieldHeight: Dp = 20.dp, textFieldHelperGapHeight: Dp = 4.dp, helperTextPaddingValues: PaddingValues = PaddingValues(
            start = 16.dp + getHorizontalPaddingBasedOnWindowWidthSize(),
            end = getHorizontalPaddingBasedOnWindowWidthSize()
        ), characterCounterPaddingValues: PaddingValues = PaddingValues(
            start = 16.dp,
            end = 16.dp + getHorizontalPaddingBasedOnWindowWidthSize()
        ), noteTextFieldMaxHeight: Dp = 168.dp, noteTextFieldMinHeight: Dp = 96.dp, noteTextFieldMaxLines: Int = 6, noteTextFieldTrailingIconPaddingValues: PaddingValues = PaddingValues(
            vertical = 16.dp
        ), noteTextFieldTrailingIconYWeight: Float = 0.0f, innerTextFieldHeight: Dp = 56.dp, innerTextFieldCornerRadius: Dp = 8.dp, innerTextFieldPaddingValues: PaddingValues = PaddingValues(
            start = getHorizontalPaddingBasedOnWindowWidthSize(),
            end = getHorizontalPaddingBasedOnWindowWidthSize()
        ), innerTextFieldBorderWidth: Dp = 1.dp, focusedInnerTextFieldBorderWidth: Dp = 2.dp, inactiveInnerTextFieldBorderWidth: Dp = 0.dp, trailingIconHeight: Dp = 24.dp, trailingIconWidth: Dp = 24.dp, trailingIconTouchHeight: Dp = 48.dp, trailingIconTouchWidth: Dp = 48.dp, leadingIconHeight: Dp = 24.dp, leadingIconWidth: Dp = 24.dp, leadingIconTouchHeight: Dp = 48.dp, leadingIconTouchWidth: Dp = 48.dp, invisibleLabelContentDesc: String? = null, invisibleCharacterCountLabelContentDesc: String? = null, invisibleCharacterCountMessage: String? = null, enableLandscapeInput: Boolean = false, landscapeInputPlaceholder: String? = null, landscapeInputMaxCharacterCounter: Int? = 2000, inlineNoticeStyles: [InlineNoticeStyles](../../com.sap.cloud.mobile.fiori.compose.inlinenotice.ui/-inline-notice-styles/index.md) = InlineNoticeDefaults.styles()): [FioriTextFieldStyles](../-fiori-text-field-styles/index.md)

Creates a [FioriTextFieldStyles](../-fiori-text-field-styles/index.md) that represents the different style like height, width and padding used in parts of the text field in different states.

#### Parameters

JVM

| | |
|---|---|
| topPadding | fiori text field container top padding |
| bottomPadding | fiori text field container bottom padding |
| startPaddingOnPhone | fiori text field container start padding for phone device |
| endPaddingOnPhone | fiori text field container end padding for phone device |
| startPaddingOnTablet | fiori text field container start padding for tablet |
| endPaddingOnTablet | fiori text field container end padding for tablet |
| topSpaceHeight | the height of space above label |
| bottomSpaceHeight | the height of space below the text field or helper text |
| labelHeight | label height |
| labelTextFieldGapHeight | the height of space between the label and text field. It will be ignored when the label was hidden by false setting for parameter 'isLabelVisible' below. |
| labelPaddingValues | paddings of the label |
| isLabelVisible | whether the label is visible or not. By default, it was true. When it was false, the label will be hidden even it was set in [FioriTextFieldContent](../../com.sap.cloud.mobile.fiori.compose.text.model/-fiori-text-field-content/index.md). |
| helperTextFieldHeight | helper text height |
| textFieldHelperGapHeight | the height of space between the text field and helper text or error message |
| helperTextPaddingValues | paddings of the helper text |
| characterCounterPaddingValues | paddings of the character counter |
| noteTextFieldMaxHeight | max height for note text field |
| noteTextFieldMinHeight | min height for note text field |
| noteTextFieldMaxLines | max lines for note text field |
| noteTextFieldTrailingIconPaddingValues | paddings of the note text field trailing icon. The horizontal padding was ignored. The vertical padding was used to set the space between the icon and the text field according to the below parameter, noteTextFieldTrailingIconYWeight. |
| noteTextFieldTrailingIconYWeight | the y weight of the trailing icon. It's value was between -0.5f and 0.5f. By default, it was 0f and the icon was always center vertical in the text field even the height of text field changed. To set it -0.5f will move the icon to the top of the text field(top padding above declared with parameter, noteTextFieldTrailingIconPaddingValues , was used in the case), and 0.5f will move the icon to the bottom of the text field((bottom padding above declared with parameter, noteTextFieldTrailingIconPaddingValues, was used in the case). |
| innerTextFieldHeight | text field height |
| innerTextFieldCornerRadius | text field corner radius |
| innerTextFieldPaddingValues | paddings of the inner text field |
| innerTextFieldBorderWidth | the border width of the inner text field |
| focusedInnerTextFieldBorderWidth | the border width of the inner text field when it get focus |
| inactiveInnerTextFieldBorderWidth | the border width of the inner text field when it was in disable and readonly state |
| trailingIconHeight | trailing icon height |
| trailingIconWidth | trailing icon width |
| trailingIconTouchHeight | trailing icon touch height. It shouldn't less than trailingIconHeight and 48.dp. |
| trailingIconTouchWidth | trailing icon touch width. It shouldn't less than trailingIconWidth and 48.dp. |
| leadingIconHeight | leading icon height |
| leadingIconWidth | leading icon width |
| leadingIconTouchHeight | leading icon touch height. It shouldn't less than leadingIconHeight and 48.dp. |
| leadingIconTouchWidth | leading icon touch width. It shouldn't less than leadingIconWidth and 48.dp. |
| invisibleLabelContentDesc | an optional content description for the accessibility of an invisible label. It is only effective when the `isVisibleLabel` property is set to `false`. |
| invisibleCharacterCountLabelContentDesc | optional content description for the accessibility of the invisible character count. It will be used when the `FioriSimpleTextField` or `FioriNoteTextField` is focused. The default content description for characters count with a non-null `maxCharacterCounter` in `FioriTextFieldContent` will be ignored when this is set. Typically, its value should be something like '100 of 300 characters entered' or 'end of input count reached'. |
| invisibleCharacterCountMessage | an optional content description for enhancing the accessibility of the invisible character count. It will be used when the inner text field is focused or tapped. For example, you might set it as 'X characters left'. |
| enableLandscapeInput | whether allow full-screen dialog for text field input when in landscape orientation and the window's height is compact. By default, it was false. |
| landscapeInputPlaceholder | the placeholder text for the input field that appears in a full-screen dialog when in landscape orientation. This will only take effect when 'enableLandscapeInput' is set to true. |
| landscapeInputMaxCharacterCounter | the maximum character count for the text field that appears in a full-screen dialog when in landscape orientation. This will only take effect when 'enableLandscapeInput' is set to true. |
| inlineNoticeStyles | the styles used in the inline notice |
