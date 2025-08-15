//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.objectcell.ui](../index.md)/[FioriObjectCellDefaults](index.md)/[colors](colors.md)

# colors

[JVM]\

@Composable

fun [colors](colors.md)(unreadIconColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorS2, headlineColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT1, headlineColorIsRead: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT1, subheadlineColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT1, footnoteColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT2, descriptionColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT2, iconStackColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT2, iconStackTextColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT2, attributeIconColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT2, iconButtonColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT4, iconButtonFocusColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT4, iconButtonFocusBorderColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT4, tagDefaultColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT3, progressIndicatorColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT7, cellBackgroundColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorS1, cellBackgroundColorDisabled: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorS1, cellBackgroundColorSelected: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorS5, swipeToStartBackgroundColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorQualitative4, swipeToEndBackgroundColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT7, swipeUntilSwipeThresholdColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT2, statusNeutralColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorSemanticNeutral, statusPositiveColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorSemanticPositive, statusCriticalColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorSemanticCritical, statusNegativeColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorSemanticNegative, avatarBorderColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorSectionDivider, avatarTextColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorAccent7, avatarBackgroundColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorS1, avatarTextAvatarBackgroundColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorAccentBackground7, avatarDisplayNumberAvatarStackBackgroundColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorS4, avatarDisplayNumberAvatarStackTextColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT2, avatarBadgeColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorS2, avatarBadgeBorderColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorBackground, dividerColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorSectionDivider, criterionCheckmarkColors: CheckboxColors = CheckboxDefaults.colors(
            checkedColor = MaterialTheme.fioriHorizonAttributes.SapFioriColorT4,
            uncheckedColor = MaterialTheme.fioriHorizonAttributes.SapFioriColorBorderDefault,
            checkmarkColor = if (isSystemInDarkTheme()) Color.Black else Color.White
        ), focusBorderColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorS2, statusLabelInfoColors: [FioriLabelColors](../../com.sap.cloud.mobile.fiori.compose.labels.ui/-fiori-label-colors/index.md) = FioriLabelDefaults.colors(), labelButtonColor: [FioriButtonColor](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-color/index.md) = FioriTonalButtonDefault.color(), ratingColors: [FioriRatingColors](../../com.sap.cloud.mobile.fiori.compose.rating.ui/-fiori-rating-colors/index.md) = FioriRatingDefaults.color(), kpiColors: [FioriNumericKpiColors](../../com.sap.cloud.mobile.fiori.compose.kpi.ui/-fiori-numeric-kpi-colors/index.md) = FioriNumericKpiDefaults.colors()): [FioriObjectCellColors](../-fiori-object-cell-colors/index.md)

Creates a [FioriObjectCellColors](../-fiori-object-cell-colors/index.md) that represents the different text color the other color(icon,avatar,action button) need to defined in their own data class.

#### Parameters

JVM

| | |
|---|---|
| unreadIconColor | The icon color for unread button |
| headlineColor | The color for the headline text |
| headlineColorIsRead | The color  for the headline text after read |
| subheadlineColor | The color for the subheadline text |
| descriptionColor | The color for the description text |
| iconStackColor | The color for the icon in the icon stack |
| attributeIconColor | The color for the icon in attributeIcons |
| iconButtonColor | The color for the icon in the iconButton |
| iconButtonFocusColor | The color for the iconButton when focus |
| iconButtonFocusBorderColor | the color of the border for the icon button when it was focused |
| tagDefaultColor | The color for the tag |
| progressIndicatorColor | The color for the progressIndicator |
| cellBackgroundColor | The background color the object cell |
| swipeToEndBackgroundColor | The background color when swipe to end |
| swipeToStartBackgroundColor | The background color when swipe to start |
| swipeUntilSwipeThresholdColor | The background color when not reach the SwipeThreshold |
| statusNeutralColor | The color when set status as neutral |
| statusCriticalColor | The color when set status as critical |
| statusNegativeColor | The color when set status as negative |
| statusPositiveColor | The color when set status as positive |
| avatarBackgroundColor | The background color of avatar |
| avatarBadgeBorderColor | The badge color of avatar |
| avatarBorderColor | The border color when avatar has border |
| avatarTextColor | The text color when avatar is a text |
| avatarDisplayNumberAvatarStackBackgroundColor | The color of displayNumber in avatar stack |
| avatarTextAvatarBackgroundColor | The background color when avatar is text |
| avatarBadgeColor | The badge color of avatar |
| avatarDisplayNumberAvatarStackTextColor | The color of display number when avatar type is group |
| cellBackgroundColorDisabled | The background color when object cell is disabled |
| cellBackgroundColorSelected | The background color when object cell is selected |
| iconStackTextColor | The text color in icon stack |
| dividerColor | The color of divider in cell list |
| criterionCheckmarkColors | The colors for the checkbox used to indicate criteria checks |
| focusBorderColor | The color of the border when the cell is focused |
| statusLabelInfoColors | The colors for status labels |
| labelButtonColor | The color for label buttons. |
| ratingColors | The color scheme for rating indicators. |
| kpiColors | The color scheme for Key Performance Indicators (KPIs). |
