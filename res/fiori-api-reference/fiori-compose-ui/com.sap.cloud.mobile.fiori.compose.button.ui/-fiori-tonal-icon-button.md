//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.button.ui](index.md)/[FioriTonalIconButton](-fiori-tonal-icon-button.md)

# FioriTonalIconButton

[JVM]\

@Composable

fun [FioriTonalIconButton](-fiori-tonal-icon-button.md)(modifier: Modifier = Modifier, label: String? = null, onClick: () -&gt; Unit = {}, enabled: Boolean = true, shape: Shape = CircleShape, semanticType: [FioriButtonSemanticType](../com.sap.cloud.mobile.fiori.compose.button.model/-fiori-button-semantic-type/index.md) = FioriButtonSemanticType.Neutral, colors: [FioriTonalIconButtonColors](-fiori-tonal-icon-button-colors/index.md) = FioriTonalIconButtonDefaults.colors(), styles: [FioriTonalIconButtonStyles](-fiori-tonal-icon-button-styles/index.md) = FioriTonalIconButtonDefaults.styles(), textStyles: [FioriTonalIconButtonTextStyles](-fiori-tonal-icon-button-text-styles/index.md) = FioriTonalIconButtonDefaults.textStyles(), interactionSource: MutableInteractionSource = remember { MutableInteractionSource() }, iconContent: @Composable(modifier: Modifier, tint: Color) -&gt; Unit)

A tonal type of Fiori Icon Button. It contains an icon and an optional label at the bottom.

#### Parameters

JVM

| | |
|---|---|
| modifier | The Modifier to be applied to this Fiori Icon Button. |
| label | An optional label at the bottom of the icon. |
| onClick | This is called when the Fiori Icon Button is clicked. |
| enabled | This controls the enabled state of the Fiori Icon Button. |
| shape | The shape of the icon. Note that the default ripple shape is CircleShape and cannot be customized. |
| semanticType | This defines the semantic type. The default is [FioriButtonSemanticType.Neutral](../com.sap.cloud.mobile.fiori.compose.button.model/-fiori-button-semantic-type/-neutral/index.md). |
| colors | The [FioriTonalIconButtonColors](-fiori-tonal-icon-button-colors/index.md) that will be used to determine the colors used for this Fiori Icon Button. Use [FioriTonalIconButtonDefaults.colors](-fiori-tonal-icon-button-defaults/colors.md) to customize colors. |
| styles | The [FioriTonalIconButtonStyles](-fiori-tonal-icon-button-styles/index.md) that will be used to determine the styles used for this Fiori Icon Button. Use [FioriTonalIconButtonDefaults.styles](-fiori-tonal-icon-button-defaults/styles.md) to customize styles. |
| textStyles | The [FioriTonalIconButtonTextStyles](-fiori-tonal-icon-button-text-styles/index.md) that will be used to determine the text styles of the label. Use [FioriTonalIconButtonDefaults.textStyles](-fiori-tonal-icon-button-defaults/text-styles.md) to customize text styles. |
| interactionSource | The MutableInteractionSource used to observe interactions and customize the appearance/behavior of the Fiori Icon Button in different states. |
| iconContent | The content of the icon, typically an Icon Composable. You should apply the modifier and tint to the Icon composable to adopt the Fiori Theme. |

[JVM]\

@Composable

fun [FioriTonalIconButton](-fiori-tonal-icon-button.md)(modifier: Modifier = Modifier, label: String? = null, onClick: () -&gt; Unit = {}, enabled: Boolean = true, shape: Shape = CircleShape, semanticType: [FioriButtonSemanticType](../com.sap.cloud.mobile.fiori.compose.button.model/-fiori-button-semantic-type/index.md) = FioriButtonSemanticType.Neutral, colors: [FioriTonalIconButtonColors](-fiori-tonal-icon-button-colors/index.md) = FioriTonalIconButtonDefaults.colors(), styles: [FioriTonalIconButtonStyles](-fiori-tonal-icon-button-styles/index.md) = FioriTonalIconButtonDefaults.styles(), textStyles: [FioriTonalIconButtonTextStyles](-fiori-tonal-icon-button-text-styles/index.md) = FioriTonalIconButtonDefaults.textStyles(), interactionSource: MutableInteractionSource = remember { MutableInteractionSource() }, isInProgress: Boolean = false, progressContentDescription: String? = null, progress: Float? = null, iconContent: @Composable(modifier: Modifier, tint: Color) -&gt; Unit)

A tonal type of Fiori Icon Button. It contains an icon and an optional label at the bottom.

#### Parameters

JVM

| | |
|---|---|
| modifier | The Modifier to be applied to this Fiori Icon Button. |
| label | An optional label at the bottom of the icon. |
| onClick | This is called when the Fiori Icon Button is clicked. |
| enabled | This controls the enabled state of the Fiori Icon Button. |
| shape | The shape of the icon. Note that the default ripple shape is CircleShape and cannot be customized. |
| semanticType | This defines the semantic type. The default is [FioriButtonSemanticType.Neutral](../com.sap.cloud.mobile.fiori.compose.button.model/-fiori-button-semantic-type/-neutral/index.md). |
| colors | The [FioriTonalIconButtonColors](-fiori-tonal-icon-button-colors/index.md) that will be used to determine the colors used for this Fiori Icon Button. Use [FioriTonalIconButtonDefaults.colors](-fiori-tonal-icon-button-defaults/colors.md) to customize colors. |
| styles | The [FioriTonalIconButtonStyles](-fiori-tonal-icon-button-styles/index.md) that will be used to determine the styles used for this Fiori Icon Button. Use [FioriTonalIconButtonDefaults.styles](-fiori-tonal-icon-button-defaults/styles.md) to customize styles. |
| textStyles | The [FioriTonalIconButtonTextStyles](-fiori-tonal-icon-button-text-styles/index.md) that will be used to determine the text styles of the label. Use [FioriTonalIconButtonDefaults.textStyles](-fiori-tonal-icon-button-defaults/text-styles.md) to customize text styles. |
| interactionSource | The MutableInteractionSource used to observe interactions and customize the appearance/behavior of the Fiori Icon Button in different states. |
| iconContent | The content of the icon, typically an Icon Composable. You should apply the modifier and tint to the Icon composable to adopt the Fiori Theme. |
| isInProgress | This controls the visibility of the progress indicator. |
| progressContentDescription | The content description for the progress indicator. |
| progress | The progress value. It should be between 0 and 1. |

[JVM]\

@Composable

fun [FioriTonalIconButton](-fiori-tonal-icon-button.md)(icon: [FioriIcon](../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md), modifier: Modifier = Modifier, label: String? = null, onClick: () -&gt; Unit = {}, enabled: Boolean = true, shape: Shape = CircleShape, semanticType: [FioriButtonSemanticType](../com.sap.cloud.mobile.fiori.compose.button.model/-fiori-button-semantic-type/index.md) = FioriButtonSemanticType.Neutral, colors: [FioriTonalIconButtonColors](-fiori-tonal-icon-button-colors/index.md) = FioriTonalIconButtonDefaults.colors(), styles: [FioriTonalIconButtonStyles](-fiori-tonal-icon-button-styles/index.md) = FioriTonalIconButtonDefaults.styles(), textStyles: [FioriTonalIconButtonTextStyles](-fiori-tonal-icon-button-text-styles/index.md) = FioriTonalIconButtonDefaults.textStyles(), interactionSource: MutableInteractionSource = remember { MutableInteractionSource() }, tooltip: String? = null, isInProgress: Boolean = false, progressContentDescription: String? = null, progress: Float? = null)

Fiori Icon Button of Tonal type. It contains an icon and an optional label at the bottom.

#### Parameters

JVM

| | |
|---|---|
| icon | The data of [FioriIcon](../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md) to be shown on the Fiori Icon Button. |
| modifier | The Modifier to be applied to this Fiori Icon Button. |
| label | An optional label at the bottom of the icon. |
| onClick | This is called when the Fiori Icon Button is clicked. |
| enabled | This controls the enabled state of the Fiori Icon Button. |
| shape | The shape of the icon. Note that the default ripple shape is CircleShape and cannot be customized. |
| semanticType | This defines the semantic type. The default is [FioriButtonSemanticType.Neutral](../com.sap.cloud.mobile.fiori.compose.button.model/-fiori-button-semantic-type/-neutral/index.md). |
| colors | The [FioriTonalIconButtonColors](-fiori-tonal-icon-button-colors/index.md) that will be used to determine the colors used for this Fiori Icon Button. Use [FioriTonalIconButtonDefaults.colors](-fiori-tonal-icon-button-defaults/colors.md) to customize colors. |
| styles | The [FioriTonalIconButtonStyles](-fiori-tonal-icon-button-styles/index.md) that will be used to determine the styles used for this Fiori Icon Button. Use [FioriTonalIconButtonDefaults.styles](-fiori-tonal-icon-button-defaults/styles.md) to customize styles. |
| textStyles | The [FioriTonalIconButtonTextStyles](-fiori-tonal-icon-button-text-styles/index.md) that will be used to determine the text styles of the label. Use [FioriTonalIconButtonDefaults.textStyles](-fiori-tonal-icon-button-defaults/text-styles.md) to customize text styles. |
| interactionSource | The MutableInteractionSource to observe interactions and customize the appearance/behavior of the Fiori Icon Button in different states. |
| tooltip | The tooltip to be displayed above the button. Label will be displayed on button if tooltip not set and label is truncated. |
| isInProgress | This controls the visibility of the progress indicator. |
| progressContentDescription | The content description for the progress indicator. |
| progress | The progress value. It should be between 0 and 1. |
