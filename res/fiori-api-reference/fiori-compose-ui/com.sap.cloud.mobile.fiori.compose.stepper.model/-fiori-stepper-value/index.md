//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.stepper.model](../index.md)/[FioriStepperValue](index.md)

# FioriStepperValue

[JVM]\
data class [FioriStepperValue](index.md)(var value: Float = 0.0f, var mode: RoundingMode = RoundingMode.HALF_UP, var decimalPlaces: Int = 0, var valueRange: ClosedFloatingPointRange&lt;Float&gt; = 0f..100f, var step: Float = 1.0f) : Parcelable

Value model representing the current state and configuration of a Fiori Stepper.

This class encapsulates all numeric parameters and formatting rules for the stepper's value. It implements Parcelable to support state preservation across configuration changes.

## Constructors

| | |
|---|---|
| [FioriStepperValue](-fiori-stepper-value.md) | [JVM]<br>constructor(parcel: Parcel)constructor(value: Float = 0.0f, mode: RoundingMode = RoundingMode.HALF_UP, decimalPlaces: Int = 0, valueRange: ClosedFloatingPointRange&lt;Float&gt; = 0f..100f, step: Float = 1.0f) |

## Types

| Name | Summary |
|---|---|
| [CREATOR](-c-r-e-a-t-o-r/index.md) | [JVM]<br>object [CREATOR](-c-r-e-a-t-o-r/index.md) : Parcelable.Creator&lt;[FioriStepperValue](index.md)&gt; |

## Functions

| Name | Summary |
|---|---|
| [describeContents](describe-contents.md) | [JVM]<br>open override fun [describeContents](describe-contents.md)(): Int |
| [equals](equals.md) | [JVM]<br>open operator override fun [equals](equals.md)(other: Any?): Boolean |
| [formattedValue](formatted-value.md) | [JVM]<br>fun [formattedValue](formatted-value.md)(): String |
| [hashCode](hash-code.md) | [JVM]<br>open override fun [hashCode](hash-code.md)(): Int |
| [toString](to-string.md) | [JVM]<br>open override fun [toString](to-string.md)(): String |
| [writeToParcel](write-to-parcel.md) | [JVM]<br>open override fun [writeToParcel](write-to-parcel.md)(parcel: Parcel, flags: Int) |

## Properties

| Name | Summary |
|---|---|
| [decimalPlaces](decimal-places.md) | [JVM]<br>var [decimalPlaces](decimal-places.md): Int<br>Number of decimal places to display (default: 0).Controls the precision of both [value](value.md) and step. |
| [mode](mode.md) | [JVM]<br>var [mode](mode.md): RoundingMode<br>Rounding behavior for decimal values (default: RoundingMode.HALF_UP) |
| [step](step.md) | [JVM]<br>var [step](step.md): Float<br>Increment/decrement step size (default: 1.0f) |
| [value](value.md) | [JVM]<br>var [value](value.md): Float<br>Current numeric value of the stepper |
| [valueRange](value-range.md) | [JVM]<br>var [valueRange](value-range.md): ClosedFloatingPointRange&lt;Float&gt;<br>Allowed value range (inclusive, default: 0f..100f) |
