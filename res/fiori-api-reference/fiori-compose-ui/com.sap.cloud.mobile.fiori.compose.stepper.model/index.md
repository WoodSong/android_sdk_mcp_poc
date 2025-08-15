//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.stepper.model](index.md)

# Package-level declarations

## Types

| Name | Summary |
|---|---|
| [FioriStepperContent](-fiori-stepper-content/index.md) | [JVM]<br>data class [FioriStepperContent](-fiori-stepper-content/index.md)(var label: String? = null, var isRequired: Boolean = false, var helperText: String? = null, var errorMessage: String? = null) : Parcelable<br>Configuration model for Fiori Stepper's content elements. |
| [FioriStepperValue](-fiori-stepper-value/index.md) | [JVM]<br>data class [FioriStepperValue](-fiori-stepper-value/index.md)(var value: Float = 0.0f, var mode: RoundingMode = RoundingMode.HALF_UP, var decimalPlaces: Int = 0, var valueRange: ClosedFloatingPointRange&lt;Float&gt; = 0f..100f, var step: Float = 1.0f) : Parcelable<br>Value model representing the current state and configuration of a Fiori Stepper. |

## Functions

| Name | Summary |
|---|---|
| [rememberFioriStepperValue](remember-fiori-stepper-value.md) | [JVM]<br>@Composable<br>fun [rememberFioriStepperValue](remember-fiori-stepper-value.md)(value: Float = 0.0f, mode: RoundingMode = RoundingMode.HALF_UP, decimalPlaces: Int = 0, valueRange: ClosedFloatingPointRange&lt;Float&gt; = 0f..100f, step: Float = 1.0f): MutableState&lt;[FioriStepperValue](-fiori-stepper-value/index.md)&gt;<br>Creates a remembered MutableState of [FioriStepperValue](-fiori-stepper-value/index.md) for Compose. |
