//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.sort.model](../index.md)/[FioriListPickerFilterUiState](index.md)

# FioriListPickerFilterUiState

class [FioriListPickerFilterUiState](index.md)(val id: String, val filterCriteria: MutableList&lt;Int&gt;, val draftFilterCriteria: MutableList&lt;Int&gt;, val initialDisplayValue: String, var config: [FioriListPickerFilterConfig](../-fiori-list-picker-filter-config/index.md) = FioriListPickerFilterConfig.Builder().build()) : [FioriFilterCellUiState](../-fiori-filter-cell-ui-state/index.md)

A state holder class for the ListPicker Filter Cell. It will be used by [FioriSortFilterDialogUiState](../-fiori-sort-filter-dialog-ui-state/index.md). In most cases, this will be remembered by calling [rememberFioriListPickerFilterUiState](../remember-fiori-list-picker-filter-ui-state.md).

#### Parameters

JVM

| | |
|---|---|
| id | A unique ID that identifies the filter criterion. |
| filterCriteria | The filter criteria to be applied. |
| draftFilterCriteria | The draft filter criteria that have been modified but not yet applied. |
| initialDisplayValue | The initial display value on the List Picker. |
| config | The UI configuration of the ListPicker Form Cell. |

## Constructors

| | |
|---|---|
| [FioriListPickerFilterUiState](-fiori-list-picker-filter-ui-state.md) | [JVM]<br>constructor(id: String, filterCriteria: MutableList&lt;Int&gt;, draftFilterCriteria: MutableList&lt;Int&gt;, initialDisplayValue: String, config: [FioriListPickerFilterConfig](../-fiori-list-picker-filter-config/index.md) = FioriListPickerFilterConfig.Builder().build()) |

## Functions

| Name | Summary |
|---|---|
| [copyToDraft](copy-to-draft.md) | [JVM]<br>open override fun [copyToDraft](copy-to-draft.md)()<br>Copy the applied filter criteria to the draft filter criteria. |
| [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859)(): Int |
| [isActive](is-active.md) | [JVM]<br>open override fun [isActive](is-active.md)(): Boolean<br>Returns true when this filter/sort is active. Active means a Switch is enabled, or at least one chip is selected in Chips. |
| [isDirty](is-dirty.md) | [JVM]<br>open override fun [isDirty](is-dirty.md)(): Boolean<br>Returns true if the draft filter criteria has been changed. |
| [onSelectionUpdated](on-selection-updated.md) | [JVM]<br>fun [onSelectionUpdated](on-selection-updated.md)(selectedItems: Set&lt;Int&gt;)<br>Handler for onSelectionUpdated event |
| [resetDraft](reset-draft.md) | [JVM]<br>open override fun [resetDraft](reset-draft.md)()<br>Reset the draft filter criteria to their default values. |
| [saveDraft](save-draft.md) | [JVM]<br>open override fun [saveDraft](save-draft.md)()<br>Save the draft filter criteria to the applied filter criteria. |
| [toFioriFilterCondition](to-fiori-filter-condition.md) | [JVM]<br>open override fun [toFioriFilterCondition](to-fiori-filter-condition.md)(useDraft: Boolean): [FioriFilterCondition](../-fiori-filter-condition/index.md)&lt;Int&gt;<br>Converts this state into a [FioriFilterCondition](../-fiori-filter-condition/index.md) instance. The [FioriFilterCondition.values](../-fiori-filter-condition/values.md) are the list of indexes for the selected list items. |
| [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859)(p0: Parcel, p1: Int) |

## Properties

| Name | Summary |
|---|---|
| [cellType](cell-type.md) | [JVM]<br>open override val [cellType](cell-type.md): [FilterCellType](../-filter-cell-type/index.md)<br>Indicates the Filter Form Cell Type. |
| [config](config.md) | [JVM]<br>var [config](config.md): [FioriListPickerFilterConfig](../-fiori-list-picker-filter-config/index.md) |
| [displayValue](display-value.md) | [JVM]<br>var [displayValue](display-value.md): String<br>The display value on the List Picker |
| [draftFilterCriteria](draft-filter-criteria.md) | [JVM]<br>val [draftFilterCriteria](draft-filter-criteria.md): MutableList&lt;Int&gt; |
| [filterCriteria](filter-criteria.md) | [JVM]<br>val [filterCriteria](filter-criteria.md): MutableList&lt;Int&gt; |
| [id](id.md) | [JVM]<br>open override val [id](id.md): String |
| [initialDisplayValue](initial-display-value.md) | [JVM]<br>val [initialDisplayValue](initial-display-value.md): String |
| [slotSortFilterBar](slot-sort-filter-bar.md) | [JVM]<br>open override var [slotSortFilterBar](slot-sort-filter-bar.md): @Composable() -&gt; Unit |
| [slotSortFilterDialog](slot-sort-filter-dialog.md) | [JVM]<br>open override var [slotSortFilterDialog](slot-sort-filter-dialog.md): @Composable() -&gt; Unit |
