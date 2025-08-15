//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.sort.model](index.md)/[rememberFioriSliderFilterUiState](remember-fiori-slider-filter-ui-state.md)

# rememberFioriSliderFilterUiState

[JVM]\

@Composable

fun [rememberFioriSliderFilterUiState](remember-fiori-slider-filter-ui-state.md)(id: String, initialFilterCriteria: Float, defaultValue: Float, fioriSliderValue: [FioriSliderValue](../com.sap.cloud.mobile.fiori.compose.slider.ui/-fiori-slider-value/index.md) = FioriSliderValue(), config: [FioriSliderFilterConfig](-fiori-slider-filter-config/index.md) = FioriSliderFilterConfig.Builder()
        .build()): [FioriSliderFilterUiState](-fiori-slider-filter-ui-state/index.md)

Creates and remembers a [FioriSliderFilterUiState](-fiori-slider-filter-ui-state/index.md) across compositions.

#### Parameters

JVM

| | |
|---|---|
| id | A unique ID that identifies the filter criterion. |
| initialFilterCriteria | The initial filter criteria for the Slider Filter Cell. |
| defaultValue | The default value for the Slider. |
| fioriSliderValue | The class object that manages the value state of the Slider. By default, an instance of [FioriSliderValue](../com.sap.cloud.mobile.fiori.compose.slider.ui/-fiori-slider-value/index.md) is used. You can pass in an instance of a custom subclass of [FioriSliderValue](../com.sap.cloud.mobile.fiori.compose.slider.ui/-fiori-slider-value/index.md) to customize how the value is displayed. |
| config | The UI configuration of Slider Form Cell. |
