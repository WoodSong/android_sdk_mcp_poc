//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.dropdownmenu](index.md)/[FioriDropdownMenuItem](-fiori-dropdown-menu-item.md)

# FioriDropdownMenuItem

[JVM]\

@Composable

fun [FioriDropdownMenuItem](-fiori-dropdown-menu-item.md)(menuItem: [FioriMenuItem](-fiori-menu-item/index.md), onDismissRequest: () -&gt; Unit, onItemClick: ([FioriMenuItem](-fiori-menu-item/index.md)) -&gt; Unit, modifier: Modifier = Modifier, isSelected: Boolean = false, colors: [DropdownMenuColors](-dropdown-menu-colors/index.md) = FioriDropdownMenuDefaults.colors(), textStyles: [DropdownTextStyles](-dropdown-text-styles/index.md) = FioriDropdownMenuDefaults.textStyles(), contentPadding: PaddingValues = FioriDropdownMenuDefaults.styles().dropdownMenuItemContentPadding().value, interactionSource: MutableInteractionSource = remember { MutableInteractionSource() })

A Fiori themed DropdownMenuItem.

The [FioriDropdownMenuTestTags](-fiori-dropdown-menu-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| menuItem | The [FioriMenuItem](-fiori-menu-item/index.md) containing the item's metadata. |
| onDismissRequest | Called when the dropdown is dismissed. |
| onItemClick | Invoked when the item is clicked. |
| modifier | Optional Modifier. |
| isSelected | True if this item is selected, false otherwise. |
| colors | The [DropdownMenuColors](-dropdown-menu-colors/index.md) that will be applied to this item. |
| textStyles | The [DropdownTextStyles](-dropdown-text-styles/index.md) that will be applied to this item. |
| contentPadding | The PaddingValues that will be applied to this item. |
| interactionSource | The MutableInteractionSource that will be used with this item. |
