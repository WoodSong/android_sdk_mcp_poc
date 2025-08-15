//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.listpicker.model](../index.md)/[SelectedSectionData](index.md)

# SelectedSectionData

data class [SelectedSectionData](index.md)(val showSelected: Boolean = true, val allItemsLabel: CharSequence? = null, val selectedItemsLabel: CharSequence? = null, val selectAllButtonText: CharSequence? = null, val deselectAllButtonText: CharSequence? = null) : Parcelable

Data class for the selected items section in a multi select list.

#### Parameters

JVM

| | |
|---|---|
| showSelected | whether to display the selected items section. The default value is true. |
| allItemsLabel | the label to be displayed on top of the [ListPickerItem](../-list-picker-item/index.md) items. The default text is provided if none is supplied. |
| selectedItemsLabel | the label to be displayed on top of the selected items. The default text is provided if none is supplied. |
| selectAllButtonText | the text to be displayed on the Select All button. The default text is provided if none is supplied. |
| deselectAllButtonText | the text to be displayed in the Deselect All button. The default text is provided if none is supplied. |

## Constructors

| | |
|---|---|
| [SelectedSectionData](-selected-section-data.md) | [JVM]<br>constructor(showSelected: Boolean = true, allItemsLabel: CharSequence? = null, selectedItemsLabel: CharSequence? = null, selectAllButtonText: CharSequence? = null, deselectAllButtonText: CharSequence? = null) |

## Functions

| Name | Summary |
|---|---|
| [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859)(): Int |
| [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859)(p0: Parcel, p1: Int) |

## Properties

| Name | Summary |
|---|---|
| [allItemsLabel](all-items-label.md) | [JVM]<br>val [allItemsLabel](all-items-label.md): CharSequence? = null |
| [deselectAllButtonText](deselect-all-button-text.md) | [JVM]<br>val [deselectAllButtonText](deselect-all-button-text.md): CharSequence? = null |
| [selectAllButtonText](select-all-button-text.md) | [JVM]<br>val [selectAllButtonText](select-all-button-text.md): CharSequence? = null |
| [selectedItemsLabel](selected-items-label.md) | [JVM]<br>val [selectedItemsLabel](selected-items-label.md): CharSequence? = null |
| [showSelected](show-selected.md) | [JVM]<br>val [showSelected](show-selected.md): Boolean = true |
