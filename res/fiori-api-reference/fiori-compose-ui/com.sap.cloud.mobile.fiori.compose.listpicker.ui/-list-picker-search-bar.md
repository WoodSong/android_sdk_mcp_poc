//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.listpicker.ui](index.md)/[ListPickerSearchBar](-list-picker-search-bar.md)

# ListPickerSearchBar

[JVM]\

@Composable

fun [ListPickerSearchBar](-list-picker-search-bar.md)(state: [ListPickerState](-list-picker-state/index.md), modifier: Modifier = Modifier, onSelectionUpdated: (Set&lt;Int&gt;) -&gt; Unit? = null, onLastItemReached: () -&gt; Unit? = null, colors: [ListPickerColors](-list-picker-colors/index.md) = ListPickerDefaults.colors(), placeholder: @Composable() -&gt; Unit? = { ListPickerSearchBarPlaceholderText(colors = colors) }, leadingIcon: @Composable() -&gt; Unit? = {
        ListPickerSearchBarCloseIcon(
            state = state,
            colors = colors
        )
    }, trailingIcon: @Composable() -&gt; Unit? = null, content: @ComposableColumnScope.() -&gt; Unit? = null, paddingValues: PaddingValues = PaddingValues(), textStyles: [ListPickerTextStyles](-list-picker-text-styles/index.md) = ListPickerDefaults.textStyles())

The SearchBar composable function used for the search functionality of the List Picker.

#### Parameters

JVM

| | |
|---|---|
| state | the [ListPickerState](-list-picker-state/index.md) object passed to the the List Picker. |
| modifier | the Modifier to be applied to the search bar. |
| onSelectionUpdated | callback when selection has been changed and saved by the app user. It returns a set of [ListPickerItem.id](../com.sap.cloud.mobile.fiori.compose.listpicker.model/-list-picker-item/id.md) of the selected items. |
| onLastItemReached | callback which will be invoked after the user has scrolled to the last item. |
| colors | an object of [ListPickerColors](-list-picker-colors/index.md) if custom colors are to be used. |
| placeholder | the placeholder to be displayed when the search bar's query is empty. |
| leadingIcon | the leading icon to be displayed at the beginning of the search bar container. |
| trailingIcon | the trailing icon to be displayed at the end of the search bar container. |
| content | the content of this search bar that will be displayed below the input field. |
| paddingValues | the padding values to be applied to the content. |
| textStyles | an object of [ListPickerTextStyles](-list-picker-text-styles/index.md) if custom text styles are to be used. |
