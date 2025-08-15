//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.button.ui](../index.md)/[FioriFilledIconButtonDefaults](index.md)/[colors](colors.md)

# colors

[JVM]\

@Composable

fun [colors](colors.md)(containerColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorS2, contentColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT5, disabledContainerColor: Color = Color.Unspecified, disabledContentColor: Color = Color.Unspecified, labeledRippleColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorR3, iconOnlyRippleColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorR1, labelColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT4, disabledLabelColor: Color = Color.Unspecified, focusBackgroundColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorBorderSelected.copy(
            alpha = 0.12f
        ), focusBorderColor: Color = defaultBorderColor(), tooltipBackgroundColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorS3, tooltipContentColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT5): [FioriFilledIconButtonColors](../-fiori-filled-icon-button-colors/index.md)

Creates a [FioriFilledIconButtonColors](../-fiori-filled-icon-button-colors/index.md) object that represents the default colors used in the [FioriFilledIconButton](../-fiori-filled-icon-button.md).

#### Parameters

JVM

| | |
|---|---|
| containerColor | The color of the icon's container. The default is `MaterialTheme.fioriHorizonAttributes.SapFioriColorS2`. |
| contentColor | The color of the icon's content. The default is `MaterialTheme.fioriHorizonAttributes.SapFioriColorT5`. |
| disabledContainerColor | The color of the icon's container when in the disabled state. The default is `containerColor` with 50% opacity. |
| disabledContentColor | The color of the icon's content when in the disabled state. The default is `contentColor` with 50% opacity. |
| labeledRippleColor | The color of the ripple effect for icon button with a label. The default is `MaterialTheme.fioriHorizonAttributes.SapFioriColorR3`. |
| iconOnlyRippleColor | The color of the ripple effect for icon button with only an icon. The default is `MaterialTheme.fioriHorizonAttributes.SapFioriColorR1`. |
| labelColor | The color of the label. The default is `MaterialTheme.fioriHorizonAttributes.SapFioriColorT4`. |
| disabledLabelColor | The color of the label in disabled state. The default is `labelColor` with 50% opacity. |
| focusBackgroundColor | The background color when in the focus state. The default is `MaterialTheme.fioriHorizonAttributes.SapFioriColorS2` with 12% opacity. |
| focusBorderColor | The border color when in the focus state. The default is `SapHorizonGray9` for light mode, `SapHorizonGray1` for dark mode. |
| tooltipBackgroundColor | The background color of the tooltip. The default is &quot;MaterialTheme.fioriHorizonAttributes.SapFioriColorS3&quot; |
| tooltipContentColor | The content color of the tooltip. The default is &quot;MaterialTheme.fioriHorizonAttributes.SapFioriColorT5&quot; |
