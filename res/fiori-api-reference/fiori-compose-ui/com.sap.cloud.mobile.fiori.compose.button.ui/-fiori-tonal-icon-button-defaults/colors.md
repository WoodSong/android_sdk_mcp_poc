//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.button.ui](../index.md)/[FioriTonalIconButtonDefaults](index.md)/[colors](colors.md)

# colors

[JVM]\

@Composable

fun [colors](colors.md)(containerColor: Color = Color.Unspecified, contentColor: Color = Color.Unspecified, disabledContainerColor: Color = Color.Unspecified, disabledContentColor: Color = Color.Unspecified, labeledRippleColor: Color = Color.Unspecified, iconOnlyRippleColor: Color = Color.Unspecified, labelColor: Color = Color.Unspecified, disabledLabelColor: Color = Color.Unspecified, focusBackgroundColor: Color = Color.Unspecified, focusBorderColor: Color = Color.Unspecified, tooltipBackgroundColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorS3, tooltipContentColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT5): [FioriTonalIconButtonColors](../-fiori-tonal-icon-button-colors/index.md)

Creates a [FioriTonalIconButtonColors](../-fiori-tonal-icon-button-colors/index.md) object that represents the default colors used in the [FioriTonalIconButton](../-fiori-tonal-icon-button.md).

#### Parameters

JVM

| | |
|---|---|
| containerColor | The color of the icon's container. The default is `MaterialTheme.fioriHorizonAttributes.SapFioriColorS4` for the Neutral semantic type, `MaterialTheme.fioriHorizonAttributes.SapFioriColorSemanticNegativeBackground` for the Negative semantic type, `MaterialTheme.fioriHorizonAttributes.SapFioriColorS5` for the Tint semantic type. |
| contentColor | The color of the icon's content. The default is `MaterialTheme.fioriHorizonAttributes.SapFioriColorT1` for the Neutral semantic type, `MaterialTheme.fioriHorizonAttributes.SapFioriColorSemanticNegative` for the Negative semantic type, and `MaterialTheme.fioriHorizonAttributes.SapFioriColorT4` for the Tint semantic type. |
| disabledContainerColor | The color of the icon's container when in the disabled state. The default is `containerColor` with 50% opacity. |
| disabledContentColor | The color of the icon's content when in the disabled state. The default is `contentColor` with 50% opacity. |
| labeledRippleColor | The color of the ripple effect for icon button with a label. The default is `MaterialTheme.fioriHorizonAttributes.SapFioriColorR2` for the Neutral semantic type, `MaterialTheme.fioriHorizonAttributes.SapFioriColorR4` for the Negative semantic type, `MaterialTheme.fioriHorizonAttributes.SapFioriColorR3` for the Tint semantic type. |
| iconOnlyRippleColor | The color of the ripple effect for icon button with only an icon. The default is `MaterialTheme.fioriHorizonAttributes.SapFioriColorR2` for the Neutral semantic type, `MaterialTheme.fioriHorizonAttributes.SapFioriColorR4` for the Negative semantic type, `MaterialTheme.fioriHorizonAttributes.SapFioriColorR3` for the Tint semantic type. |
| labelColor | The color of the label. The default is `MaterialTheme.fioriHorizonAttributes.SapFioriColorT1` for the Neutral semantic type, `MaterialTheme.fioriHorizonAttributes.SapFioriColorSemanticNegative` for the Negative semantic type, `MaterialTheme.fioriHorizonAttributes.SapFioriColorT4` for the Tint semantic type. |
| disabledLabelColor | The color of the label in disabled state. The default is `labelColor` with 50% opacity. |
| focusBackgroundColor | The background color when in the focus state. The default is `MaterialTheme.fioriHorizonAttributes.SapFioriColorS4` with 12% opacity for the Neutral semantic type, `MaterialTheme.fioriHorizonAttributes.SapFioriColorR4` with 12% opacity for the Negative semantic type, `MaterialTheme.fioriHorizonAttributes.SapFioriColorR3` with 12% opacity for the Tint semantic type. |
| focusBorderColor | The border color when in the focus state. The default is `SapHorizonGray9` for light mode, `SapHorizonGray1` for dark mode. |
| tooltipBackgroundColor | The background color of the tooltip. The default is &quot;MaterialTheme.fioriHorizonAttributes.SapFioriColorS3&quot; |
| tooltipContentColor | The content color of the tooltip. The default is &quot;MaterialTheme.fioriHorizonAttributes.SapFioriColorT5&quot; |
