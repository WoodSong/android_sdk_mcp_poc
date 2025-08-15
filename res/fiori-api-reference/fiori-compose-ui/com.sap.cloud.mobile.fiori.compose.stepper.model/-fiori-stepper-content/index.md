//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.stepper.model](../index.md)/[FioriStepperContent](index.md)

# FioriStepperContent

[JVM]\
data class [FioriStepperContent](index.md)(var label: String? = null, var isRequired: Boolean = false, var helperText: String? = null, var errorMessage: String? = null) : Parcelable

Configuration model for Fiori Stepper's content elements.

This class holds all textual content and visual indicators for the stepper component, including labels, validation messages, and required field indicators.

## Constructors

| | |
|---|---|
| [FioriStepperContent](-fiori-stepper-content.md) | [JVM]<br>constructor(label: String? = null, isRequired: Boolean = false, helperText: String? = null, errorMessage: String? = null) |

## Functions

| Name | Summary |
|---|---|
| [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859)(): Int |
| [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859)(p0: Parcel, p1: Int) |

## Properties

| Name | Summary |
|---|---|
| [errorMessage](error-message.md) | [JVM]<br>var [errorMessage](error-message.md): String?<br>Validation error message shown when isError is true |
| [helperText](helper-text.md) | [JVM]<br>var [helperText](helper-text.md): String?<br>Supplementary guidance text displayed below the input field |
| [isRequired](is-required.md) | [JVM]<br>var [isRequired](is-required.md): Boolean<br>Flag indicating if the field is mandatory (shows asterisk) |
| [label](label.md) | [JVM]<br>var [label](label.md): String?<br>Main label describing the stepper's purpose (e.g., &quot;Quantity&quot;) |
