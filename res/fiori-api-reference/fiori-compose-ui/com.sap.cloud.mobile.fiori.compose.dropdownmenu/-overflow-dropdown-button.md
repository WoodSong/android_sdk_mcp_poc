//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.dropdownmenu](index.md)/[OverflowDropdownButton](-overflow-dropdown-button.md)

# OverflowDropdownButton

[JVM]\

@Composable

fun [OverflowDropdownButton](-overflow-dropdown-button.md)(menuItems: List&lt;[FioriMenuItem](-fiori-menu-item/index.md)?&gt;, onItemClick: ([FioriMenuItem](-fiori-menu-item/index.md)) -&gt; Unit, modifier: Modifier = Modifier, selectedItem: [FioriMenuItem](-fiori-menu-item/index.md)? = null, buttonEnabled: Boolean = true, dropDownExpanded: MutableState&lt;Boolean&gt; = rememberSaveable { mutableStateOf(false) }, onClick: () -&gt; Unit = { dropDownExpanded.value = true }, onDropdownDismiss: () -&gt; Unit = { dropDownExpanded.value = false }, maxVisibleItems: Int = Int.MAX_VALUE, offset: DpOffset = DpOffset(0.dp, 0.dp), scrollState: ScrollState = rememberScrollState(), popupProperties: PopupProperties = PopupProperties(focusable = true), iconButton: @Composable() -&gt; Unit = {
        val fioriIcon  = FioriIcon(
            iconType = IconType.RESOURCE,
            R.drawable.ic_sap_icon_more_vertical,
            contentDescription = stringResource(id = R.string.topappbar_action_more)
        )
        CompositionLocalProvider(
            LocalFioriButtonTestTagsManager provides FioriButtonTestTagsManager(
                tags = LocalFioriDropdownMenuTestTagsManager.current.tags.overflowButtonTags
            )
        ) {
            FioriStandardIconButton(
                onClick = onClick,
                enabled = buttonEnabled,
            ) { _, tint -&gt;
                val btnTags = LocalFioriDropdownMenuTestTagsManager.current.tags.overflowButtonTags
                Icon(
                    modifier = Modifier.semantics {
                        testTag = btnTags.symbolTag
                        if (IconType.RESOURCE == fioriIcon.iconType) {
                            fioriIcon.resId?.let {
                                drawableId = it
                            }
                        }
                    },
                    painter = when (fioriIcon.iconType) {
                        IconType.RESOURCE -&gt;  painterResource(fioriIcon.resId!!)
                        IconType.PAINTER -&gt; fioriIcon.painterBuilder!!()
                        IconType.IMAGEVECTOR -&gt; rememberVectorPainter(image = fioriIcon.imageVector!!)
                        IconType.BITMAP -&gt; BitmapPainter(fioriIcon.bitmap!!.asImageBitmap())
                    },
                    contentDescription = fioriIcon.contentDescription,
                    tint = tint
                )
            }
        }
    }, dropDownMenu: @Composable() -&gt; Unit = {
        FioriDropdownMenu(
            menuItems = menuItems,
            expanded = dropDownExpanded.value,
            onDismissRequest = onDropdownDismiss,
            onItemClick = onItemClick,
            selectedItem = selectedItem,
            maxVisibleItems = maxVisibleItems,
            offset = offset,
            scrollState = scrollState,
            properties = popupProperties
        )
    })

An Fiori themed overflow button that when clicked, launches a dropdown menu containing a list of items. By default, a [FioriStandardIconButton](../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-standard-icon-button.md) is used to launch the [FioriDropdownMenu](-fiori-dropdown-menu.md).

The [FioriDropdownMenuTestTags](-fiori-dropdown-menu-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| menuItems | The menu items to be displayed in the dropdown. A null menu |
| onItemClick | Invoked when the item is clicked. |
| modifier | Optional Modifier. |
| selectedItem | The current selected item, may be null. |
| buttonEnabled | This controls the enabled state of the Fiori Icon Button. item will be treated as a divider. |
| dropDownExpanded | True if the dropdown should be shown, false otherwise. |
| onClick | This is called when the Fiori Icon Button is clicked. |
| onDropdownDismiss | Called when the dropdown is dismissed. |
| maxVisibleItems | The maximum amount of menu items to show, the dropdown becomes scrollable if there are actually more items than this number. |
| offset | The DpOffset to apply to the dropdown. |
| scrollState | The ScrollState of the drop down. |
| popupProperties | The PopupProperties that will be applied to the DropdownMenu. |
| iconButton | The composable to use as the button, [FioriStandardIconButton](../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-standard-icon-button.md) by default. |
| dropDownMenu | The composable to use as the dropdown, [FioriDropdownMenu](-fiori-dropdown-menu.md) by default. |
