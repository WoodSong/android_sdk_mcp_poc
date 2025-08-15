//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.kpi.ui](index.md)/[FioriNumericKpi](-fiori-numeric-kpi.md)

# FioriNumericKpi

[JVM]\

@Composable

fun [FioriNumericKpi](-fiori-numeric-kpi.md)(data: [FioriNumericKpiData](../com.sap.cloud.mobile.fiori.compose.kpi.model/-fiori-numeric-kpi-data/index.md), colors: [FioriNumericKpiColors](-fiori-numeric-kpi-colors/index.md) = FioriNumericKpiDefaults.colors(), textStyles: [FioriNumericKpiTextStyles](-fiori-numeric-kpi-text-styles/index.md) = FioriNumericKpiDefaults.textStyles(size = data.size), styles: [FioriNumericKpiStyles](-fiori-numeric-kpi-styles/index.md) = FioriNumericKpiDefaults.styles(size = data.size), modifier: Modifier = Modifier)

The composable Numeric KPI component.

The [FioriKpiTestTags](-fiori-kpi-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| data | an [FioriNumericKpiData](../com.sap.cloud.mobile.fiori.compose.kpi.model/-fiori-numeric-kpi-data/index.md) object that represents the data to display on a numeric KPI. |
| colors | a [FioriNumericKpiColors](-fiori-numeric-kpi-colors/index.md) object to customize the colors of elements in FioriNumericKpi |
| textStyles | a [FioriNumericKpiTextStyles](-fiori-numeric-kpi-text-styles/index.md) object to customize the style of texts in FioriNumericKpi. |
| styles | a [FioriNumericKpiStyles](-fiori-numeric-kpi-styles/index.md) object to customize the layout width/height or paddings in FioriNumericKpi. |
| modifier | an optional Modifier object to apply onto the FioriNumericKpi component. |
