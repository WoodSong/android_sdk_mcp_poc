//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.button.ui](index.md)/[FioriStandardIconButton](-fiori-standard-icon-button.md)

# FioriStandardIconButton

[JVM]\

@Composable

fun [FioriStandardIconButton](-fiori-standard-icon-button.md)(modifier: Modifier = Modifier, label: String? = null, onClick: () -&gt; Unit = {}, enabled: Boolean = true, semanticType: [FioriButtonSemanticType](../com.sap.cloud.mobile.fiori.compose.button.model/-fiori-button-semantic-type/index.md) = FioriButtonSemanticType.Neutral, colors: [FioriStandardIconButtonColors](-fiori-standard-icon-button-colors/index.md) = FioriStandardIconButtonDefaults.colors(), styles: [FioriStandardIconButtonStyles](-fiori-standard-icon-button-styles/index.md) = FioriStandardIconButtonDefaults.styles(), textStyles: [FioriStandardIconButtonTextStyles](-fiori-standard-icon-button-text-styles/index.md) = FioriStandardIconButtonDefaults.textStyles(), interactionSource: MutableInteractionSource = remember { MutableInteractionSource() }, iconContent: @Composable(modifier: Modifier, tint: Color) -&gt; Unit)

A standard type of Fiori Icon Button. It contains an icon and an optional label at the bottom.

#### Parameters

JVM

| | |
|---|---|
| modifier | The Modifier to be applied to this Fiori Icon Button. |
| label | An optional label at the bottom of the icon. |
| onClick | This is called when the Fiori Icon Button is clicked. |
| enabled | This controls the enabled state of the Fiori Icon Button. |
| semanticType | This defines the semantic type. The default is [FioriButtonSemanticType.Neutral](../com.sap.cloud.mobile.fiori.compose.button.model/-fiori-button-semantic-type/-neutral/index.md). |
| colors | The [FioriStandardIconButtonColors](-fiori-standard-icon-button-colors/index.md) that will be used to determine the colors used for this Fiori Icon Button. Use [FioriStandardIconButtonDefaults.colors](-fiori-standard-icon-button-defaults/colors.md) to customize colors. |
| styles | The [FioriStandardIconButtonStyles](-fiori-standard-icon-button-styles/index.md) that will be used to determine the styles used for this Fiori Icon Button. Use [FioriStandardIconButtonDefaults.styles](-fiori-standard-icon-button-defaults/styles.md) to customize styles. |
| textStyles | The [FioriStandardIconButtonTextStyles](-fiori-standard-icon-button-text-styles/index.md) that will be used to determine the text styles of the label. Use [FioriStandardIconButtonDefaults.textStyles](-fiori-standard-icon-button-defaults/text-styles.md) to customize text styles. |
| interactionSource | The MutableInteractionSource used to observe interactions and customize the appearance/behavior of the Fiori Icon Button in different states. |
| iconContent | The content of the icon, typically an Icon Composable. You should apply the modifier and tint to the Icon composable to adopt the Fiori Theme. |

[JVM]\

@Composable

fun [FioriStandardIconButton](-fiori-standard-icon-button.md)(modifier: Modifier = Modifier, label: String? = null, onClick: () -&gt; Unit = {}, enabled: Boolean = true, semanticType: [FioriButtonSemanticType](../com.sap.cloud.mobile.fiori.compose.button.model/-fiori-button-semantic-type/index.md) = FioriButtonSemanticType.Neutral, colors: [FioriStandardIconButtonColors](-fiori-standard-icon-button-colors/index.md) = FioriStandardIconButtonDefaults.colors(), styles: [FioriStandardIconButtonStyles](-fiori-standard-icon-button-styles/index.md) = FioriStandardIconButtonDefaults.styles(), textStyles: [FioriStandardIconButtonTextStyles](-fiori-standard-icon-button-text-styles/index.md) = FioriStandardIconButtonDefaults.textStyles(), interactionSource: MutableInteractionSource = remember { MutableInteractionSource() }, isInProgress: Boolean = false, progressContentDescription: String? = null, progress: Float? = null, iconContent: @Composable(modifier: Modifier, tint: Color) -&gt; Unit)

A standard type of Fiori Icon Button. It contains an icon and an optional label at the bottom.

#### Parameters

JVM

| | |
|---|---|
| modifier | The Modifier to be applied to this Fiori Icon Button. |
| label | An optional label at the bottom of the icon. |
| onClick | This is called when the Fiori Icon Button is clicked. |
| enabled | This controls the enabled state of the Fiori Icon Button. |
| semanticType | This defines the semantic type. The default is [FioriButtonSemanticType.Neutral](../com.sap.cloud.mobile.fiori.compose.button.model/-fiori-button-semantic-type/-neutral/index.md). |
| colors | The [FioriStandardIconButtonColors](-fiori-standard-icon-button-colors/index.md) that will be used to determine the colors used for this Fiori Icon Button. Use [FioriStandardIconButtonDefaults.colors](-fiori-standard-icon-button-defaults/colors.md) to customize colors. |
| styles | The [FioriStandardIconButtonStyles](-fiori-standard-icon-button-styles/index.md) that will be used to determine the styles used for this Fiori Icon Button. Use [FioriStandardIconButtonDefaults.styles](-fiori-standard-icon-button-defaults/styles.md) to customize styles. |
| textStyles | The [FioriStandardIconButtonTextStyles](-fiori-standard-icon-button-text-styles/index.md) that will be used to determine the text styles of the label. Use [FioriStandardIconButtonDefaults.textStyles](-fiori-standard-icon-button-defaults/text-styles.md) to customize text styles. |
| interactionSource | The MutableInteractionSource used to observe interactions and customize the appearance/behavior of the Fiori Icon Button in different states. |
| isInProgress | This controls the visibility of the progress indicator. |
| progressContentDescription | The content description for the progress indicator. |
| progress | The progress value. If null, the progress indicator will be in indeterminate mode. |
| iconContent | The content of the icon, typically an Icon Composable. You should apply the modifier and tint to the Icon composable to adopt the Fiori Theme. |

[JVM]\

@Composable

fun [FioriStandardIconButton](-fiori-standard-icon-button.md)(icon: [FioriIcon](../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md), modifier: Modifier = Modifier, label: String? = null, onClick: () -&gt; Unit = {}, enabled: Boolean = true, semanticType: [FioriButtonSemanticType](../com.sap.cloud.mobile.fiori.compose.button.model/-fiori-button-semantic-type/index.md) = FioriButtonSemanticType.Neutral, colors: [FioriStandardIconButtonColors](-fiori-standard-icon-button-colors/index.md) = FioriStandardIconButtonDefaults.colors(), styles: [FioriStandardIconButtonStyles](-fiori-standard-icon-button-styles/index.md) = FioriStandardIconButtonDefaults.styles(), textStyles: [FioriStandardIconButtonTextStyles](-fiori-standard-icon-button-text-styles/index.md) = FioriStandardIconButtonDefaults.textStyles(), interactionSource: MutableInteractionSource = remember { MutableInteractionSource() }, tooltip: String? = null, isInProgress: Boolean = false, progressContentDescription: String? = null, progress: Float? = null)

A standard type of Fiori Icon Button. It contains an icon and an optional label at the bottom.

#### Parameters

JVM

| | |
|---|---|
| icon | The data of [FioriIcon](../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md) to be shown on the Fiori Icon Button. |
| modifier | The Modifier to be applied to this Fiori Icon Button. |
| label | An optional label at the bottom of the icon. |
| onClick | This is called when the Fiori Icon Button is clicked. |
| enabled | This controls the enabled state of the Fiori Icon Button. |
| semanticType | This defines the semantic type. The default is [FioriButtonSemanticType.Neutral](../com.sap.cloud.mobile.fiori.compose.button.model/-fiori-button-semantic-type/-neutral/index.md). |
| colors | The [FioriStandardIconButtonColors](-fiori-standard-icon-button-colors/index.md) that will be used to determine the colors used for this Fiori Icon Button. Use [FioriStandardIconButtonDefaults.colors](-fiori-standard-icon-button-defaults/colors.md) to customize colors. |
| styles | The [FioriStandardIconButtonStyles](-fiori-standard-icon-button-styles/index.md) that will be used to determine the styles used for this Fiori Icon Button. Use [FioriStandardIconButtonDefaults.styles](-fiori-standard-icon-button-defaults/styles.md) to customize styles. |
| textStyles | The [FioriStandardIconButtonTextStyles](-fiori-standard-icon-button-text-styles/index.md) that will be used to determine the text styles of the label. Use [FioriStandardIconButtonDefaults.textStyles](-fiori-standard-icon-button-defaults/text-styles.md) to customize text styles. |
| interactionSource | The MutableInteractionSource used to observe interactions and customize the appearance/behavior of the Fiori Icon Button in different states. |
| tooltip | The tooltip to be displayed above the button. Label will be displayed on button if tooltip not set and label is truncated. |
