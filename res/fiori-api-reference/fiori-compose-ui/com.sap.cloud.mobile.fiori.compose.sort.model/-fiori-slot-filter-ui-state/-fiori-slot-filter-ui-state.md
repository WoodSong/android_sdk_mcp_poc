//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.sort.model](../index.md)/[FioriSlotFilterUiState](index.md)/[FioriSlotFilterUiState](-fiori-slot-filter-ui-state.md)

# FioriSlotFilterUiState

[JVM]\
constructor(id: String, slotSortFilterDialog: @Composable() -&gt; Unit = {}, slotSortFilterBar: @Composable() -&gt; Unit = {}, copyToDraftHandler: () -&gt; Unit? = null, saveDraftHandler: () -&gt; Unit? = null, resetDraftHandler: () -&gt; Unit? = null, isDirtyHandler: () -&gt; Boolean? = null)

#### Parameters

JVM

| | |
|---|---|
| id | A unique ID that identifies the filter criterion. |
| slotSortFilterDialog | The slot function to be executed in Filter Bar . |
| slotSortFilterBar | The UI configuration of Switch Form Cell. |
| copyToDraftHandler | This function is used for Discard function in Sort Filter Dialog |
| resetDraftHandler | This function is used for reset function in Sort Filter Dialog |
| isDirtyHandler | This function is used for check is need to alert confirm dialog in Sort Filter Dialog |
