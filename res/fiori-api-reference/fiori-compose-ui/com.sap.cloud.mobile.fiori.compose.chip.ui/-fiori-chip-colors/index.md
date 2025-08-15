//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.chip.ui](../index.md)/[FioriChipColors](index.md)

# FioriChipColors

[JVM]\
@Stable

interface [FioriChipColors](index.md)

Represents the colors used by a FioriChip in different states See [FioriChipDefaults.colors](../-fiori-chip-defaults/colors.md) for the default implementation that follows Material specifications.

## Functions

| Name | Summary |
|---|---|
| [chipTextColor](chip-text-color.md) | [JVM]<br>@Composable<br>abstract fun [chipTextColor](chip-text-color.md)(selected: Boolean): State&lt;Color&gt;<br>Represents the color used for the chip text, depending on selected |
| [containerBackgroundColor](container-background-color.md) | [JVM]<br>@Composable<br>abstract fun [containerBackgroundColor](container-background-color.md)(): Color<br>Represents the container color used for the chip cell. |
| [errorIconColor](error-icon-color.md) | [JVM]<br>@Composable<br>abstract fun [errorIconColor](error-icon-color.md)(): Color<br>Represents the color used for the error icon |
| [errorMessageColor](error-message-color.md) | [JVM]<br>@Composable<br>abstract fun [errorMessageColor](error-message-color.md)(): Color<br>Represents the color used for the error message |
| [helperTextColor](helper-text-color.md) | [JVM]<br>@Composable<br>abstract fun [helperTextColor](helper-text-color.md)(): Color<br>Represents the color used for the helper text |
| [iconColor](icon-color.md) | [JVM]<br>@Composable<br>abstract fun [iconColor](icon-color.md)(selected: Boolean): State&lt;Color&gt;<br>Represents the color used for the con, depending on selected. |
| [inlineNoticeColors](inline-notice-colors.md) | [JVM]<br>@Composable<br>abstract fun [inlineNoticeColors](inline-notice-colors.md)(): State&lt;[InlineNoticeColors](../../com.sap.cloud.mobile.fiori.compose.inlinenotice.ui/-inline-notice-colors/index.md)&gt;<br>Represents the colors of the inline notice used for the chip cell. |
| [labelColor](label-color.md) | [JVM]<br>@Composable<br>abstract fun [labelColor](label-color.md)(isError: Boolean): State&lt;Color&gt;<br>Represents the color used for the chip's label, depending on error. |
| [selectedBackgroundColor](selected-background-color.md) | [JVM]<br>@Composable<br>abstract fun [selectedBackgroundColor](selected-background-color.md)(selected: Boolean): State&lt;Color&gt;<br>Represents the color used for the selected chip value, depending on enabled. |
