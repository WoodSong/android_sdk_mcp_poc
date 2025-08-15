//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.listpicker.ui](index.md)/[ListPickerList](-list-picker-list.md)

# ListPickerList

[JVM]\

@Composable

fun [ListPickerList](-list-picker-list.md)(state: [ListPickerState](-list-picker-state/index.md), modifier: Modifier = Modifier, onSelectionUpdated: (Set&lt;Int&gt;) -&gt; Unit? = null, onLastItemReached: () -&gt; Unit? = null, colors: [ListPickerColors](-list-picker-colors/index.md) = ListPickerDefaults.colors(), textStyles: [ListPickerTextStyles](-list-picker-text-styles/index.md) = ListPickerDefaults.textStyles())

The list of items in the List Picker.

#### Parameters

JVM

| | |
|---|---|
| state | the [ListPickerState](-list-picker-state/index.md) object passed to the the List Picker. |
| modifier | the Modifier to be applied to the list. |
| onSelectionUpdated | callback when selection has been changed and saved by the app user. It returns a set of [ListPickerItem.id](../com.sap.cloud.mobile.fiori.compose.listpicker.model/-list-picker-item/id.md) of the selected items. |
| colors | an object of [ListPickerColors](-list-picker-colors/index.md) if custom colors are to be used. |
| textStyles | an object of [ListPickerTextStyles](-list-picker-text-styles/index.md) if custom text styles are to be used. |
