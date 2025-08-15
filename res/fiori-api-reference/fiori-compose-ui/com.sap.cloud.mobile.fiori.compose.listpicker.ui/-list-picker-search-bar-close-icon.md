//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.listpicker.ui](index.md)/[ListPickerSearchBarCloseIcon](-list-picker-search-bar-close-icon.md)

# ListPickerSearchBarCloseIcon

[JVM]\

@Composable

fun [ListPickerSearchBarCloseIcon](-list-picker-search-bar-close-icon.md)(state: [ListPickerState](-list-picker-state/index.md), modifier: Modifier = Modifier, @DrawableResresId: Int = R.drawable.ic_sap_icon_arrow_left, onClick: () -&gt; Unit = { listPickerCloseSearchBar(state) }, contentDescription: String = stringResource(id = R.string.list_picker_close), colors: [ListPickerColors](-list-picker-colors/index.md) = ListPickerDefaults.colors())

The close icon used in the [ListPickerSearchBar](-list-picker-search-bar.md).

#### Parameters

JVM

| | |
|---|---|
| state | the [ListPickerState](-list-picker-state/index.md) object passed to the the List Picker. |
| modifier | the Modifier to be applied to the close icon. |
| resId | the resource id of the close icon. |
| onClick | the callback to be invoked after clicking on the close icon. |
| contentDescription | the content description of the close icon. |
| colors | an object of [ListPickerColors](-list-picker-colors/index.md) if custom colors are to be used. |
