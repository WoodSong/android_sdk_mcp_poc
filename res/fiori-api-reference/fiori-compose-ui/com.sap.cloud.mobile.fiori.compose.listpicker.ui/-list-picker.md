//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.listpicker.ui](index.md)/[ListPicker](-list-picker.md)

# ListPicker

[JVM]\

@JvmName(name = &quot;ListPickerString&quot;)

@Composable

fun [ListPicker](-list-picker.md)(stringItems: List&lt;String&gt;, data: [ListPickerData](../com.sap.cloud.mobile.fiori.compose.listpicker.model/-list-picker-data/index.md), modifier: Modifier = Modifier, onSelectionUpdated: (Set&lt;Int&gt;) -&gt; Unit? = null, colors: [ListPickerColors](-list-picker-colors/index.md) = ListPickerDefaults.colors(), textStyles: [ListPickerTextStyles](-list-picker-text-styles/index.md) = ListPickerDefaults.textStyles(), layout: @Composable(@Composable(listModifier: Modifier) -&gt; Unit) -&gt; Unit? = null, onLastItemReached: () -&gt; Unit? = null, onHyperlinkClick: () -&gt; Unit? = null)

List Picker for String items. This is a convenience Composable function of the more generalized [ListPicker](-list-picker.md) for items of type String. The String items are displayed inside Text Composable functions and the item's index inside the list is set as the [ListPickerItem.id](../com.sap.cloud.mobile.fiori.compose.listpicker.model/-list-picker-item/id.md). It also provides a basic implementation of [SearchData.onQueryChange](../com.sap.cloud.mobile.fiori.compose.listpicker.model/-search-data/on-query-change.md) by default. This function always remembers the [ListPickerState](-list-picker-state/index.md) using [rememberListPickerState](remember-list-picker-state.md). If you do not wish to remember, use the API that accepts the state parameter instead.

The [ListPickerTestTags](-list-picker-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in the [ListPicker](-list-picker.md). This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| stringItems | list of String items that will be displayed as the options in the List Picker. |
| data | an object of [ListPickerData](../com.sap.cloud.mobile.fiori.compose.listpicker.model/-list-picker-data/index.md) that defines the characteristics of the List Picker. |
| modifier | optional modifier for the List Picker that is passed on to the bottom sheet/Alert dialog. |
| onSelectionUpdated | callback when selection has been changed and saved by the app user. This returns a set of [ListPickerItem.id](../com.sap.cloud.mobile.fiori.compose.listpicker.model/-list-picker-item/id.md) of the selected items. Note: It is the app developer's responsibility to display the appropriate value in [ListPickerData.displayValue](../com.sap.cloud.mobile.fiori.compose.listpicker.model/-list-picker-data/display-value.md) based on the ids. |
| colors | an object of [ListPickerColors](-list-picker-colors/index.md) if custom colors are to be used. |
| textStyles | an object of [ListPickerTextStyles](-list-picker-text-styles/index.md) if custom text styles are to be used. |
| layout | custom layout that can be used inside the List Picker. The list of items will be returned which can be used in the layout. It is highly recommended to use a ConstraintLayout as the parent of the custom layout so as to ensure that all the items are visible. |
| onLastItemReached | callback which will be invoked after the user has scrolled to the last item. |
| onHyperlinkClick | callback which will be invoked when the hyperlink of the inline notice is clicked. |

[JVM]\

@JvmName(name = &quot;ListPickerStringState&quot;)

@Composable

fun [ListPicker](-list-picker.md)(stringItems: List&lt;String&gt;, state: [ListPickerState](-list-picker-state/index.md), modifier: Modifier = Modifier, onSelectionUpdated: (Set&lt;Int&gt;) -&gt; Unit? = null, colors: [ListPickerColors](-list-picker-colors/index.md) = ListPickerDefaults.colors(), textStyles: [ListPickerTextStyles](-list-picker-text-styles/index.md) = ListPickerDefaults.textStyles(), layout: @Composable(@Composable(listModifier: Modifier) -&gt; Unit) -&gt; Unit? = null, onLastItemReached: () -&gt; Unit? = null, onHyperlinkClick: () -&gt; Unit? = null)

List Picker for String items. This is a convenience Composable function of the more generalized [ListPicker](-list-picker.md) for items of type String. The String items are displayed inside Text Composable functions and the item's index inside the list is set as the [ListPickerItem.id](../com.sap.cloud.mobile.fiori.compose.listpicker.model/-list-picker-item/id.md). It also provides a basic implementation of [SearchData.onQueryChange](../com.sap.cloud.mobile.fiori.compose.listpicker.model/-search-data/on-query-change.md) by default. See [rememberListPickerState](remember-list-picker-state.md) and LazyListState for more details.

The [ListPickerTestTags](-list-picker-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in the [ListPicker](-list-picker.md). This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| stringItems | list of String items that will be displayed as the options in the List Picker. |
| state | an object of [ListPickerState](-list-picker-state/index.md) that defines the characteristics of the List Picker. |
| modifier | optional modifier for the List Picker that is passed on to the bottom sheet/Alert dialog. |
| onSelectionUpdated | callback when selection has been changed and saved by the app user. This returns a set of [ListPickerItem.id](../com.sap.cloud.mobile.fiori.compose.listpicker.model/-list-picker-item/id.md) of the selected items. Note: It is the app developer's responsibility to display the appropriate value in [ListPickerData.displayValue](../com.sap.cloud.mobile.fiori.compose.listpicker.model/-list-picker-data/display-value.md) based on the ids. |
| colors | an object of [ListPickerColors](-list-picker-colors/index.md) if custom colors are to be used. |
| textStyles | an object of [ListPickerTextStyles](-list-picker-text-styles/index.md) if custom text styles are to be used. |
| layout | custom layout that can be used inside the List Picker. The list of items will be returned which can be used in the layout. It is highly recommended to use a ConstraintLayout as the parent of the custom layout so as to ensure that all the items are visible. |
| onLastItemReached | callback which will be invoked after the user has scrolled to the last item. |
| onHyperlinkClick | callback which will be invoked when the hyperlink of the inline notice is clicked. |

[JVM]\

@Composable

@JvmName(name = &quot;ListPickerItems&quot;)

fun [ListPicker](-list-picker.md)(items: List&lt;[ListPickerItem](../com.sap.cloud.mobile.fiori.compose.listpicker.model/-list-picker-item/index.md)&gt;, data: [ListPickerData](../com.sap.cloud.mobile.fiori.compose.listpicker.model/-list-picker-data/index.md), modifier: Modifier = Modifier, onSelectionUpdated: (Set&lt;Int&gt;) -&gt; Unit? = null, colors: [ListPickerColors](-list-picker-colors/index.md) = ListPickerDefaults.colors(), textStyles: [ListPickerTextStyles](-list-picker-text-styles/index.md) = ListPickerDefaults.textStyles(), layout: @Composable(@Composable(listModifier: Modifier) -&gt; Unit) -&gt; Unit? = null, onLastItemReached: () -&gt; Unit? = null, onHyperlinkClick: () -&gt; Unit? = null)

List Picker Composable function. The list is displayed in a bottom sheet on a phone and in an alert dialog on a tablet. Its various properties can be configured using the [data](-list-picker.md) parameter. If [ListPickerItem.id](../com.sap.cloud.mobile.fiori.compose.listpicker.model/-list-picker-item/id.md) is not set for any item, the item's index in the list is set as the id. This function always remembers the [ListPickerState](-list-picker-state/index.md) using [rememberListPickerState](remember-list-picker-state.md). If you do not wish to remember, use the API that accepts the state parameter instead

The [ListPickerTestTags](-list-picker-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in the [ListPicker](-list-picker.md). This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| items | the list of [ListPickerItem](../com.sap.cloud.mobile.fiori.compose.listpicker.model/-list-picker-item/index.md) items that will be displayed as the options in the List Picker. |
| data | an object of [ListPickerData](../com.sap.cloud.mobile.fiori.compose.listpicker.model/-list-picker-data/index.md) that defines the characteristics of the List Picker. |
| modifier | optional modifier for the List Picker that is passed on to the bottom sheet/Alert dialog. |
| onSelectionUpdated | callback when selection has been changed and saved by the app user. It returns a set of [ListPickerItem.id](../com.sap.cloud.mobile.fiori.compose.listpicker.model/-list-picker-item/id.md) of the selected items. Note: It is the app developer's responsibility to display the appropriate value in [ListPickerData.displayValue](../com.sap.cloud.mobile.fiori.compose.listpicker.model/-list-picker-data/display-value.md) based on the ids. |
| colors | an object of [ListPickerColors](-list-picker-colors/index.md) if custom colors are to be used. |
| textStyles | an object of [ListPickerTextStyles](-list-picker-text-styles/index.md) if custom text styles are to be used. |
| layout | custom layout that can be used inside the List Picker. The list of items will be returned which can be used in the layout. It is highly recommended to use a ConstraintLayout as the parent of the custom layout so as to ensure that all the items are visible. |
| onLastItemReached | callback which will be invoked after the user has scrolled to the last item. |
| onHyperlinkClick | callback which will be invoked when the hyperlink of the inline notice is clicked. |

[JVM]\

@Composable

@JvmName(name = &quot;ListPickerItemsState&quot;)

fun [ListPicker](-list-picker.md)(items: List&lt;[ListPickerItem](../com.sap.cloud.mobile.fiori.compose.listpicker.model/-list-picker-item/index.md)&gt;, state: [ListPickerState](-list-picker-state/index.md), modifier: Modifier = Modifier, onSelectionUpdated: (Set&lt;Int&gt;) -&gt; Unit? = null, colors: [ListPickerColors](-list-picker-colors/index.md) = ListPickerDefaults.colors(), textStyles: [ListPickerTextStyles](-list-picker-text-styles/index.md) = ListPickerDefaults.textStyles(), layout: @Composable(@Composable(listModifier: Modifier) -&gt; Unit) -&gt; Unit? = null, onLastItemReached: () -&gt; Unit? = null, onHyperlinkClick: () -&gt; Unit? = null)

List Picker Composable function. The list is displayed in a bottom sheet on a phone and in an alert dialog on a tablet. Its various properties can be configured using the [state](-list-picker.md) parameter. See [rememberListPickerState](remember-list-picker-state.md) and LazyListState for more details. If [ListPickerItem.id](../com.sap.cloud.mobile.fiori.compose.listpicker.model/-list-picker-item/id.md) is not set for any item, the item's index in the list is set as the id.

The [ListPickerTestTags](-list-picker-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in the [ListPicker](-list-picker.md). This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| items | the list of [ListPickerItem](../com.sap.cloud.mobile.fiori.compose.listpicker.model/-list-picker-item/index.md) items that will be displayed as the options in the List Picker. |
| state | an object of [ListPickerState](-list-picker-state/index.md) that defines the characteristics of the List Picker. |
| modifier | optional modifier for the List Picker that is passed on to the bottom sheet/Alert dialog. |
| onSelectionUpdated | callback when selection has been changed and saved by the app user. It returns a set of [ListPickerItem.id](../com.sap.cloud.mobile.fiori.compose.listpicker.model/-list-picker-item/id.md) of the selected items. Note: It is the app developer's responsibility to display the appropriate value in [ListPickerData.displayValue](../com.sap.cloud.mobile.fiori.compose.listpicker.model/-list-picker-data/display-value.md) based on the ids. |
| colors | an object of [ListPickerColors](-list-picker-colors/index.md) if custom colors are to be used. |
| textStyles | an object of [ListPickerTextStyles](-list-picker-text-styles/index.md) if custom text styles are to be used. |
| layout | custom layout that can be used inside the List Picker. The list of items will be returned which can be used in the layout. It is highly recommended to use a ConstraintLayout as the parent of the custom layout so as to ensure that all the items are visible. |
| onLastItemReached | callback which will be invoked after the user has scrolled to the last item. |
| onHyperlinkClick | callback which will be invoked when the hyperlink of the inline notice is clicked. |

[JVM]\

@Composable

@JvmName(name = &quot;ListPickerSections&quot;)

fun [ListPicker](-list-picker.md)(sections: List&lt;[ListPickerSection](../com.sap.cloud.mobile.fiori.compose.listpicker.model/-list-picker-section/index.md)&gt;, state: [ListPickerState](-list-picker-state/index.md), modifier: Modifier = Modifier, onSelectionUpdated: (Set&lt;Int&gt;) -&gt; Unit? = null, colors: [ListPickerColors](-list-picker-colors/index.md) = ListPickerDefaults.colors(), textStyles: [ListPickerTextStyles](-list-picker-text-styles/index.md) = ListPickerDefaults.textStyles(), layout: @Composable(@Composable(listModifier: Modifier) -&gt; Unit) -&gt; Unit? = null, onLastItemReached: () -&gt; Unit? = null, onHyperlinkClick: () -&gt; Unit? = null)

List Picker Composable function. The list is displayed in a bottom sheet on a phone and in an alert dialog on a tablet. Its various properties can be configured using the [state](-list-picker.md) parameter. See [rememberListPickerState](remember-list-picker-state.md) and LazyListState for more details. If [ListPickerItem.id](../com.sap.cloud.mobile.fiori.compose.listpicker.model/-list-picker-item/id.md) is not set for any item, the item's index in the list is set as the id.

The [ListPickerTestTags](-list-picker-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in the [ListPicker](-list-picker.md). This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| sections | the list of [ListPickerSection](../com.sap.cloud.mobile.fiori.compose.listpicker.model/-list-picker-section/index.md) that will be displayed as the options in the List Picker. |
| state | an object of [ListPickerState](-list-picker-state/index.md) that defines the characteristics of the List Picker. |
| modifier | optional modifier for the List Picker that is passed on to the bottom sheet/Alert dialog. |
| onSelectionUpdated | callback when selection has been changed and saved by the app user. It returns a set of [ListPickerItem.id](../com.sap.cloud.mobile.fiori.compose.listpicker.model/-list-picker-item/id.md) of the selected items. Note: It is the app developer's responsibility to display the appropriate value in [ListPickerData.displayValue](../com.sap.cloud.mobile.fiori.compose.listpicker.model/-list-picker-data/display-value.md) based on the ids. |
| colors | an object of [ListPickerColors](-list-picker-colors/index.md) if custom colors are to be used. |
| textStyles | an object of [ListPickerTextStyles](-list-picker-text-styles/index.md) if custom text styles are to be used. |
| layout | custom layout that can be used inside the List Picker. The list of items will be returned which can be used in the layout. It is highly recommended to use a ConstraintLayout as the parent of the custom layout so as to ensure that all the items are visible. |
| onLastItemReached | callback which will be invoked after the user has scrolled to the last item. |
| onHyperlinkClick | callback which will be invoked when the hyperlink of the inline notice is clicked. |
