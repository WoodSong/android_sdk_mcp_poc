//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.text.ui](index.md)/[FioriNoteTextField](-fiori-note-text-field.md)

# FioriNoteTextField

[JVM]\

@Composable

fun [FioriNoteTextField](-fiori-note-text-field.md)(value: String, onValueChange: (String) -&gt; Unit, modifier: Modifier = Modifier, enabled: Boolean = true, readOnly: Boolean = false, textSelectable: Boolean = true, isError: Boolean = false, content: [FioriTextFieldContent](../com.sap.cloud.mobile.fiori.compose.text.model/-fiori-text-field-content/index.md) = FioriTextFieldContent(), trailingIcon: [FioriTextFieldIcon](../com.sap.cloud.mobile.fiori.compose.text.model/-fiori-text-field-icon/index.md)? = null, textStyles: [FioriTextFieldTextStyles](-fiori-text-field-text-styles/index.md) = FioriTextFieldDefaults.textStyles(), colors: [FioriTextFieldColors](-fiori-text-field-colors/index.md) = FioriTextFieldDefaults.colors(), styles: [FioriTextFieldStyles](-fiori-text-field-styles/index.md) = FioriTextFieldDefaults.styles(), keyboardOptions: KeyboardOptions = KeyboardOptions.Default, keyboardActions: KeyboardActions = KeyboardActions.Default, visualTransformation: VisualTransformation = VisualTransformation.None, interactionSource: MutableInteractionSource = remember { MutableInteractionSource() }, onHyperlinkClick: () -&gt; Unit? = null)

The composable FioriNoteTextField component.

The [FioriTextFieldTestTags](-fiori-text-field-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in the [FioriNoteTextField](-fiori-note-text-field.md). This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| value | the input String text to be shown in the [FioriNoteTextField](-fiori-note-text-field.md). |
| onValueChange | the callback that is triggered when the input service updates the text. An updated text comes as a parameter of the callback. |
| modifier | optional Modifier for this text field. |
| enabled | controls the enabled state of the [FioriNoteTextField](-fiori-note-text-field.md). When false, the text field will be neither editable nor focusable, the input of the text field will not be selectable |
| readOnly | controls the editable state of the [FioriNoteTextField](-fiori-note-text-field.md). When true, the text field can not be modified, however, a user can focus it and copy text from it. Read-only text fields are usually used to display pre-filled forms that user can not edit |
| textSelectable | to enable or disable the ability to select the value text in readOnly states. By default, it was true. |
| isError | controls the error state of the [FioriNoteTextField](-fiori-note-text-field.md), When true, the error was shown in the text field and error message was showing in helper text area |
| content | a [FioriTextFieldContent](../com.sap.cloud.mobile.fiori.compose.text.model/-fiori-text-field-content/index.md) object to declare all necessary information of the text field |
| trailingIcon | the optional trailing icon to be displayed at the end of the text field container |
| textStyles | [FioriTextFieldTextStyles](-fiori-text-field-text-styles/index.md) that will be used to determine the text style of [FioriNoteTextField](-fiori-note-text-field.md) parts in different state. See [FioriTextFieldDefaults.textStyles](-fiori-text-field-defaults/text-styles.md) to customize |
| colors | [FioriTextFieldColors](-fiori-text-field-colors/index.md) that will be used to determine the color of the [FioriNoteTextField](-fiori-note-text-field.md) parts in different state. See [FioriTextFieldDefaults.colors](-fiori-text-field-defaults/colors.md) to customize |
| styles | [FioriTextFieldStyles](-fiori-text-field-styles/index.md) that will be used to determine the style of the [FioriNoteTextField](-fiori-note-text-field.md) parts in different state. E,g, the padding, height. See [FioriTextFieldDefaults.styles](-fiori-text-field-defaults/styles.md) to customize |
| keyboardOptions | software keyboard options that contains configuration such as KeyboardType and ImeAction. |
| keyboardActions | when the input service emits an IME action, the corresponding callback is called. Note that this IME action may be different from what you specified in KeyboardOptions.imeAction. |
| visualTransformation | The visual transformation filter for changing the visual representation of the input. By default no visual transformation is applied. |
| interactionSource | the MutableInteractionSource representing the stream of Interactions for this [FioriNoteTextField](-fiori-note-text-field.md). |
| onHyperlinkClick | This optional callback function is called when the hyperlink in the inline notice is clicked. |

[JVM]\

@Composable

fun [FioriNoteTextField](-fiori-note-text-field.md)(value: TextFieldValue, onValueChange: (TextFieldValue) -&gt; Unit, modifier: Modifier = Modifier, enabled: Boolean = true, readOnly: Boolean = false, textSelectable: Boolean = true, isError: Boolean = false, content: [FioriTextFieldContent](../com.sap.cloud.mobile.fiori.compose.text.model/-fiori-text-field-content/index.md) = FioriTextFieldContent(), trailingIcon: [FioriTextFieldIcon](../com.sap.cloud.mobile.fiori.compose.text.model/-fiori-text-field-icon/index.md)? = null, textStyles: [FioriTextFieldTextStyles](-fiori-text-field-text-styles/index.md) = FioriTextFieldDefaults.textStyles(), colors: [FioriTextFieldColors](-fiori-text-field-colors/index.md) = FioriTextFieldDefaults.colors(), styles: [FioriTextFieldStyles](-fiori-text-field-styles/index.md) = FioriTextFieldDefaults.styles(), keyboardOptions: KeyboardOptions = KeyboardOptions.Default, keyboardActions: KeyboardActions = KeyboardActions.Default, visualTransformation: VisualTransformation = VisualTransformation.None, interactionSource: MutableInteractionSource = remember { MutableInteractionSource() }, onHyperlinkClick: () -&gt; Unit? = null)

The composable FioriNoteTextField component.

The [FioriTextFieldTestTags](-fiori-text-field-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in the [FioriNoteTextField](-fiori-note-text-field.md). This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| value | The androidx.compose.ui.text.input.TextFieldValue to be shown in the [FioriNoteTextField](-fiori-note-text-field.md). |
| onValueChange | Called when the input service updates the values in [FioriNoteTextField](-fiori-note-text-field.md). |
| modifier | optional Modifier for this text field. |
| enabled | controls the enabled state of the [FioriNoteTextField](-fiori-note-text-field.md). When false, the text field will be neither editable nor focusable, the input of the text field will not be selectable |
| readOnly | controls the editable state of the [FioriNoteTextField](-fiori-note-text-field.md). When true, the text field can not be modified, however, a user can focus it and copy text from it. Read-only text fields are usually used to display pre-filled forms that user can not edit |
| textSelectable | to enable or disable the ability to select the value text in readOnly states. By default, it was true. |
| isError | controls the error state of the [FioriNoteTextField](-fiori-note-text-field.md), When true, the error was shown in the text field and error message was showing in helper text area |
| content | a [FioriTextFieldContent](../com.sap.cloud.mobile.fiori.compose.text.model/-fiori-text-field-content/index.md) object to declare all necessary information of the text field |
| trailingIcon | the optional trailing icon to be displayed at the end of the text field container |
| textStyles | [FioriTextFieldTextStyles](-fiori-text-field-text-styles/index.md) that will be used to determine the text style of [FioriNoteTextField](-fiori-note-text-field.md) parts in different state. See [FioriTextFieldDefaults.textStyles](-fiori-text-field-defaults/text-styles.md) to customize |
| colors | [FioriTextFieldColors](-fiori-text-field-colors/index.md) that will be used to determine the color of the [FioriNoteTextField](-fiori-note-text-field.md) parts in different state. See [FioriTextFieldDefaults.colors](-fiori-text-field-defaults/colors.md) to customize |
| styles | [FioriTextFieldStyles](-fiori-text-field-styles/index.md) that will be used to determine the style of the [FioriNoteTextField](-fiori-note-text-field.md) parts in different state. E,g, the padding, height. See [FioriTextFieldDefaults.styles](-fiori-text-field-defaults/styles.md) to customize |
| keyboardOptions | software keyboard options that contains configuration such as KeyboardType and ImeAction. |
| keyboardActions | when the input service emits an IME action, the corresponding callback is called. Note that this IME action may be different from what you specified in KeyboardOptions.imeAction. |
| visualTransformation | The visual transformation filter for changing the visual representation of the input. By default no visual transformation is applied. |
| interactionSource | the MutableInteractionSource representing the stream of Interactions for this [FioriNoteTextField](-fiori-note-text-field.md). |
| onHyperlinkClick | This optional callback function is called when the hyperlink in the inline notice is clicked. |
