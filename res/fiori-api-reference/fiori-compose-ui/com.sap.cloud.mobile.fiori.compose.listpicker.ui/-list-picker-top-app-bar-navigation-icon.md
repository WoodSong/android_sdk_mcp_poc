//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.listpicker.ui](index.md)/[ListPickerTopAppBarNavigationIcon](-list-picker-top-app-bar-navigation-icon.md)

# ListPickerTopAppBarNavigationIcon

[JVM]\

@Composable

fun [ListPickerTopAppBarNavigationIcon](-list-picker-top-app-bar-navigation-icon.md)(state: [ListPickerState](-list-picker-state/index.md), modifier: Modifier = Modifier, @DrawableResresId: Int = R.drawable.ic_sap_icon_decline, contentDescription: String = stringResource(id = R.string.list_picker_close), colors: [ListPickerColors](-list-picker-colors/index.md) = ListPickerDefaults.colors())

An [FioriStandardIconButton](../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-standard-icon-button.md) composable function to be used as the navigation icon of the [ListPickerTopAppBar](-list-picker-top-app-bar.md).

#### Parameters

JVM

| | |
|---|---|
| state | the [ListPickerState](-list-picker-state/index.md) object passed to the the List Picker. |
| modifier | the Modifier to be applied to the navigation icon of the Top App Bar. |
| resId | the resource id of the navigation icon. |
| contentDescription | the content description of the navigation icon. |
| colors | an object of [ListPickerColors](-list-picker-colors/index.md) if custom colors are to be used. |
