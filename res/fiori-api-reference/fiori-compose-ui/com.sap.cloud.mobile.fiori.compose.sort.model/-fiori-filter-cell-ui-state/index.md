//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.sort.model](../index.md)/[FioriFilterCellUiState](index.md)

# FioriFilterCellUiState

interface [FioriFilterCellUiState](index.md) : Parcelable

A Filter Cell UI State that will be used by [FioriSortFilterDialogUiState](../-fiori-sort-filter-dialog-ui-state/index.md).

#### Inheritors

| |
|---|
| [AbstractChipUiState](../-abstract-chip-ui-state/index.md) |
| [FioriListPickerFilterUiState](../-fiori-list-picker-filter-ui-state/index.md) |
| [FioriSliderFilterUiState](../-fiori-slider-filter-ui-state/index.md) |
| [FioriSlotFilterUiState](../-fiori-slot-filter-ui-state/index.md) |
| [FioriSwitchFilterUiState](../-fiori-switch-filter-ui-state/index.md) |

## Functions

| Name | Summary |
|---|---|
| [copyToDraft](copy-to-draft.md) | [JVM]<br>abstract fun [copyToDraft](copy-to-draft.md)()<br>Copy the applied filter criteria to the draft filter criteria. |
| [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859)(): Int |
| [isActive](is-active.md) | [JVM]<br>abstract fun [isActive](is-active.md)(): Boolean<br>Returns true when this filter/sort is active. Active means a Switch is enabled, or at least one chip is selected in Chips. |
| [isDirty](is-dirty.md) | [JVM]<br>abstract fun [isDirty](is-dirty.md)(): Boolean<br>Returns true if the draft filter criteria has been changed. |
| [resetDraft](reset-draft.md) | [JVM]<br>abstract fun [resetDraft](reset-draft.md)()<br>Reset the draft filter criteria to their default values. |
| [saveDraft](save-draft.md) | [JVM]<br>abstract fun [saveDraft](save-draft.md)()<br>Save the draft filter criteria to the applied filter criteria. |
| [toFioriFilterCondition](to-fiori-filter-condition.md) | [JVM]<br>abstract fun [toFioriFilterCondition](to-fiori-filter-condition.md)(useDraft: Boolean = false): [FioriFilterCondition](../-fiori-filter-condition/index.md)&lt;*&gt;<br>Converts this state into a [FioriFilterCondition](../-fiori-filter-condition/index.md) instance. |
| [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859)(p0: Parcel, p1: Int) |

## Properties

| Name | Summary |
|---|---|
| [cellType](cell-type.md) | [JVM]<br>abstract val [cellType](cell-type.md): [FilterCellType](../-filter-cell-type/index.md)<br>Indicates the Filter Form Cell Type. |
| [id](id.md) | [JVM]<br>abstract val [id](id.md): String<br>A unique ID that identifies the filter criterion. |
| [slotSortFilterBar](slot-sort-filter-bar.md) | [JVM]<br>abstract var [slotSortFilterBar](slot-sort-filter-bar.md): @Composable() -&gt; Unit |
| [slotSortFilterDialog](slot-sort-filter-dialog.md) | [JVM]<br>abstract var [slotSortFilterDialog](slot-sort-filter-dialog.md): @Composable() -&gt; Unit |
