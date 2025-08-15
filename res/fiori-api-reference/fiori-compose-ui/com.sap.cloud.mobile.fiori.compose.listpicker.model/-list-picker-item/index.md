//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.listpicker.model](../index.md)/[ListPickerItem](index.md)

# ListPickerItem

data class [ListPickerItem](index.md)(val item: @Composable() -&gt; Unit, val contentDescription: CharSequence, val id: Int = Int.MIN_VALUE) : Parcelable

The item that can be picked.

#### Parameters

JVM

| | |
|---|---|
| item | the Composable that can be picked. |
| contentDescription | the content description for the item. The state of the item: checked, not checked, selected, not selected. will be appended to this content description appropriately. |
| id | a unique identifier for the item. By default, the item's position(index) in the list passed to the stringItems/items parameter in [ListPicker](../../com.sap.cloud.mobile.fiori.compose.listpicker.ui/-list-picker.md) is set as the id. |

## Constructors

| | |
|---|---|
| [ListPickerItem](-list-picker-item.md) | [JVM]<br>constructor(item: @Composable() -&gt; Unit, contentDescription: CharSequence, id: Int = Int.MIN_VALUE) |

## Functions

| Name | Summary |
|---|---|
| [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859)(): Int |
| [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859)(p0: Parcel, p1: Int) |

## Properties

| Name | Summary |
|---|---|
| [contentDescription](content-description.md) | [JVM]<br>val [contentDescription](content-description.md): CharSequence |
| [id](id.md) | [JVM]<br>val [id](id.md): Int |
| [item](item.md) | [JVM]<br>val [item](item.md): @Composable() -&gt; Unit |
