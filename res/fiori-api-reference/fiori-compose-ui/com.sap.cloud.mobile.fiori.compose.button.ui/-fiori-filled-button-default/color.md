//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.button.ui](../index.md)/[FioriFilledButtonDefault](index.md)/[color](color.md)

# color

[JVM]\

@Composable

fun [color](color.md)(backgroundColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorS2, textColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT5, focusedBorderColor: Color = defaultBorderColor(), stateLayerColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorS1, rippleColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorR1, hoveredAlpha: Float = 0.08f, focusedAlpha: Float = 0.12f, disabledAlpha: Float = 0.5f, iconColor: Color = textColor, tooltipBackgroundColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorS3, tooltipContentColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT5): [FioriButtonColor](../-fiori-button-color/index.md)

Create a [FioriButtonColor](../-fiori-button-color/index.md) that defines the default colors used by [FioriFilledButton](../-fiori-filled-button.md).

#### Parameters

JVM

| | |
|---|---|
| backgroundColor | the color of the background container |
| textColor | the color of the button text |
| focusedBorderColor | the border color when button is focused |
| stateLayerColor | the color of state layer when button is focused or hovered |
| rippleColor | the color of ripple when button is pressed |
| hoveredAlpha | The opacity of hovered effect. Default is 0.08f. |
| focusedAlpha | The opacity of focused effect. Default is 0.12f. |
| disabledAlpha | The opacity of disabled effect. Default is 0.5f. |
| iconColor | the color of the button icon |
| tooltipBackgroundColor | The background color of the tooltip. |
| tooltipContentColor | The content color of the tooltip. |
