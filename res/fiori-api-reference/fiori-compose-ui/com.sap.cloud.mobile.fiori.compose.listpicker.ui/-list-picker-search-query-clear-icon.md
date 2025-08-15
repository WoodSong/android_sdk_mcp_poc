//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.listpicker.ui](index.md)/[ListPickerSearchQueryClearIcon](-list-picker-search-query-clear-icon.md)

# ListPickerSearchQueryClearIcon

[JVM]\

@Composable

fun [ListPickerSearchQueryClearIcon](-list-picker-search-query-clear-icon.md)(state: [ListPickerState](-list-picker-state/index.md), onClick: () -&gt; Unit, modifier: Modifier = Modifier, @DrawableResresId: Int = R.drawable.ic_sap_icon_decline, contentDescription: String = stringResource(id = R.string.text_input_cancel_icon_desc), colors: [ListPickerColors](-list-picker-colors/index.md) = ListPickerDefaults.colors())

The icon used to clear the query in the [ListPickerSearchBar](-list-picker-search-bar.md).

#### Parameters

JVM

| | |
|---|---|
| state | the [ListPickerState](-list-picker-state/index.md) object passed to the the List Picker. |
| onClick | the callback to be invoked after clicking on the clear query icon. |
| modifier | the Modifier to be applied to the clear query icon. |
| resId | the resource id of the clear query icon. |
| contentDescription | the content description of the clear query icon. |
| colors | an object of [ListPickerColors](-list-picker-colors/index.md) if custom colors are to be used. |
