//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.button.ui](index.md)/[FioriFloatActionButton](-fiori-float-action-button.md)

# FioriFloatActionButton

[JVM]\

@Composable

fun [FioriFloatActionButton](-fiori-float-action-button.md)(modifier: Modifier = Modifier, buttonContent: [FABItem](../com.sap.cloud.mobile.fiori.compose.button.model/-f-a-b-item/index.md), enabled: Boolean = true, subFABs: List&lt;[FABItem](../com.sap.cloud.mobile.fiori.compose.button.model/-f-a-b-item/index.md)&gt; = emptyList(), colors: [FioriFABColors](-fiori-f-a-b-colors/index.md) = FioriFloatActionButtonDefaults.primaryColors(), styles: [FioriFABStyles](-fiori-f-a-b-styles/index.md) = FioriFloatActionButtonDefaults.styles(), textStyles: [FioriAbstractFABTextStyles](-fiori-abstract-f-a-b-text-styles/index.md) = FioriFloatActionButtonDefaults.textStyles(), interactionSource: MutableInteractionSource = remember { MutableInteractionSource() }, onSubFABClick: (id: Int, item: [FABItem](../com.sap.cloud.mobile.fiori.compose.button.model/-f-a-b-item/index.md)) -&gt; Unit = { _, _ -&gt;
    }, onClick: () -&gt; Unit = {})

default size fiori floating action button. User can also customize the size by providing the [styles](-fiori-float-action-button.md) parameter and type set to FABTYPE.CUSTOMIZED

#### Parameters

JVM

| | |
|---|---|
| modifier | Modifier to be assigned to the button. Some attributes can be overridden by Fiori internal code. |
| buttonContent | Content to be displayed, referring to [FABItem](../com.sap.cloud.mobile.fiori.compose.button.model/-f-a-b-item/index.md). |
| subFABs | List of sub-FAB items to be displayed. |
| enabled | Controls the enabled state of this FAB. |
| colors | [FioriFABColors](-fiori-f-a-b-colors/index.md) that defines the colors used for this button. Use [FioriFloatActionButtonDefaults.primaryColors](-fiori-float-action-button-defaults/primary-colors.md) to customize colors. |
| styles | [FioriFABStyles](-fiori-f-a-b-styles/index.md) that defines the styles used for this button. Use [FioriFloatActionButtonDefaults.styles](-fiori-float-action-button-defaults/styles.md) to customize styles. |
| textStyles | [FioriAbstractFABTextStyles](-fiori-abstract-f-a-b-text-styles/index.md) that defines the text styles used for this button. Use [FioriFloatActionButtonDefaults.textStyles](-fiori-float-action-button-defaults/text-styles.md) to customize text styles. |
| interactionSource | The MutableInteractionSource to observe interactions and customize the appearance/behavior of this button in different states. |
| onSubFABClick | Called when a sub-FAB is clicked. Takes the ID and item of the clicked sub-FAB as parameters. |
| onClick | Called when this button is clicked. |
