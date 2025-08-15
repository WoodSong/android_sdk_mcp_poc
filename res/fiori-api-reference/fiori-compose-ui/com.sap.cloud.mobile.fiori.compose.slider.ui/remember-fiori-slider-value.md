//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.slider.ui](index.md)/[rememberFioriSliderValue](remember-fiori-slider-value.md)

# rememberFioriSliderValue

[JVM]\

@Composable

fun [rememberFioriSliderValue](remember-fiori-slider-value.md)(value: Float? = null, valueRange: ClosedFloatingPointRange&lt;Float&gt; = 0f..100f, decimalPlaces: Int = 0, valueRangeDecoration: ClosedRange&lt;String&gt;? = null): [FioriSliderValue](-fiori-slider-value/index.md)

Returns a remember save-able [FioriSliderValue](-fiori-slider-value/index.md) as state holder

#### Parameters

JVM

| | |
|---|---|
| value | nullable current slider value. Passed value should be in the range specified with valueRange parameter. The max range value will be used as current slider value if it was null |
| valueRange | range of values that Slider value can take. Passed value will be coerced to this range. Default value was 0f to 100f |
| decimalPlaces | the decimal place of the slider value, default was 0 represent the slider value was integer. |
| valueRangeDecoration | a string range decoration for value range used by slider. It was used for presenting. |
