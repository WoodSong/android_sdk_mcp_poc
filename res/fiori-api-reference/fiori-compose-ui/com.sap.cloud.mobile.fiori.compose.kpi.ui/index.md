//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.kpi.ui](index.md)

# Package-level declarations

## Types

| Name | Summary |
|---|---|
| [FioriKpiTestTags](-fiori-kpi-test-tags/index.md) | [JVM]<br>class [FioriKpiTestTags](-fiori-kpi-test-tags/index.md) : [FioriBaseTestTags](../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)<br>The concrete class of [FioriKpiTestTags](-fiori-kpi-test-tags/index.md) to represents the test tags for a [FioriNumericKpi](-fiori-numeric-kpi.md), [FioriProgressViewKpi](-fiori-progress-view-kpi.md). |
| [FioriKpiTestTagsManager](-fiori-kpi-test-tags-manager/index.md) | [JVM]<br>class [FioriKpiTestTagsManager](-fiori-kpi-test-tags-manager/index.md)(val tags: [FioriKpiTestTags](-fiori-kpi-test-tags/index.md) = FioriKpiTestTags.Builder().build())<br>Manages the test tags for the [FioriNumericKpi](-fiori-numeric-kpi.md), [FioriProgressViewKpi](-fiori-progress-view-kpi.md). |
| [FioriNumericKpiColors](-fiori-numeric-kpi-colors/index.md) | [JVM]<br>interface [FioriNumericKpiColors](-fiori-numeric-kpi-colors/index.md) |
| [FioriNumericKpiDefaults](-fiori-numeric-kpi-defaults/index.md) | [JVM]<br>object [FioriNumericKpiDefaults](-fiori-numeric-kpi-defaults/index.md) |
| [FioriNumericKpiStyles](-fiori-numeric-kpi-styles/index.md) | [JVM]<br>interface [FioriNumericKpiStyles](-fiori-numeric-kpi-styles/index.md) |
| [FioriNumericKpiTextStyles](-fiori-numeric-kpi-text-styles/index.md) | [JVM]<br>interface [FioriNumericKpiTextStyles](-fiori-numeric-kpi-text-styles/index.md) |
| [FioriProgressViewKpiColors](-fiori-progress-view-kpi-colors/index.md) | [JVM]<br>class [FioriProgressViewKpiColors](-fiori-progress-view-kpi-colors/index.md) |
| [FioriProgressViewKpiDefaults](-fiori-progress-view-kpi-defaults/index.md) | [JVM]<br>object [FioriProgressViewKpiDefaults](-fiori-progress-view-kpi-defaults/index.md)<br>Defines the default values used by [FioriProgressViewKpi](-fiori-progress-view-kpi.md) |
| [FioriProgressViewKpiStyles](-fiori-progress-view-kpi-styles/index.md) | [JVM]<br>class [FioriProgressViewKpiStyles](-fiori-progress-view-kpi-styles/index.md) |
| [FioriProgressViewKpiTypography](-fiori-progress-view-kpi-typography/index.md) | [JVM]<br>class [FioriProgressViewKpiTypography](-fiori-progress-view-kpi-typography/index.md) |
| [TriangleDownShape](-triangle-down-shape/index.md) | [JVM]<br>class [TriangleDownShape](-triangle-down-shape/index.md) : Shape |
| [TriangleUpShape](-triangle-up-shape/index.md) | [JVM]<br>class [TriangleUpShape](-triangle-up-shape/index.md) : Shape |

## Functions

| Name | Summary |
|---|---|
| [FioriNumericKpi](-fiori-numeric-kpi.md) | [JVM]<br>@Composable<br>fun [FioriNumericKpi](-fiori-numeric-kpi.md)(data: [FioriNumericKpiData](../com.sap.cloud.mobile.fiori.compose.kpi.model/-fiori-numeric-kpi-data/index.md), colors: [FioriNumericKpiColors](-fiori-numeric-kpi-colors/index.md) = FioriNumericKpiDefaults.colors(), textStyles: [FioriNumericKpiTextStyles](-fiori-numeric-kpi-text-styles/index.md) = FioriNumericKpiDefaults.textStyles(size = data.size), styles: [FioriNumericKpiStyles](-fiori-numeric-kpi-styles/index.md) = FioriNumericKpiDefaults.styles(size = data.size), modifier: Modifier = Modifier)<br>The composable Numeric KPI component. |
| [FioriProgressViewKpi](-fiori-progress-view-kpi.md) | [JVM]<br>@Composable<br>fun [FioriProgressViewKpi](-fiori-progress-view-kpi.md)(progress: Float, modifier: Modifier = Modifier, title: String? = null, size: [FioriProgressViewKpiSize](../com.sap.cloud.mobile.fiori.compose.kpi.model/-fiori-progress-view-kpi-size/index.md) = FioriProgressViewKpiSize.LARGE, colors: [FioriProgressViewKpiColors](-fiori-progress-view-kpi-colors/index.md) = FioriProgressViewKpiDefaults.colors(), typography: [FioriProgressViewKpiTypography](-fiori-progress-view-kpi-typography/index.md) = FioriProgressViewKpiDefaults.typography(), styles: [FioriProgressViewKpiStyles](-fiori-progress-view-kpi-styles/index.md) = FioriProgressViewKpiDefaults.styles(), kpi: @Composable() -&gt; Unit)<br>Fiori Progress View KPI control. The [FioriProgressViewKpi](-fiori-progress-view-kpi.md) displays an amount or percentage (0 – 100%) of completeness in a visual way in a circular form. The colors on the circle represent the complete/incomplete portion of the progress. It will contain a nested [FioriNumericKpi](-fiori-numeric-kpi.md) component to display an amount or percentage number. |
| [numericKpiContentDescription](numeric-kpi-content-description.md) | [JVM]<br>@Composable<br>fun [numericKpiContentDescription](numeric-kpi-content-description.md)(data: [FioriNumericKpiData](../com.sap.cloud.mobile.fiori.compose.kpi.model/-fiori-numeric-kpi-data/index.md)): String |

## Properties

| Name | Summary |
|---|---|
| [LocalFioriKpiTestTagsManager](-local-fiori-kpi-test-tags-manager.md) | [JVM]<br>val [LocalFioriKpiTestTagsManager](-local-fiori-kpi-test-tags-manager.md): ProvidableCompositionLocal&lt;[FioriKpiTestTagsManager](-fiori-kpi-test-tags-manager/index.md)&gt;<br>A composition local providing access to the [FioriKpiTestTagsManager](-fiori-kpi-test-tags-manager/index.md). |
