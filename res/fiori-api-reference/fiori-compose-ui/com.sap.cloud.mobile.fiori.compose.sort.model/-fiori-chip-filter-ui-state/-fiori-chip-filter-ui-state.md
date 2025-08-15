//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.sort.model](../index.md)/[FioriChipFilterUiState](index.md)/[FioriChipFilterUiState](-fiori-chip-filter-ui-state.md)

# FioriChipFilterUiState

[JVM]\
constructor(id: String, filterCriteria: MutableList&lt;[ChipData](../../com.sap.cloud.mobile.fiori.compose.chip.model/-chip-data/index.md)&gt;, draftFilterCriteria: MutableList&lt;[ChipData](../../com.sap.cloud.mobile.fiori.compose.chip.model/-chip-data/index.md)&gt;, config: [FioriChipFilterConfig](../-fiori-chip-filter-config/index.md) = FioriChipFilterConfig.Builder().build(), defaultFilterCriteria: List&lt;[ChipData](../../com.sap.cloud.mobile.fiori.compose.chip.model/-chip-data/index.md)&gt; = filterCriteria.toList())

#### Parameters

JVM

| | |
|---|---|
| id | A unique ID that identifies the filter criterion. |
| filterCriteria | The filter criteria to be applied. |
| draftFilterCriteria | The draft filter criteria that are modified but have not been applied yet. |
| config | The UI configuration of the Chip Form Cell. |
| defaultFilterCriteria | The default filter criteria when the filter is reset. |
