//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.switch.ui](index.md)/[FioriSwitch](-fiori-switch.md)

# FioriSwitch

[JVM]\

@Composable

fun [FioriSwitch](-fiori-switch.md)(modifier: Modifier = Modifier, content: [FioriSwitchContent](../com.sap.cloud.mobile.fiori.compose.switch.model/-fiori-switch-content/index.md), colors: [FioriSwitchColors](-fiori-switch-colors/index.md) = FioriSwitchDefaults.color(), fonts: [FioriSwitchFonts](-fiori-switch-fonts/index.md) = FioriSwitchDefaults.fonts(), checked: Boolean = true, isError: Boolean = false, onCheckedChange: (Boolean) -&gt; Unit?, enabled: Boolean = true, interactionSource: MutableInteractionSource = remember { MutableInteractionSource() }, onHyperlinkClick: () -&gt; Unit? = null, styles: [FioriSwitchStyle](-fiori-switch-style/index.md) = FioriSwitchDefaults.styles())

Fiori switch.

The [FioriSwitchTestTags](-fiori-switch-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in the [FioriSwitch](-fiori-switch.md). This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| modifier | Modifier |
| content | Content is encapsulated with [FioriSwitchContent](../com.sap.cloud.mobile.fiori.compose.switch.model/-fiori-switch-content/index.md), which can specify label under different switch toggle states and message under different error state |
| colors | [FioriSwitchColors](-fiori-switch-colors/index.md) |
| fonts | [FioriSwitchFonts](-fiori-switch-fonts/index.md) |
| checked | Checked |
| isError | Is error |
| onCheckedChange | Callback that will be triggered once the switch is toggled. Parameter of which stands for if the switch is checked or not |
| enabled | Enabled |
| interactionSource | Interaction source |
| onHyperlinkClick | a callback function that is invoked when the hyperlink in the inline notice is clicked |
