//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.kpi.ui](index.md)/[FioriProgressViewKpi](-fiori-progress-view-kpi.md)

# FioriProgressViewKpi

[JVM]\

@Composable

fun [FioriProgressViewKpi](-fiori-progress-view-kpi.md)(progress: Float, modifier: Modifier = Modifier, title: String? = null, size: [FioriProgressViewKpiSize](../com.sap.cloud.mobile.fiori.compose.kpi.model/-fiori-progress-view-kpi-size/index.md) = FioriProgressViewKpiSize.LARGE, colors: [FioriProgressViewKpiColors](-fiori-progress-view-kpi-colors/index.md) = FioriProgressViewKpiDefaults.colors(), typography: [FioriProgressViewKpiTypography](-fiori-progress-view-kpi-typography/index.md) = FioriProgressViewKpiDefaults.typography(), styles: [FioriProgressViewKpiStyles](-fiori-progress-view-kpi-styles/index.md) = FioriProgressViewKpiDefaults.styles(), kpi: @Composable() -&gt; Unit)

Fiori Progress View KPI control. The [FioriProgressViewKpi](-fiori-progress-view-kpi.md) displays an amount or percentage (0 – 100%) of completeness in a visual way in a circular form. The colors on the circle represent the complete/incomplete portion of the progress. It will contain a nested [FioriNumericKpi](-fiori-numeric-kpi.md) component to display an amount or percentage number.

The [FioriKpiTestTags](-fiori-kpi-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| progress | a Float between 0.0f and 1.0f that represents the progress of completeness. |
| modifier | the Modifier to be applied to this control. |
| title | an optional title that is placed below the progress circle. |
| size | the predefined size of this control. Choose one of the sizes from the [FioriProgressViewKpiSize](../com.sap.cloud.mobile.fiori.compose.kpi.model/-fiori-progress-view-kpi-size/index.md) enum. |
| colors | customized colors. Use [FioriProgressViewKpiDefaults.colors](-fiori-progress-view-kpi-defaults/colors.md) to define customized colors. |
| typography | customized typography. Use [FioriProgressViewKpiDefaults.typography](-fiori-progress-view-kpi-defaults/typography.md) to define customized typography. |
| styles | customized styles. Use [FioriProgressViewKpiDefaults.styles](-fiori-progress-view-kpi-defaults/styles.md) to define customized styles. |
| kpi | the kpi content that is placed inside the progress circle, typically a [FioriNumericKpi](-fiori-numeric-kpi.md) control. If using a custom Composable control, a proper max width and height should be set, so the boundary will not exceed the progress circle. |
