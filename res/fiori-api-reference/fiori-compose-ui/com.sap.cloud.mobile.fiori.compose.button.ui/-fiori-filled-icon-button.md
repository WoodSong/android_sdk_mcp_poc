//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.button.ui](index.md)/[FioriFilledIconButton](-fiori-filled-icon-button.md)

# FioriFilledIconButton

[JVM]\

@Composable

fun [FioriFilledIconButton](-fiori-filled-icon-button.md)(modifier: Modifier = Modifier, label: String? = null, onClick: () -&gt; Unit = {}, enabled: Boolean = true, shape: Shape = CircleShape, colors: [FioriFilledIconButtonColors](-fiori-filled-icon-button-colors/index.md) = FioriFilledIconButtonDefaults.colors(), styles: [FioriFilledIconButtonStyles](-fiori-filled-icon-button-styles/index.md) = FioriFilledIconButtonDefaults.styles(), textStyles: [FioriFilledIconButtonTextStyles](-fiori-filled-icon-button-text-styles/index.md) = FioriFilledIconButtonDefaults.textStyles(), interactionSource: MutableInteractionSource = remember { MutableInteractionSource() }, iconContent: @Composable(modifier: Modifier, tint: Color) -&gt; Unit)

Fiori Icon Button of Filled type. It contains an icon and an optional label at the bottom.

#### Parameters

JVM

| | |
|---|---|
| modifier | The Modifier to be applied to this Fiori Icon Button. |
| label | An optional label at the bottom of icon. |
| onClick | Called when this Fiori Icon Button is clicked. |
| enabled | Controls the enabled state of this Fiori Icon Button. |
| shape | The shape of the icon. Note that the default ripple shape is CircleShape and cannot be customized. |
| colors | [FioriFilledIconButtonColors](-fiori-filled-icon-button-colors/index.md) that will be used to resolve the colors used for this Fiori Icon Button. Use [FioriFilledIconButtonDefaults.colors](-fiori-filled-icon-button-defaults/colors.md) to customize colors. |
| styles | [FioriFilledIconButtonStyles](-fiori-filled-icon-button-styles/index.md) that will be used to resolve the styles used for this Fiori Icon Button. Use [FioriFilledIconButtonDefaults.styles](-fiori-filled-icon-button-defaults/styles.md) to customize styles. |
| textStyles | [FioriFilledIconButtonTextStyles](-fiori-filled-icon-button-text-styles/index.md) that will be used to resolve the text styles of label. Use [FioriFilledIconButtonDefaults.textStyles](-fiori-filled-icon-button-defaults/text-styles.md) to customize text styles. |
| interactionSource | The MutableInteractionSource to observe Interactions and customize the appearance / behavior of this Fiori Icon Button in different states. |
| iconContent | The content of icon, typically an Icon Composable. You should apply the modifier and tint to the Icon composable to adopt Fiori Theme. |

[JVM]\

@Composable

fun [FioriFilledIconButton](-fiori-filled-icon-button.md)(modifier: Modifier = Modifier, label: String? = null, onClick: () -&gt; Unit = {}, enabled: Boolean = true, shape: Shape = CircleShape, colors: [FioriFilledIconButtonColors](-fiori-filled-icon-button-colors/index.md) = FioriFilledIconButtonDefaults.colors(), styles: [FioriFilledIconButtonStyles](-fiori-filled-icon-button-styles/index.md) = FioriFilledIconButtonDefaults.styles(), textStyles: [FioriFilledIconButtonTextStyles](-fiori-filled-icon-button-text-styles/index.md) = FioriFilledIconButtonDefaults.textStyles(), interactionSource: MutableInteractionSource = remember { MutableInteractionSource() }, isInProgress: Boolean = false, progressContentDescription: String? = null, progress: Float? = null, iconContent: @Composable(modifier: Modifier, tint: Color) -&gt; Unit)

Fiori Icon Button of Filled type. It contains an icon and an optional label at the bottom.

#### Parameters

JVM

| | |
|---|---|
| modifier | The Modifier to be applied to this Fiori Icon Button. |
| label | An optional label at the bottom of icon. |
| onClick | Called when this Fiori Icon Button is clicked. |
| enabled | Controls the enabled state of this Fiori Icon Button. |
| shape | The shape of the icon. Note that the default ripple shape is CircleShape and cannot be customized. |
| colors | [FioriFilledIconButtonColors](-fiori-filled-icon-button-colors/index.md) that will be used to resolve the colors used for this Fiori Icon Button. Use [FioriFilledIconButtonDefaults.colors](-fiori-filled-icon-button-defaults/colors.md) to customize colors. |
| styles | [FioriFilledIconButtonStyles](-fiori-filled-icon-button-styles/index.md) that will be used to resolve the styles used for this Fiori Icon Button. Use [FioriFilledIconButtonDefaults.styles](-fiori-filled-icon-button-defaults/styles.md) to customize styles. |
| textStyles | [FioriFilledIconButtonTextStyles](-fiori-filled-icon-button-text-styles/index.md) that will be used to resolve the text styles of label. Use [FioriFilledIconButtonDefaults.textStyles](-fiori-filled-icon-button-defaults/text-styles.md) to customize text styles. |
| interactionSource | The MutableInteractionSource to observe Interactions and customize the appearance / behavior of this Fiori Icon Button in different states. |
| isInProgress | true if it is in progress, false otherwise. |
| progressContentDescription | The content description for the progress indicator. |
| progress | The progress value for the progress indicator. |
| iconContent | The content of icon, typically an Icon Composable. You should apply the modifier and tint to the Icon composable to adopt Fiori Theme. |

[JVM]\

@Composable

fun [FioriFilledIconButton](-fiori-filled-icon-button.md)(icon: [FioriIcon](../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md), modifier: Modifier = Modifier, label: String? = null, onClick: () -&gt; Unit = {}, enabled: Boolean = true, shape: Shape = CircleShape, colors: [FioriFilledIconButtonColors](-fiori-filled-icon-button-colors/index.md) = FioriFilledIconButtonDefaults.colors(), styles: [FioriFilledIconButtonStyles](-fiori-filled-icon-button-styles/index.md) = FioriFilledIconButtonDefaults.styles(), textStyles: [FioriFilledIconButtonTextStyles](-fiori-filled-icon-button-text-styles/index.md) = FioriFilledIconButtonDefaults.textStyles(), interactionSource: MutableInteractionSource = remember { MutableInteractionSource() }, tooltip: String? = null, isInProgress: Boolean = false, progressContentDescription: String? = null, progress: Float? = null)

Fiori Icon Button of Filled type. It contains an icon and an optional label at the bottom.

#### Parameters

JVM

| | |
|---|---|
| icon | The data of [FioriIcon](../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md) to be shown on the Fiori Icon Button. |
| modifier | The Modifier to be applied to this Fiori Icon Button. |
| label | An optional label at the bottom of icon. |
| onClick | Called when this Fiori Icon Button is clicked. |
| enabled | Controls the enabled state of this Fiori Icon Button. |
| shape | The shape of the icon. Note that the default ripple shape is CircleShape and cannot be customized. |
| colors | [FioriFilledIconButtonColors](-fiori-filled-icon-button-colors/index.md) that will be used to resolve the colors used for this Fiori Icon Button. Use [FioriFilledIconButtonDefaults.colors](-fiori-filled-icon-button-defaults/colors.md) to customize colors. |
| styles | [FioriFilledIconButtonStyles](-fiori-filled-icon-button-styles/index.md) that will be used to resolve the styles used for this Fiori Icon Button. Use [FioriFilledIconButtonDefaults.styles](-fiori-filled-icon-button-defaults/styles.md) to customize styles. |
| textStyles | [FioriFilledIconButtonTextStyles](-fiori-filled-icon-button-text-styles/index.md) that will be used to resolve the text styles of label. Use [FioriFilledIconButtonDefaults.textStyles](-fiori-filled-icon-button-defaults/text-styles.md) to customize text styles. |
| interactionSource | The MutableInteractionSource to observe Interactions and customize the appearance / behavior of this Fiori Icon Button in different states. |
| tooltip | The tooltip to be displayed above the button. Label will be displayed on button if tooltip not set and label is truncated. |
| isInProgress | true if it is in progress, false otherwise. |
| progressContentDescription | The content description for the progress indicator. |
| progress | The progress value for the progress indicator. |
