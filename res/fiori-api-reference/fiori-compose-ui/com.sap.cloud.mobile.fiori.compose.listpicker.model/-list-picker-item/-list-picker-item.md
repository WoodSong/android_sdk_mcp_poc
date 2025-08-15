//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.listpicker.model](../index.md)/[ListPickerItem](index.md)/[ListPickerItem](-list-picker-item.md)

# ListPickerItem

[JVM]\
constructor(item: @Composable() -&gt; Unit, contentDescription: CharSequence, id: Int = Int.MIN_VALUE)

#### Parameters

JVM

| | |
|---|---|
| item | the Composable that can be picked. |
| contentDescription | the content description for the item. The state of the item: checked, not checked, selected, not selected. will be appended to this content description appropriately. |
| id | a unique identifier for the item. By default, the item's position(index) in the list passed to the stringItems/items parameter in [ListPicker](../../com.sap.cloud.mobile.fiori.compose.listpicker.ui/-list-picker.md) is set as the id. |
