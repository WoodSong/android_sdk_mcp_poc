//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.slider.ui](index.md)/[FioriEditableSlider](-fiori-editable-slider.md)

# FioriEditableSlider

[JVM]\

@Composable

fun [FioriEditableSlider](-fiori-editable-slider.md)(modifier: Modifier = Modifier, sliderLabel: String, sliderLabelDesc: String? = null, value: [FioriSliderValue](-fiori-slider-value/index.md), onValueChange: ([FioriSliderValue](-fiori-slider-value/index.md)) -&gt; Unit, enabled: Boolean = true, isError: Boolean = false, errorMessage: String? = null, helperText: String? = null, steps: Int = 0, displayStepNodes: Boolean = false, enableStartLabel: Boolean = true, colors: [FioriSliderColors](-fiori-slider-colors/index.md) = FioriSliderDefaults.colors(), textStyles: [FioriSliderTextStyles](-fiori-slider-text-styles/index.md) = FioriSliderDefaults.textStyles(), styles: [FioriSliderStyles](-fiori-slider-styles/index.md) = FioriSliderDefaults.styles(), onValueChangeFinished: () -&gt; Unit? = null, keyboardOptions: KeyboardOptions = KeyboardOptions.Default, keyboardActions: KeyboardActions = KeyboardActions.Default, visualTransformation: VisualTransformation = VisualTransformation.None, interactionSource: MutableInteractionSource = remember { MutableInteractionSource() }, textInputInteractionSource: MutableInteractionSource = remember { MutableInteractionSource() }, inlineNoticeData: [InlineNoticeData](../com.sap.cloud.mobile.fiori.compose.inlinenotice.model/-inline-notice-data/index.md) = InlineNoticeData(), onHyperlinkClick: () -&gt; Unit? = null)

Fiori Next Design slider.

FioriEditableSlider allow users to make selections from a range of values. Also, the selected value can be edited with text field. It reflect a range of values along a bar, from which users may select a single value. When editing the selected slider value, the updated value will be passed through lambda callback. Then, the property 'shadowSliderValue' in [FioriSliderValue](-fiori-slider-value/index.md) was available for current editing value

The [FioriSliderTestTags](-fiori-slider-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in the [FioriEditableSlider](-fiori-editable-slider.md). This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| modifier | modifiers for the Slider layout |
| sliderLabel | label of the Slider |
| sliderLabelDesc | content description of the Slider label. It was used for accessibility when it was not null or empty. Otherwise, the sliderLabel was used for accessibility |
| value | a [FioriSliderValue](-fiori-slider-value/index.md) represents the current slider value, value range etc. It accept the instance got with [rememberFioriSliderValue](remember-fiori-slider-value.md) |
| onValueChange | lambda in which value should be updated. |
| enabled | whether or not component is enabled and can be interacted with or not. Default value was true. |
| isError | whether or not component has error. Default value was false |
| errorMessage | error message was presenting when 'isError' was true |
| helperText | helper text |
| steps | if greater than 0, specifies the amounts of discrete values, evenly distributed between across the whole value range. If 0, slider will behave as a continuous slider and allow to choose any value from the range specified. Must not be negative. It was also used in ProgressBarRangeInfo to control the swipe's change interval for accessibility. |
| displayStepNodes | whether or not the slider display the step nodes when above steps parameter has positive non-zero value. By default, it was false. |
| enableStartLabel | whether or not component present the start label. Default value was true |
| colors | [FioriSliderColors](-fiori-slider-colors/index.md) that will be used to determine the color of the Slider  parts in different state. See [FioriSliderDefaults.colors](-fiori-slider-defaults/colors.md) to customize |
| textStyles | [FioriSliderTextStyles](-fiori-slider-text-styles/index.md) that will be used to determine the text style of the Slider  parts in different state. See [FioriSliderDefaults.textStyles](-fiori-slider-defaults/text-styles.md) to customize |
| styles | [FioriSliderStyles](-fiori-slider-styles/index.md) that will be used to determine the style of the Slider  parts in different state. E,g, the padding, height. See [FioriSliderDefaults.styles](-fiori-slider-defaults/styles.md) to customize |
| onValueChangeFinished | lambda to be invoked when value change has ended. This callback shouldn't be used to update the slider value (use onValueChange for that), but rather to know when the user has completed selecting a new value by ending a drag or a click. |
| keyboardOptions | software keyboard options that contains configuration such as KeyboardType and ImeAction. |
| keyboardActions | when the input service emits an IME action, the corresponding callback is called. Note that this IME action may be different from what you specified in KeyboardOptions.imeAction. |
| visualTransformation | The visual transformation filter for changing the visual representation of the input. By default no visual transformation is applied. |
| interactionSource | the MutableInteractionSource representing the stream of Interactions for this Slider. You can create and pass in your own remembered MutableInteractionSource if you want to observe Interactions and customize the appearance / behavior of this Slider in different Interactions. |
| textInputInteractionSource | the MutableInteractionSource representing the stream of Interactions for the text input field in this Slider. You can create and pass in your own remembered MutableInteractionSource if you want to observe Interactions and customize the appearance / behavior of this Slider in different Interactions. |
| inlineNoticeData | InlineNoticeData that contains information about the inline notice to be displayed |
| onHyperlinkClick | a callback function that is invoked when the hyperlink in the inline notice is clicked |
