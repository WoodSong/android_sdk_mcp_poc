//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.sort.model](../index.md)/[FioriChipSortUiState](index.md)

# FioriChipSortUiState

class [FioriChipSortUiState](index.md)(val sortCriteria: MutableList&lt;[ChipData](../../com.sap.cloud.mobile.fiori.compose.chip.model/-chip-data/index.md)&gt;, val draftSortCriteria: MutableList&lt;[ChipData](../../com.sap.cloud.mobile.fiori.compose.chip.model/-chip-data/index.md)&gt;, var config: [FioriChipSortConfig](../-fiori-chip-sort-config/index.md) = FioriChipSortConfig.Builder().build(), val defaultSortCriteria: List&lt;[ChipData](../../com.sap.cloud.mobile.fiori.compose.chip.model/-chip-data/index.md)&gt; = sortCriteria.toList()) : [AbstractChipUiState](../-abstract-chip-ui-state/index.md)

A state holder class for Chip Sort Cell. It will be used by [FioriSortFilterDialogUiState](../-fiori-sort-filter-dialog-ui-state/index.md). In most cases, this will be remembered by calling [rememberFioriChipSortUiState](../remember-fiori-chip-sort-ui-state.md).

#### Parameters

JVM

| | |
|---|---|
| sortCriteria | The sort criteria to be applied. |
| draftSortCriteria | The draft sort criteria that are modified but have not been applied yet. |
| config | The UI configuration of the Chip Form Cell. |
| defaultSortCriteria | The default sort criteria when the sort is reset. |

## Constructors

| | |
|---|---|
| [FioriChipSortUiState](-fiori-chip-sort-ui-state.md) | [JVM]<br>constructor(sortCriteria: MutableList&lt;[ChipData](../../com.sap.cloud.mobile.fiori.compose.chip.model/-chip-data/index.md)&gt;, draftSortCriteria: MutableList&lt;[ChipData](../../com.sap.cloud.mobile.fiori.compose.chip.model/-chip-data/index.md)&gt;, config: [FioriChipSortConfig](../-fiori-chip-sort-config/index.md) = FioriChipSortConfig.Builder().build(), defaultSortCriteria: List&lt;[ChipData](../../com.sap.cloud.mobile.fiori.compose.chip.model/-chip-data/index.md)&gt; = sortCriteria.toList()) |

## Functions

| Name | Summary |
|---|---|
| [copyToDraft](../-abstract-chip-ui-state/copy-to-draft.md) | [JVM]<br>open override fun [copyToDraft](../-abstract-chip-ui-state/copy-to-draft.md)()<br>Copy the applied filter criteria to the draft filter criteria. |
| [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859)(): Int |
| [getSelectedChips](../-abstract-chip-ui-state/get-selected-chips.md) | [JVM]<br>fun [getSelectedChips](../-abstract-chip-ui-state/get-selected-chips.md)(): List&lt;[ChipData](../../com.sap.cloud.mobile.fiori.compose.chip.model/-chip-data/index.md)&gt; |
| [isActive](../-abstract-chip-ui-state/is-active.md) | [JVM]<br>open override fun [isActive](../-abstract-chip-ui-state/is-active.md)(): Boolean<br>Returns true when this filter/sort is active. Active means a Switch is enabled, or at least one chip is selected in Chips. |
| [isDirty](../-abstract-chip-ui-state/is-dirty.md) | [JVM]<br>open override fun [isDirty](../-abstract-chip-ui-state/is-dirty.md)(): Boolean<br>Returns true if the draft filter criteria has been changed. |
| [resetDraft](../-abstract-chip-ui-state/reset-draft.md) | [JVM]<br>open override fun [resetDraft](../-abstract-chip-ui-state/reset-draft.md)()<br>Reset the draft filter criteria to their default values. |
| [restoreDraftToInitial](../-abstract-chip-ui-state/restore-draft-to-initial.md) | [JVM]<br>fun [restoreDraftToInitial](../-abstract-chip-ui-state/restore-draft-to-initial.md)() |
| [saveDraft](../-abstract-chip-ui-state/save-draft.md) | [JVM]<br>open override fun [saveDraft](../-abstract-chip-ui-state/save-draft.md)()<br>Save the draft filter criteria to the applied filter criteria. |
| [toFioriFilterCondition](../-abstract-chip-ui-state/to-fiori-filter-condition.md) | [JVM]<br>open override fun [toFioriFilterCondition](../-abstract-chip-ui-state/to-fiori-filter-condition.md)(useDraft: Boolean): [FioriFilterCondition](../-fiori-filter-condition/index.md)&lt;String&gt;<br>Converts this state into a [FioriFilterCondition](../-fiori-filter-condition/index.md) instance. |
| [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859)(p0: Parcel, p1: Int) |

## Properties

| Name | Summary |
|---|---|
| [cellType](../-abstract-chip-ui-state/cell-type.md) | [JVM]<br>open override val [cellType](../-abstract-chip-ui-state/cell-type.md): [FilterCellType](../-filter-cell-type/index.md)<br>Indicates the Filter Form Cell Type. |
| [config](config.md) | [JVM]<br>var [config](config.md): [FioriChipSortConfig](../-fiori-chip-sort-config/index.md) |
| [defaultSortCriteria](default-sort-criteria.md) | [JVM]<br>val [defaultSortCriteria](default-sort-criteria.md): List&lt;[ChipData](../../com.sap.cloud.mobile.fiori.compose.chip.model/-chip-data/index.md)&gt; |
| [draftSortCriteria](draft-sort-criteria.md) | [JVM]<br>val [draftSortCriteria](draft-sort-criteria.md): MutableList&lt;[ChipData](../../com.sap.cloud.mobile.fiori.compose.chip.model/-chip-data/index.md)&gt; |
| [id](id.md) | [JVM]<br>open override val [id](id.md): String<br>A unique ID that identifies the filter criterion. |
| [slotSortFilterBar](slot-sort-filter-bar.md) | [JVM]<br>open override var [slotSortFilterBar](slot-sort-filter-bar.md): @Composable() -&gt; Unit |
| [slotSortFilterDialog](slot-sort-filter-dialog.md) | [JVM]<br>open override var [slotSortFilterDialog](slot-sort-filter-dialog.md): @Composable() -&gt; Unit |
| [sortCriteria](sort-criteria.md) | [JVM]<br>val [sortCriteria](sort-criteria.md): MutableList&lt;[ChipData](../../com.sap.cloud.mobile.fiori.compose.chip.model/-chip-data/index.md)&gt; |
