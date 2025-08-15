//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.button.ui](../index.md)/[FioriFloatActionButtonDefaults](index.md)/[secondaryColors](secondary-colors.md)

# secondaryColors

[JVM]\

@Composable

fun [secondaryColors](secondary-colors.md)(containerColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorS4, contentColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT1, subContainerColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorS4, subContentColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT1, disabledContainerColor: Color = Color.Unspecified, disabledContentColor: Color = Color.Unspecified, focusBackgroundColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT6, tooltipBackgroundColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorS3, tooltipContentColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT5, focusBorderColor: Color = defaultFABBorderColor()): [FioriFABColors](../-fiori-f-a-b-colors/index.md)

Creates a [FioriFABColors](../-fiori-f-a-b-colors/index.md) object that represents the default secondary style colors used in the [FioriFloatActionButton](../-fiori-float-action-button.md).

#### Parameters

JVM

| | |
|---|---|
| containerColor | The color of the icon's container. The default is `MaterialTheme.fioriHorizonAttributes.SapFioriColorS2`. |
| contentColor | The color of the icon's content. The default is `MaterialTheme.fioriHorizonAttributes.SapFioriColorT5`. |
| subContainerColor | The color of the sub icon's container. The default is `MaterialTheme.fioriHorizonAttributes.SapFioriColorS4`. |
| subContentColor | The color of the sub icon's content. The default is `MaterialTheme.fioriHorizonAttributes.SapFioriColorBorderButton`. |
| disabledContainerColor | The color of the icon's container when in the disabled state. The default Color.Unspecified. |
| disabledContentColor | The color of the icon's content when in the disabled state. The default is Color.Unspecified. |
| focusBackgroundColor | The background color when in the focus state. The default is `MaterialTheme.fioriHorizonAttributes.SapFioriColorT6`. |
| tooltipBackgroundColor | The background color of the tooltip. The default is `MaterialTheme.fioriHorizonAttributes.SapFioriColorBackground`. |
| tooltipContentColor | The content color of the tooltip. The default is `MaterialTheme.fioriHorizonAttributes.SapFioriColorS3`. |
| focusBorderColor | The border color when in the focus state. The default is `SapHorizonGray9` for light mode, `SapHorizonGray1` for dark mode. |
