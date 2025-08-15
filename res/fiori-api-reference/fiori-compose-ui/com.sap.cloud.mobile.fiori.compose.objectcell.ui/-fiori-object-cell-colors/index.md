//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.objectcell.ui](../index.md)/[FioriObjectCellColors](index.md)

# FioriObjectCellColors

[JVM]\
@Stable

interface [FioriObjectCellColors](index.md)

Represents the colors used by a [FioriObjectCell](../-fiori-object-cell.md)and its parts in different states See [FioriObjectCellDefaults.colors](../-fiori-object-cell-defaults/colors.md) for the default implementation that follows Material specifications.

## Functions

| Name | Summary |
|---|---|
| [attributeIconColor](attribute-icon-color.md) | [JVM]<br>@Composable<br>abstract fun [attributeIconColor](attribute-icon-color.md)(): Color |
| [avatarBackgroundColor](avatar-background-color.md) | [JVM]<br>@Composable<br>abstract fun [avatarBackgroundColor](avatar-background-color.md)(): Color |
| [avatarBadgeBorderColor](avatar-badge-border-color.md) | [JVM]<br>@Composable<br>abstract fun [avatarBadgeBorderColor](avatar-badge-border-color.md)(): Color<br>Represents the color of badge border in Avatar |
| [avatarBadgeColor](avatar-badge-color.md) | [JVM]<br>@Composable<br>abstract fun [avatarBadgeColor](avatar-badge-color.md)(): Color |
| [avatarBorderColor](avatar-border-color.md) | [JVM]<br>@Composable<br>abstract fun [avatarBorderColor](avatar-border-color.md)(): Color |
| [avatarDisplayNumberAvatarStackBackgroundColor](avatar-display-number-avatar-stack-background-color.md) | [JVM]<br>@Composable<br>abstract fun [avatarDisplayNumberAvatarStackBackgroundColor](avatar-display-number-avatar-stack-background-color.md)(): Color |
| [avatarDisplayNumberAvatarStackTextColor](avatar-display-number-avatar-stack-text-color.md) | [JVM]<br>@Composable<br>abstract fun [avatarDisplayNumberAvatarStackTextColor](avatar-display-number-avatar-stack-text-color.md)(): Color |
| [avatarTextAvatarBackgroundColor](avatar-text-avatar-background-color.md) | [JVM]<br>@Composable<br>abstract fun [avatarTextAvatarBackgroundColor](avatar-text-avatar-background-color.md)(): Color |
| [avatarTextColor](avatar-text-color.md) | [JVM]<br>@Composable<br>abstract fun [avatarTextColor](avatar-text-color.md)(): Color |
| [cellBackgroundColor](cell-background-color.md) | [JVM]<br>@Composable<br>abstract fun [cellBackgroundColor](cell-background-color.md)(enable: Boolean, selected: Boolean): State&lt;Color&gt;<br>Represents the color used for cell background |
| [criterionCheckmarkColors](criterion-checkmark-colors.md) | [JVM]<br>@Composable<br>abstract fun [criterionCheckmarkColors](criterion-checkmark-colors.md)(): State&lt;CheckboxColors&gt;<br>Represents the colors used by check box. See CheckboxColors |
| [descriptionColor](description-color.md) | [JVM]<br>@Composable<br>abstract fun [descriptionColor](description-color.md)(): Color<br>Represents the color used for description text |
| [dividerColor](divider-color.md) | [JVM]<br>@Composable<br>abstract fun [dividerColor](divider-color.md)(): Color |
| [focusBorderColor](focus-border-color.md) | [JVM]<br>@Composable<br>abstract fun [focusBorderColor](focus-border-color.md)(): Color<br>Represents the color of border when focused |
| [footnoteColor](footnote-color.md) | [JVM]<br>@Composable<br>abstract fun [footnoteColor](footnote-color.md)(): Color<br>Represents the color used for the footnote text |
| [headlineColor](headline-color.md) | [JVM]<br>@Composable<br>abstract fun [headlineColor](headline-color.md)(isRead: Boolean): State&lt;Color&gt;<br>Represents the color used for the headline text |
| [iconButtonColor](icon-button-color.md) | [JVM]<br>@Composable<br>abstract fun [iconButtonColor](icon-button-color.md)(): Color |
| [iconButtonFocusBorderColor](icon-button-focus-border-color.md) | [JVM]<br>@Composable<br>abstract fun [iconButtonFocusBorderColor](icon-button-focus-border-color.md)(): Color<br>Represents the color of button's border when focused |
| [iconButtonFocusColor](icon-button-focus-color.md) | [JVM]<br>@Composable<br>abstract fun [iconButtonFocusColor](icon-button-focus-color.md)(): Color |
| [iconStackColor](icon-stack-color.md) | [JVM]<br>@Composable<br>abstract fun [iconStackColor](icon-stack-color.md)(): Color<br>Represents the color used for the icon in icon stack area |
| [iconStackTextColor](icon-stack-text-color.md) | [JVM]<br>@Composable<br>abstract fun [iconStackTextColor](icon-stack-text-color.md)(): Color<br>Represents the color used for the text in icon stack area |
| [kpiColors](kpi-colors.md) | [JVM]<br>@Composable<br>abstract fun [kpiColors](kpi-colors.md)(): [FioriNumericKpiColors](../../com.sap.cloud.mobile.fiori.compose.kpi.ui/-fiori-numeric-kpi-colors/index.md) |
| [labelButtonColor](label-button-color.md) | [JVM]<br>@Composable<br>abstract fun [labelButtonColor](label-button-color.md)(): [FioriButtonColor](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-color/index.md) |
| [progressIndicatorColor](progress-indicator-color.md) | [JVM]<br>@Composable<br>abstract fun [progressIndicatorColor](progress-indicator-color.md)(): Color<br>Represents the color used for progress indicator |
| [ratingColors](rating-colors.md) | [JVM]<br>@Composable<br>abstract fun [ratingColors](rating-colors.md)(): [FioriRatingColors](../../com.sap.cloud.mobile.fiori.compose.rating.ui/-fiori-rating-colors/index.md) |
| [statusCriticalColor](status-critical-color.md) | [JVM]<br>@Composable<br>abstract fun [statusCriticalColor](status-critical-color.md)(): Color<br>The Critical status color |
| [statusLabelInfoColors](status-label-info-colors.md) | [JVM]<br>@Composable<br>abstract fun [statusLabelInfoColors](status-label-info-colors.md)(): [FioriLabelColors](../../com.sap.cloud.mobile.fiori.compose.labels.ui/-fiori-label-colors/index.md) |
| [statusNegativeColor](status-negative-color.md) | [JVM]<br>@Composable<br>abstract fun [statusNegativeColor](status-negative-color.md)(): Color<br>The Negative status color |
| [statusNeutralColor](status-neutral-color.md) | [JVM]<br>@Composable<br>abstract fun [statusNeutralColor](status-neutral-color.md)(): Color<br>The Neutral status color |
| [statusPositiveColor](status-positive-color.md) | [JVM]<br>@Composable<br>abstract fun [statusPositiveColor](status-positive-color.md)(): Color<br>The Positive status color |
| [subheadlineColor](subheadline-color.md) | [JVM]<br>@Composable<br>abstract fun [subheadlineColor](subheadline-color.md)(): Color<br>Represents the color used for the subheadline Color text |
| [swipeToEndBackgroundColor](swipe-to-end-background-color.md) | [JVM]<br>@Composable<br>abstract fun [swipeToEndBackgroundColor](swipe-to-end-background-color.md)(): Color |
| [swipeToStartBackgroundColor](swipe-to-start-background-color.md) | [JVM]<br>@Composable<br>abstract fun [swipeToStartBackgroundColor](swipe-to-start-background-color.md)(): Color |
| [swipeUntilThresholdColor](swipe-until-threshold-color.md) | [JVM]<br>@Composable<br>abstract fun [swipeUntilThresholdColor](swipe-until-threshold-color.md)(): Color |
| [tagDefaultColor](tag-default-color.md) | [JVM]<br>@Composable<br>abstract fun [tagDefaultColor](tag-default-color.md)(): Color<br>Represents the color used for tag by default |
| [unreadIconColor](unread-icon-color.md) | [JVM]<br>@Composable<br>abstract fun [unreadIconColor](unread-icon-color.md)(): Color<br>Represents the color used for the unread icon |
