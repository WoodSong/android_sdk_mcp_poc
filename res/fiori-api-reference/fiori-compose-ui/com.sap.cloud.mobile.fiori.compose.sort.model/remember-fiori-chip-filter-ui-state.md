//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.sort.model](index.md)/[rememberFioriChipFilterUiState](remember-fiori-chip-filter-ui-state.md)

# rememberFioriChipFilterUiState

[JVM]\

@Composable

fun [rememberFioriChipFilterUiState](remember-fiori-chip-filter-ui-state.md)(id: String, initialFilterCriteria: List&lt;[ChipData](../com.sap.cloud.mobile.fiori.compose.chip.model/-chip-data/index.md)&gt;, config: [FioriChipFilterConfig](-fiori-chip-filter-config/index.md) = FioriChipFilterConfig.Builder().build(), defaultFilterCriteria: List&lt;[ChipData](../com.sap.cloud.mobile.fiori.compose.chip.model/-chip-data/index.md)&gt; = initialFilterCriteria): [FioriChipFilterUiState](-fiori-chip-filter-ui-state/index.md)

Creates a [FioriChipFilterUiState](-fiori-chip-filter-ui-state/index.md) that is remembered across compositions.

#### Parameters

JVM

| | |
|---|---|
| id | A unique ID that identifies the filter criterion. |
| initialFilterCriteria | Initial filter criteria for the Chip Filter Cell. |
| config | The UI configuration of the Chip Form Cell. |
