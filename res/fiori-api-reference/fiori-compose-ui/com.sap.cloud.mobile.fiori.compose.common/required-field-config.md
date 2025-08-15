//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.common](index.md)/[requiredFieldConfig](required-field-config.md)

# requiredFieldConfig

[JVM]\
fun [requiredFieldConfig](required-field-config.md)(requiredFieldText: String = &quot;*&quot;, requiredFieldColor: @Composable() -&gt; Color = { MaterialTheme.fioriHorizonAttributes.SapFioriColorT2 }, errorRequiredFieldColor: @Composable() -&gt; Color = { MaterialTheme.fioriHorizonAttributes.SapFioriColorSemanticNegative }, focusedRequiredFieldColor: @Composable() -&gt; Color = { MaterialTheme.fioriHorizonAttributes.SapFioriColorT4 }, readOnlyRequiredFieldColor: @Composable() -&gt; Color = { MaterialTheme.fioriHorizonAttributes.SapFioriColorT2 }, disabledRequiredFieldColor: @Composable() -&gt; Color = { MaterialTheme.fioriHorizonAttributes.SapFioriColorT2 }, requiredFieldSpanStyle: SpanStyle? = null, requiredFieldPrefixText: String? = null, requiredFieldSuffixText: String? = null, isRequired: Boolean = false): [FioriRequiredFieldConfig](-fiori-required-field-config/index.md)

The function should provide the ability to apply a specific style to the symbol for a 'required' field label through the Composition Local context [LocalRequiredFieldConfiguration](-local-required-field-configuration.md).

By default, an asterisk '*' will be used as the symbol of required filed, styled specifically.

Generally, the required field symbol will follow the end of the label. However, you can set both the 'requiredFieldPrefixText' and 'requiredFieldSuffixText' to non-null values. In this case, you can position the symbol of required field between them. Especially, For the function [FioriHeaderRegular](-fiori-header-regular.md), if [requiredFieldSuffixText](required-field-config.md) and [requiredFieldPrefixText](required-field-config.md) are set at the calling location, the text parameter value will be ignored when [isRequired](required-field-config.md) is true.

#### Parameters

JVM

| | |
|---|---|
| requiredFieldText | The text of required field, by default, it's value is &quot;*&quot;. |
| requiredFieldColor | The color of required field, it is used for customizing the color, when customize the style totally,should use [requiredFieldSpanStyle](required-field-config.md). |
| errorRequiredFieldColor | The color of required field when the state is error. |
| focusedRequiredFieldColor | The color of required field when the state is focus. |
| readOnlyRequiredFieldColor | The color of required field when the state is read only. |
| disabledRequiredFieldColor | The color of required field when the state is disable. |
| requiredFieldSpanStyle | The spanStyle of required field, it is used for customizing the style totally, if only customize the color, should use [requiredFieldColor](required-field-config.md). |
| requiredFieldPrefixText | The prefix text of the label with required field, which is used with [requiredFieldSuffixText](required-field-config.md) and [isRequired](required-field-config.md), finally, integrating them to a text: [requiredFieldPrefixText](required-field-config.md)+[requiredFieldText](required-field-config.md)+[requiredFieldSuffixText](required-field-config.md). |
| requiredFieldSuffixText | The suffix text of the label with required field, which is used with [requiredFieldPrefixText](required-field-config.md) and [isRequired](required-field-config.md), finally, integrating them to a text: [requiredFieldPrefixText](required-field-config.md)+[requiredFieldText](required-field-config.md)+[requiredFieldSuffixText](required-field-config.md). |
| isRequired | whether the label is required, by default, the value is false, by setting this param to pass required filed status instead of passing by function. |
