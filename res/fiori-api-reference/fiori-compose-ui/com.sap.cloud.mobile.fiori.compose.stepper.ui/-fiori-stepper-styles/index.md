//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.stepper.ui](../index.md)/[FioriStepperStyles](index.md)

# FioriStepperStyles

[JVM]\
@Stable

interface [FioriStepperStyles](index.md)

Represents the styles used by a [FioriSimpleTextField](../../com.sap.cloud.mobile.fiori.compose.text.ui/-fiori-simple-text-field.md) or [FioriNoteTextField](../../com.sap.cloud.mobile.fiori.compose.text.ui/-fiori-note-text-field.md) and its parts in different states See [FioriStepperDefaults.styles](../-fiori-stepper-defaults/styles.md) for the default implementation that follows Material specifications.

## Functions

| Name | Summary |
|---|---|
| [alpha](alpha.md) | [JVM]<br>@Composable<br>abstract fun [alpha](alpha.md)(enabled: Boolean): State&lt;Float&gt;<br>Represents the stepper alpha, depends on enabled |
| [borderWidth](border-width.md) | [JVM]<br>@Composable<br>abstract fun [borderWidth](border-width.md)(enabled: Boolean, readOnly: Boolean, isFocused: Boolean): State&lt;Dp&gt;<br>Represents the stepper border width |
| [bottomPadding](bottom-padding.md) | [JVM]<br>@Composable<br>abstract fun [bottomPadding](bottom-padding.md)(): State&lt;Dp&gt; |
| [bottomSpaceHeight](bottom-space-height.md) | [JVM]<br>@Composable<br>abstract fun [bottomSpaceHeight](bottom-space-height.md)(): State&lt;Dp&gt;<br>Represents the bottom space height below the stepper or helper text |
| [containerPadding](container-padding.md) | [JVM]<br>@Composable<br>abstract fun [containerPadding](container-padding.md)(): State&lt;PaddingValues&gt;<br>Represents the paddings of the container which contains the label, stepper and helper text |
| [endPaddingOnPhone](end-padding-on-phone.md) | [JVM]<br>@Composable<br>abstract fun [endPaddingOnPhone](end-padding-on-phone.md)(): State&lt;Dp&gt; |
| [endPaddingOnTablet](end-padding-on-tablet.md) | [JVM]<br>@Composable<br>abstract fun [endPaddingOnTablet](end-padding-on-tablet.md)(): State&lt;Dp&gt; |
| [focusedInnerTextFieldBorderWidth](focused-inner-text-field-border-width.md) | [JVM]<br>@Composable<br>abstract fun [focusedInnerTextFieldBorderWidth](focused-inner-text-field-border-width.md)(): State&lt;Dp&gt; |
| [helperTextHeight](helper-text-height.md) | [JVM]<br>@Composable<br>abstract fun [helperTextHeight](helper-text-height.md)(): State&lt;Dp&gt;<br>Represents the helper stepper height |
| [helperTextPadding](helper-text-padding.md) | [JVM]<br>@Composable<br>abstract fun [helperTextPadding](helper-text-padding.md)(): State&lt;PaddingValues&gt;<br>Represents the helper text paddings |
| [inactiveInnerTextFieldBorderWidth](inactive-inner-text-field-border-width.md) | [JVM]<br>@Composable<br>abstract fun [inactiveInnerTextFieldBorderWidth](inactive-inner-text-field-border-width.md)(): State&lt;Dp&gt; |
| [inlineNoticeStyles](inline-notice-styles.md) | [JVM]<br>@Composable<br>abstract fun [inlineNoticeStyles](inline-notice-styles.md)(): State&lt;[InlineNoticeStyles](../../com.sap.cloud.mobile.fiori.compose.inlinenotice.ui/-inline-notice-styles/index.md)&gt;<br>Represents the styles used in the inline notice |
| [innerTextFieldBorderWidth](inner-text-field-border-width.md) | [JVM]<br>@Composable<br>abstract fun [innerTextFieldBorderWidth](inner-text-field-border-width.md)(): State&lt;Dp&gt; |
| [innerTextFieldPadding](inner-text-field-padding.md) | [JVM]<br>@Composable<br>abstract fun [innerTextFieldPadding](inner-text-field-padding.md)(): State&lt;PaddingValues&gt;<br>Represents the inner stepper paddings |
| [labelHeight](label-height.md) | [JVM]<br>@Composable<br>abstract fun [labelHeight](label-height.md)(): State&lt;Dp&gt;<br>Represents the label height |
| [labelPadding](label-padding.md) | [JVM]<br>@Composable<br>abstract fun [labelPadding](label-padding.md)(): State&lt;PaddingValues&gt;<br>Represents the label paddings |
| [leadingIconHeight](leading-icon-height.md) | [JVM]<br>@Composable<br>abstract fun [leadingIconHeight](leading-icon-height.md)(): State&lt;Dp&gt;<br>Represents the leading icon height |
| [leadingIconTouchHeight](leading-icon-touch-height.md) | [JVM]<br>@Composable<br>abstract fun [leadingIconTouchHeight](leading-icon-touch-height.md)(): State&lt;Dp&gt;<br>Represents the leading icon touch height |
| [leadingIconTouchWidth](leading-icon-touch-width.md) | [JVM]<br>@Composable<br>abstract fun [leadingIconTouchWidth](leading-icon-touch-width.md)(): State&lt;Dp&gt;<br>Represents the leading icon touch width |
| [leadingIconWidth](leading-icon-width.md) | [JVM]<br>@Composable<br>abstract fun [leadingIconWidth](leading-icon-width.md)(): State&lt;Dp&gt;<br>Represents the leading icon width |
| [startPaddingOnPhone](start-padding-on-phone.md) | [JVM]<br>@Composable<br>abstract fun [startPaddingOnPhone](start-padding-on-phone.md)(): State&lt;Dp&gt; |
| [startPaddingOnTablet](start-padding-on-tablet.md) | [JVM]<br>@Composable<br>abstract fun [startPaddingOnTablet](start-padding-on-tablet.md)(): State&lt;Dp&gt; |
| [textFieldCornerRadius](text-field-corner-radius.md) | [JVM]<br>@Composable<br>abstract fun [textFieldCornerRadius](text-field-corner-radius.md)(): State&lt;Dp&gt;<br>Represents the stepper corner radius |
| [textFieldHeight](text-field-height.md) | [JVM]<br>@Composable<br>abstract fun [textFieldHeight](text-field-height.md)(): State&lt;Dp&gt;<br>Represents the stepper height |
| [topPadding](top-padding.md) | [JVM]<br>@Composable<br>abstract fun [topPadding](top-padding.md)(): State&lt;Dp&gt; |
| [topSpaceHeight](top-space-height.md) | [JVM]<br>@Composable<br>abstract fun [topSpaceHeight](top-space-height.md)(): State&lt;Dp&gt;<br>Represents the top space height above the label |
| [trailingIconHeight](trailing-icon-height.md) | [JVM]<br>@Composable<br>abstract fun [trailingIconHeight](trailing-icon-height.md)(): State&lt;Dp&gt;<br>Represents the trailing icon height |
| [trailingIconTouchHeight](trailing-icon-touch-height.md) | [JVM]<br>@Composable<br>abstract fun [trailingIconTouchHeight](trailing-icon-touch-height.md)(): State&lt;Dp&gt;<br>Represents the trailing icon touch height |
| [trailingIconTouchWidth](trailing-icon-touch-width.md) | [JVM]<br>@Composable<br>abstract fun [trailingIconTouchWidth](trailing-icon-touch-width.md)(): State&lt;Dp&gt;<br>Represents the trailing icon touch width |
| [trailingIconWidth](trailing-icon-width.md) | [JVM]<br>@Composable<br>abstract fun [trailingIconWidth](trailing-icon-width.md)(): State&lt;Dp&gt;<br>Represents the trailing icon width |
