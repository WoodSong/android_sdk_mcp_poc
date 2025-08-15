//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.progressindicator](index.md)/[FioriLinearProgressIndicator](-fiori-linear-progress-indicator.md)

# FioriLinearProgressIndicator

[JVM]\

@Composable

fun [FioriLinearProgressIndicator](-fiori-linear-progress-indicator.md)(modifier: Modifier = Modifier, messageText: String? = null, colors: [FioriLinearProgressIndicatorColors](-fiori-linear-progress-indicator-colors/index.md) = FioriLinearProgressIndicatorDefaults.colors(), dimens: [FioriLinearProgressIndicatorDimens](-fiori-linear-progress-indicator-dimens/index.md) = FioriLinearProgressIndicatorDefaults.dimens(), icons: [FioriLinearProgressIndicatorIcons](-fiori-linear-progress-indicator-icons/index.md) = FioriLinearProgressIndicatorDefaults.icons(), progressIndicatorState: [FioriProgressIndicatorState](-fiori-progress-indicator-state/index.md))

ProgressBar indicator UI control

The [FioriProgressIndicatorTestTags](-fiori-progress-indicator-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in the [FioriLinearProgressIndicator](-fiori-linear-progress-indicator.md). This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| colors | : color for the progressbar. To override with custom value     use FioriLinearProgressIndicatorDefaults.colors(color = YOUR-COLOR,                                                      trackColor = YOUR-COLOR,                                                      successColor= YOUR-COLOR,                                                      errorColor= YOUR-COLOR,                                                      labelColor= YOUR-COLOR) |
| dimens | : dimens for the progressbar. To override with custom     use FioriLinearProgressIndicatorDefaults.dimens(trackWidth = value,                                                      trackCornerRadius = value,                                                      textWidthPercentageTablet= value,                                                      textWidthPercentagePhone= value) |
| icons | : icons for the progress bar. To override with custom     use FioriLinearProgressIndicatorDefaults.icons(iconSuccess = your-icon,                                                        iconError = your-icon) |
| progressIndicatorState | reference to progressIndicatorState object to dynamically change     values |
