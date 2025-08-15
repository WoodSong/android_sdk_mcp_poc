//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.text.ui](index.md)/[FioriSimpleTextField](-fiori-simple-text-field.md)

# FioriSimpleTextField

[JVM]\

@Composable

fun [FioriSimpleTextField](-fiori-simple-text-field.md)(value: String, onValueChange: (String) -&gt; Unit, modifier: Modifier = Modifier, enabled: Boolean = true, readOnly: Boolean = false, readOnlyMaxLines: Int = Int.MAX_VALUE, textSelectable: Boolean = true, isError: Boolean = false, interactionState: [FioriTextFieldInteractionState](-fiori-text-field-interaction-state/index.md) = FioriTextFieldInteractionState.NORMAL, content: [FioriTextFieldContent](../com.sap.cloud.mobile.fiori.compose.text.model/-fiori-text-field-content/index.md) = FioriTextFieldContent(), leadingIcon: [FioriTextFieldIcon](../com.sap.cloud.mobile.fiori.compose.text.model/-fiori-text-field-icon/index.md)? = null, trailingIcon: [FioriTextFieldIcon](../com.sap.cloud.mobile.fiori.compose.text.model/-fiori-text-field-icon/index.md)? = null, colors: [FioriTextFieldColors](-fiori-text-field-colors/index.md) = FioriTextFieldDefaults.colors(), textStyles: [FioriTextFieldTextStyles](-fiori-text-field-text-styles/index.md) = FioriTextFieldDefaults.textStyles(), styles: [FioriTextFieldStyles](-fiori-text-field-styles/index.md) = FioriTextFieldDefaults.styles(), keyboardOptions: KeyboardOptions = KeyboardOptions.Default, keyboardActions: KeyboardActions = KeyboardActions.Default, visualTransformation: VisualTransformation = VisualTransformation.None, interactionSource: MutableInteractionSource = remember { MutableInteractionSource() }, onHyperlinkClick: () -&gt; Unit? = null)

The composable FioriSimpleTextField component.

The [FioriTextFieldTestTags](-fiori-text-field-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in the [FioriSimpleTextField](-fiori-simple-text-field.md). This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| value | the input String text to be shown in the [FioriSimpleTextField](-fiori-simple-text-field.md) |
| onValueChange | the callback that is triggered when the input service updates the text. An updated text comes as a parameter of the callback. |
| modifier | a Modifier object that defines the height/width of the text field. |
| enabled | controls the enabled state of the [FioriSimpleTextField](-fiori-simple-text-field.md). When false, the text field will be neither editable nor focusable, the input of the text field will not be selectable |
| readOnly | controls the editable state of the [FioriSimpleTextField](-fiori-simple-text-field.md). When true, the text field can not be modified, however, a user can focus it and copy text from it. Read-only text fields are usually used to display pre-filled forms that user can not edit |
| readOnlyMaxLines | the maximum height in terms of maximum number of visible lines. Should be equal or greater than 1. Note that this parameter will be ignored and instead maxLines will be set to 1 if readonly is set to false. |
| textSelectable | to enable or disable the ability to select the value text in readOnly states. By default, it was true. |
| isError | controls the error state of the [FioriSimpleTextField](-fiori-simple-text-field.md), When true, the error icon was shown in the text field and error message was showing in helper text area |
| interactionState | an Enum object TextInputInteractionState to present the interaction state with trailing icon for this [FioriSimpleTextField](-fiori-simple-text-field.md).     With the default NORMAL state, the specified trailing icon through TrailingIcon object will not be presented when the text field was on focused base on some conditions.     At the same time, a cancel icon was presented to clear all inputs when the text field which has input was focused and an error icon was presented when the text field input was invalid.     With the INTERACTIVE state which was the opposite of NORMAL state, the cancel icon and the error icon will not be presented and it only take effect when the text field has declared trailing icon. E,g the Password text field |
| content | an [FioriTextFieldContent](../com.sap.cloud.mobile.fiori.compose.text.model/-fiori-text-field-content/index.md) object to declare all necessary information of [FioriSimpleTextField](-fiori-simple-text-field.md) |
| leadingIcon | the optional leading icon to be displayed at the beginning of the text field container. The prefixText in [FioriTextFieldContent](../com.sap.cloud.mobile.fiori.compose.text.model/-fiori-text-field-content/index.md) will be ignored when the leading icon was presented. |
| trailingIcon | the optional trailing icon to be displayed at the end of the text field container |
| textStyles | [FioriTextFieldTextStyles](-fiori-text-field-text-styles/index.md) that will be used to determine the text style of the text field parts in different state. See [FioriTextFieldDefaults.textStyles](-fiori-text-field-defaults/text-styles.md) to customize |
| colors | [FioriTextFieldColors](-fiori-text-field-colors/index.md) that will be used to determine the color of the text field parts in different state. See [FioriTextFieldDefaults.colors](-fiori-text-field-defaults/colors.md) to customize |
| styles | [FioriTextFieldStyles](-fiori-text-field-styles/index.md) that will be used to determine the style of the text field parts in different state. E,g, the padding, height. See [FioriTextFieldDefaults.styles](-fiori-text-field-defaults/styles.md) to customize |
| keyboardOptions | software keyboard options that contains configuration such as KeyboardType and ImeAction. |
| keyboardActions | when the input service emits an IME action, the corresponding callback is called. Note that this IME action may be different from what you specified in KeyboardOptions.imeAction. |
| visualTransformation | The visual transformation filter for changing the visual representation of the input. By default no visual transformation is applied. |
| interactionSource | the MutableInteractionSource representing the stream of Interactions for this text field. |
| onHyperlinkClick | This optional callback function is called when the hyperlink in the inline notice is clicked. |

[JVM]\

@Composable

fun [FioriSimpleTextField](-fiori-simple-text-field.md)(value: TextFieldValue, onValueChange: (TextFieldValue) -&gt; Unit, modifier: Modifier = Modifier, enabled: Boolean = true, readOnly: Boolean = false, readOnlyMaxLines: Int = Int.MAX_VALUE, textSelectable: Boolean = true, isError: Boolean = false, interactionState: [FioriTextFieldInteractionState](-fiori-text-field-interaction-state/index.md) = FioriTextFieldInteractionState.NORMAL, content: [FioriTextFieldContent](../com.sap.cloud.mobile.fiori.compose.text.model/-fiori-text-field-content/index.md) = FioriTextFieldContent(), leadingIcon: [FioriTextFieldIcon](../com.sap.cloud.mobile.fiori.compose.text.model/-fiori-text-field-icon/index.md)? = null, trailingIcon: [FioriTextFieldIcon](../com.sap.cloud.mobile.fiori.compose.text.model/-fiori-text-field-icon/index.md)? = null, colors: [FioriTextFieldColors](-fiori-text-field-colors/index.md) = FioriTextFieldDefaults.colors(), textStyles: [FioriTextFieldTextStyles](-fiori-text-field-text-styles/index.md) = FioriTextFieldDefaults.textStyles(), styles: [FioriTextFieldStyles](-fiori-text-field-styles/index.md) = FioriTextFieldDefaults.styles(), keyboardOptions: KeyboardOptions = KeyboardOptions.Default, keyboardActions: KeyboardActions = KeyboardActions.Default, visualTransformation: VisualTransformation = VisualTransformation.None, interactionSource: MutableInteractionSource = remember { MutableInteractionSource() }, onHyperlinkClick: () -&gt; Unit? = null)

The composable FioriSimpleTextField component.

The [FioriTextFieldTestTags](-fiori-text-field-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in the [FioriSimpleTextField](-fiori-simple-text-field.md). This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| value | The TextFieldValue to be shown in the [FioriSimpleTextField](-fiori-simple-text-field.md). |
| onValueChange | Called when the input service updates the values in [FioriSimpleTextField](-fiori-simple-text-field.md). |
| modifier | a Modifier object that defines the height/width of the text field. |
| enabled | controls the enabled state of the [FioriSimpleTextField](-fiori-simple-text-field.md). When false, the text field will be neither editable nor focusable, the input of the text field will not be selectable |
| readOnly | controls the editable state of the [FioriSimpleTextField](-fiori-simple-text-field.md). When true, the text field can not be modified, however, a user can focus it and copy text from it. Read-only text fields are usually used to display pre-filled forms that user can not edit |
| readOnlyMaxLines | the maximum height in terms of maximum number of visible lines. Should be equal or greater than 1. Note that this parameter will be ignored and instead maxLines will be set to 1 if readonly is set to false. |
| textSelectable | to enable or disable the ability to select the value text in readOnly states. By default, it was true. |
| isError | controls the error state of the [FioriSimpleTextField](-fiori-simple-text-field.md), When true, the error icon was shown in the text field and error message was showing in helper text area |
| interactionState | an Enum object TextInputInteractionState to present the interaction state with trailing icon for this [FioriSimpleTextField](-fiori-simple-text-field.md).     With the default NORMAL state, the specified trailing icon through TrailingIcon object will not be presented when the text field was on focused base on some conditions.     At the same time, a cancel icon was presented to clear all inputs when the text field which has input was focused and an error icon was presented when the text field input was invalid.     With the INTERACTIVE state which was the opposite of NORMAL state, the cancel icon and the error icon will not be presented and it only take effect when the text field has declared trailing icon. E,g the Password text field |
| content | an [FioriTextFieldContent](../com.sap.cloud.mobile.fiori.compose.text.model/-fiori-text-field-content/index.md) object to declare all necessary information of [FioriSimpleTextField](-fiori-simple-text-field.md) |
| leadingIcon | the optional leading icon to be displayed at the beginning of the text field container. The prefixText in [FioriTextFieldContent](../com.sap.cloud.mobile.fiori.compose.text.model/-fiori-text-field-content/index.md) will be ignored when the leading icon was presented. |
| trailingIcon | the optional trailing icon to be displayed at the end of the text field container |
| textStyles | [FioriTextFieldTextStyles](-fiori-text-field-text-styles/index.md) that will be used to determine the text style of the text field parts in different state. See [FioriTextFieldDefaults.textStyles](-fiori-text-field-defaults/text-styles.md) to customize |
| colors | [FioriTextFieldColors](-fiori-text-field-colors/index.md) that will be used to determine the color of the text field parts in different state. See [FioriTextFieldDefaults.colors](-fiori-text-field-defaults/colors.md) to customize |
| styles | [FioriTextFieldStyles](-fiori-text-field-styles/index.md) that will be used to determine the style of the text field parts in different state. E,g, the padding, height. See [FioriTextFieldDefaults.styles](-fiori-text-field-defaults/styles.md) to customize |
| keyboardOptions | software keyboard options that contains configuration such as KeyboardType and ImeAction. |
| keyboardActions | when the input service emits an IME action, the corresponding callback is called. Note that this IME action may be different from what you specified in KeyboardOptions.imeAction. |
| visualTransformation | The visual transformation filter for changing the visual representation of the input. By default no visual transformation is applied. |
| interactionSource | the MutableInteractionSource representing the stream of Interactions for this text field. |
| onHyperlinkClick | This optional callback function is called when the hyperlink in the inline notice is clicked. |
