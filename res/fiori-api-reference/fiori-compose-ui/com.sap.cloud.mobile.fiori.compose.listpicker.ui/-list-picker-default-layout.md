//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.listpicker.ui](index.md)/[ListPickerDefaultLayout](-list-picker-default-layout.md)

# ListPickerDefaultLayout

[JVM]\

@Composable

fun [ListPickerDefaultLayout](-list-picker-default-layout.md)(state: [ListPickerState](-list-picker-state/index.md), onSelectionUpdated: (Set&lt;Int&gt;) -&gt; Unit? = null, onLastItemReached: () -&gt; Unit? = null, colors: [ListPickerColors](-list-picker-colors/index.md) = ListPickerDefaults.colors(), textStyles: [ListPickerTextStyles](-list-picker-text-styles/index.md) = ListPickerDefaults.textStyles())

The default layout used in the List Picker. It includes the [ListPickerTopAppBar](-list-picker-top-app-bar.md), [ListPickerSearchBar](-list-picker-search-bar.md) if search is enabled and the list of items.

#### Parameters

JVM

| | |
|---|---|
| state | the [ListPickerState](-list-picker-state/index.md) object passed to the the List Picker. |
| onSelectionUpdated | callback when selection has been changed and saved by the app user. It returns a set of [ListPickerItem.id](../com.sap.cloud.mobile.fiori.compose.listpicker.model/-list-picker-item/id.md) of the selected items. |
| onLastItemReached | callback which will be invoked after the user has scrolled to the last item. |
| colors | an object of [ListPickerColors](-list-picker-colors/index.md) if custom colors are to be used. |
| textStyles | an object of [ListPickerTextStyles](-list-picker-text-styles/index.md) if custom text styles are to be used. |
