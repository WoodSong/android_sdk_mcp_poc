//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.button.ui](index.md)/[FioriExtendedFloatActionButton](-fiori-extended-float-action-button.md)

# FioriExtendedFloatActionButton

[JVM]\

@Composable

fun [FioriExtendedFloatActionButton](-fiori-extended-float-action-button.md)(modifier: Modifier = Modifier, buttonContent: [ExtendFABItem](../com.sap.cloud.mobile.fiori.compose.button.model/-extend-f-a-b-item/index.md), enabled: Boolean = true, fabModifier: Modifier = Modifier, expanded: Boolean = true, subFABs: List&lt;[FABItem](../com.sap.cloud.mobile.fiori.compose.button.model/-f-a-b-item/index.md)&gt; = emptyList(), colors: [FioriExtendedFABColors](-fiori-extended-f-a-b-colors/index.md) = FioriExtendedFloatActionButtonDefaults.primaryColors(), styles: [FioriExtendedFABStyles](-fiori-extended-f-a-b-styles/index.md) = FioriExtendedFloatActionButtonDefaults.styles(), textStyles: [FioriExtendedFABTextStyles](-fiori-extended-f-a-b-text-styles/index.md) = FioriExtendedFloatActionButtonDefaults.textStyles(), interactionSource: MutableInteractionSource = remember { MutableInteractionSource() }, onSubFABClick: (id: Int, item: [FABItem](../com.sap.cloud.mobile.fiori.compose.button.model/-f-a-b-item/index.md)) -&gt; Unit = { _, _ -&gt;

    }, onClick: () -&gt; Unit = {})

Fiori extended floating action button.

#### Parameters

JVM

| | |
|---|---|
| modifier | Modifier to be assigned to the button. Some attributes can be overridden by Fiori internal code. |
| buttonContent | Content to be displayed, referring to [ExtendFABItem](../com.sap.cloud.mobile.fiori.compose.button.model/-extend-f-a-b-item/index.md). |
| enabled | Controls the enabled state of this FAB. |
| fabModifier | Modifier to be assigned specifically to the floating action button. |
| expanded | Controls the expanded state of this button, determining whether the text is displayed. |
| subFABs | List of sub-FAB items to be displayed. |
| colors | [FioriExtendedFABColors](-fiori-extended-f-a-b-colors/index.md) that defines the colors used for this button. Use [FioriExtendedFloatActionButtonDefaults.primaryColors](-fiori-extended-float-action-button-defaults/primary-colors.md) to customize colors. |
| styles | [FioriExtendedFABStyles](-fiori-extended-f-a-b-styles/index.md) that defines the styles used for this button. Use [FioriExtendedFloatActionButtonDefaults.styles](-fiori-extended-float-action-button-defaults/styles.md) to customize styles. |
| textStyles | [FioriExtendedFABTextStyles](-fiori-extended-f-a-b-text-styles/index.md) that defines the text styles used for this button. Use [FioriExtendedFloatActionButtonDefaults.textStyles](-fiori-extended-float-action-button-defaults/text-styles.md) to customize text styles. |
| interactionSource | The MutableInteractionSource to observe interactions and customize the appearance/behavior of this button in different states. |
| onSubFABClick | Called when a sub-FAB is clicked. Takes the ID and item of the clicked sub-FAB as parameters. |
| onClick | Called when this button is clicked. |
