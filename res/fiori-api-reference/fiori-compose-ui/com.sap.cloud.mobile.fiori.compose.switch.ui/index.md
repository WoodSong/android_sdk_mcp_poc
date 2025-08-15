//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.switch.ui](index.md)

# Package-level declarations

## Types

| Name | Summary |
|---|---|
| [FioriSwitchColors](-fiori-switch-colors/index.md) | [JVM]<br>interface [FioriSwitchColors](-fiori-switch-colors/index.md) |
| [FioriSwitchDefaults](-fiori-switch-defaults/index.md) | [JVM]<br>object [FioriSwitchDefaults](-fiori-switch-defaults/index.md) |
| [FioriSwitchFonts](-fiori-switch-fonts/index.md) | [JVM]<br>interface [FioriSwitchFonts](-fiori-switch-fonts/index.md) |
| [FioriSwitchStyle](-fiori-switch-style/index.md) | [JVM]<br>interface [FioriSwitchStyle](-fiori-switch-style/index.md) |
| [FioriSwitchTestTags](-fiori-switch-test-tags/index.md) | [JVM]<br>class [FioriSwitchTestTags](-fiori-switch-test-tags/index.md) : [FioriBaseTestTags](../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)<br>The concrete class of [FioriBaseTestTags](../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) to represents the test tags for a [FioriSwitch](-fiori-switch.md). |
| [FioriSwitchTestTagsManager](-fiori-switch-test-tags-manager/index.md) | [JVM]<br>class [FioriSwitchTestTagsManager](-fiori-switch-test-tags-manager/index.md)(val tags: [FioriSwitchTestTags](-fiori-switch-test-tags/index.md) = FioriSwitchTestTags.Builder().build())<br>Manages the test tags for the Fiori Switch component. |

## Functions

| Name | Summary |
|---|---|
| [FioriSwitch](-fiori-switch.md) | [JVM]<br>@Composable<br>fun [FioriSwitch](-fiori-switch.md)(modifier: Modifier = Modifier, content: [FioriSwitchContent](../com.sap.cloud.mobile.fiori.compose.switch.model/-fiori-switch-content/index.md), colors: [FioriSwitchColors](-fiori-switch-colors/index.md) = FioriSwitchDefaults.color(), fonts: [FioriSwitchFonts](-fiori-switch-fonts/index.md) = FioriSwitchDefaults.fonts(), checked: Boolean = true, isError: Boolean = false, onCheckedChange: (Boolean) -&gt; Unit?, enabled: Boolean = true, interactionSource: MutableInteractionSource = remember { MutableInteractionSource() }, onHyperlinkClick: () -&gt; Unit? = null, styles: [FioriSwitchStyle](-fiori-switch-style/index.md) = FioriSwitchDefaults.styles())<br>Fiori switch. |
| [isTablet](is-tablet.md) | [JVM]<br>@Composable<br>fun [isTablet](is-tablet.md)(): Boolean |

## Properties

| Name | Summary |
|---|---|
| [LocalFioriSwitchTestTagsManager](-local-fiori-switch-test-tags-manager.md) | [JVM]<br>val [LocalFioriSwitchTestTagsManager](-local-fiori-switch-test-tags-manager.md): ProvidableCompositionLocal&lt;[FioriSwitchTestTagsManager](-fiori-switch-test-tags-manager/index.md)&gt;<br>A composition local providing access to the [FioriSwitchTestTagsManager](-fiori-switch-test-tags-manager/index.md). |
