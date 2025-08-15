//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.kpi.model](../index.md)/[FioriNumericKpiData](index.md)/[FioriNumericKpiData](-fiori-numeric-kpi-data.md)

# FioriNumericKpiData

[JVM]\
constructor(value: String, size: [FioriNumericKpiSize](../-fiori-numeric-kpi-size/index.md) = FioriNumericKpiSize.SMALL, valueBeforePrefix: String? = null, prefix: String? = null, suffix: String? = null, color: [FioriSemanticColors](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-semantic-colors/index.md)? = null, trend: [FioriNumericKpiTrend](../-fiori-numeric-kpi-trend/index.md)? = null, icon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null, label: [FioriNumericKpiLabel](../-fiori-numeric-kpi-label/index.md)? = null, useIntrinsicSize: Boolean = true)

#### Parameters

JVM

| | |
|---|---|
| size | an enum value of [FioriNumericKpiSize](../-fiori-numeric-kpi-size/index.md) to specify the Small, Medium, Large size. |
| value | String value for the Value part of the numeric KPI. Can't be null. |
| valueBeforePrefix | String for the value possibly appearing before the Prefix string. Optional. |
| prefix | String for the Prefix in front of the Value. Optional |
| suffix | String for the Suffix after the Value. Optional |
| color | an optional [FioriSemanticColors](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-semantic-colors/index.md). If null, the default value string color will be used. |
| trend | an [FioriNumericKpiTrend](../-fiori-numeric-kpi-trend/index.md) object representing a trend icon with its description. |
| icon | an [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md) object appearing in front of the value in place of a trend. Either an icon or a trend can be used inside a numeric KPI. |
| label | an [FioriNumericKpiLabel](../-fiori-numeric-kpi-label/index.md) object defining a string value for the label underneath the Value with associated color, alignment and maxLines info for layout. |
| useIntrinsicSize | a boolean that defines if the layout should use Intrinsic size for width calculation. Default is true. If false, the width can be expanded beyond the width of the Value row. |
