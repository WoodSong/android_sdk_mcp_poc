//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.sort.model](../index.md)/[FioriSortFilterDialogUiState](index.md)

# FioriSortFilterDialogUiState

[JVM]\
class [FioriSortFilterDialogUiState](index.md) : Parcelable

A state holder that manages the UI state of the Fiori Sort and Filter Dialog.

Typically, this is remembered by invoking the [rememberFioriSortFilterDialogUiState](../remember-fiori-sort-filter-dialog-ui-state.md) function.

## Functions

| Name | Summary |
|---|---|
| [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859)(): Int |
| [toSortFilterCriteria](to-sort-filter-criteria.md) | [JVM]<br>fun [toSortFilterCriteria](to-sort-filter-criteria.md)(useDraft: Boolean = false): [FioriSortFilterCriteria](../-fiori-sort-filter-criteria/index.md)<br>Converts the UI states to a [FioriSortFilterCriteria](../-fiori-sort-filter-criteria/index.md) model object. |
| [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859)(p0: Parcel, p1: Int) |

## Properties

| Name | Summary |
|---|---|
| [appliedFilteredResultNum](applied-filtered-result-num.md) | [JVM]<br>var [appliedFilteredResultNum](applied-filtered-result-num.md): Int<br>The filtered number of results after applying the sort and filter criteria. In most cases you don't need to change this property, since it is updated automatically when the sort and filter dialog is closed. However, if you change the sort and filter criteria outside the dialog, such as via the [FioriFilterFeedbackBar](../../com.sap.cloud.mobile.fiori.compose.sort.ui/-fiori-filter-feedback-bar.md), then you will need to update this property manually. |
| [filterCellUiStateList](filter-cell-ui-state-list.md) | [JVM]<br>val [filterCellUiStateList](filter-cell-ui-state-list.md): List&lt;[FioriFilterCellUiState](../-fiori-filter-cell-ui-state/index.md)&gt; |
| [filteredResultNum](filtered-result-num.md) | [JVM]<br>var [filteredResultNum](filtered-result-num.md): Int<br>The filtered number of results after changing the draft sort and filter criteria. |
| [initialFilteredResultNum](initial-filtered-result-num.md) | [JVM]<br>val [initialFilteredResultNum](initial-filtered-result-num.md): Int |
| [initialTotalResultNum](initial-total-result-num.md) | [JVM]<br>val [initialTotalResultNum](initial-total-result-num.md): Int |
| [sortCellUiState](sort-cell-ui-state.md) | [JVM]<br>val [sortCellUiState](sort-cell-ui-state.md): [FioriChipSortUiState](../-fiori-chip-sort-ui-state/index.md) |
| [totalResultNum](total-result-num.md) | [JVM]<br>var [totalResultNum](total-result-num.md): Int<br>The total number of results. |
