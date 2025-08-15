//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.progressindicator](index.md)/[FioriCircularProgressIndicator](-fiori-circular-progress-indicator.md)

# FioriCircularProgressIndicator

[JVM]\

@Composable

fun [FioriCircularProgressIndicator](-fiori-circular-progress-indicator.md)(progressIndicatorState: [FioriProgressIndicatorState](-fiori-progress-indicator-state/index.md), modifier: Modifier = Modifier
        .width(CIRCULAR_PROGRESS_INDICATOR_DEFAULT_WIDTH)
        .widthIn(
            min = CIRCULAR_PROGRESS_INDICATOR_MIN_WIDTH,
            max = CIRCULAR_PROGRESS_INDICATOR_MAX_WIDTH
        ), messageText: String? = null, strokeWidth: Dp = CIRCULAR_PROGRESS_INDICATOR_STROKE_WIDTH_MAX, enforceRestriction: Boolean = true, textOnRight: Boolean = false, colors: [FioriCircularProgressIndicatorColors](-fiori-circular-progress-indicator-colors/index.md) = FioriCircularProgressIndicatorDefaults.colors(), icons: [FioriCircularProgressIndicatorIcons](-fiori-circular-progress-indicator-icons/index.md) = FioriCircularProgressIndicatorDefaults.icons())

Circular ProgressBar indicator UI control

The [FioriProgressIndicatorTestTags](-fiori-progress-indicator-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in the [FioriCircularProgressIndicator](-fiori-circular-progress-indicator.md). This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| progressIndicatorState | reference to progressIndicatorState object to dynamically change     values |
| strokeWidth | stroke width value in DP for the circular progress bar.     The default value is 6 DP. The allowable range is in between 4 dp and 6 dp. |
| colors | color for the progressbar. To override with custom value     use FioriLinearProgressIndicatorDefaults.colors(color = YOUR-COLOR,                                                      trackColor = YOUR-COLOR,                                                      successColor= YOUR-COLOR,                                                      errorColor= YOUR-COLOR,                                                      labelColor= YOUR-COLOR) |
| icons | icons for the progress bar. To override with custom     use FioriLinearProgressIndicatorDefaults.icons(iconSuccess = your-icon,                                                        iconError = your-icon) |
