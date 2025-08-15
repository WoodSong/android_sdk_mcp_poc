//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.sort.ui](../index.md)/[FioriMultiSortDefaults](index.md)/[colors](colors.md)

# colors

[JVM]\

@Composable

fun [colors](colors.md)(focusedContainerBackgroundColor: Color = Color(236, 236, 236), labelColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT2, disabledLabelColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT2, errorLabelColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorSemanticNegative, criterionLabelColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT1, disabledCriterionLabelColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT2, errorCriterionLabelColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT2, errorMessageColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorSemanticNegative, disabledErrorMessageColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorSemanticNegative, helperTextColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT2, disabledHelperTextColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT2, orderDirectionLabelColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT4, disabledOrderDirectionLabelColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT4, criterionRippleColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT4, orderDirectionLabelRippleColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT4, draggingItemBackgroundColor: Color = if (isSystemInDarkTheme()) Color(0xFF8396A8).copy(alpha = 0.30f) else Color(
            0xFF8396A8
        ).copy(alpha = 0.16f), criterionCheckmarkColors: CheckboxColors = CheckboxDefaults.colors(
            checkedColor = MaterialTheme.fioriHorizonAttributes.SapFioriColorT4,
            uncheckedColor = MaterialTheme.fioriHorizonAttributes.SapFioriColorBorderDefault,
            checkmarkColor =  if (isSystemInDarkTheme()) Color.Black else Color.White
        )): [FioriMultiSortColors](../-fiori-multi-sort-colors/index.md)

Creates a [FioriMultiSortColors](../-fiori-multi-sort-colors/index.md) that represents the different colors used in parts of the [FioriMultiSort](../-fiori-multi-sort.md) in different states.

#### Parameters

JVM

| | |
|---|---|
| focusedContainerBackgroundColor | the container's background color when it was get focus with tab key |
| labelColor | color of the label |
| disabledLabelColor | color of the label when the control was disabled |
| errorLabelColor | color of the label when control was in error state |
| criterionLabelColor | color of the criterion label |
| disabledCriterionLabelColor | color of the criterion label when control was disabled |
| errorCriterionLabelColor | color of the criterion label when control was in error state |
| errorMessageColor | color of the error message |
| disabledErrorMessageColor | color of the error message when the control was disabled |
| helperTextColor | color of the helper text |
| disabledHelperTextColor | color of the helper text when the control was disabled |
| orderDirectionLabelColor | color of the sort order direction label |
| disabledOrderDirectionLabelColor | color of the sort order direction label when the control was disabled |
| criterionRippleColor | the ripple color when the criterion row was clicked |
| orderDirectionLabelRippleColor | the ripple color when the sort order direction label was clicked |
| draggingItemBackgroundColor | the background color of the row item when the row was dragging |
| criterionCheckmarkColors | the CheckboxColors |
