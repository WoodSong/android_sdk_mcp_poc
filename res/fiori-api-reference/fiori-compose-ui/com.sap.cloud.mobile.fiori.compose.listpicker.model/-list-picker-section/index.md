//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.listpicker.model](../index.md)/[ListPickerSection](index.md)

# ListPickerSection

data class [ListPickerSection](index.md)(val id: Int = Int.MIN_VALUE, val sectionHeader: @Composable() -&gt; Unit, val items: List&lt;[ListPickerItem](../-list-picker-item/index.md)&gt;, val showDivider: Boolean = true, val isSingleSelectSection: Boolean = false) : Parcelable

A section consisting of [ListPickerItem](../-list-picker-item/index.md).

#### Parameters

JVM

| | |
|---|---|
| id | a unique identifier for the section. By default, the section's position(index) in the list passed to the stringItems/items parameter in [ListPicker](../../com.sap.cloud.mobile.fiori.compose.listpicker.ui/-list-picker.md) is set as the id. |
| sectionHeader | a header, usually consisting of a text and a button, to be displayed for the section. |
| items | the list of [ListPickerItem](../-list-picker-item/index.md) belonging to this section. |
| showDivider | whether to show a divider after the section. The default value is true. |
| isSingleSelectSection | whether the section is single select or multi select. The default value is false. |

## Constructors

| | |
|---|---|
| [ListPickerSection](-list-picker-section.md) | [JVM]<br>constructor(id: Int = Int.MIN_VALUE, sectionHeader: @Composable() -&gt; Unit, items: List&lt;[ListPickerItem](../-list-picker-item/index.md)&gt;, showDivider: Boolean = true, isSingleSelectSection: Boolean = false) |

## Functions

| Name | Summary |
|---|---|
| [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859)(): Int |
| [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859)(p0: Parcel, p1: Int) |

## Properties

| Name | Summary |
|---|---|
| [id](id.md) | [JVM]<br>val [id](id.md): Int |
| [isSingleSelectSection](is-single-select-section.md) | [JVM]<br>val [isSingleSelectSection](is-single-select-section.md): Boolean = false |
| [items](items.md) | [JVM]<br>val [items](items.md): List&lt;[ListPickerItem](../-list-picker-item/index.md)&gt; |
| [sectionHeader](section-header.md) | [JVM]<br>val [sectionHeader](section-header.md): @Composable() -&gt; Unit |
| [showDivider](show-divider.md) | [JVM]<br>val [showDivider](show-divider.md): Boolean = true |
