//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.listpicker.ui](index.md)/[ListPickerFooter](-list-picker-footer.md)

# ListPickerFooter

[JVM]\

@Composable

fun [ListPickerFooter](-list-picker-footer.md)(modifier: Modifier = Modifier, state: [ListPickerState](-list-picker-state/index.md), buttonText: CharSequence?, prompt: CharSequence? = null, colors: [ListPickerColors](-list-picker-colors/index.md) = ListPickerDefaults.colors(), textStyles: [ListPickerTextStyles](-list-picker-text-styles/index.md) = ListPickerDefaults.textStyles(), onButtonClick: () -&gt; Unit, elevation: Dp = LocalListPickerFooterElevation.current)

The [PersistentFooter](../com.sap.cloud.mobile.fiori.compose.footer/-persistent-footer.md) displayed in the List Picker.

#### Parameters

JVM

| | |
|---|---|
| modifier | the Modifier to be applied to the footer. |
| state | the [ListPickerState](-list-picker-state/index.md) object passed to the the List Picker. |
| buttonText | the text to be displayed on the footer's button. |
| prompt | the text to be displayed as the footer's helper text. |
| colors | an object of [ListPickerColors](-list-picker-colors/index.md) if custom colors are to be used. |
| textStyles | an object of [ListPickerTextStyles](-list-picker-text-styles/index.md) if custom text styles are to be used. |
| onButtonClick | the callback to be invoked when the footer's button is clicked. |
| elevation | the elevation to be applied to the footer. |
