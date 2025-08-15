//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.listpicker.model](../index.md)/[ListPickerSection](index.md)/[ListPickerSection](-list-picker-section.md)

# ListPickerSection

[JVM]\
constructor(id: Int = Int.MIN_VALUE, sectionHeader: @Composable() -&gt; Unit, items: List&lt;[ListPickerItem](../-list-picker-item/index.md)&gt;, showDivider: Boolean = true, isSingleSelectSection: Boolean = false)

#### Parameters

JVM

| | |
|---|---|
| id | a unique identifier for the section. By default, the section's position(index) in the list passed to the stringItems/items parameter in [ListPicker](../../com.sap.cloud.mobile.fiori.compose.listpicker.ui/-list-picker.md) is set as the id. |
| sectionHeader | a header, usually consisting of a text and a button, to be displayed for the section. |
| items | the list of [ListPickerItem](../-list-picker-item/index.md) belonging to this section. |
| showDivider | whether to show a divider after the section. The default value is true. |
| isSingleSelectSection | whether the section is single select or multi select. The default value is false. |
