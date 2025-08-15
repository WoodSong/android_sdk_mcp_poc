//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.listpicker.ui](index.md)/[ListPickerTopAppBarSearchAction](-list-picker-top-app-bar-search-action.md)

# ListPickerTopAppBarSearchAction

[JVM]\

@Composable

fun [ListPickerTopAppBarSearchAction](-list-picker-top-app-bar-search-action.md)(state: [ListPickerState](-list-picker-state/index.md), modifier: Modifier = Modifier, @DrawableResresId: Int = R.drawable.ic_sap_icon_search_outlined, contentDescription: String = stringResource(id = R.string.search), colors: [ListPickerColors](-list-picker-colors/index.md) = ListPickerDefaults.colors())

An [FioriStandardIconButton](../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-standard-icon-button.md) composable function to be used as the search icon on the [ListPickerTopAppBar](-list-picker-top-app-bar.md).

#### Parameters

JVM

| | |
|---|---|
| state | the [ListPickerState](-list-picker-state/index.md) object passed to the the List Picker. |
| modifier | the Modifier to be applied to the search icon of the Top App Bar. |
| resId | the resource id of the search icon. |
| contentDescription | the content description of the search icon. |
| colors | an object of [ListPickerColors](-list-picker-colors/index.md) if custom colors are to be used. |
