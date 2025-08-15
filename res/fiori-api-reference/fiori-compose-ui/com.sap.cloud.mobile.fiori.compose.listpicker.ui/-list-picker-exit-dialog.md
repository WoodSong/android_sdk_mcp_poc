//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.listpicker.ui](index.md)/[ListPickerExitDialog](-list-picker-exit-dialog.md)

# ListPickerExitDialog

[JVM]\

@Composable

fun [ListPickerExitDialog](-list-picker-exit-dialog.md)(state: [ListPickerState](-list-picker-state/index.md), modifier: Modifier = Modifier, onSelectionUpdated: (Set&lt;Int&gt;) -&gt; Unit? = null, confirmButtonOnClick: () -&gt; Unit = {
        listPickerCloseAndSaveSelectedItems(state, onSelectionUpdated)
    }, dismissButtonOnClick: () -&gt; Unit = {
        listPickerCloseAndRestoreOriginalSelectedItems(state)
    }, textStyles: [ListPickerTextStyles](-list-picker-text-styles/index.md) = ListPickerDefaults.textStyles(), colors: [ListPickerColors](-list-picker-colors/index.md) = ListPickerDefaults.colors())

The AlertDialog displayed when user closes the List Picker without applying their selections.

#### Parameters

JVM

| | |
|---|---|
| state | the [ListPickerState](-list-picker-state/index.md) object passed to the the List Picker. |
| modifier | the Modifier to be applied to the dialog. |
| onSelectionUpdated | callback when selection has been changed and saved by the app user. It returns a set of [ListPickerItem.id](../com.sap.cloud.mobile.fiori.compose.listpicker.model/-list-picker-item/id.md) of the selected items. |
| confirmButtonOnClick | callback invoked when the user clicks on the confirm button of thee dialog. |
| dismissButtonOnClick | callback invoked when the user clicks on the dismiss button of thee dialog. |
| textStyles | an object of [ListPickerTextStyles](-list-picker-text-styles/index.md) if custom text styles are to be used. |
| colors | an object of [ListPickerColors](-list-picker-colors/index.md) if custom colors are to be used. |
