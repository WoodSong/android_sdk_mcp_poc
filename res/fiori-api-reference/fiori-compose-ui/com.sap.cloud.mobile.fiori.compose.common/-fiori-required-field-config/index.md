//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.common](../index.md)/[FioriRequiredFieldConfig](index.md)

# FioriRequiredFieldConfig

[JVM]\
interface [FioriRequiredFieldConfig](index.md)

Interface for required field configuration. It often used for change the configuration of required filed.

## Functions

| Name | Summary |
|---|---|
| [requiredFieldColor](required-field-color.md) | [JVM]<br>abstract fun [requiredFieldColor](required-field-color.md)(isError: Boolean = false, enabled: Boolean = true, isFocused: Boolean = false, readOnly: Boolean = false): @Composable() -&gt; Color<br>The color of required field, it is used for customizing the color, when customize the style totally,should use [requiredFieldSpanStyle](required-field-span-style.md). |

## Properties

| Name | Summary |
|---|---|
| [disabledRequiredFieldColor](disabled-required-field-color.md) | [JVM]<br>abstract var [disabledRequiredFieldColor](disabled-required-field-color.md): @Composable() -&gt; Color<br>The color of required field when the state is disable. |
| [errorRequiredFieldColor](error-required-field-color.md) | [JVM]<br>abstract var [errorRequiredFieldColor](error-required-field-color.md): @Composable() -&gt; Color<br>The color of required field when the state is error. |
| [focusedRequiredFieldColor](focused-required-field-color.md) | [JVM]<br>abstract var [focusedRequiredFieldColor](focused-required-field-color.md): @Composable() -&gt; Color<br>The color of required field when the state is focus. |
| [isRequired](is-required.md) | [JVM]<br>abstract var [isRequired](is-required.md): Boolean<br>whether the label is required, by default, the value is false, by setting this param to pass required filed status instead of passing by function. |
| [readOnlyRequiredFieldColor](read-only-required-field-color.md) | [JVM]<br>abstract var [readOnlyRequiredFieldColor](read-only-required-field-color.md): @Composable() -&gt; Color<br>The color of required field when the state is read only. |
| [requiredFieldPrefixText](required-field-prefix-text.md) | [JVM]<br>abstract var [requiredFieldPrefixText](required-field-prefix-text.md): String?<br>The prefix text of the label with required field, which is used with [requiredFieldSuffixText](required-field-suffix-text.md) and [isRequired](is-required.md), finally, integrating them to a text: [requiredFieldPrefixText](required-field-prefix-text.md)+[requiredFieldText](required-field-text.md)+[requiredFieldSuffixText](required-field-suffix-text.md). |
| [requiredFieldSpanStyle](required-field-span-style.md) | [JVM]<br>abstract var [requiredFieldSpanStyle](required-field-span-style.md): SpanStyle?<br>The spanStyle of required field, it is used for customizing the style totally, if only customize the color, should use [requiredFieldColor](required-field-color.md). |
| [requiredFieldSuffixText](required-field-suffix-text.md) | [JVM]<br>abstract var [requiredFieldSuffixText](required-field-suffix-text.md): String?<br>The suffix text of the label with required field, which is used with [requiredFieldPrefixText](required-field-prefix-text.md) and [isRequired](is-required.md), finally, integrating them to a text: [requiredFieldPrefixText](required-field-prefix-text.md)+[requiredFieldText](required-field-text.md)+[requiredFieldSuffixText](required-field-suffix-text.md). |
| [requiredFieldText](required-field-text.md) | [JVM]<br>abstract var [requiredFieldText](required-field-text.md): String<br>The text of required field. |
