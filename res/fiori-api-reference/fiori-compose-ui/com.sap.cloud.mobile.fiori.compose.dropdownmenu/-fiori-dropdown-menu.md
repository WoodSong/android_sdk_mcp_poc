//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.dropdownmenu](index.md)/[FioriDropdownMenu](-fiori-dropdown-menu.md)

# FioriDropdownMenu

[JVM]\

@Composable

fun [FioriDropdownMenu](-fiori-dropdown-menu.md)(menuItems: List&lt;[FioriMenuItem](-fiori-menu-item/index.md)?&gt;, expanded: Boolean, onDismissRequest: () -&gt; Unit, onItemClick: ([FioriMenuItem](-fiori-menu-item/index.md)) -&gt; Unit, modifier: Modifier = Modifier, selectedItem: [FioriMenuItem](-fiori-menu-item/index.md)? = null, maxVisibleItems: Int = Int.MAX_VALUE, offset: DpOffset = DpOffset(0.dp, 0.dp), scrollState: ScrollState = rememberScrollState(), properties: PopupProperties = PopupProperties(focusable = true), colors: [DropdownMenuColors](-dropdown-menu-colors/index.md) = FioriDropdownMenuDefaults.colors(), styles: [DropdownMenuStyles](-dropdown-menu-styles/index.md) = FioriDropdownMenuDefaults.styles(), textStyles: [DropdownTextStyles](-dropdown-text-styles/index.md) = FioriDropdownMenuDefaults.textStyles(), content: @ComposableColumnScope.() -&gt; Unit = {
        menuItems.iterator().forEach { menuItem -&gt;
            if (menuItem == null) {
                MenuDivider(styles)
                return@forEach
            }
            FioriDropdownMenuItem(
                menuItem,
                onDismissRequest = onDismissRequest,
                onItemClick = onItemClick,
                isSelected = menuItem == selectedItem,
                colors = colors,
                textStyles = textStyles,
                contentPadding = styles.dropdownMenuItemContentPadding().value
            )
        }
    })

A Fiori themed DropdownMenu which is shown when &quot;expanded&quot; is set to true. Each menu item is represented by a [FioriMenuItem](-fiori-menu-item/index.md) data class. By default, if a [FioriMenuItem](-fiori-menu-item/index.md) in the list is null then it is treated as a divider. Only one of trailing icon or the trailing text are shown (not both). If both the trailingIcon and trailingText are not null, then trailingIcon takes precedence on being displayed. If there is not at least one non-null item in the provided menu items list then dropdown will not be displayed.

The [FioriDropdownMenuTestTags](-fiori-dropdown-menu-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| menuItems | The list of [FioriMenuItem](-fiori-menu-item/index.md)s in the order they will be displayed, any null item will be treated as a divider. |
| expanded | True if the dropdown should be shown, false otherwise. |
| onDismissRequest | Called when the dropdown is dismissed (via a back press, tap outside, or after a menu item is clicked). |
| onItemClick | Invoked when the item is clicked. |
| modifier | The Modifier applied to the DropdownMenu. |
| selectedItem | The current selected item, may be null. |
| maxVisibleItems | The maximum amount of items shown, additional items make the drop down scrollable. |
| offset | The DpOffset of where the drop down should be shown. |
| scrollState | The ScrollState of the drop down. |
| properties | The PopupProperties that will be applied to the DropdownMenu. |
| colors | The [DropdownMenuColors](-dropdown-menu-colors/index.md) hold color information that are applied to each menu item. |
| styles | [DropdownMenuStyles](-dropdown-menu-styles/index.md) are styles holding additional visual information. |
| textStyles | Text styles applied to menu items. |
| content | The ColumnScope containing the list of [FioriMenuItem](-fiori-menu-item/index.md)s. |
