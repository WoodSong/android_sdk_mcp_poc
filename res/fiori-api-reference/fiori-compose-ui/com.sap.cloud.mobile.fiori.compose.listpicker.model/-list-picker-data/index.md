//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.listpicker.model](../index.md)/[ListPickerData](index.md)

# ListPickerData

data class [ListPickerData](index.md)(val enabled: Boolean = true, val label: CharSequence? = null, val displayValue: CharSequence? = null, val hint: CharSequence? = null, val pickerTitle: CharSequence? = null, val isSingleSelect: Boolean = false, val showExpanded: Boolean = false, val showSelectorOnStart: Boolean = true, val autoSaveSelection: Boolean = false, val anchorButtonText: CharSequence? = null, val selectedItems: MutableSet&lt;Int&gt; = mutableSetOf(), val selectedSectionData: [SelectedSectionData](../-selected-section-data/index.md) = SelectedSectionData(), val exitDialogData: [ExitDialogData](../-exit-dialog-data/index.md) = ExitDialogData(), val footerData: [FooterData](../-footer-data/index.md) = FooterData(), val validationData: [ValidationData](../-validation-data/index.md) = ValidationData(), val searchData: [SearchData](../-search-data/index.md) = SearchData(), val showProgressIndicator: Boolean = false, val resetSelectionsData: [ResetSelectionsData](../-reset-selections-data/index.md) = ResetSelectionsData(), val isRequired: Boolean = false, val inlineNoticeData: [InlineNoticeData](../../com.sap.cloud.mobile.fiori.compose.inlinenotice.model/-inline-notice-data/index.md) = InlineNoticeData(), val defaultSelectedItems: Set&lt;Int&gt;? = null) : Parcelable

Data class for the [ListPicker](../../com.sap.cloud.mobile.fiori.compose.listpicker.ui/-list-picker.md)

#### Parameters

JVM

| | |
|---|---|
| enabled | whether the List Picker is enabled or not. The default value is true. |
| label | the label of the List Picker. |
| displayValue | the value to be displayed when the item is selected. |
| hint | a hint to be displayed. |
| pickerTitle | the title of the List Picker bottom sheet/dialog. |
| isSingleSelect | whether the list is single select or multi select. The default value is false. |
| showExpanded | whether the List Picker bottom sheet should be shown in fully expanded state. The default value is false. |
| showSelectorOnStart | whether to show the checkbox/radio buttons at the start or at the end of the layout. The default value is true(start). |
| autoSaveSelection | whether to save automatically on selecting an item in a single select list. The default value is false. |
| anchorButtonText | the text to be displayed on the anchor FAB, which, upon clicking, scrolls to the top in a multi select list. Default text is provided if none is supplied. |
| selectedItems | set of indices of pre-selected items corresponding to the indices of the items list. It is the app developer's responsibility to display the appropriate value in [ListPickerData.displayValue](display-value.md) based on the indices |
| selectedSectionData | an object of [SelectedSectionData](../-selected-section-data/index.md) if the selected items section is to be displayed in a multi select list, |
| exitDialogData | an object of [ExitDialogData](../-exit-dialog-data/index.md) if the exit dialog is to be displayed. |
| footerData | an object of [FooterData](../-footer-data/index.md) if a footer is to be displayed. The footer can only be hidden if [ListPickerData.autoSaveSelection](auto-save-selection.md) is set to true. In every other case, it is always shown. |
| validationData | an object of [ValidationData](../-validation-data/index.md) if validation is to be performed. |
| searchData | an object of [SearchData](../-search-data/index.md) to implement search in the List Picker. |
| showProgressIndicator | whether to show a [FioriCircularProgressIndicator](../../com.sap.cloud.mobile.fiori.compose.progressindicator/-fiori-circular-progress-indicator.md) when the end of the list is reached and more items are required to be loaded. Default value is false. |
| resetSelectionsData | an object of [ResetSelectionsData](../-reset-selections-data/index.md) to enable or disable reset selections functionality. |
| isRequired | whether the List Picker is a required field. This adds an &quot;*&quot; to the label and handles accessibility. No validation is performed. The default value is false. |
| inlineNoticeData | an object of [InlineNoticeData](../../com.sap.cloud.mobile.fiori.compose.inlinenotice.model/-inline-notice-data/index.md) to show an inline notice at the bottom of the List Picker. |
| defaultSelectedItems | a set of default selected items. This is used to for reset selections functionality. |

## Constructors

| | |
|---|---|
| [ListPickerData](-list-picker-data.md) | [JVM]<br>constructor(enabled: Boolean = true, label: CharSequence? = null, displayValue: CharSequence? = null, hint: CharSequence? = null, pickerTitle: CharSequence? = null, isSingleSelect: Boolean = false, showExpanded: Boolean = false, showSelectorOnStart: Boolean = true, autoSaveSelection: Boolean = false, anchorButtonText: CharSequence? = null, selectedItems: MutableSet&lt;Int&gt; = mutableSetOf(), selectedSectionData: [SelectedSectionData](../-selected-section-data/index.md) = SelectedSectionData(), exitDialogData: [ExitDialogData](../-exit-dialog-data/index.md) = ExitDialogData(), footerData: [FooterData](../-footer-data/index.md) = FooterData(), validationData: [ValidationData](../-validation-data/index.md) = ValidationData(), searchData: [SearchData](../-search-data/index.md) = SearchData(), showProgressIndicator: Boolean = false, resetSelectionsData: [ResetSelectionsData](../-reset-selections-data/index.md) = ResetSelectionsData(), isRequired: Boolean = false, inlineNoticeData: [InlineNoticeData](../../com.sap.cloud.mobile.fiori.compose.inlinenotice.model/-inline-notice-data/index.md) = InlineNoticeData(), defaultSelectedItems: Set&lt;Int&gt;? = null) |

## Functions

| Name | Summary |
|---|---|
| [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859)(): Int |
| [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859)(p0: Parcel, p1: Int) |

## Properties

| Name | Summary |
|---|---|
| [anchorButtonText](anchor-button-text.md) | [JVM]<br>val [anchorButtonText](anchor-button-text.md): CharSequence? = null |
| [autoSaveSelection](auto-save-selection.md) | [JVM]<br>val [autoSaveSelection](auto-save-selection.md): Boolean = false |
| [defaultSelectedItems](default-selected-items.md) | [JVM]<br>val [defaultSelectedItems](default-selected-items.md): Set&lt;Int&gt;? = null |
| [displayValue](display-value.md) | [JVM]<br>val [displayValue](display-value.md): CharSequence? = null |
| [enabled](enabled.md) | [JVM]<br>val [enabled](enabled.md): Boolean = true |
| [exitDialogData](exit-dialog-data.md) | [JVM]<br>val [exitDialogData](exit-dialog-data.md): [ExitDialogData](../-exit-dialog-data/index.md) |
| [footerData](footer-data.md) | [JVM]<br>val [footerData](footer-data.md): [FooterData](../-footer-data/index.md) |
| [hint](hint.md) | [JVM]<br>val [hint](hint.md): CharSequence? = null |
| [inlineNoticeData](inline-notice-data.md) | [JVM]<br>val [inlineNoticeData](inline-notice-data.md): [InlineNoticeData](../../com.sap.cloud.mobile.fiori.compose.inlinenotice.model/-inline-notice-data/index.md) |
| [isRequired](is-required.md) | [JVM]<br>val [isRequired](is-required.md): Boolean = false |
| [isSingleSelect](is-single-select.md) | [JVM]<br>val [isSingleSelect](is-single-select.md): Boolean = false |
| [label](label.md) | [JVM]<br>val [label](label.md): CharSequence? = null |
| [pickerTitle](picker-title.md) | [JVM]<br>val [pickerTitle](picker-title.md): CharSequence? = null |
| [resetSelectionsData](reset-selections-data.md) | [JVM]<br>val [resetSelectionsData](reset-selections-data.md): [ResetSelectionsData](../-reset-selections-data/index.md) |
| [searchData](search-data.md) | [JVM]<br>val [searchData](search-data.md): [SearchData](../-search-data/index.md) |
| [selectedItems](selected-items.md) | [JVM]<br>val [selectedItems](selected-items.md): MutableSet&lt;Int&gt; |
| [selectedSectionData](selected-section-data.md) | [JVM]<br>val [selectedSectionData](selected-section-data.md): [SelectedSectionData](../-selected-section-data/index.md) |
| [showExpanded](show-expanded.md) | [JVM]<br>val [showExpanded](show-expanded.md): Boolean = false |
| [showProgressIndicator](show-progress-indicator.md) | [JVM]<br>val [showProgressIndicator](show-progress-indicator.md): Boolean = false |
| [showSelectorOnStart](show-selector-on-start.md) | [JVM]<br>val [showSelectorOnStart](show-selector-on-start.md): Boolean = true |
| [validationData](validation-data.md) | [JVM]<br>val [validationData](validation-data.md): [ValidationData](../-validation-data/index.md) |
