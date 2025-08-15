//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.progressindicator](../index.md)/[FioriLinearProgressIndicatorDefaults](index.md)

# FioriLinearProgressIndicatorDefaults

[JVM]\
object [FioriLinearProgressIndicatorDefaults](index.md)

The Default colors for the Progress Indicator

## Types

| Name | Summary |
|---|---|
| [DIMENS](-d-i-m-e-n-s/index.md) | [JVM]<br>object [DIMENS](-d-i-m-e-n-s/index.md)<br>Dimension constant that cannot be overridden |

## Functions

| Name | Summary |
|---|---|
| [colors](colors.md) | [JVM]<br>@Composable<br>fun [colors](colors.md)(color: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT7, trackColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT7.copy(alpha = .15f), successColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorSemanticPositive, errorColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorSemanticNegative, labelColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT2, boarderColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorBorderSelectedLight): [FioriLinearProgressIndicatorColors](../-fiori-linear-progress-indicator-colors/index.md) |
| [dimens](dimens.md) | [JVM]<br>fun [dimens](dimens.md)(trackHeight: Dp = DIMENS.TRACK_HEIGHT_DEFAULT, trackWidth: Dp = DIMENS.TRACK_WIDTH_DEFAULT, trackCornerRadius: Dp = DIMENS.TRACK_CORNER_RADIUS_DEFAULT, textWidthDiffTablet: Dp = DIMENS.TEXT_WIDTH_DIFF_TABLET_DEFAULT, textWidthDiffPhone: Dp = DIMENS.TEXT_WIDTH_DIFF_PHONE_DEFAULT, trackMinWidth: Dp = DIMENS.TRACK_MIN_WIDTH_DEFAULT, trackMaxWidth: Dp = DIMENS.TRACK_MAX_WIDTH_DEFAULT): [FioriLinearProgressIndicatorDimens](../-fiori-linear-progress-indicator-dimens/index.md) |
| [icons](icons.md) | [JVM]<br>@Composable<br>fun [icons](icons.md)(iconSuccess: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md) = iconSuccess(), iconError: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md) = iconError()): [FioriLinearProgressIndicatorIcons](../-fiori-linear-progress-indicator-icons/index.md) |
