//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.button.ui](../index.md)/[FioriExtendedFloatActionButtonDefaults](index.md)/[primaryColors](primary-colors.md)

# primaryColors

[JVM]\

@Composable

fun [primaryColors](primary-colors.md)(containerColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorS2, contentColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT5, subContainerColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorS2, subContentColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT5, disabledContainerColor: Color = Color.Unspecified, disabledContentColor: Color = Color.Unspecified, labelColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT5, focusBackgroundColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorS2.copy(
            alpha = 0.12f
        ), tooltipBackgroundColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorS3, tooltipContentColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT5, focusBorderColor: Color = defaultFABBorderColor()): [FioriExtendedFABColors](../-fiori-extended-f-a-b-colors/index.md)

A composable function that provides custom primary style colors for a Fiori Floating Action Button (FAB).

#### Return

An instance of [FioriExtendedFABColors](../-fiori-extended-f-a-b-colors/index.md) that contains the provided colors.

#### Parameters

JVM

| | |
|---|---|
| containerColor | The color of the FAB container. The default value is `MaterialTheme.fioriHorizonAttributes.SapFioriColorS2`. |
| contentColor | The color of the FAB content (icon). The default value is `MaterialTheme.fioriHorizonAttributes.SapFioriColorT5`. |
| subContainerColor | The color of the sub-FAB container. The default value is `MaterialTheme.fioriHorizonAttributes.SapFioriColorS4`. |
| subContentColor | The color of the sub-FAB content. The default value is `MaterialTheme.fioriHorizonAttributes.SapFioriColorBorderButton`. |
| disabledContainerColor | The color of the FAB container when disabled. The default value is `Color.Unspecified`. |
| disabledContentColor | The color of the FAB content when disabled. The default value is `Color.Unspecified`. |
| labelColor | The color of the FAB label. The default value is `MaterialTheme.fioriHorizonAttributes.SapFioriColorT5`. |
| focusBackgroundColor | The background color of the FAB when focused. The default value is `MaterialTheme.fioriHorizonAttributes.SapFioriColorS2` with 12% opacity. |
| tooltipBackgroundColor | The background color of the FAB tooltip. The default value is `MaterialTheme.fioriHorizonAttributes.SapFioriColorBackground`. |
| tooltipContentColor | The color of the content inside the FAB tooltip. The default value is `MaterialTheme.fioriHorizonAttributes.SapFioriColorS3`. |
| focusBorderColor | The border color of the FAB when focused. The default value is the default border color. |
