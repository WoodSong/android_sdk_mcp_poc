//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.text.ui](index.md)/[FioriPasswordTextField](-fiori-password-text-field.md)

# FioriPasswordTextField

[JVM]\

@Composable

fun [FioriPasswordTextField](-fiori-password-text-field.md)(value: String, onValueChange: (String) -&gt; Unit, modifier: Modifier = Modifier, enabled: Boolean = true, readOnly: Boolean = false, textSelectable: Boolean = true, isError: Boolean = false, content: [FioriTextFieldContent](../com.sap.cloud.mobile.fiori.compose.text.model/-fiori-text-field-content/index.md) = FioriTextFieldContent(), leadingIcon: [FioriTextFieldIcon](../com.sap.cloud.mobile.fiori.compose.text.model/-fiori-text-field-icon/index.md)? = null, interactionState: [FioriTextFieldInteractionState](-fiori-text-field-interaction-state/index.md) = FioriTextFieldInteractionState.INTERACTIVE, textStyles: [FioriTextFieldTextStyles](-fiori-text-field-text-styles/index.md) = FioriTextFieldDefaults.textStyles(), colors: [FioriTextFieldColors](-fiori-text-field-colors/index.md) = FioriTextFieldDefaults.colors(), styles: [FioriTextFieldStyles](-fiori-text-field-styles/index.md) = FioriTextFieldDefaults.styles(), keyboardOptions: KeyboardOptions = KeyboardOptions.Default, keyboardActions: KeyboardActions = KeyboardActions.Default, interactionSource: MutableInteractionSource = remember { MutableInteractionSource() }, isPasswordVisualTransformation: MutableState&lt;Boolean&gt; = rememberSaveable { mutableStateOf(true) }, onHyperlinkClick: () -&gt; Unit? = null)

The composable FioriPasswordTextField component.

Samples: // Customize the trailing icon which was used to show plain text password with LocalFioriTextFieldSupplier CompositionLocalProvider(LocalFioriTextFieldSupplier provides FioriTextFieldSupplier(     passwordVisibilityTrailingIcon = FioriTextFieldIcon(        FioriIcon(iconType = IconType.RESOURCE, resId = R.drawable.ic_view_module_black_24dp, contentDescription = &quot;desc&quot;)     )) ) {     FioriPasswordTextField( value = text,  onValueChange = { text = it}) }

The [FioriTextFieldTestTags](-fiori-text-field-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in the [FioriPasswordTextField](-fiori-password-text-field.md). This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| value | the input String text to be shown in the [FioriPasswordTextField](-fiori-password-text-field.md). |
| onValueChange | the callback that is triggered when the input service updates the text. An updated text comes as a parameter of the callback. |
| modifier | a Modifier object that defines the height/width of the [FioriPasswordTextField](-fiori-password-text-field.md). |
| enabled | controls the enabled state of the [FioriPasswordTextField](-fiori-password-text-field.md). When false, the text field will be neither editable nor focusable, the input of the text field will not be selectable |
| readOnly | controls the editable state of the [FioriPasswordTextField](-fiori-password-text-field.md). When true, the text field can not be modified, however, a user can focus it and copy text from it. Read-only text fields are usually used to display pre-filled forms that user can not edit |
| textSelectable | to enable or disable the ability to select the value text in readOnly states. By default, it was true. |
| isError | controls the error state of the [FioriPasswordTextField](-fiori-password-text-field.md), When true, the error was shown in the text field and error message was showing in helper text area |
| content | an [FioriTextFieldContent](../com.sap.cloud.mobile.fiori.compose.text.model/-fiori-text-field-content/index.md) object to declare all necessary information of [FioriPasswordTextField](-fiori-password-text-field.md) |
| leadingIcon | the optional leading icon to be displayed at the beginning of the text field container. The prefixText in [FioriTextFieldContent](../com.sap.cloud.mobile.fiori.compose.text.model/-fiori-text-field-content/index.md) will be ignored when the leading icon was presented. |
| interactionState | an Enum object [FioriTextFieldInteractionState](-fiori-text-field-interaction-state/index.md) to present the interaction state with trailing icon for this [FioriBarcodeScannerTextField](-fiori-barcode-scanner-text-field.md).     With the NORMAL state, the specified trailing icon through TrailingIcon object will not be presented when the text field was on focused base on some conditions.     At the same time, a cancel icon was presented to clear all inputs when the text field which has input was focused and an error icon was presented when the text field input was invalid.     With the INTERACTIVE state which was the opposite of NORMAL state, the cancel icon and the error icon will not be presented and it only take effect when the text field has declared trailing icon. E,g the [FioriPasswordTextField](-fiori-password-text-field.md)     For this text field, the default value was INTERACTIVE |
| textStyles | [FioriTextFieldTextStyles](-fiori-text-field-text-styles/index.md) that will be used to determine the text style of the password text field parts in different state. See [FioriTextFieldDefaults.textStyles](-fiori-text-field-defaults/text-styles.md) to customize |
| colors | [FioriTextFieldColors](-fiori-text-field-colors/index.md) that will be used to determine the color of the password text field parts in different state. See [FioriTextFieldDefaults.colors](-fiori-text-field-defaults/colors.md) to customize |
| styles | [FioriTextFieldStyles](-fiori-text-field-styles/index.md) that will be used to determine the style of the Simple Property text field parts in different state. E,g, the padding, height. See [FioriTextFieldDefaults.styles](-fiori-text-field-defaults/styles.md) to customize |
| keyboardOptions | software keyboard options that contains configuration such as KeyboardType and ImeAction. The keyboardType with passed in option will be always set as KeyboardType.Password |
| keyboardActions | when the input service emits an IME action, the corresponding callback is called. Note that this IME action may be different from what you specified in KeyboardOptions.imeAction. |
| interactionSource | the MutableInteractionSource representing the stream of Interactions for this [FioriPasswordTextField](-fiori-password-text-field.md). |
| isPasswordVisualTransformation | indicate whether to use PasswordVisualTransformation to transform the visual representation of the input value in order to create a password text field. By default, it was true. See VisualTransformation, PasswordVisualTransformation and TextField |
| onHyperlinkClick | This optional callback function is called when the hyperlink in the inline notice is clicked. |

[JVM]\

@Composable

fun [FioriPasswordTextField](-fiori-password-text-field.md)(value: TextFieldValue, onValueChange: (TextFieldValue) -&gt; Unit, modifier: Modifier = Modifier, enabled: Boolean = true, readOnly: Boolean = false, textSelectable: Boolean = true, isError: Boolean = false, content: [FioriTextFieldContent](../com.sap.cloud.mobile.fiori.compose.text.model/-fiori-text-field-content/index.md) = FioriTextFieldContent(), leadingIcon: [FioriTextFieldIcon](../com.sap.cloud.mobile.fiori.compose.text.model/-fiori-text-field-icon/index.md)? = null, interactionState: [FioriTextFieldInteractionState](-fiori-text-field-interaction-state/index.md) = FioriTextFieldInteractionState.INTERACTIVE, colors: [FioriTextFieldColors](-fiori-text-field-colors/index.md) = FioriTextFieldDefaults.colors(), textStyles: [FioriTextFieldTextStyles](-fiori-text-field-text-styles/index.md) = FioriTextFieldDefaults.textStyles(), styles: [FioriTextFieldStyles](-fiori-text-field-styles/index.md) = FioriTextFieldDefaults.styles(), keyboardOptions: KeyboardOptions = KeyboardOptions.Default, keyboardActions: KeyboardActions = KeyboardActions.Default, interactionSource: MutableInteractionSource = remember { MutableInteractionSource() }, isPasswordVisualTransformation: MutableState&lt;Boolean&gt; = rememberSaveable { mutableStateOf(true) }, onHyperlinkClick: () -&gt; Unit? = null)

The composable FioriPasswordTextField component..

Samples: // Customize the trailing icon which was used to show plain text password with LocalFioriTextFieldSupplier CompositionLocalProvider(LocalFioriTextFieldSupplier provides FioriTextFieldSupplier(     passwordVisibilityTrailingIcon = FioriTextFieldIcon(        FioriIcon(iconType = IconType.RESOURCE, resId = R.drawable.ic_view_module_black_24dp, contentDescription = &quot;desc&quot;)     )) ) {     FioriPasswordTextField( value = text,  onValueChange = { text = it}) }

The [FioriTextFieldTestTags](-fiori-text-field-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in the [FioriPasswordTextField](-fiori-password-text-field.md). This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| value | The androidx.compose.ui.text.input.TextFieldValue to be shown in the [FioriPasswordTextField](-fiori-password-text-field.md). |
| onValueChange | Called when the input service updates the values in [FioriPasswordTextField](-fiori-password-text-field.md). |
| modifier | a Modifier object that defines the height/width of the [FioriPasswordTextField](-fiori-password-text-field.md). |
| enabled | controls the enabled state of the [FioriPasswordTextField](-fiori-password-text-field.md). When false, the text field will be neither editable nor focusable, the input of the text field will not be selectable |
| readOnly | controls the editable state of the [FioriPasswordTextField](-fiori-password-text-field.md). When true, the text field can not be modified, however, a user can focus it and copy text from it. Read-only text fields are usually used to display pre-filled forms that user can not edit |
| textSelectable | to enable or disable the ability to select the value text in readOnly states. By default, it was true. |
| isError | controls the error state of the [FioriPasswordTextField](-fiori-password-text-field.md), When true, the error was shown in the text field and error message was showing in helper text area |
| content | an [FioriTextFieldContent](../com.sap.cloud.mobile.fiori.compose.text.model/-fiori-text-field-content/index.md) object to declare all necessary information of [FioriPasswordTextField](-fiori-password-text-field.md) |
| leadingIcon | the optional leading icon to be displayed at the beginning of the text field container. The prefixText in [FioriTextFieldContent](../com.sap.cloud.mobile.fiori.compose.text.model/-fiori-text-field-content/index.md) will be ignored when the leading icon was presented. |
| interactionState | an Enum object [FioriTextFieldInteractionState](-fiori-text-field-interaction-state/index.md) to present the interaction state with trailing icon for this [FioriBarcodeScannerTextField](-fiori-barcode-scanner-text-field.md).     With the NORMAL state, the specified trailing icon through TrailingIcon object will not be presented when the text field was on focused base on some conditions.     At the same time, a cancel icon was presented to clear all inputs when the text field which has input was focused and an error icon was presented when the text field input was invalid.     With the INTERACTIVE state which was the opposite of NORMAL state, the cancel icon and the error icon will not be presented and it only take effect when the text field has declared trailing icon. E,g the [FioriPasswordTextField](-fiori-password-text-field.md)     For this text field, the default value was INTERACTIVE |
| textStyles | [FioriTextFieldTextStyles](-fiori-text-field-text-styles/index.md) that will be used to determine the text style of the password text field parts in different state. See [FioriTextFieldDefaults.textStyles](-fiori-text-field-defaults/text-styles.md) to customize |
| colors | [FioriTextFieldColors](-fiori-text-field-colors/index.md) that will be used to determine the color of the password text field parts in different state. See [FioriTextFieldDefaults.colors](-fiori-text-field-defaults/colors.md) to customize |
| styles | [FioriTextFieldStyles](-fiori-text-field-styles/index.md) that will be used to determine the style of the Simple Property text field parts in different state. E,g, the padding, height. See [FioriTextFieldDefaults.styles](-fiori-text-field-defaults/styles.md) to customize |
| keyboardOptions | software keyboard options that contains configuration such as KeyboardType and ImeAction. The keyboardType with passed in option will be always set as KeyboardType.Password |
| keyboardActions | when the input service emits an IME action, the corresponding callback is called. Note that this IME action may be different from what you specified in KeyboardOptions.imeAction. |
| interactionSource | the MutableInteractionSource representing the stream of Interactions for this [FioriPasswordTextField](-fiori-password-text-field.md). |
| isPasswordVisualTransformation | indicate whether to use PasswordVisualTransformation to transform the visual representation of the input value in order to create a password text field. By default, it was true. See VisualTransformation, PasswordVisualTransformation and TextField |
| onHyperlinkClick | This optional callback function is called when the hyperlink in the inline notice is clicked. |
