//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.listpicker.ui](index.md)/[ListPickerSectionHeader](-list-picker-section-header.md)

# ListPickerSectionHeader

[JVM]\

@Composable

fun [ListPickerSectionHeader](-list-picker-section-header.md)(modifier: Modifier = Modifier, state: [ListPickerState](-list-picker-state/index.md), headerLabel: String, showButton: Boolean, buttonText: String = &quot;&quot;, onClick: () -&gt; Unit = {}, textStyles: TextStyle = ListPickerDefaults.textStyles().sectionHeaderLabelStyle().value, colors: [ListPickerColors](-list-picker-colors/index.md) = ListPickerDefaults.colors())

A composable function to display a text and a button as the header section of the List Picker.

The [ListPickerSectionHeaderTestTags](-list-picker-section-header-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in the [ListPickerSectionHeader](-list-picker-section-header.md). This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| modifier | Modifier to apply to the Section Header |
| state | the [ListPickerState](-list-picker-state/index.md) object passed to the the List Picker. |
| headerLabel | the text to be displayed in the header section. |
| showButton | whether to show or hide the button in the header section. |
| buttonText | the text to be displayed on the button in the header section. |
| onClick | the callback to be invoked when user clicks on the button in the header section. |
| textStyles | an object of [ListPickerTextStyles](-list-picker-text-styles/index.md) if custom text styles are to be used. |
| colors | an object of [ListPickerColors](-list-picker-colors/index.md) if custom colors are to be used. |
