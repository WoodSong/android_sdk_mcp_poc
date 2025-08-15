//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.sort.ui](../index.md)/[FioriMultiSortDefaults](index.md)/[styles](styles.md)

# styles

[JVM]\

@Composable

fun [styles](styles.md)(containerPaddingValues: PaddingValues = PaddingValues(
            vertical = 14.dp,
            horizontal = getHorizontalPaddingBasedOnWindowWidthSize()
        ), labelHeight: Dp = 20.dp, labelCriteriaSpaceHeight: Dp = 2.dp, criteriaHelperTextSpaceHeight: Dp = 2.dp, helperTextHeight: Dp = 16.dp, dragHandleImageHeight: Dp = 24.dp, dragHandleImageWidth: Dp = 24.dp, criteriaStartSpaceWidth: Dp = 20.dp, orderLabelDragHandleSpaceWidth: Dp = 16.dp, criterionRowHeight: Dp = 48.dp, criterionRowPaddingValues: PaddingValues = PaddingValues(
            start = if (isWindowSizeMediumOrExpanded()) 6.dp else 4.dp,
            end = getHorizontalPaddingBasedOnWindowWidthSize()
        ), orderDirectionLabelPaddings: PaddingValues = PaddingValues(start = 4.dp, end = 4.dp), draggingItemShadowElevation: Dp = 1.dp, alphaForDisabled: Float = 0.5f, alphaForEnabled: Float = 1.0f, focusBorderWidth: Dp = 2.dp): [FioriMultiSortStyles](../-fiori-multi-sort-styles/index.md)

Creates a [FioriMultiSortStyles](../-fiori-multi-sort-styles/index.md) that represents the different padding, height and weight used in parts of the [FioriMultiSort](../-fiori-multi-sort.md).

#### Parameters

JVM

| | |
|---|---|
| containerPaddingValues | padding of the container |
| labelHeight | height of label |
| labelCriteriaSpaceHeight | the space height between label and criteria block |
| criteriaHelperTextSpaceHeight | the space height between criteria block and helper text |
| helperTextHeight | the height of helper text |
| dragHandleImageHeight | the image height of the drag handle image |
| dragHandleImageWidth | the image width of the drag handle image |
| criteriaStartSpaceWidth | the space width before the criteria label and after the check box |
| orderLabelDragHandleSpaceWidth | the space width before the drag handle image and after the sort order direction label |
| criterionRowHeight | the height of the row to present a sort criterion |
| criterionRowPaddingValues | the padding of the row to present a sort criterion |
| orderDirectionLabelPaddings | the padding of the sort order direction label |
| draggingItemShadowElevation | the shadow elevation for dragging row item |
| alphaForDisabled | to control the transparent of the control when it was disabled |
| alphaForEnabled | to control the transparent of the control when it was enabled |
| focusBorderWidth | the width of the focus border when the control get focused with keyboard. Default is 2.dp. |
