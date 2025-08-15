//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.slider.ui](../index.md)/[FioriSliderValue](index.md)

# FioriSliderValue

open class [FioriSliderValue](index.md)(value: Float? = null, var valueRange: ClosedFloatingPointRange&lt;Float&gt; = 0f..100f, var decimalPlaces: Int = 0, var valueRangeDecoration: ClosedRange&lt;String&gt;? = null) : [FioriSliderAbstractValue](../-fiori-slider-abstract-value/index.md), Parcelable

A class holding information about the sliding state for non-range Slider

#### Parameters

JVM

| | |
|---|---|
| value | nullable current slider value. Passed value should be in the range specified with valueRange parameter. The max range value will be used as current slider value if it was null |
| valueRange | range of values that Slider value can take. Passed value will be coerced to this range. Default value was 0f to 100f |
| decimalPlaces | the decimal place of the slider value, default was 0 represent the slider value was integer. |
| valueRangeDecoration | a string range decoration for value range used by slider. It was used for presenting. |

## Constructors

| | |
|---|---|
| [FioriSliderValue](-fiori-slider-value.md) | [JVM]<br>constructor(parcel: Parcel)constructor(value: Float? = null, valueRange: ClosedFloatingPointRange&lt;Float&gt; = 0f..100f, decimalPlaces: Int = 0, valueRangeDecoration: ClosedRange&lt;String&gt;? = null) |

## Types

| Name | Summary |
|---|---|
| [CREATOROBJECT](-c-r-e-a-t-o-r-o-b-j-e-c-t/index.md) | [JVM]<br>object [CREATOROBJECT](-c-r-e-a-t-o-r-o-b-j-e-c-t/index.md) : Parcelable.Creator&lt;[FioriSliderValue](index.md)&gt; |

## Functions

| Name | Summary |
|---|---|
| [describeContents](describe-contents.md) | [JVM]<br>open override fun [describeContents](describe-contents.md)(): Int |
| [equals](equals.md) | [JVM]<br>open operator override fun [equals](equals.md)(other: Any?): Boolean |
| [formatValue](../-fiori-slider-abstract-value/format-value.md) | [JVM]<br>fun [formatValue](../-fiori-slider-abstract-value/format-value.md)(value: Number): String<br>Return a formatted string value according to the decimal places for giving number |
| [hashCode](hash-code.md) | [JVM]<br>open override fun [hashCode](hash-code.md)(): Int |
| [isValidSliderValue](../-fiori-slider-abstract-value/is-valid-slider-value.md) | [JVM]<br>open fun [isValidSliderValue](../-fiori-slider-abstract-value/is-valid-slider-value.md)(strValue: String): Boolean<br>Return a boolean to represent if the given value was invalid slider value or not |
| [outOfRange](out-of-range.md) | [JVM]<br>open override fun [outOfRange](out-of-range.md)(): Boolean<br>Returns a boolean to present out of range error |
| [selectedValueDecoration](selected-value-decoration.md) | [JVM]<br>open override fun [selectedValueDecoration](selected-value-decoration.md)(): String<br>Returns a decorated string for selected slider value. |
| [selectedValueTemplate](../-fiori-slider-abstract-value/selected-value-template.md) | [JVM]<br>open fun [selectedValueTemplate](../-fiori-slider-abstract-value/selected-value-template.md)(): String |
| [syncShadowSliderValue](sync-shadow-slider-value.md) | [JVM]<br>open fun [syncShadowSliderValue](sync-shadow-slider-value.md)()<br>Refresh and sync the mutable state current editable slider value according to the current slider value. It was only available for [FioriEditableSlider](../-fiori-editable-slider.md) |
| [syncSliderValue](sync-slider-value.md) | [JVM]<br>open fun [syncSliderValue](sync-slider-value.md)()<br>Refresh and sync the mutable state current slider value according to the current editable slider value. It was only available for [FioriEditableSlider](../-fiori-editable-slider.md) |
| [toString](to-string.md) | [JVM]<br>open override fun [toString](to-string.md)(): String |
| [valueRangeEndDecoration](../-fiori-slider-abstract-value/value-range-end-decoration.md) | [JVM]<br>open fun [valueRangeEndDecoration](../-fiori-slider-abstract-value/value-range-end-decoration.md)(): String<br>Return a decorated string for range end value |
| [valueRangeStartDecoration](../-fiori-slider-abstract-value/value-range-start-decoration.md) | [JVM]<br>open fun [valueRangeStartDecoration](../-fiori-slider-abstract-value/value-range-start-decoration.md)(): String<br>Return a decorated string for range start value |
| [writeToParcel](write-to-parcel.md) | [JVM]<br>open override fun [writeToParcel](write-to-parcel.md)(parcel: Parcel, flags: Int) |

## Properties

| Name | Summary |
|---|---|
| [decimalPlaces](../-fiori-slider-abstract-value/decimal-places.md) | [JVM]<br>var [decimalPlaces](../-fiori-slider-abstract-value/decimal-places.md): Int |
| [shadowSliderValue](shadow-slider-value.md) | [JVM]<br>var [shadowSliderValue](shadow-slider-value.md): String<br>Mutable state current editable slider value. It was only available for [FioriEditableSlider](../-fiori-editable-slider.md) |
| [sliderValue](slider-value.md) | [JVM]<br>var [sliderValue](slider-value.md): Float<br>Mutable state current slider value. |
| [valueRange](../-fiori-slider-abstract-value/value-range.md) | [JVM]<br>var [valueRange](../-fiori-slider-abstract-value/value-range.md): ClosedFloatingPointRange&lt;Float&gt; |
| [valueRangeDecoration](../-fiori-slider-abstract-value/value-range-decoration.md) | [JVM]<br>var [valueRangeDecoration](../-fiori-slider-abstract-value/value-range-decoration.md): ClosedRange&lt;String&gt;? |
