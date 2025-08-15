//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.sort.model](index.md)/[rememberFioriSwitchFilterUiState](remember-fiori-switch-filter-ui-state.md)

# rememberFioriSwitchFilterUiState

[JVM]\

@Composable

fun [rememberFioriSwitchFilterUiState](remember-fiori-switch-filter-ui-state.md)(id: String, initialFilterCriteria: Boolean, defaultValue: Boolean, config: [FioriSwitchFilterConfig](-fiori-switch-filter-config/index.md) = FioriSwitchFilterConfig.Builder()
        .build()): [FioriSwitchFilterUiState](-fiori-switch-filter-ui-state/index.md)

Creates a [FioriSliderFilterUiState](-fiori-slider-filter-ui-state/index.md) that is remembered across compositions.

#### Parameters

JVM

| | |
|---|---|
| id | A unique ID that identifies the filter criterion. |
| initialFilterCriteria | Initial filter criteria for the Slider Filter Cell |
| defaultValue | The default value of the Slider |
| config | The UI configuration of Switch Form Cell. |
