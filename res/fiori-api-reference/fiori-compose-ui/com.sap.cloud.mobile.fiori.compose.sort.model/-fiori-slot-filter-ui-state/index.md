//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.sort.model](../index.md)/[FioriSlotFilterUiState](index.md)

# FioriSlotFilterUiState

class [FioriSlotFilterUiState](index.md)(val id: String, var slotSortFilterDialog: @Composable() -&gt; Unit = {}, var slotSortFilterBar: @Composable() -&gt; Unit = {}, var copyToDraftHandler: () -&gt; Unit? = null, var saveDraftHandler: () -&gt; Unit? = null, var resetDraftHandler: () -&gt; Unit? = null, var isDirtyHandler: () -&gt; Boolean? = null) : [FioriFilterCellUiState](../-fiori-filter-cell-ui-state/index.md)

A state holder class for customization behavior of Filter Bar and Sort Filter Dialog.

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

## Constructors

| | |
|---|---|
| [FioriSlotFilterUiState](-fiori-slot-filter-ui-state.md) | [JVM]<br>constructor(id: String, slotSortFilterDialog: @Composable() -&gt; Unit = {}, slotSortFilterBar: @Composable() -&gt; Unit = {}, copyToDraftHandler: () -&gt; Unit? = null, saveDraftHandler: () -&gt; Unit? = null, resetDraftHandler: () -&gt; Unit? = null, isDirtyHandler: () -&gt; Boolean? = null) |

## Functions

| Name | Summary |
|---|---|
| [copyToDraft](copy-to-draft.md) | [JVM]<br>open override fun [copyToDraft](copy-to-draft.md)()<br>Copy the applied filter criteria to the draft filter criteria. |
| [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859)(): Int |
| [isActive](is-active.md) | [JVM]<br>open override fun [isActive](is-active.md)(): Boolean<br>Returns true when this filter/sort is active. Active means a Switch is enabled, or at least one chip is selected in Chips. |
| [isDirty](is-dirty.md) | [JVM]<br>open override fun [isDirty](is-dirty.md)(): Boolean<br>Returns true if the draft filter criteria has been changed. |
| [onCheckedChange](on-checked-change.md) | [JVM]<br>fun [onCheckedChange](on-checked-change.md)(newValue: Boolean) |
| [resetDraft](reset-draft.md) | [JVM]<br>open override fun [resetDraft](reset-draft.md)()<br>Reset the draft filter criteria to their default values. |
| [saveDraft](save-draft.md) | [JVM]<br>open override fun [saveDraft](save-draft.md)()<br>Save the draft filter criteria to the applied filter criteria. |
| [toFioriFilterCondition](to-fiori-filter-condition.md) | [JVM]<br>open override fun [toFioriFilterCondition](to-fiori-filter-condition.md)(useDraft: Boolean): [FioriFilterCondition](../-fiori-filter-condition/index.md)&lt;*&gt;<br>Converts this state into a [FioriFilterCondition](../-fiori-filter-condition/index.md) instance. |
| [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859)(p0: Parcel, p1: Int) |

## Properties

| Name | Summary |
|---|---|
| [cellType](cell-type.md) | [JVM]<br>open override val [cellType](cell-type.md): [FilterCellType](../-filter-cell-type/index.md)<br>Indicates the Filter Form Cell Type. |
| [copyToDraftHandler](copy-to-draft-handler.md) | [JVM]<br>var [copyToDraftHandler](copy-to-draft-handler.md): () -&gt; Unit? |
| [id](id.md) | [JVM]<br>open override val [id](id.md): String |
| [isDirtyHandler](is-dirty-handler.md) | [JVM]<br>var [isDirtyHandler](is-dirty-handler.md): () -&gt; Boolean? |
| [resetDraftHandler](reset-draft-handler.md) | [JVM]<br>var [resetDraftHandler](reset-draft-handler.md): () -&gt; Unit? |
| [saveDraftHandler](save-draft-handler.md) | [JVM]<br>var [saveDraftHandler](save-draft-handler.md): () -&gt; Unit? |
| [slotSortFilterBar](slot-sort-filter-bar.md) | [JVM]<br>open override var [slotSortFilterBar](slot-sort-filter-bar.md): @Composable() -&gt; Unit |
| [slotSortFilterDialog](slot-sort-filter-dialog.md) | [JVM]<br>open override var [slotSortFilterDialog](slot-sort-filter-dialog.md): @Composable() -&gt; Unit |
