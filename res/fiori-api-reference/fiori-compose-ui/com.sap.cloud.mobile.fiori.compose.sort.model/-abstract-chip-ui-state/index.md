//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.sort.model](../index.md)/[AbstractChipUiState](index.md)

# AbstractChipUiState

abstract class [AbstractChipUiState](index.md)(criteria: MutableList&lt;[ChipData](../../com.sap.cloud.mobile.fiori.compose.chip.model/-chip-data/index.md)&gt;, draftCriteria: MutableList&lt;[ChipData](../../com.sap.cloud.mobile.fiori.compose.chip.model/-chip-data/index.md)&gt;, defaultCriteria: List&lt;[ChipData](../../com.sap.cloud.mobile.fiori.compose.chip.model/-chip-data/index.md)&gt;) : [FioriFilterCellUiState](../-fiori-filter-cell-ui-state/index.md)

Abstract class for Chip Cell UI State.

#### Parameters

JVM

| | |
|---|---|
| criteria | The filter criteria to be applied. |
| draftCriteria | The draft filter criteria that are modified but have not been applied yet. |
| defaultCriteria | The default filter criteria when the sort and filter is reset. |

#### Inheritors

| |
|---|
| [FioriChipFilterUiState](../-fiori-chip-filter-ui-state/index.md) |
| [FioriChipSortUiState](../-fiori-chip-sort-ui-state/index.md) |

## Constructors

| | |
|---|---|
| [AbstractChipUiState](-abstract-chip-ui-state.md) | [JVM]<br>constructor(criteria: MutableList&lt;[ChipData](../../com.sap.cloud.mobile.fiori.compose.chip.model/-chip-data/index.md)&gt;, draftCriteria: MutableList&lt;[ChipData](../../com.sap.cloud.mobile.fiori.compose.chip.model/-chip-data/index.md)&gt;, defaultCriteria: List&lt;[ChipData](../../com.sap.cloud.mobile.fiori.compose.chip.model/-chip-data/index.md)&gt;) |

## Functions

| Name | Summary |
|---|---|
| [copyToDraft](copy-to-draft.md) | [JVM]<br>open override fun [copyToDraft](copy-to-draft.md)()<br>Copy the applied filter criteria to the draft filter criteria. |
| [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859)(): Int |
| [getSelectedChips](get-selected-chips.md) | [JVM]<br>fun [getSelectedChips](get-selected-chips.md)(): List&lt;[ChipData](../../com.sap.cloud.mobile.fiori.compose.chip.model/-chip-data/index.md)&gt; |
| [isActive](is-active.md) | [JVM]<br>open override fun [isActive](is-active.md)(): Boolean<br>Returns true when this filter/sort is active. Active means a Switch is enabled, or at least one chip is selected in Chips. |
| [isDirty](is-dirty.md) | [JVM]<br>open override fun [isDirty](is-dirty.md)(): Boolean<br>Returns true if the draft filter criteria has been changed. |
| [resetDraft](reset-draft.md) | [JVM]<br>open override fun [resetDraft](reset-draft.md)()<br>Reset the draft filter criteria to their default values. |
| [restoreDraftToInitial](restore-draft-to-initial.md) | [JVM]<br>fun [restoreDraftToInitial](restore-draft-to-initial.md)() |
| [saveDraft](save-draft.md) | [JVM]<br>open override fun [saveDraft](save-draft.md)()<br>Save the draft filter criteria to the applied filter criteria. |
| [toFioriFilterCondition](to-fiori-filter-condition.md) | [JVM]<br>open override fun [toFioriFilterCondition](to-fiori-filter-condition.md)(useDraft: Boolean): [FioriFilterCondition](../-fiori-filter-condition/index.md)&lt;String&gt;<br>Converts this state into a [FioriFilterCondition](../-fiori-filter-condition/index.md) instance. |
| [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859)(p0: Parcel, p1: Int) |

## Properties

| Name | Summary |
|---|---|
| [cellType](cell-type.md) | [JVM]<br>open override val [cellType](cell-type.md): [FilterCellType](../-filter-cell-type/index.md)<br>Indicates the Filter Form Cell Type. |
| [id](../-fiori-filter-cell-ui-state/id.md) | [JVM]<br>abstract val [id](../-fiori-filter-cell-ui-state/id.md): String<br>A unique ID that identifies the filter criterion. |
| [slotSortFilterBar](slot-sort-filter-bar.md) | [JVM]<br>open override var [slotSortFilterBar](slot-sort-filter-bar.md): @Composable() -&gt; Unit |
| [slotSortFilterDialog](slot-sort-filter-dialog.md) | [JVM]<br>open override var [slotSortFilterDialog](slot-sort-filter-dialog.md): @Composable() -&gt; Unit |
