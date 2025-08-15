//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.sort.model](index.md)/[rememberFioriSortFilterDialogUiState](remember-fiori-sort-filter-dialog-ui-state.md)

# rememberFioriSortFilterDialogUiState

[JVM]\

@Composable

fun [rememberFioriSortFilterDialogUiState](remember-fiori-sort-filter-dialog-ui-state.md)(sortCellUiState: [FioriChipSortUiState](-fiori-chip-sort-ui-state/index.md) = FioriChipSortUiState(
        sortCriteria = mutableListOf(),
        draftSortCriteria = mutableListOf(),
        defaultSortCriteria = listOf()
    ), initialFilteredResultNum: Int = 0, initialTotalResultNum: Int = 0, filterCellUiStateList: List&lt;[FioriFilterCellUiState](-fiori-filter-cell-ui-state/index.md)&gt; = emptyList()): [FioriSortFilterDialogUiState](-fiori-sort-filter-dialog-ui-state/index.md)

Creates a [FioriSortFilterDialogUiState](-fiori-sort-filter-dialog-ui-state/index.md) that is remembered across compositions.

#### Parameters

JVM

| | |
|---|---|
| sortCellUiState | The state holder that manages the Ui state of the Sort Form Cell. |
| initialFilteredResultNum | The initial number of results after applying the filter. |
| initialTotalResultNum | The initial total number of results. |
| filterCellUiStateList | A list of [FioriFilterCellUiState](-fiori-filter-cell-ui-state/index.md) for the Filter Cells. |
