//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.stepper.ui](index.md)

# Package-level declarations

## Types

| Name | Summary |
|---|---|
| [FioriStepperColors](-fiori-stepper-colors/index.md) | [JVM]<br>@Stable<br>interface [FioriStepperColors](-fiori-stepper-colors/index.md)<br>Represents the colors used by a [FioriSimpleTextField](../com.sap.cloud.mobile.fiori.compose.text.ui/-fiori-simple-text-field.md) or [FioriNoteTextField](../com.sap.cloud.mobile.fiori.compose.text.ui/-fiori-note-text-field.md) and its parts in different states See [FioriStepperDefaults.colors](-fiori-stepper-defaults/colors.md) for the default implementation that follows Material specifications. |
| [FioriStepperDefaults](-fiori-stepper-defaults/index.md) | [JVM]<br>object [FioriStepperDefaults](-fiori-stepper-defaults/index.md) |
| [FioriStepperStyles](-fiori-stepper-styles/index.md) | [JVM]<br>@Stable<br>interface [FioriStepperStyles](-fiori-stepper-styles/index.md)<br>Represents the styles used by a [FioriSimpleTextField](../com.sap.cloud.mobile.fiori.compose.text.ui/-fiori-simple-text-field.md) or [FioriNoteTextField](../com.sap.cloud.mobile.fiori.compose.text.ui/-fiori-note-text-field.md) and its parts in different states See [FioriStepperDefaults.styles](-fiori-stepper-defaults/styles.md) for the default implementation that follows Material specifications. |
| [FioriStepperTestTags](-fiori-stepper-test-tags/index.md) | [JVM]<br>class [FioriStepperTestTags](-fiori-stepper-test-tags/index.md) : [FioriBaseTestTags](../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)<br>Represents test tags for Fiori Stepper components. |
| [FioriStepperTestTagsManager](-fiori-stepper-test-tags-manager/index.md) | [JVM]<br>class [FioriStepperTestTagsManager](-fiori-stepper-test-tags-manager/index.md)(val tags: [FioriStepperTestTags](-fiori-stepper-test-tags/index.md) = FioriStepperTestTags.Builder().build())<br>Manages the test tags for the Fiori Stepper component. |
| [FioriStepperTextStyles](-fiori-stepper-text-styles/index.md) | [JVM]<br>@Stable<br>interface [FioriStepperTextStyles](-fiori-stepper-text-styles/index.md)<br>Represents the text style used by a [FioriSimpleTextField](../com.sap.cloud.mobile.fiori.compose.text.ui/-fiori-simple-text-field.md) or [FioriNoteTextField](../com.sap.cloud.mobile.fiori.compose.text.ui/-fiori-note-text-field.md) and its parts in different states See [FioriStepperDefaults.textStyles()](-fiori-stepper-defaults/index.md) for the default implementation that follows Material specifications. |

## Functions

| Name | Summary |
|---|---|
| [FioriStepper](-fiori-stepper.md) | [JVM]<br>@Composable<br>fun [FioriStepper](-fiori-stepper.md)(modifier: Modifier = Modifier, value: [FioriStepperValue](../com.sap.cloud.mobile.fiori.compose.stepper.model/-fiori-stepper-value/index.md), onValueChange: ([FioriStepperValue](../com.sap.cloud.mobile.fiori.compose.stepper.model/-fiori-stepper-value/index.md)) -&gt; Unit, content: [FioriStepperContent](../com.sap.cloud.mobile.fiori.compose.stepper.model/-fiori-stepper-content/index.md)? = null, enabled: Boolean = true, readOnly: Boolean = false, textSelectable: Boolean = true, isError: Boolean = false, isHorizontal: Boolean = false, leadingIcon: [FioriIcon](../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null, trailingIcon: [FioriIcon](../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null, keyboardOptions: KeyboardOptions = KeyboardOptions.Default.copy(         capitalization = KeyboardCapitalization.Sentences,         autoCorrectEnabled = true,         keyboardType = KeyboardType.Number,         imeAction = ImeAction.Done     ), keyboardActions: KeyboardActions = KeyboardActions.Default, interactionSource: MutableInteractionSource = remember { MutableInteractionSource() }, colors: [FioriStepperColors](-fiori-stepper-colors/index.md) = FioriStepperDefaults.colors(), textStyles: [FioriStepperTextStyles](-fiori-stepper-text-styles/index.md) = FioriStepperDefaults.textStyles(), styles: [FioriStepperStyles](-fiori-stepper-styles/index.md) = FioriStepperDefaults.styles())<br>Fiori-styled stepper component for numeric value input with increment/decrement controls. |

## Properties

| Name | Summary |
|---|---|
| [LocalFioriStepperTestTagsManager](-local-fiori-stepper-test-tags-manager.md) | [JVM]<br>val [LocalFioriStepperTestTagsManager](-local-fiori-stepper-test-tags-manager.md): ProvidableCompositionLocal&lt;[FioriStepperTestTagsManager](-fiori-stepper-test-tags-manager/index.md)&gt;<br>CompositionLocal provider for [FioriStepperTestTagsManager](-fiori-stepper-test-tags-manager/index.md). |
