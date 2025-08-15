//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.stepper.model](index.md)/[rememberFioriStepperValue](remember-fiori-stepper-value.md)

# rememberFioriStepperValue

[JVM]\

@Composable

fun [rememberFioriStepperValue](remember-fiori-stepper-value.md)(value: Float = 0.0f, mode: RoundingMode = RoundingMode.HALF_UP, decimalPlaces: Int = 0, valueRange: ClosedFloatingPointRange&lt;Float&gt; = 0f..100f, step: Float = 1.0f): MutableState&lt;[FioriStepperValue](-fiori-stepper-value/index.md)&gt;

Creates a remembered MutableState of [FioriStepperValue](-fiori-stepper-value/index.md) for Compose.

This function provides state hoisting for stepper values with automatic configuration persistence across recompositions and configuration changes.

#### Return

MutableState instance of [FioriStepperValue](-fiori-stepper-value/index.md) with initial configuration

#### Parameters

JVM

| | |
|---|---|
| value | Initial numeric value (default: 0f) |
| mode | Decimal rounding behavior (default: RoundingMode.DOWN) |
| decimalPlaces | Number of decimal digits to display (default: 0) |
| valueRange | Allowed value range (default: 0f..100f) |
| step | Value change increment (default: 1.0f) |
