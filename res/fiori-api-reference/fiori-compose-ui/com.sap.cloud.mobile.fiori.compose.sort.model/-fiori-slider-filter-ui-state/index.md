//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.sort.model](../index.md)/[FioriSliderFilterUiState](index.md)

# FioriSliderFilterUiState

class [FioriSliderFilterUiState](index.md)(val id: String, var fioriSliderValue: [FioriSliderValue](../../com.sap.cloud.mobile.fiori.compose.slider.ui/-fiori-slider-value/index.md), val initialFilterCriteria: Float, val defaultValue: Float, var config: [FioriSliderFilterConfig](../-fiori-slider-filter-config/index.md) = FioriSliderFilterConfig.Builder()
        .build()) : [FioriFilterCellUiState](../-fiori-filter-cell-ui-state/index.md)

A state holder class for Slider Filter Cell. It will be used by [FioriSortFilterDialogUiState](../-fiori-sort-filter-dialog-ui-state/index.md). In most cases, this will be remembered by calling [rememberFioriSliderFilterUiState](../remember-fiori-slider-filter-ui-state.md).

#### Parameters

JVM

| | |
|---|---|
| id | A unique ID that identifies the filter criterion. |
| fioriSliderValue | The data for creating the Slider. |
| initialFilterCriteria | The initial filter criteria to be applied. |
| defaultValue | The default value of the Slider. |
| config | The UI configuration of Slider Form Cell. |

## Constructors

| | |
|---|---|
| [FioriSliderFilterUiState](-fiori-slider-filter-ui-state.md) | [JVM]<br>constructor(id: String, fioriSliderValue: [FioriSliderValue](../../com.sap.cloud.mobile.fiori.compose.slider.ui/-fiori-slider-value/index.md), initialFilterCriteria: Float, defaultValue: Float, config: [FioriSliderFilterConfig](../-fiori-slider-filter-config/index.md) = FioriSliderFilterConfig.Builder()         .build()) |

## Functions

| Name | Summary |
|---|---|
| [copyToDraft](copy-to-draft.md) | [JVM]<br>open override fun [copyToDraft](copy-to-draft.md)()<br>Copy the applied filter criteria to the draft filter criteria. |
| [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859)(): Int |
| [isActive](is-active.md) | [JVM]<br>open override fun [isActive](is-active.md)(): Boolean<br>Returns true when this filter/sort is active. Active means a Switch is enabled, or at least one chip is selected in Chips. |
| [isDirty](is-dirty.md) | [JVM]<br>open override fun [isDirty](is-dirty.md)(): Boolean<br>Returns true if the draft filter criteria has been changed. |
| [onValueChange](on-value-change.md) | [JVM]<br>fun [onValueChange](on-value-change.md)(newValue: Float)<br>Handler for onValueChange event |
| [resetDraft](reset-draft.md) | [JVM]<br>open override fun [resetDraft](reset-draft.md)()<br>Reset the draft filter criteria to their default values. |
| [saveDraft](save-draft.md) | [JVM]<br>open override fun [saveDraft](save-draft.md)()<br>Save the draft filter criteria to the applied filter criteria. |
| [toFioriFilterCondition](to-fiori-filter-condition.md) | [JVM]<br>open override fun [toFioriFilterCondition](to-fiori-filter-condition.md)(useDraft: Boolean): [FioriFilterCondition](../-fiori-filter-condition/index.md)&lt;Float&gt;<br>Converts this state into a [FioriFilterCondition](../-fiori-filter-condition/index.md) instance. |
| [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859)(p0: Parcel, p1: Int) |

## Properties

| Name | Summary |
|---|---|
| [cellType](cell-type.md) | [JVM]<br>open override val [cellType](cell-type.md): [FilterCellType](../-filter-cell-type/index.md)<br>Indicates the Filter Form Cell Type. |
| [config](config.md) | [JVM]<br>var [config](config.md): [FioriSliderFilterConfig](../-fiori-slider-filter-config/index.md) |
| [defaultValue](default-value.md) | [JVM]<br>val [defaultValue](default-value.md): Float |
| [draftFilterCriteria](draft-filter-criteria.md) | [JVM]<br>var [draftFilterCriteria](draft-filter-criteria.md): Float<br>The draft filter criteria that are modified but have not been applied yet. |
| [filterCriteria](filter-criteria.md) | [JVM]<br>var [filterCriteria](filter-criteria.md): Float<br>The filter criteria to be applied |
| [fioriSliderValue](fiori-slider-value.md) | [JVM]<br>var [fioriSliderValue](fiori-slider-value.md): [FioriSliderValue](../../com.sap.cloud.mobile.fiori.compose.slider.ui/-fiori-slider-value/index.md) |
| [id](id.md) | [JVM]<br>open override val [id](id.md): String |
| [initialFilterCriteria](initial-filter-criteria.md) | [JVM]<br>val [initialFilterCriteria](initial-filter-criteria.md): Float |
| [slotSortFilterBar](slot-sort-filter-bar.md) | [JVM]<br>open override var [slotSortFilterBar](slot-sort-filter-bar.md): @Composable() -&gt; Unit |
| [slotSortFilterDialog](slot-sort-filter-dialog.md) | [JVM]<br>open override var [slotSortFilterDialog](slot-sort-filter-dialog.md): @Composable() -&gt; Unit |
