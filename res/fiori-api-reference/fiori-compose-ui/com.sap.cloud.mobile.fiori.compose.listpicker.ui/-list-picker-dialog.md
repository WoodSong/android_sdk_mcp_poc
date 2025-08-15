//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.listpicker.ui](index.md)/[ListPickerDialog](-list-picker-dialog.md)

# ListPickerDialog

[JVM]\

@JvmName(name = &quot;ListPickerDialogString&quot;)

@Composable

fun [ListPickerDialog](-list-picker-dialog.md)(state: [ListPickerState](-list-picker-state/index.md), modifier: Modifier = Modifier, stringItems: List&lt;String&gt;, onSelectionUpdated: (Set&lt;Int&gt;) -&gt; Unit? = null, colors: [ListPickerColors](-list-picker-colors/index.md) = ListPickerDefaults.colors(), textStyles: [ListPickerTextStyles](-list-picker-text-styles/index.md) = ListPickerDefaults.textStyles(), layout: @Composable(@Composable(Modifier) -&gt; Unit) -&gt; Unit? = null, onLastItemReached: () -&gt; Unit? = null)

List Picker composable function to display the list in a dialog. This can be used to show the List Picker directly without displaying the label and value.

Note: This will create the List Picker but will not display it. To display it, call [listPickerOpenPickerDialog](list-picker-open-picker-dialog.md).

#### Parameters

JVM

| | |
|---|---|
| state | an object of [ListPickerState](-list-picker-state/index.md) that defines the characteristics of the List Picker. |
| modifier | optional modifier for the List Picker that is passed on to the bottom sheet/Alert dialog. |
| stringItems | list of String items that will be displayed as the options in the List Picker. |
| onSelectionUpdated | callback when selection has been changed and saved by the app user. It returns a set of [ListPickerItem.id](../com.sap.cloud.mobile.fiori.compose.listpicker.model/-list-picker-item/id.md) of the selected items. Note: It is the app developer's responsibility to display the appropriate value in [ListPickerData.displayValue](../com.sap.cloud.mobile.fiori.compose.listpicker.model/-list-picker-data/display-value.md) based on the ids. |
| colors | an object of [ListPickerColors](-list-picker-colors/index.md) if custom colors are to be used. |
| textStyles | an object of [ListPickerTextStyles](-list-picker-text-styles/index.md) if custom text styles are to be used. |
| layout | custom layout that can be used inside the List Picker. The list of items will be returned which can be used in the layout. It is highly recommended to use a ConstraintLayout as the parent of the custom layout so as to ensure that all the items are visible. |
| onLastItemReached | callback which will be invoked after the user has scrolled to the last item. |

[JVM]\

@JvmName(name = &quot;ListPickerDialogItems&quot;)

@Composable

fun [ListPickerDialog](-list-picker-dialog.md)(state: [ListPickerState](-list-picker-state/index.md), modifier: Modifier = Modifier, items: List&lt;[ListPickerItem](../com.sap.cloud.mobile.fiori.compose.listpicker.model/-list-picker-item/index.md)&gt; = listOf(), onSelectionUpdated: (Set&lt;Int&gt;) -&gt; Unit? = null, colors: [ListPickerColors](-list-picker-colors/index.md) = ListPickerDefaults.colors(), textStyles: [ListPickerTextStyles](-list-picker-text-styles/index.md) = ListPickerDefaults.textStyles(), layout: @Composable(@Composable(Modifier) -&gt; Unit) -&gt; Unit? = null, onLastItemReached: () -&gt; Unit? = null)

List Picker composable function to display the list in a dialog. This can be used to show the List Picker directly without displaying the label and value.

Note: This will create the List Picker but will not display it. To display it, call [listPickerOpenPickerDialog](list-picker-open-picker-dialog.md).

#### Parameters

JVM

| | |
|---|---|
| state | an object of [ListPickerState](-list-picker-state/index.md) that defines the characteristics of the List Picker. |
| modifier | optional modifier for the List Picker that is passed on to the bottom sheet/Alert dialog. |
| items | the list of [ListPickerItem](../com.sap.cloud.mobile.fiori.compose.listpicker.model/-list-picker-item/index.md) items that will be displayed as the options in the List Picker. |
| onSelectionUpdated | callback when selection has been changed and saved by the app user. It returns a set of [ListPickerItem.id](../com.sap.cloud.mobile.fiori.compose.listpicker.model/-list-picker-item/id.md) of the selected items. Note: It is the app developer's responsibility to display the appropriate value in [ListPickerData.displayValue](../com.sap.cloud.mobile.fiori.compose.listpicker.model/-list-picker-data/display-value.md) based on the ids. |
| colors | an object of [ListPickerColors](-list-picker-colors/index.md) if custom colors are to be used. |
| textStyles | an object of [ListPickerTextStyles](-list-picker-text-styles/index.md) if custom text styles are to be used. |
| layout | custom layout that can be used inside the List Picker. The list of items will be returned which can be used in the layout. It is highly recommended to use a ConstraintLayout as the parent of the custom layout so as to ensure that all the items are visible. |
| onLastItemReached | callback which will be invoked after the user has scrolled to the last item. |

[JVM]\

@JvmName(name = &quot;ListPickerDialogSections&quot;)

@Composable

fun [ListPickerDialog](-list-picker-dialog.md)(state: [ListPickerState](-list-picker-state/index.md), modifier: Modifier = Modifier, sections: List&lt;[ListPickerSection](../com.sap.cloud.mobile.fiori.compose.listpicker.model/-list-picker-section/index.md)&gt; = listOf(), onSelectionUpdated: (Set&lt;Int&gt;) -&gt; Unit? = null, colors: [ListPickerColors](-list-picker-colors/index.md) = ListPickerDefaults.colors(), textStyles: [ListPickerTextStyles](-list-picker-text-styles/index.md) = ListPickerDefaults.textStyles(), layout: @Composable(@Composable(Modifier) -&gt; Unit) -&gt; Unit? = null, onLastItemReached: () -&gt; Unit? = null)

List Picker composable function to display the list in a dialog. This can be used to show the List Picker directly without displaying the label and value.

Note: This will create the List Picker but will not display it. To display it, call [listPickerOpenPickerDialog](list-picker-open-picker-dialog.md).

#### Parameters

JVM

| | |
|---|---|
| state | an object of [ListPickerState](-list-picker-state/index.md) that defines the characteristics of the List Picker. |
| modifier | optional modifier for the List Picker that is passed on to the bottom sheet/alert dialog. |
| sections | the list of [ListPickerSection](../com.sap.cloud.mobile.fiori.compose.listpicker.model/-list-picker-section/index.md) sections that will be displayed as the options in the List Picker. |
| onSelectionUpdated | callback when selection has been changed and saved by the app user. It returns a set of [ListPickerItem.id](../com.sap.cloud.mobile.fiori.compose.listpicker.model/-list-picker-item/id.md) of the selected items. Note: It is the app developer's responsibility to display the appropriate value in [ListPickerData.displayValue](../com.sap.cloud.mobile.fiori.compose.listpicker.model/-list-picker-data/display-value.md) based on the ids. |
| colors | an object of [ListPickerColors](-list-picker-colors/index.md) if custom colors are to be used. |
| textStyles | an object of [ListPickerTextStyles](-list-picker-text-styles/index.md) if custom text styles are to be used. |
| layout | custom layout that can be used inside the List Picker. The list of items will be returned which can be used in the layout. It is highly recommended to use a ConstraintLayout as the parent of the custom layout so as to ensure that all the items are visible. |
| onLastItemReached | callback which will be invoked after the user has scrolled to the last item. |
