//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.slider.ui](../index.md)/[FioriSliderAbstractValue](index.md)

# FioriSliderAbstractValue

abstract class [FioriSliderAbstractValue](index.md)(var decimalPlaces: Int = 0, var valueRange: ClosedFloatingPointRange&lt;Float&gt; = 0f..100f, var valueRangeDecoration: ClosedRange&lt;String&gt;? = null)

A abstract class holding information about the sliding state

#### Parameters

JVM

| | |
|---|---|
| decimalPlaces | the decimal place of the slider value, default was 0 represent the slider value was integer. |
| valueRange | range of values that Slider value can take. Passed value will be coerced to this range. Default value was 0f to 100f |
| valueRangeDecoration | a string range decoration for value range used by slider. It was used for presenting. |

#### Inheritors

| |
|---|
| [FioriSliderValue](../-fiori-slider-value/index.md) |

## Constructors

| | |
|---|---|
| [FioriSliderAbstractValue](-fiori-slider-abstract-value.md) | [JVM]<br>constructor(decimalPlaces: Int = 0, valueRange: ClosedFloatingPointRange&lt;Float&gt; = 0f..100f, valueRangeDecoration: ClosedRange&lt;String&gt;? = null) |

## Functions

| Name | Summary |
|---|---|
| [equals](equals.md) | [JVM]<br>open operator override fun [equals](equals.md)(other: Any?): Boolean |
| [formatValue](format-value.md) | [JVM]<br>fun [formatValue](format-value.md)(value: Number): String<br>Return a formatted string value according to the decimal places for giving number |
| [hashCode](hash-code.md) | [JVM]<br>open override fun [hashCode](hash-code.md)(): Int |
| [isValidSliderValue](is-valid-slider-value.md) | [JVM]<br>open fun [isValidSliderValue](is-valid-slider-value.md)(strValue: String): Boolean<br>Return a boolean to represent if the given value was invalid slider value or not |
| [outOfRange](out-of-range.md) | [JVM]<br>abstract fun [outOfRange](out-of-range.md)(): Boolean<br>Returns a boolean to present out of range error |
| [selectedValueDecoration](selected-value-decoration.md) | [JVM]<br>abstract fun [selectedValueDecoration](selected-value-decoration.md)(): String<br>Returns a decorated string for selected slider value. |
| [selectedValueTemplate](selected-value-template.md) | [JVM]<br>open fun [selectedValueTemplate](selected-value-template.md)(): String |
| [toString](to-string.md) | [JVM]<br>open override fun [toString](to-string.md)(): String |
| [valueRangeEndDecoration](value-range-end-decoration.md) | [JVM]<br>open fun [valueRangeEndDecoration](value-range-end-decoration.md)(): String<br>Return a decorated string for range end value |
| [valueRangeStartDecoration](value-range-start-decoration.md) | [JVM]<br>open fun [valueRangeStartDecoration](value-range-start-decoration.md)(): String<br>Return a decorated string for range start value |

## Properties

| Name | Summary |
|---|---|
| [decimalPlaces](decimal-places.md) | [JVM]<br>var [decimalPlaces](decimal-places.md): Int |
| [valueRange](value-range.md) | [JVM]<br>var [valueRange](value-range.md): ClosedFloatingPointRange&lt;Float&gt; |
| [valueRangeDecoration](value-range-decoration.md) | [JVM]<br>var [valueRangeDecoration](value-range-decoration.md): ClosedRange&lt;String&gt;? |
