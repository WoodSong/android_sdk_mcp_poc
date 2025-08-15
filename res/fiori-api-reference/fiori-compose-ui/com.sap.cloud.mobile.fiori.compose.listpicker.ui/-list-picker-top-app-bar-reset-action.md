//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.listpicker.ui](index.md)/[ListPickerTopAppBarResetAction](-list-picker-top-app-bar-reset-action.md)

# ListPickerTopAppBarResetAction

[JVM]\

@Composable

fun [ListPickerTopAppBarResetAction](-list-picker-top-app-bar-reset-action.md)(state: [ListPickerState](-list-picker-state/index.md), modifier: Modifier = Modifier, text: String = if (state.data.resetSelectionsData.label.isNullOrEmpty()) {
        stringResource(id = R.string.list_picker_reset)
    } else {
        state.data.resetSelectionsData.label.toString()
    }, colors: [ListPickerColors](-list-picker-colors/index.md) = ListPickerDefaults.colors())

A [FioriTextButton](../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-text-button.md) composable function to be used for the reset action of the [ListPickerTopAppBar](-list-picker-top-app-bar.md).

#### Parameters

JVM

| | |
|---|---|
| state | the [ListPickerState](-list-picker-state/index.md) object passed to the the List Picker. |
| modifier | the Modifier to be applied to the reset button of the Top App Bar. |
| text | the text to be displayed on the reset button of the Top App Bar. |
| colors | an object of [ListPickerColors](-list-picker-colors/index.md) if custom colors are to be used. |
